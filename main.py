import re
from datetime import datetime

import requests
from rich.console import Console
from rich.table import Table

# IPv4
def get_ipv4(domain):
    url = "https://dns.google/resolve"
    params = {"name": domain, "type": "A"}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        ipv4_addresses = []

        for answer in data.get("Answer", []):
            if answer.get("type") == 1:
                ipv4_addresses.append(answer["data"])

        return ipv4_addresses

    except requests.exceptions.RequestException as error:
        print(f"Terjadi kesalahan koneksi: {error}")
        return None

    except ValueError:
        print("Respons DNS tidak valid.")
        return None


# IPv6
def get_ipv6(domain):
    url = "https://dns.google/resolve"
    params = {"name": domain, "type": "AAAA"}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        ipv6_addresses = []

        for answer in data.get("Answer", []):
            if answer.get("type") == 28:
                ipv6_addresses.append(answer["data"])

        return ipv6_addresses

    except requests.exceptions.RequestException as error:
        print(f"Terjadi kesalahan koneksi: {error}")
        return None

    except ValueError:
        print("Respons DNS tidak valid.")
        return None


def show_table(domain, ipv4, ipv6):
    table = Table(title=f"Hasil pencarian: {domain}", show_lines=True)
    table.add_column("Jenis", style="cyan")
    table.add_column("Alamat", style="green")
    table.add_row("IPv4", "\n".join(ipv4) or "Tidak ditemukan")
    table.add_row("IPv6", "\n".join(ipv6) or "Tidak ditemukan")
    table.add_row("Dukungan IPv6", "Ya" if ipv6 else "Tidak")
    Console().print(table)


def save_log(domain, ipv4, ipv6, path="lookup.log"):
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{waktu} | {domain} | IPv4: {ipv4} | IPv6: {ipv6}\n")


def main():
    domain = input("Masukkan domain: ").strip()

    if not is_valid_domain(domain):
        print("Domain tidak valid!")
        return

    ipv4 = get_ipv4(domain)
    ipv6 = get_ipv6(domain)

    if ipv4 is None or ipv6 is None:
        return

    show_table(domain, ipv4, ipv6)
    save_log(domain, ipv4, ipv6)

# Input Validation
def is_valid_domain(domain):
    pattern = r"^(?=.{1,253}$)(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}$"

    return re.match(pattern, domain) is not None

if __name__ == "__main__":
    main()
