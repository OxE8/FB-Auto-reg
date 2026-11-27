"""
ui/menu.py
Interactive terminal menus for account creation workflow.
"""
import sys
import time
import random
from collections import deque
from datetime import datetime

from config.constants import (
    W, G, R, V, C, B,
    BOYS_FIRST, BOYS_LAST,
    GIRLS_FIRST, GIRLS_LAST,
)
from core.account import register_account
from core.proxy import ProxyPool
from ui.banner import banner, linex
from utils.generator import ilx_email, number_gen
from utils.storage import load_lines


# ─── PROXY POOL (shared across the session) ───────────────────────────────────
_proxy_pool = ProxyPool()


def _choose_input_source() -> tuple[str, deque | None]:
    """
    Let the user pick how to supply phone/email.
    Returns (mode, deque_of_numbers_or_None).
    """
    banner()
    print(f"{W} ({G}01{W}) {V}{G}Sim Number From File")
    print(f"{W} ({G}02{W}) {V}{G}Temp Email")
    print(f"{W} ({G}03{W}) {V}{G}Temp Number")
    linex()
    choice = input(f"{W} ╰─➤ {G}SELECT OPTION {W}➢ {G}").strip()

    if choice == "1":
        path = input(f" {W}─➤ {G}Enter Number File Path {W}:{G} ").strip()
        lines = load_lines(path)
        if not lines:
            print(f"{W} ╰─➤ {R}No numbers found in file!")
            return "1", deque()
        return "1", deque(lines)
    elif choice == "2":
        return "2", None
    elif choice == "3":
        return "3", None
    else:
        print(f"{W} ╰─➤ {R}Invalid choice!")
        return "", None


def _get_phone(mode: str, pool: deque | None) -> str | None:
    """Pop or generate the next phone/email."""
    if mode == "1":
        if pool:
            return pool.popleft()
        return None   # exhausted
    elif mode == "2":
        return ilx_email()
    elif mode == "3":
        return number_gen()
    return None


def run_create_flow() -> None:
    """Main account-creation workflow."""
    input_mode, number_pool = _choose_input_source()
    if not input_mode:
        return

    # ── Gender ────────────────────────────────────────────────────────────────
    banner()
    print(f"{W} ({G}01{W}) {V}{G}Boy Name")
    print(f"{W} ({G}02{W}) {V}{G}Girl Name")
    linex()
    gender = input(f"{W} ╰─➤ {G}SELECT OPTION {W}➢ {G}").strip()
    if gender not in ("1", "2"):
        print(f"{W} ╰─➤ {R}Invalid gender choice!")
        return

    # ── Password ──────────────────────────────────────────────────────────────
    banner()
    print(f"{W} ({G}01{W}) {V}{G}Auto Name Password {W}({R}Best{W})")
    print(f"{W} ({G}02{W}) {V}{G}Custom Password")
    linex()
    pw_choice  = input(f"{W} ╰─➤ {G}SELECT OPTION {W}➢ {G}").strip()
    custom_pw  = None
    if pw_choice == "2":
        custom_pw = input(f"{W} ╰─➤ {G}Enter Password : ").strip()

    # ── Show details? ─────────────────────────────────────────────────────────
    banner()
    print(f" {W}─➤ {G}Do you want to show details? Y/N")
    linex()
    show = input(f"{W} ╰─➤ {G}SELECT OPTION {W}➢ {G}").strip().lower()

    # ── Count ─────────────────────────────────────────────────────────────────
    banner()
    try:
        total = int(input(f"{W} ╰─➤ {G}How Many Accounts: "))
    except ValueError:
        print(f"{W} ╰─➤ {R}Invalid number!")
        return

    # ── Load proxies in background ────────────────────────────────────────────
    _proxy_pool.load()

    banner()
    print(f"  {W}─➤ {G}Starting Process{W}.{G}.{R}.{W}.{G}.{R}.")
    print(f"  {W}─➤ {G}Total Account Create{W} : {R}{total}")
    linex()

    oks: list[str] = []
    cps: list[str] = []
    spinner = ["|", "/", "-", "\\"]

    for i in range(total):
        current = i + 1
        spin    = spinner[i % 4]
        sys.stdout.write(
            f"\r{W} ─➤ {C}{spin} {G}{current}{W}/{G}{total} "
            f"{W}• {G}OK{W}:{G}{len(oks)} {W}• {R}CP{W}:{R}{len(cps)}{B} "
        )
        sys.stdout.flush()

        # Names
        if gender == "1":
            firstname, lastname, sex = (
                random.choice(BOYS_FIRST),
                random.choice(BOYS_LAST),
                "2",
            )
        else:
            firstname, lastname, sex = (
                random.choice(GIRLS_FIRST),
                random.choice(GIRLS_LAST),
                "1",
            )

        # Phone/email
        phone = _get_phone(input_mode, number_pool)
        if phone is None:
            print(f" {W}─➤ {R}Number list exhausted!{W}")
            break

        # Password
        if pw_choice == "1":
            password = f"{firstname}@{datetime.now().day}"
        else:
            password = custom_pw  # type: ignore[assignment]

        # Register
        result = register_account(
            firstname=firstname,
            lastname=lastname,
            phone=phone,
            password=password,
            sex=sex,
            proxy_pool=_proxy_pool if _proxy_pool.count else None,
        )

        if result["status"] == "ok":
            uid    = result["uid"]
            cookie = result["cookie"]
            oks.append(uid)
            if show == "y":
                gender_text = "Male" if gender == "1" else "Female"
                print(f"\r{W}╭─────────────────────────────────────────────────╮")
                print(f"\r{W}│ {W}─➤ {G}Name   {W}➢ {G}{firstname} {lastname}")
                print(f"\r{W}│ {W}─➤ {G}Number {W}➢ {G}{phone}")
                print(f"\r{W}│ {W}─➤ {G}Gender {W}➢ {G}{gender_text}")
                print(f"\r{W}│ {W}─➤ {G}Uid    {W}➢ {G}{uid}")
                print(f"\r{W}│ {W}─➤ {G}Pass   {W}➢ {R}{password}")
                print(f"\r{W}├─────────────────────────────────────────────────┤")
                print(f"\r{W}│ {W}─➤ {G}Data   {W}➢ {G}{uid}{W}|{G}{password}{W}|{G}{cookie}")
                print(f"\r{W}╰─────────────────────────────────────────────────╯")
            else:
                print(f"\r  {W}─➤ {G}[FB~OK] {uid} | {password}")
                linex()

        elif result["status"] == "checkpoint":
            uid = result["uid"]
            cps.append(uid)
            print(f"\r{R}FB {W}-{R}[CP] {uid}|{password}")

        time.sleep(1)

    print()
    linex()
    print(f" {W}─➤ {G}Process completed")
    print(f" {W}─➤ {G}Total OK {W}: {G}{len(oks)}")
    print(f" {W}─➤ {G}Total CP {W}: {R}{len(cps)}")
    linex()
    sys.exit(f"{W} ╰─➤ {G}Done.{R}!{W}")


def main_menu() -> None:
    """Top-level menu loop."""
    while True:
        banner()
        print(f"{W} [{G}01{W}] {V}{G}Auto FB Create")
        linex()
        choice = input(f"{W} ╰─➤ {G}SELECT OPTION {W}➢ {G}").strip()
        if choice == "1":
            run_create_flow()
        else:
            print(f"{W} ╰─➤ {R}Invalid choice!")
            input(f"{W} ╰─➤ {G}Press Enter to continue ")
