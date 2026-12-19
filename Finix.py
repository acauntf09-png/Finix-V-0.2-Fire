import time
from colorama import Fore, Style, init
import json
import os
import socket
import datetime
from datetime import datetime
import subprocess
import re
import requests
import cv2
import webbrowser
from ctypes import wintypes
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
import sys
import psutil
import platform
import qrcode # type: ignore
import ctypes
import calendar
import edge_tts
import asyncio
import urllib.request
from Lego import ascii_art
from Finim import all
import shutil

VOICES = {
    "en": {"man": "en-US-GuyNeural", "woman": "en-US-JennyNeural"},
    "ru": {"man": "ru-RU-DmitryNeural", "woman": "ru-RU-SvetlanaNeural"},
    "kk": {"man": "kk-KZ-DauletNeural", "woman": "kk-KZ-AigulNeural"},
}

async def tts():
    fname = input("File name: ")
    if not fname.lower().endswith(".mp3"):
        fname += ".mp3"

    print("Eng = en\nRussia = ru\nKazakh = kk")
    lang = input("Enter Lang(en, ru, kk): ")

    if lang not in VOICES:
        print("[ERROR] Белгісіз lang")
        return

    print("Voice: man / woman")
    gender = input("Enter voice (man/woman): ").strip().lower()

    if gender not in VOICES[lang]:
        print("[ERROR] Белгісіз voice")
        return

    voice = VOICES[lang][gender]

    print("Modes:\nFiles = fmode\nText = tmode")
    mode = input("Enter Mode: ")

    text = ""

    if mode == "fmode":
        txt_name = input("File name: ")
        if not txt_name.lower().endswith(".txt"):
            txt_name += ".txt"

        downloads = os.path.join(os.path.expanduser("~"), "Downloads")
        txt_path = os.path.join(downloads, txt_name)

        if not os.path.exists(txt_path):
            print(f"[ERROR] Файл табылмады: {txt_path}")
            return

        with open(txt_path, "r", encoding="utf-8") as f:
            text = f.read()

    elif mode == "tmode":
        text = input("Enter your text: ")

    else:
        print("[ERROR] Белгісіз mode")
        return
    downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    fullpath = os.path.join(downloads, fname)

    try:
        communicate = edge_tts.Communicate(text, voice)
        await communicate.save(fullpath)
        print(f"[+] Saved {fname} in {downloads}")
    except Exception as e:
        print(f"[ERROR] {e}")

def calend():
    print(Fore.CYAN + f"\n{calendar.month(int(parts[0]), int(parts[1]))}\n")

def download_chatgpt():
    import urllib.request

    url = "https://github.com/ersinuzahbaj-design/DARK-CILIENT-/releases/download/ChatGPT/ChatGpt.exe"
    filename = "ChatGPT.exe"
    path = os.path.join(DOWNLOADS, filename)
    temp_path = path + ".part"

    try:
        start = time.time()
        last_time = start
        last_bytes = 0
        downloaded = 0
        speed = 0

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urllib.request.urlopen(request, timeout=30) as response:
            total = int(response.headers.get("Content-Length") or 0)

            with open(temp_path, "wb") as file:
                while True:
                    chunk = response.read(65536)
                    if not chunk:
                        break

                    file.write(chunk)
                    downloaded += len(chunk)

                    now = time.time()

                    if now - last_time >= 0.5:
                        speed = (downloaded - last_bytes) / (now - last_time)
                        last_bytes = downloaded
                        last_time = now

                    elapsed = int(now - start)
                    minutes, seconds = divmod(elapsed, 60)

                    if total:
                        percent = min(downloaded / total * 100, 100)
                        filled = int(percent / 2)
                        bar = "█" * filled + "░" * (50 - filled)
                        progress = f"{percent:.1f}%"
                    else:
                        bar = "Жүктелуде..."
                        progress = f"{downloaded / 1048576:.1f} MB"

                    speed_text = (
                        f"{speed / 1048576:.2f} MB/s"
                        if speed >= 1048576
                        else f"{speed / 1024:.1f} KB/s"
                    )

                    sys.stdout.write(
                        f"\r[{bar}] {progress} | "
                        f"{minutes:02}:{seconds:02} | {speed_text}   "
                    )
                    sys.stdout.flush()

        os.replace(temp_path, path)
        print()
        os.startfile(path)
        print(Fore.GREEN + f"[+] Claude жүктелді: {path}")

    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        print("\nЖүктеу қатесі!")

def download_claude():
    import urllib.request

    url = "https://github.com/ersinuzahbaj-design/DARK-CILIENT-/releases/download/v1/claude-org.exe"
    filename = "claude-org.exe"
    path = os.path.join(DOWNLOADS, filename)
    temp_path = path + ".part"

    try:
        start = time.time()
        last_time = start
        last_bytes = 0
        downloaded = 0
        speed = 0

        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urllib.request.urlopen(request, timeout=30) as response:
            total = int(response.headers.get("Content-Length") or 0)

            with open(temp_path, "wb") as file:
                while True:
                    chunk = response.read(65536)
                    if not chunk:
                        break

                    file.write(chunk)
                    downloaded += len(chunk)

                    now = time.time()

                    if now - last_time >= 0.5:
                        speed = (downloaded - last_bytes) / (now - last_time)
                        last_bytes = downloaded
                        last_time = now

                    elapsed = int(now - start)
                    minutes, seconds = divmod(elapsed, 60)

                    if total:
                        percent = min(downloaded / total * 100, 100)
                        filled = int(percent / 2)
                        bar = "█" * filled + "░" * (50 - filled)
                        progress = f"{percent:.1f}%"
                    else:
                        bar = "Жүктелуде..."
                        progress = f"{downloaded / 1048576:.1f} MB"

                    speed_text = (
                        f"{speed / 1048576:.2f} MB/s"
                        if speed >= 1048576
                        else f"{speed / 1024:.1f} KB/s"
                    )

                    sys.stdout.write(
                        f"\r[{bar}] {progress} | "
                        f"{minutes:02}:{seconds:02} | {speed_text}   "
                    )
                    sys.stdout.flush()

        os.replace(temp_path, path)
        print()
        os.startfile(path)
        print(Fore.GREEN + f"[+] Claude жүктелді: {path}")

    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        print("\nЖүктеу қатесі!")

