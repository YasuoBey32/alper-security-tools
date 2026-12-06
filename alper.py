#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ALPER FRAMEWORK - tum araclari tek cati altinda toplayan menulu arayuz.
EN/TR iki dilli.  Matrix acilis + giris ekrani (admin / 16).

Calistir:
    python3 alper.py

NOT: Giris ekrani tamamen kozmetik/temasaldir (gercek bir guvenlik degil).
Araclari yalnizca KENDI sistemlerinde / yazili izinli hedeflerde kullan.
"""

import os
import platform
import random
import shutil
import socket
import subprocess
import sys
import time
from datetime import datetime

# ------------------------------------------------------------------ renkler
class C:
    G = "\033[92m"; R = "\033[91m"; Y = "\033[93m"; B = "\033[96m"
    D = "\033[90m"; W = "\033[97m"; BOLD = "\033[1m"; X = "\033[0m"

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

# ---- giris bilgileri (istege gore degistir) ----
USERNAME = "admin"
PASSWORD = "16"

BANNER = C.G + r"""
   █████╗ ██╗     ██████╗ ███████╗██████╗
  ██╔══██╗██║     ██╔══██╗██╔════╝██╔══██╗
  ███████║██║     ██████╔╝█████╗  ██████╔╝
  ██╔══██║██║     ██╔═══╝ ██╔══╝  ██╔══██╗
  ██║  ██║███████╗██║     ███████╗██║  ██║
  ╚═╝  ╚═╝╚══════╝╚═╝     ╚══════╝╚═╝  ╚═╝
""" + C.B + "        F R A M E W O R K  ::  v1.0\n" + C.X


def clear():
    os.system("cls" if os.name == "nt" else "clear")


# ------------------------------------------------------------------ muzik
def play_music():
    """Acilista assets/intro.mp3'u arka planda calar (varsa ve oynatici varsa)."""
    track = os.path.join(ASSETS, "intro.mp3")
    if not os.path.exists(track):
        return
    players = [
        ["termux-media-player", "play", track],   # Termux:API
        ["mpv", "--no-video", "--really-quiet", track],
        ["ffplay", "-nodisp", "-autoexit", "-loglevel", "quiet", track],
        ["play", "-q", track],                    # sox
        ["cvlc", "--play-and-exit", "--intf", "dummy", track],
    ]
    for p in players:
        if shutil.which(p[0]):
            try:
                subprocess.Popen(p, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL)
                return
            except Exception:
                continue


def stop_music():
    if shutil.which("termux-media-player"):
        subprocess.run(["termux-media-player", "stop"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


# ------------------------------------------------------------------ acilis
def matrix_rain(duration=2.2):
    cols = shutil.get_terminal_size((60, 20)).columns
    chars = "01</>{}[]#$%&*ABCDEFĞ10x"
    end = time.time() + duration
    try:
        while time.time() < end:
            line = "".join(
                (C.G if random.random() > 0.5 else C.D) + random.choice(chars)
                for _ in range(cols)
            )
            print(line + C.X)
            time.sleep(0.03)
    except KeyboardInterrupt:
        pass


def typeline(text, color=C.G, delay=0.012):
    for ch in text:
        sys.stdout.write(color + ch + C.X)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def boot_sequence():
    clear()
    play_music()
    matrix_rain()
    clear()
    print(BANNER)
    seq = [
        ("[*] Baglanti kuruluyor...", C.D),
        ("[*] Proxy zinciri aktif: TOR -> VPN -> ???", C.D),
        ("[+] Guvenlik duvari atlatiliyor", C.Y),
        ("[+] Cekirdek modulleri yukleniyor", C.Y),
        ("[!] YETKISIZ ERISIM TESPIT EDILMEDI", C.G),
        ("[+] SISTEME ERISIM HAZIR", C.G),
    ]
    for text, col in seq:
        typeline("  " + text, col)
        time.sleep(0.15)
    # yuzde yuklenme cubugu
    print()
    bar_w = 34
    for i in range(bar_w + 1):
        pct = int(i / bar_w * 100)
        bar = "█" * i + "░" * (bar_w - i)
        sys.stdout.write(f"\r  {C.G}[{bar}] {pct:3d}%{C.X}")
        sys.stdout.flush()
        time.sleep(0.02)
    print("\n")
    time.sleep(0.3)


def getpass_simple(prompt):
    """Mumkunse gizli, degilse normal parola girisi."""
    try:
        import getpass
        return getpass.getpass(prompt)
    except Exception:
        return input(prompt)


def login_gate():
    boot_sequence()
    clear()
    print(BANNER)
    print(C.R + "  ┌───────────────────────────────────────┐")
    print("  │   G U V E N L I   G I R I S   G E R E K │")
    print("  └───────────────────────────────────────┘" + C.X + "\n")
    attempts = 3
    while attempts > 0:
        user = input(C.B + "  kullanici adi > " + C.X).strip()
        pwd = getpass_simple(C.B + "  sifre         > " + C.X).strip()
        if user == USERNAME and pwd == PASSWORD:
            print()
            typeline("  [+] ERISIM ONAYLANDI  ::  ACCESS GRANTED", C.G, 0.02)
            time.sleep(0.6)
            return True
        attempts -= 1
        print(C.R + f"\n  [!] ERISIM REDDEDILDI. Kalan hak: {attempts}\n" + C.X)
        time.sleep(0.5)
    print(C.R + "\n  [X] SISTEM KILITLENDI. Cikiliyor...\n" + C.X)
    stop_music()
    return False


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
        "lang": "Dil degistir (EN)", "quit": "Cikis", "reports": "Raporlari listele",
        "no_reports": "Henuz rapor yok (araci --save ile calistir).",
        "prompt_args": "Argumanlari gir (bos birak = yardim menusu)",
        "running": "Calistiriliyor", "back": "Devam etmek icin Enter'a bas",
        "bye": "Gorusuruz, aslanim. Yasal ve sorumlu kal.",
        "warn": "UYARI: Sadece kendi sistemlerinde / yazili izinli hedeflerde kullan.",
        "notfound": "Arac dosyasi bulunamadi", "invalid": "Gecersiz secim",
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
        "lang": "Switch language (TR)", "quit": "Quit", "reports": "List reports",
        "no_reports": "No reports yet (run a tool with --save).",
        "prompt_args": "Enter arguments (leave blank = help menu)",
        "running": "Running", "back": "Press Enter to continue",
        "bye": "See you, lion. Stay legal and responsible.",
        "warn": "WARNING: Use only on your own systems / authorized targets.",
        "notfound": "Tool file not found", "invalid": "Invalid choice",
    },
}


