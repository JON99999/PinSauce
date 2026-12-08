# PinSauce Master Pinball Catalog & Compatibility Database

- **Total Catalog Entries:** 184 (131 One saUCE v2 Manifest + 53 Non-Manifest / Potential / Native)
- **Test Status Key:** `untested` | `pass` / `playable` | `slow` | `fail` / `incompatible`
- **CSV / JSON Sources:** `data/pinball_master_catalog.csv`, `data/pinball_master_catalog.json`, `data/system_support_matrix.csv`

## System Support Summary (Pinball-Active Systems)

| System | One saUCE v2 | Legends Unchained | Core / Engine | Mapping | Manifest | Potential |
|---|---|---|---|---|---:|---:|
| Amstrad CPC | yes | yes | Caprice32 | `retroarch_rmp` | 6 | 0 |
| Amstrad GX4000 | yes | yes | Caprice32 | `retroarch_rmp` | 1 | 0 |
| Apple II | no | yes | LinApple / AppleWin | `standalone_config` | 0 | 3 |
| Atari 2600 | yes | yes | Stella | `retroarch_rmp` | 3 | 0 |
| Atari 800 | yes | yes | Atari800 | `retroarch_rmp` | 10 | 0 |
| Atari Jaguar | no | yes | Virtual Jaguar | `retroarch_rmp` | 0 | 2 |
| Atari Lynx | yes | yes | Handy | `retroarch_rmp` | 1 | 0 |
| Atari ST | yes | yes | Hatari | `retroarch_rmp` | 0 | 2 |
| ColecoVision | yes | yes | blueMSX | `retroarch_rmp` | 1 | 0 |
| Commodore 64 | yes | yes | VICE x64 | `retroarch_rmp` | 4 | 0 |
| Commodore Amiga | yes | yes | Amiberry (standalone) / PUAE | `amiberry_or_rmp` | 22 | 1 |
| Commodore Amiga CD32 | yes | yes | Amiberry (standalone) / PUAE | `amiberry_or_rmp` | 6 | 0 |
| Commodore CDTV | yes | yes | Amiberry (standalone) / PUAE | `amiberry_or_rmp` | 1 | 0 |
| Fairchild Channel F | yes | yes | FreeChaF | `retroarch_rmp` | 1 | 0 |
| Magnavox Odyssey 2 | yes | yes | O2EM | `retroarch_rmp` | 1 | 0 |
| MAME | yes | yes | FinalBurn Neo / MAME 2003-Plus | `retroarch_rmp` | 10 | 4 |
| Mattel Intellivision | yes | yes | FreeIntv | `retroarch_rmp` | 1 | 0 |
| Microsoft MS-DOS | yes | yes | DOSBox-Pure / DOSBox-X | `dosbox_or_rmp` | 0 | 12 |
| Microsoft MSX | yes | yes | blueMSX | `retroarch_rmp` | 1 | 0 |
| Native Linux / PortMaster | yes | yes | SDL2 / LÖVE2D / gl4es | `sdl2_gptokeyb` | 0 | 11 |
| NEC PC Engine | yes | yes | Beetle PCE Fast | `retroarch_rmp` | 1 | 0 |
| NEC PC-8801 | yes | yes | QUASI88 | `retroarch_rmp` | 4 | 0 |
| NEC PC-9801 | yes | yes | Neko Project II Kai | `retroarch_rmp` | 5 | 0 |
| NEC TurboGrafx-16 | yes | yes | Beetle PCE Fast | `retroarch_rmp` | 2 | 1 |
| Nintendo DS | yes | yes | DeSmuME / MelonDS | `retroarch_rmp` | 1 | 0 |
| Nintendo Entertainment System | yes | yes | FCEUmm | `retroarch_rmp` | 4 | 0 |
| Nintendo Famicom | yes | yes | FCEUmm | `retroarch_rmp` | 1 | 0 |
| Nintendo Famicom Disk System | yes | yes | FCEUmm | `retroarch_rmp` | 2 | 0 |
| Nintendo Game Boy | yes | yes | Gambatte | `retroarch_rmp` | 3 | 0 |
| Nintendo Game Boy Advance | yes | yes | mGBA | `retroarch_rmp` | 11 | 0 |
| Nintendo Game Boy Color | yes | yes | Gambatte | `retroarch_rmp` | 5 | 0 |
| Nintendo Pokemon Mini | yes | yes | PokeMini | `retroarch_rmp` | 1 | 0 |
| Nintendo Virtual Boy | yes | yes | Beetle VB | `retroarch_rmp` | 2 | 0 |
| Panasonic 3DO | yes | yes | Opera | `retroarch_rmp` | 1 | 0 |
| Sega Dreamcast | yes | yes | Flycast | `retroarch_rmp` | 0 | 1 |
| Sega Game Gear | yes | yes | Genesis Plus GX | `retroarch_rmp` | 3 | 0 |
| Sega Genesis | yes | yes | Genesis Plus GX | `retroarch_rmp` | 7 | 0 |
| Sega Master System | yes | yes | Genesis Plus GX | `retroarch_rmp` | 1 | 0 |
| Sega Saturn | no | yes | Yabause / Beetle Saturn | `retroarch_rmp` | 0 | 3 |
| Sega SG-1000 | yes | yes | Genesis Plus GX | `retroarch_rmp` | 1 | 0 |
| Sharp X68000 | yes | yes | PX68k | `retroarch_rmp` | 2 | 0 |
| Sinclair ZX Spectrum | yes | yes | Fuse | `retroarch_rmp` | 0 | 1 |
| Sony PlayStation | yes | yes | PCSX-ReARMed | `retroarch_rmp` | 0 | 7 |
| Sony PSP | yes | yes | PPSSPP | `retroarch_rmp` | 0 | 2 |
| Sony PSP Minis | yes | yes | PPSSPP | `retroarch_rmp` | 0 | 2 |
| Super Nintendo Entertainment System | yes | yes | Snes9x | `retroarch_rmp` | 5 | 1 |

