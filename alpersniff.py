#!/usr/bin/env python3
"""
AlperSniff - Scapy tabanli paket koklayici / trafik analizci.
Yalnizca KENDI aginda calistir. Baskasinin trafigini izlemek suçtur.

Kullanim:
    sudo python3 alpersniff.py -i eth0 -c 100
    sudo python3 alpersniff.py -i wlan0 -f "tcp port 80"
"""

import argparse
from collections import Counter

try:
    from scapy.all import sniff, IP, TCP, UDP, ICMP, DNS, DNSQR
except ImportError:
    raise SystemExit("[!] Scapy gerekli:  pip install scapy\n"
                     "    Termux'ta:  pkg install root-repo && pip install scapy")

BANNER = r"""
 _   _                 ___       _  __  __
/_\ | |_ __  ___ _ _  / __|_ _ (_)/ _|/ _|
/ _ \| | '_ \/ -_) '_| \__ \ ' \| |  _|  _|
/_/ \_\_| .__/\___|_|   |___/_||_|_|_| |_|   AlperSniff
        |_|  paket koklayici & trafik analizci
"""

stats = Counter()


def handle(pkt):
    if IP in pkt:
        proto = "OTHER"
        if TCP in pkt:
            proto = "TCP"
        elif UDP in pkt:
            proto = "UDP"
        elif ICMP in pkt:
            proto = "ICMP"
        stats[proto] += 1
        src, dst = pkt[IP].src, pkt[IP].dst
        line = f"[{proto:4}] {src:>15} -> {dst:<15}"
        if pkt.haslayer(DNSQR):
            q = pkt[DNSQR].qname.decode(errors="ignore")
            line += f"  DNS? {q}"
        print(line)


def main():
    ap = argparse.ArgumentParser(description="AlperSniff - paket koklayici")
    ap.add_argument("-i", "--iface", help="Arayuz (orn. eth0, wlan0)")
    ap.add_argument("-c", "--count", type=int, default=0, help="Yakalanacak paket sayisi (0=sinirsiz)")
    ap.add_argument("-f", "--filter", default="", help="BPF filtresi (orn. 'tcp port 80')")
    args = ap.parse_args()

    print(BANNER)
    print(f"[*] Arayuz: {args.iface or 'varsayilan'} | filtre: {args.filter or 'yok'}")
    print("[*] Ctrl+C ile durdur.\n")
    try:
        sniff(iface=args.iface, prn=handle, count=args.count, filter=args.filter or None, store=False)
    except KeyboardInterrupt:
        pass
    print("\n[*] Ozet:")
    for proto, n in stats.most_common():
        print(f"    {proto:5}: {n}")


if __name__ == "__main__":
    main()
