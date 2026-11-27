import random
from config.constants import OLD_DEVICES, ANDROID_VERSIONS


def _make_ua_pool(size: int = 10_000) -> list[str]:
    """
    Generate `size` random mobile user-agents covering 10 browser variants:
    Chrome, AOSP WebView, Firefox, Samsung, UC, Opera, Yandex,
    Phoenix, QQ, Dolfin.
    """
    pool: list[str] = []

    for _ in range(size):
        android   = random.choice(ANDROID_VERSIONS)
        device    = random.choice(OLD_DEVICES)
        bver      = random.randrange(48, 91)
        build     = random.randrange(1000, 9999)
        patch     = random.randrange(10, 150)
        sym1      = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        sym2      = random.randrange(1, 999)
        sym3      = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        bid       = f"{sym1}{sym2}{sym3}"

        variants = [
            # Chrome
            (f"Mozilla/5.0 (Linux; Android {android}; {device} Build/{bid}) "
             f"AppleWebKit/537.36 (KHTML, like Gecko) "
             f"Chrome/{bver}.0.{build}.{patch} Mobile Safari/537.36"),
            # AOSP WebView
            (f"Mozilla/5.0 (Linux; U; Android {android}; en-us; "
             f"{device} Build/{bid}) AppleWebKit/534.30 (KHTML, like Gecko) "
             f"Version/4.0 Mobile Safari/534.30"),
            # Firefox
            (f"Mozilla/5.0 (Linux; Android {android}; {device}) "
             f"Gecko/20100101 Firefox/{bver}.0"),
            # Samsung Browser
            (f"Mozilla/5.0 (Linux; Android {android}; {device}) "
             f"AppleWebKit/537.36 (KHTML, like Gecko) "
             f"SamsungBrowser/9.2 Chrome/{bver}.0.{build}.{patch} Mobile Safari/537.36"),
            # UC Browser
            (f"Mozilla/5.0 (Linux; Android {android}; {device}) "
             f"AppleWebKit/537.36 (KHTML, like Gecko) "
             f"UCBrowser/12.13.{build}.{patch} Mobile Safari/537.36"),
            # Opera
            (f"Mozilla/5.0 (Linux; Android {android}; {device}) "
             f"AppleWebKit/537.36 (KHTML, like Gecko) "
             f"OPR/{bver}.0.{build}.{patch} Mobile Safari/537.36"),
            # Yandex
            (f"Mozilla/5.0 (Linux; Android {android}; {device}) "
             f"AppleWebKit/537.36 (KHTML, like Gecko) "
             f"YaBrowser/19.9.{build}.{patch} Mobile Safari/537.36"),
            # Phoenix
            (f"Mozilla/5.0 (Linux; Android {android}; {device}) "
             f"AppleWebKit/537.36 (KHTML, like Gecko) "
             f"Phoenix/{bver}.0.{build}.{patch} Mobile Safari/537.36"),
            # QQ Browser
            (f"Mozilla/5.0 (Linux; Android {android}; {device}) "
             f"AppleWebKit/537.36 (KHTML, like Gecko) "
             f"QQBrowser/{bver}.0.{build}.{patch} Mobile Safari/537.36"),
            # Dolfin
            (f"Mozilla/5.0 (Linux; Android {android}; {device}) "
             f"AppleWebKit/537.36 (KHTML, like Gecko) "
             f"Dolfin/{bver}.0.{build}.{patch} Mobile Safari/537.36"),
        ]

        pool.append(random.choice(variants))

    return pool


# Module-level pool — built once on import
UA_POOL: list[str] = _make_ua_pool()


def random_ua() -> str:
    return random.choice(UA_POOL)
