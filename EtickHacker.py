import os
import time
import shutil
import random
import sys
import termios
import tty

# Gerekli paketler ve kurulacak komutlar
paketler = {
    "nmap": "pkg install -y nmap",
    "whois": "pkg install -y whois",
    "hydra": "pkg install -y hydra",
    "git": "pkg install -y git",
    "python": "pkg install -y python",
    "metasploit": "pkg install -y unstable-repo && pkg install -y metasploit",
    "curl": "pkg install -y curl",
    "php": "pkg install -y php",
    "perl": "pkg install -y perl",
    "ruby": "pkg install -y ruby",
    "clang": "pkg install -y clang",
    "netcat": "pkg install -y netcat"
}

# Repo tabanlı araçlar (git clone ile kurulacaklar)
git_araçlar = {
    "sqlmap": "https://github.com/sqlmapproject/sqlmap",
    "routersploit": "https://github.com/threat9/routersploit",
    "setoolkit": "https://github.com/trustedsec/social-engineer-toolkit",
    "zphisher": "https://github.com/htr-tech/zphisher",
    "sublist3r": "https://github.com/aboul3la/Sublist3r",
    "xssstrike": "https://github.com/s0md3v/XSStrike",
    "dirsearch": "https://github.com/maurosoria/dirsearch"
}

menu_items = [
    "Nmap (Port Tarama)",
    "Whois (Domain Bilgisi)",
    "SQLMap (SQL Injection Testi)",
    "Hydra (Brute Force)",
    "Metasploit Framework",
    "RouterSploit (IoT Exploits)",
    "SEToolkit (Phishing/Sosyal Müh.)",
    "ZPhisher (Phishing Araçları)",
    "Sublist3r (Subdomain Bulma)",
    "Nikto (Web Zafiyet Tarama)",
    "XSStrike (XSS Testleri)",
    "Dirsearch (Dizin & Dosya Bulma)",
    "Netcat (Port Dinleme/Transfer)",
    "WhatWeb (Web Teknolojisi Analizi)",
    "Çıkış"
]

def react_native_like_banner():
    shapes = [
        r"""
         ┏━━━┓
         ┃ # ┃   React Native Install Success!
         ┗━━━┛
        """,
        r"""
        ████████████████
        █              █
        █   # HACKED   █
        █              █
        ████████████████
        """,
        r"""
        ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄
        █   # Setup   █
        █   Complete █
        ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀
        """,
        r"""
        <==[Ethical Hacker]==>
        |  # All tools ready  |
        <=====================>
        """,
        r"""
        ╔═══════════════════╗
        ║   # Installation  ║
        ║      Finished!    ║
        ╚═══════════════════╝
        """,
        r"""
        .-----------------.
        | # SYSTEM READY! |
        '-----------------'
        """,
        r"""
        ┌─────────────────────────────┐
        │  # Welcome to Terminal!     │
        │  All packages configured.   │
        └─────────────────────────────┘
        """,
        r"""
        ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
        ⣿      # READY!         ⣿
        ⣿ Ethical Hacker Menu   ⣿
        ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
        """,
        r"""
         _____   ____  __    __
        | ____| |  _ \ \ \  / /
        |  _|   | | | | \ \/ / 
        | |___  | |_| |  \  /  
        |_____| |____/    \/   
        # SYSTEM SETUP DONE!
        """
    ]
    print(random.choice(shapes))
    time.sleep(1.2)

# Paket kontrol ve kurulum
def paket_kurulum():
    print("\033[96mGerekli paketler kontrol ediliyor...\033[0m")
    for komut in paketler.keys():
        if shutil.which(komut) is None:
            print(f"\033[93m{komut} kuruluyor...\033[0m")
            os.system(paketler[komut])
        else:
            print(f"\033[92m{komut} zaten kurulu.\033[0m")
    for klasör, repo in git_araçlar.items():
        if not os.path.exists(klasör):
            print(f"\033[93m{klasör} indiriliyor...\033[0m")
            os.system(f"git clone {repo}")
        else:
            print(f"\033[92m{klasör} zaten mevcut.\033[0m")
    time.sleep(0.8)
    print("\033[96mKurulum tamamlandı!\033[0m")
    react_native_like_banner()
    time.sleep(1)

def ascii_banner():
    os.system("clear")
    banner = [
        '╭━┳━╭━╭━╮',
        '┃┈┈┈┣▅╋▅┫┃',
        '┃┈┃┈╰━╰━━━━━━╮',
        '╰┳╯┈┈┈┈┈┈┈┈┈◢▉◣',
        '╲┃┈┈┈┈┈┈┈┈┈┈▉▉▉',
        '╲┃┈┈┈┈┈┈┈┈┈┈◥▉◤',
        '╲┃┈┈┈┈╭━┳━━━━╯',
        '╲┣━━━━━━┫',
        '╲┃┈┈┈┈┈┈┃',
        '__________\n'
    ]
    for line in banner:
        print(f"\033[95m{line}\033[0m")
        time.sleep(0.06)
    print("\033[94m# Etik Hacker Terminal Menu\n\033[0m")
    time.sleep(0.2)

