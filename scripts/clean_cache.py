"""Remove cache and transient files from the v96 package."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


DIR_NAMES = {"__pycache__", ".pytest_cache", ".ipynb_checkpoints"}
FILE_NAMES = {".DS_Store", "Thumbs.db"}
FILE_SUFFIXES = {".pyc"}


def clean_cache(root: Path) -> list[Path]:
    """Remove known transient files and return removed paths."""
    root = root.resolve()
    removed: list[Path] = []
    for path in sorted(root.rglob("*"), key=lambda item: len(item.parts), reverse=True):
        if path.is_dir() and path.name in DIR_NAMES:
            shutil.rmtree(path)
            removed.append(path)
        elif path.is_file() and (path.name in FILE_NAMES or path.suffix in FILE_SUFFIXES):
            path.unlink()
            removed.append(path)
    return removed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Remove v96 cache/transient files.")
    parser.add_argument("--root", default=Path(__file__).resolve().parents[1], type=Path)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    removed = clean_cache(args.root)
    if removed:
        for path in removed:
            print(path)
    else:
        print("NO_TRANSIENT_FILES_FOUND")


if __name__ == "__main__":
    main()
