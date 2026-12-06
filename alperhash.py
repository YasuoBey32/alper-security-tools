#!/usr/bin/env python3
"""
AlperHash - Hash uretme, tanima ve sozluk-tabanli kirma araci (egitim amacli).
Kendi test hash'lerinde kullan. Baskasinin parolasini kirmak suctur.

Kullanim:
    python3 alperhash.py make -a sha256 "parola"
    python3 alperhash.py id  5f4dcc3b5aa765d61d8327deb882cf99
    python3 alperhash.py crack -a md5 5f4dcc3b5aa765d61d8327deb882cf99 -w wordlist.txt
"""

import argparse
import hashlib
import time

from alperlib import C, boot, err, hacker_banner, info, ok, warn

BANNER = r"""
 _   _                _  _         _
/_\ | |_ __  ___ _ _ | || |__ _ __| |_
/ _ \| | '_ \/ -_) '_|| __ / _` (_-< ' \
/_/ \_\_| .__/\___|_| |_||_\__,_/__/_||_|  AlperHash
        |_|
"""

# hash uzunlugu -> olasi algoritmalar
LENGTHS = {32: ["md5", "md4"], 40: ["sha1"], 56: ["sha224"],
           64: ["sha256", "sha3_256"], 96: ["sha384"],
           128: ["sha512", "sha3_512"]}


def make(algo, text):
    try:
        h = hashlib.new(algo)
    except ValueError:
        err(f"Bilinmeyen algoritma: {algo}")
        return
    h.update(text.encode())
    print(f"{C.CYAN}{algo}{C.RESET}: {C.GREEN}{h.hexdigest()}{C.RESET}")


def identify(h):
    h = h.strip()
    info(f"Uzunluk: {len(h)} karakter")
    if not all(c in "0123456789abcdefABCDEF" for c in h):
        warn("Hex olmayan karakterler var; base64 ya da farkli bir kodlama olabilir.")
    guesses = LENGTHS.get(len(h), [])
    if guesses:
        ok(f"Olasi algoritma(lar): {C.GREEN}{', '.join(guesses)}{C.RESET}")
    else:
        err("Bilinen bir uzunluga uymuyor.")


def crack(algo, target, wordlist):
    target = target.lower()
    try:
        algo_ok = hashlib.new(algo)  # noqa: F841 - gecerlilik kontrolu
    except ValueError:
        err(f"Bilinmeyen algoritma: {algo}")
        return
    start = time.time()
    tried = 0
    try:
        with open(wordlist, encoding="utf-8", errors="ignore") as f:
            for word in f:
                word = word.strip()
                tried += 1
                h = hashlib.new(algo)
                h.update(word.encode())
                if h.hexdigest() == target:
                    took = time.time() - start
                    ok(f"BULUNDU ({tried}. deneme, {took:.2f} sn): "
                       f"{C.BOLD}{C.GREEN}{word}{C.RESET}")
                    return
                if tried % 50000 == 0:
                    info(f"{tried} deneme...")
        err(f"Sozlukte eslesme yok ({tried} deneme).")
    except FileNotFoundError:
        err(f"Sozluk bulunamadi: {wordlist}")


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
    hacker_banner(BANNER, "hash uret / tani / kir")
    boot("AlperHash")
    if args.cmd == "make":
        make(args.algo, args.text)
    elif args.cmd == "id":
        identify(args.hash)
    elif args.cmd == "crack":
        crack(args.algo, args.hash, args.wordlist)


if __name__ == "__main__":
    main()
