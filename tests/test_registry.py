"""Automated test suite for cad_datasets registry, validator, CSV sync, and CLI."""

from __future__ import annotations

import csv
import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from cad_datasets import (
    VALID_CATEGORIES,
    build_download_command,
    filter_datasets,
    get_dataset,
    load_registry,
    validate_registry,
)
from cad_datasets.cli import main

REPO_ROOT = Path(__file__).resolve().parent.parent


class RegistryTestCase(unittest.TestCase):
    def test_registry_loads_and_validates_cleanly(self) -> None:
        entries = load_registry()
        self.assertGreaterEqual(len(entries), 14)
        errors = validate_registry(entries, check_urls=False)
        self.assertEqual(errors, [])

    def test_categories_all_covered(self) -> None:
        entries = load_registry()
        present = {e.category for e in entries}
        self.assertEqual(present, set(VALID_CATEGORIES))

    def test_csv_matches_json_registry(self) -> None:
        entries = load_registry()
        csv_path = REPO_ROOT / "datasets.csv"
        self.assertTrue(csv_path.exists())
        with csv_path.open(encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual([r["id"] for r in rows], [e.id for e in entries])

    def test_get_dataset_case_insensitive(self) -> None:
        entry = get_dataset("MARKOV-CAD-1000H")
        self.assertEqual(entry.id, "markov-cad-1000h")
        self.assertAlmostEqual(entry.size_gb, 256.6)
        with self.assertRaises(KeyError):
            get_dataset("non-existent-dataset")

    def test_filter_by_query_and_size(self) -> None:
        freecad = filter_datasets(query="FreeCAD")
        self.assertEqual(len(freecad), 1)
        self.assertEqual(freecad[0].id, "cad-gen-freecad")

        small = filter_datasets(max_size_gb=5.0)
        self.assertTrue(all(e.size_gb <= 5.0 for e in small))
        self.assertGreaterEqual(len(small), 4)

    def test_build_download_commands(self) -> None:
        hf_entry = get_dataset("markov-cad-1000h")
        hf_cmd = build_download_command(hf_entry, Path("/tmp/datasets"))
        self.assertIsNotNone(hf_cmd)
        assert hf_cmd is not None
        self.assertEqual(hf_cmd[0], "huggingface-cli")
        self.assertIn("markov-ai/cad-1000-hours", hf_cmd)

        git_entry = get_dataset("osworld")
        git_cmd = build_download_command(git_entry, Path("/tmp/datasets"))
        self.assertIsNotNone(git_cmd)
        assert git_cmd is not None
        self.assertEqual(git_cmd[:2], ["git", "clone"])

        manual_entry = get_dataset("videocad")
        self.assertIsNone(build_download_command(manual_entry, Path("/tmp/datasets")))

    def test_cli_commands(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            rc = main(["validate"])
        self.assertEqual(rc, 0)
        self.assertIn("Registry OK", out.getvalue())

        out = io.StringIO()
        with redirect_stdout(out):
            rc = main(["list", "--category", "computer-use-cad", "--format", "json"])
        self.assertEqual(rc, 0)
        payload = json.loads(out.getvalue())
        self.assertGreaterEqual(len(payload), 2)

        out = io.StringIO()
        with redirect_stdout(out):
            rc = main(["download", "cad-gen-freecad", "--dry-run"])
        self.assertEqual(rc, 0)
        self.assertIn("huggingface-cli download gnucleus-ai/cad-gen-freecad", out.getvalue())

        err = io.StringIO()
        with redirect_stderr(err):
            rc = main(["info", "missing-id"])
        self.assertEqual(rc, 1)


if __name__ == "__main__":
    unittest.main()
