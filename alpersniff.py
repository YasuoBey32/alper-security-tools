#!/usr/bin/env python3
"""
AlperSniff - Scapy tabanli paket koklayici / trafik analizci (hacker arayuzlu).
Yalnizca KENDI aginda calistir. Baskasinin trafigini izlemek suctur.

Kullanim:
    sudo python3 alpersniff.py -i eth0 -c 100
    sudo python3 alpersniff.py -i wlan0 -f "tcp port 80"
"""

import argparse
from collections import Counter

from alperlib import C, boot, hacker_banner, info

try:
    from scapy.all import sniff, IP, TCP, UDP, ICMP, DNSQR
except ImportError:
    raise SystemExit("[!] Scapy gerekli:  pip install scapy\n"
                     "    Termux'ta:  pkg install root-repo && pip install scapy")

BANNER = r"""
 _   _                 ___       _  __  __
/_\ | |_ __  ___ _ _  / __|_ _ (_)/ _|/ _|
/ _ \| | '_ \/ -_) '_| \__ \ ' \| |  _|  _|
/_/ \_\_| .__/\___|_|   |___/_||_|_|_| |_|   AlperSniff
        |_|
"""

stats = Counter()
talkers = Counter()

PROTO_COLOR = {"TCP": C.CYAN, "UDP": C.YELLOW, "ICMP": C.RED, "OTHER": C.GRAY}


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
        talkers[src] += 1
        col = PROTO_COLOR.get(proto, C.GRAY)
        line = f"{col}[{proto:4}]{C.RESET} {C.GREEN}{src:>15}{C.RESET} -> {dst:<15}"
        if pkt.haslayer(DNSQR):
            q = pkt[DNSQR].qname.decode(errors="ignore")
            line += f"  {C.YELLOW}DNS?{C.RESET} {q}"
        print(line)


def main():
    ap = argparse.ArgumentParser(description="AlperSniff - paket koklayici")
    ap.add_argument("-i", "--iface", help="Arayuz (orn. eth0, wlan0)")
    ap.add_argument("-c", "--count", type=int, default=0, help="Paket sayisi (0=sinirsiz)")
    ap.add_argument("-f", "--filter", default="", help="BPF filtresi (orn. 'tcp port 80')")
    args = ap.parse_args()

    hacker_banner(BANNER, "paket koklayici & trafik analizci")
    boot("AlperSniff")
    info(f"Arayuz: {C.BOLD}{args.iface or 'varsayilan'}{C.RESET} | "
         f"filtre: {args.filter or 'yok'}")
    info("Ctrl+C ile durdur.\n")
    try:
        sniff(iface=args.iface, prn=handle, count=args.count,
              filter=args.filter or None, store=False)
    except KeyboardInterrupt:
        pass

    print(f"\n{C.BOLD}{C.BLUE}[+] Protokol ozeti:{C.RESET}")
    for proto, n in stats.most_common():
        col = PROTO_COLOR.get(proto, C.GRAY)
        print(f"    {col}{proto:5}{C.RESET}: {n}")

    if talkers:
        print(f"\n{C.BOLD}{C.BLUE}[+] En cok konusan ilk 5 kaynak:{C.RESET}")
        for ip, n in talkers.most_common(5):
            print(f"    {C.GREEN}{ip:>15}{C.RESET}: {n} paket")


if __name__ == "__main__":
    main()
