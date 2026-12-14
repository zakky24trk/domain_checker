import requests
import requests
import re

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


# Main program
def main():
    domain = input("Masukkan domain: ").strip()

    if not is_valid_domain(domain):
        print("Domain tidak valid!")
        return

    ipv4 = get_ipv4(domain)
    ipv6 = get_ipv6(domain)

    if ipv4 is None or ipv6 is None:
        return

    print("\nHasil pencarian:")

    print("\nIPv4:")
    if ipv4:
        for address in ipv4:
            print(address)
    else:
        print("Tidak ditemukan alamat IPv4.")

    print("\nIPv6:")
    if ipv6:
        for address in ipv6:
            print(address)
    else:
        print("Tidak ditemukan alamat IPv6.")

    print("\nStatus IPv6:")
    if ipv6:
        print("Domain mendukung IPv6.")
    else:
        print("Domain tidak memiliki alamat IPv6.")


# Input Validation
def is_valid_domain(domain):
    pattern = r"^(?=.{1,253}$)(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,63}$"

    return re.match(pattern, domain) is not None

if __name__ == "__main__":
    main()