def run_python_file():
    downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    full_path = os.path.join(downloads, parts[0])

    if not os.path.isfile(full_path):
        print(Fore.RED + f"[-] ERROR: {filename} Downloads ішінде табылмады!")
        return

    try:
        subprocess.run(["python", full_path], check=True)
    except subprocess.CalledProcessError as e:
        print(Fore.RED + f"[-] ERROR: {e}")
    except Exception as e:
        print(Fore.RED + f"[-] ERROR: {e}")


user32 = ctypes.windll.user32

ENUM_CURRENT_SETTINGS = -1
DISP_CHANGE_SUCCESSFUL = 0
DM_DISPLAYFREQUENCY = 0x400000

class DEVMODE(ctypes.Structure):
    _fields_ = [
        ("dmDeviceName", wintypes.WCHAR * 32),
        ("dmSpecVersion", wintypes.WORD),
        ("dmDriverVersion", wintypes.WORD),
        ("dmSize", wintypes.WORD),
        ("dmDriverExtra", wintypes.WORD),
        ("dmFields", wintypes.DWORD),
        ("dmPositionX", wintypes.LONG),
        ("dmPositionY", wintypes.LONG),
        ("dmDisplayOrientation", wintypes.DWORD),
        ("dmDisplayFixedOutput", wintypes.DWORD),
        ("dmColor", wintypes.SHORT),
        ("dmDuplex", wintypes.SHORT),
        ("dmYResolution", wintypes.SHORT),
        ("dmTTOption", wintypes.SHORT),
        ("dmCollate", wintypes.SHORT),
        ("dmFormName", wintypes.WCHAR * 32),
        ("dmLogPixels", wintypes.WORD),
        ("dmBitsPerPel", wintypes.DWORD),
        ("dmPelsWidth", wintypes.DWORD),
        ("dmPelsHeight", wintypes.DWORD),
        ("dmDisplayFlags", wintypes.DWORD),
        ("dmDisplayFrequency", wintypes.DWORD),
        ("dmICMMethod", wintypes.DWORD),
        ("dmICMIntent", wintypes.DWORD),
        ("dmMediaType", wintypes.DWORD),
        ("dmDitherType", wintypes.DWORD),
        ("dmReserved1", wintypes.DWORD),
        ("dmReserved2", wintypes.DWORD),
        ("dmPanningWidth", wintypes.DWORD),
        ("dmPanningHeight", wintypes.DWORD),
    ]

def get_mode(index):
    mode = DEVMODE()
    mode.dmSize = ctypes.sizeof(DEVMODE)

    if user32.EnumDisplaySettingsW(None, index, ctypes.byref(mode)):
        return mode
    return None

def edhz():
    try:
        current = get_mode(ENUM_CURRENT_SETTINGS)

        if current is None:
            print(Fore.RED + "[-] Display information unavailable")
            return

        supported = set()
        index = 0

        while True:
            mode = get_mode(index)
            if mode is None:
                break

            # Тек ағымдағы ажыратымдылық
            if (mode.dmPelsWidth == current.dmPelsWidth and
                mode.dmPelsHeight == current.dmPelsHeight):
                supported.add(mode.dmDisplayFrequency)

            index += 1

        print(Fore.CYAN + f"[+] CURRENT: {current.dmDisplayFrequency} Hz")
        print(Fore.GREEN + f"[+] SUPPORTED: {sorted(supported)}")

        if len(parts) < 2:
            return

        hz = int(parts[1])

        if hz not in supported:
            print(Fore.RED + "[-] Unsupported refresh rate")
            return

        if hz == current.dmDisplayFrequency:
            print(Fore.YELLOW + "[-] Already using this refresh rate")
            return

        current.dmFields = DM_DISPLAYFREQUENCY
        current.dmDisplayFrequency = hz

        confirm = input(f"Change refresh rate to {hz} Hz? (y/n): ")

        if confirm.lower() != "y":
            print(Fore.YELLOW + "[-] Cancelled")
            return

        result = user32.ChangeDisplaySettingsW(
            ctypes.byref(current), 0
        )

        if result == DISP_CHANGE_SUCCESSFUL:
            print(Fore.GREEN + f"[+] Refresh rate changed: {hz} Hz")
        else:
            print(Fore.RED + f"[-] Windows error code: {result}")

    except ValueError:
        print(Fore.RED + "[-] Enter a valid number")
    except Exception as e:
        print(Fore.RED + f"[-] ERROR: {e}")


def create_qr():
    downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    os.makedirs(downloads, exist_ok=True)
 
    link = input("Finix ~ link: ")
    filename = input("Finix ~ file name: ")

    if not link:
        print("[-] ERROR: Сілтеме бос!")
        return
 
    if not filename.lower().endswith(".png"):
        filename += ".png"
 
    filepath = os.path.join(downloads, filename)
 
    img = qrcode.make(link)
    img.save(filepath)
 
    os.startfile(filepath)
    print(f"QR код сақталды: {filepath}")
 

