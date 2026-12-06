#!/usr/bin/env python3
"""
AlperARP - Yerel agdaki canli cihazlari bulan ARP tarayici (hacker arayuzlu).
Yalnizca KENDI yerel aginda calistir.

Kullanim:
    sudo python3 alperarp.py 192.168.1.0/24
    sudo python3 alperarp.py 192.168.1.0/24 --save json
"""

import argparse

from alperlib import C, boot, err, hacker_banner, info, ok, save_report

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
        |_|
"""

# Yaygin uretici MAC onekleri (OUI) - kisa ornek liste
OUI = {
    "00:1a:11": "Google", "fc:fb:fb": "Cisco", "b8:27:eb": "Raspberry Pi",
    "dc:a6:32": "Raspberry Pi", "00:50:56": "VMware", "08:00:27": "VirtualBox",
    "00:16:3e": "Xen", "ac:de:48": "Apple", "f0:18:98": "Apple",
}


def vendor(mac):
    return OUI.get(mac.lower()[:8], "")


def scan(target, timeout):
    pkt = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=target)
    ans, _ = srp(pkt, timeout=timeout, verbose=False)
    return [(r.psrc, r.hwsrc) for _, r in ans]


def main():
    ap = argparse.ArgumentParser(description="AlperARP")
    ap.add_argument("target", help="Ag araligi (orn. 192.168.1.0/24)")
    ap.add_argument("-t", "--timeout", type=int, default=2)
    ap.add_argument("--save", choices=["json", "txt"], help="Sonucu kaydet")
    args = ap.parse_args()

    hacker_banner(BANNER, "yerel ag cihaz tarayici")
    boot("AlperARP")
    info(f"Taraniyor: {C.BOLD}{args.target}{C.RESET}\n")

    devices = scan(args.target, args.timeout)
    print(f"{C.BOLD}{'IP':<16}{'MAC':<20}{'Uretici':<16}{C.RESET}")
    print(f"{C.GRAY}{'-' * 50}{C.RESET}")
    rows = []
    for ip, mac in sorted(devices):
        v = vendor(mac)
        print(f"{C.GREEN}{ip:<16}{C.RESET}{mac:<20}{C.CYAN}{v:<16}{C.RESET}")
        rows.append({"ip": ip, "mac": mac, "uretici": v})
    print()
    info(f"{C.BOLD}{len(devices)}{C.RESET} cihaz bulundu.")

    if args.save and rows:
        save_report("alperarp", args.target, {"cihazlar": rows}, args.save)


if __name__ == "__main__":
    main()
