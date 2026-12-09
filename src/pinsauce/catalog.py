"""Master cross-system pinball catalog builder (manifest + non-manifest potential titles)."""

from __future__ import annotations

import csv
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from pinsauce.profiles import SYSTEM_RULES


@dataclass(frozen=True)
class CatalogEntry:
    """Single pinball game or native pinball engine entry in the master database."""

    game_id: str
    title: str
    system: str
    rcade_system_id: str
    in_onesauce_manifest: str  # "yes" | "no" | "unindexed_pack"
    onesauce_rom_path: str
    onesauce_supported: str  # "yes" | "no"
    legends_unchained_supported: str  # "yes" | "no"
    preferred_core_or_engine: str
    mapping_mechanism: str
    native_left_flipper: str
    native_right_flipper: str
    native_plunger: str
    mapping_status: str  # "planned" | "generated" | "standalone_config" | "native_sdl2"
    mapping_test_status: str  # "untested" | "pass" | "fail"
    compatibility_test_status: str  # "untested" | "playable" | "slow" | "incompatible"
    notes: str


@dataclass(frozen=True)
class PotentialTitleSpec:
    """Definition of a non-manifest or native pinball title across One saUCE / LU."""

    title: str
    system: str
    rcade_system_id: str
    in_onesauce_manifest: str
    onesauce_supported: str
    legends_unchained_supported: str
    preferred_core_or_engine: str
    mapping_mechanism: str
    native_left_flipper: str
    native_right_flipper: str
    native_plunger: str
    compatibility_test_status: str
    notes: str


