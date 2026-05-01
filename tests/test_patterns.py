from checker.patterns import (
    detect_patterns,
    has_keyboard_sequence,
    has_repeated_characters,
    has_sequential_characters,
)


def test_repeated_characters_detection() -> None:
    assert has_repeated_characters("Hellooo123!") is True
    assert has_repeated_characters("Abc!29Xy") is False


def test_sequential_characters_detection() -> None:
    assert has_sequential_characters("Abcd!77") is True
    assert has_sequential_characters("9876XYZ") is True
    assert has_sequential_characters("A7#pQ2") is False


def test_keyboard_sequence_detection() -> None:
    assert has_keyboard_sequence("Qwerty!2026") is True
    assert has_keyboard_sequence("Secure-Plane-57!") is False


def test_detect_patterns_collects_findings() -> None:
    findings = detect_patterns("qwerty1112025")
    assert any("Keyboard sequence" in f for f in findings)
    assert any("Repeated character" in f for f in findings)
    assert any("Year-like pattern" in f for f in findings)
