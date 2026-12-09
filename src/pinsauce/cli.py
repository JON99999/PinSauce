"""Command-line interface for PinSauce."""

from __future__ import annotations

import argparse
from pathlib import Path

from pinsauce.catalog import build_master_catalog, write_catalog_outputs
from pinsauce.generator import generate_pack, validate_generated_pack
from pinsauce.matrix import build_pinsauce_matrix, write_matrix
from pinsauce.mirror import mirror_to_drive


DEFAULT_MIRROR_DIR = Path(r"I:\My Drive\PinSauce")


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def run_build_catalog(root: Path) -> tuple[int, int]:
    """Build catalog CSV/JSON/Markdown, docs/data JSONs, and pinsauce_matrix.json."""
    data_dir = root / "data"
    docs_data_dir = root / "docs" / "data"
    snapshot_path = data_dir / "upstream_snapshots.json"
    entries, system_rows = build_master_catalog(snapshot_path)
    write_catalog_outputs(entries, system_rows, data_dir, root / "CATALOG.md", docs_data_dir=docs_data_dir)
    matrix = build_pinsauce_matrix(entries)
    write_matrix(matrix, data_dir / "pinsauce_matrix.json")
    return len(entries), matrix["total_games"]


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    parser = argparse.ArgumentParser(prog="pinsauce")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("build-catalog", help="Build master CSV/JSON/MD catalog and pinsauce_matrix.json.")

    gen_p = sub.add_parser("generate", help="Generate One saUCE v2 Pinball pack and .rmp files.")
    gen_p.add_argument("--out", type=Path, default=_repo_root() / "out" / "PinSauce_Pack")

    val_p = sub.add_parser("validate", help="Validate generated pack directory.")
    val_p.add_argument("--pack", type=Path, default=_repo_root() / "out" / "PinSauce_Pack")

    mir_p = sub.add_parser("mirror-drive", help="Mirror non-git workspace to Google Drive.")
    mir_p.add_argument("--dest", type=Path, default=DEFAULT_MIRROR_DIR)

    all_p = sub.add_parser("all", help="Build catalog, generate pack, validate, and mirror to Drive.")
    all_p.add_argument("--out", type=Path, default=_repo_root() / "out" / "PinSauce_Pack")
    all_p.add_argument("--dest", type=Path, default=DEFAULT_MIRROR_DIR)

    args = parser.parse_args(argv)
    root = _repo_root()

    if args.command == "build-catalog":
        total, matrix_total = run_build_catalog(root)
        print(f"Catalog built: {total} total entries, {matrix_total} matrix entries.")
        return 0

    if args.command == "generate":
        stats = generate_pack(root / "data" / "pinsauce_matrix.json", args.out)
        print(f"Generated pack at {args.out}: {stats}")
        return 0

    if args.command == "validate":
        errors = validate_generated_pack(args.pack)
        if errors:
            for err in errors:
                print(f"ERROR: {err}")
            return 1
        print(f"Validation passed: {args.pack}")
        return 0

    if args.command == "mirror-drive":
        stats = mirror_to_drive(root, args.dest)
        print(f"Mirrored to {args.dest}: {stats}")
        return 0

    if args.command == "all":
        total, matrix_total = run_build_catalog(root)
        stats = generate_pack(root / "data" / "pinsauce_matrix.json", args.out)
        errors = validate_generated_pack(args.out)
        if errors:
            for err in errors:
                print(f"ERROR: {err}")
            return 1
        mir_stats = mirror_to_drive(root, args.dest)
        print(f"Catalog={total}, Matrix={matrix_total}, Pack={stats}, Mirror={mir_stats}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
