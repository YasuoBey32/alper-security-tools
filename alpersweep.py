#!/usr/bin/env python3
"""
AlperSweep - ICMP/ping tabanli ag tarama (host discovery).
Yerel aginda hangi cihazlar ayakta goren hizli bir araç.

Kullanim:
    python3 alpersweep.py 192.168.1.0/24
    python3 alpersweep.py 10.0.0.1-10.0.0.50
"""

import argparse
import ipaddress
import platform
import subprocess
from concurrent.futures import ThreadPoolExecutor

BANNER = r"""
 _   _                 ___
/_\ | |_ __  ___ _ _  / __|_ __ _____ ___ _ __
/ _ \| | '_ \/ -_) '_|\__ \ V  V / -_) -_) '_ \
/_/ \_\_| .__/\___|_| |___/\_/\_/\___\___| .__/   AlperSweep
        |_|   ICMP ag tarama              |_|
"""

IS_WIN = platform.system().lower() == "windows"


def expand(target):
    """CIDR, araliksal (a-b) ya da tek IP'yi listeye cevirir."""
    if "/" in target:
        return [str(ip) for ip in ipaddress.ip_network(target, strict=False).hosts()]
    if "-" in target:
        start, end = target.split("-", 1)
        s = int(ipaddress.ip_address(start.strip()))
        e = int(ipaddress.ip_address(end.strip()))
        return [str(ipaddress.ip_address(i)) for i in range(s, e + 1)]
    return [target]


def ping(ip):
    flag = "-n" if IS_WIN else "-c"
    cmd = ["ping", flag, "1", "-w", "1" if IS_WIN else "1", ip]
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
    args = ap.parse_args()

    print(BANNER)
    hosts = expand(args.target)
    print(f"[*] {len(hosts)} adres taraniyor...\n")
    alive = []
    with ThreadPoolExecutor(max_workers=args.threads) as ex:
        for res in ex.map(ping, hosts):
            if res:
                alive.append(res)
                print(f"[+] {res} ayakta")
    print(f"\n[*] {len(alive)} canli host bulundu.")


if __name__ == "__main__":
    main()
