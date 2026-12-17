# Password Strength Checker

A colorful, interactive terminal project for **Cyber Fun**.

## Features
- Password input displayed as `*`, never in plain text.
- Live **red / amber / green** strength indicator.
- Checklist updates instantly for length, uppercase, lowercase, numbers and symbols.
- Warns about a few common passwords and obvious patterns.
- Runs offline without installing extra packages.

## Requirements
- Python 3.9+ on Linux or macOS
- ANSI-compatible terminal (such as Ubuntu Terminal)

## Run
```bash
python3 password_checker.py
```

Type a **sample password**. Press Backspace to edit or Enter to finish. The display refreshes in place as you type.

## Privacy and limitations
This tool does not save or send passwords. The color is an **educational heuristic**, not a reliable measure of cracking resistance. It does not check leaked-password databases. Do not enter real passwords into demo tools; use a password manager and MFA for real accounts.

## Author
Aminur Rahman
