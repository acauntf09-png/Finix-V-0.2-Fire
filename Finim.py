
def all():

    import os
    import re
    import json
    import socket
    import ipaddress
    import subprocess
    import uuid
    import platform

    from datetime import datetime

    VERSION = "3.0"
    APP_NAME = "FINIM SPOOFING & SECURITY TOOLKIT"
    REPORT_DIR = "reports"

    class Color:
        RESET = "\033[0m"
        RED = "\033[91m"
        GREEN = "\033[92m"
        YELLOW = "\033[93m"
        BLUE = "\033[94m"
        CYAN = "\033[96m"

    def paint(text, color):
        return f"{color}{text}{Color.RESET}"

    def clear():
        os.system("cls" if os.name == "nt" else "clear")

    def pause():
        input("\nPress ENTER to continue...")

    def command(args, timeout=15):
        try:
            result = subprocess.run(
                args,
                capture_output=True,
                text=True,
                errors="replace",
                timeout=timeout,
                shell=False
            )
            return result.stdout.strip()
        except Exception as error:
            return f"ERROR: {error}"

    def banner():
        clear()
        print(paint(r"""
  ______ _____ _   _ _____ __  __
 |  ____|_   _| \ | |_   _|  \/  |
 | |__    | | |  \| | | | | \  / |
 |  __|   | | | . ` | | | | |\/| |
 | |     _| |_| |\  |_| |_| |  | |
 |_|    |_____|_| \_|_____|_|  |_|

     SPOOFING & SECURITY TOOLKIT
                  v3.0
        """, Color.CYAN))
        print(paint("WINDOWS SECURITY EDITION", Color.GREEN))
        print("=" * 50)

    def section(name):
        print("\n" + paint(f"[ {name} ]", Color.YELLOW))

    # 1. IP ANALYZER
    def ip_analyzer():
        banner()
        section("IP ANALYZER")

        ip = input("Enter IP: ").strip()

        try:
            address = ipaddress.ip_address(ip)

            print("Address:", address)
            print("Version:", address.version)
            print("Private:", address.is_private)
            print("Global:", address.is_global)
            print("Loopback:", address.is_loopback)
            print("Multicast:", address.is_multicast)

        except ValueError:
            print(paint("Invalid IP!", Color.RED))

        pause()

    # 2. MAC INSPECTOR
    def mac_inspector():
        banner()
        section("MAC INSPECTOR")

        print(command(["getmac", "/v", "/fo", "table"]))

        print("\nNetwork configuration:")
        print(command(["ipconfig", "/all"], timeout=20))

        pause()

    # 3. DNS CHECKER
    def valid_domain(domain):
        pattern = (
            r"^(?=.{1,253}$)"
            r"(?:[a-zA-Z0-9]"
            r"(?:[a-zA-Z0-9-]{0,61}"
            r"[a-zA-Z0-9])?\.)+"
            r"[a-zA-Z]{2,63}$"
        )
        return bool(re.fullmatch(pattern, domain))

    def dns_query(domain, resolver=None):
        args = ["nslookup", "-type=A", domain]
        if resolver:
            args.append(resolver)
        return command(args)

    def extract_ips(output):
        found = set()

        for item in re.findall(
            r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
            output
        ):
            try:
                address = ipaddress.ip_address(item)
                if address.is_global:
                    found.add(str(address))
            except ValueError:
                pass

        return found

    def dns_checker():
        banner()
        section("DNS CHECKER")

        domain = input("Domain: ").strip()

        if not valid_domain(domain):
            print("Invalid domain!")
            pause()
            return

        results = {}

        for name, resolver in [
            ("SYSTEM", None),
            ("CLOUDFLARE", "1.1.1.1"),
            ("GOOGLE", "8.8.8.8")
        ]:
            print(f"\n[+] {name}")

            result = dns_query(domain, resolver)
            results[name] = extract_ips(result)

            print(result)

        print("\n[+] DNS COMPARISON")

        for name, ips in results.items():
            print(name, sorted(ips))

        values = list(results.values())

        if all(values) and values[0] == values[1] == values[2]:
            print(paint("DNS results match.", Color.GREEN))
        else:
            print(paint(
                "DNS differences detected; investigate further.",
                Color.YELLOW
            ))

        pause()

    # 4. EMAIL CHECKER
    def email_checker():
        banner()
        section("EMAIL SECURITY")

        domain = input("Email domain: ").strip()

        if not valid_domain(domain):
            print("Invalid domain!")
            pause()
            return

        for name, query in [
            ("SPF", domain),
            ("DMARC", "_dmarc." + domain)
        ]:
            print(f"\n[+] {name}")

            result = command([
                "nslookup",
                "-type=TXT",
                query
            ])

            print(result)

            if name == "SPF":
                found = "v=spf1" in result.lower()
            else:
                found = "v=dmarc1" in result.lower()

            print(
                paint("RECORD FOUND", Color.GREEN)
                if found else
                paint("NOT DETECTED", Color.YELLOW)
            )

        selector = input("\nDKIM selector (ENTER to skip): ").strip()

        if selector:
            if re.fullmatch(r"[a-zA-Z0-9_-]{1,63}", selector):
                result = command([
                    "nslookup",
                    "-type=TXT",
                    f"{selector}._domainkey.{domain}"
                ])
                print(result)
            else:
                print("Invalid selector.")

        pause()

    # 5. GPS INSPECTOR
    def gps_inspector():
        banner()
        section("GPS DATA INSPECTOR")

        try:
            lat = float(input("Latitude: "))
            lon = float(input("Longitude: "))

            if not -90 <= lat <= 90:
                raise ValueError("Invalid latitude")

            if not -180 <= lon <= 180:
                raise ValueError("Invalid longitude")

            print(paint("Coordinates valid.", Color.GREEN))
            print("Latitude:", lat)
            print("Longitude:", lon)

        except ValueError as error:
            print(paint(str(error), Color.RED))

        pause()

    # 6. NETWORK SECURITY
    def network_security():
        banner()
        section("NETWORK SECURITY")

        print("Hostname:", socket.gethostname())
        print("OS:", platform.platform())
        print("Python:", platform.python_version())

        print("\n[+] FIREWALL")

        print(command([
            "netsh",
            "advfirewall",
            "show",
            "allprofiles",
            "state"
        ]))

        print("\n[+] NETWORK INTERFACES")
        print(command(["ipconfig", "/all"], timeout=20))

        pause()

    # 7. SECURITY ANALYZER
    def security_analyzer():
        banner()
        section("SECURITY ANALYZER")

        firewall = command([
            "netsh",
            "advfirewall",
            "show",
            "allprofiles",
            "state"
        ])

        if "ON" in firewall.upper():
            print(paint("[OK] Firewall ON", Color.GREEN))
        else:
            print(paint("[!] Firewall status needs checking", Color.YELLOW))

        print("\nBasic check completed.")
        pause()

    # 8. REPORT
    def save_report():
        banner()
        section("REPORT GENERATOR")

        os.makedirs(REPORT_DIR, exist_ok=True)

        report = {
            "tool": APP_NAME,
            "version": VERSION,
            "timestamp": datetime.now().isoformat(),
            "hostname": socket.gethostname(),
            "os": platform.platform(),
            "network": command(["ipconfig", "/all"]),
            "mac": command(["getmac"])
        }

        filename = datetime.now().strftime(
            "FINIM_%Y%m%d_%H%M%S.json"
        )

        path = os.path.join(REPORT_DIR, filename)

        with open(path, "w", encoding="utf-8") as file:
            json.dump(
                report,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(paint(f"Saved: {path}", Color.GREEN))
        pause()

    # MAIN MENU
    while True:
        banner()

        print("""
 [1] IP ANALYZER
 [2] MAC INSPECTOR
 [3] DNS CHECKER
 [4] EMAIL SECURITY
 [5] GPS INSPECTOR

 [6] NETWORK SECURITY
 [7] SECURITY ANALYZER
 [8] SAVE REPORT

 [0] EXIT
""")

        choice = input("FINIM >> ").strip()

        menu = {
            "1": ip_analyzer,
            "2": mac_inspector,
            "3": dns_checker,
            "4": email_checker,
            "5": gps_inspector,
            "6": network_security,
            "7": security_analyzer,
            "8": save_report
        }

        if choice == "0":
            clear()
            from Lego import ascii_art
            print("FINIM CLOSED.")
            print("Thank you for using FINIM!")
            ascii_art()
            break

        elif choice in menu:
            menu[choice]()

        else:
            print("Invalid option!")
            pause()
