"""
utils/storage.py
Persistent result storage — appends uid|pass|cookie lines to a text file.
"""
import os
import platform

CONFIG_OUTPUT = (
    "/sdcard/FB_NEW"
    if platform.system().lower() == "android"
    else os.path.expanduser("~/FB_NEW")
)
RESULT_FILE = os.path.join(CONFIG_OUTPUT, "Fb_Creat.txt")

os.makedirs(CONFIG_OUTPUT, exist_ok=True)


def save_result(line: str) -> None:
    """Append one result line to the output file."""
    with open(RESULT_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def save_to(data: str, filename: str) -> None:
    """Append `data` to an arbitrary file under CONFIG_OUTPUT."""
    full_path = os.path.join(CONFIG_OUTPUT, filename)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "a", encoding="utf-8") as f:
        f.write(data + "\n")


def load_lines(path: str) -> list[str]:
    """Read non-empty lines from any text file."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [l.strip() for l in f if l.strip()]
    except Exception:
        return []
