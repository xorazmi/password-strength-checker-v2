from pathlib import Path

from checker.analyzer import PasswordAnalyzer


def test_entropy_increases_with_length() -> None:
    analyzer = PasswordAnalyzer()
    short_entropy = analyzer.calculate_entropy("Ab1!")
    long_entropy = analyzer.calculate_entropy("Ab1!Ab1!Ab1!")
    assert long_entropy > short_entropy


def test_common_password_penalty(tmp_path: Path) -> None:
    local_common = tmp_path / "common.txt"
    local_common.write_text("qwerty123\n", encoding="utf-8")
    analyzer = PasswordAnalyzer(common_passwords_file=local_common)
    weak = analyzer.analyze("qwerty123")
    assert weak.is_common_password is True
    assert weak.strength_label == "WEAK"


def test_strong_password_classification() -> None:
    analyzer = PasswordAnalyzer()
    report = analyzer.analyze("Z9!tR2@kLm4#vN8$")
    assert report.is_common_password is False
    assert report.has_pattern_risk is False
    assert report.strength_label in {"MEDIUM", "STRONG"}
    assert report.score >= 70
