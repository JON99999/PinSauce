"""Unit and integration tests for PinSauce catalog, matrix, generator, and Drive mirror."""

from __future__ import annotations

import csv
import tempfile
import unittest
from pathlib import Path

from pinsauce.catalog import build_master_catalog, write_catalog_outputs
from pinsauce.generator import generate_pack, validate_generated_pack
from pinsauce.matrix import build_pinsauce_matrix, build_rmp_overrides, write_matrix
from pinsauce.mirror import mirror_to_drive
from pinsauce.profiles import RETROPAD_INDEX

REPO_ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT_PATH = REPO_ROOT / "data" / "upstream_snapshots.json"


class PinSauceTests(unittest.TestCase):
    """Tests covering catalog generation, .rmp overrides, validation, and Drive mirror."""

    def test_catalog_contains_manifest_and_non_manifest_entries(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            entries, sys_rows = build_master_catalog(SNAPSHOT_PATH)
            self.assertGreaterEqual(len(entries), 275)
            self.assertGreaterEqual(len(sys_rows), 100)
            self.assertTrue(any(e.in_onesauce_manifest == "yes" for e in entries))
            self.assertTrue(any(e.in_onesauce_manifest == "no" for e in entries))
            self.assertTrue(any(e.in_onesauce_manifest == "unindexed_pack" for e in entries))

            # Zero TBD cores and zero needs_audit rows allowed.
            self.assertFalse(any(r["preferred_core_or_engine"] == "TBD" for r in sys_rows))
            self.assertFalse(any(r["pinball_catalog_status"] == "needs_audit" for r in sys_rows))
            self.assertTrue(all(r["rk3328_viability"] in {"native_playable", "marginal", "unsupported_on_rk3328"} for r in sys_rows))
            self.assertTrue(all(r["pinball_catalog_status"] in {"has_titles", "verified_zero_pinball"} for r in sys_rows))

            sam_row = next(r for r in sys_rows if r["system"] == "SAM Coupe")
            self.assertEqual(sam_row["pinball_catalog_status"], "verified_zero_pinball")

            ids = [e.game_id for e in entries]
            self.assertEqual(len(ids), len(set(ids)))

            saturn = [e for e in entries if e.system == "Sega Saturn"]
            self.assertTrue(saturn)
            self.assertTrue(all(e.onesauce_supported == "no" and e.legends_unchained_supported == "yes" for e in saturn))

            dos = [e for e in entries if e.system == "Microsoft MS-DOS"]
            self.assertTrue(dos)
            self.assertTrue(all(e.in_onesauce_manifest == "no" and e.onesauce_supported == "yes" for e in dos))

            jaguar_row = next(r for r in sys_rows if r["system"] == "Atari Jaguar")
            self.assertEqual(jaguar_row["in_onesauce_v2"], "yes")
            self.assertIn("bigpemu", jaguar_row["onesauce_core"])

            ps2_row = next(r for r in sys_rows if r["system"] == "Sony PlayStation 2")
            self.assertEqual(ps2_row["rk3328_viability"], "unsupported_on_rk3328")

            write_catalog_outputs(
                entries,
                sys_rows,
                tmp_path / "data",
                tmp_path / "CATALOG.md",
                docs_data_dir=tmp_path / "docs" / "data",
            )
            with (tmp_path / "data" / "pinball_master_catalog.csv").open(encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(len(rows), len(entries))
            self.assertTrue((tmp_path / "CATALOG.md").exists())
            self.assertTrue((tmp_path / "docs" / "data" / "pinball_master_catalog.json").exists())
            self.assertTrue((tmp_path / "docs" / "data" / "system_support_matrix.json").exists())

    def test_gba_pokemon_pinball_rmp_preserves_plunger(self) -> None:
        overrides = build_rmp_overrides(
            native_left="left",
            native_right="b",
            target_left="l2",
            target_right="r2",
            native_upper_left="l",
            native_upper_right="r",
            target_upper_left="l",
            target_upper_right="r",
        )
        self.assertEqual(overrides["input_player1_btn_l2"], RETROPAD_INDEX["left"])
        self.assertEqual(overrides["input_player1_btn_r2"], RETROPAD_INDEX["b"])
        self.assertEqual(overrides["input_player1_btn_l"], RETROPAD_INDEX["l"])
        self.assertEqual(overrides["input_player1_btn_r"], RETROPAD_INDEX["r"])
        self.assertNotIn("input_player1_btn_down", overrides)

    def test_generate_and_validate_pack_no_global_cfg(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            entries, _ = build_master_catalog(SNAPSHOT_PATH)
            matrix = build_pinsauce_matrix(entries)
            matrix_path = tmp_path / "pinsauce_matrix.json"
            write_matrix(matrix, matrix_path)

            pack_dir = tmp_path / "pack"
            stats = generate_pack(matrix_path, pack_dir)
            self.assertGreater(stats["rmp_files"], 50)
            self.assertGreaterEqual(stats["sub_files"], 20)
            self.assertEqual(validate_generated_pack(pack_dir), [])

            menu_marker = pack_dir / "appdata" / "retrofe" / "collections" / "1 COLLECTIONS" / "menu" / "Pinball.txt"
            self.assertTrue(menu_marker.exists())

            poke_rmp = (
                pack_dir
                / "appdata"
                / "retroarch"
                / "config"
                / "remaps"
                / "mGBA"
                / "Pokemon Pinball - Ruby & Sapphire (USA).rmp"
            )
            self.assertTrue(poke_rmp.exists())
            text = poke_rmp.read_text(encoding="utf-8")
            self.assertIn('input_player1_btn_l2 = "6"', text)
            self.assertIn('input_player1_btn_r2 = "0"', text)
            self.assertIn('input_player1_btn_l = "10"', text)
            self.assertIn('input_player1_btn_r = "11"', text)

            bad_cfg = pack_dir / "appdata" / "retroarch" / "retroarch.cfg"
            bad_cfg.write_text("# bad\n", encoding="utf-8")
            errors = validate_generated_pack(pack_dir)
            self.assertTrue(any("Disallowed .cfg mutation" in e for e in errors))

    def test_mirror_to_drive_excludes_git_and_cleans_stale(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp_path = Path(td)
            src = tmp_path / "src_repo"
            dst = tmp_path / "drive_mirror"
            (src / ".git").mkdir(parents=True)
            (src / ".git" / "HEAD").write_text("ref: refs/heads/main\n", encoding="utf-8")
            (src / "src").mkdir()
            (src / "src" / "app.py").write_text("x = 1\n", encoding="utf-8")
            (dst / "stale_dir").mkdir(parents=True)
            (dst / "stale_file.txt").write_text("old", encoding="utf-8")

            stats = mirror_to_drive(src, dst)
            self.assertEqual(stats["copied"], 1)
            self.assertTrue((dst / "src" / "app.py").exists())
            self.assertFalse((dst / ".git").exists())
            self.assertFalse((dst / "stale_file.txt").exists())


if __name__ == "__main__":
    unittest.main()
