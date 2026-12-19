
import re


def detect_patterns(password):
    findings = []

    if not password:
        return findings

    # Detect repeated characters
    if re.search(r"(.)\1{2,}", password):
        findings.append("Repeated characters detected.")

    # Detect sequential numbers
    sequences = [
        "0123456789",
        "9876543210",
        "123456",
        "654321"
    ]

    if any(sequence in password for sequence in sequences):
        findings.append("Sequential numbers detected.")

    # Detect common keyboard patterns
    keyboard_patterns = [
        "qwerty",
        "asdf",
        "zxcv",
        "qwert",
        "1qaz"
    ]

    if any(pattern in password.lower() for pattern in keyboard_patterns):
        findings.append("Common keyboard pattern detected.")

    # Detect repeated words or sequences
    if re.search(r"(.{2,})\1+", password):
        findings.append("Repeated sequence detected.")

    return findings
