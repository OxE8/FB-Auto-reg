import os
import platform

# ─── ANSI COLORS ───────────────────────────────────────────────────────────────
W     = '\033[97m'   # White
G     = '\033[92m'   # Green
B     = '\033[30m'   # Black
R     = '\033[91m'   # Red
V     = '\033[1;34m' # Blue (bold)
C     = '\033[1;96m' # Cyan (bold)
RESET = '\033[0m'    # Reset

# ─── OUTPUT PATH ───────────────────────────────────────────────────────────────
CONFIG_OUTPUT = (
    "/sdcard/FB_NEW"
    if platform.system().lower() == "android"
    else os.path.expanduser("~/FB_NEW")
)

# ─── NAME POOLS ────────────────────────────────────────────────────────────────
BOYS_FIRST = [
    "Abir", "Arif", "Arafat", "Asif", "Alif", "Abdullah", "Adnan",
    "Ayon", "Anik", "Arman", "Ashik", "Azim", "Bappy", "Babu",
    "Bilal", "Siam", "Shakil", "Shanto", "Sabbir", "Sadik", "Saif",
    "Salman", "Samir",
]
BOYS_LAST = [
    "Hossain", "Rahman", "Islam", "Khan", "Ahmed", "Ali",
    "Hasan", "Uddin", "Chowdhury", "Talukder", "Miah", "Sikder",
]
GIRLS_FIRST = [
    "Ayesha", "Sumaiya", "Mitu", "Sharmin", "Nusrat", "Moushumi",
    "Laboni", "Rumana", "Lamia", "Sadia", "Farzana", "Tania",
    "Shanta", "Nadia", "Salma", "Nargis", "Mim", "Jannat", "Priya",
]
GIRLS_LAST = [
    "Akter", "Begum", "Khatun", "Sultana", "Hossain", "Rahman",
    "Islam", "Khan", "Ahmed", "Ali", "Hasan",
]

# ─── DEVICE MODELS FOR UA ──────────────────────────────────────────────────────
OLD_DEVICES = [
    "SM-J200G", "SM-J210F", "SM-G532F", "SM-G570F", "SM-J701F",
    "GT-I9500", "GT-I9300", "Redmi 4A", "Redmi 5A", "Redmi Note 4",
    "Redmi Note 5", "CPH1803", "CPH1909", "Infinix X5515", "Infinix X572",
    "TECNO K7", "TECNO CX", "Nokia 2.1", "Nokia 3", "Lenovo A6000",
    "Lenovo K8", "Moto G3", "Moto E4",
]
ANDROID_VERSIONS = [
    "4.4.2", "5.1.1", "6.0.1", "7.0", "7.1.2", "8.0.0", "8.1.0", "9",
]

# ─── BD PHONE PREFIXES ─────────────────────────────────────────────────────────
BD_PREFIXES = ["017", "019", "018", "016", "015", "013", "014"]
