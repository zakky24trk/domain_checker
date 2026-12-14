
import requests


def get_ipv4(domain):
    url = "https://dns.google/resolve"

    params = {
        "name": domain,
        "type": "A"
    }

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


def main():
    domain = input("Masukkan domain: ").strip()

    ipv4 = get_ipv4(domain)

    if ipv4 is None:
        return

    print("\nHasil pencarian IPv4:")

    if ipv4:
        for address in ipv4:
            print(address)
    else:
        print("Tidak ditemukan alamat IPv4.")


if __name__ == "__main__":
    main()
