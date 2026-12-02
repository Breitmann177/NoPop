<p align="center">
  <img src="docs/logo.png" width="120" alt="NoPop-Logo">
</p>

<h1 align="center">NoPop</h1>

<p align="center">
  <b>Schluss mit dem „Plopp“ aus den Laptop-Lautsprechern, wenn Ton startet oder stoppt.</b><br>
  Klein, kostenlos, Open Source. Läuft unauffällig im Infobereich der Taskleiste.
</p>

<p align="center">
  <a href="README.md">English</a> | <b>Deutsch</b>
</p>

<p align="center">
  <a href="https://github.com/Breitmann177/NoPop/releases/latest/download/NoPop-Setup.exe"><img src="https://img.shields.io/badge/%E2%86%93%20Windows-0078D4?style=for-the-badge" alt="Download für Windows"></a>
  &nbsp;
  <a href="https://github.com/Breitmann177/NoPop/releases/latest/download/NoPop-Linux.tar.gz"><img src="https://img.shields.io/badge/%E2%86%93%20Linux-E95420?style=for-the-badge" alt="Download für Linux"></a>
</p>

<p align="center"><sub><b>Windows:</b> <code>NoPop-Setup.exe</code> doppelklicken &nbsp;·&nbsp; <b>Linux:</b> entpacken → <code>./install.sh</code></sub></p>

---

## Das Problem

Du pausierst ein YouTube-Video, jemand hört auf Discord auf zu reden, ein Lied endet – und die Lautsprecher machen **„Plopp“**.
Viele Laptops (Cirrus Logic, Realtek und andere „Smart-Verstärker“) schalten den Verstärker kurz nach dem Ton ab
und beim nächsten Ton wieder an. Genau dieses Schalten ist das Ploppen.

## Wie NoPop das löst

Sobald irgendein Ton läuft, hält NoPop die Lautsprecher ein paar Minuten wach (du stellst ein, wie lange) – mit einem
**unhörbaren** 20-Hz-Ton bei etwa −70 dB. Pausieren und weiterspielen, so oft du willst: kein Plopp.
Kommt so lange kein Ton, dürfen die Lautsprecher wieder schlafen, und NoPop wartet auf den nächsten Ton.

> Reine digitale Stille reicht nicht: Smart-Verstärker erkennen Stille und schalten trotzdem ab. Deshalb der unhörbare Ton.

<p align="center">
  <img src="docs/screenshot-de.png" width="300" alt="NoPop-Fenster">
</p>

## Funktionen

- **Ein Knopf**: an / aus
- **X Minuten wach halten** nach dem letzten Ton (Zahl eintippen, 1–240)
- **Startet mit Windows** (auch im Akkubetrieb) – abschaltbar
- **Tray-Symbol** leuchtet in deiner Farbe, solange die Lautsprecher wach gehalten werden
- **Sparsam**: ein Prozess, ca. 25–45 MB RAM, ~0 % CPU beim Warten
- **Privat**: keine Internetverbindung, kein Tracking, kein Konto. Gelesen wird nur der Pegel deines Lautsprechers.
- **Deutsch und Englisch**: richtet sich nach der Systemsprache, oder in den Einstellungen *Automatisch*, *Deutsch* oder *English* wählen

## Installieren

### Windows

