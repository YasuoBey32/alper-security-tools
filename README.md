<div align="center">

```
   █████╗ ██╗     ██████╗ ███████╗██████╗
  ██╔══██╗██║     ██╔══██╗██╔════╝██╔══██╗
  ███████║██║     ██████╔╝█████╗  ██████╔╝
  ██╔══██║██║     ██╔═══╝ ██╔══╝  ██╔══██╗
  ██║  ██║███████╗██║     ███████╗██║  ██║
  ╚═╝  ╚═╝╚══════╝╚═╝     ╚══════╝╚═╝  ╚═╝
        S E C U R I T Y   T O O L K I T
```

**7 araçlık, saf Python siber güvenlik cephaneliği**

![Python](https://img.shields.io/badge/python-3.8+-blue?style=for-the-badge&logo=python)
![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20Kali%20%7C%20Termux-black?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/status-active-success?style=for-the-badge)

</div>

---

> ⚠️ **YASAL UYARI**
> Bu araçlar yalnızca **kendi sistemlerinde** ya da **yazılı izin aldığın hedeflerde** eğitim ve savunma amaçlı kullanılmak içindir. İzinsiz tarama, dinleme veya erişim birçok ülkede **suçtur**. Sorumluluk tamamen kullanıcıya aittir.

---

## 🧰 Araçlar

| # | Araç | Ne yapar |
|---|------|----------|
| 1 | **AlperScan** | Çok-thread'li TCP port tarayıcı + servis & banner tanıma, `--top`, `--save` |
| 2 | **AlperSniff** | Scapy tabanlı paket koklayıcı + protokol & "en çok konuşan" özeti |
| 3 | **AlperOSINT** | Alan adı istihbaratı (DNS, 30+ subdomain, WHOIS, HTTP, SSL), `--save` |
| 4 | **AlperHash** | Hash üret / algoritma tanı / sözlük ile kır + ilerleme & hız (eğitim) |
| 5 | **AlperARP** | Yerel ağdaki canlı cihazları bulan ARP tarayıcı + üretici (OUI) tahmini |
| 6 | **AlperDNS** | DNS kayıt sorgulama (A, MX, TXT, NS, SOA, CAA... `-t ALL`) + ters DNS |
| 7 | **AlperSweep** | ICMP/ping ağ tarama + opsiyonel isim çözme (`-r`) |

> 🆕 **v2.0** — Tüm araçlar artık ortak `alperlib.py` üzerinden **renkli hacker arayüzü**, harf harf akan açılış ve **rapor kaydetme** (`--save json|txt` → `raporlar/`) özelliklerini paylaşıyor. Launcher'a canlı **durum çubuğu** ve **[R] Raporlar** menüsü eklendi.

## 🎛️ Tek Çatı: ALPER FRAMEWORK

Tüm araçları menüden çalıştıran, **İngilizce / Türkçe** iki dilli, renkli hacker arayüzü:

```bash
python3 alper.py
```

`[L]` ile dili değiştir, numarayla aracı seç, argümanları gir — gerisi hazır.

## ⚡ Kurulum

```bash
git clone https://github.com/YasuoBey32/alper-security-tools.git
cd alper-security-tools
pip install scapy dnspython   # bazı araçlar için
```

## 🔐 Termux Açılış Hacker Giriş Ekranı (`termux-login.sh`)

Termux'u **her açtığında**:
1. **Matrix yağmuru** + "sisteme erişiliyor" açılış animasyonu akar.
2. `assets/intro.mp3` **hacker müziği** arka planda çalar (`mpv`/`termux-media-player` varsa).
3. **Kullanıcı adı & şifre** sorar — varsayılan: `alper` / `16`.
4. Onaylanınca büyük **kurukafa + ALPER ASCII banner**, **neofetch tarzı sistem bilgisi** (`sistem`) ve özel hacker prompt'u (`H4CK3R[ALPER]:~ #`) gelir.

Banner'ı tekrar görmek için: `banner` · Sistem bilgisi: `sistem`

Kurulum (setup script bunu otomatik yapar) ya da elle:
```bash
echo 'source ~/alper-security-tools/termux-login.sh' >> ~/.bashrc
```

Kullanıcı adı / şifreyi değiştirmek için `termux-login.sh` içindeki `ALPER_USER` ve `ALPER_PASS` satırlarını düzenle.

> ⚠️ Bu giriş ekranı **kozmetik** bir kilittir — gerçek bir güvenlik katmanı değildir (teknik bilen biri `.bashrc`'yi atlayabilir). Sadece tema/hava içindir.

### 🧩 Kolaylaştırılmış kısayollar (giriş sonrası)
| Komut | Ne yapar |
|-------|----------|
| `alper` | Cephanelik menüsünü açar (7 araç) |
| `tara <ip>` | Hızlı port taraması (`--top`) |
| `osint <alan>` | Alan adı istihbaratı (DNS/WHOIS/SSL) |
| `yardim` | Tüm kısayolları gösterir |

## 🎨 Launcher (`alper.py`)

`python3 alper.py` → **şifre sormadan** direkt kısa açılış + cephanelik menüsü (giriş artık Termux açılışında). Canlı durum çubuğu, `[R]` rapor menüsü, `[L]` TR/EN.

Yeşil/siyah Termux teması `assets/colors.properties` içinde; wallpaper `assets/wallpaper.png`.

## 📱 Termux (Android) — Adım Adım Rehber

### 1. Termux'u kur
Play Store'dan değil, **F-Droid** veya **GitHub**'dan güncel Termux'u kur (Play Store sürümü eski).
Wallpaper ve müzik için ayrıca **Termux:API** uygulamasını da kur.

### 2. Temel paketler
```bash
pkg update -y && pkg upgrade -y
pkg install -y python git termux-api
```

### 3. Depoyu indir
```bash
git clone https://github.com/YasuoBey32/alper-security-tools.git
cd alper-security-tools
```

### 4. Python kütüphaneleri
```bash
pip install scapy dnspython
```
> ⚠️ Termux'ta **`pip install --upgrade pip` YAPMA** — "Installing pip is forbidden" hatası verir ve python-pip paketini bozabilir. pip'i güncellemen gerekirse: `pkg install python-pip`.

### 5. Tek komutla kurulum (tema + wallpaper dahil)
```bash
bash setup-termux.sh
```
Bu script paketleri kurar, yeşil temayı uygular, (Termux:API varsa) wallpaper'ı ayarlar ve **açılış hacker giriş ekranını `.bashrc`'ye bağlar**.

### 6. Termux'u kapat & tekrar aç
Artık Termux her açıldığında **matrix açılışı + hacker müziği + giriş ekranı** gelir.
Giriş: kullanıcı **alper** · şifre **16** → sonra `alper` yazıp menüyü aç.

### 7. (Elle) tema ve wallpaper
```bash
cp assets/colors.properties ~/.termux/colors.properties
termux-reload-settings
termux-wallpaper -f assets/wallpaper.png
```

| Araç | Kali | Termux |
|------|:----:|:------:|
| AlperScan / AlperOSINT / AlperHash / AlperDNS / AlperSweep | ✅ | ✅ |
| AlperSniff / AlperARP (Scapy, ham soket) | ✅ | ⚠️ root gerekir |

> Termux'ta Scapy araçları ham soket kullandığı için **root** ister. Rootsuz cihazda diğer 5 araç sorunsuz çalışır. Kali'de hepsi direkt çalışır.

## 🚀 Kullanım

```bash
python3 alperscan.py 127.0.0.1 -p 1-1024 --save json
python3 alperscan.py 10.0.0.5 --top              # en yaygın 20 port
sudo python3 alpersniff.py -i wlan0 -c 100
python3 alperosint.py example.com --save json    # DNS + WHOIS + SSL rapor
python3 alperhash.py id 5f4dcc3b5aa765d61d8327deb882cf99
python3 alperhash.py crack -a md5 <hash> -w wordlist.txt
sudo python3 alperarp.py 192.168.1.0/24 --save txt
python3 alperdns.py example.com -t ALL --save json
python3 alpersweep.py 192.168.1.0/24 -r          # isim çözmeli
```

Her aracın detayı için: `python3 <araç>.py -h`

> 💾 **Rapor:** `--save json` veya `--save txt` eklersen sonuç `raporlar/` klasörüne kaydedilir. Launcher'da **[R]** ile hepsini listeleyebilirsin.
> 🎨 **Renksiz çıktı** istersen: `NO_COLOR=1`. Animasyonları atlamak için: `ALPER_FAST=1`.

## 📜 Lisans

MIT — özgürce kullan, öğren, geliştir. Sorumlu ve yasal kullan.

---

<div align="center">
<sub>Made with ☕ by <b>Alper</b> · eğitim & savunma amaçlı</sub>
</div>
