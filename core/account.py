"""
core/account.py
Facebook account registration via m.facebook.com/reg.
"""
import re
import time
import random
import requests

from core.useragent import random_ua
from core.proxy import ProxyPool
from utils.storage import save_result


REG_URL    = "https://m.facebook.com/reg"
SUBMIT_URL = "https://m.facebook.com/reg/submit/"

_BASE_HEADERS = {
    "Host":                    "m.facebook.com",
    "accept-encoding":         "gzip, deflate",
    "sec-ch-ua-mobile":        "?1",
    "sec-ch-ua-platform":      "Android",
    "sec-fetch-dest":          "document",
    "sec-fetch-mode":          "navigate",
    "sec-fetch-site":          "same-origin",
    "sec-fetch-user":          "?1",
    "upgrade-insecure-requests": "1",
}


def _extract(pattern: str, text: str) -> str:
    m = re.search(pattern, text)
    if not m:
        raise ValueError(f"Pattern not found: {pattern!r}")
    return m.group(1)


def register_account(
    firstname:  str,
    lastname:   str,
    phone:      str,
    password:   str,
    sex:        str,       # "1" = female, "2" = male
    proxy_pool: ProxyPool | None = None,
) -> dict:
    """
    Attempt one FB account registration.

    Returns:
        {"status": "ok",         "uid": ..., "cookie": ...}
        {"status": "checkpoint", "uid": ...}
        {"status": "error",      "reason": ...}
    """
    ua  = random_ua()
    ses = requests.Session()

    proxy = proxy_pool.get() if proxy_pool else None
    if proxy:
        ses.proxies.update(proxy)

    headers = {**_BASE_HEADERS, "User-Agent": ua}

    # ── GET registration page ──────────────────────────────────────────────────
    try:
        resp = ses.get(REG_URL, headers=headers, timeout=20)
    except requests.RequestException as e:
        return {"status": "error", "reason": str(e)}

    # ── Extract CSRF tokens ────────────────────────────────────────────────────
    try:
        dtsg   = _extract(r'"dtsg":\{"token":"(.*?)"', resp.text)
        jazoest = _extract(r'"jazoest", "(\d+)",',      resp.text)
        lsd    = _extract(r'"token":"(.*?)"',            resp.text)
    except ValueError as e:
        return {"status": "error", "reason": f"Token parse failed: {e}"}

    # ── Build payload ──────────────────────────────────────────────────────────
    enc_pass = f"#PWD_BROWSER:0:{int(time.time())}:{password}"
    payload  = {
        "firstname":          firstname,
        "lastname":           lastname,
        "birthday_day":       str(random.randint(15, 25)),
        "birthday_month":     str(random.randint(5, 10)),
        "birthday_year":      str(random.randint(1985, 1995)),
        "reg_email__":        phone,
        "sex":                sex,
        "ccp":                "2",
        "encpass":            enc_pass,
        "submit":             "Sign Up",
        "submission_request": "true",
        "fb_dtsg":            dtsg,
        "jazoest":            jazoest,
        "lsd":                lsd,
        "ns":                 "1",
    }

    # ── POST submit ────────────────────────────────────────────────────────────
    try:
        ses.post(SUBMIT_URL, data=payload, headers=headers, timeout=20)
    except requests.RequestException as e:
        return {"status": "error", "reason": str(e)}

    cookies = ses.cookies.get_dict()

    if "c_user" in cookies:
        uid    = cookies["c_user"]
        cookie = ";".join(f"{k}={v}" for k, v in cookies.items())
        save_result(f"{uid}|{password}|{cookie}")
        return {"status": "ok", "uid": uid, "cookie": cookie, "password": password}

    if "checkpoint" in cookies:
        uid = cookies.get("c_user", "unknown")
        return {"status": "checkpoint", "uid": uid}

    return {"status": "error", "reason": "No c_user or checkpoint in cookies"}
