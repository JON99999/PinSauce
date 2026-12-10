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


def _render_opt(options: dict[str, str]) -> str:
    lines = [f'{key} = "{value}"' for key, value in sorted(options.items())]
    return "\n".join(lines) + "\n"


def generate_pack(matrix_path: Path, out_dir: Path, include_diagnostics: bool = True) -> dict[str, int]:
    """Emit One saUCE v2 appdata RetroFE Pinball collection files, .rmp overrides, and .opt keymappers."""
    matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
    games = matrix.get("games", [])

    # Verified live runtime layout on One saUCE v2 USB (appdata v2.0b56+):
    collection_dir = out_dir / "appdata" / "retrofe" / "collections" / "Pinball"
    collections_menu_dir = out_dir / "appdata" / "retrofe" / "collections" / "1 COLLECTIONS" / "menu"
    config_root = out_dir / "appdata" / "retroarch" / "config"
    remaps_root = config_root / "remaps"
    collection_dir.mkdir(parents=True, exist_ok=True)
    collections_menu_dir.mkdir(parents=True, exist_ok=True)
    remaps_root.mkdir(parents=True, exist_ok=True)

    by_system: dict[str, list[str]] = defaultdict(list)
    rmp_count = 0
    opt_count = 0
    amiberry_notes: list[str] = []

    for game in games:
        system = game["system"]
        rom_basename = game["rom_basename"]
        if rom_basename not in by_system[system]:
            by_system[system].append(rom_basename)

        core_dir_name = game.get("core_remap_dir")
        if game["mapping_mechanism"] in ("retroarch_rmp", "standalone_or_rmp", "amiberry_or_rmp") and core_dir_name and game.get("rmp_overrides"):
            core_dir = remaps_root / core_dir_name
            core_dir.mkdir(parents=True, exist_ok=True)
            rmp_path = core_dir / f"{rom_basename}.rmp"
            rmp_path.write_text(_render_rmp(game["rmp_overrides"]), encoding="utf-8")
            rmp_count += 1
        if core_dir_name and game.get("core_options"):
            opt_dir = config_root / core_dir_name
            opt_dir.mkdir(parents=True, exist_ok=True)
            opt_path = opt_dir / f"{rom_basename}.opt"
            opt_path.write_text(_render_opt(game["core_options"]), encoding="utf-8")
            opt_count += 1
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
        (diag_dir / "AMIGA_WHDLOAD_NTSC_GUIDE.md").write_text(
            "# Amiga WHDLoad NTSC-First / PAL-Fallback Selection Guide\n\n"
            "1. **NTSC First:** Prefer official `NTSC` `.lha` builds whenever present (`PinballFantasies_v3.0_AGA_NTSC_2025.lha`, `PinballDreams_v1.7_NTSC.lha`).\n"
            "2. **Fast RAM over Chip:** Avoid `_Chip` variants unless debugging (`Fast RAM` improves AGA/CD32 speed).\n"
            "3. **Latest AGA / CD32:** Prefer `v3.0` over `v2.7` and `CD32` native joypad or 256-color `AGA` over OCS/ECS.\n"
            "4. **PAL Alternatives:** Keep `PinballFantasies_v3.0_CD32.lha`, `PinballDreams_v1.7_0377.lha`, `PinballIllusions_v2.2_CD32.lha` (and 4-table Vikings patch), and `SlamTilt.slave` (`v3.6` Fast-RAM, not `SlamTilt2MB.slave`).\n"
            "5. **Pending Puck Playtest (Amiga & DOS):** Tune aspect ratio, mouse-vs-joystick toggles, and multi-key combos during live puck testing.\n",
            encoding="utf-8",
        )
        (diag_dir / "GOLDEN_SMOKE_SUITE_12.md").write_text(
            "# PinSauce Golden 12-Game First-Test Smoke Suite\n\n"
            "1. **Pokemon Pinball - Ruby & Sapphire** (GBA `mGBA`): `L2=Left(6)`, `R2=A(8)`, `L1/R1=L(10)/R(11)`\n"
            "2. **Pinball Advance** (GBA `mGBA`): `L2=Left(6)`, `R2=B(0)`, `L1/R1=L(10)/R(11)`\n"
            "3. **Pinball Dreams** (SNES `Snes9x`): Boot Config 1 `L2=Left(6)`, `R2=A(8)`, `L1/R1=L(10)/R(11)`\n"
            "4. **Sonic Spinball** (Genesis `Genesis Plus GX`): `L2=Y(1)` (Gen A), `R2=B(0)` (Gen B)\n"
            "5. **Devil's Crush** (TG16 `Mednafen SuperGrafx`): `L2=Left(6)`, `R2=A(8)`, `L1/R1=B(0)`\n"
            "6. **High Speed** (NES `FCEUmm`): `L2=Left(6)`, `R2=A(8)`, `L1=B(0)`, `R1=Select(2)`\n"
            "7. **Video Pinball** (Atari 2600 `Stella`): `L2=Left(6)`, `R2=Right(7)`, `L1/R1=B(0)`\n"
            "8. **Super Pinball Action (`spbactn`) / Grand Cross (`gcpinbal`)** (MAME `MAME 2003-Plus`): 4-button `L2/R2` + `L1/R1`\n"
            "9. **Bomb Bee (`bombbee`) / Cutie Q (`cutieq`)** (MAME `MAME 2003-Plus`): Trackball `P1_DIAL` + `L2/R2` `Left(6)/Right(7)`\n"
            "10. **PinballFantasies_v3.0_AGA_NTSC_2025.lha** (+ `CD32` PAL alt, `PUAE 2021`): `.opt` keyboard vs native CD32\n"
            "11. **David's Midnight Magic** (C64 `VICE x64`): `.opt` `LCtrl/RShift` + Black-Knight `Z`/`Slash` on `L1/R1`\n"
            "12. **Hyper 3D Pinball / Extreme Pinball** (PS1) + **Epic Pinball** (DOS): 4-button PS1 + DOSBox-Pure `.rmp`\n",
            encoding="utf-8",
        )

    return {"rmp_files": rmp_count, "opt_files": opt_count, "sub_files": sub_count, "systems": len(by_system)}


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

    opt_root = pack_dir / "appdata" / "retroarch" / "config"
    opt_re = re.compile(r'^([a-z0-9_]+)\s*=\s*"([^"]*)"$')
    if opt_root.exists():
        for opt_path in opt_root.rglob("*.opt"):
            for idx, raw_line in enumerate(opt_path.read_text(encoding="utf-8").splitlines(), start=1):
                line = raw_line.strip()
                if not line:
                    continue
                if not opt_re.match(line):
                    errors.append(f"Invalid .opt syntax in {opt_path.name}:{idx}: {line}")

    return errors
