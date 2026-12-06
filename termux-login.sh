#!/data/data/com.termux/files/usr/bin/bash
# =============================================================
#  AlperLock - Termux acilis hacker giris ekrani
#  Termux her acildiginda matrix acilisi + kullanici/sifre sorar.
#  NOT: Bu KOZMETIK bir kilittir, gercek bir guvenlik katmani degil.
#       (Teknik bilen biri .bashrc'yi atlatabilir.) Sadece "hava" icin.
#
#  Kurulum:  bu satiri ~/.bashrc'nin EN ALTINA ekle:
#       source ~/alper-security-tools/termux-login.sh
# =============================================================

# ---- giris bilgileri (istedigin gibi degistir) ----
ALPER_USER="alper"
ALPER_PASS="16"
MAX_TRY=3

# Zaten bu oturumda giris yapildiysa tekrar sorma
if [ -n "$ALPER_UNLOCKED" ]; then
    return 0 2>/dev/null || exit 0
fi

# Renkler
G='\033[92m'; R='\033[91m'; Y='\033[93m'; B='\033[96m'; D='\033[90m'; X='\033[0m'; BOLD='\033[1m'

HERE_DIR="$HOME/alper-security-tools"
MUSIC="$HERE_DIR/assets/intro.mp3"

play_music() {
    [ -f "$MUSIC" ] || return 0
    if command -v termux-media-player >/dev/null 2>&1; then
        termux-media-player play "$MUSIC" >/dev/null 2>&1 &
    elif command -v mpv >/dev/null 2>&1; then
        mpv --no-video --really-quiet "$MUSIC" >/dev/null 2>&1 &
    elif command -v ffplay >/dev/null 2>&1; then
        ffplay -nodisp -autoexit -loglevel quiet "$MUSIC" >/dev/null 2>&1 &
    fi
}

_cols() { stty size 2>/dev/null | awk '{print $2}' | grep -E '^[0-9]+$' || echo 48; }

matrix() {
    local cols; cols=$(_cols); [ "$cols" -gt 70 ] && cols=70
    local chars='01</>{}#$%&*ABCDEF10x'
    for i in $(seq 1 12); do
        local line=""
        for j in $(seq 1 "$cols"); do
            local c="${chars:RANDOM%${#chars}:1}"
            if [ $((RANDOM % 2)) -eq 0 ]; then line="$line${G}${c}"; else line="$line${D}${c}"; fi
        done
        printf "%b\n" "${line}${X}"
        sleep 0.03
    done
}