# Non-manifest / potential pinball ROMs and native Linux pinball apps across One saUCE v2 & Legends Unchained.
NON_MANIFEST_POTENTIAL_TITLES: tuple[PotentialTitleSpec, ...] = (
    # Microsoft MS-DOS (pack exists in One saUCE v2 & R-Cade, but 0 pinball titles in default manifest)
    PotentialTitleSpec("Epic Pinball", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Space", "untested", "Classic DOS 60 FPS pinball; absent from default One saUCE MS-DOS pack."),
    PotentialTitleSpec("Silverball", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Space", "untested", "Epic Pinball engine sibling; absent from default One saUCE MS-DOS pack."),
    PotentialTitleSpec("Pro Pinball: The Web", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Enter", "untested", "High-realism DOS pinball; check RK3328 CPU ceiling in DOSBox."),
    PotentialTitleSpec("Pro Pinball: Timeshock!", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Enter", "untested", "High-realism DOS pinball; PS1 port may run faster on RK3328."),
    PotentialTitleSpec("Pro Pinball: Big Race USA", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Enter", "untested", "High-realism DOS pinball; PS1 port may run faster on RK3328."),
    PotentialTitleSpec("Pro Pinball: Fantastic Journey", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Enter", "untested", "High-realism DOS pinball; PS1 port may run faster on RK3328."),
    PotentialTitleSpec("Pinball Dreams (DOS)", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Down", "untested", "DOS port of Digital Illusions classic; absent from default MS-DOS pack."),
    PotentialTitleSpec("Pinball Fantasies (DOS)", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Down", "untested", "DOS port of Digital Illusions classic; absent from default MS-DOS pack."),
    PotentialTitleSpec("Pinball Illusions (DOS)", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Down", "untested", "DOS port; absent from default MS-DOS pack."),
    PotentialTitleSpec("Pinball Mania (DOS)", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Down", "untested", "DOS port; absent from default MS-DOS pack."),
    PotentialTitleSpec("Psycho Pinball (DOS)", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Down", "untested", "Codemasters DOS pinball; Genesis version is in manifest."),
    PotentialTitleSpec("3-D Ultra Pinball", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-Pure / DOSBox-X", "dosbox_or_rmp", "LShift", "RShift", "Space", "untested", "Sierra DOS/Win pinball."),
    # Commodore Amiga (non-manifest highlight)
    PotentialTitleSpec("Slam Tilt (Amiga AGA)", "Commodore Amiga", "amiga1200", "no", "yes", "yes", "Amiberry / PUAE", "amiberry_or_rmp", "l", "r", "down", "untested", "Premier AGA pinball; absent from One saUCE manifest."),
    # MAME / FBNeo non-manifest classics
    PotentialTitleSpec("Time Scanner (Arcade)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus / FBNeo", "retroarch_rmp", "b", "a", "y", "untested", "Sega System 16B arcade pinball (timescan.zip); absent from One saUCE manifest."),
    PotentialTitleSpec("Video Pinball (Arcade)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus", "retroarch_rmp", "b", "a", "y", "untested", "Atari 1979 arcade pinball (videopin.zip); absent from One saUCE manifest."),
    PotentialTitleSpec("Hyperball (Arcade)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus", "retroarch_rmp", "b", "a", "y", "untested", "Williams 1981 arcade shooter-pinball (hyperbal.zip); absent from One saUCE manifest."),
    PotentialTitleSpec("Panic Road (Arcade)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus", "retroarch_rmp", "b", "a", "y", "untested", "Seibu Kaihatsu 1986 arcade pinball (panicroa.zip); absent from One saUCE manifest."),
    # Console non-manifest classics
    PotentialTitleSpec("Time Cruise", "NEC TurboGrafx-16", "tg16", "no", "yes", "yes", "Beetle PCE Fast", "retroarch_rmp", "left", "a", "down", "untested", "Face/Telenet TG16 pinball; absent from One saUCE TG16 manifest."),
    PotentialTitleSpec("Jaki Crush", "Super Nintendo Entertainment System", "snes", "no", "yes", "yes", "Snes9x", "retroarch_rmp", "l", "r", "down", "untested", "Compile Super Famicom follow-up to Devil's Crush; absent from manifest."),
    # Sony PlayStation (unindexed pack in One saUCE v2, supported in R-Cade)
    PotentialTitleSpec("Pro Pinball: Timeshock! (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "SonyPlaystation pack is unindexed in games_manifest.json.gz."),
    PotentialTitleSpec("Pro Pinball: Big Race USA (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "SonyPlaystation pack is unindexed in games_manifest.json.gz."),
    PotentialTitleSpec("Pro Pinball: Fantastic Journey (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "SonyPlaystation pack is unindexed in games_manifest.json.gz."),
    PotentialTitleSpec("True Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "PS1 Digital Illusions/21st Century pinball."),
    PotentialTitleSpec("Austin Powers Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "PS1 Wildfire Studios pinball."),
    PotentialTitleSpec("KISS Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "PS1 Wildfire Studios pinball."),
    PotentialTitleSpec("Williams Arcade's Greatest Hits (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "Includes Joust/Defender/etc.; Pinball Hall of Fame is PSP."),
    # Dreamcast & PSP (unindexed in One saUCE v2, supported in R-Cade)
    PotentialTitleSpec("Pro Pinball Trilogy (Dreamcast)", "Sega Dreamcast", "dreamcast", "unindexed_pack", "yes", "yes", "Flycast", "retroarch_rmp", "l2", "r2", "down", "untested", "Dreamcast Flycast uses standalone or libretro on RK3328."),
    PotentialTitleSpec("Pinball Hall of Fame: The Gottlieb Collection (PSP)", "Sony PSP", "psp", "unindexed_pack", "yes", "yes", "PPSSPP", "retroarch_rmp", "l", "r", "down", "untested", "Check RK3328 PPSSPP framerate."),
    PotentialTitleSpec("Pinball Hall of Fame: The Williams Collection (PSP)", "Sony PSP", "psp", "unindexed_pack", "yes", "yes", "PPSSPP", "retroarch_rmp", "l", "r", "down", "untested", "Check RK3328 PPSSPP framerate."),
    PotentialTitleSpec("Pinball Dreams (PSP Mini)", "Sony PSP Minis", "pspminis", "unindexed_pack", "yes", "yes", "PPSSPP", "retroarch_rmp", "l", "r", "down", "untested", "Lightweight PSP Mini port of Amiga classic."),
    PotentialTitleSpec("Pinball Fantasies (PSP Mini)", "Sony PSP Minis", "pspminis", "unindexed_pack", "yes", "yes", "PPSSPP", "retroarch_rmp", "l", "r", "down", "untested", "Lightweight PSP Mini port of Amiga classic."),
    # Legends Unchained (R-Cade) ONLY systems
    PotentialTitleSpec("Digital Pinball: Last Gladiators (Saturn)", "Sega Saturn", "segasaturn", "no", "no", "yes", "Yabause / Beetle Saturn", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only (no Saturn pack in One saUCE v2). Heavy on RK3328."),
    PotentialTitleSpec("Digital Pinball: Necronomicon (Saturn)", "Sega Saturn", "segasaturn", "no", "no", "yes", "Yabause / Beetle Saturn", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only (no Saturn pack in One saUCE v2). Heavy on RK3328."),
    PotentialTitleSpec("Hyper 3-D Pinball (Saturn)", "Sega Saturn", "segasaturn", "no", "no", "yes", "Yabause / Beetle Saturn", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only."),
    PotentialTitleSpec("Pinball Fantasies (Jaguar)", "Atari Jaguar", "jaguar", "no", "no", "yes", "Virtual Jaguar", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only (no Jaguar pack in One saUCE v2)."),
    PotentialTitleSpec("Ruiner Pinball (Jaguar)", "Atari Jaguar", "jaguar", "no", "no", "yes", "Virtual Jaguar", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only (no Jaguar pack in One saUCE v2)."),
    PotentialTitleSpec("Raster Blaster (Apple II)", "Apple II", "apple2", "no", "no", "yes", "LinApple / AppleWin", "standalone_config", "LShift", "RShift", "Space", "untested", "Legends Unchained only (rcade-themes apple2)."),
    PotentialTitleSpec("Pinball Construction Set (Apple II)", "Apple II", "apple2", "no", "no", "yes", "LinApple / AppleWin", "standalone_config", "LShift", "RShift", "Space", "untested", "Legends Unchained only."),
    PotentialTitleSpec("David's Midnight Magic (Apple II)", "Apple II", "apple2", "no", "no", "yes", "LinApple / AppleWin", "standalone_config", "LShift", "RShift", "Space", "untested", "Legends Unchained only."),
    PotentialTitleSpec("Pinball Magic (Atari ST)", "Atari ST", "atarist", "no", "yes", "yes", "Hatari", "retroarch_rmp", "left", "b", "down", "untested", "Atari ST pack exists in One saUCE, title absent from manifest."),
    PotentialTitleSpec("Obsession (Atari STe)", "Atari ST", "atarist", "no", "yes", "yes", "Hatari", "retroarch_rmp", "l", "r", "down", "untested", "Unique Development STe pinball; absent from manifest."),
    PotentialTitleSpec("Advanced Pinball Simulator (ZX Spectrum)", "Sinclair ZX Spectrum", "zxspectrum", "no", "yes", "yes", "Fuse", "retroarch_rmp", "left", "b", "down", "untested", "ZX Spectrum pack exists in One saUCE, title absent from manifest."),
    # Native Linux / PortMaster (PinPuck #G-25 scope, cross-referenced in catalog)
    PotentialTitleSpec("Space Cadet Pinball (Native SDL2)", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "SpaceCadetPinball (SDL2)", "sdl2_gptokeyb", "LShift", "RShift", "Space", "untested", "PinPuck Phase 2A target; BYO PINBALL.DAT."),
    PotentialTitleSpec("Full Tilt! Pinball Native (Space Cadet / Dragon's Keep / Skulduggery)", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "Excelsies/FullTiltPinball-Native", "sdl2_gptokeyb", "LShift", "RShift", "Space", "untested", "Discovered in Step-0; 3 tables from SpaceCadetPinball fork, BYO data."),
    PotentialTitleSpec("Nova Pinball (LÖVE2D)", "Native Linux / PortMaster", "love", "no", "yes", "yes", "LÖVE2D (PortMaster aarch64)", "sdl2_gptokeyb", "L", "R", "Down", "untested", "PinPuck Phase 2B freeware port."),
    PotentialTitleSpec("Skullyard Pinball", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "PortMaster aarch64", "sdl2_gptokeyb", "L", "R", "Down", "untested", "PinPuck Phase 2B; BYO free itch.io assets."),
    PotentialTitleSpec("Grow,Seed!Pinball", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "PortMaster aarch64", "sdl2_gptokeyb", "L", "R", "Down", "untested", "Added to PortMaster 2026-08-05 (rtr: true)."),
    PotentialTitleSpec("Demolition Dome", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "PortMaster aarch64", "sdl2_gptokeyb", "L", "R", "Down", "untested", "PortMaster aarch64 pinball-arena action (rtr: true)."),
    PotentialTitleSpec("Pinball Disc Room", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "Godot FRT 3.2.3", "sdl2_gptokeyb", "L", "R", "Down", "untested", "Requires FRT 3.2.3 runtime; GLES 2.0 check needed on Mali-450."),
    PotentialTitleSpec("Pinball Crush", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "Godot 4.3 + Weston", "sdl2_gptokeyb", "L", "R", "Down", "untested", "Godot 4.3 generally requires GLES 3.0+; likely incompatible on Mali-450."),
    PotentialTitleSpec("Botbreak", "Native Linux / PortMaster", "ports", "no", "no", "yes", "PortMaster armhf", "sdl2_gptokeyb", "L", "R", "Down", "untested", "PortMaster armhf only; needs 32-bit multiarch libs on aarch64."),
    PotentialTitleSpec("Emilia Pinball (Tux / Professor / GNU / HURD)", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "adoptware/pinball + gl4es", "sdl2_gptokeyb", "LShift", "RShift", "Enter", "untested", "PinPuck Phase 2C; 4 verified adoptware tables via gl4es."),
    PotentialTitleSpec("VPX Standalone + Mesa llvmpipe Diagnostic Harness", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "vpinball + llvmpipe (sw GLES3)", "sdl2_gptokeyb", "LShift", "RShift", "Enter", "untested", "PinPuck Phase 2D stretch benchmark on minimal EM .vpx table."),
)


def _slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")


def _clean_title_from_rom(game_name: str) -> str:
    stem = Path(game_name).stem
    return re.sub(r"\s*\([^)]*\)", "", stem).strip() or stem


def _make_game_id(system: str, title: str, seen_ids: set[str]) -> str:
    base = f"{_slugify(system)[:18]}_{_slugify(title)[:32]}".strip("_")
    candidate = base
    suffix = 2
    while candidate in seen_ids:
        candidate = f"{base}_{suffix}"
        suffix += 1
    seen_ids.add(candidate)
    return candidate


def build_master_catalog(snapshot_path: Path) -> tuple[list[CatalogEntry], list[dict[str, str]]]:
    """Build all catalog entries and the system support matrix from upstream_snapshots.json."""
    snapshot = json.loads(snapshot_path.read_text(encoding="utf-8"))
    rcade_set = set(snapshot["rcade_theme_systems"])
    onesauce_cols = set(snapshot["onesauce_pack_mappings"].values())
    entries: list[CatalogEntry] = []
    seen_ids: set[str] = set()

    for raw in snapshot["manifest_pinball_entries"]:
        collection = raw["collection_name"]
        rom_path = raw["rom_path"]
        rule = SYSTEM_RULES.get(collection)
        title = _clean_title_from_rom(raw["game_name"])
        rcade_id = rule.rcade_system_id if rule and rule.rcade_system_id else _slugify(collection)
        lu_supported = "yes" if rcade_id in rcade_set or collection in ("Commodore Amiga",) else "no"
        mech = rule.mapping_mechanism if rule else "retroarch_rmp"
        entries.append(
            CatalogEntry(
                game_id=_make_game_id(collection, title, seen_ids),
                title=title,
                system=collection,
                rcade_system_id=rcade_id,
                in_onesauce_manifest="yes",
                onesauce_rom_path=rom_path,
                onesauce_supported="yes" if collection in onesauce_cols else "no",
                legends_unchained_supported=lu_supported,
                preferred_core_or_engine=rule.preferred_core if rule else "RetroArch (TBD)",
                mapping_mechanism=mech,
                native_left_flipper=rule.native_left_flipper if rule else "left",
                native_right_flipper=rule.native_right_flipper if rule else "a",
                native_plunger=rule.native_plunger if rule else "down",
                mapping_status="planned" if mech == "retroarch_rmp" else "standalone_config",
                mapping_test_status="untested",
                compatibility_test_status="untested",
                notes=rule.notes if rule else "",
            )
        )

    for pot in NON_MANIFEST_POTENTIAL_TITLES:
        entries.append(
            CatalogEntry(
                game_id=_make_game_id(pot.system, pot.title, seen_ids),
                title=pot.title,
                system=pot.system,
                rcade_system_id=pot.rcade_system_id,
                in_onesauce_manifest=pot.in_onesauce_manifest,
                onesauce_rom_path="",
                onesauce_supported=pot.onesauce_supported,
                legends_unchained_supported=pot.legends_unchained_supported,
                preferred_core_or_engine=pot.preferred_core_or_engine,
                mapping_mechanism=pot.mapping_mechanism,
                native_left_flipper=pot.native_left_flipper,
                native_right_flipper=pot.native_right_flipper,
                native_plunger=pot.native_plunger,
                mapping_status="planned" if pot.mapping_mechanism == "retroarch_rmp" else "native_sdl2" if pot.mapping_mechanism == "sdl2_gptokeyb" else "standalone_config",
                mapping_test_status="untested",
                compatibility_test_status=pot.compatibility_test_status,
                notes=pot.notes,
            )
        )

    entries.sort(key=lambda e: (e.system.casefold(), e.in_onesauce_manifest != "yes", e.title.casefold()))
    system_rows = _build_system_support_matrix(entries, snapshot)
    return entries, system_rows


def _build_system_support_matrix(
    entries: list[CatalogEntry], snapshot: dict
) -> list[dict[str, str]]:
    rcade_set = set(snapshot["rcade_theme_systems"])
    all_systems: dict[str, dict[str, str]] = {}

    for pack_key, col_name in sorted(snapshot["onesauce_pack_mappings"].items()):
        rule = SYSTEM_RULES.get(col_name)
        rcade_id = rule.rcade_system_id if rule and rule.rcade_system_id else _slugify(col_name)
        all_systems[col_name] = {
            "system": col_name,
            "onesauce_pack_key": pack_key,
            "rcade_system_id": rcade_id,
            "in_onesauce_v2": "yes",
            "in_legends_unchained": "yes" if rcade_id in rcade_set else "unknown_or_no",
            "preferred_core_or_engine": rule.preferred_core if rule else "TBD",
            "mapping_mechanism": rule.mapping_mechanism if rule else "retroarch_rmp",
            "manifest_pinball_count": "0",
            "potential_pinball_count": "0",
        }

    for extra_sys in ("Sega Saturn", "Atari Jaguar", "Apple II", "Native Linux / PortMaster"):
        rule = SYSTEM_RULES[extra_sys]
        all_systems[extra_sys] = {
            "system": extra_sys,
            "onesauce_pack_key": "",
            "rcade_system_id": rule.rcade_system_id or "",
            "in_onesauce_v2": "yes" if extra_sys == "Native Linux / PortMaster" else "no",
            "in_legends_unchained": "yes",
            "preferred_core_or_engine": rule.preferred_core,
            "mapping_mechanism": rule.mapping_mechanism,
            "manifest_pinball_count": "0",
            "potential_pinball_count": "0",
        }

    for entry in entries:
        row = all_systems.get(entry.system)
        if row is None:
            continue
        key = "manifest_pinball_count" if entry.in_onesauce_manifest == "yes" else "potential_pinball_count"
        row[key] = str(int(row[key]) + 1)

    return sorted(all_systems.values(), key=lambda r: r["system"].casefold())


def write_catalog_outputs(
    entries: list[CatalogEntry],
    system_rows: list[dict[str, str]],
    data_dir: Path,
    catalog_md_path: Path,
    docs_data_dir: Path | None = None,
) -> None:
    """Write CSV, JSON, system matrix CSV, optional docs/data mirror, and CATALOG.md."""
    data_dir.mkdir(parents=True, exist_ok=True)
    csv_path = data_dir / "pinball_master_catalog.csv"
    json_path = data_dir / "pinball_master_catalog.json"
    sys_csv_path = data_dir / "system_support_matrix.csv"

    fieldnames = list(CatalogEntry.__dataclass_fields__.keys())
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for entry in entries:
            writer.writerow(asdict(entry))

    json_payload = json.dumps([asdict(e) for e in entries], indent=2, ensure_ascii=False) + "\n"
    json_path.write_text(json_payload, encoding="utf-8")

    sys_fields = list(system_rows[0].keys()) if system_rows else []
    with sys_csv_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=sys_fields)
        writer.writeheader()
        writer.writerows(system_rows)

    if docs_data_dir is not None:
        docs_data_dir.mkdir(parents=True, exist_ok=True)
        (docs_data_dir / "pinball_master_catalog.json").write_text(json_payload, encoding="utf-8")
        (docs_data_dir / "system_support_matrix.json").write_text(
            json.dumps(system_rows, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    manifest_count = sum(1 for e in entries if e.in_onesauce_manifest == "yes")
    potential_count = len(entries) - manifest_count
    lines = [
        "# PinSauce Master Pinball Catalog & Compatibility Database",
        "",
        f"- **Total Catalog Entries:** {len(entries)} ({manifest_count} One saUCE v2 Manifest + {potential_count} Non-Manifest / Potential / Native)",
        "- **Test Status Key:** `untested` | `pass` / `playable` | `slow` | `fail` / `incompatible`",
        "- **CSV / JSON Sources:** `data/pinball_master_catalog.csv`, `data/pinball_master_catalog.json`, `data/system_support_matrix.csv`",
        "",
        "## System Support Summary (Pinball-Active Systems)",
        "",
        "| System | One saUCE v2 | Legends Unchained | Core / Engine | Mapping | Manifest | Potential |",
        "|---|---|---|---|---|---:|---:|",
    ]
    for row in system_rows:
        if int(row["manifest_pinball_count"]) + int(row["potential_pinball_count"]) == 0:
            continue
        lines.append(
            f"| {row['system']} | {row['in_onesauce_v2']} | {row['in_legends_unchained']} | "
            f"{row['preferred_core_or_engine']} | `{row['mapping_mechanism']}` | "
            f"{row['manifest_pinball_count']} | {row['potential_pinball_count']} |"
        )

    lines.extend([
        "",
        "## Full Title & Test Tracking Table",
        "",
        "| Game ID | Title | System | Manifest | One saUCE | LU (R-Cade) | Core / Engine | Flippers (L / R / Plunger) | Mapping Status | Mapping Test | Compat Test |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ])
    for e in entries:
        flip = f"`{e.native_left_flipper}` / `{e.native_right_flipper}` / `{e.native_plunger}`"
        lines.append(
            f"| `{e.game_id}` | {e.title} | {e.system} | {e.in_onesauce_manifest} | "
            f"{e.onesauce_supported} | {e.legends_unchained_supported} | {e.preferred_core_or_engine} | "
            f"{flip} | `{e.mapping_status}` | `{e.mapping_test_status}` | `{e.compatibility_test_status}` |"
        )
    catalog_md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
