"""Deterministic One saUCE v2 Pinball pack and RetroArch .rmp generator."""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

from pinsauce.profiles import RETROPAD_INDEX


VALID_RETROPAD_VALUES = set(RETROPAD_INDEX.values()) | {-1}


def _render_rmp(overrides: dict[str, int]) -> str:
    lines = [f'{key} = "{value}"' for key, value in sorted(overrides.items())]
    return "\n".join(lines) + "\n"


def generate_pack(matrix_path: Path, out_dir: Path, include_diagnostics: bool = True) -> dict[str, int]:
    """Emit One saUCE v2 appdata RetroFE Pinball collection files and per-game .rmp overrides."""
    matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
    games = matrix.get("games", [])

    # Verified live runtime layout on One saUCE v2 USB (appdata v2.0b56+):
    collection_dir = out_dir / "appdata" / "retrofe" / "collections" / "Pinball"
    collections_menu_dir = out_dir / "appdata" / "retrofe" / "collections" / "1 COLLECTIONS" / "menu"
    remaps_root = out_dir / "appdata" / "retroarch" / "config" / "remaps"
    collection_dir.mkdir(parents=True, exist_ok=True)
    collections_menu_dir.mkdir(parents=True, exist_ok=True)
    remaps_root.mkdir(parents=True, exist_ok=True)

    by_system: dict[str, list[str]] = defaultdict(list)
    rmp_count = 0
    amiberry_notes: list[str] = []

    for game in games:
        system = game["system"]
        rom_basename = game["rom_basename"]
        if rom_basename not in by_system[system]:
            by_system[system].append(rom_basename)

        if game["mapping_mechanism"] in ("retroarch_rmp", "standalone_or_rmp") and game.get("core_remap_dir") and game.get("rmp_overrides"):
            core_dir = remaps_root / game["core_remap_dir"]
            core_dir.mkdir(parents=True, exist_ok=True)
            rmp_path = core_dir / f"{rom_basename}.rmp"
            rmp_path.write_text(_render_rmp(game["rmp_overrides"]), encoding="utf-8")
            rmp_count += 1
        if game["mapping_mechanism"] == "amiberry_or_rmp":
            amiberry_notes.append(f"- `{system}`: `{rom_basename}` (uses `PUAE 2021` or standalone `amiberry`)")

    # RetroFE subset (.sub) files per source collection (matches onesauce_companion collections.py)
    sub_count = 0
    all_items: list[str] = []
    for system_name in sorted(by_system.keys()):
        stems = sorted(by_system[system_name])
        sub_path = collection_dir / f"{system_name}.sub"
        sub_path.write_text("\n".join(stems) + "\n", encoding="utf-8")
        sub_count += 1
        all_items.extend(stems)

    # Zero-byte menu marker matching 1 COLLECTIONS/menu/Trackball.txt, Spinner.txt, etc.
    (collections_menu_dir / "Pinball.txt").write_text("", encoding="utf-8")

    (collection_dir / "include.txt").write_text("\n".join(sorted(set(all_items))) + "\n", encoding="utf-8")
    (collection_dir / "settings.conf").write_text(
        "\n".join([
            "# PinSauce virtual Pinball collection (drop-in One saUCE v2)",
            "list.includeMissingItems = false",
            "list.extensions = zip,7z,nes,fds,sfc,smc,gb,gbc,gba,gen,md,sms,gg,sg,pce,a26,a52,a78,atr,lnx,d64,d81,crt,dsk,cpr,col,int,bin,rom,d88,fdd,dim,chd,lha,min,vb,jag,j64",
            "list.menuSort = yes",
            "",
        ]),
        encoding="utf-8",
    )
    (collection_dir / "info.conf").write_text(
        "\n".join([
            "title = Pinball",
            "lb_manufacturer = PinSauce (#G-24)",
            "lb_type = Pinball Collection",
            "lb_description = Cross-system Pinball collection with per-game side-flipper .rmp mappings for Legends Gamer Pro.",
            "",
        ]),
        encoding="utf-8",
    )
    (collection_dir / "menu.txt").write_text("", encoding="utf-8")

    if amiberry_notes:
        (collection_dir / "AMIBERRY_PINBALL_NOTES.md").write_text(
            "# Amiga / PUAE 2021 / Amiberry Pinball Notes\n\n"
            "Stock `K:\\` lists `lr-puae2021, lr-uae4arm, amiberry` in `Commodore Amiga\\settings.conf`,\n"
            "and `one_saucier v0.6.2` configures Amiberry settings too. If you switch to standalone\n"
            "`amiberry`, deploy matching `.uae` controller binds alongside PUAE `.rmp` files:\n\n"
            + "\n".join(amiberry_notes)
            + "\n",
            encoding="utf-8",
        )

    if include_diagnostics:
        diag_dir = collection_dir / "diagnostics"
        diag_dir.mkdir(parents=True, exist_ok=True)
        (diag_dir / "SDL_CONTROLLER_MAPPER_README.md").write_text(
            "# Gamer Pro Side-Button Diagnostic\n\n"
            "Download `sdl_controller_mapper.uce` from `https://github.com/wn2000/alu_cores/releases/tag/sdl_controller_mapper` "
            "and run it via BYOG -> AddOn on the stock Legends Gamer Pro puck to record exact `evdev` / `sdl2` button indices for:\n"
            "- Left Flipper, Right Flipper, Left Nudge, Right Nudge, Plunger, Start, Rewind, Menu.\n"
            "- Verify whether physical button index `5` conflicts with `input_enable_hotkey_btn = \"5\"` in `retroarch.cfg`.\n",
            encoding="utf-8",
        )

    return {"rmp_files": rmp_count, "sub_files": sub_count, "systems": len(by_system)}