# Windows Downloads папкасы
DOWNLOADS = os.path.join(os.path.expanduser("~"), "Downloads")

def sysinfo():
    try:
        print(Fore.CYAN + "\n========== SYSTEM INFO ==========")

        # WINDOWS
        print(Fore.GREEN + f"WINDOWS: {platform.system()} {platform.release()}")
        print(Fore.GREEN + f"VERSION: {platform.version()}")
        print(Fore.GREEN + f"ARCH: {platform.machine()}")

        # CPU
        cpu = platform.processor()
        print(Fore.YELLOW + f"CPU: {cpu or 'Unknown'}")
        print(Fore.YELLOW + f"CPU CORES: {psutil.cpu_count(logical=False)}")
        print(Fore.YELLOW + f"THREADS: {psutil.cpu_count(logical=True)}")
        print(Fore.YELLOW + f"CPU USAGE: {psutil.cpu_percent(interval=0.5)}%")

        # RAM
        ram = psutil.virtual_memory()
        gb = 1024 ** 3

        print(Fore.MAGENTA + f"RAM TOTAL: {ram.total / gb:.2f} GB")
        print(Fore.MAGENTA + f"RAM AVAILABLE: {ram.available / gb:.2f} GB")
        print(Fore.MAGENTA + f"RAM USAGE: {ram.percent}%")

        # DISK (Windows жүйелік дискі)
        drive = os.environ.get("SystemDrive", "C:") + "\\"
        disk = psutil.disk_usage(drive)

        print(Fore.BLUE + f"DISK TOTAL: {disk.total / gb:.2f} GB")
        print(Fore.BLUE + f"DISK FREE: {disk.free / gb:.2f} GB")
        print(Fore.BLUE + f"DISK USAGE: {disk.percent}%")

        # GPU (Windows PowerShell)
        result = subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-Command",
                "(Get-CimInstance Win32_VideoController).Name"
            ],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=10
        )

        gpu = result.stdout.strip()
        print(Fore.CYAN + f"GPU: {gpu or 'Unknown'}")

        # Қосымша ақпарат
        print(Fore.WHITE + f"PC NAME: {platform.node()}")
        print(Fore.WHITE + f"PYTHON: {platform.python_version()}")

        print(Fore.CYAN + "=================================")
        print(Style.RESET_ALL)

    except Exception as e:
        print(Fore.RED + f"[-] ERROR: {e}")

# Windows-та жасырын файлды анықтау
def is_hidden(path):
    attrs = ctypes.windll.kernel32.GetFileAttributesW(str(path))
    return attrs != 0xFFFFFFFF and bool(attrs & 2)

# 1. ls - Барлық көрінетін элементтер
def ls():
    try:
        for name in os.listdir(DOWNLOADS):
            path = os.path.join(DOWNLOADS, name)

            if is_hidden(path):
                continue

            if os.path.isdir(path):
                print(Fore.CYAN + "[DIR] " + name)
            else:
                print(Fore.GREEN + "[FILE] " + name)

    except Exception as e:
        print(Fore.RED + f"[-] ERROR: {e}")

# 2. ls -a - Жасырын элементтерді де көрсету
def ls_a():
    try:
        for name in os.listdir(DOWNLOADS):
            path = os.path.join(DOWNLOADS, name)

            if os.path.isdir(path):
                print(Fore.CYAN + "[DIR] " + name)
            else:
                print(Fore.GREEN + "[FILE] " + name)

    except Exception as e:
        print(Fore.RED + f"[-] ERROR: {e}")

# 3. ls -f - Тек файлдар
def ls_f():
    try:
        for name in os.listdir(DOWNLOADS):
            path = os.path.join(DOWNLOADS, name)

            if os.path.isfile(path) and not is_hidden(path):
                print(Fore.GREEN + "[FILE] " + name)

    except Exception as e:
        print(Fore.RED + f"[-] ERROR: {e}")

# 4. ls -d - Тек папкалар
def ls_d():
    try:
        for name in os.listdir(DOWNLOADS):
            path = os.path.join(DOWNLOADS, name)

            if os.path.isdir(path) and not is_hidden(path):
                print(Fore.CYAN + "[DIR] " + name)

    except Exception as e:
        print(Fore.RED + f"[-] ERROR: {e}")

def camera():
    downloads = os.path.join(os.path.expanduser("~"), "Downloads")

    # Downloads бумасы жоқ болса, жасап қоямыз
    if not os.path.exists(downloads):
        os.makedirs(downloads)

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print(Fore.RED + "[Қате] Камера табылмады немесе ашылмады")
        return

    print(Fore.CYAN + "Камера ашылды. Enter - суретке түсіру, q - жабу")

    while True:
        ret, frame = cap.read()
        if not ret:
            print(Fore.RED + "[Қате] Кадр оқылмады")
            break

        cv2.imshow("FinixShell Camera", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == 13:  # Enter
            filename = f"photo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            full_path = os.path.join(downloads, filename)

            success, encoded_img = cv2.imencode(".png", frame)

            if success:
                with open(full_path, "wb") as f:
                    f.write(encoded_img.tobytes())
                print(Fore.GREEN + f"[+] Сурет сақталды -> {full_path}")
            else:
                print(Fore.RED + "[Қате] Кадрды кодтау сәтсіз болды")

        elif key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

def winfo():
    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True, text=True
        )
        output = result.stdout

        ssid = re.search(r"^\s*SSID\s*:\s*(.+)$", output, re.MULTILINE)
        speed = re.search(r"Receive rate \(Mbps\)\s*:\s*(\d+)", output)

        wifi_name = ssid.group(1).strip() if ssid else "Табылмады"
        wifi_speed = speed.group(1) if speed else "Табылмады"

        print(Fore.CYAN + f"[+] WIFI  - {wifi_name}")
        print(Fore.GREEN + f"[+] SPEED - {wifi_speed} MB/S")

    except Exception as e:
        print(Fore.RED + f"[Қате] Wi-Fi ақпаратын алу мүмкін болмады: {e}")

