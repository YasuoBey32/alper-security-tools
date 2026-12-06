#!/usr/bin/env python3
"""
AlperLib - Alper araclari icin ortak yardimcilar.
Renk, zaman damgasi ve rapor kaydetme fonksiyonlari burada toplanir.
Sadece kendi sistemlerinde / izinli hedeflerde kullan.
"""

import json
import os
import random
import sys
import time
from datetime import datetime

# Terminal ANSI renkleri. Renk desteklemeyen ortamda otomatik kapanir.
_TTY = sys.stdout.isatty() and os.environ.get("NO_COLOR") is None


class C:
    RESET = "\033[0m" if _TTY else ""
    BOLD = "\033[1m" if _TTY else ""
    DIM = "\033[2m" if _TTY else ""
    RED = "\033[91m" if _TTY else ""
    GREEN = "\033[92m" if _TTY else ""
    YELLOW = "\033[93m" if _TTY else ""
    BLUE = "\033[94m" if _TTY else ""
    CYAN = "\033[96m" if _TTY else ""
    GRAY = "\033[90m" if _TTY else ""


def ok(msg):
    print(f"{C.GREEN}[+]{C.RESET} {msg}")


def info(msg):
    print(f"{C.CYAN}[*]{C.RESET} {msg}")


def warn(msg):
    print(f"{C.YELLOW}[i]{C.RESET} {msg}")


def err(msg):
    print(f"{C.RED}[!]{C.RESET} {msg}")


def head(msg):
    print(f"\n{C.BOLD}{C.BLUE}[+] {msg}{C.RESET}")


def banner(text):
    print(f"{C.GREEN}{text}{C.RESET}")


def now_tag():
    return datetime.now().strftime("%Y%m%d-%H%M%S")


# ---------------------------------------------------------------------------
# Hacker estetigi: yaziyormus gibi akan cikti, matrix efekti, cerceveli banner
# ---------------------------------------------------------------------------

def _fast():
    """Testlerde / boru hatlarinda efektleri atla."""
    return (not _TTY) or os.environ.get("ALPER_FAST") == "1"


def typeout(text, delay=0.012, color=C.GREEN):
    """Metni harf harf, terminale yaziliyormus gibi bastirir."""
    if _fast():
        print(f"{color}{text}{C.RESET}")
        return
    for ch in text:
        sys.stdout.write(f"{color}{ch}{C.RESET}")
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write("\n")


def matrix_rain(lines=10, width=60, speed=0.03):
    """Kisa bir 'matrix yagmuru' acilis efekti."""
    if _fast():
        return
    chars = "01</>#$%&*+=?абвг日ァイウ"
    for _ in range(lines):
        row = "".join(random.choice(chars) for _ in range(width))
        print(f"{C.GREEN}{C.DIM}{row}{C.RESET}")
        time.sleep(speed)


def hacker_banner(ascii_art, subtitle=""):
    """ASCII banner'i neon ye\u015fil cerceve icinde, hacker havasinda bastirir."""
    banner(ascii_art)
    if subtitle:
        print(f"{C.CYAN}{C.BOLD}        >> {subtitle} <<{C.RESET}")
    print(f"{C.GRAY}{'-' * 60}{C.RESET}")


def boot(name):
    """Her aracin basinda calisan kisa 'sisteme baglaniliyor' acilisi."""
    if _fast():
        banner(f"[ {name} ]")
        return
    seq = [
        ("cekirdek modulleri yukleniyor", True),
        ("ag arayuzleri hazirlaniyor", True),
        (f"{name} motoru baslatiliyor", True),
    ]
    for msg, good in seq:
        sys.stdout.write(f"{C.GRAY}[ .. ] {msg}{C.RESET}\r")
        sys.stdout.flush()
        time.sleep(0.18)
        tag = f"{C.GREEN}[ OK ]{C.RESET}" if good else f"{C.RED}[FAIL]{C.RESET}"
        print(f"{tag} {C.DIM}{msg}{C.RESET}")
    print()


def save_report(tool, target, data, fmt="json", out_dir="raporlar"):
    """Sonuclari raporlar/ klasorune JSON ya da TXT olarak kaydeder."""
    os.makedirs(out_dir, exist_ok=True)
    safe = "".join(c if c.isalnum() or c in ".-_" else "_" for c in str(target))[:40]
    base = f"{tool}_{safe}_{now_tag()}"
    if fmt == "json":
        path = os.path.join(out_dir, base + ".json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"tool": tool, "target": target,
                       "zaman": datetime.now().isoformat(timespec="seconds"),
                       "sonuc": data}, f, ensure_ascii=False, indent=2)
    else:
        path = os.path.join(out_dir, base + ".txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"# {tool} - {target} - {datetime.now():%Y-%m-%d %H:%M:%S}\n\n")
            if isinstance(data, (list, tuple)):
                for row in data:
                    f.write(str(row) + "\n")
            elif isinstance(data, dict):
                for k, v in data.items():
                    f.write(f"{k}: {v}\n")
            else:
                f.write(str(data) + "\n")
    ok(f"Rapor kaydedildi: {C.BOLD}{path}{C.RESET}")
    return path
