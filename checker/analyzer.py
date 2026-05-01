"""
Core password analysis logic.
"""

from __future__ import annotations

import math
import string
from pathlib import Path

from checker.common_passwords import load_common_passwords
from checker.models import PasswordReport
from checker.patterns import detect_patterns


class PasswordAnalyzer:
    """
    Security-focused password analyzer with entropy and pattern checks.
    """

    def __init__(self, common_passwords_file: Path | None = None) -> None:
        self.common_passwords = load_common_passwords(common_passwords_file)

    @staticmethod
    def _character_space(password: str) -> int:
        space = 0
        if any(char.islower() for char in password):
            space += 26
        if any(char.isupper() for char in password):
            space += 26
        if any(char.isdigit() for char in password):
            space += 10
        if any(char in string.punctuation for char in password):
            space += len(string.punctuation)
        if any(char.isspace() for char in password):
            space += 1
        return max(space, 1)

    def calculate_entropy(self, password: str) -> float:
        """
        Entropy approximation:
        H = log2(R^L) = L * log2(R)
        R: estimated character set size, L: length.
        """
        if not password:
            return 0.0
        char_space = self._character_space(password)
        return len(password) * math.log2(char_space)

    def _base_score(self, password: str, entropy: float) -> int:
        score = 0
        length = len(password)

        # Length contributes strongly because brute-force cost scales exponentially.
        if length >= 8:
            score += 15
        if length >= 12:
            score += 15
        if length >= 16:
            score += 10

        if any(char.islower() for char in password):
            score += 8
        if any(char.isupper() for char in password):
            score += 8
        if any(char.isdigit() for char in password):
            score += 8
        if any(char in string.punctuation for char in password):
            score += 12

        if entropy >= 40:
            score += 8
        if entropy >= 60:
            score += 8
        if entropy >= 80:
            score += 8

        return min(score, 100)

    @staticmethod
    def _strength_label(score: int) -> str:
        if score < 45:
            return "WEAK"
        if score < 75:
            return "MEDIUM"
        return "STRONG"

    def _feedback(
        self,
        password: str,
        is_common: bool,
        patterns: list[str],
        entropy: float,
    ) -> list[str]:
        tips: list[str] = []

        if len(password) < 12:
            tips.append("Use at least 12 characters to improve brute-force resistance.")
        if not any(char.islower() for char in password):
            tips.append("Add lowercase letters.")
        if not any(char.isupper() for char in password):
            tips.append("Add uppercase letters.")
        if not any(char.isdigit() for char in password):
            tips.append("Add numbers.")
        if not any(char in string.punctuation for char in password):
            tips.append("Add special symbols (e.g. !, @, #, %).")
        if is_common:
            tips.append("Password appears in common-password lists. Replace it immediately.")
        if patterns:
            tips.append("Avoid predictable sequences and repeated patterns.")
        if entropy < 60:
            tips.append("Increase randomness; consider a multi-word passphrase with symbols.")

        return tips

    def analyze(self, password: str) -> PasswordReport:
        normalized = password.lower()
        is_common = self.common_passwords.contains(normalized)

        entropy = self.calculate_entropy(password)
        patterns = detect_patterns(password)

        score = self._base_score(password, entropy)
        if is_common:
            score -= 35
        if patterns:
            score -= min(len(patterns) * 8, 24)

        score = max(0, min(score, 100))
        label = self._strength_label(score)
        feedback = self._feedback(password, is_common, patterns, entropy)

        return PasswordReport(
            password=password,
            length=len(password),
            entropy_bits=entropy,
            score=score,
            strength_label=label,
            is_common_password=is_common,
            has_pattern_risk=bool(patterns),
            detected_patterns=patterns,
            feedback=feedback,
        )
