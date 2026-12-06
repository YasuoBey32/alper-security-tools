#!/usr/bin/env python3
"""
AlperHash - Hash uretme, tanima ve sozluk-tabanli kirma araci (egitim amacli).
Kendi test hash'lerinde kullan. Baskasinin parolasini kirmak suçtur.

Kullanim:
    python3 alperhash.py make -a sha256 "parola"
    python3 alperhash.py id  5f4dcc3b5aa765d61d8327deb882cf99
    python3 alperhash.py crack -a md5 5f4dcc3b5aa765d61d8327deb882cf99 -w wordlist.txt
"""

import argparse
import hashlib

BANNER = r"""
 _   _                _  _         _
/_\ | |_ __  ___ _ _ | || |__ _ __| |_
/ _ \| | '_ \/ -_) '_|| __ / _` (_-< ' \
/_/ \_\_| .__/\___|_| |_||_\__,_/__/_||_|  AlperHash
        |_|   hash uret / tani / kir
"""

# hash uzunlugu -> olasi algoritmalar
LENGTHS = {32: ["md5"], 40: ["sha1"], 64: ["sha256"], 128: ["sha512"]}


def make(algo, text):
    h = hashlib.new(algo)
    h.update(text.encode())
    print(f"{algo}: {h.hexdigest()}")


def identify(h):
    print(f"[*] Uzunluk: {len(h)} karakter")
    guesses = LENGTHS.get(len(h), [])
    if guesses:
        print(f"[+] Olasi algoritma(lar): {', '.join(guesses)}")
    else:
        print("[!] Bilinen bir uzunluga uymuyor.")


def crack(algo, target, wordlist):
    target = target.lower()
    try:
        with open(wordlist, encoding="utf-8", errors="ignore") as f:
            for i, word in enumerate(f, 1):
                word = word.strip()
                h = hashlib.new(algo)
                h.update(word.encode())
                if h.hexdigest() == target:
                    print(f"[+] BULUNDU ({i}. deneme): {word}")
                    return
        print("[!] Sozlukte eslesme yok.")
    except FileNotFoundError:
        print(f"[!] Sozluk bulunamadi: {wordlist}")


def main():
    ap = argparse.ArgumentParser(description="AlperHash")
    sub = ap.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("make", help="hash uret")
    m.add_argument("-a", "--algo", default="sha256")
    m.add_argument("text")

    i = sub.add_parser("id", help="hash algoritmasini tahmin et")
    i.add_argument("hash")

    c = sub.add_parser("crack", help="sozluk ile kir")
    c.add_argument("-a", "--algo", default="md5")
    c.add_argument("hash")
    c.add_argument("-w", "--wordlist", required=True)

    args = ap.parse_args()
    print(BANNER)
    if args.cmd == "make":
        make(args.algo, args.text)
    elif args.cmd == "id":
        identify(args.hash)
    elif args.cmd == "crack":
        crack(args.algo, args.hash, args.wordlist)


if __name__ == "__main__":
    main()
