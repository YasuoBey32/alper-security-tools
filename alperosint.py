#!/usr/bin/env python3
"""
AlperOSINT - Alan adi acik-kaynak bilgi toplayici.
Sadece halka acik, yasal kaynaklardan (DNS, WHOIS, HTTP basliklari) bilgi toplar.

Kullanim:
    python3 alperosint.py example.com
"""

import argparse
import socket
import ssl
import urllib.request

BANNER = r"""
 _   _                 ___  ___ ___ _  _ _____
/_\ | |_ __  ___ _ _  / _ \/ __|_ _| \| |_   _|
/ _ \| | '_ \/ -_) '_| (_) \__ \| || .` | | |
/_/ \_\_| .__/\___|_|  \___/|___/___|_|\_| |_|   AlperOSINT
        |_|   acik-kaynak bilgi toplayici
"""

COMMON_SUBS = ["www", "mail", "ftp", "dev", "test", "staging", "api",
               "admin", "portal", "vpn", "ns1", "ns2", "blog", "shop"]


def dns_info(domain):
    print("\n[+] DNS / IP:")
    try:
        ips = socket.gethostbyname_ex(domain)
        print(f"    A kayitlari : {ips[2]}")
    except Exception as e:
        print(f"    [!] {e}")


def subdomains(domain):
    print("\n[+] Alt alan adi taramasi (yaygin liste):")
    for sub in COMMON_SUBS:
        host = f"{sub}.{domain}"
        try:
            ip = socket.gethostbyname(host)
            print(f"    [found] {host:30} -> {ip}")
        except socket.gaierror:
            pass


def http_headers(domain):
    print("\n[+] HTTP basliklari:")
    for scheme in ("https", "http"):
        try:
            req = urllib.request.Request(f"{scheme}://{domain}",
                                         headers={"User-Agent": "AlperOSINT"})
            with urllib.request.urlopen(req, timeout=5) as r:
                print(f"    [{scheme}] {r.status}")
                for k in ("Server", "X-Powered-By", "Content-Type", "Location"):
                    if r.headers.get(k):
                        print(f"      {k}: {r.headers.get(k)}")
                return
        except Exception:
            continue
    print("    [!] Yanit alinamadi.")


def ssl_cert(domain):
    print("\n[+] SSL sertifika:")
    try:
        ctx = ssl.create_default_context()
        with socket.create_connection((domain, 443), timeout=5) as sock:
            with ctx.wrap_socket(sock, server_hostname=domain) as ss:
                cert = ss.getpeercert()
                subj = dict(x[0] for x in cert["subject"])
                issuer = dict(x[0] for x in cert["issuer"])
                print(f"    CN      : {subj.get('commonName')}")
                print(f"    Issuer  : {issuer.get('organizationName')}")
                print(f"    Gecerli : {cert.get('notAfter')}")
    except Exception as e:
        print(f"    [!] {e}")


def main():
    ap = argparse.ArgumentParser(description="AlperOSINT - bilgi toplayici")
    ap.add_argument("domain", help="Hedef alan adi (orn. example.com)")
    args = ap.parse_args()
    print(BANNER)
    print(f"[*] Hedef: {args.domain}")
    dns_info(args.domain)
    subdomains(args.domain)
    http_headers(args.domain)
    ssl_cert(args.domain)
    print("\n[*] Bitti.")


if __name__ == "__main__":
    main()
