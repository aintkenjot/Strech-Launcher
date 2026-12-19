# --- 1. IMPORTS & CONFIG ---
import json
import os
import subprocess
import tkinter as tk
from tkinter import filedialog
import customtkinter as ctk

SAVE_FILE = os.path.expanduser("~/stretch-gui/saved_apps.json")

RES_PRESETS = [
    "1024x768 (4:3 — Classic stretch)",
    "800x600 (4:3 — Pixelated / fast)",
    "640x480 (4:3 — Retro / super chunky)",
    "960x540 (16:9 — Low res, no stretch)",
]

# Flat monochrome palette + single muted accent
BG_BASE = "#121212"
BG_CARD = "#1a1a1a"
BG_INPUT = "#222222"
BORDER = "#2a2a2a"
TEXT_MAIN = "#e5e5e5"
TEXT_MUTED = "#888888"
ACCENT = "#3b82f6"
ACCENT_HOVER = "#2563eb"
BTN_DARK = "#262626"
BTN_DARK_HOVER = "#333333"

ctk.set_appearance_mode("dark")


# --- 2. SAVE / LOAD CUSTOM QUICK LAUNCH APPS ---
def load_saved_apps() -> dict[str, str]:
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    return data
        except (json.JSONDecodeError, OSError):
            pass
    return {}


def save_apps(apps: dict[str, str]):
    os.makedirs(os.path.dirname(SAVE_FILE), exist_ok=True)
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(apps, f, indent=2)


saved_apps = load_saved_apps()


# --- 3. CORE LOGIC ---
def set_status(text: str, dot_color: str = "#4ade80", text_color: str = TEXT_MUTED):
    status_dot.configure(text_color=dot_color)
    status_label.configure(text=text, text_color=text_color)


def build_gamescope_cmd(w: str, h: str, target_cmd: list[str]) -> list[str]:
    return [
        "gamescope",
        "-w", w.strip(),
        "-h", h.strip(),
        "-W", str(NATIVE_W),
        "-H", str(NATIVE_H),
        "-S", "stretch",
        "-f",
        "--force-grab-cursor",
        "--",
    ] + target_cmd


def get_selected_res() -> tuple[str, str] | None:
    custom = custom_entry.get().strip()
    raw = custom if custom else res_var.get().split()[0]
    try:
        w, h = raw.lower().split("x")
        return w.strip(), h.strip()
    except ValueError:
        set_status("Invalid format — use WIDTHxHEIGHT (e.g. 1024x768)", "#f59e0b", "#f59e0b")
        return None


def launch_app(target_app: str):
    parsed = get_selected_res()
    if not parsed:
        return
    w, h = parsed

    if not target_app:
        set_status("Pick a file or type a command first", "#f59e0b", "#f59e0b")
        return

    cmd = build_gamescope_cmd(w, h, target_app.split())
    try:
        subprocess.Popen(cmd)
        set_status(f"Launched {w}x{h} → {NATIVE_W}x{NATIVE_H} (stretch)", "#4ade80", TEXT_MAIN)
    except FileNotFoundError:
        set_status("Error: gamescope or app not found", "#ef4444", "#ef4444")


def browse_app():
    start_dir = os.path.expanduser("~")
    file_path = ""

    for cmd in (
        ["kdialog", "--getopenfilename", start_dir, "*.AppImage *.sh * | Apps & Executables"],
        ["zenity", "--file-selection", f"--filename={start_dir}/", "--title=Select an AppImage, script, or executable"],
    ):
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode == 0 and result.stdout.strip():
                file_path = result.stdout.strip()
            elif result.returncode == 1:
                return
            break
        except FileNotFoundError:
            continue

    if not file_path:
        file_path = filedialog.askopenfilename(
            title="Select an AppImage, script, or executable",
            initialdir=start_dir,
        )

    if file_path:
        app_entry.delete(0, "end")
        app_entry.insert(0, file_path)
        if not name_entry.get().strip():
            base = os.path.splitext(os.path.basename(file_path))[0]
            name_entry.insert(0, base)
        set_status(f"Selected: {os.path.basename(file_path)}", "#4ade80", TEXT_MAIN)


