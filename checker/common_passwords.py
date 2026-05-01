"""
Common password list management.
"""

from __future__ import annotations

from pathlib import Path


DEFAULT_LIST_PATH = Path(__file__).resolve().parent.parent / "data" / "common_passwords.txt"
LARGE_FILE_THRESHOLD_BYTES = 10 * 1024 * 1024


class CommonPasswordStore:
    """
    Memory-safe common-password checker.

    Small lists are loaded into memory for fast O(1) lookups.
    Large lists are checked with streaming file scans to avoid RAM spikes.
    """

    def __init__(self, in_memory: set[str] | None = None, file_sources: list[Path] | None = None) -> None:
        self._in_memory = in_memory or set()
        self._file_sources = file_sources or []

    def contains(self, password: str) -> bool:
        normalized = password.lower().strip()
        if not normalized:
            return False

        if normalized in self._in_memory:
            return True

        for source in self._file_sources:
            if _scan_file_for_password(source, normalized):
                return True
        return False


def load_common_passwords(source: Path | None = None) -> CommonPasswordStore:
    if source is not None:
        return _build_store([source])

    # Preferred source: merged local list.
    if DEFAULT_LIST_PATH.exists():
        store = _build_store([DEFAULT_LIST_PATH])
        if store._in_memory or store._file_sources:
            return store

    # Fallback source: local chunk files in data/wordlists.
    wordlists_dir = DEFAULT_LIST_PATH.parent / "wordlists"
    if wordlists_dir.exists():
        files = sorted(wordlists_dir.glob("*.txt"))
        return _build_store(files)

    return CommonPasswordStore()


def _load_from_file(path: Path) -> set[str]:
    if not path.exists():
        return set()

    loaded: set[str] = set()
    with path.open("r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            value = line.strip().lower()
            if value and not value.startswith("#"):
                loaded.add(value)
    return loaded


def _scan_file_for_password(path: Path, candidate: str) -> bool:
    if not path.exists():
        return False
    with path.open("r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            value = line.strip().lower()
            if not value or value.startswith("#"):
                continue
            if value == candidate:
                return True
    return False


def _build_store(paths: list[Path]) -> CommonPasswordStore:
    in_memory: set[str] = set()
    file_sources: list[Path] = []

    for path in paths:
        if not path.exists():
            continue
        if path.stat().st_size >= LARGE_FILE_THRESHOLD_BYTES:
            file_sources.append(path)
        else:
            in_memory.update(_load_from_file(path))

    return CommonPasswordStore(in_memory=in_memory, file_sources=file_sources)
