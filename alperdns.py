#!/usr/bin/env python3
"""
AlperDNS - DNS kayit sorgulama ve ters DNS araci (hacker arayuzlu).
Halka acik DNS bilgilerini sorgular.

Kullanim:
    python3 alperdns.py example.com
    python3 alperdns.py example.com -t MX,TXT,NS,AAAA
    python3 alperdns.py example.com -t ALL --save json
"""

import argparse
import socket

from alperlib import C, boot, err, hacker_banner, info, ok, save_report, warn

BANNER = r"""
 _   _                ___  _  _ ___
/_\ | |_ __  ___ _ _ |   \| \| / __|
/ _ \| | '_ \/ -_) '_|| |) | .` \__ \
/_/ \_\_| .__/\___|_| |___/|_|\_|___/   AlperDNS
        |_|
"""

ALL_TYPES = ["A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA", "SRV", "CAA"]


def basic_lookup(domain, out):
    print(f"\n{C.BOLD}{C.BLUE}[+] A / IP kayitlari:{C.RESET}")
    try:
        name, aliases, ips = socket.gethostbyname_ex(domain)
        print(f"    Ana ad : {C.GREEN}{name}{C.RESET}")
        if aliases:
            print(f"    Alias  : {aliases}")
        for ip in ips:
            print(f"    A      : {C.GREEN}{ip}{C.RESET}")
        out["a"] = {"ad": name, "alias": aliases, "ip": ips}
    except socket.gaierror as e:
        err(f"    {e}")


def reverse(domain, out):
    print(f"\n{C.BOLD}{C.BLUE}[+] Ters DNS (PTR):{C.RESET}")
    try:
        ip = socket.gethostbyname(domain)
        host = socket.gethostbyaddr(ip)[0]
        print(f"    {ip} {C.GRAY}->{C.RESET} {C.CYAN}{host}{C.RESET}")
        out["ptr"] = {ip: host}
    except Exception as e:
        err(f"    {e}")


def advanced(domain, rtypes, out):
    try:
        import dns.resolver
    except ImportError:
        warn("Gelismis kayitlar icin:  pip install dnspython")
        return
    for rt in rtypes:
        print(f"\n{C.BOLD}{C.BLUE}[+] {rt} kayitlari:{C.RESET}")
        rows = []
        try:
            for rdata in dns.resolver.resolve(domain, rt):
                txt = rdata.to_text()
                print(f"    {C.GREEN}{txt}{C.RESET}")
                rows.append(txt)
        except Exception as e:
            err(f"    {e}")
        out.setdefault("gelismis", {})[rt] = rows


def main():
    ap = argparse.ArgumentParser(description="AlperDNS")
    ap.add_argument("domain")
    ap.add_argument("-t", "--types", default="",
                    help="Virgulle MX,TXT,NS,CNAME,AAAA ... ya da ALL")
    ap.add_argument("--save", choices=["json", "txt"], help="Sonucu kaydet")
    args = ap.parse_args()

    hacker_banner(BANNER, "DNS kayit sorgulayici")
    boot("AlperDNS")
    info(f"Hedef: {C.BOLD}{args.domain}{C.RESET}")

    out = {}
    basic_lookup(args.domain, out)
    reverse(args.domain, out)
    if args.types:
        if args.types.strip().upper() == "ALL":
            rtypes = ALL_TYPES
        else:
            rtypes = [t.strip().upper() for t in args.types.split(",") if t.strip()]
        advanced(args.domain, rtypes, out)
    print()
    info("Bitti.")

    if args.save:
        save_report("alperdns", args.domain, out, args.save)


if __name__ == "__main__":
    main()
