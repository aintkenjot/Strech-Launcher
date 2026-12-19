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

---

## 📸 Interface & Feature Tour

<p align="center">
  <img src="pictures/preview.png" alt="Stretch Launcher Feature Tour" width="800"/>
</p>

Here is how each section of the application works:

1. **Resolution Selector**
   - **Preset Dropdown**: Instantly pick standard stretched aspect ratios such as **1024×768 (4:3 Classic Stretch)** or 800×600.
   - **Custom Resolution Input**: Manually type in any specific resolution (e.g., `900x768`) to stretch exactly how you like.

2. **Launch or Add App**
   - **Browse**: Find your game executable or script easily with a file picker.
   - **Custom Commands**: Type direct commands or paths directly into the input field.
   - **Quick Launch Naming**: Give your game a custom button name before saving.

3. **Quick Launch**
   - **1-Click Launch**: Launches your saved games immediately using your selected resolution.
   - **Local Storage**: Automatically saves games to `saved_apps.json` so they're waiting for you next time.
   - **Management**: Right-click any custom app entry to remove it from the list.

4. **Steam Integration**
   - **Launch Options Generator**: Generates the exact `gamescope` parameters needed for Steam.
   - **Copy Button**: Copies the arguments to your clipboard so you can paste them straight into Steam → Properties → Launch Options.

5. **Status Bar**
   - **Real-Time Indicators**: Shows whether Gamescope is active, native monitor resolution detection (`1366x768 native`), and readiness status.

---

## ⚡ Quick Start (Standalone Binary)
Download `stretch_gui` from the [Latest Release (v0.5.0)](https://github.com/aintkenjot/Strech-Launcher/releases/latest), then run:

    cd ~/Downloads
    chmod +x stretch_gui
    ./stretch_gui

*(Tip: After making it executable, you can also just double-click `stretch_gui` in your file manager.)*

---

## Running from Source

    git clone [https://github.com/aintkenjot/Strech-Launcher.git](https://github.com/aintkenjot/Strech-Launcher.git)
    cd Strech-Launcher/stretch-gui
    python -m venv venv
    ./venv/bin/pip install customtkinter
    ./venv/bin/python stretch_gui.py

---

## Requirements
- Linux (tested on CachyOS / Arch Linux)
- [gamescope](https://github.com/ValveSoftware/gamescope) installed
