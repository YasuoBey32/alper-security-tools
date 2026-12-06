#!/usr/bin/env python3
"""
AlperScan - Basit, hizli TCP port tarayici.
Yalnizca KENDI sistemlerinde ya da yazili izin aldigin hedeflerde kullan.
Izinsiz port taramasi birçok ulkede suçtur.

Kullanim:
    python3 alperscan.py <hedef> [-p 1-1024] [-t 200]
Ornek:
    python3 alperscan.py 127.0.0.1 -p 1-1024
    python3 alperscan.py scanme.nmap.org -p 20-100 -t 100
"""

import argparse
import socket
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

BANNER = r"""
   _   _                  ____
  /_\ | | _ __  ___ _ _  / __| __ __ _ _ _
 / _ \| || '_ \/ -_) '_| \__ \/ _/ _` | ' \
/_/ \_\_|| .__/\___|_|   |___/\__\__,_|_||_|
         |_|   AlperScan  TCP Port Tarayici
"""

# Yaygin portlar icin kucuk bir servis sozlugu
COMMON = {
    21: "ftp", 22: "ssh", 23: "telnet", 25: "smtp", 53: "dns",
    80: "http", 110: "pop3", 143: "imap", 443: "https", 445: "smb",
    3306: "mysql", 3389: "rdp", 5432: "postgres", 6379: "redis",
    8080: "http-alt", 8443: "https-alt",
}


def parse_ports(spec):
    """'1-1024' veya '22,80,443' veya '80' gibi ifadeleri port listesine cevirir."""
    ports = set()
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            ports.update(range(int(a), int(b) + 1))
        elif part:
            ports.add(int(part))
    return sorted(p for p in ports if 0 < p <= 65535)


def grab_banner(sock):
    """Acik bir porttan kisa bir banner okumaya calisir."""
    try:
        sock.settimeout(1.0)
        data = sock.recv(100)
        return data.decode(errors="ignore").strip()
    except Exception:
        return ""


def scan_port(host, port, timeout):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            if s.connect_ex((host, port)) == 0:
                return port, COMMON.get(port, "bilinmiyor"), grab_banner(s)
    except Exception:
        pass
    return None


def main():
    ap = argparse.ArgumentParser(description="AlperScan - TCP port tarayici")
    ap.add_argument("host", help="Hedef IP veya alan adi (sadece izinli hedefler!)")
    ap.add_argument("-p", "--ports", default="1-1024", help="Port araligi (varsayilan 1-1024)")
    ap.add_argument("-t", "--threads", type=int, default=200, help="Es zamanli thread sayisi")
    ap.add_argument("--timeout", type=float, default=0.5, help="Baglanti timeout (sn)")
    args = ap.parse_args()

    print(BANNER)

    try:
        ip = socket.gethostbyname(args.host)
    except socket.gaierror:
        print(f"[!] Hedef cozulemedi: {args.host}")
        sys.exit(1)

    ports = parse_ports(args.ports)
    print(f"[*] Hedef     : {args.host} ({ip})")
    print(f"[*] Port sayi : {len(ports)}")
    print(f"[*] Baslangic : {datetime.now():%H:%M:%S}\n")

    found = []
    with ThreadPoolExecutor(max_workers=args.threads) as ex:
        futures = [ex.submit(scan_port, ip, p, args.timeout) for p in ports]
        for fut in as_completed(futures):
            r = fut.result()
            if r:
                port, svc, banner = r
                found.append(r)
                extra = f"  | {banner}" if banner else ""
                print(f"[+] {port:>5}/tcp  acik   {svc}{extra}")

    print(f"\n[*] Bitti. {len(found)} acik port bulundu.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[!] Kullanici iptal etti.")