def add_to_quick_launch():
    name = name_entry.get().strip()
    path = app_entry.get().strip()
    if not name or not path:
        set_status("Enter both a name and a file/command to save", "#f59e0b", "#f59e0b")
        return

    saved_apps[name] = path
    save_apps(saved_apps)
    refresh_quick_launch()
    name_entry.delete(0, "end")
    app_entry.delete(0, "end")
    set_status(f"Saved '{name}'", "#4ade80", TEXT_MAIN)


def remove_from_quick_launch(name: str):
    if name in saved_apps:
        del saved_apps[name]
        save_apps(saved_apps)
        refresh_quick_launch()
        set_status(f"Removed '{name}'", "#4ade80", TEXT_MUTED)


def show_context_menu(event, name: str):
    menu = tk.Menu(
        app,
        tearoff=0,
        bg=BG_CARD,
        fg=TEXT_MAIN,
        activebackground="#dc2626",
        activeforeground="#ffffff",
        bd=1,
        relief="solid",
    )
    short = name if len(name) <= 20 else name[:17] + "..."
    menu.add_command(label=f"Remove '{short}'", command=lambda: remove_from_quick_launch(name))
    menu.tk_popup(event.x_root, event.y_root)


def refresh_quick_launch():
    for widget in quick_list_frame.winfo_children():
        widget.destroy()

    if not saved_apps:
        ctk.CTkLabel(
            quick_list_frame,
            text="No custom apps yet. Add one on the right →",
            font=("sans-serif", 11),
            text_color=TEXT_MUTED,
        ).pack(pady=8)
        return

    for name, path in saved_apps.items():
        short_name = name if len(name) <= 24 else name[:21] + "..."
        btn = ctk.CTkButton(
            quick_list_frame,
            text=short_name,
            command=lambda p=path: launch_app(p),
            height=34,
            corner_radius=6,
            fg_color=BTN_DARK,
            hover_color=BTN_DARK_HOVER,
            border_width=1,
            border_color=BORDER,
            text_color=TEXT_MAIN,
            anchor="w",
        )
        btn.pack(fill="x", pady=(0, 6))
        btn.bind("<Button-3>", lambda e, n=name: show_context_menu(e, n))


def copy_steam_option():
    parsed = get_selected_res()
    if not parsed:
        return
    w, h = parsed

    steam_cmd = f"gamescope -w {w} -h {h} -W {NATIVE_W} -H {NATIVE_H} -S stretch -f --force-grab-cursor -- %command%"
    app.clipboard_clear()
    app.clipboard_append(steam_cmd)
    app.update()
    set_status(f"Copied Steam launch option ({w}x{h})", "#4ade80", TEXT_MAIN)


# --- 4. GUI WINDOW SETUP ---
app = ctk.CTk(fg_color=BG_BASE)
NATIVE_W = app.winfo_screenwidth()
NATIVE_H = app.winfo_screenheight()
app.title("Stretch Launcher")
app.title("Stretch Launcher")
app.geometry("760x525")
app.resizable(False, False)
app.overrideredirect(True)


def start_drag(e):
    app._drag_x, app._drag_y = e.x, e.y


def do_drag(e):
    x = app.winfo_x() + (e.x - app._drag_x)
    y = app.winfo_y() + (e.y - app._drag_y)
    app.geometry(f"+{x}+{y}")


header_bar = ctk.CTkFrame(app, fg_color="transparent")
header_bar.pack(fill="x", padx=22, pady=(14, 10))
header_bar.bind("<Button-1>", start_drag)
header_bar.bind("<B1-Motion>", do_drag)

ctk.CTkLabel(
    header_bar,
    text="Stretch Launcher",
    font=("sans-serif", 19, "bold"),
    text_color=TEXT_MAIN,
).pack(side="left")

