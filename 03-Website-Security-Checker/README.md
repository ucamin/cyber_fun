# Website Security Checker

A beginner-friendly, read-only Python website security checker for **Cyber Fun**.

## Features
- Verifies the HTTPS TLS certificate and reports days until expiry.
- Shows the final URL and HTTP response status.
- Checks for common response headers: HSTS, CSP, X-Content-Type-Options, Referrer-Policy and Permissions-Policy.
- Checks for basic clickjacking protection (`frame-ancestors` or `X-Frame-Options`).
- Tests whether the site's HTTP homepage redirects to HTTPS.
- Prints color-coded PASS / CHECK indicators.

## Requirements
Python 3.9+ and internet access.

```bash
python3 -m pip install -r requirements.txt
```

## Usage
```bash
python3 website_security.py example.com
```
Or run `python3 website_security.py` and enter a website when prompted.

## Important notes
- This is a **basic configuration review**, not a vulnerability scanner, penetration test or security certification.
- A missing header is not necessarily a vulnerability; header presence alone does not prove correct configuration.
- Sites behind CDNs or with unusual redirects can produce different results.
- The tool sends ordinary web requests and does not exploit vulnerabilities. Only test sites you are authorised to assess.
- Do not supply internal, private, or credential-bearing URLs.

## Author
Aminur Rahman
