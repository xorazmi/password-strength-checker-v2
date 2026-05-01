"""
Password Strength Checker - CLI entry point.
"""

from __future__ import annotations

import argparse
import getpass
from pathlib import Path

from checker.analyzer import PasswordAnalyzer


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="password-strength-checker",
        description="Professional password strength analysis utility.",
    )
    parser.add_argument(
        "-p",
        "--password",
        help="Password string to analyze. If omitted, secure prompt is used.",
    )
    parser.add_argument(
        "-f",
        "--common-passwords-file",
        type=Path,
        help="Optional custom common-password list file (one password per line).",
    )
    parser.add_argument(
        "--show-password",
        action="store_true",
        help="Print the analyzed password in output (default: hidden).",
    )
    return parser


def colorize(text: str, color: str) -> str:
    colors = {
        "red": "\033[91m",
        "yellow": "\033[93m",
        "green": "\033[92m",
        "blue": "\033[94m",
        "cyan": "\033[96m",
        "bold": "\033[1m",
        "reset": "\033[0m",
    }
    return f"{colors.get(color, '')}{text}{colors['reset']}"


def strength_color(label: str) -> str:
    if label == "WEAK":
        return "red"
    if label == "MEDIUM":
        return "yellow"
    return "green"


def print_banner() -> None:
    print(colorize("=" * 70, "cyan"))
    print(colorize("PASSWORD STRENGTH CHECKER - CYBERSECURITY UTILITY", "bold"))
    print(colorize("=" * 70, "cyan"))


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    password = args.password
    if password is None:
        password = getpass.getpass("Enter password to analyze: ")

    analyzer = PasswordAnalyzer(common_passwords_file=args.common_passwords_file)
    report = analyzer.analyze(password)

    print_banner()
    if args.show_password:
        print(f"Password: {password}")
    else:
        print("Password: [HIDDEN]")

    print(f"Length: {report.length}")
    print(f"Entropy: {report.entropy_bits:.2f} bits")
    print(
        "Strength: "
        + colorize(f"{report.strength_label} ({report.score}/100)", strength_color(report.strength_label))
    )
    print(f"Common Password Match: {'YES' if report.is_common_password else 'NO'}")
    print(f"Pattern Risk: {'YES' if report.has_pattern_risk else 'NO'}")

    if report.detected_patterns:
        print("\nDetected Patterns:")
        for pattern in report.detected_patterns:
            print(f" - {pattern}")

    if report.feedback:
        print(colorize("\nSecurity Recommendations:", "blue"))
        for tip in report.feedback:
            print(f" - {tip}")
    else:
        print(colorize("\nNo major weaknesses detected.", "green"))

    print(colorize("\nAnalysis complete.", "cyan"))


if __name__ == "__main__":
    main()