def draw_menu(selected_idx):
    print("""
\033[96m==================================
         Etik Hacker Menü 
==================================\033[0m""")
    for idx, item in enumerate(menu_items):
        if idx == selected_idx:
            print(f"\033[92m> [{idx+1}] {item}\033[0m")
        else:
            print(f"  [{idx+1}] {item}")
    print("\033[96m==================================\033[0m")

def get_key():
    # Tek karakterli input ve ok tuşu yakalama
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(sys.stdin.fileno())
        ch1 = sys.stdin.read(1)
        if ch1 == '\x1b':  # arrow keys (escape sequence)
            ch2 = sys.stdin.read(1)
            ch3 = sys.stdin.read(1)
            if ch2 == '[':
                if ch3 == 'A':
                    return 'UP'
                elif ch3 == 'B':
                    return 'DOWN'
            return None
        elif ch1 == '\n':
            return 'ENTER'
        else:
            return ch1
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

def run_nmap():
    hedef = input("\033[93mHedef IP/Domain: \033[0m")
    os.system(f"nmap -sV {hedef}")

def run_whois():
    site = input("\033[93mDomain: \033[0m")
    os.system(f"whois {site}")

def run_sqlmap():
    url = input("\033[93mTest edilecek URL: \033[0m")
    os.system(f"python sqlmap/sqlmap.py -u '{url}' --dbs")

def run_hydra():
    hedef = input("\033[93mHedef IP/Domain: \033[0m")
    servis = input("\033[93mServis (ssh/ftp/http-get): \033[0m")
    kullanıcı = input("\033[93mKullanıcı adı: \033[0m")
    wordlist = input("\033[93mWordlist yolu: \033[0m")
    os.system(f"hydra -l {kullanıcı} -P {wordlist} {hedef} {servis}")

def run_metasploit():
    os.system("msfconsole")

def run_routersploit():
    os.system("python routersploit/rsf.py")

def run_setoolkit():
    os.system("python setoolkit/se.py")

def run_zphisher():
    os.system("bash zphisher/zphisher.sh")

def run_sublist3r():
    domain = input("\033[93mDomain: \033[0m")
    os.system(f"python sublist3r/sublist3r.py -d {domain}")

def run_nikto():
    os.system("nikto -h http://testphp.vulnweb.com")

def run_xsstrike():
    url = input("\033[93mTest URL: \033[0m")
    os.system(f"python xssstrike/xsstrike.py -u {url}")

def run_dirsearch():
    url = input("\033[93mHedef URL: \033[0m")
    os.system(f"python dirsearch/dirsearch.py -u {url}")

def run_netcat():
    print("\033[93mÖrnek: nc -lvp 4444  (port dinleme)\033[0m")
    os.system("nc -h")

def run_whatweb():
    hedef = input("\033[93mHedef site: \033[0m")
    os.system(f"whatweb {hedef}")

def closing_banner():
    shapes = [
        r"""
        ┏━━━┓
        ┃ # ┃  Güle güle! 
        ┗━━━┛
        """,
        r"""
        ⣿⣿⣿⣿⣿⣿⣿⣿⣿
        ⣿  Çıkış yapılıyor... ⣿
        ⣿⣿⣿⣿⣿⣿⣿⣿⣿
        """,
        r"""
        .-----------------.
        |    See you!     |
        '-----------------'
        """,
        r"""
        <===[Session End]===>
        |  # Goodbye hacker! |
        <===================>
        """
    ]
    print(random.choice(shapes))
    time.sleep(1)

# =======================
# Ana Program (Yön tuşu ile)
# =======================
paket_kurulum()
selected_idx = 0

while True:
    ascii_banner()
    draw_menu(selected_idx)
    print("\033[94mYukarı/Aşağı tuşlarıyla seç, ENTER ile çalıştır\033[0m")
    key = get_key()
    if key == 'UP':
        selected_idx = (selected_idx - 1) % len(menu_items)
    elif key == 'DOWN':
        selected_idx = (selected_idx + 1) % len(menu_items)
    elif key == 'ENTER':
        if selected_idx == 0: run_nmap()
        elif selected_idx == 1: run_whois()
        elif selected_idx == 2: run_sqlmap()
        elif selected_idx == 3: run_hydra()
        elif selected_idx == 4: run_metasploit()
        elif selected_idx == 5: run_routersploit()
        elif selected_idx == 6: run_setoolkit()
        elif selected_idx == 7: run_zphisher()
        elif selected_idx == 8: run_sublist3r()
        elif selected_idx == 9: run_nikto()
        elif selected_idx == 10: run_xsstrike()
        elif selected_idx == 11: run_dirsearch()
        elif selected_idx == 12: run_netcat()
        elif selected_idx == 13: run_whatweb()
        elif selected_idx == 14:
            print("\033[91mGörüşürüz!\033[0m")
            closing_banner()
            break
        else:
            print("\033[91mGeçersiz seçim!\033[0m")
            time.sleep(1.2)
    else:
        pass  # Diğer tuşları yok say
    time.sleep(0.05)