def validate_generated_pack(pack_dir: Path) -> list[str]:
    """Validate generated pack structure, zero global .cfg mutations, and valid .rmp values."""
    errors: list[str] = []
    collection_dir = pack_dir / "appdata" / "retrofe" / "collections" / "Pinball"
    menu_marker = pack_dir / "appdata" / "retrofe" / "collections" / "1 COLLECTIONS" / "menu" / "Pinball.txt"
    remaps_root = pack_dir / "appdata" / "retroarch" / "config" / "remaps"

    for required in ("settings.conf", "info.conf", "include.txt", "menu.txt"):
        if not (collection_dir / required).exists():
            errors.append(f"Missing required collection file: {required}")

    if not menu_marker.exists():
        errors.append("Missing 1 COLLECTIONS/menu/Pinball.txt menu registration marker.")

    # Hard invariant: never emit or mutate global retroarch.cfg or core-level <Core>.cfg
    for cfg_path in pack_dir.rglob("*.cfg"):
        errors.append(f"Disallowed .cfg mutation detected: {cfg_path.relative_to(pack_dir)}")

    sub_files = list(collection_dir.glob("*.sub"))
    if not sub_files:
        errors.append("No .sub subset collection files generated.")
    for sub_path in sub_files:
        lines = [ln.strip() for ln in sub_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
        if not lines:
            errors.append(f"Empty .sub file: {sub_path.name}")

    rmp_files = list(remaps_root.rglob("*.rmp")) if remaps_root.exists() else []
    if not rmp_files:
        errors.append("No .rmp remap files generated.")

    kv_re = re.compile(r'^([a-z0-9_]+)\s*=\s*"(-?\d+)"$')
    for rmp_path in rmp_files:
        for idx, raw_line in enumerate(rmp_path.read_text(encoding="utf-8").splitlines(), start=1):
            line = raw_line.strip()
            if not line:
                continue
            match = kv_re.match(line)
            if not match:
                errors.append(f"Invalid .rmp syntax in {rmp_path.name}:{idx}: {line}")
                continue
            key, val_str = match.groups()
            val = int(val_str)
            if key.startswith("input_player1_btn_") and val not in VALID_RETROPAD_VALUES:
                errors.append(f"Out-of-range RetroPad index in {rmp_path.name}:{idx}: {val}")

    return errors
