#!/usr/bin/env python3
"""
AlperARP - Yerel agdaki canli cihazlari bulan ARP tarayici.
Yalnizca KENDI yerel aginda calistir.

Kullanim:
    sudo python3 alperarp.py 192.168.1.0/24
"""

import argparse

try:
    from scapy.all import ARP, Ether, srp
except ImportError:
    raise SystemExit("[!] Scapy gerekli:  pip install scapy\n"
                     "    Termux'ta:  pkg install root-repo && pip install scapy  (root gerekir)")

BANNER = r"""
 _   _                  _   ___ ___
/_\ | |_ __  ___ _ _   /_\ | _ \ _ \
/ _ \| | '_ \/ -_) '_| / _ \|   /  _/
/_/ \_\_| .__/\___|_| /_/ \_\_|_\_|    AlperARP
        |_|   yerel ag cihaz tarayici
"""


def scan(target, timeout):
    pkt = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=target)
    ans, _ = srp(pkt, timeout=timeout, verbose=False)
    devices = [(r.psrc, r.hwsrc) for _, r in ans]
    return devices


def main():
    ap = argparse.ArgumentParser(description="AlperARP")
    ap.add_argument("target", help="Ag araligi (orn. 192.168.1.0/24)")
    ap.add_argument("-t", "--timeout", type=int, default=2)
    args = ap.parse_args()

    print(BANNER)
    print(f"[*] Taraniyor: {args.target}\n")
    devices = scan(args.target, args.timeout)
    print(f"{'IP':<16}{'MAC':<20}")
    print("-" * 36)
    for ip, mac in sorted(devices):
        print(f"{ip:<16}{mac:<20}")
    print(f"\n[*] {len(devices)} cihaz bulundu.")


if __name__ == "__main__":
    main()
