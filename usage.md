# Usage Guide

## Requirements

- Python 3.10+ recommended
- `pytest` for running tests

## Run Basic Analysis

```bash
python app.py
```

The tool securely prompts for password input (characters hidden).

## Run Desktop GUI

```bash
python gui_app.py
```

The GUI includes:
- password input (with show/hide toggle)
- strength score and entropy panel
- pattern findings
- security recommendations
- optional custom common-password list picker

## Build Windows EXE

```bash
build_exe.bat
```

After build, run:

```text
dist\PasswordStrengthCheckerGUI.exe
```

## Analyze a Password Directly

```bash
python app.py --password "MySecurePass!2026"
```

## Show Password in Output

Use only in safe environments (never on shared terminals):

```bash
python app.py --password "MySecurePass!2026" --show-password
```

## Use Custom Common-Password List

Provide a newline-separated wordlist file:

```bash
python app.py --password "Example123!" --common-passwords-file .\wordlists\top100k.txt
```

## Build Dataset From Upstream Sources

This project supports downloading RockYou 2025 chunk files from `data/sources.txt` and merging them into `data/common_passwords.txt`:

```bash
python scripts/download_wordlists.py
```

If you only want to download chunks without rebuilding the merged output:

```bash
python scripts/download_wordlists.py --skip-merge
```

## Run Tests

```bash
python -m pytest -q
```

## Example Output

```text
======================================================================
PASSWORD STRENGTH CHECKER - CYBERSECURITY UTILITY
======================================================================
Password: [HIDDEN]
Length: 14
Entropy: 86.77 bits
Strength: STRONG (84/100)
Common Password Match: NO
Pattern Risk: NO

No major weaknesses detected.

Analysis complete.
```

## Operational Notes

- Prefer passphrases with mixed character classes.
- Avoid reusing passwords across services.
- Integrate this utility into pre-deployment security checks for demo and portfolio workflows.
