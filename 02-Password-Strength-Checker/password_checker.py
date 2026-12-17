"""Cyber Fun: live terminal password-strength demo (Linux/macOS)."""
import re
import sys
import termios
import tty

RED = '\033[91m'
AMBER = '\033[33m'
GREEN = '\033[92m'
DIM = '\033[2m'
RESET = '\033[0m'
COMMON = {'password', 'password123', '123456', '12345678', '123456789',
          'qwerty', 'qwerty123', 'admin', 'admin123', 'letmein', 'welcome',
          'iloveyou', 'abc123', '111111', 'password1'}


def assess(password):
    checks = [
        ('12+ characters', len(password) >= 12),
        ('Uppercase letter (A-Z)', any(c.isascii() and c.isupper() for c in password)),
        ('Lowercase letter (a-z)', any(c.isascii() and c.islower() for c in password)),
        ('Number (0-9)', any(c in '0123456789' for c in password)),
        ('Special character (!@#$...)', any(not c.isalnum() for c in password)),
    ]
    lower = password.lower()
    predictable = (lower in COMMON or
                   any(s in lower for s in ('1234', 'abcd', 'qwerty', 'asdf', '4321')) or
                   bool(re.search(r'(.)\1{3,}', password)))
    score = sum(ok for _, ok in checks)
    if len(password) < 8 or predictable:
        score = min(score, 1)
    if not password:
        return 'Waiting', DIM, 0, checks, predictable
    if score <= 2:
        return 'WEAK', RED, 1, checks, predictable
    if score <= 4:
        return 'MEDIUM', AMBER, 2, checks, predictable
    return 'STRONG', GREEN, 3, checks, predictable


def screen(password):
    label, color, level, checks, predictable = assess(password)
    filled = (0, 7, 14, 21)[level]
    bar = color + '█' * filled + RESET + DIM + '░' * (21-filled) + RESET
    lines = [
        '╭──────────────────────────────────────────╮',
        '│       CYBER FUN | PASSWORD CHECKER       │',
        '╰──────────────────────────────────────────╯',
        '',
        f'  Password   {"*" * len(password)}',
        f'  Strength   {color}{label}{RESET}',
        f'  [{bar}]',
        '',
        '  PASSWORD CHECKLIST',
    ]
    for name, ok in checks:
        lines.append(f'  {GREEN + "✓" + RESET if ok else DIM + "○" + RESET} {name}')
    if predictable:
        lines.append(f'  {RED}! Avoid common passwords and obvious patterns.{RESET}')
    lines += ['', '  Enter: finish   Backspace: delete   Ctrl+C: quit',
              '  Educational estimate only; not a security guarantee.']
    return '\n'.join(lines)


def main():
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        print('Please run in a terminal (TTY).')
        return
    fd = sys.stdin.fileno()
    original = termios.tcgetattr(fd)
    password = []
    try:
        tty.setraw(fd)
        # Clear the display and redraw from the same top-left position.
        # Unlike relative cursor movement, this does not drift on each keystroke.
        while True:
            sys.stdout.write('\033[H\033[2J' + screen(''.join(password)).replace('\n', '\r\n') + '\r\n')
            sys.stdout.flush()
            key = sys.stdin.read(1)
            if key in ('\r', '\n'):
                break
            if key == '\x03':
                raise KeyboardInterrupt
            if key in ('\x7f', '\x08'):
                if password:
                    password.pop()
            elif key == '\x1b':
                # Consume typical arrow-key CSI sequence without inserting characters.
                next_key = sys.stdin.read(1)
                if next_key == '[':
                    sys.stdin.read(1)
            elif key.isprintable() and len(password) < 64:
                password.append(key)
        label = assess(''.join(password))[0]
    except KeyboardInterrupt:
        sys.stdout.write('\r\nCancelled.\r\n')
        return
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, original)
    print(f'\nFinal rating: {label}')
    print('Your password was not saved or transmitted.')
    password.clear()


if __name__ == '__main__':
    main()