# Custom window controls (− and × only)
ctrl_frame = ctk.CTkFrame(header_bar, fg_color="transparent")
ctrl_frame.pack(side="right", padx=(12, 0))

for symbol, cmd, hover in [
    ("−", lambda: app.iconify(), BTN_DARK_HOVER),
    ("×", app.destroy, "#dc2626"),
]:
    ctk.CTkButton(
        ctrl_frame,
        text=symbol,
        command=cmd,
        width=28,
        height=24,
        corner_radius=4,
        fg_color="transparent",
        hover_color=hover,
        text_color=TEXT_MUTED,
        font=("sans-serif", 13),
    ).pack(side="left", padx=2)

ctk.CTkLabel(
    header_bar,
    text=f"gamescope · {NATIVE_W}x{NATIVE_H} native",
    font=("monospace", 11),
    text_color=TEXT_MUTED,
).pack(side="right")

# Main 2-column grid
grid = ctk.CTkFrame(app, fg_color="transparent")
grid.pack(fill="both", expand=True, padx=20)
grid.columnconfigure(0, weight=1)
grid.columnconfigure(1, weight=1)


# --- 5. LEFT COLUMN ---
left = ctk.CTkFrame(grid, fg_color="transparent")
left.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

step1 = ctk.CTkFrame(left, fg_color=BG_CARD, border_width=1, border_color=BORDER, corner_radius=8)
step1.pack(fill="x", pady=(0, 12))

ctk.CTkLabel(step1, text="RESOLUTION", font=("sans-serif", 11, "bold"), text_color=TEXT_MUTED).pack(
    anchor="w", padx=14, pady=(12, 6)
)

res_var = ctk.StringVar(value=RES_PRESETS[0])
ctk.CTkOptionMenu(
    step1,
    variable=res_var,
    values=RES_PRESETS,
    height=34,
    corner_radius=6,
    fg_color=BG_INPUT,
    button_color=BTN_DARK,
    button_hover_color=BTN_DARK_HOVER,
    dropdown_fg_color=BG_CARD,
    dropdown_hover_color=BTN_DARK_HOVER,
    text_color=TEXT_MAIN,
).pack(fill="x", padx=14, pady=(0, 8))

custom_entry = ctk.CTkEntry(
    step1,
    placeholder_text="Custom (e.g. 900x768)",
    height=34,
    corner_radius=6,
    fg_color=BG_INPUT,
    border_width=1,
    border_color=BORDER,
    text_color=TEXT_MAIN,
)
custom_entry.pack(fill="x", padx=14, pady=(0, 14))

step2 = ctk.CTkFrame(left, fg_color=BG_CARD, border_width=1, border_color=BORDER, corner_radius=8)
step2.pack(fill="x")

ctk.CTkLabel(step2, text="QUICK LAUNCH", font=("sans-serif", 11, "bold"), text_color=TEXT_MUTED).pack(
    anchor="w", padx=14, pady=(12, 2)
)
ctk.CTkLabel(
    step2,
    text="Right-click custom apps to remove.",
    font=("sans-serif", 11),
    text_color=TEXT_MUTED,
).pack(anchor="w", padx=14, pady=(0, 8))

# Pinned CachyOS Hello button
ctk.CTkButton(
    step2,
    text="CachyOS Hello (Test)",
    command=lambda: launch_app("cachyos-hello"),
    height=34,
    corner_radius=6,
    fg_color=BTN_DARK,
    hover_color=BTN_DARK_HOVER,
    border_width=1,
    border_color="#3f3f46",
    text_color=TEXT_MAIN,
    anchor="w",
).pack(fill="x", padx=14, pady=(0, 8))

quick_list_frame = ctk.CTkFrame(step2, fg_color="transparent")
quick_list_frame.pack(fill="x", padx=14, pady=(0, 10))
refresh_quick_launch()

# --- 6. RIGHT COLUMN ---
right = ctk.CTkFrame(grid, fg_color="transparent")
right.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