## Full Title & Test Tracking Table

| Game ID | Title | System | Manifest | One saUCE | LU (R-Cade) | Core / Engine | Flippers (L / R / Plunger) | Mapping Status | Mapping Test | Compat Test |
|---|---|---|---|---|---|---|---|---|---|---|
| `amstrad_cpc_advanced_pinball_simulator` | Advanced Pinball Simulator | Amstrad CPC | yes | yes | yes | Caprice32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_cpc_cobra_pinball` | Cobra Pinball | Amstrad CPC | yes | yes | yes | Caprice32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_cpc_pinball_magic` | Pinball Magic | Amstrad CPC | yes | yes | yes | Caprice32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_cpc_pinball_wizard` | Pinball Wizard | Amstrad CPC | yes | yes | yes | Caprice32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_cpc_soccer_pinball` | Soccer Pinball | Amstrad CPC | yes | yes | yes | Caprice32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_cpc_time_scanner` | Time Scanner | Amstrad CPC | yes | yes | yes | Caprice32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_gx4000_super_pinball_magic` | Super Pinball Magic | Amstrad GX4000 | yes | yes | yes | Caprice32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `apple_ii_david_s_midnight_magic_apple_ii` | David's Midnight Magic (Apple II) | Apple II | no | no | yes | LinApple / AppleWin | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `apple_ii_pinball_construction_set_apple_i` | Pinball Construction Set (Apple II) | Apple II | no | no | yes | LinApple / AppleWin | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `apple_ii_raster_blaster_apple_ii` | Raster Blaster (Apple II) | Apple II | no | no | yes | LinApple / AppleWin | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `atari_2600_bumper_bash` | Bumper Bash | Atari 2600 | yes | yes | yes | Stella | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `atari_2600_midnight_magic` | Midnight Magic | Atari 2600 | yes | yes | yes | Stella | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `atari_2600_video_pinball` | Video Pinball | Atari 2600 | yes | yes | yes | Stella | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `atari_800_advanced_pinball_simulator_cr_mr` | Advanced Pinball Simulator[cr Mr.Bacardi][k-file] | Atari 800 | yes | yes | yes | Atari800 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `atari_800_crazy_kicker_pinball_created_wit` | Crazy Kicker Pinball[created with PCS][k-file] | Atari 800 | yes | yes | yes | Atari800 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `atari_800_david_s_midnight_magic_2_h_homes` | David's Midnight Magic 2[h Homesoft][k-file] | Atari 800 | yes | yes | yes | Atari800 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `atari_800_david_s_midnight_magic_k_file` | David's Midnight Magic[k-file] | Atari 800 | yes | yes | yes | Atari800 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `atari_800_durtle_pinball_created_with_pcs` | Durtle Pinball[created with PCS][k-file] | Atari 800 | yes | yes | yes | Atari800 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `atari_800_galactic_pinball_created_with_pc` | Galactic Pinball[created with PCS][k-file] | Atari 800 | yes | yes | yes | Atari800 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `atari_800_ion_power_pinball_created_with_p` | Ion Power Pinball[created with PCS][k-file] | Atari 800 | yes | yes | yes | Atari800 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `atari_800_night_mission_pinball` | Night Mission Pinball | Atari 800 | yes | yes | yes | Atari800 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `atari_800_pinball_3_k_file` | Pinball 3[k-file] | Atari 800 | yes | yes | yes | Atari800 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `atari_800_pinball_monster_a_made_with_pcs` | Pinball Monster[a][made with PCS][k-file] | Atari 800 | yes | yes | yes | Atari800 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `atari_jaguar_pinball_fantasies_jaguar` | Pinball Fantasies (Jaguar) | Atari Jaguar | no | no | yes | Virtual Jaguar | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `atari_jaguar_ruiner_pinball_jaguar` | Ruiner Pinball (Jaguar) | Atari Jaguar | no | no | yes | Virtual Jaguar | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `atari_lynx_pinball_jam` | Pinball Jam | Atari Lynx | yes | yes | yes | Handy | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `atari_st_obsession_atari_ste` | Obsession (Atari STe) | Atari ST | no | yes | yes | Hatari | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `atari_st_pinball_magic_atari_st` | Pinball Magic (Atari ST) | Atari ST | no | yes | yes | Hatari | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `colecovision_flipper_slipper` | Flipper Slipper | ColecoVision | yes | yes | yes | blueMSX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_64_3_d_pinball_pinball_power` | 3-D Pinball - Pinball Power | Commodore 64 | yes | yes | yes | VICE x64 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_64_david_s_midnight_magic` | David's Midnight Magic | Commodore 64 | yes | yes | yes | VICE x64 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_64_pinball_spectacular` | Pinball Spectacular | Commodore 64 | yes | yes | yes | VICE x64 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_64_soccer_pinball` | Soccer Pinball | Commodore 64 | yes | yes | yes | VICE x64 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_amiga_obsession_v1_1_2199` | Obsession_v1.1_2199 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballbraindamage_v1_0_aga` | PinballBrainDamage_v1.0_AGA | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballdreams_v1_7_0377` | PinballDreams_v1.7_0377 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballdreams_v1_7_ntsc` | PinballDreams_v1.7_NTSC | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballfantasies_v3_0_0025` | PinballFantasies_v3.0_0025 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballfantasies_v3_0_aga_0047` | PinballFantasies_v3.0_AGA_0047 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballfantasies_v3_0_aga_chip_0` | PinballFantasies_v3.0_AGA_Chip_0047 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballfantasies_v3_0_aga_ntsc_2` | PinballFantasies_v3.0_AGA_NTSC_2025 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballfantasies_v3_0_aga_ntsc_c` | PinballFantasies_v3.0_AGA_NTSC_Chip_2025 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballhazard_v1_1` | PinballHazard_v1.1 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballillusions_v2_2_aga_0710` | PinballIllusions_v2.2_AGA_0710 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballmagic_v1_1_2003` | PinballMagic_v1.1_2003 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballmania_v1_4_aga_0896` | PinballMania_v1.4_AGA_0896 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballprelude_v1_2_2114` | PinballPrelude_v1.2_2114 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballprelude_v1_2_aga_2327` | PinballPrelude_v1.2_AGA_2327 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballwizard_v1_0` | PinballWizard_v1.0 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballwizard_v1_0_prerelease` | PinballWizard_v1.0_Prerelease | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_powerpinball_v1_1` | PowerPinball_v1.1 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_quicksilverpinball_v1_2` | QuicksilverPinball_v1.2 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_soccerpinball_v1_2_2522` | SoccerPinball_v1.2_2522 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_thomasthetankenginepinball_v1_2` | ThomasTheTankEnginePinball_v1.2_AGA_2629 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_ultimatepinballquest_v1_01` | UltimatePinballQuest_v1.01 | Commodore Amiga | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_slam_tilt_amiga_aga` | Slam Tilt (Amiga AGA) | Commodore Amiga | no | yes | yes | Amiberry / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_pinballfantasies_v2_7_cd32` | PinballFantasies_v2.7_CD32 | Commodore Amiga CD32 | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_pinballfantasies_v2_7_cd32_chip` | PinballFantasies_v2.7_CD32_Chip | Commodore Amiga CD32 | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_pinballfantasies_v3_0_cd32` | PinballFantasies_v3.0_CD32 | Commodore Amiga CD32 | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_pinballfantasies_v3_0_cd32_chip` | PinballFantasies_v3.0_CD32_Chip | Commodore Amiga CD32 | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_pinballillusions_v2_2_cd32` | PinballIllusions_v2.2_CD32 | Commodore Amiga CD32 | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_thomasthetankenginepinball_v1_2` | ThomasTheTankEnginePinball_v1.2_CD32 | Commodore Amiga CD32 | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_cdtv_powerpinball_v1_1_cdtv` | PowerPinball_v1.1_CDTV | Commodore CDTV | yes | yes | yes | Amiberry (standalone) / PUAE | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `fairchild_channel__pinball_challenge` | Pinball Challenge | Fairchild Channel F | yes | yes | yes | FreeChaF | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `magnavox_odyssey_2_pinball` | Pinball | Magnavox Odyssey 2 | yes | yes | yes | O2EM | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `mame_bombbee` | bombbee | MAME | yes | yes | yes | FinalBurn Neo / MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_cutieq` | cutieq | MAME | yes | yes | yes | FinalBurn Neo / MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_gcpinbal` | gcpinbal | MAME | yes | yes | yes | FinalBurn Neo / MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_geebeeg` | geebeeg | MAME | yes | yes | yes | FinalBurn Neo / MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_hotpinbl` | hotpinbl | MAME | yes | yes | yes | FinalBurn Neo / MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_pbaction` | pbaction | MAME | yes | yes | yes | FinalBurn Neo / MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_pinbo` | pinbo | MAME | yes | yes | yes | FinalBurn Neo / MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_spbactn` | spbactn | MAME | yes | yes | yes | FinalBurn Neo / MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_speedbal` | speedbal | MAME | yes | yes | yes | FinalBurn Neo / MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_vspinbal` | vspinbal | MAME | yes | yes | yes | FinalBurn Neo / MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_hyperball_arcade` | Hyperball (Arcade) | MAME | no | yes | yes | MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_panic_road_arcade` | Panic Road (Arcade) | MAME | no | yes | yes | MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_time_scanner_arcade` | Time Scanner (Arcade) | MAME | no | yes | yes | MAME 2003-Plus / FBNeo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_video_pinball_arcade` | Video Pinball (Arcade) | MAME | no | yes | yes | MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mattel_intellivisi_pinball` | Pinball | Mattel Intellivision | yes | yes | yes | FreeIntv | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `microsoft_ms_dos_3_d_ultra_pinball` | 3-D Ultra Pinball | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_epic_pinball` | Epic Pinball | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pinball_dreams_dos` | Pinball Dreams (DOS) | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Down` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pinball_fantasies_dos` | Pinball Fantasies (DOS) | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Down` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pinball_illusions_dos` | Pinball Illusions (DOS) | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Down` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pinball_mania_dos` | Pinball Mania (DOS) | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Down` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pro_pinball_big_race_usa` | Pro Pinball: Big Race USA | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Enter` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pro_pinball_fantastic_journey` | Pro Pinball: Fantastic Journey | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Enter` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pro_pinball_the_web` | Pro Pinball: The Web | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Enter` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pro_pinball_timeshock` | Pro Pinball: Timeshock! | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Enter` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_psycho_pinball_dos` | Psycho Pinball (DOS) | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Down` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_silverball` | Silverball | Microsoft MS-DOS | no | yes | yes | DOSBox-Pure / DOSBox-X | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `microsoft_msx_flipper_slipper` | Flipper Slipper | Microsoft MSX | yes | yes | yes | blueMSX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `native_linux_portm_botbreak` | Botbreak | Native Linux / PortMaster | no | no | yes | PortMaster armhf | `L` / `R` / `Down` | `native_sdl2` | `untested` | `untested` |
| `native_linux_portm_demolition_dome` | Demolition Dome | Native Linux / PortMaster | no | yes | yes | PortMaster aarch64 | `L` / `R` / `Down` | `native_sdl2` | `untested` | `untested` |
| `native_linux_portm_emilia_pinball_tux_professor_gnu` | Emilia Pinball (Tux / Professor / GNU / HURD) | Native Linux / PortMaster | no | yes | yes | adoptware/pinball + gl4es | `LShift` / `RShift` / `Enter` | `native_sdl2` | `untested` | `untested` |
| `native_linux_portm_full_tilt_pinball_native_space_c` | Full Tilt! Pinball Native (Space Cadet / Dragon's Keep / Skulduggery) | Native Linux / PortMaster | no | yes | yes | Excelsies/FullTiltPinball-Native | `LShift` / `RShift` / `Space` | `native_sdl2` | `untested` | `untested` |
| `native_linux_portm_grow_seed_pinball` | Grow,Seed!Pinball | Native Linux / PortMaster | no | yes | yes | PortMaster aarch64 | `L` / `R` / `Down` | `native_sdl2` | `untested` | `untested` |
| `native_linux_portm_nova_pinball_l_ve2d` | Nova Pinball (LÖVE2D) | Native Linux / PortMaster | no | yes | yes | LÖVE2D (PortMaster aarch64) | `L` / `R` / `Down` | `native_sdl2` | `untested` | `untested` |
| `native_linux_portm_pinball_crush` | Pinball Crush | Native Linux / PortMaster | no | yes | yes | Godot 4.3 + Weston | `L` / `R` / `Down` | `native_sdl2` | `untested` | `untested` |
| `native_linux_portm_pinball_disc_room` | Pinball Disc Room | Native Linux / PortMaster | no | yes | yes | Godot FRT 3.2.3 | `L` / `R` / `Down` | `native_sdl2` | `untested` | `untested` |
| `native_linux_portm_skullyard_pinball` | Skullyard Pinball | Native Linux / PortMaster | no | yes | yes | PortMaster aarch64 | `L` / `R` / `Down` | `native_sdl2` | `untested` | `untested` |
| `native_linux_portm_space_cadet_pinball_native_sdl2` | Space Cadet Pinball (Native SDL2) | Native Linux / PortMaster | no | yes | yes | SpaceCadetPinball (SDL2) | `LShift` / `RShift` / `Space` | `native_sdl2` | `untested` | `untested` |
| `native_linux_portm_vpx_standalone_mesa_llvmpipe_dia` | VPX Standalone + Mesa llvmpipe Diagnostic Harness | Native Linux / PortMaster | no | yes | yes | vpinball + llvmpipe (sw GLES3) | `LShift` / `RShift` / `Enter` | `native_sdl2` | `untested` | `untested` |
| `nec_pc_engine_super_metal_crusher` | Super Metal Crusher | NEC PC Engine | yes | yes | yes | Beetle PCE Fast | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_8801_david_s_midnight_magic` | David's Midnight Magic | NEC PC-8801 | yes | yes | yes | QUASI88 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_8801_light_flipper` | Light Flipper | NEC PC-8801 | yes | yes | yes | QUASI88 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_8801_pinball_construction_set` | Pinball Construction Set | NEC PC-8801 | yes | yes | yes | QUASI88 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_8801_pinball_land` | Pinball Land | NEC PC-8801 | yes | yes | yes | QUASI88 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_9801_robo_crush_2` | Robo Crush 2 | NEC PC-9801 | yes | yes | yes | Neko Project II Kai | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_9801_robo_crush_2_2` | Robo Crush 2 | NEC PC-9801 | yes | yes | yes | Neko Project II Kai | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_9801_robo_crush_2_3` | Robo Crush 2 | NEC PC-9801 | yes | yes | yes | Neko Project II Kai | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_9801_robo_crush_98` | Robo Crush 98 | NEC PC-9801 | yes | yes | yes | Neko Project II Kai | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_9801_robo_crush_98_2` | Robo Crush 98 | NEC PC-9801 | yes | yes | yes | Neko Project II Kai | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_turbografx_16_alien_crush` | Alien Crush | NEC TurboGrafx-16 | yes | yes | yes | Beetle PCE Fast | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nec_turbografx_16_devil_s_crush` | Devil's Crush | NEC TurboGrafx-16 | yes | yes | yes | Beetle PCE Fast | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nec_turbografx_16_time_cruise` | Time Cruise | NEC TurboGrafx-16 | no | yes | yes | Beetle PCE Fast | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_ds_metroid_prime_pinball` | Metroid Prime Pinball | Nintendo DS | yes | yes | yes | DeSmuME / MelonDS | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_entertain_high_speed` | High Speed | Nintendo Entertainment System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_entertain_pinball` | Pinball | Nintendo Entertainment System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_entertain_pinball_quest` | Pinball Quest | Nintendo Entertainment System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_entertain_rollerball` | Rollerball | Nintendo Entertainment System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_famicom_super_pinball` | Super Pinball | Nintendo Famicom | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_famicom_d_fairy_pinball_yousei_tachi_no_pi` | Fairy Pinball - Yousei Tachi no Pinball | Nintendo Famicom Disk System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_famicom_d_pinball` | Pinball | Nintendo Famicom Disk System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy_kirby_s_pinball_land` | Kirby's Pinball Land | Nintendo Game Boy | yes | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy_pinball_revenge_of_the_gator` | Pinball - Revenge of the 'Gator | Nintendo Game Boy | yes | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy_pinball_dreams` | Pinball Dreams | Nintendo Game Boy | yes | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__combo_pack_sonic_advance_sonic_p` | Combo Pack - Sonic Advance + Sonic Pinball Party | Nintendo Game Boy Advance | yes | yes | yes | mGBA | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__hardcore_pinball` | Hardcore Pinball | Nintendo Game Boy Advance | yes | yes | yes | mGBA | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__mario_pinball_land` | Mario Pinball Land | Nintendo Game Boy Advance | yes | yes | yes | mGBA | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__muppet_pinball_mayhem` | Muppet Pinball Mayhem | Nintendo Game Boy Advance | yes | yes | yes | mGBA | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__pac_man_pinball_advance` | Pac-Man Pinball Advance | Nintendo Game Boy Advance | yes | yes | yes | mGBA | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__pinball_advance` | Pinball Advance | Nintendo Game Boy Advance | yes | yes | yes | mGBA | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__pinball_challenge_deluxe` | Pinball Challenge Deluxe | Nintendo Game Boy Advance | yes | yes | yes | mGBA | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__pinball_of_the_dead_the` | Pinball of the Dead, The | Nintendo Game Boy Advance | yes | yes | yes | mGBA | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__pinball_tycoon` | Pinball Tycoon | Nintendo Game Boy Advance | yes | yes | yes | mGBA | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__pokemon_pinball_ruby_sapphire` | Pokemon Pinball - Ruby & Sapphire | Nintendo Game Boy Advance | yes | yes | yes | mGBA | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__sonic_pinball_party` | Sonic Pinball Party | Nintendo Game Boy Advance | yes | yes | yes | mGBA | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__3_d_ultra_pinball_thrillride` | 3-D Ultra Pinball - Thrillride | Nintendo Game Boy Color | yes | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__hollywood_pinball` | Hollywood Pinball | Nintendo Game Boy Color | yes | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__little_mermaid_ii_the_pinball_fr` | Little Mermaid II, The - Pinball Frenzy | Nintendo Game Boy Color | yes | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__microsoft_pinball_arcade` | Microsoft Pinball Arcade | Nintendo Game Boy Color | yes | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy__pokemon_pinball` | Pokemon Pinball | Nintendo Game Boy Color | yes | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_pokemon_m_pokemon_pinball_mini` | Pokemon Pinball Mini | Nintendo Pokemon Mini | yes | yes | yes | PokeMini | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_virtual_b_galactic_pinball` | Galactic Pinball | Nintendo Virtual Boy | yes | yes | yes | Beetle VB | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_virtual_b_space_pinball` | Space Pinball | Nintendo Virtual Boy | yes | yes | yes | Beetle VB | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `panasonic_3do_battle_pinball` | Battle Pinball | Panasonic 3DO | yes | yes | yes | Opera | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sega_dreamcast_pro_pinball_trilogy_dreamcast` | Pro Pinball Trilogy (Dreamcast) | Sega Dreamcast | unindexed_pack | yes | yes | Flycast | `l2` / `r2` / `down` | `planned` | `untested` | `untested` |
| `sega_game_gear_pinball_dreams` | Pinball Dreams | Sega Game Gear | yes | yes | yes | Genesis Plus GX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sega_game_gear_sonic_spinball` | Sonic Spinball | Sega Game Gear | yes | yes | yes | Genesis Plus GX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sega_game_gear_wizard_pinball` | Wizard Pinball | Sega Game Gear | yes | yes | yes | Genesis Plus GX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sega_genesis_crue_ball_heavy_metal_pinball` | Crue Ball - Heavy Metal Pinball | Sega Genesis | yes | yes | yes | Genesis Plus GX | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `sega_genesis_dragon_s_fury` | Dragon's Fury | Sega Genesis | yes | yes | yes | Genesis Plus GX | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `sega_genesis_dragon_s_revenge` | Dragon's Revenge | Sega Genesis | yes | yes | yes | Genesis Plus GX | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `sega_genesis_psycho_pinball` | Psycho Pinball | Sega Genesis | yes | yes | yes | Genesis Plus GX | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `sega_genesis_sonic_spinball` | Sonic Spinball | Sega Genesis | yes | yes | yes | Genesis Plus GX | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `sega_genesis_virtual_pinball` | Virtual Pinball | Sega Genesis | yes | yes | yes | Genesis Plus GX | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `sega_genesis_williams_arcade_s_greatest_hits` | Williams Arcade's Greatest Hits | Sega Genesis | yes | yes | yes | Genesis Plus GX | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `sega_master_system_sonic_spinball` | Sonic Spinball | Sega Master System | yes | yes | yes | Genesis Plus GX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sega_saturn_digital_pinball_last_gladiators` | Digital Pinball: Last Gladiators (Saturn) | Sega Saturn | no | no | yes | Yabause / Beetle Saturn | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sega_saturn_digital_pinball_necronomicon_sat` | Digital Pinball: Necronomicon (Saturn) | Sega Saturn | no | no | yes | Yabause / Beetle Saturn | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sega_saturn_hyper_3_d_pinball_saturn` | Hyper 3-D Pinball (Saturn) | Sega Saturn | no | no | yes | Yabause / Beetle Saturn | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sega_sg_1000_sega_flipper` | Sega Flipper | Sega SG-1000 | yes | yes | yes | Genesis Plus GX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sharp_x68000_pinball_pinball` | Pinball Pinball | Sharp X68000 | yes | yes | yes | PX68k | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `sharp_x68000_pinball_p` | Pinball[p] | Sharp X68000 | yes | yes | yes | PX68k | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `sinclair_zx_spectr_advanced_pinball_simulator_zx_sp` | Advanced Pinball Simulator (ZX Spectrum) | Sinclair ZX Spectrum | no | yes | yes | Fuse | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_austin_powers_pinball_ps1` | Austin Powers Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_kiss_pinball_ps1` | KISS Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_pro_pinball_big_race_usa_ps1` | Pro Pinball: Big Race USA (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_pro_pinball_fantastic_journey_ps` | Pro Pinball: Fantastic Journey (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_pro_pinball_timeshock_ps1` | Pro Pinball: Timeshock! (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_true_pinball_ps1` | True Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_williams_arcade_s_greatest_hits` | Williams Arcade's Greatest Hits (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_psp_pinball_hall_of_fame_the_gottlie` | Pinball Hall of Fame: The Gottlieb Collection (PSP) | Sony PSP | unindexed_pack | yes | yes | PPSSPP | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_psp_pinball_hall_of_fame_the_william` | Pinball Hall of Fame: The Williams Collection (PSP) | Sony PSP | unindexed_pack | yes | yes | PPSSPP | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_psp_minis_pinball_dreams_psp_mini` | Pinball Dreams (PSP Mini) | Sony PSP Minis | unindexed_pack | yes | yes | PPSSPP | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_psp_minis_pinball_fantasies_psp_mini` | Pinball Fantasies (PSP Mini) | Sony PSP Minis | unindexed_pack | yes | yes | PPSSPP | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_arcade_s_greatest_hits` | Arcade's Greatest Hits | Super Nintendo Entertainment System | yes | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_arcade_s_greatest_hits_the_atari` | Arcade's Greatest Hits - The Atari Collection 1 | Super Nintendo Entertainment System | yes | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_pinball_dreams` | Pinball Dreams | Super Nintendo Entertainment System | yes | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_pinball_fantasies` | Pinball Fantasies | Super Nintendo Entertainment System | yes | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_super_pinball_behind_the_mask` | Super Pinball - Behind the Mask | Super Nintendo Entertainment System | yes | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_jaki_crush` | Jaki Crush | Super Nintendo Entertainment System | no | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
