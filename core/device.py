import subprocess


def _prop(key: str, fallback: str = "Unknown") -> str:
    """Read an Android system property via getprop, return fallback on failure."""
    try:
        return subprocess.check_output(
            f"getprop {key}", shell=True
        ).decode().strip() or fallback
    except Exception:
        return fallback


def get_device_info() -> dict:
    """
    Returns a dict of Android device properties used in FB API headers.
    Falls back to safe defaults when not running on Android/Termux.
    """
    android_version = _prop("ro.build.version.release", "10")
    model           = _prop("ro.product.model",          "Unknown")
    build           = _prop("ro.build.id",               "Unknown")
    fbmf            = _prop("ro.product.manufacturer",   "Unknown")
    fbbd            = _prop("ro.product.brand",          "Unknown")
    fbca            = _prop("ro.product.cpu.abilist",    "arm64-v8a").replace(",", ":")
    h               = _prop("ro.hwui.text_large_cache_height", "720")
    w               = _prop("ro.hwui.text_large_cache_width",  "1280")
    fbdm            = f"{{density=2.25,height={h},width={w}}}"

    try:
        fbcr = subprocess.check_output(
            "getprop gsm.operator.alpha", shell=True
        ).decode().split(",")[0].strip() or "ZONG"
    except Exception:
        fbcr = "ZONG"

    return {
        "android_version": android_version,
        "model":           model,
        "build":           build,
        "fblc":            "en_US",
        "fbmf":            fbmf,
        "fbbd":            fbbd,
        "fbdv":            model,
        "fbsv":            android_version,
        "fbca":            fbca,
        "fbdm":            fbdm,
        "fbcr":            fbcr,
    }
