# Stretch Launcher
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
