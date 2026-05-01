"""
Pattern detection for weak-password indicators.
"""

from __future__ import annotations

import re
import string


KEYBOARD_SEQUENCES = [
    "qwertyuiop",
    "asdfghjkl",
    "zxcvbnm",
    "1234567890",
]


def has_repeated_characters(password: str, threshold: int = 3) -> bool:
    for char in set(password):
        if char * threshold in password:
            return True
    return False


def has_sequential_characters(password: str, min_len: int = 4) -> bool:
    lowered = password.lower()
    alphabet = string.ascii_lowercase
    digits = string.digits

    for i in range(len(alphabet) - min_len + 1):
        segment = alphabet[i : i + min_len]
        if segment in lowered or segment[::-1] in lowered:
            return True

    for i in range(len(digits) - min_len + 1):
        segment = digits[i : i + min_len]
        if segment in lowered or segment[::-1] in lowered:
            return True
    return False


def has_keyboard_sequence(password: str, min_len: int = 4) -> bool:
    lowered = password.lower()
    for seq in KEYBOARD_SEQUENCES:
        for i in range(len(seq) - min_len + 1):
            segment = seq[i : i + min_len]
            if segment in lowered or segment[::-1] in lowered:
                return True
    return False


def has_year_pattern(password: str) -> bool:
    return bool(re.search(r"(19|20)\d{2}", password))


def detect_patterns(password: str) -> list[str]:
    findings: list[str] = []

    if has_repeated_characters(password):
        findings.append("Repeated character pattern detected (e.g. 'aaa').")
    if has_sequential_characters(password):
        findings.append("Sequential pattern detected (alphabetic or numeric run).")
    if has_keyboard_sequence(password):
        findings.append("Keyboard sequence detected (e.g. 'qwerty', 'asdf').")
    if has_year_pattern(password):
        findings.append("Year-like pattern detected (predictable date fragment).")

    return findings