step3 = ctk.CTkFrame(right, fg_color=BG_CARD, border_width=1, border_color=BORDER, corner_radius=8)
step3.pack(fill="x", pady=(0, 12))

ctk.CTkLabel(step3, text="LAUNCH OR ADD APP", font=("sans-serif", 11, "bold"), text_color=TEXT_MUTED).pack(
    anchor="w", padx=14, pady=(12, 6)
)

pick_row = ctk.CTkFrame(step3, fg_color="transparent")
pick_row.pack(fill="x", padx=14, pady=(0, 8))

app_entry = ctk.CTkEntry(
    pick_row,
    placeholder_text="File path or command...",
    height=34,
    corner_radius=6,
    fg_color=BG_INPUT,
    border_width=1,
    border_color=BORDER,
    text_color=TEXT_MAIN,
)
app_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

ctk.CTkButton(
    pick_row,
    text="Browse",
    command=browse_app,
    width=82,
    height=34,
    corner_radius=6,
    fg_color=BTN_DARK,
    hover_color=BTN_DARK_HOVER,
    border_width=1,
    border_color=BORDER,
    text_color=TEXT_MAIN,
).pack(side="left")

name_entry = ctk.CTkEntry(
    step3,
    placeholder_text="Button name (for Quick Launch)",
    height=34,
    corner_radius=6,
    fg_color=BG_INPUT,
    border_width=1,
    border_color=BORDER,
    text_color=TEXT_MAIN,
)
name_entry.pack(fill="x", padx=14, pady=(0, 10))

btn_row = ctk.CTkFrame(step3, fg_color="transparent")
btn_row.pack(fill="x", padx=14, pady=(0, 14))

ctk.CTkButton(
    btn_row,
    text="Launch",
    command=lambda: launch_app(app_entry.get().strip()),
    height=36,
    corner_radius=6,
    fg_color=ACCENT,
    hover_color=ACCENT_HOVER,
    text_color="#ffffff",
).pack(side="left", fill="x", expand=True, padx=(0, 8))

ctk.CTkButton(
    btn_row,
    text="+ Save",
    command=add_to_quick_launch,
    height=36,
    corner_radius=6,
    fg_color="transparent",
    hover_color=BTN_DARK_HOVER,
    border_width=1,
    border_color=BORDER,
    text_color=TEXT_MAIN,
).pack(side="left", fill="x", expand=True)

step4 = ctk.CTkFrame(right, fg_color=BG_CARD, border_width=1, border_color=BORDER, corner_radius=8)
step4.pack(fill="x")

ctk.CTkLabel(step4, text="STEAM", font=("sans-serif", 11, "bold"), text_color=TEXT_MUTED).pack(
    anchor="w", padx=14, pady=(12, 2)
)
ctk.CTkLabel(
    step4,
    text="Paste into Steam → Properties → Launch Options.",
    font=("sans-serif", 11),
    text_color=TEXT_MUTED,
    wraplength=310,
    justify="left",
).pack(anchor="w", padx=14, pady=(0, 8))

ctk.CTkButton(
    step4,
    text="Copy Steam Launch Option",
    command=copy_steam_option,
    height=36,
    corner_radius=6,
    fg_color=BTN_DARK,
    hover_color=BTN_DARK_HOVER,
    border_width=1,
    border_color=BORDER,
    text_color=TEXT_MAIN,
).pack(fill="x", padx=14, pady=(0, 14))


# --- 7. STATUS BAR ---
status_bar = ctk.CTkFrame(app, fg_color="transparent")
status_bar.pack(side="bottom", fill="x", padx=22, pady=(6, 12))

status_dot = ctk.CTkLabel(
    status_bar,
    text="●",
    font=("sans-serif", 10),
    text_color="#4ade80",
)
status_dot.pack(side="left", padx=(0, 6))

status_label = ctk.CTkLabel(
    status_bar,
    text="Ready",
    font=("monospace", 11),
    text_color=TEXT_MUTED,
    anchor="w",
)
status_label.pack(side="left")

app.mainloop()
