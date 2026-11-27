"""
ui/banner.py
Terminal UI helpers: banner, separator line, clear screen.
"""
import os
from config.constants import G, W


LOGO = r"""
 ███████╗██████╗      ████████╗ ██████╗  ██████╗ ██╗
 ██╔════╝██╔══██╗        ╚══██╔╝██╔═══██╗██╔═══██╗██║
 █████╗  ██████╔╝           ██║ ██║   ██║██║   ██║██║
 ██╔══╝  ██╔══██╗           ██║ ██║   ██║██║   ██║██║
 ██║     ██████╔╝           ██║ ╚██████╔╝╚██████╔╝███████╗
 ╚═╝     ╚═════╝            ╚═╝  ╚═════╝  ╚═════╝ ╚══════╝
"""


def clear_screen() -> None:
    os.system("clear" if os.name == "posix" else "cls")


def banner() -> None:
    clear_screen()
    print(G + LOGO)
    linex()


def linex() -> None:
    print(f"{W}───────────────────────────────────{G}")