typeline() {
    local text="$1" color="${2:-$G}"
    local i ch
    for (( i=0; i<${#text}; i++ )); do
        ch="${text:$i:1}"
        printf "%b" "${color}${ch}${X}"
        sleep 0.008
    done
    printf "\n"
}

banner() {
    printf "%b" "$G"
    cat <<'EOF'

   █████╗ ██╗     ██████╗ ███████╗██████╗
  ██╔══██╗██║     ██╔══██╗██╔════╝██╔══██╗
  ███████║██║     ██████╔╝█████╗  ██████╔╝
  ██╔══██║██║     ██╔═══╝ ██╔══╝  ██╔══██╗
  ██║  ██║███████╗██║     ███████╗██║  ██║
  ╚═╝  ╚═╝╚══════╝╚═╝     ╚══════╝╚═╝  ╚═╝
EOF
    printf "%b        S E C U R E   T E R M I N A L%b\n\n" "$B" "$X"
}

boot_seq() {
    typeline "  [*] Baglanti kuruluyor..." "$D"
    typeline "  [*] Proxy zinciri: TOR -> VPN -> ???" "$D"
    typeline "  [+] Cekirdek modulleri yukleniyor" "$Y"
    typeline "  [!] YETKISIZ ERISIM TESPIT EDILMEDI" "$G"
    # yuzde bar
    local w=30
    printf "  ${G}["
    for i in $(seq 1 $w); do printf "█"; sleep 0.015; done
    printf "] 100%%${X}\n\n"
}

# Giris sonrasi buyuk kapsonlu hacker/kurukafa banner'i (T-mux-Banner tarzi)
alper_banner() {
    printf "%b" "$G"
    cat <<'EOF'

              ______
           .-"      "-.
          /            \
         |              |
         |,  .-.  .-.  ,|
         | )(_o/  \o_)( |
         |/     /\     \|
         (_     ^^     _)
          \__|IIIIII|__/
           | \IIIIII/ |
           \          /
            `--------`
EOF
    printf "%b" "$X"
    printf "%b" "$B"
    cat <<'EOF'
   █████╗ ██╗     ██████╗ ███████╗██████╗
  ██╔══██╗██║     ██╔══██╗██╔════╝██╔══██╗
  ███████║██║     ██████╔╝█████╗  ██████╔╝
  ██╔══██║██║     ██╔═══╝ ██╔══╝  ██╔══██╗
  ██║  ██║███████╗██║     ███████╗██║  ██║
  ╚═╝  ╚═╝╚══════╝╚═╝     ╚══════╝╚═╝  ╚═╝
EOF
    printf "%b        >> H4CK3R :: ALPER SECURITY <<%b\n\n" "$R" "$X"
}

# Neofetch tarzi sistem bilgisi
sistem() {
    local osv kern up sh pkgs model
    osv="Android $(getprop ro.build.version.release 2>/dev/null)"
    kern="$(uname -r 2>/dev/null)"
    up="$(uptime -p 2>/dev/null | sed 's/up //')"
    sh="$(basename "${SHELL:-bash}")"
    model="$(getprop ro.product.model 2>/dev/null)"
    pkgs="$(dpkg --get-selections 2>/dev/null | grep -c install)"
    [ -z "$up" ] && up="?"
    printf "  %b┌───────────────────────────────────────────┐%b\n" "$D" "$X"
    printf "  %b│%b  %bH4CK3R%b@%balper%b  %b%s%b\n"  "$D" "$X" "$Y" "$X" "$G" "$X" "$D" "$model" "$X"
    printf "  %b│%b  %bOS%b      : %s\n"      "$D" "$X" "$G" "$X" "$osv"
    printf "  %b│%b  %bKernel%b  : %s\n"      "$D" "$X" "$G" "$X" "$kern"
    printf "  %b│%b  %bUptime%b  : %s\n"      "$D" "$X" "$G" "$X" "$up"
    printf "  %b│%b  %bShell%b   : %s\n"      "$D" "$X" "$G" "$X" "$sh"
    printf "  %b│%b  %bPkgs%b    : %s\n"      "$D" "$X" "$G" "$X" "$pkgs"
    printf "  %b└───────────────────────────────────────────┘%b\n" "$D" "$X"
    printf "  %bKisayollar:%b %balper%b · %btara <ip>%b · %bosint <alan>%b · %byardim%b\n\n" \
        "$BOLD" "$X" "$G" "$X" "$G" "$X" "$G" "$X" "$G" "$X"
}

login() {
    clear
    play_music
    matrix
    clear
    banner
    boot_seq
    printf "%b  ┌─────────────────────────────────────┐\n" "$R"
    printf    "  │   G U V E N L I   G I R I S   G E R E K │\n"
    printf    "  └─────────────────────────────────────┘%b\n\n" "$X"
    local try=$MAX_TRY
    while [ "$try" -gt 0 ]; do
        printf "%b  kullanici adi > %b" "$B" "$X"; read -r u
        printf "%b  sifre         > %b" "$B" "$X"; read -rs p; echo
        if [ "$u" = "$ALPER_USER" ] && [ "$p" = "$ALPER_PASS" ]; then
            echo
            typeline "  [+] ERISIM ONAYLANDI :: ACCESS GRANTED" "$G"
            sleep 0.5
            export ALPER_UNLOCKED=1
            clear
            alper_banner
            sistem
            return 0
        fi
        try=$((try-1))
        printf "%b\n  [!] ERISIM REDDEDILDI. Kalan hak: %d\n%b" "$R" "$try" "$X"
        sleep 0.4
    done
    printf "%b\n  [X] SISTEM KILITLENDI.\n%b" "$R" "$X"
    sleep 0.6
    # Kilit: oturumu kapat (sourced oldugu icin Termux oturumu kapanir)
    exit 1
}

login

# ---- Ozel hacker prompt'u:  H4CK3R[ALPER]:~ #  ----
export PS1="\[\033[93m\]H4CK3R\[\033[92m\][\[\033[96m\]ALPER\[\033[92m\]]\[\033[90m\]:\[\033[96m\]\w\[\033[91m\] #\[\033[0m\] "

# ---- Kolaylastirilmis kisayollar (sourced oldugu icin oturumda kalir) ----
banner() { alper_banner; sistem; }   # banner'i tekrar goster
alper() { ( cd "$HERE_DIR" && python3 alper.py ); }
tara()  { ( cd "$HERE_DIR" && python3 alperscan.py "${1:-127.0.0.1}" --top ); }
osint() { ( cd "$HERE_DIR" && python3 alperosint.py "$@" ); }
tasra() { osint "$@"; }  # yazim kolayligi
yardim() {
    printf "\n${BOLD}  AlperTools kisayollari${X}\n"
    printf "  ${G}alper${X}           cephanelik menusu (7 arac)\n"
    printf "  ${G}tara <ip>${X}       hizli port taramasi (--top)\n"
    printf "  ${G}osint <alan>${X}    DNS/WHOIS/SSL istihbarati\n"
    printf "  ${G}cd $HERE_DIR${X}\n"
    printf "  ${D}  python3 alperdns.py <alan> -t ALL${X}\n"
    printf "  ${D}  python3 alpersweep.py 192.168.1.0/24 -r${X}\n"
    printf "  ${D}  python3 alperhash.py id <hash>${X}\n\n"
}
