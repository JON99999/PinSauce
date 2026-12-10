# One Saucier (`v0.6.x`) & Companion Pack Integration Notes

> Verified from direct inspection of `ennisj/one_saucier` (`README.md`, `v0.6.0–v0.6.2` releases), `ennisj/onesauce_companion` (`services/collections.py`, `services/collection_catalog.py`, `services/installer.py`, `services/archive.py`, `services/device_link.py`, `services/link_server.py`), and stock One saUCE v2 runtime manifests (`appdata.txt`).

---

## 1. Closed-Source Boundary
- `ennisj/one_saucier` is a public GitHub repository containing documentation, screenshots, and third-party license notices only; the `one_saucier` / `onesauce_hello` C++ application itself is **closed-source**.
- `ennisj/onesauce_companion` (Python) and `ennisj/awesome_sauce_docs` are open-source and document One saUCE's live RetroFE directory contracts, update behavior, and Cabinet Link protocol.

## 2. How `PinSauce_Pack` Integrates (Primary Drop-In Path)
- Neither `one_saucier v0.6.2` nor `onesauce_companion v0.4.1` provides a direct local `.zip`/JSON "Import Collection" sideloader or custom-URL importer.
- Instead, both One saUCE RetroFE and `onesauce_companion` (`scan_collection_definitions`) natively read standard RetroFE subset collections and RetroArch remaps placed directly under `appdata/`:
  - `appdata/retrofe/collections/Pinball/<SourceSystem>.sub` (one ROM stem per line; matches `Trackball/MAME.sub`)
  - `appdata/retrofe/collections/Pinball/settings.conf`, `info.conf`, `include.txt`, `menu.txt`
  - `appdata/retrofe/collections/1 COLLECTIONS/menu/Pinball.txt` (zero-byte marker alongside `Trackball.txt` / `Spinner.txt`) + optional entry in `1 COLLECTIONS/menu.txt`
  - `appdata/retroarch/config/remaps/<CoreDir>/<RomStem>.rmp`

## 3. Update Safety (`one_saucier` / `onesauce_companion`)
- Verified in `onesauce_companion/services/installer.py` (`Installer._finalize_downloaded_spec`) and `archive.py` (`changed_files_for_archive`, `backup_existing_files`, `extract_archive`): updates never wipe uncolliding user folders. Only files whose relative path exists in an incoming ZIP and differ by size/CRC32 are backed up (to `.one_saucier/backups/` or `.onesauce_companion/backups/`) and replaced.
- Stock `appdata` (`appdata.txt`) ships stock `1 COLLECTIONS/menu/<name>.txt` markers and `menu_supported.txt`—not `Pinball/` or `1 COLLECTIONS/menu/Pinball.txt`—so `PinSauce_Pack` survives normal `appdata` and game-pack updates intact.

## 4. Secondary Community Distribution (`one_saucier v0.6.0+` Custom Packs)
- Users running `one_saucier v0.6.0–v0.6.2` can also create a collection inside `Manage -> Collections`, attach game/system RetroArch control changes, save them as named **Customizations**, and publish/subscribe via Archive.org **Custom Packs** (`Settings -> Custom Packs -> Enable publishing`). Customizations saved inside `one_saucier` are automatically re-applied after base/pack updates.
