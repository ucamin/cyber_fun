#!/usr/bin/env python3
"""Cyber Fun: read-only checks for public website HTTPS and security headers."""
import argparse
import datetime as dt
import socket
import ssl
import sys
from urllib.parse import urlsplit

import requests

GREEN, YELLOW, RED, RESET = '\033[92m', '\033[93m', '\033[91m', '\033[0m'
HEADERS = {
    'Strict-Transport-Security': 'Helps browsers enforce HTTPS.',
    'Content-Security-Policy': 'Can limit unwanted content and script sources.',
    'X-Content-Type-Options': 'Helps prevent MIME-type sniffing.',
    'Referrer-Policy': 'Controls referrer information shared with other sites.',
    'Permissions-Policy': 'Controls access to certain browser features.',
}


def target_url(value):
    value = value.strip()
    if not value:
        raise ValueError('Enter a website hostname or URL.')
    if '://' not in value:
        value = 'https://' + value
    parsed = urlsplit(value)
    if parsed.scheme not in ('http', 'https') or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError('Use a public HTTP(S) website URL without credentials.')
    return parsed


def result(label, ok, detail=''):
    color = GREEN if ok else YELLOW
    print(f'  {color}{"PASS" if ok else "CHECK"}{RESET}  {label}' + (f' - {detail}' if detail else ''))


def check_tls(host, port):
    print('\nTLS CERTIFICATE')
    try:
        context = ssl.create_default_context()
        with socket.create_connection((host, port), timeout=6) as sock:
            with context.wrap_socket(sock, server_hostname=host) as secure:
                cert = secure.getpeercert()
                expires = ssl.cert_time_to_seconds(cert['notAfter'])
                days = int((expires - dt.datetime.now(dt.timezone.utc).timestamp()) // 86400)
                result('Certificate verified', True, secure.version())
                result('Certificate expiry', days >= 30, f'{days} days remaining')
    except (OSError, ssl.SSLError, KeyError, ValueError) as exc:
        result('TLS connection / certificate verification', False, str(exc))


def check_site(url):
    parsed = target_url(url)
    host = parsed.hostname
    print('\n' + '=' * 48)
    print('       CYBER FUN | WEBSITE SECURITY')
    print('=' * 48)
    print('Target:', parsed.geturl())
    print('Read-only checks; no vulnerability exploitation.\n')
    # Use HTTPS directly for certificate testing, even if user entered HTTP.
    check_tls(host, parsed.port if parsed.scheme == 'https' and parsed.port else 443)
    print('\nHTTP AND SECURITY HEADERS')
    try:
        response = requests.get(parsed.geturl(), timeout=8, allow_redirects=True,
                                headers={'User-Agent': 'CyberFun-SecurityChecker/1.0'}, stream=True)
        try:
            result('Final connection uses HTTPS', response.url.startswith('https://'), response.url)
            print('  HTTP status:', response.status_code)
            for header, purpose in HEADERS.items():
                result(header, header.lower() in {k.lower() for k in response.headers}, purpose)
            csp = response.headers.get('Content-Security-Policy', '')
            frame_protected = 'frame-ancestors' in csp.lower() or 'X-Frame-Options' in response.headers
            result('Clickjacking header protection', frame_protected,
                   'CSP frame-ancestors or X-Frame-Options')
        finally:
            response.close()
    except requests.RequestException as exc:
        result('HTTP request', False, str(exc))
    if parsed.scheme == 'https' and parsed.port is None:
        print('\nHTTP TO HTTPS REDIRECT')
        try:
            response = requests.get('http://' + host + '/', timeout=6,
                                    allow_redirects=True, stream=True)
            try:
                result('HTTP redirects to HTTPS', response.url.startswith('https://'), response.url)
            finally:
                response.close()
        except requests.RequestException as exc:
            result('Redirect test unavailable', False, str(exc))
    print('\nNote: Header presence does not prove secure configuration.')
    print('A missing header does not automatically mean a vulnerability.')


def main():
    parser = argparse.ArgumentParser(description='Basic website security checks')
    parser.add_argument('website', nargs='?', help='e.g. example.com')
    args = parser.parse_args()
    try:
        check_site(args.website or input('Enter website (e.g. example.com): '))
    except (ValueError, KeyboardInterrupt) as exc:
        print('\nError:', exc or 'Cancelled')
        sys.exit(1)


if __name__ == '__main__':
    main()
