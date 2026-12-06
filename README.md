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
| 1 | **AlperScan** | Çok-thread'li TCP port tarayıcı + servis & banner tanıma |
| 2 | **AlperSniff** | Scapy tabanlı paket koklayıcı & canlı trafik analizi |
| 3 | **AlperOSINT** | Alan adı açık-kaynak istihbaratı (DNS, subdomain, HTTP, SSL) |
| 4 | **AlperHash** | Hash üret / algoritma tanı / sözlük ile kır (eğitim) |
| 5 | **AlperARP** | Yerel ağdaki canlı cihazları bulan ARP tarayıcı |
| 6 | **AlperDNS** | DNS kayıt sorgulama (A, MX, TXT, NS) + ters DNS |
| 7 | **AlperSweep** | ICMP/ping tabanlı ağ tarama (host discovery) |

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

## 📱 Termux (Android) & Kali

Hepsi saf Python, Kali ve Termux'ta çalışır.

```bash
pkg update && pkg install python root-repo
pip install scapy dnspython
python3 alper.py
```

| Araç | Kali | Termux |
|------|:----:|:------:|
| AlperScan / AlperOSINT / AlperHash / AlperDNS / AlperSweep | ✅ | ✅ |
| AlperSniff / AlperARP (Scapy, ham soket) | ✅ | ⚠️ root gerekir (`tsu`/rootlu cihaz) |

> Termux'ta Scapy araçları ham soket kullandığı için **root** ister. Rootsuz cihazda diğer 5 araç sorunsuz çalışır.

## 🚀 Kullanım

```bash
python3 alperscan.py 127.0.0.1 -p 1-1024
sudo python3 alpersniff.py -i wlan0 -c 100
python3 alperosint.py example.com
python3 alperhash.py id 5f4dcc3b5aa765d61d8327deb882cf99
sudo python3 alperarp.py 192.168.1.0/24
python3 alperdns.py example.com -t MX,TXT,NS
python3 alpersweep.py 192.168.1.0/24
```

Her aracın detayı için: `python3 <araç>.py -h`

## 📜 Lisans

MIT — özgürce kullan, öğren, geliştir. Sorumlu ve yasal kullan.

---

<div align="center">
<sub>Made with ☕ by <b>Alper</b> · eğitim & savunma amaçlı</sub>
</div>
