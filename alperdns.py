#!/usr/bin/env python3
"""
AlperDNS - DNS kayit sorgulama ve ters DNS araci.
Halka acik DNS bilgilerini sorgular.

Kullanim:
    python3 alperdns.py example.com
    python3 alperdns.py example.com -t MX,TXT,NS
"""

import argparse
import socket

BANNER = r"""
 _   _                ___  _  _ ___
/_\ | |_ __  ___ _ _ |   \| \| / __|
/ _ \| | '_ \/ -_) '_|| |) | .` \__ \
/_/ \_\_| .__/\___|_| |___/|_|\_|___/   AlperDNS
        |_|   DNS kayit sorgulayici
"""


def basic_lookup(domain):
    print("\n[+] A / IP kayitlari:")
    try:
        name, aliases, ips = socket.gethostbyname_ex(domain)
        print(f"    Ana ad : {name}")
        if aliases:
            print(f"    Alias  : {aliases}")
        for ip in ips:
            print(f"    A      : {ip}")
    except socket.gaierror as e:
        print(f"    [!] {e}")


def reverse(domain):
    print("\n[+] Ters DNS (PTR):")
    try:
        ip = socket.gethostbyname(domain)
        host = socket.gethostbyaddr(ip)[0]
        print(f"    {ip} -> {host}")
    except Exception as e:
        print(f"    [!] {e}")


def advanced(domain, rtypes):
    """dnspython varsa MX/TXT/NS gibi kayitlari da cozer."""
    try:
        import dns.resolver
    except ImportError:
        print("\n[i] Gelismis kayitlar icin:  pip install dnspython")
        return
    for rt in rtypes:
        print(f"\n[+] {rt} kayitlari:")
        try:
            for rdata in dns.resolver.resolve(domain, rt):
                print(f"    {rdata.to_text()}")
        except Exception as e:
            print(f"    [!] {e}")


def main():
    ap = argparse.ArgumentParser(description="AlperDNS")
    ap.add_argument("domain")
    ap.add_argument("-t", "--types", default="", help="Virgulle: MX,TXT,NS,CNAME,AAAA")
    args = ap.parse_args()

    print(BANNER)
    print(f"[*] Hedef: {args.domain}")
    basic_lookup(args.domain)
    reverse(args.domain)
    if args.types:
        advanced(args.domain, [t.strip().upper() for t in args.types.split(",") if t.strip()])
    print("\n[*] Bitti.")


if __name__ == "__main__":
    main()
