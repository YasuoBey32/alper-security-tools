#!/usr/bin/env python3
"""
AlperOSINT - Alan adi acik-kaynak bilgi toplayici (hacker arayuzlu).
Sadece halka acik, yasal kaynaklardan (DNS, WHOIS, HTTP basliklari, SSL) bilgi toplar.

Kullanim:
    python3 alperosint.py example.com
    python3 alperosint.py example.com --save json
"""

import argparse
import socket
import ssl
import urllib.request

from alperlib import C, boot, err, hacker_banner, info, ok, save_report, warn

BANNER = r"""
 _   _                 ___  ___ ___ _  _ _____
/_\ | |_ __  ___ _ _  / _ \/ __|_ _| \| |_   _|
/ _ \| | '_ \/ -_) '_| (_) \__ \| || .` | | |
/_/ \_\_| .__/\___|_|  \___/|___/___|_|\_| |_|   AlperOSINT
        |_|
"""

COMMON_SUBS = ["www", "mail", "ftp", "dev", "test", "staging", "api",
               "admin", "portal", "vpn", "ns1", "ns2", "mx", "mx1",
               "smtp", "pop", "imap", "blog", "shop", "cpanel", "webmail",
               "git", "gitlab", "jenkins", "cdn", "static", "img", "m",
               "beta", "demo", "app", "secure", "login", "dashboard"]


def dns_info(domain, out):
    print(f"\n{C.BOLD}{C.BLUE}[+] DNS / IP:{C.RESET}")
    try:
        name, aliases, ips = socket.gethostbyname_ex(domain)
        print(f"    A kayitlari : {C.GREEN}{ips}{C.RESET}")
        out["a_kayitlari"] = ips
        if aliases:
            print(f"    Alias       : {aliases}")
            out["alias"] = aliases
    except Exception as e:
        err(f"    {e}")


def subdomains(domain, out):
    print(f"\n{C.BOLD}{C.BLUE}[+] Alt alan adi taramasi ({len(COMMON_SUBS)} kayit):{C.RESET}")
    found = []
    for sub in COMMON_SUBS:
        host = f"{sub}.{domain}"
        try:
            ip = socket.gethostbyname(host)
            print(f"    {C.GREEN}[found]{C.RESET} {host:32} {C.GRAY}->{C.RESET} {ip}")
            found.append({"host": host, "ip": ip})
        except socket.gaierror:
            pass
    if not found:
        warn("    Yaygin listede alt alan adi bulunamadi.")
    out["alt_alan_adlari"] = found


def http_headers(domain, out):
    print(f"\n{C.BOLD}{C.BLUE}[+] HTTP basliklari:{C.RESET}")
    for scheme in ("https", "http"):
        try:
            req = urllib.request.Request(f"{scheme}://{domain}",
                                         headers={"User-Agent": "AlperOSINT"})
            with urllib.request.urlopen(req, timeout=5) as r:
                print(f"    [{scheme}] {C.GREEN}{r.status}{C.RESET}")
                hdrs = {}
                for k in ("Server", "X-Powered-By", "Content-Type",
                          "Location", "X-Frame-Options", "Strict-Transport-Security"):
                    if r.headers.get(k):
                        print(f"      {C.CYAN}{k}{C.RESET}: {r.headers.get(k)}")
                        hdrs[k] = r.headers.get(k)
                out["http"] = {"scheme": scheme, "status": r.status, "basliklar": hdrs}
                return
        except Exception:
            continue
    err("    Yanit alinamadi.")


def ssl_cert(domain, out):
    print(f"\n{C.BOLD}{C.BLUE}[+] SSL sertifika:{C.RESET}")
    try:
        ctx = ssl.create_default_context()
        with socket.create_connection((domain, 443), timeout=5) as sock:
            with ctx.wrap_socket(sock, server_hostname=domain) as ss:
                cert = ss.getpeercert()
                subj = dict(x[0] for x in cert["subject"])
                issuer = dict(x[0] for x in cert["issuer"])
                cn = subj.get("commonName")
                iss = issuer.get("organizationName")
                exp = cert.get("notAfter")
                print(f"    CN      : {C.GREEN}{cn}{C.RESET}")
                print(f"    Issuer  : {iss}")
                print(f"    Gecerli : {exp}")
                out["ssl"] = {"cn": cn, "issuer": iss, "gecerlilik": exp}
    except Exception as e:
        err(f"    {e}")


def whois_lookup(domain, out):
    """Standart whois sunucularina basit bir TCP sorgusu (ek paket gerektirmez)."""
    print(f"\n{C.BOLD}{C.BLUE}[+] WHOIS (ozet):{C.RESET}")
    try:
        with socket.create_connection(("whois.iana.org", 43), timeout=5) as s:
            s.sendall((domain + "\r\n").encode())
            data = b""
            while True:
                chunk = s.recv(4096)
                if not chunk:
                    break
                data += chunk
        text = data.decode(errors="ignore")
        keys = ("organisation", "whois", "created", "changed", "source")
        lines = []
        for line in text.splitlines():
            low = line.lower().strip()
            if any(low.startswith(k) for k in keys):
                print(f"    {C.GRAY}{line.strip()}{C.RESET}")
                lines.append(line.strip())
        if not lines:
            warn("    Ayrintili WHOIS icin: pip install python-whois")
        out["whois"] = lines
    except Exception as e:
        err(f"    {e}")


def main():
    ap = argparse.ArgumentParser(description="AlperOSINT - bilgi toplayici")
    ap.add_argument("domain", help="Hedef alan adi (orn. example.com)")
    ap.add_argument("--save", choices=["json", "txt"], help="Sonucu raporlar/ klasorune kaydet")
    args = ap.parse_args()

    hacker_banner(BANNER, "acik-kaynak bilgi toplayici")
    boot("AlperOSINT")
    info(f"Hedef: {C.BOLD}{args.domain}{C.RESET}")

    out = {}
    dns_info(args.domain, out)
    subdomains(args.domain, out)
    whois_lookup(args.domain, out)
    http_headers(args.domain, out)
    ssl_cert(args.domain, out)
    print()
    info("Bitti.")

    if args.save:
        save_report("alperosint", args.domain, out, args.save)


if __name__ == "__main__":
    main()
