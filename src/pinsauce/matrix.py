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
    rmp_overrides: dict[str, int]
    preserve_plunger: str
    verified_on_puck: bool = False


# Game-specific input exceptions where a title differs from its system default.
PER_GAME_INPUT_OVERRIDES: dict[str, tuple[str, str, str]] = {
    # (native_left_flipper, native_right_flipper, native_plunger)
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


def build_rmp_overrides(
    native_left: str,
    native_right: str,
    target_left: str = "l",
    target_right: str = "r",
) -> dict[str, int]:
    """Build RetroArch .rmp input_player1_btn_* values mapping physical side flippers to native game inputs."""
    overrides: dict[str, int] = {"input_player1_analog_dpad_mode": 0}
    left_key = native_left.strip().lower()
    right_key = native_right.strip().lower()
    if left_key in RETROPAD_INDEX and target_left in RETROPAD_INDEX:
        overrides[f"input_player1_btn_{target_left}"] = RETROPAD_INDEX[left_key]
    if right_key in RETROPAD_INDEX and target_right in RETROPAD_INDEX:
        overrides[f"input_player1_btn_{target_right}"] = RETROPAD_INDEX[right_key]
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
        rmp_overrides = (
            build_rmp_overrides(
                native_left,
                native_right,
                profile.left_flipper_retropad,
                profile.right_flipper_retropad,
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
