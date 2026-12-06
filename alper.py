#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ALPER FRAMEWORK - tum araclari tek cati altinda toplayan menulu arayuz.
EN/TR iki dilli.  Yalnizca KENDI sistemlerinde / izinli hedeflerde kullan.

Calistir:
    python3 alper.py
"""

import os
import subprocess
import sys

# ------------------------------------------------------------------ renkler
class C:
    G = "\033[92m"   # yesil
    R = "\033[91m"   # kirmizi
    Y = "\033[93m"   # sari
    B = "\033[96m"   # cyan
    D = "\033[90m"   # gri
    BOLD = "\033[1m"
    X = "\033[0m"    # reset

BANNER = C.G + r"""
   █████╗ ██╗     ██████╗ ███████╗██████╗
  ██╔══██╗██║     ██╔══██╗██╔════╝██╔══██╗
  ███████║██║     ██████╔╝█████╗  ██████╔╝
  ██╔══██║██║     ██╔═══╝ ██╔══╝  ██╔══██╗
  ██║  ██║███████╗██║     ███████╗██║  ██║
  ╚═╝  ╚═╝╚══════╝╚═╝     ╚══════╝╚═╝  ╚═╝
""" + C.B + "        F R A M E W O R K  ::  v1.0\n" + C.X

# ------------------------------------------------------------------ ceviriler
T = {
    "tr": {
        "menu_title": "C E P H A N E L I K",
        "choose": "Secim yap",
        "tools": [
            ("AlperScan", "TCP port tarayici", "alperscan.py"),
            ("AlperSniff", "Paket koklayici (Scapy)", "alpersniff.py"),
            ("AlperOSINT", "Alan adi bilgi toplama", "alperosint.py"),
            ("AlperHash", "Hash uret / tani / kir", "alperhash.py"),
            ("AlperARP", "Yerel ag cihaz tarama", "alperarp.py"),
            ("AlperDNS", "DNS kayit sorgulama", "alperdns.py"),
            ("AlperSweep", "ICMP ping ile host kesfi", "alpersweep.py"),
        ],
        "lang": "Dil degistir (EN)",
        "quit": "Cikis",
        "prompt_args": "Argumanlari gir (bos birak = yardim menusu)",
        "running": "Calistiriliyor",
        "back": "Devam etmek icin Enter'a bas",
        "bye": "Gorusuruz, aslanim. Yasal ve sorumlu kal.",
        "warn": "UYARI: Sadece kendi sistemlerinde / yazili izinli hedeflerde kullan.",
        "notfound": "Arac dosyasi bulunamadi",
        "invalid": "Gecersiz secim",
    },
    "en": {
        "menu_title": "A R S E N A L",
        "choose": "Make a choice",
        "tools": [
            ("AlperScan", "TCP port scanner", "alperscan.py"),
            ("AlperSniff", "Packet sniffer (Scapy)", "alpersniff.py"),
            ("AlperOSINT", "Domain OSINT gathering", "alperosint.py"),
            ("AlperHash", "Hash make / id / crack", "alperhash.py"),
            ("AlperARP", "Local network host scan", "alperarp.py"),
            ("AlperDNS", "DNS record lookup", "alperdns.py"),
            ("AlperSweep", "ICMP ping host discovery", "alpersweep.py"),
        ],
        "lang": "Switch language (TR)",
        "quit": "Quit",
        "prompt_args": "Enter arguments (leave blank = help menu)",
        "running": "Running",
        "back": "Press Enter to continue",
        "bye": "See you, lion. Stay legal and responsible.",
        "warn": "WARNING: Use only on your own systems / authorized targets.",
        "notfound": "Tool file not found",
        "invalid": "Invalid choice",
    },
}

HERE = os.path.dirname(os.path.abspath(__file__))


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def draw_menu(lang):
    t = T[lang]
    clear()
    print(BANNER)
    print(C.R + "  [!] " + t["warn"] + C.X + "\n")
    print(C.BOLD + f"  === {t['menu_title']} ===" + C.X + "\n")
    for i, (name, desc, _) in enumerate(t["tools"], 1):
        print(f"   {C.G}[{i}]{C.X} {C.BOLD}{name:<12}{C.X} {C.D}{desc}{C.X}")
    print()
    print(f"   {C.Y}[L]{C.X} {t['lang']}")
    print(f"   {C.Y}[0]{C.X} {t['quit']}")
    print()


def run_tool(lang, script):
    t = T[lang]
    path = os.path.join(HERE, script)
    if not os.path.exists(path):
        print(C.R + f"  [!] {t['notfound']}: {script}" + C.X)
        input("  " + t["back"] + " ")
        return
    args = input(C.B + f"  {t['prompt_args']}: " + C.X).strip()
    print(C.D + f"\n  >>> {t['running']}: {script} {args}\n" + C.X)
    cmd = [sys.executable, path] + (args.split() if args else ["-h"])
    try:
        subprocess.run(cmd)
    except KeyboardInterrupt:
        pass
    input("\n  " + t["back"] + " ")


def main():
    lang = "tr"
    while True:
        draw_menu(lang)
        t = T[lang]
        choice = input(C.G + f"  {t['choose']} > " + C.X).strip().lower()
        if choice == "0":
            print(C.B + "\n  " + t["bye"] + "\n" + C.X)
            break
        if choice == "l":
            lang = "en" if lang == "tr" else "tr"
            continue
        if choice.isdigit() and 1 <= int(choice) <= len(t["tools"]):
            run_tool(lang, t["tools"][int(choice) - 1][2])
        else:
            print(C.R + "  [!] " + t["invalid"] + C.X)
            input("  " + t["back"] + " ")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n")
