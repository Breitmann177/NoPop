"""Language and settings checks (no sound, no window). Run:  python3 tests/sprache_test.py"""
import ast
import json
import os
import string
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import texte  # noqa: E402

# Pure-Python modules with user-visible text (the Windows-only modules are parsed, not imported).
MODULE = [ROOT / n for n in ("nopop.py", "kern.py", "kern_win.py", "kern_linux.py", "system_linux.py", "tray.py")]


def namen(knoten):
    """Placeholder names of a string or f-string."""
    if isinstance(knoten, ast.Constant) and isinstance(knoten.value, str):
        return sorted(f for _, f, _, _ in string.Formatter().parse(knoten.value) if f)
    if isinstance(knoten, ast.JoinedStr):
        return sorted(ast.unparse(v.value) for v in knoten.values if isinstance(v, ast.FormattedValue))
    return None


class Sprache(unittest.TestCase):
    def test_deutsche_locales(self):
        for v in ("de", "de_DE.UTF-8", "de_AT.UTF-8", "de_CH.utf8", "de_LU"):
            self.assertTrue(texte.system_deutsch({"LANG": v}), v)

    def test_englische_und_unbekannte_locales(self):
        for env in ({"LANG": "en_US.UTF-8"}, {"LANG": "en_GB.UTF-8"}, {"LANG": "fr_FR.UTF-8"},
                    {"LANG": "C"}, {"LANG": "POSIX"}, {}, {"LANG": ""}):
            self.assertFalse(texte.system_deutsch(env), env)

    def test_reihenfolge(self):
        self.assertFalse(texte.system_deutsch({"LC_ALL": "en_US.UTF-8", "LANG": "de_DE.UTF-8"}))
        self.assertTrue(texte.system_deutsch({"LC_MESSAGES": "de_DE.UTF-8", "LANG": "en_US.UTF-8"}))
        self.assertTrue(texte.system_deutsch({"LANG": "en_US.UTF-8", "LANGUAGE": "de:en"}))
        self.assertFalse(texte.system_deutsch({"LANG": "C", "LANGUAGE": "de"}))

    def test_wahl_vor_umgebung_vor_system(self):
        de_system = {"LANG": "de_DE.UTF-8"}
        self.assertFalse(texte.deutsch_fuer("en", de_system))
        self.assertTrue(texte.deutsch_fuer("de", {"LANG": "en_US.UTF-8", "NOPOP_LANG": "en"}))
        self.assertFalse(texte.deutsch_fuer("auto", dict(de_system, NOPOP_LANG="en")))
        self.assertTrue(texte.deutsch_fuer("auto", de_system))
        self.assertTrue(texte.deutsch_fuer("unsinn", de_system))

    def test_umschalten(self):
        texte.setzen("de")
        self.assertEqual(texte.t("An", "On"), "An")
        texte.setzen("en")
        self.assertEqual(texte.t("An", "On"), "On")


class Textpaare(unittest.TestCase):
    def test_jedes_t_hat_deutsch_und_englisch_mit_gleichen_platzhaltern(self):
        fehler = []
        for pfad in MODULE:
            for k in ast.walk(ast.parse(pfad.read_text(encoding="utf-8"))):
                if not (isinstance(k, ast.Call) and isinstance(k.func, ast.Name) and k.func.id == "t"):
                    continue
                if len(k.args) != 2:
                    fehler.append(f"{pfad.name}:{k.lineno}: t() braucht 2 Texte")
                    continue
                de, en = k.args
                if isinstance(de, ast.Name) and isinstance(en, ast.Name):
                    continue                     # Paar aus einer Tabelle (z. B. SPRACHEN)
                if namen(de) is None or namen(en) is None:
                    fehler.append(f"{pfad.name}:{k.lineno}: kein Text")
                elif namen(de) != namen(en):
                    fehler.append(f"{pfad.name}:{k.lineno}: Platzhalter verschieden")
                elif isinstance(de, ast.Constant) and isinstance(en, ast.Constant) and bool(de.value) != bool(en.value) \
                        and (de.value, en.value) != ("", " left"):
                    fehler.append(f"{pfad.name}:{k.lineno}: ein Text fehlt")
        self.assertEqual(fehler, [])


class Einstellungen(unittest.TestCase):
    def _laden(self, inhalt):
        with tempfile.TemporaryDirectory() as tmp:
            datei = os.path.join(tmp, "einstellungen.json")
            if inhalt is not None:
                with open(datei, "w", encoding="utf-8") as f:
                    f.write(inhalt)
            import nopop
            with mock.patch.object(nopop, "ORDNER", tmp), mock.patch.object(nopop, "DATEI", datei):
                e = nopop.Einstellungen()
                d = dict(e._d)
                e.set("sprache", "en")
                gespeichert = json.load(open(datei, encoding="utf-8"))
                defekt = os.path.exists(datei + ".defekt")
            return d, gespeichert, defekt

    def test_standard_und_sprache_bleibt_erhalten(self):
        d, gespeichert, _ = self._laden(None)
        self.assertEqual(d["sprache"], "auto")
        self.assertEqual(gespeichert["sprache"], "en")     # übersteht einen Neustart

    def test_alte_einstellungen_bleiben(self):
        d, gespeichert, _ = self._laden(json.dumps({"modus": "aus", "minuten": 30, "farbe": "blau"}))
        self.assertEqual((d["an"], d["minuten"], d["farbe"], d["sprache"]), (False, 30, "blau", "auto"))
        self.assertEqual(gespeichert["minuten"], 30)

    def test_ungueltige_werte_werden_repariert(self):
        d, _, _ = self._laden(json.dumps({"an": "ja", "minuten": "15", "farbe": "pink", "sprache": "fr"}))
        self.assertEqual((d["an"], d["minuten"], d["farbe"], d["sprache"]), (True, 15, "silber", "auto"))
        d, _, _ = self._laden(json.dumps({"minuten": 99999}))
        self.assertEqual(d["minuten"], 240)
        d, _, _ = self._laden(json.dumps({"minuten": -5}))
        self.assertEqual(d["minuten"], 1)
        d, _, _ = self._laden(json.dumps({"minuten": "abc"}))
        self.assertEqual(d["minuten"], 10)

    def test_defekte_datei_wird_gesichert(self):
        d, _, defekt = self._laden("{ kaputt")
        self.assertTrue(defekt)
        self.assertEqual(d["minuten"], 10)
        d, _, defekt = self._laden("[1, 2]")
        self.assertTrue(defekt)

    def test_waechter_text_in_beiden_sprachen(self):
        import kern
        for wahl, erwartet in (("de", "Aus"), ("en", "Off")):
            texte.setzen(wahl)
            w = kern.Waechter.__new__(kern.Waechter)
            w.e = {"an": False}
            w.e = type("E", (dict,), {"get": dict.__getitem__})(an=False, minuten=10)
            w.spielt, w.kein_geraet, w.pegel, w.letzter_ton = False, False, 0.0, None
            self.assertEqual(w.text(), erwartet)


if __name__ == "__main__":
    unittest.main(verbosity=1)
