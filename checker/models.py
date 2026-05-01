"""
Data models for password analysis results.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class PasswordReport:
    password: str
    length: int
    entropy_bits: float
    score: int
    strength_label: str
    is_common_password: bool
    has_pattern_risk: bool
    detected_patterns: list[str] = field(default_factory=list)
    feedback: list[str] = field(default_factory=list)