def getip():
    try:
        local_ip = socket.gethostbyname(socket.gethostname())
    except Exception as e:
        local_ip = f"Қате: {e}"

    try:
        public_ip = requests.get("https://api.ipify.org", timeout=5).text
    except Exception as e:
        public_ip = f"Қате: {e}"   # <-- нақты қатені көрсетеді

    print(Fore.CYAN + f"[+] Local IP  - {local_ip}")
    print(Fore.GREEN + f"[+] Public IP - {public_ip}")

def ping():
    result = subprocess.run(
        ["ping", "-n", "4", "google.com"],
        capture_output=True, text=True
    )
    output = result.stdout

    sent = re.search(r"Sent = (\d+)", output)
    received = re.search(r"Received = (\d+)", output)
    lost = re.search(r"Lost = (\d+)", output)
    loss = re.search(r"\((\d+)% loss\)", output)
    minimum = re.search(r"Minimum = (\d+)ms", output)
    maximum = re.search(r"Maximum = (\d+)ms", output)
    average = re.search(r"Average = (\d+)ms", output)

    print(Fore.CYAN + "[+] Packets  -")
    print(Fore.GREEN + f"[+] Sent     - {sent.group(1) if sent else '?'}")
    print(Fore.GREEN + f"[+] Received - {received.group(1) if received else '?'}")
    print(Fore.RED + f"[+] Lost     - {lost.group(1) if lost else '?'}")
    print(Fore.YELLOW + f"[+] Loss     - {loss.group(1) if loss else '?'}%")
    print(Fore.CYAN + f"[+] Minimum  - {minimum.group(1) if minimum else '?'}ms")
    print(Fore.CYAN + f"[+] Maximum  - {maximum.group(1) if maximum else '?'}ms")
    print(Fore.CYAN + f"[+] Average  - {average.group(1) if average else '?'}ms")

