#!/usr/bin/env python3
"""
AlperSweep - ICMP/ping tabanli ag tarama (host discovery, hacker arayuzlu).
Yerel aginda hangi cihazlarin ayakta oldugunu goren hizli bir arac.

Kullanim:
    python3 alpersweep.py 192.168.1.0/24
    python3 alpersweep.py 10.0.0.1-10.0.0.50 --save txt
"""

import argparse
import ipaddress
import platform
import subprocess
from concurrent.futures import ThreadPoolExecutor

from alperlib import C, boot, err, hacker_banner, info, ok, save_report

BANNER = r"""
 _   _                 ___
/_\ | |_ __  ___ _ _  / __|_ __ _____ ___ _ __
/ _ \| | '_ \/ -_) '_|\__ \ V  V / -_) -_) '_ \
/_/ \_\_| .__/\___|_| |___/\_/\_/\___\___| .__/   AlperSweep
        |_|                               |_|
"""

IS_WIN = platform.system().lower() == "windows"


def expand(target):
    if "/" in target:
        return [str(ip) for ip in ipaddress.ip_network(target, strict=False).hosts()]
    if "-" in target:
        start, end = target.split("-", 1)
        s = int(ipaddress.ip_address(start.strip()))
        e = int(ipaddress.ip_address(end.strip()))
        return [str(ipaddress.ip_address(i)) for i in range(s, e + 1)]
    return [target]


def resolve_name(ip):
    try:
        import socket
        return socket.gethostbyaddr(ip)[0]
    except Exception:
        return ""


def ping(ip):
    flag = "-n" if IS_WIN else "-c"
    cmd = ["ping", flag, "1", "-w", "1", ip]
    try:
        r = subprocess.run(cmd, stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=3)
        return ip if r.returncode == 0 else None
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser(description="AlperSweep")
    ap.add_argument("target", help="CIDR, aralik veya tek IP")
    ap.add_argument("-t", "--threads", type=int, default=100)
    ap.add_argument("-r", "--resolve", action="store_true", help="Canli hostlarin adini coz")
    ap.add_argument("--save", choices=["json", "txt"], help="Sonucu kaydet")
    args = ap.parse_args()

    hacker_banner(BANNER, "ICMP ping ile host kesfi")
    boot("AlperSweep")

    try:
        hosts = expand(args.target)
    except ValueError as e:
        err(f"Gecersiz hedef: {e}")
        return
    info(f"{C.BOLD}{len(hosts)}{C.RESET} adres taraniyor...\n")
    alive = []
    with ThreadPoolExecutor(max_workers=args.threads) as ex:
        for res in ex.map(ping, hosts):
            if res:
                name = f"  {C.GRAY}({resolve_name(res)}){C.RESET}" if args.resolve else ""
                ok(f"{C.GREEN}{res}{C.RESET} ayakta{name}")
                alive.append(res)
    print()
    info(f"{C.BOLD}{len(alive)}{C.RESET} canli host bulundu.")

    if args.save and alive:
        save_report("alpersweep", args.target, {"canli_hostlar": alive}, args.save)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        err("Kullanici iptal etti.")
