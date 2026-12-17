# 🔐 Password Strength Checker

An interactive, beginner-friendly Python password-strength checker built for **Cyber Fun** by **Aminur Rahman**.

As you type, the program masks each character with `*`, updates a colour-coded strength bar, and shows a live checklist of ways to improve the password. It runs **offline** and does not save or transmit the password.

> **Important:** The rating is an educational estimate, not a guarantee of password security. Use sample passwords when demonstrating this tool.

## ✨ Features

- **Masked input:** Displays `*` instead of the characters typed.
- **Live strength bar:** Red for **Weak**, amber for **Medium**, and green for **Strong**.
- **Instant feedback:** The display refreshes as you type without adding repeated lines.
- **Interactive checklist:** Checks for 12+ characters, uppercase letters, lowercase letters, numbers, and special characters.
- **Pattern warnings:** Flags a small set of common passwords, obvious sequences, and repeated characters.
- **Offline and lightweight:** Uses Python's standard library only; no installation of extra packages is needed.

## 📁 Project structure

```text
02-Password-Strength-Checker/
├── password_checker.py
└── README.md
```

## ⚙️ Requirements

- Python 3.9 or newer
- Linux or macOS terminal with ANSI colour support

> The interactive input uses `termios` and `tty`, so this version is not designed for native Windows Command Prompt or PowerShell.

## 🚀 How to run

Open a terminal in the project folder and run:

```bash
python3 password_checker.py
```

1. Type a **sample password**. Each character appears as `*`.
2. Watch the strength bar and checklist update while you type.
3. Use **Backspace** to remove characters.
4. Press **Enter** to finish, or **Ctrl+C** to cancel.

## 🖥️ Example output

The following is an **illustrative example** of the terminal interface after entering a sample password. The real program uses red, amber, and green colours.

```text
╭──────────────────────────────────────────╮
│       CYBER FUN | PASSWORD CHECKER       │
╰──────────────────────────────────────────╯

  Password   ******************
  Strength   STRONG
  [█████████████████████]

  PASSWORD CHECKLIST
  ✓ 12+ characters
  ✓ Uppercase letter (A-Z)
  ✓ Lowercase letter (a-z)
  ✓ Number (0-9)
  ✓ Special character (!@#$...)

  Enter: finish   Backspace: delete   Ctrl+C: quit
  Educational estimate only; not a security guarantee.
```

*Example only: the number of asterisks, checklist and rating depend on what is entered.*

## 🎨 Understanding the strength bar

| Colour | Rating | Meaning |
|---|---|---|
| 🔴 Red | **Weak** | Short, predictable, or missing several checklist items. |
| 🟠 Amber | **Medium** | Meets some requirements but could be improved. |
| 🟢 Green | **Strong** | Meets the tool's basic checks; still not guaranteed secure. |

## 💡 Tips for better passwords

- Prefer **long, unique passwords**: at least 12 characters, ideally 16 or more.
- A randomly generated password or long, memorable passphrase is usually better than a short complicated password.
- Avoid names, common words, obvious sequences such as `1234`, and reused passwords.
- Use a reputable password manager and enable **multi-factor authentication (MFA)**.

## 🔒 Privacy and limitations

- Passwords are checked locally and are **not saved or sent to a server**.
- This program checks only simple patterns and a **small built-in list** of common passwords.
- It does **not** check breached-password databases, estimate real-world cracking time, or guarantee account security.
- Meeting all checklist requirements does not necessarily make a password safe.
- Do not type real account passwords into demonstration tools or untrusted software.

## 👤 Author

**Aminur Rahman**  
Cyber Fun | Python Cybersecurity Learning Projects
