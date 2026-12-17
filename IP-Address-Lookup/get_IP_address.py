import socket
import requests

website = input("Enter a website (e.g., google.com): ")

try:
    results = socket.getaddrinfo(website, None)

    ips = set()
    for result in results:
        ips.add(result[4][0])

    print(f"\nIP addresses for {website}:\n")

    for ip in sorted(ips):
        try:
            response = requests.get(
                f"http://ip-api.com/json/{ip}",
                timeout=5
            ).json()

            country = response.get("country", "Unknown")
            region = response.get("regionName", "Unknown")
            city = response.get("city", "Unknown")

            ip_type = "IPv6" if ":" in ip else "IPv4"

            print(f"{ip_type}: {ip}")
            print(f"Location: {city}, {region}, {country}")
            print("-" * 50)

        except Exception:
            print(f"{ip} - Location lookup failed")

except socket.gaierror:
    print("Unable to resolve the domain.")
