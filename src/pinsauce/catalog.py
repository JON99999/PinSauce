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
    input_device_class: str = "standard_gamepad"
    keyboard_keypad_audit_flag: str = "none"
    alu_panel_mapping_strategy: str = "not_applicable"
    emulator_vkbd_support: str = "none_known"
    vkbd_or_keypad_hotkey_note: str = ""
    notes: str = ""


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
    # Microsoft MS-DOS (pack exists in One saUCE v2 & R-Cade, 0 pinball titles in default manifest)
    PotentialTitleSpec("Epic Pinball", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Space", "untested", "Classic DOS 60 FPS pinball; absent from default One saUCE MS-DOS pack."),
    PotentialTitleSpec("Silverball", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Space", "untested", "Epic Pinball engine sibling; absent from default One saUCE MS-DOS pack."),
    PotentialTitleSpec("Pro Pinball: The Web", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Enter", "untested", "High-realism DOS pinball; check RK3328 CPU ceiling in DOSBox."),
    PotentialTitleSpec("Pro Pinball: Timeshock!", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Enter", "untested", "High-realism DOS pinball; PS1 port may run faster on RK3328."),
    PotentialTitleSpec("Pro Pinball: Big Race USA", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Enter", "untested", "High-realism DOS pinball; PS1 port may run faster on RK3328."),
    PotentialTitleSpec("Pro Pinball: Fantastic Journey", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Enter", "untested", "High-realism DOS pinball; PS1 port may run faster on RK3328."),
    PotentialTitleSpec("Pinball Dreams (DOS)", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Down", "untested", "DOS port of Digital Illusions classic; absent from default MS-DOS pack."),
    PotentialTitleSpec("Pinball Fantasies (DOS)", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Down", "untested", "DOS port of Digital Illusions classic; absent from default MS-DOS pack."),
    PotentialTitleSpec("Pinball Illusions (DOS)", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Down", "untested", "DOS port; absent from default MS-DOS pack."),
    PotentialTitleSpec("Pinball Mania (DOS)", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Down", "untested", "DOS port; absent from default MS-DOS pack."),
    PotentialTitleSpec("Psycho Pinball (DOS)", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Down", "untested", "Codemasters DOS pinball; Genesis version is in manifest."),
    PotentialTitleSpec("3-D Ultra Pinball", "Microsoft MS-DOS", "dos", "no", "yes", "yes", "DOSBox-pure", "dosbox_or_rmp", "LShift", "RShift", "Space", "untested", "Sierra DOS/Win pinball."),
    # Newly surfaced One saUCE v2 / formerly TBD systems with known pinball titles
    PotentialTitleSpec("Spinball (Vectrex)", "GCE Vectrex", "vectrex", "no", "yes", "yes", "VecX", "retroarch_rmp", "left", "b", "down", "untested", "Vectrex vector-display pinball (1983); absent from manifest index."),
    PotentialTitleSpec("Pinball (Game & Watch PB-59)", "Nintendo Game & Watch", "gw", "no", "yes", "yes", "lr-gw (Handheld Electronic)", "retroarch_rmp", "left", "a", "down", "untested", "1983 Nintendo Game & Watch Panorama/Dual-Screen pinball."),
    PotentialTitleSpec("Pinball Spectacular (VIC-20)", "Commodore VIC-20", "c20", "no", "yes", "yes", "VICE xvic", "retroarch_rmp", "left", "b", "down", "untested", "Commodore VIC-20 cartridge pinball."),
    PotentialTitleSpec("Video Vermin (VIC-20)", "Commodore VIC-20", "c20", "no", "yes", "yes", "VICE xvic", "retroarch_rmp", "left", "b", "down", "untested", "Commodore VIC-20 pinball/centipede hybrid."),
    PotentialTitleSpec("Pinball (Commodore VIC-20)", "Commodore VIC-20", "c20", "no", "yes", "yes", "VICE xvic", "retroarch_rmp", "left", "b", "down", "untested", "Classic Commodore VIC-20 pinball release."),
    PotentialTitleSpec("Rollerball (MSX)", "Microsoft MSX", "msx1", "no", "yes", "yes", "fMSX", "retroarch_rmp", "left", "b", "down", "untested", "HAL Laboratory MSX cartridge pinball."),
    PotentialTitleSpec("Pinball Blaster (MSX)", "Microsoft MSX", "msx1", "no", "yes", "yes", "fMSX", "retroarch_rmp", "left", "b", "down", "untested", "Taito/Euro MSX pinball; absent from manifest index."),
    PotentialTitleSpec("Fire Ball (MSX2)", "MSX2 / MSX TurboR", "msx2", "no", "yes", "yes", "blueMSX / fMSX", "retroarch_rmp", "left", "b", "down", "untested", "Hal Laboratory / Konami-era MSX2 pinball simulation."),
    PotentialTitleSpec("Rollerball (MSX2)", "MSX2 / MSX TurboR", "msx2", "no", "yes", "yes", "blueMSX / fMSX", "retroarch_rmp", "left", "b", "down", "untested", "Playable on MSX2/TurboR via blueMSX/fMSX."),
    PotentialTitleSpec("Pinball Fantasies (Atari Jaguar)", "Atari Jaguar", "jaguar", "unindexed_pack", "yes", "yes", "BigPEmu (One saUCE) / Virtual Jaguar (LU)", "standalone_or_rmp", "l", "r", "down", "untested", "Archive.org AtariJaguar v2.0b2.zip live; runs via bigpemu on One saUCE."),
    PotentialTitleSpec("Ruiner Pinball (Atari Jaguar)", "Atari Jaguar", "jaguar", "unindexed_pack", "yes", "yes", "BigPEmu (One saUCE) / Virtual Jaguar (LU)", "standalone_or_rmp", "l", "r", "down", "untested", "Archive.org AtariJaguar v2.0b2.zip live; runs via bigpemu on One saUCE."),
    PotentialTitleSpec("Midnight Magic (Atari 7800 Note)", "Atari 7800", "atari7800", "no", "yes", "yes", "ProSystem", "retroarch_rmp", "left", "b", "down", "untested", "Atari 7800 Midnight Magic is pool/billiards (not pinball); homebrew pinball carts tracked here."),
    PotentialTitleSpec("Pico Pinball (PICO-8)", "PICO-8", "tic80", "no", "yes", "yes", "FAKE-08 / Retro8", "retroarch_rmp", "left", "b", "down", "untested", "Notable PICO-8 fantasy-console pinball cart; BYO .p8/.png."),
    PotentialTitleSpec("BytePinball / TIC-80 Homebrew Audit", "TIC-80", "tic80", "no", "yes", "yes", "TIC-80", "retroarch_rmp", "left", "b", "down", "untested", "TIC-80 homebrew fantasy-console pinball carts; BYO .tic."),
    PotentialTitleSpec("Pinball (Philips CD-i)", "Philips CD-i", "cdi", "unindexed_pack", "yes", "yes", "SAME CDi (lr-same_cdi)", "retroarch_rmp", "left", "b", "down", "untested", "Archive.org PhilipsCD-i v2.0b2.zip live; 1991 Philips Interactive Media release."),
    # Commodore Amiga / C64 (non-manifest additions)
    PotentialTitleSpec("Slam Tilt (Amiga AGA)", "Commodore Amiga", "amiga1200", "no", "yes", "yes", "PUAE 2021 / Amiberry", "amiberry_or_rmp", "l", "r", "down", "untested", "Premier PAL-only AGA pinball; use SlamTilt.slave v3.6 Fast-RAM (native CD32 pad or AMIGA_KB_SLAM_TILT), NOT SlamTilt2MB.slave."),
    PotentialTitleSpec("Time Scanner (Amiga)", "Commodore Amiga", "amiga1200", "no", "yes", "yes", "PUAE 2021 / Amiberry", "amiberry_or_rmp", "l", "r", "down", "untested", "Activision/Sega Amiga conversion; verify US NTSC vs EU PAL release."),
    PotentialTitleSpec("1st Person Pinball", "Commodore Amiga", "amiga1200", "no", "yes", "yes", "PUAE 2021 / Amiberry", "amiberry_or_rmp", "LShift", "RShift", "down", "untested", "1989 Cirrus / Tynesoft Amiga OCS/ECS commercial pinball (PAL-only)."),
    PotentialTitleSpec("Magic Ball", "Commodore Amiga", "amiga1200", "no", "yes", "yes", "PUAE 2021 / Amiberry", "amiberry_or_rmp", "LShift", "RShift", "down", "untested", "1992 Mac Soft Amiga OCS/ECS commercial pinball (PAL-only)."),
    PotentialTitleSpec("Pinball Prelude (CD32)", "Commodore Amiga CD32", "amigacd32", "no", "yes", "yes", "PUAE 2021 / Amiberry", "amiberry_or_rmp", "l", "r", "down", "untested", "Effigy CD32 edition complementing Amiga OCS/AGA manifest entries (PAL-only)."),
    PotentialTitleSpec("Pinball Illusions - The Vikings 4-Table Patch (2026 Homebrew)", "Commodore Amiga", "amiga1200", "no", "yes", "yes", "PUAE 2021 / Amiberry", "amiberry_or_rmp", "l", "r", "down", "untested", "Nov 2026 mrdig WHDLoad patch adding the PC-exclusive 4th table (The Vikings) + CD32 joypad support to PinballIllusions v2.2 AGA."),
    PotentialTitleSpec("Slamball (C64)", "Commodore 64", "c64", "no", "yes", "yes", "VICE x64", "retroarch_rmp", "left", "b", "down", "untested", "Synapse Software C64 pinball; absent from manifest."),
    PotentialTitleSpec("Mechanicus (C64)", "Commodore 64", "c64", "no", "yes", "yes", "VICE x64", "retroarch_rmp", "left", "b", "down", "untested", "Psytronik C64 modern homebrew pinball."),
    PotentialTitleSpec("Advanced Pinball Simulator (C64)", "Commodore 64", "c64", "no", "yes", "yes", "VICE x64", "retroarch_rmp", "left", "b", "down", "untested", "Codemasters C64 release; CPC version already in manifest."),
    # MAME / Arcade (non-manifest classics & protos)
    PotentialTitleSpec("Time Scanner (Arcade)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus / FinalBurn Neo", "retroarch_rmp", "b", "a", "y", "untested", "Sega System 16B arcade pinball (timescan.zip); 8-way + 2 buttons, verify MAME ports on puck."),
    PotentialTitleSpec("Video Pinball (Arcade)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus", "retroarch_rmp", "b", "a", "y", "untested", "Atari 1979 arcade pinball (videopin.zip); requires MAME .lay artwork bezel overlay."),
    PotentialTitleSpec("Hyperball (Arcade)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus", "retroarch_rmp", "b", "a", "y", "untested", "Williams 1981 shooter-pinball (hyperbal.zip); absent from One saUCE manifest."),
    PotentialTitleSpec("Panic Road (Arcade)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus", "retroarch_rmp", "b", "a", "y", "untested", "Seibu Kaihatsu 1986 arcade pinball (panicroa.zip); absent from One saUCE manifest."),
    PotentialTitleSpec("Pinball (PlayChoice-10)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus", "retroarch_rmp", "b", "a", "y", "untested", "Nintendo PlayChoice-10 arcade conversion (pc_pinbl.zip)."),
    PotentialTitleSpec("PinBot (PlayChoice-10)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus", "retroarch_rmp", "b", "a", "y", "untested", "Verified MAME ROM pc_pinbt (Nintendo PlayChoice-10 arcade conversion of NES Pin-Bot)."),
    PotentialTitleSpec("Solar War (Arcade Proto)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus / MAME", "retroarch_rmp", "b", "a", "y", "untested", "Atari 1979 unreleased pinball prototype (solarwar.zip); requires MAME .lay backdrop overlay."),
    PotentialTitleSpec("Music Ball (Arcade Proto)", "MAME", "mame", "no", "yes", "yes", "MAME 2003-Plus / MAME", "retroarch_rmp", "b", "a", "y", "untested", "Japanese rhythm-pinball prototype (musicbal.zip)."),
    # Console / Handheld non-manifest additions (deduplicated against 131 manifest entries)
    PotentialTitleSpec("Pin-Bot (NES)", "Nintendo Entertainment System", "nes", "no", "yes", "yes", "FCEUmm", "retroarch_rmp", "left", "a", "down", "untested", "Rare/Williams NES conversion; absent from manifest."),
    PotentialTitleSpec("Rock 'n Ball (NES)", "Nintendo Entertainment System", "nes", "no", "yes", "yes", "FCEUmm", "retroarch_rmp", "left", "a", "down", "untested", "NTVIC/KID NES Family Pinball US release; absent from manifest."),
    PotentialTitleSpec("Moon Ball Magic (FDS)", "Nintendo Famicom Disk System", "fds", "no", "yes", "yes", "FCEUmm", "retroarch_rmp", "left", "a", "down", "untested", "Square Disk System pinball; absent from FDS manifest."),
    PotentialTitleSpec("Jaki Crush (SFC)", "Super Nintendo Entertainment System", "snes", "no", "yes", "yes", "Snes9x", "retroarch_rmp", "l", "r", "down", "untested", "Compile Super Famicom follow-up to Devil's Crush; absent from manifest."),
    PotentialTitleSpec("Super Pinball II: The Amazing Odyssey", "Super Nintendo Entertainment System", "snes", "no", "yes", "yes", "Snes9x", "retroarch_rmp", "l", "r", "down", "untested", "Meldac SNES sequel; absent from manifest."),
    PotentialTitleSpec("Battle Pinball (SFC)", "Super Nintendo Entertainment System", "snes", "no", "yes", "yes", "Snes9x", "retroarch_rmp", "l", "r", "down", "untested", "Banpresto Compati Hero SFC pinball; absent from manifest."),
    PotentialTitleSpec("Time Cruise (TG16)", "NEC TurboGrafx-16", "tg16", "no", "yes", "yes", "Mednafen SuperGrafx", "retroarch_rmp", "left", "a", "down", "untested", "Face/Telenet TG16 pinball; absent from One saUCE TG16 manifest."),
    PotentialTitleSpec("Casino Games (SMS - Pinball Table)", "Sega Master System", "mastersystem", "no", "yes", "yes", "Genesis Plus GX", "retroarch_rmp", "left", "b", "down", "untested", "Compile-developed SMS cart includes full pinball table."),
    PotentialTitleSpec("Mega Pinball Fantasies (2026 Beta)", "Sega Genesis", "genesis", "no", "yes", "yes", "Genesis Plus GX", "retroarch_rmp", "left", "b", "down", "untested", "Nov 2026 homebrew conversion of Amiga Pinball Fantasies (~5 MB ROM)."),
    PotentialTitleSpec("Mega Pinball Fantasies (2026 Beta)", "Sega CD", "segacd", "no", "yes", "yes", "PicoDrive", "retroarch_rmp", "left", "b", "down", "untested", "Nov 2026 Mega-CD edition with CD audio + Sega CD co-processor physics; upgrades Sega CD -> has_titles."),
    PotentialTitleSpec("Getaway: High Speed II (GB)", "Nintendo Game Boy", "gb", "no", "yes", "yes", "Gambatte", "retroarch_rmp", "left", "a", "down", "untested", "Williams GB port; absent from GB manifest."),
    PotentialTitleSpec("Hero Shuugou!! Pinball Party (GB)", "Nintendo Game Boy", "gb", "no", "yes", "yes", "Gambatte", "retroarch_rmp", "left", "a", "down", "untested", "Jaleco Super Bikkuriman/Compati GB pinball."),
    PotentialTitleSpec("Super Robot Pinball (GBC)", "Nintendo Game Boy Color", "gbc", "no", "yes", "yes", "Gambatte", "retroarch_rmp", "left", "a", "down", "untested", "Jupiter/Banpresto GBC pinball; uses same core engine as Pokemon Pinball."),
    PotentialTitleSpec("Dream Pinball 3D (NDS)", "Nintendo DS", "nds", "no", "yes", "yes", "DraStic (One saUCE) / melonDS (LU)", "standalone_or_rmp", "l", "r", "down", "untested", "SouthPeak/TopWare NDS pinball compilation."),
    PotentialTitleSpec("Flipper Critters (NDS)", "Nintendo DS", "nds", "no", "yes", "yes", "DraStic (One saUCE) / melonDS (LU)", "standalone_or_rmp", "l", "r", "down", "untested", "Zen Studios NDS adventure pinball."),
    PotentialTitleSpec("Pinball Pulse: The Ancients Beckon (DSiWare)", "Nintendo DS", "nds", "no", "no", "yes", "melonDS / DraStic", "standalone_or_rmp", "l", "r", "down", "untested", "Fuse Games DSiWare release; verify DSiWare NAND support."),
    # Sony PlayStation (unindexed pack in One saUCE v2, supported in R-Cade)
    PotentialTitleSpec("Pro Pinball: The Web (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "SonyPlaystation pack is unindexed in games_manifest.json.gz."),
    PotentialTitleSpec("Pro Pinball: Timeshock! (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "SonyPlaystation pack is unindexed in games_manifest.json.gz."),
    PotentialTitleSpec("Pro Pinball: Big Race USA (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "SonyPlaystation pack is unindexed in games_manifest.json.gz."),
    PotentialTitleSpec("Pro Pinball: Fantastic Journey (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "SonyPlaystation pack is unindexed in games_manifest.json.gz."),
    PotentialTitleSpec("Extreme Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "left", "b", "a", "untested", "D-Pad=L Flipper, X(B=0)=R Flipper, L1/R1=Nudge, Circle(A=8)=Plunger."),
    PotentialTitleSpec("True Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "left", "y", "a", "untested", "Prefer USA NTSC-U ISO. Left=L Flipper, Square(Y=1)=R Flipper, L1/R1=Nudge, Circle(A=8)=Plunger."),
    PotentialTitleSpec("Hyper 3D Pinball / Tilt! (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "PSX DataCenter SLPS-00395: L1/R1=Flippers, L2/R2=Shake, Down=Plunger."),
    PotentialTitleSpec("Worms Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "Team17 PS1 spinoff table."),
    PotentialTitleSpec("KISS Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "L1/R1 flippers, D-Pad Up directions for table shake/nudge."),
    PotentialTitleSpec("Austin Powers Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "L1/R1 flippers, D-Pad Up directions for table shake/nudge."),
    PotentialTitleSpec("Patriotic Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "Budget Wildfire/XS Games PS1 pinball."),
    PotentialTitleSpec("Power Rangers Zeo: Full Tilt Battle Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "Bandai PS1 licensed pinball."),
    PotentialTitleSpec("ParanoiaScape (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "Screaming Mad George horror pinball (JP)."),
    PotentialTitleSpec("Kyutenkai: Fantastic Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "TechnoSoleil arcade/magical pinball (JP/EU)."),
    PotentialTitleSpec("Dragon Beat: Legend of Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "Taito fantasy RPG pinball (JP)."),
    PotentialTitleSpec("Power Pinball / Golden Logres (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "SUCCESS Corp. PS1 pinball."),
    PotentialTitleSpec("Simple 1500 Series Vol. 11: The Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "D3 Publisher Simple 1500 budget pinball."),
    PotentialTitleSpec("Elemental Pinball (PS1)", "Sony PlayStation", "psx", "unindexed_pack", "yes", "yes", "PCSX-ReARMed", "retroarch_rmp", "l", "r", "down", "untested", "Budget PAL/US Wildfire-engine pinball."),
    PotentialTitleSpec("Lucy Shot", "Sharp X68000", "x68000", "no", "yes", "yes", "PX68K", "retroarch_rmp", "left", "right", "down", "untested", "Notable Sharp X68000 pinball release; watch PX68K L2 menu collision."),
    # Panasonic 3DO, Dreamcast & PSP
    PotentialTitleSpec("Real Pinball (3DO)", "Panasonic 3DO", "3do", "no", "yes", "yes", "Opera", "retroarch_rmp", "l", "r", "down", "untested", "Panasonic/Japanese 3DO pinball release."),
    PotentialTitleSpec("PaTaank! (3DO)", "Panasonic 3DO", "3do", "no", "yes", "yes", "Opera", "retroarch_rmp", "l", "r", "down", "untested", "First-person pinball inside the ball; PF Magic."),
    PotentialTitleSpec("Neo Golden Logres (Dreamcast)", "Sega Dreamcast", "dreamcast", "unindexed_pack", "yes", "yes", "Flycast", "standalone_or_rmp", "l2", "r2", "down", "untested", "SUCCESS Corp. Japanese Dreamcast pinball."),
    PotentialTitleSpec("Pro Pinball Trilogy (Dreamcast Unreleased Proto)", "Sega Dreamcast", "dreamcast", "unindexed_pack", "yes", "yes", "Flycast", "standalone_or_rmp", "l2", "r2", "down", "untested", "Cancelled/prototype Dreamcast port."),
    PotentialTitleSpec("Pinball Hall of Fame: The Gottlieb Collection (PSP)", "Sony PSP", "psp", "unindexed_pack", "yes", "yes", "PPSSPP", "standalone_or_rmp", "l", "r", "down", "untested", "Check RK3328 PPSSPP framerate."),
    PotentialTitleSpec("Pinball Hall of Fame: The Williams Collection (PSP)", "Sony PSP", "psp", "unindexed_pack", "yes", "yes", "PPSSPP", "standalone_or_rmp", "l", "r", "down", "untested", "Check RK3328 PPSSPP framerate."),
    PotentialTitleSpec("Pinball Dreams (PSP Mini)", "Sony PSP Minis", "pspminis", "unindexed_pack", "yes", "yes", "PPSSPP", "standalone_or_rmp", "l", "r", "down", "untested", "Lightweight PSP Mini port of Amiga classic."),
    PotentialTitleSpec("Pinball Fantasies (PSP Mini)", "Sony PSP Minis", "pspminis", "unindexed_pack", "yes", "yes", "PPSSPP", "standalone_or_rmp", "l", "r", "down", "untested", "Lightweight PSP Mini port of Amiga classic."),
    # Legends Unchained (R-Cade) ONLY playable/marginal systems
    PotentialTitleSpec("Digital Pinball: Last Gladiators (Saturn)", "Sega Saturn", "segasaturn", "no", "no", "yes", "Yabause / Beetle Saturn", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only. Heavy on RK3328."),
    PotentialTitleSpec("Digital Pinball: Last Gladiators Ver. 9.7 (Saturn)", "Sega Saturn", "segasaturn", "no", "no", "yes", "Yabause / Beetle Saturn", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only. Revised Saturn edition."),
    PotentialTitleSpec("Digital Pinball: Necronomicon (Saturn)", "Sega Saturn", "segasaturn", "no", "no", "yes", "Yabause / Beetle Saturn", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only. Heavy on RK3328."),
    PotentialTitleSpec("Pinball Graffiti (Saturn)", "Sega Saturn", "segasaturn", "no", "no", "yes", "Yabause / Beetle Saturn", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only; Coconuts Japan Saturn release."),
    PotentialTitleSpec("True Pinball (Saturn)", "Sega Saturn", "segasaturn", "no", "no", "yes", "Yabause / Beetle Saturn", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only; European Saturn port."),
    PotentialTitleSpec("Hyper 3-D Pinball / Tilt! (Saturn)", "Sega Saturn", "segasaturn", "no", "no", "yes", "Yabause / Beetle Saturn", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only."),
    PotentialTitleSpec("Kyutenkai: Fantastic Pinball (Saturn)", "Sega Saturn", "segasaturn", "no", "no", "yes", "Yabause / Beetle Saturn", "retroarch_rmp", "l", "r", "down", "untested", "Legends Unchained only; Japanese Saturn port."),
    PotentialTitleSpec("Raster Blaster (Apple II)", "Apple II", "apple2", "no", "yes", "yes", "LinApple / AppleWin", "standalone_or_rmp", "LShift", "RShift", "Space", "untested", "BudgeCo 1981 Apple II pinball; One saUCE uses lr-applewin, LU uses LinApple."),
    PotentialTitleSpec("Pinball Construction Set (Apple II)", "Apple II", "apple2", "no", "yes", "yes", "LinApple / AppleWin", "standalone_or_rmp", "LShift", "RShift", "Space", "untested", "Bill Budge classic; One saUCE lr-applewin / LU LinApple."),
    PotentialTitleSpec("David's Midnight Magic (Apple II)", "Apple II", "apple2", "no", "yes", "yes", "LinApple / AppleWin", "standalone_or_rmp", "LShift", "RShift", "Space", "untested", "Broderbund Apple II classic."),
    PotentialTitleSpec("Video Pinball (BBC Micro)", "BBC Micro", "bbcmicro", "no", "no", "yes", "b-em / MAME", "retroarch_rmp", "left", "b", "down", "untested", "R-Cade bbcmicro system (1988)."),
    PotentialTitleSpec("Micro Ball (BBC Micro)", "BBC Micro", "bbcmicro", "no", "no", "yes", "b-em / MAME", "retroarch_rmp", "left", "b", "down", "untested", "R-Cade bbcmicro system (1987)."),
    PotentialTitleSpec("Crystal Caliburn (Classic Mac)", "Classic Macintosh", "macintosh", "no", "no", "yes", "BasiliskII / Mini vMac", "standalone_config", "LShift", "RShift", "Space", "untested", "LittleWing classic 68k Mac pinball (R-Cade macintosh)."),
    PotentialTitleSpec("Loony Labyrinth (Classic Mac)", "Classic Macintosh", "macintosh", "no", "no", "yes", "BasiliskII / Mini vMac", "standalone_config", "LShift", "RShift", "Space", "untested", "LittleWing classic 68k Mac pinball (R-Cade macintosh)."),
    PotentialTitleSpec("Tristan (Classic Mac)", "Classic Macintosh", "macintosh", "no", "no", "yes", "BasiliskII / Mini vMac", "standalone_config", "LShift", "RShift", "Space", "untested", "LittleWing debut 68k Mac pinball (R-Cade macintosh)."),
    PotentialTitleSpec("Eight Ball Deluxe (Classic Mac)", "Classic Macintosh", "macintosh", "no", "no", "yes", "BasiliskII / Mini vMac", "standalone_config", "LShift", "RShift", "Space", "untested", "LittleWing / Amtex licensed Bally table (R-Cade macintosh)."),
    PotentialTitleSpec("Pinball Magic (Atari ST)", "Atari ST", "atarist", "no", "yes", "yes", "Hatari", "retroarch_rmp", "left", "b", "down", "untested", "Loriciels Atari ST pinball; absent from manifest."),
    PotentialTitleSpec("Obsession (Atari STe)", "Atari ST", "atarist", "no", "yes", "yes", "Hatari", "retroarch_rmp", "l", "r", "down", "untested", "Unique Development STe pinball; absent from manifest."),
    PotentialTitleSpec("Advanced Pinball Simulator (ZX Spectrum)", "Sinclair ZX Spectrum", "zxspectrum", "no", "yes", "yes", "fuse", "retroarch_rmp", "left", "b", "down", "untested", "ZX Spectrum pack exists in One saUCE, title absent from manifest."),
    # High-spec R-Cade / RetroArch systems (unsupported on RK3328 Gamer Pro puck)
    PotentialTitleSpec("Akira: Psycho Ball (PS2)", "Sony PlayStation 2", "ps2", "no", "no", "yes", "PCSX2 / AetherSX2", "standalone_config", "l1", "r1", "down", "untested", "Unsupported on RK3328 puck; tracked for non-RK3328 R-Cade/RetroArch completeness."),
    PotentialTitleSpec("Flipnic: Ultimate Pinball (PS2)", "Sony PlayStation 2", "ps2", "no", "no", "yes", "PCSX2 / AetherSX2", "standalone_config", "l1", "r1", "down", "untested", "Unsupported on RK3328 puck; tracked for non-RK3328 R-Cade/RetroArch completeness."),
    PotentialTitleSpec("Pinball Hall of Fame: The Gottlieb Collection (PS2)", "Sony PlayStation 2", "ps2", "no", "no", "yes", "PCSX2 / AetherSX2", "standalone_config", "l1", "r1", "down", "untested", "Unsupported on RK3328 puck; PSP version exists for lightweight boards."),
    PotentialTitleSpec("Pinball Hall of Fame: The Williams Collection (PS2)", "Sony PlayStation 2", "ps2", "no", "no", "yes", "PCSX2 / AetherSX2", "standalone_config", "l1", "r1", "down", "untested", "Unsupported on RK3328 puck; PSP version exists for lightweight boards."),
    PotentialTitleSpec("Play It! Pinball (PS2)", "Sony PlayStation 2", "ps2", "no", "no", "yes", "PCSX2 / AetherSX2", "standalone_config", "l1", "r1", "down", "untested", "Unsupported on RK3328 puck; Europe/Budget PS2 release."),
    PotentialTitleSpec("Pinball Fun (PS2)", "Sony PlayStation 2", "ps2", "no", "no", "yes", "PCSX2 / AetherSX2", "standalone_config", "l1", "r1", "down", "untested", "Unsupported on RK3328 puck; PAL budget PS2 release."),
    PotentialTitleSpec("Pinball Hall of Fame: The Gottlieb Collection (GameCube)", "Nintendo GameCube", "gc", "no", "no", "yes", "Dolphin", "standalone_config", "l", "r", "down", "untested", "Unsupported on RK3328 puck; tracked for R-Cade Rock5B/x86 completeness."),
    # Resolved from 17 previously needs_audit systems (16 -> has_titles, 30 entries)
    PotentialTitleSpec("Pinball Wizard (Apple IIgs)", "Apple IIgs", "apple2gs", "no", "no", "yes", "GSplus", "standalone_config", "LShift", "RShift", "Space", "untested", "1987 native 16-bit IIgs prototype by ERE Informatique / Accolade (leaked 1991)."),
    PotentialTitleSpec("Arcade Fever 128", "Commodore 128", "c128", "no", "yes", "yes", "VICE x128", "retroarch_rmp", "left", "b", "down", "untested", "Modern native C128 homebrew pinball (itch.io / codebiters); C128 also runs C64 pinball."),
    PotentialTitleSpec("Pinball (Commodore Plus/4)", "Commodore Plus/4", "cplus", "no", "yes", "yes", "VICE xplus4", "retroarch_rmp", "left", "b", "down", "untested", "1984 C16/Plus/4 release (Robtek / Pacific Tri Micro; converted from C64 Pinball 9)."),
    PotentialTitleSpec("Flipper (Commodore Plus/4)", "Commodore Plus/4", "cplus", "no", "yes", "yes", "VICE xplus4", "retroarch_rmp", "left", "b", "down", "untested", "1980s C16/Plus/4 16K tape release (Mikronika / Puhasoft)."),
    PotentialTitleSpec("Pinball Hall of Fame: The Gottlieb Collection (Wii)", "Nintendo Wii / Wii U", "wii", "no", "no", "yes", "Dolphin / Cemu", "standalone_config", "l", "r", "down", "untested", "2006 Wii release (FarSight / Crave). Unsupported on RK3328."),
    PotentialTitleSpec("Pinball Hall of Fame: The Williams Collection (Wii)", "Nintendo Wii / Wii U", "wii", "no", "no", "yes", "Dolphin / Cemu", "standalone_config", "l", "r", "down", "untested", "2008 Wii release (FarSight / Crave; 10 classic tables). Unsupported on RK3328."),
    PotentialTitleSpec("Zen Pinball 2 (Wii U)", "Nintendo Wii / Wii U", "wii", "no", "no", "yes", "Dolphin / Cemu", "standalone_config", "l", "r", "down", "untested", "2013 Wii U eShop release (Zen Studios). Unsupported on RK3328."),
    PotentialTitleSpec("Mile High Pinball (N-Gage)", "Nokia N-Gage", "misc", "no", "yes", "no", "EKA2L1", "standalone_config", "left", "b", "down", "untested", "2005 Ideaworks3D / Nokia (80+ stacked boards). Unsupported on RK3328."),
    PotentialTitleSpec("9-Ball Pinball (Palm OS)", "Palm OS", "palm", "no", "no", "yes", "Mu", "retroarch_rmp", "left", "b", "down", "untested", "2001 LandWare billiards-themed Palm OS pinball."),
    PotentialTitleSpec("Bounty Hunter 2099 Pinball (Palm OS)", "Palm OS", "palm", "no", "no", "yes", "Mu", "retroarch_rmp", "left", "b", "down", "untested", "2002 Gameloft sci-fi Palm OS pinball."),
    PotentialTitleSpec("Extra Pinball (Sharp X1)", "Sharp X1", "x1", "no", "yes", "yes", "xmil", "retroarch_rmp", "left", "b", "down", "untested", "1980s Sharp X1 release; supported via lr-xmil."),
    PotentialTitleSpec("Pinball (Sharp X1)", "Sharp X1", "x1", "no", "yes", "yes", "xmil", "retroarch_rmp", "left", "b", "down", "untested", "1980s Sharp X1 release; supported via lr-xmil."),
    PotentialTitleSpec("Pinball (ZX81)", "Sinclair ZX81", "zx81", "no", "yes", "yes", "EightyOne", "retroarch_rmp", "left", "b", "down", "untested", "1982 Timex Computer Corp. ZX81 release; supported via lr-81."),
    PotentialTitleSpec("Pinball 2 (ZX81)", "Sinclair ZX81", "zx81", "no", "yes", "yes", "EightyOne", "retroarch_rmp", "left", "b", "down", "untested", "1980s Timex ZX81 sequel; supported via lr-81."),
    PotentialTitleSpec("Flipper Slipper (Spectravideo)", "Spectravideo", "spectravideo", "no", "no", "yes", "blueMSX", "retroarch_rmp", "left", "b", "down", "untested", "1983 SVI-318/SVI-328 cartridge (Serial SD291C; MAME svi318_cart)."),
    PotentialTitleSpec("Pinball (CoCo / Dragon 32)", "Tandy Color Computer / Dragon 32", "coco", "no", "no", "yes", "XRoar", "standalone_config", "left", "b", "down", "untested", "1980s Radio Shack CoCo cartridge & Dragon 32 release."),
    PotentialTitleSpec("Pinball Factory (CoCo)", "Tandy Color Computer / Dragon 32", "coco", "no", "no", "yes", "XRoar", "standalone_config", "left", "b", "down", "untested", "1987 MichTron Pinball Construction Set-style builder/player."),
    PotentialTitleSpec("TRS-80 Pinball (Model I)", "Tandy TRS-80", "trs-80", "no", "no", "yes", "MAME / sdltrs", "standalone_config", "left", "b", "down", "untested", "1978 Paul Kafoure / CLOAD Model I pinball."),
    PotentialTitleSpec("Paddle Pinball (TRS-80)", "Tandy TRS-80", "trs-80", "no", "no", "yes", "MAME / sdltrs", "standalone_config", "left", "b", "down", "untested", "1980s Radio Shack TRS-80 Model I/III cassette."),
    PotentialTitleSpec("Cobra Pinball (Oric)", "Tangerine Oric", "oric", "no", "no", "yes", "Oricutron", "standalone_config", "left", "b", "down", "untested", "1984/1985 Cobra Soft / ARG Informatique (Oric-1 / Atmos)."),
    PotentialTitleSpec("Flipper (Oric)", "Tangerine Oric", "oric", "no", "no", "yes", "Oricutron", "standalone_config", "left", "b", "down", "untested", "1984 Oric-1 / Atmos pinball (oric.org #119)."),
    PotentialTitleSpec("Macadam Bumper (Oric)", "Tangerine Oric", "oric", "no", "no", "yes", "Oricutron", "standalone_config", "left", "b", "down", "untested", "1985 ERE Informatique table editor & player (Oric-1 / Atmos)."),
    PotentialTitleSpec("Flipper (Thomson MO5)", "Thomson MO5", "thomson", "no", "yes", "yes", "Theodore", "retroarch_rmp", "left", "b", "down", "untested", "1984 Loriciels 100% machine-code Thomson MO5 pinball."),
    PotentialTitleSpec("Macadam Bumper (Thomson MO5)", "Thomson MO5", "thomson", "no", "yes", "yes", "Theodore", "retroarch_rmp", "left", "b", "down", "untested", "1985 ERE Informatique pinball for Thomson MO5."),
    PotentialTitleSpec("Flipper (Thomson TO7)", "Thomson TO7", "thomson", "no", "yes", "yes", "Theodore", "retroarch_rmp", "left", "b", "down", "untested", "1984 Loriciels pinball for Thomson TO7."),
    PotentialTitleSpec("Macadam Bumper (Thomson TO7)", "Thomson TO7", "thomson", "no", "yes", "yes", "Theodore", "retroarch_rmp", "left", "b", "down", "untested", "1985 ERE Informatique pinball for Thomson TO7."),
    PotentialTitleSpec("Macadam Bumper (Thomson TO8)", "Thomson TO8", "thomson", "no", "yes", "yes", "Theodore", "retroarch_rmp", "left", "b", "down", "untested", "1985 ERE Informatique pinball for Thomson TO8 / MO6."),
    PotentialTitleSpec("Micro Pinball (TI-99/4A)", "TI 99", "ti99", "no", "yes", "yes", "ti99sim", "retroarch_rmp", "left", "b", "down", "untested", "1980s classic TI-99/4A single-table pinball."),
    PotentialTitleSpec("Micro Pinball II (TI-99/4A)", "TI 99", "ti99", "no", "yes", "yes", "ti99sim", "retroarch_rmp", "left", "b", "down", "untested", "1980s classic TI-99/4A sequel."),
    PotentialTitleSpec("Pinball 99 (TI-99/4A)", "TI 99", "ti99", "no", "yes", "yes", "ti99sim", "retroarch_rmp", "left", "b", "down", "untested", "2022 Rasmus Moustgaard homebrew (requires 32K RAM expansion)."),
    # Native Linux / PortMaster (PinPuck #G-25 scope, cross-referenced in catalog)
    PotentialTitleSpec("Space Cadet Pinball (Native SDL2)", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "SpaceCadetPinball (SDL2)", "sdl2_gptokeyb", "LShift", "RShift", "Space", "untested", "PinPuck Phase 2A target; BYO PINBALL.DAT."),
    PotentialTitleSpec("Full Tilt! Pinball Native (Space Cadet / Dragon's Keep / Skulduggery)", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "Excelsies/FullTiltPinball-Native", "sdl2_gptokeyb", "LShift", "RShift", "Space", "untested", "3 Full Tilt tables from SpaceCadetPinball fork; BYO data."),
    PotentialTitleSpec("Nova Pinball (LÖVE2D)", "Native Linux / PortMaster", "love", "no", "yes", "yes", "LÖVE2D (PortMaster aarch64)", "sdl2_gptokeyb", "L", "R", "Down", "untested", "PinPuck Phase 2B freeware port."),
    PotentialTitleSpec("Skullyard Pinball", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "PortMaster aarch64", "sdl2_gptokeyb", "L", "R", "Down", "untested", "PinPuck Phase 2B; BYO free itch.io assets."),
    PotentialTitleSpec("Grow,Seed!Pinball", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "PortMaster aarch64", "sdl2_gptokeyb", "L", "R", "Down", "untested", "PortMaster aarch64 release (rtr: true)."),
    PotentialTitleSpec("Demolition Dome", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "PortMaster aarch64", "sdl2_gptokeyb", "L", "R", "Down", "untested", "PortMaster aarch64 pinball-arena action (rtr: true)."),
    PotentialTitleSpec("Pinball Disc Room", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "Godot FRT 3.2.3", "sdl2_gptokeyb", "L", "R", "Down", "untested", "Requires FRT 3.2.3 runtime; GLES 2.0 check needed on Mali-450."),
    PotentialTitleSpec("Pinball Crush", "Native Linux / PortMaster", "ports", "no", "yes", "yes", "Godot 4.3 + Weston", "sdl2_gptokeyb", "L", "R", "Down", "untested", "Godot 4.3 requires GLES 3.0+; likely incompatible on Mali-450."),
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
    """Build all catalog entries and the complete system support matrix from upstream_snapshots.json."""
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
        lu_supported = (
            rule.in_legends_unchained_override
            if rule and rule.in_legends_unchained_override is not None
            else ("yes" if rcade_id in rcade_set or collection in ("Commodore Amiga",) else "no")
        )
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
                mapping_status="planned" if mech in ("retroarch_rmp", "standalone_or_rmp") else "standalone_config",
                mapping_test_status="untested",
                compatibility_test_status="untested",
                input_device_class=rule.input_device_class if rule else "standard_gamepad",
                keyboard_keypad_audit_flag=rule.keyboard_keypad_audit_flag if rule else "none",
                alu_panel_mapping_strategy=rule.alu_panel_mapping_strategy if rule else "not_applicable",
                emulator_vkbd_support=rule.emulator_vkbd_support if rule else "none_known",
                vkbd_or_keypad_hotkey_note=rule.vkbd_or_keypad_hotkey_note if rule else "",
                notes=rule.notes if rule else "",
            )
        )

    for pot in NON_MANIFEST_POTENTIAL_TITLES:
        rule = SYSTEM_RULES.get(pot.system)
        mapping_status = (
            "planned"
            if pot.mapping_mechanism in ("retroarch_rmp", "standalone_or_rmp")
            else "native_sdl2"
            if pot.mapping_mechanism == "sdl2_gptokeyb"
            else "standalone_config"
        )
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
                mapping_status=mapping_status,
                mapping_test_status="untested",
                compatibility_test_status=pot.compatibility_test_status,
                input_device_class=rule.input_device_class if rule else "standard_gamepad",
                keyboard_keypad_audit_flag=rule.keyboard_keypad_audit_flag if rule else "none",
                alu_panel_mapping_strategy=rule.alu_panel_mapping_strategy if rule else "not_applicable",
                emulator_vkbd_support=rule.emulator_vkbd_support if rule else "none_known",
                vkbd_or_keypad_hotkey_note=rule.vkbd_or_keypad_hotkey_note if rule else "",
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

    def _add_system_row(col_name: str, pack_key: str) -> None:
        rule = SYSTEM_RULES[col_name]
        rcade_id = rule.rcade_system_id or _slugify(col_name)
        in_os = rule.in_onesauce_v2_override or ("yes" if pack_key else "no")
        in_lu = rule.in_legends_unchained_override or ("yes" if rcade_id in rcade_set else "unknown_or_no")
        all_systems[col_name] = {
            "system": col_name,
            "onesauce_pack_key": pack_key,
            "rcade_system_id": rcade_id,
            "in_onesauce_v2": in_os,
            "in_legends_unchained": in_lu,
            "onesauce_core": rule.onesauce_core,
            "legends_unchained_core": rule.legends_unchained_core,
            "preferred_core_or_engine": rule.preferred_core,
            "rk3328_viability": rule.rk3328_viability,
            "mapping_mechanism": rule.mapping_mechanism,
            "pinball_catalog_status": rule.pinball_catalog_status,
            "manifest_pinball_count": "0",
            "potential_pinball_count": "0",
            "input_device_class": rule.input_device_class,
            "keyboard_keypad_audit_flag": rule.keyboard_keypad_audit_flag,
            "alu_panel_mapping_strategy": rule.alu_panel_mapping_strategy,
            "emulator_vkbd_support": rule.emulator_vkbd_support,
            "vkbd_or_keypad_hotkey_note": rule.vkbd_or_keypad_hotkey_note,
        }

    for pack_key, col_name in sorted(snapshot["onesauce_pack_mappings"].items()):
        _add_system_row(col_name, pack_key)

    for extra_sys in SYSTEM_RULES:
        if extra_sys not in all_systems:
            _add_system_row(extra_sys, "")

    for entry in entries:
        row = all_systems.get(entry.system)
        if row is None:
            continue
        key = "manifest_pinball_count" if entry.in_onesauce_manifest == "yes" else "potential_pinball_count"
        row[key] = str(int(row[key]) + 1)

    for row in all_systems.values():
        if int(row["manifest_pinball_count"]) + int(row["potential_pinball_count"]) > 0:
            row["pinball_catalog_status"] = "has_titles"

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
    doublecheck_sys_count = sum(1 for r in system_rows if r["keyboard_keypad_audit_flag"] == "doublecheck_required")
    lines = [
        "# PinSauce Master Pinball Catalog & Compatibility Database",
        "",
        f"- **Total Catalog Entries:** {len(entries)} ({manifest_count} One saUCE v2 Manifest + {potential_count} Non-Manifest / Potential / Native)",
        f"- **Total Emulatable Systems Covered:** {len(system_rows)} (`0` TBD rows; `{doublecheck_sys_count}` `doublecheck_required` computer/keypad systems)",
        "- **Region Policy (`NTSC_FIRST_WITH_PAL_FALLBACK`):** Avoid PAL whenever an official NTSC build exists; use PAL only as fallback or for PAL-only releases, and record PAL alternatives alongside NTSC picks.",
        "- **Test Status Key:** `untested` | `pass` / `playable` | `slow` | `fail` / `incompatible`",
        "- **CSV / JSON Sources:** `data/pinball_master_catalog.csv`, `data/pinball_master_catalog.json`, `data/system_support_matrix.csv`",
        "",
        "## Critical Core Hotkey Collisions & Computer/Keypad Flags",
        "",
        "- **PX68K (`Sharp X68000`):** Verified `L2 - Menu` in `px68k_libretro.so` collides with Gamer Pro Lower-Left Flipper (`L2`); move core menu off `L2` before enabling `L2` flipper.",
        "- **FreeIntv (`Mattel Intellivision`):** Verified `L/R` Mini-Keypad and `LT/RT` Clear/Enter collide with `L1/R1` bump and `L2/R2` flippers; move Mini-Keypad toggle to a top-panel button.",
        "- **Atari800 (`Atari 800` / `5200`):** `OPTION` defaults onto `L1`; unbind `OPTION` off `L1`. Note `atari800_libretro.so` on `K:\\` uses `.rmp` `Virtual keyboard` binding (no `atari800_vkbd_enabled` `.opt` key).",
        "- **blueMSX (`ColecoVision` / `MSX` / `Spectravideo`):** Coleco keypad `1-8` binds over `X/Y/R/L/R2/L2`; One saUCE uses `Gearcoleco` (`Keypad 0..9` RetroPad descriptors, no VKBD) and `fMSX` primarily.",
        "- **Amiga (`PUAE 2021`) & MS-DOS (`DOSBox-pure`):** Future playtest pass needed for video aspect ratio, mouse-vs-joystick toggles, and multi-key combos.",
        "",
        "## Golden 12-Game First-Test Smoke Suite",
        "",
        "| # | Title | System (Core) | What It Validates |",
        "|---:|---|---|---|",
        "| 1 | Pokemon Pinball - Ruby & Sapphire | GBA (`mGBA`) | `Left(6)` + `A(8)` flippers (`L2/R2`) + `L(10)/R(11)` tilt (`L1/R1`, proves `b5` hotkey fix) |",
        "| 2 | Pinball Advance | GBA (`mGBA`) | Pass 5 `Left(6)` + `B(0)` flippers & plunger + `L/R` nudge |",
        "| 3 | Pinball Dreams | SNES (`Snes9x`) | Boot Config 1 `Left(6)` + `A(8)` flippers + `L/R` nudge + `Down` plunger |",
        "| 4 | Sonic Spinball | Genesis (`Genesis Plus GX`) | Genesis `A(Y=1)` + `B(0)` independent flippers (`L2/R2`) |",
        "| 5 | Devil's Crush | TG16 (`Mednafen SuperGrafx`) | Remap dir `Mednafen SuperGrafx`, `Left(6)` + `A(8)` flippers, `B(0)` nudge |",
        "| 6 | High Speed | NES (`FCEUmm`) | `Left(6)` + `A(8)` flippers + `B(0)`/`Select(2)` shake (`L1/R1`) |",
        "| 7 | Video Pinball | Atari 2600 (`Stella`) | `Left(6)` + `Right(7)` flippers + `Down` plunger + `Fire(0)` nudge |",
        "| 8 | Super Pinball Action (`spbactn`) / Grand Cross (`gcpinbal`) | MAME (`MAME 2003-Plus`) | 4-button side pinball layout (`L2/R2` lower + `L1/R1` upper flippers) |",
        "| 9 | Bomb Bee (`bombbee`) / Cutie Q (`cutieq`) | MAME (`MAME 2003-Plus`) | Trackball `P1_DIAL` active + `L2/R2` digital `Left(6)/Right(7)` holds |",
        "| 10 | PinballFantasies_v3.0_AGA_NTSC_2025.lha (+ CD32 PAL alt) | Amiga / CD32 (`PUAE 2021`) | NTSC-first AGA `.opt` keyboard mapper vs PAL CD32 native joypad triggers |",
        "| 11 | David's Midnight Magic | C64 (`VICE x64`) | `VICE x64` `.opt` Black-Knight-style `Z`/`Slash` Magic Save magnets on `L1/R1` |",
        "| 12 | Hyper 3D Pinball / Extreme Pinball (PS1) + Epic Pinball (DOS) | PS1 (`PCSX-ReARMed`) / MS-DOS (`DOSBox-pure`) | PS1 4-button `L1/R1+L2/R2` mapping and DOSBox-Pure `.rmp` Custom Keyboard Bindings |",
        "",
        "## System Support Summary (All Emulatable Systems)",
        "",
        "| System | One saUCE v2 | LU (R-Cade) | One saUCE Core | LU Core | RK3328 Viability | Input Class | KB/Keypad Audit | VKBD / Keypad Support | Mapping | Catalog Status | Manifest | Potential |",
        "|---|---|---|---|---|---|---|---|---|---|---|---:|---:|",
    ]
    for row in system_rows:
        lines.append(
            f"| {row['system']} | {row['in_onesauce_v2']} | {row['in_legends_unchained']} | "
            f"{row['onesauce_core']} | {row['legends_unchained_core']} | `{row['rk3328_viability']}` | "
            f"`{row['input_device_class']}` | `{row['keyboard_keypad_audit_flag']}` | `{row['emulator_vkbd_support']}` | "
            f"`{row['mapping_mechanism']}` | `{row['pinball_catalog_status']}` | "
            f"{row['manifest_pinball_count']} | {row['potential_pinball_count']} |"
        )

    lines.extend([
        "",
        "## Full Title & Test Tracking Table",
        "",
        "| Game ID | Title | System | Manifest | One saUCE | LU (R-Cade) | Core / Engine | Flippers (L / R / Plunger) | Input Class | KB/Keypad Audit | Mapping Status | Mapping Test | Compat Test |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ])
    for e in entries:
        flip = f"`{e.native_left_flipper}` / `{e.native_right_flipper}` / `{e.native_plunger}`"
        lines.append(
            f"| `{e.game_id}` | {e.title} | {e.system} | {e.in_onesauce_manifest} | "
            f"{e.onesauce_supported} | {e.legends_unchained_supported} | {e.preferred_core_or_engine} | "
            f"{flip} | `{e.input_device_class}` | `{e.keyboard_keypad_audit_flag}` | "
            f"`{e.mapping_status}` | `{e.mapping_test_status}` | `{e.compatibility_test_status}` |"
        )
    catalog_md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
