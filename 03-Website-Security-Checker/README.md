# 🌐 Website Security Checker

A beginner-friendly Python tool for checking basic website security settings. Part of the **Cyber Fun** collection by **Aminur Rahman**.

The tool checks HTTPS, TLS certificate validity and expiry, common HTTP security headers, and whether a website redirects HTTP to HTTPS. Results are displayed in the terminal using colour-coded **PASS** and **CHECK** indicators.

> **Important:** This is a basic configuration checker, not a vulnerability scanner or a guarantee that a website is secure.

## ✨ Features

- **HTTPS:** Shows whether the final website URL uses HTTPS.
- **TLS certificate:** Checks certificate validity and reports the number of days until expiry.
- **HTTP status:** Displays the website's response status code.
- **Security headers:** Checks for `Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options`, `Referrer-Policy`, and `Permissions-Policy`.
- **Clickjacking protection:** Looks for `X-Frame-Options` or a CSP `frame-ancestors` directive.
- **HTTP → HTTPS redirect:** Tests whether the HTTP homepage redirects to HTTPS.
- **Clear feedback:** Displays colour-coded PASS / CHECK results and handles common connection errors.

## 📁 Project files

```text
03-Website-Security-Checker/
├── website_security.py
├── requirements.txt
└── README.md
```

## ⚙️ Requirements

- Python 3.9 or newer
- Internet access
- Python package: `requests`

Install dependencies from the project folder:

```bash
python3 -m pip install -r requirements.txt
```

## 🚀 How to run

**Option 1: Enter the website when prompted**

```bash
python3 website_security.py
```

Then type a domain such as `example.com`.

**Option 2: Provide the website directly**

```bash
python3 website_security.py example.com
```

You can also provide a full URL:

```bash
python3 website_security.py https://example.com
```

## 🖥️ Example output

The following is an **illustrative example**, not a live scan or verified result for `example.com`:

```text
$ python3 website_security.py example.com

================================================
       CYBER FUN | WEBSITE SECURITY
================================================
Target: https://example.com
Read-only checks; no vulnerability exploitation.

TLS CERTIFICATE
  PASS  Certificate verified - TLSv1.3
  PASS  Certificate expiry - 85 days remaining

HTTP AND SECURITY HEADERS
  PASS  Final connection uses HTTPS - https://example.com/
  HTTP status: 200
  PASS  Strict-Transport-Security - Helps browsers enforce HTTPS.
  CHECK Content-Security-Policy - Can limit unwanted content and script sources.
  PASS  X-Content-Type-Options - Helps prevent MIME-type sniffing.
  PASS  Referrer-Policy - Controls referrer information shared with other sites.
  CHECK Permissions-Policy - Controls access to certain browser features.
  CHECK Clickjacking header protection - CSP frame-ancestors or X-Frame-Options

HTTP TO HTTPS REDIRECT
  PASS  HTTP redirects to HTTPS - https://example.com/

Note: Header presence does not prove secure configuration.
A missing header does not automatically mean a vulnerability.
```

Actual results depend on the website and may change over time.

## 📖 Understanding the results

| Result | Meaning |
|---|---|
| **PASS** (green) | The basic check passed. |
| **CHECK** (yellow) | A setting is missing, cannot be verified, or needs review. It does not necessarily indicate a vulnerability. |

For example, a missing `Content-Security-Policy` header may be worth investigating, but it does not automatically mean the site is vulnerable. Similarly, having the header does not prove that its policy is correctly configured.

## 🔒 Responsible use and limitations

- Only assess websites you own or are authorised to test.
- The tool performs ordinary read-only HTTP and TLS requests; it does not attempt exploitation.
- It does not detect SQL injection, cross-site scripting, malware, or other application vulnerabilities.
- It checks the **presence**, not the complete effectiveness, of security headers.
- CDN configurations, redirects, custom ports, and network restrictions may affect results.
- Avoid entering internal/private URLs or URLs containing credentials.

## 👤 Author

**Aminur Rahman**  
Cyber Fun | Python Cybersecurity Learning Projects
