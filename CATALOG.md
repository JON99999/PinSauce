# PinSauce Master Pinball Catalog & Compatibility Database

- **Total Catalog Entries:** 278 (131 One saUCE v2 Manifest + 147 Non-Manifest / Potential / Native)
- **Total Emulatable Systems Covered:** 113 (`0` TBD rows)
- **Test Status Key:** `untested` | `pass` / `playable` | `slow` | `fail` / `incompatible`
- **CSV / JSON Sources:** `data/pinball_master_catalog.csv`, `data/pinball_master_catalog.json`, `data/system_support_matrix.csv`

## System Support Summary (All Emulatable Systems)

| System | One saUCE v2 | LU (R-Cade) | One saUCE Core | LU Core | RK3328 Viability | Mapping | Catalog Status | Manifest | Potential |
|---|---|---|---|---|---|---|---|---:|---:|
| Acorn Archimedes / Adventure Game Studio / ResidualVM | no | yes | none | AGS / ResidualVM / ScummVM | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Amstrad CPC | yes | yes | lr-cap32 | Caprice32 | `native_playable` | `retroarch_rmp` | `has_titles` | 6 | 0 |
| Amstrad GX4000 | yes | yes | lr-cap32 | Caprice32 | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 0 |
| Apple II | yes | yes | lr-applewin | LinApple / MAME Apple II | `native_playable` | `standalone_or_rmp` | `has_titles` | 0 | 3 |
| Apple IIgs | no | yes | none | GSplus / MAME | `native_playable` | `standalone_config` | `has_titles` | 0 | 1 |
| Atari 2600 | yes | yes | lr-stella2014 / lr-stella | Stella | `native_playable` | `retroarch_rmp` | `has_titles` | 3 | 0 |
| Atari 5200 | yes | yes | lr-a5200 / lr-atari800 | a5200 / Atari800 | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Atari 7800 | yes | yes | lr-prosystem | ProSystem | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 1 |
| Atari 800 | yes | yes | lr-atari800 | Atari800 | `native_playable` | `retroarch_rmp` | `has_titles` | 10 | 0 |
| Atari Jaguar | yes | yes | bigpemu (standalone) | Virtual Jaguar / BigPEmu | `marginal` | `standalone_or_rmp` | `has_titles` | 0 | 2 |
| Atari Jaguar CD | yes | yes | bigpemu (standalone) | Virtual Jaguar / BigPEmu | `marginal` | `standalone_config` | `verified_zero_pinball` | 0 | 0 |
| Atari Lynx | yes | yes | lr-handy | Handy | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 0 |
| Atari ST | yes | yes | lr-hatarib / lr-hatari | Hatari | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 2 |
| Bally Astrocade | yes | yes | lr-mess-astrocde | MAME / MESS | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Bandai Wonderswan | yes | yes | lr-mednafen_wswan | Beetle WonderSwan | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Bandai Wonderswan Color | yes | yes | lr-mednafen_wswan | Beetle WonderSwan | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| BBC Micro | no | yes | none | b-em / MAME | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 2 |
| Classic Macintosh | no | yes | none | BasiliskII / Mini vMac | `native_playable` | `standalone_config` | `has_titles` | 0 | 4 |
| ColecoVision | yes | yes | lr-gearcoleco / lr-coolcv / lr-bluemsx | Gearcoleco / blueMSX | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 0 |
| Commodore 128 | yes | yes | lr-vice_x128 | VICE x128 | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 1 |
| Commodore 64 | yes | yes | lr-vice_x64 | VICE x64 | `native_playable` | `retroarch_rmp` | `has_titles` | 4 | 3 |
| Commodore Amiga | yes | yes | lr-puae2021 / lr-uae4arm / amiberry | PUAE / Amiberry | `native_playable` | `amiberry_or_rmp` | `has_titles` | 22 | 2 |
| Commodore Amiga CD32 | yes | yes | lr-puae2021 / lr-uae4arm / amiberry | PUAE / Amiberry | `native_playable` | `amiberry_or_rmp` | `has_titles` | 6 | 0 |
| Commodore CDTV | yes | yes | lr-puae2021 / lr-uae4arm / amiberry | PUAE / Amiberry | `native_playable` | `amiberry_or_rmp` | `has_titles` | 1 | 0 |
| Commodore PET | yes | yes | lr-vice_xpet | VICE xpet | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Commodore Plus/4 | yes | yes | lr-vice_xplus4 | VICE xplus4 | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 2 |
| Commodore VIC-20 | yes | yes | lr-vice_xvic | VICE xvic | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 3 |
| Daphne | yes | yes | hypseus (standalone) | Hypseus Singe / Daphne | `native_playable` | `standalone_config` | `verified_zero_pinball` | 0 | 0 |
| Emerson Arcadia 2001 | yes | yes | lr-mess-arcadia | MESS | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Entex Adventure Vision | yes | yes | lr-mess | MAME / MESS | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Epoch Super Cassette Vision | yes | yes | lr-emuscv | EmuSCV / MAME | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Fairchild Channel F | yes | yes | lr-freechaf | FreeChaF | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 0 |
| GCE Vectrex | yes | yes | lr-vecx | VecX | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 1 |
| Incredible Eagle | yes | no | lr-mjolnir / mjolnir | none | `marginal` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Jukebox | yes | yes | ffplay / mpv (media) | Kodi / MPV | `native_playable` | `non_emulator_media` | `verified_zero_pinball` | 0 | 0 |
| Magnavox Odyssey 2 | yes | yes | lr-o2em | O2EM | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 0 |
| MAME | yes | yes | lr-mame2003_plus / lr-fbneo / advmame | MAME 2003-Plus / FBNeo / MAME | `native_playable` | `retroarch_rmp` | `has_titles` | 10 | 7 |
| Mattel Intellivision | yes | yes | lr-freeintv | FreeIntv | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 0 |
| Microsoft MS-DOS | yes | yes | lr-dosbox_pure | DOSBox-Pure / DOSBox-X | `native_playable` | `dosbox_or_rmp` | `has_titles` | 0 | 12 |
| Microsoft MSX | yes | yes | lr-fmsx | blueMSX / fMSX | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 2 |
| MSX2 / MSX TurboR | yes | yes | lr-fmsx / lr-bluemsx | blueMSX / fMSX | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 2 |
| Native Linux / PortMaster | yes | yes | Native ELF + aarch64/armhf libs + gl4es | PortMaster aarch64 + gptokeyb | `native_playable` | `sdl2_gptokeyb` | `has_titles` | 0 | 11 |
| NEC PC Engine | yes | yes | lr-mednafen_supergrafx | Beetle PCE Fast / Beetle SuperGrafx | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 0 |
| NEC PC Engine-CD | yes | yes | lr-mednafen_supergrafx | Beetle PCE Fast | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| NEC PC-8801 | yes | yes | lr-quasi88 | QUASI88 | `native_playable` | `retroarch_rmp` | `has_titles` | 4 | 0 |
| NEC PC-9801 | yes | yes | lr-np2kai | Neko Project II Kai | `native_playable` | `retroarch_rmp` | `has_titles` | 5 | 0 |
| NEC PC-FX | no | yes | none | Beetle PC-FX | `marginal` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| NEC SuperGrafx | yes | yes | lr-mednafen_supergrafx | Beetle SuperGrafx | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| NEC TurboGrafx-16 | yes | yes | lr-mednafen_supergrafx | Beetle PCE Fast / Beetle SuperGrafx | `native_playable` | `retroarch_rmp` | `has_titles` | 2 | 1 |
| NEC TurboGrafx-CD | yes | yes | lr-mednafen_supergrafx | Beetle PCE Fast | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Nintendo 64 | yes | yes | lr-km_ludicrousn64_xtreme_amped | Mupen64Plus / Parallel N64 | `marginal` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Nintendo 64DD | no | yes | none | Parallel N64 / Mupen64Plus | `marginal` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Nintendo DS | yes | yes | drastic (standalone) | DraStic / melonDS | `marginal` | `standalone_or_rmp` | `has_titles` | 1 | 3 |
| Nintendo Entertainment System | yes | yes | lr-fceumm / lr-nestopia | FCEUmm / Nestopia | `native_playable` | `retroarch_rmp` | `has_titles` | 4 | 2 |
| Nintendo Famicom | yes | yes | lr-fceumm / lr-nestopia | FCEUmm / Nestopia | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 0 |
| Nintendo Famicom Disk System | yes | yes | lr-fceumm / lr-nestopia | FCEUmm / Nestopia | `native_playable` | `retroarch_rmp` | `has_titles` | 2 | 1 |
| Nintendo Game & Watch | yes | yes | lr-gw | gw-libretro | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 1 |
| Nintendo Game Boy | yes | yes | lr-gambatte / lr-mgba | Gambatte / mGBA | `native_playable` | `retroarch_rmp` | `has_titles` | 3 | 2 |
| Nintendo Game Boy Advance | yes | yes | lr-mgba / lr-gambatte / lr-gpsp | mGBA / gpSP | `native_playable` | `retroarch_rmp` | `has_titles` | 11 | 0 |
| Nintendo Game Boy Color | yes | yes | lr-gambatte / lr-mgba | Gambatte / mGBA | `native_playable` | `retroarch_rmp` | `has_titles` | 5 | 1 |
| Nintendo GameCube | no | yes | none | Dolphin (non-RK3328 boards) | `unsupported_on_rk3328` | `standalone_config` | `has_titles` | 0 | 1 |
| Nintendo Pokemon Mini | yes | yes | lr-pokemini | PokeMini | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 0 |
| Nintendo Virtual Boy | yes | yes | lr-vb (Mednafen VB) | Beetle VB | `native_playable` | `retroarch_rmp` | `has_titles` | 2 | 0 |
| Nintendo Wii / Wii U | no | yes | none | Dolphin / Cemu (non-RK3328) | `unsupported_on_rk3328` | `standalone_config` | `has_titles` | 0 | 3 |
| Nokia N-Gage | yes | no | EKA2L1 (n/a on RK3328 One saUCE) | none | `unsupported_on_rk3328` | `standalone_config` | `has_titles` | 0 | 1 |
| OpenBOR | yes | yes | OpenBOR 7142/6330/7612 | OpenBOR | `native_playable` | `standalone_config` | `verified_zero_pinball` | 0 | 0 |
| Palm OS | no | yes | none | Mu (libretro) | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 2 |
| Panasonic 3DO | yes | yes | lr-opera | Opera | `marginal` | `retroarch_rmp` | `has_titles` | 1 | 2 |
| Philips CD-i | yes | yes | lr-same_cdi / lr-cdi2015 | SAME CDi | `marginal` | `retroarch_rmp` | `has_titles` | 0 | 1 |
| PICO-8 | yes | yes | lr-fake08 / lr-retro8 | FAKE-08 / Retro8 / PICO-8 | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 1 |
| PSX Arcade | yes | yes | lr-pcsx_rearmed | PCSX-ReARMed | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| RCA Studio II | yes | yes | lr-mess | MAME / MESS | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| SAM Coupe | no | yes | none | SimCoupe | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Sammy Atomiswave | yes | yes | flycast / lr-flycastvl | Flycast | `marginal` | `standalone_or_rmp` | `verified_zero_pinball` | 0 | 0 |
| ScummVM | yes | yes | lr-scummvm / scummvm | ScummVM | `native_playable` | `standalone_or_rmp` | `verified_zero_pinball` | 0 | 0 |
| Sega 32X | yes | yes | lr-picodrive | PicoDrive | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Sega CD | yes | yes | lr-picodrive | Genesis Plus GX / PicoDrive | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Sega Dreamcast | yes | yes | flycast (standalone) / lr-flycastvl | Flycast (standalone / libretro) | `marginal` | `standalone_or_rmp` | `has_titles` | 0 | 2 |
| Sega Game Gear | yes | yes | lr-genesisplusgx | Genesis Plus GX / Gearsystem | `native_playable` | `retroarch_rmp` | `has_titles` | 3 | 0 |
| Sega Genesis | yes | yes | lr-genesisplusgx / lr-fbneo | Genesis Plus GX / PicoDrive | `native_playable` | `retroarch_rmp` | `has_titles` | 7 | 0 |
| Sega Master System | yes | yes | lr-genesisplusgx | Genesis Plus GX | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 1 |
| Sega Model 2 | yes | yes | lr-m2emu / m2emu | MAME | `marginal` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Sega MSU-MD | yes | yes | lr-genesisplusgx | Genesis Plus GX | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Sega NAOMI | yes | yes | flycast / lr-flycastvl | Flycast | `marginal` | `standalone_or_rmp` | `verified_zero_pinball` | 0 | 0 |
| Sega Saturn | no | yes | none (Yabause dir in appdata only) | Yabause / YabaSanshiro / Beetle Saturn | `marginal` | `retroarch_rmp` | `has_titles` | 0 | 7 |
| Sega SG-1000 | yes | yes | lr-genesisplusgx | Genesis Plus GX / BlueMSX | `native_playable` | `retroarch_rmp` | `has_titles` | 1 | 0 |
| Sega Titan Video | yes | yes | lr-mame / lr-kronos / lr-yabause | MAME / Kronos | `marginal` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Sharp X1 | yes | yes | lr-xmil | X Millennium (xmil) | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 2 |
| Sharp X68000 | yes | yes | lr-px68k / lr-px68k_musashi | PX68K | `native_playable` | `retroarch_rmp` | `has_titles` | 2 | 0 |
| Sinclair ZX Spectrum | yes | yes | lr-fuse | Fuse | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 1 |
| Sinclair ZX81 | yes | yes | lr-81 | EightyOne | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 2 |
| SNK Neo Geo AES | yes | yes | lr-fbneo_neogeo | FBNeo | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| SNK Neo Geo CD | yes | yes | lr-neocd | NeoCD | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| SNK Neo Geo Pocket Color | yes | yes | lr-mednafen_ngp | Beetle NeoPop | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Sony PlayStation | yes | yes | lr-pcsx_rearmed / lr-swanstation | PCSX-ReARMed / DuckStation | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 19 |
| Sony PlayStation 2 | no | yes | none | PCSX2 / AetherSX2 (non-RK3328 boards) | `unsupported_on_rk3328` | `standalone_config` | `has_titles` | 0 | 6 |
| Sony PSP | yes | yes | ppsspp (standalone) | PPSSPP | `marginal` | `standalone_or_rmp` | `has_titles` | 0 | 2 |
| Sony PSP Minis | yes | yes | ppsspp (standalone) | PPSSPP | `native_playable` | `standalone_or_rmp` | `has_titles` | 0 | 2 |
| Spectravideo | no | yes | none | blueMSX | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 1 |
| Super Nintendo Entertainment System | yes | yes | lr-snes9x / lr-supafaust | Snes9x / ChimeraSNES | `native_playable` | `retroarch_rmp` | `has_titles` | 5 | 3 |
| Super Nintendo Project NESted MSU1 | yes | yes | lr-snes9x / lr-supafaust | Snes9x | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Tandy Color Computer / Dragon 32 | no | yes | none | XRoar / MAME | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 2 |
| Tandy TRS-80 | no | yes | none | MAME / sdltrs | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 2 |
| Tangerine Oric | no | yes | none | Oricutron | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 3 |
| Thomson MO5 | yes | yes | lr-theodore | Theodore | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 2 |
| Thomson TO7 | yes | yes | lr-theodore | Theodore | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 2 |
| Thomson TO8 | yes | yes | lr-theodore | Theodore | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 1 |
| TI 99 | yes | yes | lr-ti99sim | ti99sim | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 3 |
| TIC-80 | yes | yes | lr-tic80 | TIC-80 | `native_playable` | `retroarch_rmp` | `has_titles` | 0 | 1 |
| Uzebox | no | yes | none | Uzem | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| VTech CreatiVision | yes | yes | lr-mess | MAME / MESS | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| Watara Supervision | yes | yes | lr-km_potator | Potator | `native_playable` | `retroarch_rmp` | `verified_zero_pinball` | 0 | 0 |
| WoW Action Max | yes | yes | hypseus (standalone) | Hypseus Singe | `native_playable` | `standalone_config` | `verified_zero_pinball` | 0 | 0 |

