"""Create the v99 ZIP archive with the version folder as the archive root."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


VERSION_FOLDER = "paper6_codex_v99_10image_checked_benchmark"


def make_zip(workspace_root: Path) -> Path:
    """Create the v99 archive and return its path."""
    workspace_root = workspace_root.resolve()
    folder = workspace_root / VERSION_FOLDER
    if not folder.exists():
        raise FileNotFoundError(f"Version folder not found: {folder}")
    archive = shutil.make_archive(
        str(workspace_root / VERSION_FOLDER),
        "zip",
        root_dir=workspace_root,
        base_dir=VERSION_FOLDER,
    )
    return Path(archive)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create the v99 ZIP archive.")
    parser.add_argument("--workspace-root", default=Path(__file__).resolve().parents[2], type=Path)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    print(make_zip(args.workspace_root))


if __name__ == "__main__":
    main()
