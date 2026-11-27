#!/usr/bin/env python3
"""
FB Creator — entry point.
Run:  python main.py
"""
import os
import logging

logging.basicConfig(
    level=logging.INFO,
    filename="app.log",
    format="%(asctime)s - %(levelname)s - %(message)s",
)

os.system("clear" if os.name == "posix" else "cls")

from ui.menu import main_menu  # noqa: E402  (import after clear)

if __name__ == "__main__":
    main_menu()
