#!/usr/bin/env python3
"""
AlperScan - Hizli, cok-threadli TCP port tarayici (hacker arayuzlu).
Yalnizca KENDI sistemlerinde ya da yazili izin aldigin hedeflerde kullan.
Izinsiz port taramasi bircok ulkede suctur.

Kullanim:
    python3 alperscan.py 127.0.0.1 -p 1-1024
    python3 alperscan.py scanme.nmap.org -p 20-100 -t 100 --save json
    python3 alperscan.py 10.0.0.5 --top          # en yaygin 20 port
"""

import argparse
import socket
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

from alperlib import C, boot, err, hacker_banner, info, ok, save_report

BANNER = r"""
   _   _                  ____
  /_\ | | _ __  ___ _ _  / __| __ __ _ _ _
 / _ \| || '_ \/ -_) '_| \__ \/ _/ _` | ' \
/_/ \_\_|| .__/\___|_|   |___/\__\__,_|_||_|
         |_|   AlperScan
"""

COMMON = {
    21: "ftp", 22: "ssh", 23: "telnet", 25: "smtp", 53: "dns",
    80: "http", 110: "pop3", 139: "netbios", 143: "imap", 443: "https",
    445: "smb", 993: "imaps", 995: "pop3s", 1433: "mssql", 1521: "oracle",
    3306: "mysql", 3389: "rdp", 5432: "postgres", 5900: "vnc", 6379: "redis",
    8080: "http-alt", 8443: "https-alt", 27017: "mongodb",
}

TOP_PORTS = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445,
             993, 995, 1433, 3306, 3389, 5432, 5900, 6379, 8080]


def parse_ports(spec):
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
    ap.add_argument("--top", action="store_true", help="En yaygin 20 portu tara")
    ap.add_argument("-t", "--threads", type=int, default=200, help="Es zamanli thread sayisi")
    ap.add_argument("--timeout", type=float, default=0.5, help="Baglanti timeout (sn)")
    ap.add_argument("--save", choices=["json", "txt"], help="Sonucu raporlar/ klasorune kaydet")
    args = ap.parse_args()

    hacker_banner(BANNER, "cok-threadli TCP port tarayici")
    boot("AlperScan")

    try:
        ip = socket.gethostbyname(args.host)
    except socket.gaierror:
        err(f"Hedef cozulemedi: {args.host}")
        sys.exit(1)

    ports = TOP_PORTS if args.top else parse_ports(args.ports)
    info(f"Hedef     : {C.BOLD}{args.host}{C.RESET} ({ip})")
    info(f"Port sayi : {len(ports)}")
    info(f"Baslangic : {datetime.now():%H:%M:%S}\n")

    found = []
    start = datetime.now()
    with ThreadPoolExecutor(max_workers=args.threads) as ex:
        futures = [ex.submit(scan_port, ip, p, args.timeout) for p in ports]
        for fut in as_completed(futures):
            r = fut.result()
            if r:
                port, svc, banner = r
                found.append(r)
                extra = f"  {C.GRAY}|{C.RESET} {banner}" if banner else ""
                ok(f"{C.BOLD}{port:>5}/tcp{C.RESET}  {C.GREEN}acik{C.RESET}   "
                   f"{C.CYAN}{svc}{C.RESET}{extra}")

    took = (datetime.now() - start).total_seconds()
    print()
    info(f"Bitti. {C.BOLD}{len(found)}{C.RESET} acik port bulundu ({took:.1f} sn).")

    if args.save and found:
        rows = [{"port": p, "servis": s, "banner": b} for p, s, b in sorted(found)]
        save_report("alperscan", f"{args.host}", {"ip": ip, "acik_portlar": rows}, args.save)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print()
        err("Kullanici iptal etti.")
