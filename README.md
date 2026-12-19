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

## Interface & Feature Tour

<p align="center">
  <img src="pictures/preview.png" alt="Stretch Launcher Feature Tour" width="800"/>
</p>

Here is how each section of the app works:

1. **Resolution Selector**
   - Pick classic stretched presets like `1024x768 (4:3)` or `800x600`.
   - Type any custom resolution (e.g., `900x768`) in the custom box.

2. **Launch or Add App**
   - Click **Browse** to pick a game executable or script, or type a command directly.
   - Give it a custom button name and click **+ Save** to add it to Quick Launch.

3. **Quick Launch**
   - Launch saved games in 1 click using your selected resolution.
   - Saved locally in `saved_apps.json` — right-click any custom app to remove it.

4. **Steam Integration**
   - Click **Copy Steam Launch Option** to grab the exact `gamescope` args for Steam → Properties → Launch Options.

5. **Status Bar**
   - Shows gamescope state, native monitor resolution (`1366x768 native`), and ready status.

---

## Quick Start (Standalone Binary)
Download `stretch_gui` from the [Latest Release (v0.5.0)](https://github.com/aintkenjot/Strech-Launcher/releases/latest), then run:

    cd ~/Downloads
    chmod +x stretch_gui
    ./stretch_gui

*(Tip: After running `chmod +x`, you can also just double-click `stretch_gui` in your file manager.)*

---

## Add to App Menu (Super Key)
To make Stretch Launcher show up in your app launcher (Hyprland, GNOME, KDE, etc.), create a `.desktop` shortcut:

    cat << EOF > ~/.local/share/applications/stretch-launcher.desktop
    [Desktop Entry]
    Name=Stretch Launcher
    Comment=Minimal gamescope GUI launcher for stretched resolution
    Exec=$HOME/Strech-Launcher/stretch-gui/venv/bin/python $HOME/Strech-Launcher/stretch-gui/stretch_gui.py
    Icon=$HOME/Strech-Launcher/stretch-gui/icon.png
    Terminal=false
    Type=Application
    Categories=Game;Utility;
    EOF

*(If you're using the standalone binary instead of Python, replace the `Exec=` line with the path to your `stretch_gui` file, like `/home/yourname/Downloads/stretch_gui`.)*

---

## Running from Source

    git clone https://github.com/aintkenjot/Strech-Launcher.git
    cd Strech-Launcher/stretch-gui
    python -m venv venv
    ./venv/bin/pip install customtkinter
    ./venv/bin/python stretch_gui.py

---

## Requirements
- Linux (tested on CachyOS / Arch Linux)
- [gamescope](https://github.com/ValveSoftware/gamescope) installed
