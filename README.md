# Stretch Launcher
<div align="center">
 
  <img src="stretch-gui/icon.png" alt="Stretch Launcher Logo" width="160"/>

  <h1>Stretch Launcher</h1>

  <p>
    <strong>Minimal gamescope GUI launcher for stretched resolution on Linux.</strong><br>
    Pick your game, set your resolution, and stretch to full screen without terminal commands.<br>
    Fast, lightweight, offline, and native on CachyOS, Arch Linux, and more.
  </p>

  <p>
    <a href="https://github.com/aintkenjot/Strech-Launcher/releases/latest">
      <img src="https://img.shields.io/github/v/release/aintkenjot/Strech-Launcher?style=flat-square&color=2ea44f&label=latest" alt="Latest Release"/>
    </a>
    <img src="https://img.shields.io/badge/platform-Linux%20%7C%20CachyOS%20%2F%20Arch-blue?style=flat-square" alt="Platform"/>
    <img src="https://img.shields.io/badge/wrapper-gamescope-6f42c1?style=flat-square" alt="Gamescope"/>
    <img src="https://img.shields.io/badge/python-CustomTkinter-1f6feb?style=flat-square" alt="CustomTkinter"/>
    <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="MIT License"/>
  </p>
</div>

Initial commit
Minimal flat-monochrome GUI wrapper for `gamescope` stretched resolution on Linux.

Built and tested on CachyOS / Hyprland. Auto-detects native screen resolution and saves custom quick-launch apps locally.

---

## Features
- **No terminal commands** — pick your game, pick your resolution, and launch.
- **Gamescope wrapper** — runs games in crisp stretched resolution without black bars.
- **Saved apps list** — remembers your favorite games locally in `saved_apps.json`.
- **Standalone binary** — download and run directly from Releases without setting up Python.

---

## Requirements
- Linux (tested on CachyOS / Arch Linux)
- [`gamescope`](https://github.com/ValveSoftware/gamescope) installed

---

## Quick Start (Standalone Binary)
1. Download `stretch_gui` from the [**Latest Release (v0.5.0)**](https://github.com/aintkenjot/Strech-Launcher/releases/latest).
2. Open a terminal in your `Downloads` folder:
   ```bash
   cd ~/Downloads
   
3. Make it executable and run it:

chmod +x stretch_gui
./stretch_gui

Running from Source
git clone [https://github.com/aintkenjot/Strech-Launcher.git](https://github.com/aintkenjot/Strech-Launcher.git)
cd Strech-Launcher
python -m venv venv
./venv/bin/pip install customtkinter
./venv/bin/python stretch_gui.py
Contributing / Issues

Found a bug or want a feature? Open an Issue or pull request.

You can also add a `.gitignore` file directly on GitHub (**Add file → Create new file**, name it `.gitignore`) with:
```gitignore
venv/
build/
dist/
*.spec
*.save
saved_apps.json
__pycache__/
