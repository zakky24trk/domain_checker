# Domain IPv4/IPv6 Checker

A Python command-line application that checks the IPv4 and IPv6 addresses of a domain using the Google Public DNS JSON API.

## Features

- Retrieve IPv4 addresses using DNS A records.
- Retrieve IPv6 addresses using DNS AAAA records.
- Validate domain name input.
- Display whether a domain supports IPv6.
- Handle connection errors and invalid responses.

## Requirements

- Python 3
- Requests library
- Internet connection

## Installation

Clone the repository:

```bash
git clone https://github.com/zakky24trk/domain_checker.git
```

Navigate to the project directory:

```bash
cd domain_checker
```

Install the required library:

```bash
pip install requests
```

## Usage

Run the application:

```bash
python main.py
```

Enter a domain name when prompted.

Example:

```text
Masukkan domain: google.com

Hasil pencarian:

IPv4:
[IPv4 addresses]

IPv6:
[IPv6 addresses]

Status IPv6:
Domain mendukung IPv6.
```

## API

This project uses the Google Public DNS JSON API:

https://dns.google/resolve

## Project Structure

```text
domain_checker/
├── main.py
├── README.md
└── .gitignore
```

## Contributors

- Muhamad Zakky
- Chintya
- Davin

## License

This project was developed for educational purposes.