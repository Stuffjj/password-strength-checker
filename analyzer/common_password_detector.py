
from pathlib import Path


COMMON_PASSWORDS_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "common_passwords.txt"
)


def is_common_password(password):
    if not password:
        return False

    try:
        common_passwords = {
            line.strip().lower()
            for line in COMMON_PASSWORDS_FILE.read_text(
                encoding="utf-8"
            ).splitlines()
            if line.strip()
        }
    except FileNotFoundError:
        return False

    return password.lower() in common_passwords