## Full Title & Test Tracking Table

| Game ID | Title | System | Manifest | One saUCE | LU (R-Cade) | Core / Engine | Flippers (L / R / Plunger) | Mapping Status | Mapping Test | Compat Test |
|---|---|---|---|---|---|---|---|---|---|---|
| `amstrad_cpc_advanced_pinball_simulator` | Advanced Pinball Simulator | Amstrad CPC | yes | yes | yes | cap32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_cpc_cobra_pinball` | Cobra Pinball | Amstrad CPC | yes | yes | yes | cap32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_cpc_pinball_magic` | Pinball Magic | Amstrad CPC | yes | yes | yes | cap32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_cpc_pinball_wizard` | Pinball Wizard | Amstrad CPC | yes | yes | yes | cap32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_cpc_soccer_pinball` | Soccer Pinball | Amstrad CPC | yes | yes | yes | cap32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_cpc_time_scanner` | Time Scanner | Amstrad CPC | yes | yes | yes | cap32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `amstrad_gx4000_super_pinball_magic` | Super Pinball Magic | Amstrad GX4000 | yes | yes | yes | cap32 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `apple_ii_david_s_midnight_magic_apple_ii` | David's Midnight Magic (Apple II) | Apple II | no | yes | yes | LinApple / AppleWin | `LShift` / `RShift` / `Space` | `planned` | `untested` | `untested` |
| `apple_ii_pinball_construction_set_apple_i` | Pinball Construction Set (Apple II) | Apple II | no | yes | yes | LinApple / AppleWin | `LShift` / `RShift` / `Space` | `planned` | `untested` | `untested` |
| `apple_ii_raster_blaster_apple_ii` | Raster Blaster (Apple II) | Apple II | no | yes | yes | LinApple / AppleWin | `LShift` / `RShift` / `Space` | `planned` | `untested` | `untested` |
| `apple_iigs_pinball_wizard_apple_iigs` | Pinball Wizard (Apple IIgs) | Apple IIgs | no | no | yes | GSplus | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `atari_2600_bumper_bash` | Bumper Bash | Atari 2600 | yes | yes | yes | Stella | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `atari_2600_midnight_magic` | Midnight Magic | Atari 2600 | yes | yes | yes | Stella | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `atari_2600_video_pinball` | Video Pinball | Atari 2600 | yes | yes | yes | Stella | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `atari_7800_midnight_magic_atari_7800_note` | Midnight Magic (Atari 7800 Note) | Atari 7800 | no | yes | yes | ProSystem | `left` / `b` / `down` | `planned` | `untested` | `untested` |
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
| `atari_jaguar_pinball_fantasies_atari_jaguar` | Pinball Fantasies (Atari Jaguar) | Atari Jaguar | unindexed_pack | yes | yes | BigPEmu (One saUCE) / Virtual Jaguar (LU) | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `atari_jaguar_ruiner_pinball_atari_jaguar` | Ruiner Pinball (Atari Jaguar) | Atari Jaguar | unindexed_pack | yes | yes | BigPEmu (One saUCE) / Virtual Jaguar (LU) | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `atari_lynx_pinball_jam` | Pinball Jam | Atari Lynx | yes | yes | yes | Handy | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `atari_st_obsession_atari_ste` | Obsession (Atari STe) | Atari ST | no | yes | yes | Hatari | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `atari_st_pinball_magic_atari_st` | Pinball Magic (Atari ST) | Atari ST | no | yes | yes | Hatari | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `bbc_micro_micro_ball_bbc_micro` | Micro Ball (BBC Micro) | BBC Micro | no | no | yes | b-em / MAME | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `bbc_micro_video_pinball_bbc_micro` | Video Pinball (BBC Micro) | BBC Micro | no | no | yes | b-em / MAME | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `classic_macintosh_crystal_caliburn_classic_mac` | Crystal Caliburn (Classic Mac) | Classic Macintosh | no | no | yes | BasiliskII / Mini vMac | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `classic_macintosh_eight_ball_deluxe_classic_mac` | Eight Ball Deluxe (Classic Mac) | Classic Macintosh | no | no | yes | BasiliskII / Mini vMac | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `classic_macintosh_loony_labyrinth_classic_mac` | Loony Labyrinth (Classic Mac) | Classic Macintosh | no | no | yes | BasiliskII / Mini vMac | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `classic_macintosh_tristan_classic_mac` | Tristan (Classic Mac) | Classic Macintosh | no | no | yes | BasiliskII / Mini vMac | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `colecovision_flipper_slipper` | Flipper Slipper | ColecoVision | yes | yes | yes | Gearcoleco | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_128_arcade_fever_128` | Arcade Fever 128 | Commodore 128 | no | yes | yes | VICE x128 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_64_3_d_pinball_pinball_power` | 3-D Pinball - Pinball Power | Commodore 64 | yes | yes | yes | VICE x64 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_64_david_s_midnight_magic` | David's Midnight Magic | Commodore 64 | yes | yes | yes | VICE x64 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_64_pinball_spectacular` | Pinball Spectacular | Commodore 64 | yes | yes | yes | VICE x64 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_64_soccer_pinball` | Soccer Pinball | Commodore 64 | yes | yes | yes | VICE x64 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_64_advanced_pinball_simulator_c64` | Advanced Pinball Simulator (C64) | Commodore 64 | no | yes | yes | VICE x64 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_64_mechanicus_c64` | Mechanicus (C64) | Commodore 64 | no | yes | yes | VICE x64 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_64_slamball_c64` | Slamball (C64) | Commodore 64 | no | yes | yes | VICE x64 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_amiga_obsession_v1_1_2199` | Obsession_v1.1_2199 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballbraindamage_v1_0_aga` | PinballBrainDamage_v1.0_AGA | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballdreams_v1_7_0377` | PinballDreams_v1.7_0377 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballdreams_v1_7_ntsc` | PinballDreams_v1.7_NTSC | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballfantasies_v3_0_0025` | PinballFantasies_v3.0_0025 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballfantasies_v3_0_aga_0047` | PinballFantasies_v3.0_AGA_0047 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballfantasies_v3_0_aga_chip_0` | PinballFantasies_v3.0_AGA_Chip_0047 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballfantasies_v3_0_aga_ntsc_2` | PinballFantasies_v3.0_AGA_NTSC_2025 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballfantasies_v3_0_aga_ntsc_c` | PinballFantasies_v3.0_AGA_NTSC_Chip_2025 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballhazard_v1_1` | PinballHazard_v1.1 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballillusions_v2_2_aga_0710` | PinballIllusions_v2.2_AGA_0710 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballmagic_v1_1_2003` | PinballMagic_v1.1_2003 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballmania_v1_4_aga_0896` | PinballMania_v1.4_AGA_0896 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballprelude_v1_2_2114` | PinballPrelude_v1.2_2114 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballprelude_v1_2_aga_2327` | PinballPrelude_v1.2_AGA_2327 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballwizard_v1_0` | PinballWizard_v1.0 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_pinballwizard_v1_0_prerelease` | PinballWizard_v1.0_Prerelease | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_powerpinball_v1_1` | PowerPinball_v1.1 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_quicksilverpinball_v1_2` | QuicksilverPinball_v1.2 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_soccerpinball_v1_2_2522` | SoccerPinball_v1.2_2522 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_thomasthetankenginepinball_v1_2` | ThomasTheTankEnginePinball_v1.2_AGA_2629 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_ultimatepinballquest_v1_01` | UltimatePinballQuest_v1.01 | Commodore Amiga | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_slam_tilt_amiga_aga` | Slam Tilt (Amiga AGA) | Commodore Amiga | no | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_time_scanner_amiga` | Time Scanner (Amiga) | Commodore Amiga | no | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_pinballfantasies_v2_7_cd32` | PinballFantasies_v2.7_CD32 | Commodore Amiga CD32 | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_pinballfantasies_v2_7_cd32_chip` | PinballFantasies_v2.7_CD32_Chip | Commodore Amiga CD32 | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_pinballfantasies_v3_0_cd32` | PinballFantasies_v3.0_CD32 | Commodore Amiga CD32 | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_pinballfantasies_v3_0_cd32_chip` | PinballFantasies_v3.0_CD32_Chip | Commodore Amiga CD32 | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_pinballillusions_v2_2_cd32` | PinballIllusions_v2.2_CD32 | Commodore Amiga CD32 | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_amiga_cd_thomasthetankenginepinball_v1_2` | ThomasTheTankEnginePinball_v1.2_CD32 | Commodore Amiga CD32 | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_cdtv_powerpinball_v1_1_cdtv` | PowerPinball_v1.1_CDTV | Commodore CDTV | yes | yes | yes | PUAE 2021 / Amiberry | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `commodore_plus_4_flipper_commodore_plus_4` | Flipper (Commodore Plus/4) | Commodore Plus/4 | no | yes | yes | VICE xplus4 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_plus_4_pinball_commodore_plus_4` | Pinball (Commodore Plus/4) | Commodore Plus/4 | no | yes | yes | VICE xplus4 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_vic_20_pinball_commodore_vic_20` | Pinball (Commodore VIC-20) | Commodore VIC-20 | no | yes | yes | VICE xvic | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_vic_20_pinball_spectacular_vic_20` | Pinball Spectacular (VIC-20) | Commodore VIC-20 | no | yes | yes | VICE xvic | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `commodore_vic_20_video_vermin_vic_20` | Video Vermin (VIC-20) | Commodore VIC-20 | no | yes | yes | VICE xvic | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `fairchild_channel__pinball_challenge` | Pinball Challenge | Fairchild Channel F | yes | yes | yes | FreeChaF | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `gce_vectrex_spinball_vectrex` | Spinball (Vectrex) | GCE Vectrex | no | yes | yes | VecX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `magnavox_odyssey_2_pinball` | Pinball | Magnavox Odyssey 2 | yes | yes | yes | O2EM | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `mame_bombbee` | bombbee | MAME | yes | yes | yes | MAME 2003-Plus / FinalBurn Neo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_cutieq` | cutieq | MAME | yes | yes | yes | MAME 2003-Plus / FinalBurn Neo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_gcpinbal` | gcpinbal | MAME | yes | yes | yes | MAME 2003-Plus / FinalBurn Neo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_geebeeg` | geebeeg | MAME | yes | yes | yes | MAME 2003-Plus / FinalBurn Neo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_hotpinbl` | hotpinbl | MAME | yes | yes | yes | MAME 2003-Plus / FinalBurn Neo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_pbaction` | pbaction | MAME | yes | yes | yes | MAME 2003-Plus / FinalBurn Neo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_pinbo` | pinbo | MAME | yes | yes | yes | MAME 2003-Plus / FinalBurn Neo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_spbactn` | spbactn | MAME | yes | yes | yes | MAME 2003-Plus / FinalBurn Neo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_speedbal` | speedbal | MAME | yes | yes | yes | MAME 2003-Plus / FinalBurn Neo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_vspinbal` | vspinbal | MAME | yes | yes | yes | MAME 2003-Plus / FinalBurn Neo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_hyperball_arcade` | Hyperball (Arcade) | MAME | no | yes | yes | MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_music_ball_arcade_proto` | Music Ball (Arcade Proto) | MAME | no | yes | yes | MAME 2003-Plus / MAME | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_panic_road_arcade` | Panic Road (Arcade) | MAME | no | yes | yes | MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_pinball_playchoice_10` | Pinball (PlayChoice-10) | MAME | no | yes | yes | MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_solar_war_arcade_proto` | Solar War (Arcade Proto) | MAME | no | yes | yes | MAME 2003-Plus / MAME | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_time_scanner_arcade` | Time Scanner (Arcade) | MAME | no | yes | yes | MAME 2003-Plus / FinalBurn Neo | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mame_video_pinball_arcade` | Video Pinball (Arcade) | MAME | no | yes | yes | MAME 2003-Plus | `b` / `a` / `y` | `planned` | `untested` | `untested` |
| `mattel_intellivisi_pinball` | Pinball | Mattel Intellivision | yes | yes | yes | FreeIntv | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `microsoft_ms_dos_3_d_ultra_pinball` | 3-D Ultra Pinball | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_epic_pinball` | Epic Pinball | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pinball_dreams_dos` | Pinball Dreams (DOS) | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Down` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pinball_fantasies_dos` | Pinball Fantasies (DOS) | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Down` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pinball_illusions_dos` | Pinball Illusions (DOS) | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Down` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pinball_mania_dos` | Pinball Mania (DOS) | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Down` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pro_pinball_big_race_usa` | Pro Pinball: Big Race USA | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Enter` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pro_pinball_fantastic_journey` | Pro Pinball: Fantastic Journey | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Enter` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pro_pinball_the_web` | Pro Pinball: The Web | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Enter` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_pro_pinball_timeshock` | Pro Pinball: Timeshock! | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Enter` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_psycho_pinball_dos` | Psycho Pinball (DOS) | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Down` | `standalone_config` | `untested` | `untested` |
| `microsoft_ms_dos_silverball` | Silverball | Microsoft MS-DOS | no | yes | yes | DOSBox-pure | `LShift` / `RShift` / `Space` | `standalone_config` | `untested` | `untested` |
| `microsoft_msx_flipper_slipper` | Flipper Slipper | Microsoft MSX | yes | yes | yes | fMSX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `microsoft_msx_pinball_blaster_msx` | Pinball Blaster (MSX) | Microsoft MSX | no | yes | yes | fMSX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `microsoft_msx_rollerball_msx` | Rollerball (MSX) | Microsoft MSX | no | yes | yes | fMSX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `msx2_msx_turbor_fire_ball_msx2` | Fire Ball (MSX2) | MSX2 / MSX TurboR | no | yes | yes | blueMSX / fMSX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `msx2_msx_turbor_rollerball_msx2` | Rollerball (MSX2) | MSX2 / MSX TurboR | no | yes | yes | blueMSX / fMSX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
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
| `nec_pc_engine_super_metal_crusher` | Super Metal Crusher | NEC PC Engine | yes | yes | yes | Mednafen SuperGrafx | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_8801_david_s_midnight_magic` | David's Midnight Magic | NEC PC-8801 | yes | yes | yes | QUASI88 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_8801_light_flipper` | Light Flipper | NEC PC-8801 | yes | yes | yes | QUASI88 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_8801_pinball_construction_set` | Pinball Construction Set | NEC PC-8801 | yes | yes | yes | QUASI88 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_8801_pinball_land` | Pinball Land | NEC PC-8801 | yes | yes | yes | QUASI88 | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_9801_robo_crush_2` | Robo Crush 2 | NEC PC-9801 | yes | yes | yes | Neko Project II kai | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_9801_robo_crush_2_2` | Robo Crush 2 | NEC PC-9801 | yes | yes | yes | Neko Project II kai | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_9801_robo_crush_2_3` | Robo Crush 2 | NEC PC-9801 | yes | yes | yes | Neko Project II kai | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_9801_robo_crush_98` | Robo Crush 98 | NEC PC-9801 | yes | yes | yes | Neko Project II kai | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_pc_9801_robo_crush_98_2` | Robo Crush 98 | NEC PC-9801 | yes | yes | yes | Neko Project II kai | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `nec_turbografx_16_alien_crush` | Alien Crush | NEC TurboGrafx-16 | yes | yes | yes | Mednafen SuperGrafx | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nec_turbografx_16_devil_s_crush` | Devil's Crush | NEC TurboGrafx-16 | yes | yes | yes | Mednafen SuperGrafx | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nec_turbografx_16_time_cruise_tg16` | Time Cruise (TG16) | NEC TurboGrafx-16 | no | yes | yes | Mednafen SuperGrafx | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_ds_metroid_prime_pinball` | Metroid Prime Pinball | Nintendo DS | yes | yes | yes | DraStic (One saUCE) / melonDS (LU) | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_ds_dream_pinball_3d_nds` | Dream Pinball 3D (NDS) | Nintendo DS | no | yes | yes | DraStic (One saUCE) / melonDS (LU) | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_ds_flipper_critters_nds` | Flipper Critters (NDS) | Nintendo DS | no | yes | yes | DraStic (One saUCE) / melonDS (LU) | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_ds_pinball_pulse_the_ancients_becko` | Pinball Pulse: The Ancients Beckon (DSiWare) | Nintendo DS | no | no | yes | melonDS / DraStic | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_entertain_high_speed` | High Speed | Nintendo Entertainment System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_entertain_pinball` | Pinball | Nintendo Entertainment System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_entertain_pinball_quest` | Pinball Quest | Nintendo Entertainment System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_entertain_rollerball` | Rollerball | Nintendo Entertainment System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_entertain_pin_bot_nes` | Pin-Bot (NES) | Nintendo Entertainment System | no | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_entertain_rock_n_ball_nes` | Rock 'n Ball (NES) | Nintendo Entertainment System | no | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_famicom_super_pinball` | Super Pinball | Nintendo Famicom | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_famicom_d_fairy_pinball_yousei_tachi_no_pi` | Fairy Pinball - Yousei Tachi no Pinball | Nintendo Famicom Disk System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_famicom_d_pinball` | Pinball | Nintendo Famicom Disk System | yes | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_famicom_d_moon_ball_magic_fds` | Moon Ball Magic (FDS) | Nintendo Famicom Disk System | no | yes | yes | FCEUmm | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_watc_pinball_game_watch_pb_59` | Pinball (Game & Watch PB-59) | Nintendo Game & Watch | no | yes | yes | lr-gw (Handheld Electronic) | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy_kirby_s_pinball_land` | Kirby's Pinball Land | Nintendo Game Boy | yes | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy_pinball_revenge_of_the_gator` | Pinball - Revenge of the 'Gator | Nintendo Game Boy | yes | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy_pinball_dreams` | Pinball Dreams | Nintendo Game Boy | yes | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy_getaway_high_speed_ii_gb` | Getaway: High Speed II (GB) | Nintendo Game Boy | no | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_game_boy_hero_shuugou_pinball_party_gb` | Hero Shuugou!! Pinball Party (GB) | Nintendo Game Boy | no | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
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
| `nintendo_game_boy__super_robot_pinball_gbc` | Super Robot Pinball (GBC) | Nintendo Game Boy Color | no | yes | yes | Gambatte | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_gamecube_pinball_hall_of_fame_the_gottlie` | Pinball Hall of Fame: The Gottlieb Collection (GameCube) | Nintendo GameCube | no | no | yes | Dolphin | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `nintendo_pokemon_m_pokemon_pinball_mini` | Pokemon Pinball Mini | Nintendo Pokemon Mini | yes | yes | yes | PokeMini | `left` / `a` / `down` | `planned` | `untested` | `untested` |
| `nintendo_virtual_b_galactic_pinball` | Galactic Pinball | Nintendo Virtual Boy | yes | yes | yes | Mednafen VB | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_virtual_b_space_pinball` | Space Pinball | Nintendo Virtual Boy | yes | yes | yes | Mednafen VB | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `nintendo_wii_wii_u_pinball_hall_of_fame_the_gottlie` | Pinball Hall of Fame: The Gottlieb Collection (Wii) | Nintendo Wii / Wii U | no | no | yes | Dolphin / Cemu | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `nintendo_wii_wii_u_pinball_hall_of_fame_the_william` | Pinball Hall of Fame: The Williams Collection (Wii) | Nintendo Wii / Wii U | no | no | yes | Dolphin / Cemu | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `nintendo_wii_wii_u_zen_pinball_2_wii_u` | Zen Pinball 2 (Wii U) | Nintendo Wii / Wii U | no | no | yes | Dolphin / Cemu | `l` / `r` / `down` | `standalone_config` | `untested` | `untested` |
| `nokia_n_gage_mile_high_pinball_n_gage` | Mile High Pinball (N-Gage) | Nokia N-Gage | no | yes | no | EKA2L1 | `left` / `b` / `down` | `standalone_config` | `untested` | `untested` |
| `palm_os_9_ball_pinball_palm_os` | 9-Ball Pinball (Palm OS) | Palm OS | no | no | yes | Mu | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `palm_os_bounty_hunter_2099_pinball_palm` | Bounty Hunter 2099 Pinball (Palm OS) | Palm OS | no | no | yes | Mu | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `panasonic_3do_battle_pinball` | Battle Pinball | Panasonic 3DO | yes | yes | yes | Opera | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `panasonic_3do_pataank_3do` | PaTaank! (3DO) | Panasonic 3DO | no | yes | yes | Opera | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `panasonic_3do_real_pinball_3do` | Real Pinball (3DO) | Panasonic 3DO | no | yes | yes | Opera | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `philips_cd_i_pinball_philips_cd_i` | Pinball (Philips CD-i) | Philips CD-i | unindexed_pack | yes | yes | SAME CDi (lr-same_cdi) | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `pico_8_pico_pinball_pico_8` | Pico Pinball (PICO-8) | PICO-8 | no | yes | yes | FAKE-08 / Retro8 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sega_dreamcast_neo_golden_logres_dreamcast` | Neo Golden Logres (Dreamcast) | Sega Dreamcast | unindexed_pack | yes | yes | Flycast | `l2` / `r2` / `down` | `planned` | `untested` | `untested` |
| `sega_dreamcast_pro_pinball_trilogy_dreamcast_un` | Pro Pinball Trilogy (Dreamcast Unreleased Proto) | Sega Dreamcast | unindexed_pack | yes | yes | Flycast | `l2` / `r2` / `down` | `planned` | `untested` | `untested` |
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
| `sega_master_system_casino_games_sms_pinball_table` | Casino Games (SMS - Pinball Table) | Sega Master System | no | yes | yes | Genesis Plus GX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sega_saturn_digital_pinball_last_gladiators` | Digital Pinball: Last Gladiators (Saturn) | Sega Saturn | no | no | yes | Yabause / Beetle Saturn | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sega_saturn_digital_pinball_last_gladiators_2` | Digital Pinball: Last Gladiators Ver. 9.7 (Saturn) | Sega Saturn | no | no | yes | Yabause / Beetle Saturn | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sega_saturn_digital_pinball_necronomicon_sat` | Digital Pinball: Necronomicon (Saturn) | Sega Saturn | no | no | yes | Yabause / Beetle Saturn | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sega_saturn_hyper_3_d_pinball_tilt_saturn` | Hyper 3-D Pinball / Tilt! (Saturn) | Sega Saturn | no | no | yes | Yabause / Beetle Saturn | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sega_saturn_kyutenkai_fantastic_pinball_satu` | Kyutenkai: Fantastic Pinball (Saturn) | Sega Saturn | no | no | yes | Yabause / Beetle Saturn | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sega_saturn_pinball_graffiti_saturn` | Pinball Graffiti (Saturn) | Sega Saturn | no | no | yes | Yabause / Beetle Saturn | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sega_saturn_true_pinball_saturn` | True Pinball (Saturn) | Sega Saturn | no | no | yes | Yabause / Beetle Saturn | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sega_sg_1000_sega_flipper` | Sega Flipper | Sega SG-1000 | yes | yes | yes | Genesis Plus GX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sharp_x1_extra_pinball_sharp_x1` | Extra Pinball (Sharp X1) | Sharp X1 | no | yes | yes | xmil | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sharp_x1_pinball_sharp_x1` | Pinball (Sharp X1) | Sharp X1 | no | yes | yes | xmil | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sharp_x68000_pinball_pinball` | Pinball Pinball | Sharp X68000 | yes | yes | yes | PX68K | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `sharp_x68000_pinball_p` | Pinball[p] | Sharp X68000 | yes | yes | yes | PX68K | `left` / `right` / `down` | `planned` | `untested` | `untested` |
| `sinclair_zx_spectr_advanced_pinball_simulator_zx_sp` | Advanced Pinball Simulator (ZX Spectrum) | Sinclair ZX Spectrum | no | yes | yes | fuse | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sinclair_zx81_pinball_zx81` | Pinball (ZX81) | Sinclair ZX81 | no | yes | yes | EightyOne | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sinclair_zx81_pinball_2_zx81` | Pinball 2 (ZX81) | Sinclair ZX81 | no | yes | yes | EightyOne | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_austin_powers_pinball_ps1` | Austin Powers Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_dragon_beat_legend_of_pinball_ps` | Dragon Beat: Legend of Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_elemental_pinball_ps1` | Elemental Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_extreme_pinball_ps1` | Extreme Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_hyper_3d_pinball_tilt_ps1` | Hyper 3D Pinball / Tilt! (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_kiss_pinball_ps1` | KISS Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_kyutenkai_fantastic_pinball_ps1` | Kyutenkai: Fantastic Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_paranoiascape_ps1` | ParanoiaScape (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_patriotic_pinball_ps1` | Patriotic Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_power_pinball_golden_logres_ps1` | Power Pinball / Golden Logres (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_power_rangers_zeo_full_tilt_batt` | Power Rangers Zeo: Full Tilt Battle Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_pro_pinball_big_race_usa_ps1` | Pro Pinball: Big Race USA (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_pro_pinball_fantastic_journey_ps` | Pro Pinball: Fantastic Journey (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_pro_pinball_the_web_ps1` | Pro Pinball: The Web (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_pro_pinball_timeshock_ps1` | Pro Pinball: Timeshock! (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_simple_1500_series_vol_11_the_pi` | Simple 1500 Series Vol. 11: The Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_true_pinball_ps1` | True Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_williams_arcade_s_greatest_hits` | Williams Arcade's Greatest Hits (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_worms_pinball_ps1` | Worms Pinball (PS1) | Sony PlayStation | unindexed_pack | yes | yes | PCSX-ReARMed | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_playstation_2_akira_psycho_ball_ps2` | Akira: Psycho Ball (PS2) | Sony PlayStation 2 | no | no | yes | PCSX2 / AetherSX2 | `l1` / `r1` / `down` | `standalone_config` | `untested` | `untested` |
| `sony_playstation_2_flipnic_ultimate_pinball_ps2` | Flipnic: Ultimate Pinball (PS2) | Sony PlayStation 2 | no | no | yes | PCSX2 / AetherSX2 | `l1` / `r1` / `down` | `standalone_config` | `untested` | `untested` |
| `sony_playstation_2_pinball_fun_ps2` | Pinball Fun (PS2) | Sony PlayStation 2 | no | no | yes | PCSX2 / AetherSX2 | `l1` / `r1` / `down` | `standalone_config` | `untested` | `untested` |
| `sony_playstation_2_pinball_hall_of_fame_the_gottlie` | Pinball Hall of Fame: The Gottlieb Collection (PS2) | Sony PlayStation 2 | no | no | yes | PCSX2 / AetherSX2 | `l1` / `r1` / `down` | `standalone_config` | `untested` | `untested` |
| `sony_playstation_2_pinball_hall_of_fame_the_william` | Pinball Hall of Fame: The Williams Collection (PS2) | Sony PlayStation 2 | no | no | yes | PCSX2 / AetherSX2 | `l1` / `r1` / `down` | `standalone_config` | `untested` | `untested` |
| `sony_playstation_2_play_it_pinball_ps2` | Play It! Pinball (PS2) | Sony PlayStation 2 | no | no | yes | PCSX2 / AetherSX2 | `l1` / `r1` / `down` | `standalone_config` | `untested` | `untested` |
| `sony_psp_pinball_hall_of_fame_the_gottlie` | Pinball Hall of Fame: The Gottlieb Collection (PSP) | Sony PSP | unindexed_pack | yes | yes | PPSSPP | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_psp_pinball_hall_of_fame_the_william` | Pinball Hall of Fame: The Williams Collection (PSP) | Sony PSP | unindexed_pack | yes | yes | PPSSPP | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_psp_minis_pinball_dreams_psp_mini` | Pinball Dreams (PSP Mini) | Sony PSP Minis | unindexed_pack | yes | yes | PPSSPP | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `sony_psp_minis_pinball_fantasies_psp_mini` | Pinball Fantasies (PSP Mini) | Sony PSP Minis | unindexed_pack | yes | yes | PPSSPP | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `spectravideo_flipper_slipper_spectravideo` | Flipper Slipper (Spectravideo) | Spectravideo | no | no | yes | blueMSX | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_arcade_s_greatest_hits` | Arcade's Greatest Hits | Super Nintendo Entertainment System | yes | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_arcade_s_greatest_hits_the_atari` | Arcade's Greatest Hits - The Atari Collection 1 | Super Nintendo Entertainment System | yes | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_pinball_dreams` | Pinball Dreams | Super Nintendo Entertainment System | yes | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_pinball_fantasies` | Pinball Fantasies | Super Nintendo Entertainment System | yes | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_super_pinball_behind_the_mask` | Super Pinball - Behind the Mask | Super Nintendo Entertainment System | yes | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_battle_pinball_sfc` | Battle Pinball (SFC) | Super Nintendo Entertainment System | no | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_jaki_crush_sfc` | Jaki Crush (SFC) | Super Nintendo Entertainment System | no | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `super_nintendo_ent_super_pinball_ii_the_amazing_ody` | Super Pinball II: The Amazing Odyssey | Super Nintendo Entertainment System | no | yes | yes | Snes9x | `l` / `r` / `down` | `planned` | `untested` | `untested` |
| `tandy_color_comput_pinball_coco_dragon_32` | Pinball (CoCo / Dragon 32) | Tandy Color Computer / Dragon 32 | no | no | yes | XRoar | `left` / `b` / `down` | `standalone_config` | `untested` | `untested` |
| `tandy_color_comput_pinball_factory_coco` | Pinball Factory (CoCo) | Tandy Color Computer / Dragon 32 | no | no | yes | XRoar | `left` / `b` / `down` | `standalone_config` | `untested` | `untested` |
| `tandy_trs_80_paddle_pinball_trs_80` | Paddle Pinball (TRS-80) | Tandy TRS-80 | no | no | yes | MAME / sdltrs | `left` / `b` / `down` | `standalone_config` | `untested` | `untested` |
| `tandy_trs_80_trs_80_pinball_model_i` | TRS-80 Pinball (Model I) | Tandy TRS-80 | no | no | yes | MAME / sdltrs | `left` / `b` / `down` | `standalone_config` | `untested` | `untested` |
| `tangerine_oric_cobra_pinball_oric` | Cobra Pinball (Oric) | Tangerine Oric | no | no | yes | Oricutron | `left` / `b` / `down` | `standalone_config` | `untested` | `untested` |
| `tangerine_oric_flipper_oric` | Flipper (Oric) | Tangerine Oric | no | no | yes | Oricutron | `left` / `b` / `down` | `standalone_config` | `untested` | `untested` |
| `tangerine_oric_macadam_bumper_oric` | Macadam Bumper (Oric) | Tangerine Oric | no | no | yes | Oricutron | `left` / `b` / `down` | `standalone_config` | `untested` | `untested` |
| `thomson_mo5_flipper_thomson_mo5` | Flipper (Thomson MO5) | Thomson MO5 | no | yes | yes | Theodore | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `thomson_mo5_macadam_bumper_thomson_mo5` | Macadam Bumper (Thomson MO5) | Thomson MO5 | no | yes | yes | Theodore | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `thomson_to7_flipper_thomson_to7` | Flipper (Thomson TO7) | Thomson TO7 | no | yes | yes | Theodore | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `thomson_to7_macadam_bumper_thomson_to7` | Macadam Bumper (Thomson TO7) | Thomson TO7 | no | yes | yes | Theodore | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `thomson_to8_macadam_bumper_thomson_to8` | Macadam Bumper (Thomson TO8) | Thomson TO8 | no | yes | yes | Theodore | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `ti_99_micro_pinball_ti_99_4a` | Micro Pinball (TI-99/4A) | TI 99 | no | yes | yes | ti99sim | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `ti_99_micro_pinball_ii_ti_99_4a` | Micro Pinball II (TI-99/4A) | TI 99 | no | yes | yes | ti99sim | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `ti_99_pinball_99_ti_99_4a` | Pinball 99 (TI-99/4A) | TI 99 | no | yes | yes | ti99sim | `left` / `b` / `down` | `planned` | `untested` | `untested` |
| `tic_80_bytepinball_tic_80_homebrew_audi` | BytePinball / TIC-80 Homebrew Audit | TIC-80 | no | yes | yes | TIC-80 | `left` / `b` / `down` | `planned` | `untested` | `untested` |
