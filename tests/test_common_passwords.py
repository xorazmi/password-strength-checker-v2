from pathlib import Path

from checker.common_passwords import load_common_passwords


def test_load_common_passwords_from_custom_file(tmp_path: Path) -> None:
    custom_file = tmp_path / "list.txt"
    custom_file.write_text("Admin\nPASSWORD\n# comment\n\n", encoding="utf-8")

    loaded = load_common_passwords(custom_file)
    assert loaded.contains("admin") is True
    assert loaded.contains("password") is True
    assert loaded.contains("# comment") is False
