"""
utils/generator.py
Random credential generators: password, BD phone number, temp email.
"""
import re
import random
from faker import Faker
from config.constants import BD_PREFIXES

_fake = Faker()


def get_pass() -> str:
    """Generate a strong random password (~12–18 chars, mixed types)."""
    name_part   = "".join(random.choices("abcdefghijklmnopqrstuvwxyz", k=random.randint(5, 7)))
    name_part   = name_part.capitalize() if random.choice([True, False]) else name_part
    symbol_part = "".join(random.choices("!@#$%^&*()_+=", k=random.randint(2, 3)))
    digit_part  = "".join(random.choices("0123456789",    k=random.randint(2, 4)))
    end_part    = "".join(random.choices("abcdefghijklmnopqrstuvwxyz", k=random.randint(2, 4)))
    upper_part  = "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=random.randint(1, 2)))
    parts = [name_part, symbol_part, digit_part, end_part, upper_part]
    random.shuffle(parts)
    return "".join(parts)


def number_gen() -> str:
    """Return a random Bangladeshi mobile number in +88XXXXXXXXXXX format."""
    prefix = random.choice(BD_PREFIXES)
    suffix = "".join(random.choices("0123456789", k=8))
    return f"+88{prefix}{suffix}"


def ilx_email() -> str:
    """Return a plausible-looking Gmail address using Faker names."""
    name     = _fake.first_name() + _fake.last_name()
    username = re.sub(r"[^a-zA-Z]", "", name).lower()
    number   = random.randint(1000, 9999)
    return f"{username}{number}@gmail.com"
