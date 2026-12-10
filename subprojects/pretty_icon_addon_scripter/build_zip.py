"""Package non-destructive PinSauce_Pretty_Icon_AddOn_v1.0.zip from a built Launch One saUCE.uce."""

from __future__ import annotations

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def build_zip(uce_path: Path, readme_path: Path, out_zip: Path) -> None:
    """Write drop-in OneSauce/Launch One saUCE.uce + README into out_zip."""
    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(out_zip, "w", compression=ZIP_DEFLATED) as zf:
        zf.write(uce_path, arcname="OneSauce/Launch One saUCE.uce")
        zf.write(readme_path, arcname="README_PRETTY_ICON_ADDON.txt")


def main() -> int:
    parser = argparse.ArgumentParser(description="Package PinSauce Pretty Icon AddOn drop-in zip.")
    root = Path(__file__).resolve().parents[2]
    parser.add_argument("--uce", type=Path, required=True, help="Path to built Launch One saUCE.uce")
    parser.add_argument(
        "--out",
        type=Path,
        default=root / "out" / "PinSauce_Pretty_Icon_AddOn_v1.0.zip",
        help="Output .zip path",
    )
    args = parser.parse_args()
    readme = Path(__file__).resolve().parent / "README.md"
    build_zip(args.uce, readme, args.out)
    print(f"Created {args.out} ({args.out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
