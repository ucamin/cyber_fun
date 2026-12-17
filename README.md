# Website IP Address Lookup

A simple Python tool for resolving a website's IP addresses and displaying their approximate geographical locations. Part of the **Cyber Fun** collection.

## Features

- Resolves domain names to IPv4 and IPv6 addresses.
- Displays each address and its approximate city, region, and country.
- Uses the IP-API geolocation service.
- Handles invalid domain names and failed location lookups.

## Requirements

- Python 3
- `requests` Python package
- Internet access for geolocation lookups

## Installation

```bash
python -m pip install requests
```

## Usage

Place `README.md` and `get_IP_address.py` in the same folder, then run:

```bash
python get_IP_address.py
```

When prompted, enter a domain name, for example:

```text
Enter a website (e.g., google.com): google.com
```

The script prints the resolved IP addresses and any available location information. Results depend on DNS resolution and the geolocation service.

## Notes

- Enter a hostname such as `google.com`, not a full URL such as `https://google.com`.
- IP geolocation is approximate and does not reveal a device's precise physical location.
- The script queries `http://ip-api.com/json/`, which uses unencrypted HTTP. Avoid using it for sensitive IP addresses or privacy-sensitive workflows.
- Public geolocation APIs may impose rate limits or usage restrictions.

## Author

Aminur Rahman
