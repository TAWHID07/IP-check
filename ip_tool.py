import sys
import time
import os
import json
import shutil
import subprocess
import signal
import threading
from datetime import datetime
import random
import math
import requests

def slow(text, delay=0.1):
    for c in text:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(delay)

os.system("clear")
cols = shutil.get_terminal_size((80, 40)).columns
pad = " " * ((cols - 16) // 2)
print("\n" * 6)
sys.stdout.write("\033[?25l" + pad)
slow("System Loading ")

spinner = ['◐', '◓', '◑', '◒']
for i in range(24):
    sys.stdout.write(f"\r{pad}System Loading \033[1;36m{spinner[i % 4]}\033[0m")
    sys.stdout.flush()
    time.sleep(0.1)

sys.stdout.write(f"\r{pad}System Loading \033[1;32m✔\033[0m\033[?25h\n")

print("\n")
print(" " * ((cols - 20) // 2) + "\033[1;32m", end="")
slow("Successfully Loaded!")
print("\033[0m")

name = input("\n\t\033[1;33mName: \033[0m")

a = random.randint(1, 20)
b = random.randint(1, 20)
while True:
    ans = input(f"\n\t\033[1;36mCaptcha ({a} + {b}) = \033[0m").strip()
    if ans.isdigit() and int(ans) == a + b:
        print("\t\033[1;32mCaptcha Verified!\033[0m")
        break
    else:
        print("\t\033[1;31mWrong! Try again.\033[0m")
        a = random.randint(1, 20)
        b = random.randint(1, 20)

print("\n\t\033[1;33mHello \033[1;32m" + name + "\033[1;33m, welcome!\033[0m")
time.sleep(1)

print("\n\t\033[1;32m", end="")
slow("Access Granted", 0.08)
print("\033[0m")

os.system('clear')

KALI = ['⠀⠀⠀⠀⠀⠀⠀⠀⡀⠤⠐⠂⣃⣑⣉⣉⣑⡑⠒⠔⢄⢀⠀⠀⠀⠀⠀⠀⠀⠀', '⠀⠀⠀⠀⠀⠀⠔⠁⣠⣦⣷⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⡀⠑⢀⠀⠀⠀⠀⠀⠀', '⠀⠀⢀⢴⠄⠀⠀⣾⣷⢿⡿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⠀⢀⣠⠀⠀⠀⠀', '⠀⢠⢾⠉⠀⠀⣸⢽⣞⣯⣯⣯⣯⣟⣷⣿⣾⣯⣿⡿⣿⣽⣿⡂⠀⠘⣳⡄⠀⠀', '⠀⣤⠁⠀⠀⠀⡺⣯⢟⠟⣝⣙⣭⣭⣭⣮⣧⣯⣽⣛⡝⢿⣾⡅⠀⠀⠀⠩⡤⠀', '⠀⣷⡁⣀⠤⡆⠙⣬⣶⣿⣿⣿⣿⣿⣿⣿⣿⢿⣿⣿⣿⣷⣜⠅⡤⢀⣀⡠⡿⠀', '⠀⢾⣯⣿⡎⡳⠈⠹⠿⡿⠟⠛⠉⠉⢀⢄⣄⣀⣀⡀⡉⠻⢿⣿⡜⢴⣿⣺⡯⠀', '⢾⡽⣷⢿⡇⢩⠀⢀⡼⠢⠒⠂⠖⠞⠮⡗⢟⣞⢗⠯⠷⠲⠤⢉⠛⢸⣟⢿⣯⡷', '⠹⡍⣷⡱⣗⢰⠀⢸⢧⠀⠀⠀⠀⠀⢠⣻⣗⡄⠀⠀⠀⠀⢀⠆⠀⡽⡎⣿⠸⡕', '⠈⠪⢚⡊⣓⠀⠠⣿⡿⣦⣤⡤⣤⢶⣗⠏⠁⢻⣲⢤⠤⠤⣞⡆⠀⣝⢑⢏⠚⠀', '⠀⠀⠙⠑⠉⠂⠀⠈⠻⠝⠚⡗⣤⣻⠆⢀⠀⢘⢎⢔⠿⠽⡽⠁⠈⠊⠊⠃⠀⠀', '⠀⠀⠀⠀⠀⠀⠀⠀⠈⣮⠀⢸⣳⢯⣗⡾⣳⡽⣝⠠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀', '⠀⠀⠀⠀⠀⠀⠀⠀⠀⡿⣦⡨⣙⡛⠷⡿⠷⡟⢏⠂⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀', '⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠳⡻⣵⢼⢭⣎⣇⣭⣖⠄⠀⠀⠀⠀⠀⠀⡀⠀⠀⠀', '⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠿⡿⡾⡺⠞⠎⠀⠀⠀⠀⠀⠀⠁⠀⠀⠀⠀']

# ---------------- Phone info ----------------
_bat = {"v": "loading"}
_api = {"bad": False}

def read_battery():
    pct, st = None, ""
    if not _api["bad"]:
        p = None
        try:
            p = subprocess.Popen(["termux-battery-status"], stdout=subprocess.PIPE,
                                 stderr=subprocess.DEVNULL, text=True,
                                 start_new_session=True)
            out, _ = p.communicate(timeout=8)
            d = json.loads(out)
            pct, st = d["percentage"], d["status"].capitalize()
        except Exception:
            _api["bad"] = True
            if p is not None:
                try:
                    os.killpg(p.pid, signal.SIGKILL)
                    p.wait(timeout=2)
                except Exception:
                    pass
    if pct is None:
        try:
            base = "/sys/class/power_supply/battery/"
            pct = int(open(base + "capacity").read())
            st = open(base + "status").read().strip()
        except Exception:
            pass
    return pct, st

def battery_worker():
    while RUN:
        _bat["v"] = read_battery()
        time.sleep(10)

def get_battery():
    return _bat["v"]

def bar(p, n=10):
    f = round(p / 100 * n)
    return "[" + "#" * f + "-" * (n - f) + "]"

def get_storage():
    for path in ("/storage/emulated/0", os.path.expanduser("~")):
        try:
            u = shutil.disk_usage(path)
            return u.used / 2**30, u.total / 2**30
        except Exception:
            continue
    return None

def get_ram():
    try:
        m = {}
        for line in open("/proc/meminfo"):
            k, v = line.split(":")
            m[k] = int(v.split()[0])
        total = m["MemTotal"] / 2**20
        return total - m["MemAvailable"] / 2**20, total
    except Exception:
        return None

def info_lines():
    now = datetime.now()
    bv = get_battery()
    sto, rm = get_storage(), get_ram()
    if bv == "loading":
        batt, stat = "...", "..."
    else:
        pct, st = bv
        batt = f"{pct}% {bar(pct)}" if pct is not None else "N/A"
        stat = st or "N/A"
    C = "\033[1;36m"; Y = "\033[1;33m"; G = "\033[1;32m"; Z = "\033[0m"
    return [
        Y + "TIME : " + G + now.strftime("%I:%M:%S %p") + Z,
        Y + "DATE : " + G + now.strftime("%a, %d %b %Y") + Z,
        Y + "BATT : " + C + batt + Z,
        Y + "STAT : " + C + stat + Z,
        Y + "DISK : " + C + (f"{sto[0]:.0f}G/{sto[1]:.0f}G ({sto[0]/sto[1]*100:.0f}%)" if sto else "N/A") + Z,
        Y + "RAM  : " + C + (f"{rm[0]:.1f}G/{rm[1]:.1f}G" if rm else "N/A") + Z,
    ]

# ---------------- 4-Stage Cinematic Intro ----------------
def cinematic_intro():
    cols, rows = shutil.get_terminal_size((60, 24))
    w = cols
    h = max(12, rows - 1)
    cx, cy = w // 2, h // 2
    target_name = name.strip().upper() or "UNKNOWN"

    sys.stdout.write("\033[?25l\033[2J")

    # === 1. FIRE BOOM ===
    palette = [16, 52, 88, 124, 160, 196, 202, 208, 214, 220, 226, 229, 231]
    max_heat = len(palette) - 1

    for flash_col in (231, 196, 16):
        sys.stdout.write(f"\033[H\033[48;5;{flash_col}m" + (" " * (w * h)) + "\033[0m")
        sys.stdout.flush()
        time.sleep(0.06)

    grid = [0] * (w * h)
    for x in range(w):
        grid[(h - 1) * w + x] = max_heat
    for y in range(max(0, cy - 4), min(h, cy + 5)):
        for x in range(max(0, cx - 10), min(w, cx + 11)):
            grid[y * w + x] = max_heat

    for frame in range(28):
        for y in range(1, h):
            for x in range(w):
                heat = grid[y * w + x]
                if heat == 0:
                    grid[(y - 1) * w + x] = 0
                else:
                    rand_x = (x + random.randint(-1, 1)) % w
                    grid[(y - 1) * w + rand_x] = max(0, heat - random.randint(0, 2))
        for x in range(w):
            grid[(h - 1) * w + x] = max_heat

        out = ["\033[H"]
        last_c = -1
        for y in range(h):
            row_off = y * w
            for x in range(w):
                c = palette[grid[row_off + x]]
                if c != last_c:
                    out.append(f"\033[48;5;{c}m")
                    last_c = c
                out.append(" ")
            if y < h - 1:
                out.append("\n")
        out.append("\033[0m")

        if 4 <= frame <= 24:
            msg = " [!] SYSTEM HACK3D BY TAWHID [!] "
            mx = max(1, (w - len(msg)) // 2 + 1)
            my = max(1, h // 2)
            out.append(f"\033[{my};{mx}H\033[1;37;41m{msg}\033[0m")

        sys.stdout.write("".join(out))
        sys.stdout.flush()
        time.sleep(0.04)

    # === 2. RADAR & TARGET LOCK (Slower Sweep) ===
    radius = max(5, min(h // 2 - 2, w // 4 - 2))
    tx_off = int(radius * 0.55)
    ty_off = -int(radius * 0.45)
    target_angle = math.atan2(ty_off, tx_off) % (2 * math.pi)
    locked = False

    for frame in range(52):
        sweep = (frame * 0.16) % (2 * math.pi)
        diff_sweep = (sweep - target_angle) % (2 * math.pi)
        if frame > 25 and diff_sweep < 0.25:
            locked = True

        buf = [[" " for _ in range(w)] for _ in range(h)]
        for y in range(h):
            for x in range(w):
                dx = (x - cx) * 0.5
                dy = (y - cy)
                dist = math.hypot(dx, dy)
                if abs(dist - radius) < 0.55:
                    buf[y][x] = "\033[1;32m·\033[0m"
                elif dist < radius:
                    ang = math.atan2(dy, dx) % (2 * math.pi)
                    trail = (sweep - ang) % (2 * math.pi)
                    if trail < 0.16:
                        buf[y][x] = "\033[1;37m█\033[0m"
                    elif trail < 0.55:
                        buf[y][x] = "\033[1;32m▒\033[0m"
                    elif trail < 1.10:
                        buf[y][x] = "\033[32m░\033[0m"
                    elif abs(dx) < 0.3 or abs(dy) < 0.3:
                        buf[y][x] = "\033[32m+\033[0m"

        tx = cx + int(tx_off * 2)
        ty = cy + ty_off
        if 0 <= ty < h and 0 <= tx < w:
            if locked:
                buf[ty][tx] = "\033[1;37;41m◉\033[0m"
                for ox in (-2, -1, 1, 2):
                    if 0 <= tx + ox < w:
                        buf[ty][tx + ox] = "\033[1;31m─\033[0m"
                for oy in (-1, 1):
                    if 0 <= ty + oy < h:
                        buf[ty + oy][tx] = "\033[1;31m│\033[0m"
            elif frame > 6:
                buf[ty][tx] = "\033[1;31m●\033[0m"

        out_str = "\033[H" + "\n".join("".join(r) for r in buf)
        if locked:
            lock_msg = f" [+] TARGET LOCKED : {target_name} [+] "
            lx = max(1, (w - len(lock_msg)) // 2 + 1)
            ly = min(h, cy + radius + 2)
            out_str += f"\033[{ly};{lx}H\033[1;37;41m{lock_msg}\033[0m"
        else:
            scan_msg = " [ SCANNING FOR TARGET... ] "
            sx = max(1, (w - len(scan_msg)) // 2 + 1)
            sy = min(h, cy + radius + 2)
            out_str += f"\033[{sy};{sx}H\033[1;32m{scan_msg}\033[0m"

        sys.stdout.write(out_str)
        sys.stdout.flush()
        time.sleep(0.065)

    time.sleep(0.8)
    sys.stdout.write("\033[0m\033[2J\033[H\033[?25h")
    sys.stdout.flush()

# ---------------- Banner + live info ----------------
LOCK = threading.Lock()
RUN = True
PAUSED = False
BANNER_INTACT = True
SHIFT = 2
W = max(len(k) for k in KALI) + 6
TOP = (len(KALI) - 6) // 2

TUI_CMDS = {
    "nsnake", "bastet", "pacman4console", "moon-buggy", "nudoku",
    "greed", "worm", "hangman", "robots", "tetris-bsd",
    "nano", "vim", "vi", "top", "htop", "less", "man"
}

def draw_static():
    cols = shutil.get_terminal_size((80, 40)).columns
    pub_text = "Published by: T4WH1D BHAI || SINCE 2019"
    user_text = f"User : {name}"

    pub_pad = " " * max(0, (cols - len(pub_text)) // 2)
    user_pad = " " * max(0, (cols - len(user_text)) // 2)

    out = [""]
    for k in KALI:
        out.append(" " * SHIFT + "\033[1;36m" + k + "\033[0m")
    out.append("")
    out.append("")
    out.append(f"{pub_pad}\033[1;33m{pub_text}\033[0m")
    out.append(f"{user_pad}\033[1;36mUser : \033[1;32m{name}\033[0m")
    line_pad = " " * max(0, (cols - 56) // 2)
    out.append(f"{line_pad}\033[1;31m" + "-" * 56 + "\033[0m")
    sys.stdout.write("\033[r\033[H\033[J" + "\n".join(out) + "\n")
    sys.stdout.flush()
    return len(out)

def update_info():
    with LOCK:
        if PAUSED or not BANNER_INTACT:
            return
        buf = "\0337"
        for j, line in enumerate(info_lines()):
            row = 2 + TOP + j
            buf += f"\033[{row};{W + 1}H{line}\033[K"
        buf += "\0338"
        sys.stdout.write(buf)
        sys.stdout.flush()

def reset_view():
    global PAUSED, BANNER_INTACT
    with LOCK:
        PAUSED = True
        used = draw_static()
        rows = shutil.get_terminal_size((80, 40)).lines
        start = used + 1
        if rows > start + 3:
            sys.stdout.write(f"\033[{start};{rows}r\033[{start};1H")
        sys.stdout.flush()
        BANNER_INTACT = True
        PAUSED = False
    update_info()
    return start, rows

def ticker():
    while RUN:
        try:
            update_info()
        except Exception:
            pass
        time.sleep(1)

def lookup_ip(ip):
    global PAUSED
    with LOCK:
        PAUSED = True
    try:
        try:
            req = requests.get("http://ip-api.com/json/" + ip, timeout=10)
            text = req.json()
        except Exception:
            print("\033[1;31mInternet/API error! Abar try koro.\033[0m")
            return
        if text.get("status") == "success":
            rows_ = [
                ("Country", text.get("country")),
                ("Country code", text.get("countryCode")),
                ("Division", text.get("regionName")),
                ("District", text.get("city")),
                ("Upazila", None),
                ("Union", None),
                ("Village", None),
                ("Postcode", text.get("zip")),
                ("Lat", text.get("lat")),
                ("Lon", text.get("lon")),
                ("Timezone", text.get("timezone")),
                ("Isp", text.get("isp")),
                ("Organisation", text.get("org")),
                ("Checked ip", text.get("query")),
            ]
            for k, v in rows_:
                v = "N/A" if v in (None, "") else v
                print(f"\033[1;33m{k:<13}: \033[1;32m{v}\033[0m")
        else:
            print("\033[1;31mInvalid IP address!\033[0m")
    finally:
        with LOCK:
            PAUSED = False

def banner():
    global RUN, PAUSED, BANNER_INTACT
    os.system("clear")
    cinematic_intro()
    start, rows = reset_view()
    threading.Thread(target=battery_worker, daemon=True).start()
    threading.Thread(target=ticker, daemon=True).start()
    try:
        while True:
            try:
                ip = input("\033[1;32mEnter your ip address (exit = quit): \033[0m").strip()
            except (EOFError, KeyboardInterrupt):
                break
            if ip.lower() in ("exit", "quit", "q"):
                break
            if ip.lower() in ("", "clear", "cls"):
                start, rows = reset_view()
                continue
            lookup_ip(ip)
    finally:
        RUN = False
        sys.stdout.write(f"\033[r\033[{rows};1H\033[?25h\n")

if __name__ == "__main__":
    banner()
    
    