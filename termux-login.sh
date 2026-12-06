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

login() {
    clear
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
            printf "%b  Hos geldin, %s. Sistem senin.%b\n\n" "$G" "$ALPER_USER" "$X"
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
