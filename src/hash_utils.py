"""Artifact hashing helpers for present and missing images."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any


def sha256_bytes(data: bytes) -> str:
    """Return a SHA-256 hex digest for bytes."""
    return hashlib.sha256(data).hexdigest()


def hash_file(path: Path) -> str:
    """Return a SHA-256 hex digest for a file."""
    return sha256_bytes(path.read_bytes())


def placeholder_hash(run_id: Any, spec_id: Any, method_group: Any, seed: Any) -> str:
    """Return a deterministic placeholder hash when an image file is absent."""
    payload = f"{run_id}|{spec_id}|{method_group}|{seed}".encode("utf-8")
    return sha256_bytes(payload)


def resolve_image_path(image_path: Any, project_root: Path) -> Path:
    """Resolve an image path relative to the benchmark project root."""
    path = Path(str(image_path))
    if path.is_absolute():
        return path
    return project_root / path


def compute_artifact_record(row: dict[str, Any], project_root: Path) -> dict[str, Any]:
    """Return hash and simple image metadata without decoding image contents."""
    image_path = resolve_image_path(row.get("image_path", ""), project_root)
    if image_path.exists() and image_path.is_file():
        return {
            "artifact_hash": hash_file(image_path),
            "image_found": True,
            "image_file_size_bytes": int(image_path.stat().st_size),
            "image_extension": image_path.suffix.lower(),
        }
    return {
        "artifact_hash": placeholder_hash(
            row.get("run_id", ""),
            row.get("spec_id", ""),
            row.get("method_group", ""),
            row.get("seed", ""),
        ),
        "image_found": False,
        "image_file_size_bytes": 0,
        "image_extension": "",
    }


def compute_artifact_hash(row: dict[str, Any], project_root: Path) -> tuple[str, bool]:
    """Backward-compatible helper returning only hash and found flag."""
    record = compute_artifact_record(row, project_root)
    return str(record["artifact_hash"]), bool(record["image_found"])
