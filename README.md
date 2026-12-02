<p align="center">
  <img src="docs/logo.png" width="120" alt="NoPop logo">
</p>

<h1 align="center">NoPop</h1>

<p align="center">
  <b>Stops the annoying "pop" from your laptop speakers when audio starts or stops.</b><br>
  Tiny, free, open source. Lives quietly in your system tray.
</p>

<p align="center">
  <b>English</b> | <a href="README.de.md">Deutsch</a>
</p>

<p align="center">
  <a href="https://github.com/Breitmann177/NoPop/releases/latest/download/NoPop-Setup.exe"><img src="https://img.shields.io/badge/%E2%86%93%20Windows-0078D4?style=for-the-badge" alt="Download for Windows"></a>
  &nbsp;
  <a href="https://github.com/Breitmann177/NoPop/releases/latest/download/NoPop-Linux.tar.gz"><img src="https://img.shields.io/badge/%E2%86%93%20Linux-E95420?style=for-the-badge" alt="Download for Linux"></a>
</p>

<p align="center"><sub><b>Windows:</b> double-click <code>NoPop-Setup.exe</code> &nbsp;·&nbsp; <b>Linux:</b> extract → <code>./install.sh</code></sub></p>

---

## The problem

You pause a YouTube video, a friend stops talking on Discord, a song ends – and your speakers go **"pop"**.
Many laptops (Cirrus Logic, Realtek and other "smart amps") switch the speaker amplifier off a moment after the sound stops,
and switch it back on when the next sound starts. That switching is the pop.

## How NoPop fixes it

When any sound plays, NoPop keeps the speakers awake for a few minutes (you choose how long) by playing an
**inaudible** 20 Hz tone at about −70 dB. Pause and resume as much as you like – no pop.
When nothing has played for that long, NoPop lets the speakers sleep again and waits for the next sound.

> Plain digital silence is not enough: smart amps detect silence and turn off anyway. That's why NoPop uses an inaudible tone.

<p align="center">
  <img src="docs/screenshot-en.png" width="300" alt="NoPop window">
</p>

## Features

- **One button**: on / off
- **Keep awake for X minutes** after the last sound (type the number, 1–240)
- **Starts with Windows** (also on battery) – optional
- **Tray icon** lights up in your chosen color while the speakers are kept awake
- **Light on resources**: one process, ~25–45 MB RAM, ~0 % CPU while waiting
- **Private**: no internet connection, no tracking, no account. It only reads the volume level of your speaker.
- **English and German**: follows your system language, or choose *Automatic*, *Deutsch* or *English* in the settings

## Install

### Windows

**[⬇ Download NoPop-Setup.exe](https://github.com/Breitmann177/NoPop/releases/latest/download/NoPop-Setup.exe)** → double-click → done.

No admin rights, no extra software. NoPop opens and sits in the system tray (click **^** next to the clock).

**"Windows protected your PC"?** Click **More info → Run anyway**. NoPop is free and not signed with a paid
certificate; all its code is in this repository.

**Blocked by Smart App Control?** Download [NoPop-Windows.zip](https://github.com/Breitmann177/NoPop/releases/latest/download/NoPop-Windows.zip) instead,
right-click → **Extract All**, double-click **`Install.cmd`**. It only runs the official, signed Python from python.org.

### Linux

Download [NoPop-Linux.tar.gz](https://github.com/Breitmann177/NoPop/releases/latest/download/NoPop-Linux.tar.gz), extract it, open a terminal in the folder and run:

```bash
./install.sh
```

It installs for your user only (no root), adds NoPop to your app menu and starts it. If Python/Tkinter or
`pactl` are missing, it offers to install them. Works with PipeWire and PulseAudio. There is no tray icon on
Linux: closing the window keeps NoPop running, open it again from the app menu.

## Language

Open the settings (⚙) and click the value next to **Language / Sprache** to switch between **Automatic**, **Deutsch** and **English**. The window reopens with the new texts right away, and the tray menu follows immediately. The choice is saved and kept after a restart; *Automatic* returns to the system language.

- **Automatic** uses the Windows display language, or on Linux the effective locale (`LC_ALL`, `LC_MESSAGES`, `LANG`, and a `LANGUAGE` list). German for `de`, `de_DE`, `de_AT`, `de_CH` …, English for everything else – including unknown, unsupported or missing locales.
- The environment variable `NOPOP_LANG=de` or `NOPOP_LANG=en` still works and applies when the setting is *Automatic*.
- The language only changes texts. Detection, the keep-awake tone and the settings stay exactly the same.

## Settings

Settings are stored in `%APPDATA%\NoPop\einstellungen.json` (Windows) or `~/.config/NoPop/einstellungen.json` (Linux): on/off, minutes, color, language. Invalid values (for example from hand-editing) are corrected when NoPop starts; an unreadable file is kept as `einstellungen.json.defekt` instead of being overwritten.

## Uninstall

**Settings → Apps → Installed apps → NoPop → Uninstall.** This removes the program, its autostart entry,
Start menu entry and settings.

**Linux:** run `~/.local/share/nopop/uninstall.sh`.

## FAQ

**Does it drain my battery?** Barely. While waiting it uses practically no CPU. While keeping the speakers
awake, the main cost is the speaker amplifier staying on (roughly 0.2–0.5 W) – only for the minutes you set.

**It still pops when I start something after a long break.** Expected: at that moment the speakers really
were asleep. NoPop prevents the pops *between* sounds.

**Bluetooth headphones / USB audio?** NoPop follows your default playback device, so it works with them too,
but the pop problem usually only happens on built-in speakers.

## Build from source

Requires Windows 10/11 and Python 3.12 (64-bit) from python.org.

```
python nopop.py                 # run directly (uses only the standard library)
python packaging/build.py       # build dist/NoPop-<version>-windows-x64.zip
iscc /DVersion=x.y.z packaging\nopop.iss   # build dist/NoPop-Setup.exe (Inno Setup 6)
```

`logo.py` regenerates the icons (needs Pillow).

Tests: `python3 tests/sprache_test.py` checks the language detection, the manual choice and its persistence, that every text has a German and an English version with the same placeholders, and the repair of invalid settings (runs on any system, no sound). `tests/linux_test.py` checks sound detection and the keep-awake stream with PipeWire/PulseAudio; both run in GitHub Actions for every release. The other files in `tests/` are manual checks for Windows.

| File | Purpose |
|---|---|
| `nopop.py` | app, window (tkinter), settings, autostart |
| `kern.py` | keep-awake logic and the inaudible tone |
| `kern_win.py` / `kern_linux.py` | sound detection and playback (Windows COM / PipeWire-PulseAudio) |
| `system_linux.py` | Linux autostart and single instance |
| `tray.py` | tray icon via the Windows API |
| `texte.py` | language choice and detection; texts are written as `t("Deutsch", "English")` pairs |
| `packaging/` | build script, Setup (Inno Setup), ZIP installer |

Releases are built by GitHub Actions: bump `VERSION`, push a tag `vX.Y.Z`.

## Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io), certificate by [SignPath Foundation](https://signpath.org)
*(application in progress – current releases are not signed yet)*.

- Committers, reviewers and approvers: [Breitmann177](https://github.com/Breitmann177)
- Every release is built automatically by [GitHub Actions](.github/workflows/release.yml) from this repository and approved by hand.
- Privacy: see [PRIVACY.md](PRIVACY.md) – NoPop sends no data anywhere.

## License

[MIT](LICENSE) – free to use, change and share.
