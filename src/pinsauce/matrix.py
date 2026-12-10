"""Per-game control override matrix builder for PinSauce (.rmp & standalone configs)."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path

from pinsauce.catalog import CatalogEntry
from pinsauce.profiles import HARDWARE_PROFILES, RETROPAD_INDEX, SYSTEM_RULES


@dataclass(frozen=True)
class GameMappingRule:
    """Deterministic control override specification for one catalog entry."""

    game_id: str
    title: str
    system: str
    core_remap_dir: str | None
    rom_basename: str
    mapping_mechanism: str
    native_left_flipper: str
    native_right_flipper: str
    native_plunger: str
    target_left_flipper_retropad: str
    target_right_flipper_retropad: str
    upper_button_role: str  # "none" | "nudge" | "hold_or_upper_flipper" | "unbind_collision"
    native_upper_left: str
    native_upper_right: str
    target_upper_left_retropad: str
    target_upper_right_retropad: str
    rmp_overrides: dict[str, int]
    preserve_plunger: str
    core_options: dict[str, str] = field(default_factory=dict)
    verified_on_puck: bool = False


OverrideKey = tuple[str, str] | str

# Game-specific input exceptions keyed by (system.lower(), title.lower()) with title-only fallback.
# (native_left_flipper, native_right_flipper, native_plunger)
PER_GAME_INPUT_OVERRIDES: dict[OverrideKey, tuple[str, str, str]] = {
    # Nintendo Game Boy Advance (mGBA)
    ("nintendo game boy advance", "pokemon pinball - ruby & sapphire"): ("left", "a", "a"),
    ("nintendo game boy advance", "pinball advance"): ("left", "b", "b"),
    ("nintendo game boy advance", "pac-man pinball advance"): ("left", "a", "auto_center_spawn"),
    ("nintendo game boy advance", "sonic pinball party"): ("left", "a", "a"),
    ("nintendo game boy advance", "combo pack - sonic advance + sonic pinball party"): ("left", "a", "a"),
    ("nintendo game boy advance", "mario pinball land"): ("l", "r", "down"),
    ("nintendo game boy advance", "the pinball of the dead"): ("l", "r", "r"),
    ("nintendo game boy advance", "pinball of the dead, the"): ("l", "r", "r"),
    # Super Nintendo (Snes9x)
    ("super nintendo entertainment system", "pinball dreams"): ("left", "a", "down"),
    ("super nintendo entertainment system", "pinball fantasies"): ("left", "a", "down"),
    ("super nintendo entertainment system", "super pinball - behind the mask"): ("l", "r", "down"),
    # Sega Genesis (Genesis Plus GX)
    ("sega genesis", "sonic spinball"): ("y", "b", "down"),
    ("sega genesis", "crue ball - heavy metal pinball"): ("left", "a", "down"),
    ("sega genesis", "dragon's fury"): ("left", "b", "b"),
    ("sega genesis", "dragon's revenge"): ("left", "b", "b"),
    ("sega genesis", "psycho pinball"): ("left", "a", "down"),
    ("sega genesis", "virtual pinball"): ("left", "a", "down"),
    # Sony PlayStation (PCSX-ReARMed)
    ("sony playstation", "hyper 3d pinball / tilt!"): ("l", "r", "down"),
    ("sony playstation", "extreme pinball"): ("left", "b", "a"),
    ("sony playstation", "true pinball"): ("left", "y", "a"),
    ("sony playstation", "austin powers pinball"): ("l", "r", "down"),
    ("sony playstation", "kiss pinball"): ("l", "r", "down"),
    # NES / FDS (FCEUmm)
    ("nintendo entertainment system", "high speed"): ("left", "a", "a"),
    ("nintendo entertainment system", "pinball quest"): ("left", "a", "a"),
    ("nintendo entertainment system", "pinball"): ("left", "a", "a"),
    ("nintendo entertainment system", "rollerball"): ("left", "a", "a"),
    ("nintendo famicom disk system", "pinball"): ("left", "a", "a"),
    # GB / GBC (Gambatte)
    ("nintendo game boy", "kirby's pinball land"): ("left", "a", "a"),
    ("nintendo game boy", "pinball - revenge of the 'gator"): ("left", "a", "a"),
    ("nintendo game boy", "pinball dreams"): ("left", "a", "down"),
    ("nintendo game boy color", "pokemon pinball"): ("left", "a", "a"),
    ("nintendo game boy color", "little mermaid ii, the - pinball frenzy"): ("left", "a", "a"),
    ("nintendo game boy color", "hollywood pinball"): ("left", "a", "a"),
    # TG16 / PC Engine (Mednafen SuperGrafx)
    ("nec turbografx-16", "alien crush"): ("left", "a", "a"),
    ("nec turbografx-16", "devil's crush"): ("left", "a", "a"),
    ("nec pc engine", "super metal crusher"): ("left", "a", "a"),
    # Atari 2600 / Intellivision / Virtual Boy
    ("atari 2600", "video pinball"): ("left", "right", "down"),
    ("atari 2600", "midnight magic"): ("left", "right", "down"),
    ("mattel intellivision", "pinball"): ("b", "a", "down"),
    ("nintendo virtual boy", "galactic pinball"): ("l", "r", "a"),
    ("nintendo virtual boy", "space pinball"): ("l", "r", "a"),
    # MAME (MAME 2003-Plus)
    ("mame", "bombbee"): ("left", "right", "y"),
    ("mame", "cutieq"): ("left", "right", "y"),
    ("mame", "geebeeg"): ("left", "right", "y"),
    ("mame", "gcpinbal"): ("b", "a", "y"),
    ("mame", "spbactn"): ("b", "a", "y"),
    ("mame", "pinbo"): ("b", "a", "y"),
    ("mame", "pbaction"): ("b", "a", "y"),
}

# Game-specific upper pinball button overrides (L1/R1 -> Hold/Upper Flippers priority, else Nudge, else -1 collision unbind).
# (upper_button_role, native_upper_left, native_upper_right)
PER_GAME_UPPER_OVERRIDES: dict[OverrideKey, tuple[str, str, str]] = {
    ("nintendo game boy advance", "pokemon pinball - ruby & sapphire"): ("nudge", "l", "r"),
    ("nintendo game boy advance", "pinball advance"): ("nudge", "l", "r"),
    ("nintendo game boy advance", "pac-man pinball advance"): ("nudge", "l", "r"),
    ("nintendo game boy advance", "sonic pinball party"): ("nudge", "b", "b"),
    ("nintendo game boy advance", "combo pack - sonic advance + sonic pinball party"): ("nudge", "b", "b"),
    ("nintendo game boy advance", "pinball of the dead, the"): ("nudge", "right", "b"),
    ("nintendo game boy advance", "the pinball of the dead"): ("nudge", "right", "b"),
    ("nintendo game boy advance", "mario pinball land"): ("nudge", "up", "up"),
    ("super nintendo entertainment system", "pinball dreams"): ("nudge", "l", "r"),
    ("super nintendo entertainment system", "pinball fantasies"): ("nudge", "l", "r"),
    ("super nintendo entertainment system", "super pinball - behind the mask"): ("nudge", "b", "x"),
    ("sega genesis", "dragon's fury"): ("nudge", "y", "y"),
    ("sega genesis", "dragon's revenge"): ("nudge", "y", "a"),
    ("sony playstation", "hyper 3d pinball / tilt!"): ("nudge", "l2", "r2"),
    ("sony playstation", "extreme pinball"): ("nudge", "l", "r"),
    ("sony playstation", "true pinball"): ("nudge", "l", "r"),
    ("sony playstation", "austin powers pinball"): ("nudge", "up", "up"),
    ("sony playstation", "kiss pinball"): ("nudge", "up", "up"),
    ("nintendo entertainment system", "high speed"): ("nudge", "b", "select"),
    ("nintendo entertainment system", "pinball quest"): ("nudge", "b", "right"),
    ("nintendo game boy", "kirby's pinball land"): ("nudge", "b", "up"),
    ("nintendo game boy color", "pokemon pinball"): ("nudge", "b", "down"),
    ("nintendo game boy color", "little mermaid ii, the - pinball frenzy"): ("nudge", "b", "right"),
    ("nec turbografx-16", "alien crush"): ("nudge", "b", "b"),
    ("nec turbografx-16", "devil's crush"): ("nudge", "b", "b"),
    ("nec pc engine", "super metal crusher"): ("nudge", "b", "b"),
    ("atari 2600", "video pinball"): ("nudge", "b", "b"),
    ("mattel intellivision", "pinball"): ("nudge", "up", "up"),
    ("nintendo virtual boy", "galactic pinball"): ("nudge", "b", "b"),
    ("nintendo virtual boy", "space pinball"): ("nudge", "b", "b"),
    ("mame", "gcpinbal"): ("hold_or_upper_flipper", "l", "r"),
    ("mame", "spbactn"): ("hold_or_upper_flipper", "l", "r"),
    ("mame", "pinbo"): ("hold_or_upper_flipper", "l", "r"),
    ("mame", "pbaction"): ("nudge", "l", "r"),
}

# Verified K:\ PUAE 2021.opt baseline keys (reproduced without external file dependency).
_PUAE_BASE_OPT: dict[str, str] = {
    "puae_analogmouse": "both",
    "puae_analogmouse_deadzone": "20",
    "puae_analogmouse_speed": "1.0",
    "puae_autoloadfastforward": "disabled",
    "puae_bogomem_size": "auto",
    "puae_chipmem_size": "auto",
    "puae_collision_level": "playfields",
    "puae_cpu_compatibility": "normal",
    "puae_cpu_model": "auto",
    "puae_crop": "auto",
    "puae_crop_mode": "both",
    "puae_fastmem_size": "auto",
    "puae_floppy_speed": "100",
    "puae_gfx_colors": "16bit",
    "puae_immediate_blits": "waiting",
    "puae_joyport": "joystick",
    "puae_joyport_order": "1234",
    "puae_mapper_a": "RETROK_F1",
    "puae_mapper_b": "RETROK_F2",
    "puae_mapper_select": "TOGGLE_VKBD",
    "puae_mapper_start": "SWITCH_JOYMOUSE",
    "puae_mapper_statusbar": "RETROK_F12",
    "puae_mapper_x": "RETROK_SPACE",
    "puae_mapper_y": "RETROK_RETURN",
    "puae_model": "auto",
    "puae_model_cd": "CD32",
    "puae_model_fd": "A500",
    "puae_model_hd": "A1200",
    "puae_physicalmouse": "enabled",
    "puae_statusbar": "bottom",
    "puae_use_whdload": "files",
    "puae_video_allow_hz_change": "locked",
    "puae_video_aspect": "auto",
    "puae_video_resolution": "auto",
    "puae_video_standard": "PAL auto",
}


def _lookup_override(table: dict[OverrideKey, tuple[str, str, str]], system: str, title: str, default: tuple[str, str, str]) -> tuple[str, str, str]:
    sys_l = system.strip().lower()
    title_l = title.strip().lower()
    if (sys_l, title_l) in table:
        return table[(sys_l, title_l)]
    return table.get(title_l, default)


def _build_core_options(entry: CatalogEntry, rom_basename: str) -> dict[str, str]:
    """Build per-game .opt keyboard/hardware overrides for cores requiring keyboard mappers."""
    sys_l = entry.system.strip().lower()
    stem_l = rom_basename.lower()

    if sys_l in ("commodore amiga", "commodore amiga cd32", "commodore cdtv"):
        opts = dict(_PUAE_BASE_OPT)
        is_ntsc = "ntsc" in stem_l
        if is_ntsc:
            opts["puae_video_standard"] = "NTSC auto"
        if sys_l == "commodore amiga cd32" or "cd32" in stem_l:
            # Clear L/R/L2/R2 core mappers so native CD32 pad triggers pass through via .rmp.
            opts["puae_mapper_l"] = "---"
            opts["puae_mapper_r"] = "---"
            opts["puae_mapper_l2"] = "---"
            opts["puae_mapper_r2"] = "---"
        else:
            # AMIGA_KB_STANDARD (Flippers LShift/RShift, Upper Nudge/Space)
            opts["puae_mapper_l2"] = "RETROK_LSHIFT"
            opts["puae_mapper_r2"] = "RETROK_RSHIFT"
            opts["puae_mapper_l"] = "RETROK_SPACE"
            opts["puae_mapper_r"] = "RETROK_SPACE"
        return opts

    if sys_l == "commodore 64" and "david's midnight magic" in entry.title.lower():
        # Preserve K:\ David's Midnight Magic (USA).opt baseline + apply Pass 5 Black Knight Magna-Save layout.
        return {
            "vice_autostart": "enabled",
            "vice_autoloadwarp": "enabled",
            "vice_c64_model": "C64 NTSC",
            "vice_drive_true_emulation": "disabled",
            "vice_gfx_colors": "16bit",
            "vice_jiffydos": "enabled",
            "vice_joyport": "2",
            "vice_joyport_type": "1",
            "vice_keyboard_keymap": "positional",
            "vice_mapper_l2": "RETROK_LCTRL",
            "vice_mapper_r2": "RETROK_RSHIFT",
            "vice_mapper_l": "RETROK_z",
            "vice_mapper_r": "RETROK_SLASH",
            "vice_mapper_a": "RETROK_SPACE",
            "vice_mapper_b": "RETROK_LCTRL",
            "vice_mapper_x": "RETROK_RETURN",
            "vice_mapper_y": "RETROK_SPACE",
            "vice_mapper_select": "TOGGLE_VKBD",
            "vice_physical_keyboard_pass_through": "enabled",
            "vice_statusbar": "bottom",
        }

    return {}


def build_rmp_overrides(
    native_left: str,
    native_right: str,
    target_left: str = "l2",
    target_right: str = "r2",
    native_upper_left: str = "",
    native_upper_right: str = "",
    target_upper_left: str = "l",
    target_upper_right: str = "r",
) -> dict[str, int]:
    """Build RetroArch .rmp values mapping lower side buttons to flippers and upper to hold/nudge."""
    overrides: dict[str, int] = {"input_player1_analog_dpad_mode": 0}
    pairs = (
        (native_left, target_left),
        (native_right, target_right),
        (native_upper_left, target_upper_left),
        (native_upper_right, target_upper_right),
    )
    for native_key, target_pad in pairs:
        k = native_key.strip().lower()
        t = target_pad.strip().lower()
        if t not in RETROPAD_INDEX:
            continue
        if k in ("-1", "unbound", "off"):
            overrides[f"input_player1_btn_{t}"] = -1
        elif k in RETROPAD_INDEX:
            overrides[f"input_player1_btn_{t}"] = RETROPAD_INDEX[k]
    return overrides


def build_pinsauce_matrix(
    entries: list[CatalogEntry],
    profile_id: str = "gamer_pro_side_flippers",
) -> dict:
    """Construct the canonical pinsauce_matrix.json payload from catalog entries."""
    profile = HARDWARE_PROFILES[profile_id]
    games: list[dict] = []

    for entry in entries:
        if entry.in_onesauce_manifest != "yes" or not entry.onesauce_rom_path:
            continue
        rule = SYSTEM_RULES.get(entry.system)
        native_left, native_right, native_plunger = _lookup_override(
            PER_GAME_INPUT_OVERRIDES,
            entry.system,
            entry.title,
            (entry.native_left_flipper, entry.native_right_flipper, entry.native_plunger),
        )
        default_upper = ("unbind_collision", "-1", "-1") if entry.system == "Atari 800" else ("none", "", "")
        upper_role, nat_u_left, nat_u_right = _lookup_override(
            PER_GAME_UPPER_OVERRIDES,
            entry.system,
            entry.title,
            default_upper,
        )
        is_cd32_pad = "cd32" in entry.system.lower() or "cd32" in entry.onesauce_rom_path.lower()
        emit_rmp = entry.mapping_mechanism in ("retroarch_rmp", "standalone_or_rmp") or (
            entry.mapping_mechanism == "amiberry_or_rmp" and is_cd32_pad
        )
        rmp_overrides = (
            build_rmp_overrides(
                native_left,
                native_right,
                profile.left_flipper_retropad,
                profile.right_flipper_retropad,
                nat_u_left,
                nat_u_right,
                profile.left_nudge_retropad,
                profile.right_nudge_retropad,
            )
            if emit_rmp
            else {}
        )
        rom_basename = Path(entry.onesauce_rom_path).stem
        core_options = _build_core_options(entry, rom_basename)
        games.append(
            asdict(
                GameMappingRule(
                    game_id=entry.game_id,
                    title=entry.title,
                    system=entry.system,
                    core_remap_dir=rule.core_remap_dir if rule else None,
                    rom_basename=rom_basename,
                    mapping_mechanism=entry.mapping_mechanism,
                    native_left_flipper=native_left,
                    native_right_flipper=native_right,
                    native_plunger=native_plunger,
                    target_left_flipper_retropad=profile.left_flipper_retropad,
                    target_right_flipper_retropad=profile.right_flipper_retropad,
                    upper_button_role=upper_role,
                    native_upper_left=nat_u_left,
                    native_upper_right=nat_u_right,
                    target_upper_left_retropad=profile.left_nudge_retropad,
                    target_upper_right_retropad=profile.right_nudge_retropad,
                    rmp_overrides=rmp_overrides,
                    preserve_plunger=native_plunger,
                    core_options=core_options,
                    verified_on_puck=profile.verified_on_puck,
                )
            )
        )

    return {
        "schema_version": "1.1.0",
        "hardware_profile": asdict(profile),
        "total_games": len(games),
        "games": games,
    }


def write_matrix(matrix: dict, output_path: Path) -> None:
    """Persist pinsauce_matrix.json cleanly."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(matrix, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
