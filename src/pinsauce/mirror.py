"""Mirror local PinSauce workspace (excluding .git and build caches) to Google Drive."""

from __future__ import annotations

import shutil
from pathlib import Path

EXCLUDED_DIRS = {".git", "__pycache__", ".pytest_cache", ".venv", "dist", "build", "out"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo"}


def _should_skip(rel_parts: tuple[str, ...], name: str) -> bool:
    if any(part in EXCLUDED_DIRS or part.endswith(".egg-info") for part in rel_parts):
        return True
    if any(name.endswith(sfx) for sfx in EXCLUDED_SUFFIXES):
        return True
    return False


def mirror_to_drive(source_root: Path, mirror_root: Path) -> dict[str, int]:
    """Copy workspace files cleanly to Google Drive without any .git metadata."""
    mirror_root.mkdir(parents=True, exist_ok=True)
    copied = 0
    removed = 0

    desired_rel_paths: set[Path] = set()
    for path in sorted(source_root.rglob("*")):
        rel = path.relative_to(source_root)
        if _should_skip(rel.parts, path.name):
            continue
        if path.is_dir():
            (mirror_root / rel).mkdir(parents=True, exist_ok=True)
            continue
        desired_rel_paths.add(rel)
        dest = mirror_root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest)
        copied += 1

    # Remove stale files in mirror that no longer exist in source_root (and never keep .git)
    for existing in sorted(mirror_root.rglob("*"), reverse=True):
        rel = existing.relative_to(mirror_root)
        if existing.is_file() and rel not in desired_rel_paths:
            existing.unlink()
            removed += 1
        elif existing.is_dir():
            if rel.parts and rel.parts[0] in EXCLUDED_DIRS:
                shutil.rmtree(existing, ignore_errors=True)
            elif not any(existing.iterdir()):
                existing.rmdir()

    return {"copied": copied, "removed": removed}
