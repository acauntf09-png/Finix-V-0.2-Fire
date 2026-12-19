# 🔥 FINIX TERMINAL V 0.2 Fire

### Your Windows, Your Terminal.

**FINIX TERMINAL** — Python тілінде жасалған, Windows жүйесіне арналған көпфункциялы командалық орта. Ол файлдармен жұмыс істеу, жүйе ақпаратын қарау, желіні диагностикалау, веб-құралдарды пайдалану және қосымша қауіпсіздік талдауын орындау мүмкіндіктерін біріктіреді.

![Version](https://img.shields.io/badge/Version-0.2%20Fire-red)
![Platform](https://img.shields.io/badge/Platform-Windows-blue)
![Language](https://img.shields.io/badge/Language-Python-yellow)

---

## ⚡ Негізгі мүмкіндіктер

### 📁 1. File Manager
- Файлдар мен қалталарды тізімдеу.
- Жаңа файл жасау.
- Файлды өңдеу және мазмұнын оқу.
- Файлды ашу немесе жою.
- Файлдың көлемін, түрін және уақыт мәліметтерін қарау.
- Жасырын файлдарды көрсету.
- Python файлдарын іске қосу.

### 💻 2. System Information
- Windows нұсқасын анықтау.
- CPU және GPU ақпаратын көрсету.
- RAM және диск көлемін тексеру.
- Процессор жүктемесін көрсету.
- Python нұсқасы мен компьютер атауын шығару.
- Экранның жаңарту жиілігін көру және қолдау көрсетілетін жиілікке өзгерту.

### 🌐 3. Network Tools
- Local және Public IP анықтау.
- Wi-Fi атауы мен жылдамдығын көрсету.
- Ping арқылы байланыс сапасын тексеру.
- Доменнің IP мекенжайын анықтау.
- IP туралы географиялық ақпарат алу.
- IP мекенжайының Local немесе Global екенін анықтау.
- Белгілі TCP порттарының қолжетімділігін тексеру.
- Curl командаларын орындау.

### 🖥️ 4. Local HTTP Server
- HTML файлын жергілікті HTTP сервер арқылы іске қосу.
- Localhost мекенжайын автоматты түрде алу.
- Серверлер тізімін көру.

### 🔍 5. Web Search
Google, YouTube, TikTok, GitHub, Yandex және DuckDuckGo арқылы іздеу.

Сонымен қатар:
- Сайттарды браузерде ашу.
- YouTube видеосын сілтеме арқылы ашу.
- Сайтқа HTTP сұраныс жіберу.
- Сайттан cookie ақпаратын JSON файлына сақтау.

### 🛠️ 6. Extra Tools
- QR Code Generator.
- Webcam арқылы сурет түсіру.
- Text-to-Speech (қазақ, орыс, ағылшын тілдері).
- Matrix анимациясы.
- Күнтізбе.
- Күн мен уақытты көрсету.
- JSON арқылы деректерді сақтау.
- Claude және ChatGPT бағдарламаларын жүктеу.

---

## 🛡️ FINIM Security Toolkit v3.0

FINIX құрамындағы қосымша желілік және қауіпсіздік талдау құралы.

| Құрал | Мүмкіндігі |
|---|---|
| IP Analyzer | IP мекенжайының түрі мен қасиеттерін тексеру |
| MAC Inspector | MAC және желілік интерфейс ақпаратын көрсету |
| DNS Checker | DNS нәтижелерін салыстыру |
| Email Security | SPF, DMARC және DKIM жазбаларын тексеру |
| GPS Inspector | Координаталардың дұрыстығын тексеру |
| Network Security | Firewall және желі конфигурациясын қарау |
| Security Analyzer | Firewall күйін базалық тексеру |
| Report Generator | JSON форматында есеп жасау |

---

## ⌨️ FINIX COMMANDS

### General Commands

| Команда | Қызметі |
|---|---|
| `help` | Командалар тізімі |
| `about` | Бағдарлама туралы ақпарат |
| `version` | Нұсқаны көрсету |
| `cls` | Экранды тазалау |
| `exit` | Терминалдан шығу |
| `whoami` | Пайдаланушы атын сақтау |
| `dtime` | Күн мен уақытты көрсету |
| `save` | Деректерді сақтау |

### File Commands

| Команда | Қызметі |
|---|---|
| `ls` | Көрінетін файлдар мен қалталар |
| `ls -a` | Барлық элементтер |
| `ls -f` | Тек файлдар |
| `ls -dir` | Тек қалталар |
| `filename -nwf` | Жаңа файл жасау |
| `edf` | Файлды өңдеу |
| `filename -vw` | Файл мазмұнын оқу |
| `filename -o` | Файлды ашу |
| `filename -d` | Файлды немесе бос қалтаны жою |
| `filename -i` | Файл ақпаратын көрсету |
| `filename -rpy` | Python файлын іске қосу |

### System Commands

| Команда | Қызметі |
|---|---|
| `inf -sys` | Жүйе ақпаратын көрсету |
| `inf -wifi` | Wi-Fi ақпаратын көрсету |
| `inf -hz` | Экран жаңарту жиілігін қарау |
| `inf -hz 60` | Қолдау көрсетілсе, 60 Hz орнату |
| `ping` | Google серверіне Ping жіберу |
| `getip` | Local және Public IP алу |
| `cam` | Камераны ашу |
| `makeqr` | QR код жасау |
| `tts` | Мәтінді дыбысқа айналдыру |

### Network Commands

| Команда | Қызметі |
|---|---|
| `dig example.com` | Домен IP мекенжайын анықтау |
| `ch -I 8.8.8.8` | IP туралы ақпарат алу |
| `ch -ip 192.168.1.1` | IP түрін анықтау |
| `ch -P example.com` | Белгілі порттарды тексеру |
| `curl -I https://example.com` | HTTP тақырыптарын сұрау |

### Web Commands

| Команда | Қызметі |
|---|---|
| `web -yt` | YouTube ашу |
| `web -git` | GitHub ашу |
| `web -ggl` | Google ашу |
| `web -tik` | TikTok ашу |
| `web yt URL` | YouTube видеосын ашу |
| `word -findg` | Google іздеуі |
| `word -findyt` | YouTube іздеуі |
| `word -findtt` | TikTok іздеуі |
| `word -findgit` | GitHub іздеуі |
| `word -findyx` | Yandex іздеуі |
| `word -findddg` | DuckDuckGo іздеуі |
| `site -cki` | Сайт cookie ақпаратын сақтау |

### Extra Commands

| Команда | Қызметі |
|---|---|
| `finim` | FINIM Toolkit іске қосу |
| `ins mtrx` | Matrix мүмкіндігін қосу |
| `mtrx` | Matrix режимі |
| `mtrx -y` | Matrix анимациясын іске қосу |
| `filename -http` | HTML Local HTTP серверін іске қосу |
| `Y M -cld` | Күнтізбе көрсету |
| `ins claude` | Claude бағдарламасын жүктеу |
| `ins gpt` | ChatGPT бағдарламасын жүктеу |
| `pip install package` | Python кітапханасын орнату |
| `server` | Серверлер тізімін көрсету |
| `lcat` | Файлдар журналы |
| `lsy` | Командалар тарихы |

**Ескерту:** `word`, `site`, `filename`, `Y`, `M` — мысалдағы мәндердің орнына нақты атауды, іздеу сөзін немесе параметрді енгізу керек.

---

## 📦 Installation

### Requirements
- Windows 10 / 11
- Python 3
- Internet connection (онлайн функциялар үшін)
- Webcam (камера функциясы үшін)

### 1. Clone Repository

```bash
git clone https://github.com/acauntf09-png/Finix-V-0.2-Fire.git
```

### 2. Open Project Folder

```bash
cd Finix-V-0.2-Fire
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start FINIX

```bash
python Finix.py
```

---

## 📂 Project Structure

```text
Finix-V-0.2-Fire/
│
├── Finix.py
├── Finim.py
├── Lego.py
├── requirements.txt
└── README.md
```

| Файл | Міндеті |
|---|---|
| `Finix.py` | Негізгі терминал |
| `Finim.py` | FINIM Security Toolkit |
| `Lego.py` | ASCII логотип |
| `requirements.txt` | Python кітапханалары |
| `README.md` | Жоба сипаттамасы |

---

## 📚 Dependencies

- colorama
- requests
- opencv-python
- psutil
- qrcode[pil]
- edge-tts

---

## ⚠️ Disclaimer

FINIX — оқу, бағдарламалау және жүйені диагностикалау мақсатындағы жоба.

- Желілік тексерулерді тек өзіңе тиесілі немесе рұқсатың бар жүйелерде орында.
- Cookie ақпаратын тек рұқсат етілген сайттарда пайдалан.
- Интернеттен жүктелетін бағдарламаларды іске қоспас бұрын олардың қауіпсіздігін тексер.
- Кейбір функциялар Windows параметрлеріне және интернет байланысына тәуелді.

---

## 🚀 Future Development

FINIX жобасы әлі де дамып жатыр. Болашақ жаңартуларда жаңа құралдар, мүмкіндіктер және жақсартылған интерфейс қосылуы мүмкін.

---

**FINIX TERMINAL V 0.2 Fire**

*Your Windows, Your Terminal.*

GitHub Repository:  
https://github.com/acauntf09-png/Finix-V-0.2-Fire
