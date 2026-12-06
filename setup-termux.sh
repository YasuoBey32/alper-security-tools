#!/data/data/com.termux/files/usr/bin/bash
# ALPER FRAMEWORK - Termux tek komut kurulum & tema
# Calistir:  bash setup-termux.sh

GREEN="\033[92m"; CY="\033[96m"; RED="\033[91m"; X="\033[0m"
echo -e "${GREEN}
   █████╗ ██╗     ██████╗ ███████╗██████╗
  ██╔══██╗██║     ██╔══██╗██╔════╝██╔══██╗
  ███████║██║     ██████╔╝█████╗  ██████╔╝
  ██╔══██║██║     ██╔═══╝ ██╔══╝  ██╔══██╗
  ██║  ██║███████╗██║     ███████╗██║  ██║
  ╚═╝  ╚═╝╚══════╝╚═╝     ╚══════╝╚═╝  ╚═╝${X}"
echo -e "${CY}        Termux kurulum basliyor...${X}\n"

DIR="$(cd "$(dirname "$0")" && pwd)"

echo -e "${GREEN}[1/5]${X} Paketler guncelleniyor..."
pkg update -y && pkg upgrade -y

echo -e "${GREEN}[2/5]${X} Gerekli paketler kuruluyor..."
pkg install -y python git termux-api

echo -e "${GREEN}[3/5]${X} Python kutuphaneleri..."
# NOT: Termux'ta 'pip install --upgrade pip' YASAKTIR (python-pip paketini bozar).
# pip'i guncellemek istersen:  pkg install python-pip
pip install scapy dnspython

echo -e "${GREEN}[4/5]${X} Yesil hacker temasi uygulaniyor..."
mkdir -p "$HOME/.termux"
cp "$DIR/assets/colors.properties" "$HOME/.termux/colors.properties"
termux-reload-settings 2>/dev/null

echo -e "${GREEN}[5/5]${X} Wallpaper ayarlaniyor (Termux:API gerekir)..."
if command -v termux-wallpaper >/dev/null 2>&1; then
  termux-wallpaper -f "$DIR/assets/wallpaper.png" 2>/dev/null \
    && echo -e "    ${GREEN}Wallpaper ayarlandi.${X}" \
    || echo -e "    ${RED}Wallpaper ayarlanamadi (Termux:API uygulamasini kur).${X}"
else
  echo -e "    ${RED}termux-wallpaper yok. 'Termux:API' uygulamasini Play/F-Droid'den kur.${X}"
fi

echo -e "\n${GREEN}[+] Kurulum bitti!${X}"
echo -e "${CY}Baslatmak icin:${X}  python3 \"$DIR/alper.py\""
echo -e "${CY}Giris:${X} kullanici ${GREEN}admin${X} / sifre ${GREEN}16${X}\n"