def status_bar():
    """Menunun ustunde canli bir hacker tarzi durum satiri."""
    try:
        host = socket.gethostname()
        try:
            lan_ip = socket.gethostbyname(host)
        except Exception:
            lan_ip = "0.0.0.0"
        osname = platform.system() or "?"
        now = datetime.now().strftime("%H:%M:%S")
        bar = (f"  {C.D}┌─[{C.G}alper@{host}{C.D}]─[{C.B}{lan_ip}{C.D}]"
               f"─[{C.Y}{osname}{C.D}]─[{C.W}{now}{C.D}]{C.X}")
        print(bar)
        print(f"  {C.D}└─[{C.G}online{C.D}]──[{C.R}izinli hedefler{C.D}]"
              f"───────────────────────────{C.X}\n")
    except Exception:
        print()


def draw_menu(lang):
    t = T[lang]
    clear()
    print(BANNER)
    status_bar()
    print(C.R + "  [!] " + t["warn"] + C.X + "\n")
    print(C.BOLD + f"  === {t['menu_title']} ===" + C.X + "\n")
    for i, (name, desc, _) in enumerate(t["tools"], 1):
        print(f"   {C.G}[{i}]{C.X} {C.BOLD}{name:<12}{C.X} {C.D}{desc}{C.X}")
    print()
    print(f"   {C.Y}[R]{C.X} {t['reports']}")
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
    raw = input(C.B + f"  {t['prompt_args']}: " + C.X).strip()
    # Kullanici yanlislikla komple kullanim satirini yapistirirsa temizle:
    # script adini (*.py), 'usage:' ve [..] bracketli placeholder'lari at.
    cleaned = []
    for tok in raw.split():
        if tok.endswith(".py") or tok.lower() == "usage:":
            continue
        if tok.startswith("[") or tok.endswith("]"):
            continue
        cleaned.append(tok)
    args = cleaned
    print(C.D + f"\n  >>> {t['running']}: {script} {' '.join(args)}\n" + C.X)
    cmd = [sys.executable, path] + (args if args else ["-h"])
    try:
        subprocess.run(cmd)
    except KeyboardInterrupt:
        pass
    input("\n  " + t["back"] + " ")


def list_reports(lang):
    t = T[lang]
    rep = os.path.join(HERE, "raporlar")
    clear()
    print(BANNER)
    print(C.BOLD + "  === RAPORLAR / REPORTS ===" + C.X + "\n")
    if not os.path.isdir(rep) or not os.listdir(rep):
        print(C.Y + "  [i] " + t["no_reports"] + C.X)
    else:
        files = sorted(os.listdir(rep), reverse=True)
        for f in files:
            full = os.path.join(rep, f)
            size = os.path.getsize(full)
            print(f"   {C.G}*{C.X} {f:<48} {C.D}{size:>7} B{C.X}")
        print(f"\n  {C.D}Klasor: {rep}{C.X}")
    input("\n  " + t["back"] + " ")


def main():
    if not login_gate():
        sys.exit(0)
    lang = "tr"
    while True:
        draw_menu(lang)
        t = T[lang]
        choice = input(C.G + f"  {t['choose']} > " + C.X).strip().lower()
        if choice == "0":
            stop_music()
            print(C.B + "\n  " + t["bye"] + "\n" + C.X)
            break
        if choice == "l":
            lang = "en" if lang == "tr" else "tr"
            continue
        if choice == "r":
            list_reports(lang)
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
        stop_music()
        print("\n")
