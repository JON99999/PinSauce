"""Per-game control override matrix builder for PinSauce (.rmp & standalone configs)."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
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
    upper_button_role: str  # "none" | "nudge" | "hold_or_upper_flipper"
    native_upper_left: str
    native_upper_right: str
    target_upper_left_retropad: str
    target_upper_right_retropad: str
    rmp_overrides: dict[str, int]
    preserve_plunger: str
    verified_on_puck: bool = False


# Game-specific input exceptions where a title differs from its system default.
# (native_left_flipper, native_right_flipper, native_plunger)
PER_GAME_INPUT_OVERRIDES: dict[str, tuple[str, str, str]] = {
    "pokemon pinball - ruby & sapphire": ("left", "b", "down"),
    "mario pinball land": ("l", "r", "down"),
    "the pinball of the dead": ("l", "r", "down"),
    "pinball of the dead, the": ("l", "r", "down"),
    "sonic pinball party": ("l", "r", "down"),
    "pac-man pinball advance": ("l", "r", "down"),
    "dragon's fury": ("left", "b", "down"),
    "dragon's revenge": ("left", "b", "down"),
    "crue ball - heavy metal pinball": ("left", "b", "down"),
    "sonic spinball": ("b", "a", "down"),
    "psycho pinball": ("left", "a", "down"),
    "alien crush": ("left", "a", "down"),
    "devil's crush": ("left", "a", "down"),
    "high speed": ("left", "a", "down"),
    "pinball": ("left", "a", "down"),
    "rollerball": ("left", "a", "down"),
    "pinball dreams": ("l", "r", "down"),
    "pinball fantasies": ("l", "r", "down"),
    "super pinball - behind the mask": ("l", "r", "down"),
}

# Game-specific upper pinball button overrides (L1/R1 -> Hold/Upper Flippers priority, else Nudge).
# (upper_button_role, native_upper_left, native_upper_right)
PER_GAME_UPPER_OVERRIDES: dict[str, tuple[str, str, str]] = {
    "pokemon pinball - ruby & sapphire": ("nudge", "l", "r"),
    "pinball of the dead, the": ("nudge", "y", "a"),
    "the pinball of the dead": ("nudge", "y", "a"),
    "mario pinball land": ("nudge", "up", "up"),
    "pinball dreams": ("nudge", "up", "up"),
    "pinball fantasies": ("nudge", "up", "up"),
    "super pinball - behind the mask": ("nudge", "y", "a"),
    "dragon's fury": ("nudge", "a", "up"),
    "dragon's revenge": ("nudge", "a", "up"),
    "alien crush": ("nudge", "select", "select"),
    "devil's crush": ("nudge", "select", "select"),
    "williams arcade's greatest hits": ("hold_or_upper_flipper", "l", "r"),
}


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
        if k in RETROPAD_INDEX and t in RETROPAD_INDEX:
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
        title_l = entry.title.lower()
        native_left, native_right, native_plunger = PER_GAME_INPUT_OVERRIDES.get(
            title_l,
            (entry.native_left_flipper, entry.native_right_flipper, entry.native_plunger),
        )
        upper_role, nat_u_left, nat_u_right = PER_GAME_UPPER_OVERRIDES.get(
            title_l,
            ("none", "", ""),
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
            if entry.mapping_mechanism in ("retroarch_rmp", "standalone_or_rmp")
            else {}
        )
        rom_basename = Path(entry.onesauce_rom_path).stem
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
                    verified_on_puck=profile.verified_on_puck,
                )
            )
        )

    return {
        "schema_version": "1.0.0",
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