**[⬇ NoPop-Setup.exe herunterladen](https://github.com/Breitmann177/NoPop/releases/latest/download/NoPop-Setup.exe)** → doppelklicken → fertig.

Keine Admin-Rechte, keine Zusatzsoftware. NoPop öffnet sich und sitzt im Infobereich (Pfeil **^** neben der Uhr).

**„Der Computer wurde durch Windows geschützt“?** Auf **Weitere Informationen → Trotzdem ausführen** klicken.
NoPop ist kostenlos und nicht mit einem bezahlten Zertifikat signiert; der ganze Code steht in diesem Repository.

**Von Smart App Control blockiert?** Stattdessen [NoPop-Windows.zip](https://github.com/Breitmann177/NoPop/releases/latest/download/NoPop-Windows.zip) laden,
Rechtsklick → **Alle extrahieren**, **`Install.cmd`** doppelklicken. Das startet nur das offizielle, signierte Python von python.org.

### Linux

[NoPop-Linux.tar.gz](https://github.com/Breitmann177/NoPop/releases/latest/download/NoPop-Linux.tar.gz) laden, entpacken, im Ordner ein Terminal öffnen und starten:

```bash
./install.sh
```

Installiert nur für deinen Benutzer (ohne root), legt NoPop ins App-Menü und startet es. Fehlen Python/Tkinter
oder `pactl`, bietet es an, sie zu installieren. Läuft mit PipeWire und PulseAudio. Unter Linux gibt es kein
Tray-Symbol: Fenster schließen = NoPop läuft weiter, wieder öffnen über das App-Menü.

## Sprache

Einstellungen öffnen (⚙) und auf den Wert neben **Sprache / Language** klicken, um zwischen **Automatisch**, **Deutsch** und **English** zu wechseln. Das Fenster öffnet sich sofort mit den neuen Texten, das Tray-Menü folgt direkt. Die Wahl wird gespeichert und bleibt nach einem Neustart erhalten; *Automatisch* kehrt zur Systemsprache zurück.

- **Automatisch** nutzt die Anzeigesprache von Windows bzw. unter Linux die wirksame Locale (`LC_ALL`, `LC_MESSAGES`, `LANG` und eine `LANGUAGE`-Liste). Deutsch für `de`, `de_DE`, `de_AT`, `de_CH` …, Englisch für alles andere – auch bei unbekannter, nicht unterstützter oder fehlender Locale.
- Die Umgebungsvariable `NOPOP_LANG=de` bzw. `NOPOP_LANG=en` funktioniert weiterhin und gilt, wenn die Einstellung *Automatisch* ist.
- Die Sprache ändert nur Texte. Erkennung, Wachhalte-Ton und Einstellungen bleiben genau gleich.

## Einstellungen

Die Einstellungen liegen in `%APPDATA%\NoPop\einstellungen.json` (Windows) bzw. `~/.config/NoPop/einstellungen.json` (Linux): an/aus, Minuten, Farbe, Sprache. Ungültige Werte (z. B. nach Handbearbeitung) werden beim Start korrigiert; eine unlesbare Datei bleibt als `einstellungen.json.defekt` erhalten, statt überschrieben zu werden.

## Deinstallieren

**Einstellungen → Apps → Installierte Apps → NoPop → Deinstallieren.** Entfernt Programm, Autostart,
Startmenü-Eintrag und Einstellungen.

**Linux:** `~/.local/share/nopop/uninstall.sh` ausführen.

## Häufige Fragen

**Kostet das Akku?** Kaum. Beim Warten braucht NoPop praktisch keine CPU. Beim Wachhalten kostet vor allem
der eingeschaltete Verstärker etwas Strom (grob 0,2–0,5 W) – und nur in den Minuten, die du einstellst.

**Nach einer langen Pause ploppt es beim ersten Ton trotzdem.** Normal: In dem Moment haben die Lautsprecher
wirklich geschlafen. NoPop verhindert das Ploppen *zwischen* den Tönen.

**Bluetooth-Kopfhörer / USB-Audio?** NoPop folgt deinem Standard-Wiedergabegerät und funktioniert damit auch,
das Ploppen tritt aber meist nur bei eingebauten Lautsprechern auf.

## Selbst bauen

Voraussetzung: Windows 10/11 und Python 3.12 (64-Bit) von python.org.

```
python nopop.py                 # direkt starten (nur Standardbibliothek)
python packaging/build.py       # dist/NoPop-<version>-windows-x64.zip bauen
iscc /DVersion=x.y.z packaging\nopop.iss   # dist/NoPop-Setup.exe bauen (Inno Setup 6)
```

`logo.py` erzeugt die Symbole neu (braucht Pillow).

Tests: `python3 tests/sprache_test.py` prüft Spracherkennung, manuelle Wahl und deren Speicherung, dass jeder Text eine deutsche und eine englische Fassung mit gleichen Platzhaltern hat, und die Reparatur ungültiger Einstellungen (läuft auf jedem System, ohne Ton). `tests/linux_test.py` prüft Tonerkennung und Wachhalte-Stream mit PipeWire/PulseAudio; beide laufen bei jeder Version in GitHub Actions. Die übrigen Dateien in `tests/` sind manuelle Prüfungen für Windows.

| Datei | Zweck |
|---|---|
| `nopop.py` | App, Fenster (tkinter), Einstellungen, Autostart |
| `kern.py` | Wachhalte-Logik und unhörbarer Ton |
| `kern_win.py` / `kern_linux.py` | Tonerkennung und Wiedergabe (Windows-COM / PipeWire-PulseAudio) |
| `system_linux.py` | Linux-Autostart und nur eine Instanz |
| `tray.py` | Tray-Symbol über die Windows-API |
| `texte.py` | Sprachwahl und -erkennung; Texte stehen als Paare `t("Deutsch", "English")` |
| `packaging/` | Build-Skript, Setup (Inno Setup), ZIP-Installer |

Versionen baut GitHub Actions: `VERSION` erhöhen, Tag `vX.Y.Z` pushen.

## Code signing policy

Kostenlose Code-Signatur von [SignPath.io](https://about.signpath.io), Zertifikat von [SignPath Foundation](https://signpath.org)
*(Antrag läuft – aktuelle Versionen sind noch nicht signiert)*.

- Committer, Reviewer und Freigabe: [Breitmann177](https://github.com/Breitmann177)
- Jede Version wird automatisch per [GitHub Actions](.github/workflows/release.yml) aus diesem Repository gebaut und von Hand freigegeben.
- Datenschutz: siehe [PRIVACY.md](PRIVACY.md) – NoPop sendet keine Daten.

## Lizenz

[MIT](LICENSE) – frei nutzbar, veränderbar und weitergebbar.
