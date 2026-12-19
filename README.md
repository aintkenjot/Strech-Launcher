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

## Requirements
- Python 3
- `gamescope`
- `customtkinter` (`pip install customtkinter` or your distro package)
- Optional: `kdialog` or `zenity` for native file pickers (falls back to `tkinter`)

## Usage
```bash
python stretch_gui.py
