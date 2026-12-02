"""Language of the interface: German or English.

Order of precedence:
  1. the choice in NoPop's settings ("sprache": "de" or "en"),
  2. the environment variable NOPOP_LANG=de / NOPOP_LANG=en,
  3. the system language ("auto"): Windows UI language, on Linux the effective locale
     (LC_ALL > LC_MESSAGES > LANG, plus a LANGUAGE list). German for de/de_DE/de_AT/de_CH …,
     English for everything else, including unknown, missing and C/POSIX locales.

Texts are written as pairs: t("deutsch", "english").
"""
import os
import sys

WAHL = ("auto", "de", "en")


def _code(wert):
    """'de_AT.UTF-8' -> 'de'; 'C'/'POSIX'/'' -> ''."""
    if not wert:
        return ""
    basis = wert.split(".", 1)[0].split("@", 1)[0]
    if basis in ("C", "POSIX"):
        return ""
    return basis.replace("-", "_").split("_", 1)[0].lower()


def system_deutsch(umgebung=None):
    """True, wenn die Systemsprache Deutsch ist."""
    umgebung = os.environ if umgebung is None else umgebung
    if sys.platform == "win32" and umgebung is os.environ:
        import ctypes
        return (ctypes.windll.kernel32.GetUserDefaultUILanguage() & 0x3FF) == 0x07
    locale = ""
    for v in ("LC_ALL", "LC_MESSAGES", "LANG"):
        if umgebung.get(v):
            locale = umgebung[v]
            break
    if _code(locale):
        # GNU gettext: LANGUAGE gilt nur, wenn die Locale nicht C/POSIX ist.
        for eintrag in (umgebung.get("LANGUAGE") or "").split(":"):
            if _code(eintrag) in ("de", "en"):
                return _code(eintrag) == "de"
    return _code(locale) == "de"


def deutsch_fuer(wahl, umgebung=None):
    umgebung = os.environ if umgebung is None else umgebung
    if wahl in ("de", "en"):
        return wahl == "de"
    erzwungen = (umgebung.get("NOPOP_LANG") or "").lower()
    if erzwungen in ("de", "en"):
        return erzwungen == "de"
    return system_deutsch(umgebung)


DEUTSCH = deutsch_fuer("auto")


def setzen(wahl):
    """Sprache aus den Einstellungen übernehmen ('auto' | 'de' | 'en')."""
    global DEUTSCH
    DEUTSCH = deutsch_fuer(wahl if wahl in WAHL else "auto")
    return DEUTSCH


def t(de, en):
    return de if DEUTSCH else en