def save_data():
    data = {
        "files": files,
        "logcat": logcat,
        "log": log,
        "inst": inst,
        "name": name
        }
    with open("data.json", "w", encoding="Utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def load_data():
    global files, logcat, log, inst
    if os.path.exists("data.json"):
        with open("data.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            files = data.get("files", [])
            logcat = data.get("logcat", [])
            log = data.get("log", [])
            inst = data.get("inst", [])
            name = data.get("name", [])

files = []
logcat = []
log = []
inst = []
name = []

def matrix():
    yes = input(Fore.GREEN + "└─$ Started Matrx ? ~ ")
    if yes == "yes":
        try:
            while True:
                print("01001010100110010101010101001010011010101010101010101010101010101010010101000101010111001010101001100101010101101010110101010101001010011001010")
                print("11010010110100101010101010100111010100101010101011101001010101101010101001010101010010100101010101011110110101100101001010101110100111010101011")
                print("10101010011010011010010101101010101010101001100101010010101010010101101001010101011001100101111010101010100101010110100110010101111001010111010")
        except KeyboardInterrupt:
            print("\nMATRIX STOPED")
    if yes == "no":
        print("STOPED")
        print("Бастағың келсе: mtrx")

def matrix1():
    if "mtrx" in inst:
        inst.remove("mtrx")
    inst.append("mtrx")
    loading_bar(label="Downloading Matrix", total=20, delay=0.1)
    mtr = "mtrx"
    inst.append(mtr)

def loading_bar(label="Loading", total=20, delay=0.1):
    for i in range(total + 1):
        percent = int((i / total) * 100)
        filled = "█" * i
        empty = "░" * (total - i)
        sys.stdout.write(f"\r{Fore.CYAN}{label} [{filled}{empty}] {percent}%")
        sys.stdout.flush()
        time.sleep(delay)
    print()

def nwf():
    file = parts[0]

    downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    full_path = os.path.join(downloads, file)

    if os.path.exists(full_path):
        print(Fore.YELLOW + f"[Ескерту] {file} бұрыннан бар!")
        return

    loading_bar(label="Creating file", total=20, delay=0.08)

    with open(full_path, "w", encoding="utf-8") as f:
        pass   # бос файл жасайды

    print(Fore.GREEN + f"{file} Created -> {full_path}")
    files.append(file)

def view_file():
    try:
        path = os.path.join(DOWNLOADS, parts[0])
        if not os.path.exists(path):
            print(Fore.RED + f"[-] ERROR {parts[0]} табылмады")
    
        allowed_ext = [".txt", ".py", ".html", ".css", ".js", ".json", ".md", ".cpp", ".c"]
        ext = os.path.splitext(parts[0])[1].lower()
        if ext not in allowed_ext:
            print(Fore.RED + f"[-] ERROR Бұл файыл {parts[0][1]} үйлесімді емес")

        with open(path, "r", encoding="utf-8") as f:
            view = f.read()
        print(Fore.YELLOW + "---   Файыл ішінде: ---")
        print(view if view else "(бос файл)")
        print(Fore.YELLOW + "-----------------------")
    except Exception as e:
        load_data()
    


def edf():
    downloads = os.path.join(os.path.expanduser("~"), "Downloads")

    print(Fore.BLUE + "==============================================")
    print(Fore.BLUE + "DOWNLOADS:")
    all_files = os.listdir(downloads)
    for f in all_files:
        print(" -", f)
    print(Fore.BLUE + "==============================================")

    name = input(Fore.BLUE + "└─$ EditFile ~ ").strip()
    full_path = os.path.join(downloads, name)

    if not os.path.exists(full_path):
        print(Fore.RED + f"[Қате] {name} Downloads ішінде табылмады!")
        return

    allowed_ext = [".txt", ".py", ".html", ".css", ".js", ".json", ".md", ".cpp", ".c"]
    ext = os.path.splitext(name)[1].lower()
    if ext not in allowed_ext:
        print(Fore.RED + f"[Қате] {ext} кеңейтімі қолдау көрсетілмейді.")
        return

    # Ескі мазмұнды көрсету
    with open(full_path, "r", encoding="utf-8") as f:
        old_content = f.read()
    print(Fore.YELLOW + "--- Қазіргі мазмұны ---")
    print(old_content if old_content else "(бос файл)")
    print(Fore.YELLOW + "-----------------------")

    print(Fore.BLUE + "Жаңа мазмұн жазыңыз. Аяқтау үшін жеке жолға :save деп жазыңыз")
    lines = []
    while True:
        line = input()
        if line == ":save":
            break
        lines.append(line)

    with open(full_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    if name not in files:
        files.append(name)
    logcat.append(name)
    print(Fore.GREEN + f"{name} өңделді -> {full_path}")

def ins():
    los2 = "ins"
    log.append(los2)

def help():
    print(Fore.WHITE + "============================================="*2)
    print("COMMANDS:")
    print("nwf - жаңа файыл жасау")
    print("edf - файылды өңдеу")
    print("ins - кітапханалар жүктеп алу")
    print("cam - камераны ашу жабу үшін")
    print("getip - мекенжайыңызды алу")
    print("inf -wifi - желіңіздің жылдамдығы мен атауы")
    print("ping - серверлермен жылдамдығын тексеру")
    print("{filename}-http - LocalHost сервер жасау")
    print("mtrx - матрикс анимациясын қосу")
    print("-find - браузерден іздеу")
    print("web - сайттарды ашу және т.б")
    print("{filename} -i - файыл деректері мысалы жасалған уақыт")
    print("ls -dir,-f,-a - папкадағы файылдарды көрсетеді")
    print("{filename} -vw - файыл ішін шығарып береді")
    print("tts - Text-to-Speech")
    print("ins gpt, ins claude - setup.exe файылын орнату қауіпіз")
    print("frl {c} {site} - curl командаларын орындау")
    print("rpy -  .py файылын яғни пайтон тілін ойнатқыш")
    print("{filename} -o, -d - файылды ашу(-o) және жою(-d)")
    print("save - деректерді data.json ге сақтау")
    print("whoami - Кіру немесе өзіңді сақтау")
    print("inf -sys - GPU, CPU т.б деректерін алу")
    print("makeqr - QR код фото жасау")
    print("inf -qz - кадр дерегін және компютердің мүмкіндігін көру")
    print("{site} -cki - сайтқа сұраныс жіберіп cookie файылын алу")
    print("{Y} {M} -cld - календар жасау")
    print("ch -I {ip} - IP мәліметін алу")
    print("ch -ip {ip} - IP адрестің global немесе local екенін анықтайды")
    print("ch -P {ip/url} - IP,URL де қай порт ашық екенін табады, ескерту жабық портты не фильтрленген портты көрсетпйді")
    print("dig {site} - Сайт базасының IP адресін береді және IP мәліметін береді")
    print("============================================="*2)

def info():
    try:
        filename = " ".join(parts[:-1])
        path = os.path.join(DOWNLOADS, filename)

        if not os.path.isfile(path):
            print(Fore.RED + "[-] Файл табылмады")
            return

        # Файл түрі
        extension = os.path.splitext(filename)[1]

        # Файл көлемі
        size = os.path.getsize(path)

        # Жасалған уақыты
        created = os.path.getctime(path)

        # Өзгертілген уақыты
        modified = os.path.getmtime(path)

        # Уақытты форматтау
        created = datetime.fromtimestamp(created)
        modified = datetime.fromtimestamp(modified)

        print(Fore.GREEN + f"[+] Файл: {filename}")
        print(f"[+] Түрі: {extension or 'Белгісіз'}")
        print(f"[+] Көлемі: {size} байт")
        print(f"[+] Жасалған: {created:%d.%m.%Y %H:%M}")
        print(f"[+] Өзгертілген: {modified:%d.%m.%Y %H:%M}")

    except Exception as e:
        load_data()


servers = {}

def curl():
    try:
        com = parts[1]
        url = parts[2]

        if not url.startswith(("https://", "http://")):
            print(Fore.YELLOW + "[!] Not URL")
            return

        os.system(f"curl {com} {url}")

    except Exception as e:
        print(Fore.RED + f"[-] ERROR: {e}")

def hostweb():
    try:
        if len(parts) < 2:
            print(Fore.RED + "[-] Файл атауын енгіз!")
            return

        filename = " ".join(parts[:-1])
        action = parts[-1]
        if not filename.endswith(".html"):
            filename += ".html"

        if action != "-http":
            return

        path = os.path.abspath(os.path.join(DOWNLOADS, filename))

        if os.path.commonpath([DOWNLOADS, path]) != DOWNLOADS:
            print(Fore.RED + "[-] Жарамсыз файл жолы")
            return

        if not os.path.isfile(path) or not filename.lower().endswith(".html"):
            print(Fore.RED + "[-] HTML файлы табылмады")
            return

        # HTTP серверге арналған өңдегіш
        class Handler(SimpleHTTPRequestHandler):
            def do_GET(self):
                if self.path.split("?")[0] == "/":
                    self.path = "/" + filename
                super().do_GET()

        handler = partial(Handler, directory=DOWNLOADS)

        server = ThreadingHTTPServer(("0.0.0.0", 0), handler)
        port = server.server_address[1]

        thread = threading.Thread(
            target=server.serve_forever,
            daemon=True
        )
        thread.start()

        servers[port] = server

        print(Fore.GREEN + "[+] HTTP SERVER STARTED")
        print(Fore.GREEN + f"[+] URL: http://localhost:{port}")
        print(Fore.YELLOW + "[!] Сервер бағдарлама жабылғанша жұмыс істейді")

    except Exception as e:
        print(Fore.RED + f"[-] ERROR: {e}")

def tkit1():
    all()

def ip_info(ip):
    try:
        date = requests.get(f"http://ip-api.com/json/{ip}").json()

        print("IP INFO: ")
        print(Fore.GREEN+"STATUS: " + date["status"],"\n"+Fore.RESET,
            "COUNTRY: " + date["country"],"\n",
            "CITY: " + date["city"],"\n",
            "REGION: " + date["region"],"\n",
            "TIME ZONE: " + date["timezone"],"\n",
            "QUERY: " + date["query"])
    except requests.exceptions.ConnectionError as e:
        print(Fore.RED+"ERROR: IP OR SITE NOT FAUND!")
        w = input("Show Terminal error?[Y/n]: ")
        if w == "Y":
            print(Fore.YELLOW+"="*85)
            print(e)
            print(Fore.YELLOW+"="*85)
        elif w == "n":
            print("OkOk")
        else:
            return

def dig(url):
    try:
        print(f"TRAGET: {url}")
        for i in range(5):
            ips = socket.gethostbyname(url)
            print(f"\rSENT:{i}", end=" ")
            time.sleep(0.8)
        print("\nServer IP: " + ips)
        ip_info(ips)
    except socket.gaierror:
        print(Fore.RED + "ERROR: ИНТЕРНЕТПЕН БАЙЛЫНЫС ЖОҚ НЕМЕСЕ ДОМЕН ТАБЫЛМАДЫ!")

common_ports = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 111: "RPCbind", 135: "MSRPC",
    139: "NetBIOS", 143: "IMAP", 161: "SNMP", 389: "LDAP",
    443: "HTTPS", 445: "SMB", 465: "SMTPS", 587: "SMTP-submission",
    993: "IMAPS", 995: "POP3S", 1433: "MSSQL", 1521: "Oracle",
    3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL", 5900: "VNC",
    6379: "Redis", 8080: "HTTP-alt", 8443: "HTTPS-alt",
    9200: "Elasticsearch", 27017: "MongoDB",
}

def check_port(ip):
    try:
        resolved_ip = socket.gethostbyname(ip)
    except socket.gaierror:
        print(Fore.RED + "[-] ERROR: Хост табылмады немесе интернет жоқ!")
        return
    print("","-"*15+"FINIX NETWORK SCANER"+"-"*15)
    for port, name in common_ports.items():
        s = socket.socket()
        s.settimeout(1.0)
        print(f"\rSCANNING: {port}", end=" ")
        try:
            s.connect((resolved_ip, port))
            print(" "*3+f"<-> {port} <-> {name} | OPEN")
        except socket.timeout:
            pass
        except ConnectionRefusedError:
            pass
        finally:
              s.close()
    print("\n","-"*15+"FINIX NETWORK SCANER DONE"+"-"*15)

def ip_check(ip_txt):
    import ipaddress
    try:
        ip = ipaddress.ip_address(ip_txt)
    except ValueError:
        return Fore.RED+"ERROR: IP INVALID"
    if ip.is_global:
        return Fore.GREEN+f"{ip_txt} - IN GLOBAL"
    elif ip.is_private:
        return Fore.YELLOW+f"{ip_txt} - IN LOCAL,PRIVATE"

def anim_finix():
    ascii_art()

os.system("cls")
anim_finix()
loading_bar(label="Loading Data...", total=20, delay=0.1)
loaded = 'loaded data'
load_data()
print(Fore.GREEN + f"[+] {loaded.upper()}")

while True:
    try:
        terminal = input(Fore.BLUE + "┌──(" + Fore.LIGHTCYAN_EX + "Finix@Shell" + Fore.BLUE + ")\n" + Fore.BLUE + "└─$ ").strip()
        parts = terminal.split(" ", 2)
        save_data()
        log.append(terminal)
        if len(parts) >= 2 and parts[1] == "-d":
            try:
                filename = parts[0]
                path = os.path.join(DOWNLOADS, filename)

                if os.path.isfile(path):
                    os.remove(path)
                    print(Fore.GREEN+"[+] Файл жойылды")
                elif os.path.isdir(path):
                    os.rmdir(path)
                    print(Fore.GREEN+"[+] Папка жойылды")
                elif os.path.exists(path):
                    print(Fore.RED+"[-] Папка бос емес, жойылмайды")
                else:
                    print(Fore.RED+"[-] Файл табылмады")
            except Exception as e:
                load_data()
        elif len(parts) >= 2 and parts[1] == "-o":
            try:
                filename = parts[0]
                path = os.path.join(DOWNLOADS, filename)

                path = os.path.join(DOWNLOADS, filename)

                if os.path.isfile(path):
                    os.startfile(path)
                    print(Fore.GREEN + f"[+] Ашылды: {filename}")
                else:
                    print(Fore.RED+"[-] Файыл табылмады")

            except Exception as e:
                load_data()
        elif len(parts) >= 2 and parts[0] == "web" and parts[1] == "yt":
            try:
                if parts[2].startswith("https://youtu.be/") or parts[2].startswith("https://www.youtube.com/watch") or parts[2].startswith("https://www.youtube.com/shorts/"):
                    print(Fore.GREEN + f"[+] Видео ашылды. Ашылған бет: {parts[2]}")
                    t = time.sleep(1.5)
                    webbrowser.open(f"{parts[2]}")
                elif not parts[2].startswith("https://youtu.be/") or parts[2].startswith("https://www.youtube.com/watch") or parts[2].startswith("https://www.youtube.com/shorts/"):
                    print(Fore.RED+"[-] Бұл ютуб сілтемесі емес немесе дұрыс емес. Әрекетті қайталаңыз!")
            except Exception as e:
                print(Fore.RED + f"[-] ERROR: {e}")
        elif len(parts) >= 2 and parts[1] == "-nwf":
            nwf()
        elif terminal == "edf":
            edf()
        elif terminal == "ins":
            ins()
        elif terminal == "help":
            help()
        elif terminal == "lcat":
            print("=" * 25)
            print("LOGTXT:")
            print(logcat)
            print("=" * 25)
        elif terminal == "lsy":
            print("=" * 50)
            print("LOG STORY:")
            print(log)
            print("=" * 50)
        elif terminal == "ins mtrx":
            matrix1()
            inst.append("mtrx")
        elif terminal == "mtrx":
            if "mtrx" in inst:
                for item in inst:
                    matrix()
            else:
                print("Алдымен 'ins mtrx' командасын орындаңыз")
        elif terminal == "mtrx -y":
            if "mtrx" in inst:
                    try:
                        while True:
                            print(Fore.LIGHTGREEN_EX + "01001010100110010101010101001010011010101010101010101010101010101010010101000101010111001010101001100101010101101010110101010101001010011001010")
                            print("11010010110100101010101010100111010100101010101011101001010101101010101001010101010010100101010101011110110101100101001010101110100111010101011")
                            print("10101010011010011010010101101010101010101001100101010010101010010101101001010101011001100101111010101010100101010110100110010101111001010111010")
                    except KeyboardInterrupt:
                            print("\nMATRIX STOPED")
            else:
                print("Алдымен 'ins mtrx' командасын орындаңыз")
        elif terminal == "save":
            save_data()
            print(Fore.GREEN + "[+] Деректер сақталды data.json")
        elif terminal == "getip":
            getip()
        elif terminal == "exit":
            print("STOPED")
            print("=============================================================================================================")
            print("STATUS:","LOGCAT-",logcat,"FILES-",files,"LOG-",log,"INSTALING-",inst)
            print("=============================================================================================================")
            save_data()
            break
        elif terminal == "dtime":
            dtime = datetime.now()
            print("[+] YOUR DATA TIME:", dtime)
        elif terminal == "ping":
            ping()
        elif terminal == "inf -wifi":
            winfo()
        elif terminal == "cls":
            os.system("cls")
            anim_finix()
        elif terminal == "cam":
            camera()
        elif terminal == "about":
            print("Fiix Terminal V 0.0.1 BETA")
            print("Finix Terminal - бұл Windows үшін жасалған командалық жол интерфейсі")
            time.sleep(0.15)
            print("Finix Terminal - бұл Finix Terminal-дің бөлігі, ол әртүрлі командаларды орындауға мүмкіндік береді")
            time.sleep(0.25)
            print("Finix Terminal ді жасап шығарған: XXDXX ол не бәрі 1X жасында жасады")
            time.sleep(0.3)
            print("Finix for Windows - алдыда Security, Hacking, Programming, Development, Design, and more үшін жаңартулар болады")
        elif terminal == "version":
            print("V 0.2 Fire")
        elif len(parts) >= 2 and parts[0] == "web" and parts[1] == "-yt":
            webbrowser.open("https://www.youtube.com/")
        elif terminal == "web -git":
            webbrowser.open("https://github.com/")
        elif terminal == "web -ggl":
            webbrowser.open("https://www.google.com/")
        elif terminal == "web -tik":
            webbrowser.open("https://www.tiktok.com/")
        elif terminal == "ls":
            ls()
        elif terminal == "ls -a":
            ls_a()
        elif terminal == "ls -f":
            ls_f()
        elif terminal == "ls -dir":
            ls_d()
        elif terminal == "ins claude":
            download_claude()
        elif len(parts) >= 2 and parts[-1] == "-i":
            info()
        elif len(parts) >= 2 and parts[1] == "-mtrx":
            matrix()
        elif len(parts) >= 2 and parts[1] == "-http":
            hostweb()
        elif terminal == "inf -sys":
            sysinfo()
        elif terminal == "makeqr":
            create_qr()
        elif terminal == "inf -hz":
            edhz()
        elif len(parts) >= 3 and parts[2] == "-cld":
            calend()
        elif len(parts) >= 2 and parts[1] == "-rpy":
            run_python_file()
        elif len(parts) >= 2 and parts[0] == "ch" and parts[1] == "-I":
            try:
                ip = parts[2]
                date = requests.get(f"http://ip-api.com/json/{ip}").json()
            
                print("IP INFO: ")
                print(Fore.GREEN+" STATUS: " + date["status"],"\n"+Fore.RESET,
                    "COUNTRY: " + date["country"],"\n",
                    "CITY: " + date["city"],"\n",
                    "REGION: " + date["region"],"\n",
                    "TIME ZONE: " + date["timezone"],"\n",
                    "QUERY: " + date["query"])
            except requests.exceptions.ConnectionError as e:
                print(Fore.RED+"ERROR: IP OR SITE NOT FAUND!")
                w = input("Show Terminal error?[Y/n]: ")
                if w == "Y":
                    print(Fore.YELLOW+"="*85)
                    print(e)
                    print(Fore.YELLOW+"="*85)
                elif w == "n":
                    print("OkOk")
        elif terminal == "ins gpt":
            download_chatgpt()
        elif len(parts) >= 2 and parts[1] == "-cki":
            try:
                filename = input(Fore.BLUE + "└─$ Cookie File Name ~ ").strip()
                if not filename.lower().endswith(".json"):
                    filename += ".json"
                DOWNLOADS = os.path.join(os.path.expanduser("~"), "Downloads")
                file_path = os.path.join(DOWNLOADS, filename)
                response = requests.get(parts[0], timeout=10)
                requests.message = f"FinixShell - Cookie Downloader"
                response.raise_for_status()
                cookies = response.cookies.get_dict()
                with open(file_path, "w") as f:
                    json.dump(cookies, f)
                    print(Fore.GREEN + f"[+] Cookies saved to {file_path}")
            except requests.exceptions.RequestException as e:
                print(Fore.RED + f"[-] ERROR: {e}")
        elif len(parts) >= 2 and parts[1] == "-findg":
            webbrowser.open(f"https://www.google.com/search?q={parts[0]}")
            print(Fore.GREEN + f"[+] Google search opened for: {parts[0]}")
        elif len(parts) >= 2 and parts[1] == "-findyt":
            webbrowser.open(f"https://www.youtube.com/results?search_query={parts[0]}")
            print(Fore.GREEN + f"[+] YouTube search opened for: {parts[0]}")
        elif len(parts) >= 2 and parts[1] == "-findtt":
            webbrowser.open(f"https://www.tiktok.com/search?q={parts[0]}")
            print(Fore.GREEN + f"[+] TikTok search opened for: {parts[0]}")
        elif len(parts) >= 2 and parts[1] == "-findgit":
            webbrowser.open(f"https://github.com/search?q={parts[0]}")
            print(Fore.GREEN + f"[+] GitHub search opened for: {parts[0]}")
        elif len(parts) >= 2 and parts[1] == "-findyx":
            webbrowser.open(f"https://www.yandex.com/search/?text={parts[0]}")
            print(Fore.GREEN + f"[+] Yandex search opened for: {parts[0]}")
        elif len(parts) >= 2 and parts[1] == "-findddg":
            webbrowser.open(f"https://duckduckgo.com/?q={parts[0]}")
            print(Fore.GREEN + f"[+] DuckDuckGo search opened for: {parts[0]}")
        elif terminal == "whoami":
            if len(name) == 1:
                print(Fore.GREEN + "[!] Сіз ", name, "екенсіз!", "CILENT")
            if len(name) == 0:
                youname = input("└─$ You name: ")
            if not youname:
                print(Fore.YELLOW + "[-]Атау енгізілмген")
                continue
            else:
                name.append(youname)
                print(Fore.GREEN + "[+] Қош келдің " + youname + "!")
        elif len(parts) >= 2 and parts[1] == "-vw":
            view_file()
        elif terminal == "tts":
            asyncio.run(tts())
        elif len(parts) >= 2 and parts[0] == "curl":
            curl()
        elif terminal.startswith("https://") or terminal.startswith("http://"):
            print(Fore.LIGHTGREEN_EX+"Сайттар туралы командалар:\nweb - web(-tik, -yt, -git, -ggl)\nFINDS - 'traget'-find(-findg, -findyt, -findtt, -findgit, -findyx, -findddg)\nYT VIDEO - web yt {video-url})\nLocal Host - filename '-http'")
        elif terminal == "":
            None
        elif terminal == "server":
            print(f"LOCALHOST SERVER:\n{servers}")
        elif parts[0].startswith("c:/Users/рс/Downloads/"):
            file = os.path.join(parts[0])
            os.startfile(file)
        elif terminal == "finim":
            tkit1()
        elif len(parts) >= 2 and parts[0] == "dig":
            urls = parts[1]
            dig(urls)
        elif len(parts) >= 2 and parts[0] == "ch" and parts[1] == "-ip":
            print(ip_check(parts[-1]))
        elif len(parts) >= 2 and parts[0] == "ch" and parts[1] == "-P":
            url = parts[-1]
            check_port(url)
        elif len(parts) >= 2 and parts[0] == "pip" and parts[1] == "install":
            lib = parts[2]
            os.system(f"pip install {lib}")
        else:
            c = terminal
            print(Fore.RED+f"NOT THE COMMAND: {c}")
            print("Көмек үшін: help")
    except KeyboardInterrupt:
        save_data()
        print("\nByeBye")
        break
    except requests.exceptions.ConnectionError:
        print(Fore.RED + "ERROR: Интернет желісіне қосылыңыз!")
    except requests.exceptions.Timeout:
        print(Fore.RED + "ERROR: Сервер жауап бермеді (timeout).")
    except requests.exceptions.RequestException as e:
        print(Fore.RED + f"ERROR: Сұраныс қатесі: {e}")
    except NameError as e:
        pass
        print(e)