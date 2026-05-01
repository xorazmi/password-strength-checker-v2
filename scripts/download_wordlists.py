"""
Download and build common password datasets from configured URLs.
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
SOURCES_FILE = DATA_DIR / "sources.txt"
WORDLISTS_DIR = DATA_DIR / "wordlists"
MERGED_OUTPUT = DATA_DIR / "common_passwords.txt"


def read_sources(path: Path) -> list[str]:
    if not path.exists():
        raise FileNotFoundError(f"Sources file not found: {path}")
    urls: list[str] = []
    with path.open("r", encoding="utf-8") as file:
        for line in file:
            value = line.strip()
            if value and not value.startswith("#"):
                urls.append(value)
    return urls


def file_name_from_url(url: str) -> str:
    return url.rsplit("/", maxsplit=1)[-1]


def download_url(url: str, target_dir: Path, timeout: int) -> Path:
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / file_name_from_url(url)

    with urlopen(url, timeout=timeout) as response:
        payload = response.read()

    target_path.write_bytes(payload)
    digest = hashlib.sha256(payload).hexdigest()[:12]
    print(f"[+] Downloaded: {target_path.name} ({len(payload):,} bytes, sha256:{digest})")
    return target_path


def merge_lists(inputs: list[Path], output_file: Path) -> int:
    seen: set[str] = set()
    for path in inputs:
        with path.open("r", encoding="utf-8", errors="ignore") as file:
            for line in file:
                value = line.strip().lower()
                if value and not value.startswith("#"):
                    seen.add(value)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", encoding="utf-8") as out:
        out.write("# Auto-generated from sources.txt\n")
        for password in sorted(seen):
            out.write(password + "\n")

    return len(seen)


def main() -> None:
    parser = argparse.ArgumentParser(description="Download and merge common password lists.")
    parser.add_argument("--timeout", type=int, default=120, help="HTTP timeout seconds.")
    parser.add_argument(
        "--skip-merge",
        action="store_true",
        help="Only download list chunks, do not regenerate merged output.",
    )
    args = parser.parse_args()

    urls = read_sources(SOURCES_FILE)
    downloaded = [download_url(url, WORDLISTS_DIR, args.timeout) for url in urls]

    if not args.skip_merge:
        count = merge_lists(downloaded, MERGED_OUTPUT)
        print(f"[+] Merged output: {MERGED_OUTPUT} ({count:,} unique passwords)")


if __name__ == "__main__":
    main()
