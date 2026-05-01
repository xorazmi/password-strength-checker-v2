# Password Strength Checker

A production-style cybersecurity utility written in Python to evaluate password strength using practical defensive checks.

## Project Highlights

- Strength classification: `WEAK`, `MEDIUM`, `STRONG`
- Entropy estimation in bits
- Common-password detection (dictionary attack prevention) with upstream dataset support
- Pattern analysis:
  - Sequential characters (`12345`, `abcdef`)
  - Keyboard walks (`qwerty`, `asdf`)
  - Repeated characters (`aaa`, `111`)
  - Year-like patterns (`1999`, `2024`)
- Actionable feedback for hardening weak passwords
- Optional custom password list input via CLI
- Professional terminal output with visual cues

## Project Structure

```text
password-strength-checker/
├── app.py
├── checker/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── common_passwords.py
│   ├── models.py
│   └── patterns.py
├── data/
│   └── common_passwords.txt
├── README.md
├── usage.md
└── theory.md
```

## Quick Start

```bash
python app.py
```

Full usage and examples are documented in `usage.md`.

## Dataset Source

Default common-password data can be generated from upstream RockYou 2025 chunks listed in `data/sources.txt`.

```bash
python scripts/download_wordlists.py
```

## Security Positioning

This tool is designed as a defensive assessment utility for:

- Security awareness training
- Password policy validation
- Developer-side security checks in internal workflows

It is not a replacement for enterprise password managers, breach-monitoring services, or adaptive authentication controls.
