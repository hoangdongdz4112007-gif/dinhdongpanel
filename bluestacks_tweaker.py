import ctypes
import datetime
import json
import os
import shutil
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog, ttk
import winreg

CONFIG_FILE = "presets.json"
BACKUP_ROOT = "backups"
DEFAULT_MOUSE_BACKUP = "mouse_backup.reg"

SPI_GETMOUSESPEED = 0x0070
SPI_SETMOUSESPEED = 0x0071

DEFAULT_PRESETS = {
    "Test_A_Balanced": {
        "dpi": 800,
        "sens_x": 1.0,
        "sens_y": 0.9,
        "win_speed": 10,
        "enhance_pointer_precision": False,
        "target_path": "",
        "rating": 4,
        "notes": "Mốc chuẩn để so sánh độ đầm."
    },
    "Test_B_LowSense": {
        "dpi": 400,
        "sens_x": 2.0,
        "sens_y": 1.8,
        "win_speed": 10,
        "enhance_pointer_precision": False,
        "target_path": "",
        "rating": 0,
        "notes": "Quy đổi từ Test_A sang 400 DPI."
    }
}

def timestamp_now():
    return datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

def get_windows_pointer_speed() -> int:
    speed = ctypes.c_int(10)
    ok = ctypes.windll.user32.SystemParametersInfoW(SPI_GETMOUSESPEED, 0, ctypes.byref(speed), 0)
    return max(1, min(20, int(speed.value))) if ok else 10

def set_windows_pointer_speed(speed: int):
    speed = max(1, min(20, int(speed)))
    ok = ctypes.windll.user32.SystemParametersInfoW(SPI_SETMOUSESPEED, 0, ctypes.c_void_p(speed), 3)
    if not ok:
        raise OSError("Không thể cập nhật Windows Pointer Speed.")

def load_presets():
    if not os.path.exists(CONFIG_FILE):
        save_presets(DEFAULT_PRESETS)
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    for _, p in data.items():
        p.setdefault("dpi", 800)
        p.setdefault("sens_x", 1.0)
        p.setdefault("sens_y", 1.0)
        p.setdefault("win_speed", 10)
        p.setdefault("enhance_pointer_precision", False)
        p.setdefault("target_path", "")
        p.setdefault("rating", 0)
        p.setdefault("notes", "")
    return data

def save_presets(data):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def backup_mouse_registry(path=DEFAULT_MOUSE_BACKUP):
    cmd = ["reg", "export", r"HKCU\Control Panel\Mouse", path, "/y"]
    subprocess
