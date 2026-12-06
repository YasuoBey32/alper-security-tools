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

echo -e "${GREEN}[2/6]${X} Gerekli paketler kuruluyor..."
# mpv = hacker muzigi icin oynatici
pkg install -y python git termux-api mpv

echo -e "${GREEN}[3/6]${X} Python kutuphaneleri..."
# NOT: Termux'ta 'pip install --upgrade pip' YASAKTIR (python-pip paketini bozar).
# pip'i guncellemek istersen:  pkg install python-pip
pip install scapy dnspython

echo -e "${GREEN}[4/6]${X} Yesil hacker temasi uygulaniyor..."
mkdir -p "$HOME/.termux"
cp "$DIR/assets/colors.properties" "$HOME/.termux/colors.properties"
termux-reload-settings 2>/dev/null

echo -e "${GREEN}[5/6]${X} Wallpaper ayarlaniyor (Termux:API gerekir)..."
# NOT: Termux:API UYGULAMASI yuklu degilse termux-wallpaper sonsuza kadar
# bekleyip takilir. Bu yuzden 'timeout' ile sariyoruz; takilirsa gecer.
if command -v termux-wallpaper >/dev/null 2>&1; then
  if timeout 12 termux-wallpaper -f "$DIR/assets/wallpaper.png" >/dev/null 2>&1; then
    echo -e "    ${GREEN}Wallpaper ayarlandi.${X}"
  else
    echo -e "    ${RED}Wallpaper atlandi ('Termux:API' UYGULAMASINI kur, sadece paket yetmez).${X}"
  fi
else
  echo -e "    ${RED}termux-wallpaper yok. 'Termux:API' uygulamasini Play/F-Droid'den kur.${X}"
fi

echo -e "${GREEN}[6/6]${X} Termux acilis hacker giris ekrani (muzik + sifre) kuruluyor..."
HOOK="source \"$DIR/termux-login.sh\""
touch "$HOME/.bashrc"
if grep -qF "termux-login.sh" "$HOME/.bashrc"; then
  echo -e "    ${CY}Zaten kurulu.${X}"
else
  printf '\n# AlperTools - acilis hacker giris ekrani\n%s\n' "$HOOK" >> "$HOME/.bashrc"
  echo -e "    ${GREEN}.bashrc'ye eklendi.${X}"
fi

echo -e "\n${GREEN}[+] Kurulum bitti!${X}"
echo -e "${CY}Termux'u kapatip tekrar ac${X} -> hacker giris ekrani + muzik gelir."
echo -e "${CY}Giris:${X} kullanici ${GREEN}alper${X} / sifre ${GREEN}16${X}"
echo -e "${CY}Icerdeki kisayollar:${X} ${GREEN}alper${X}, ${GREEN}tara <ip>${X}, ${GREEN}osint <alan>${X}, ${GREEN}yardim${X}\n"
echo -e "${RED}Not:${X} Muzik icin assets/intro.mp3 kullanilir; Termux:API varsa termux-media-player da calisir.\n"
