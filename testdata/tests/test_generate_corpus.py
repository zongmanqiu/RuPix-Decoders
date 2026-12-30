from __future__ import annotations

import sys
import unittest
from pathlib import Path

TESTDATA = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TESTDATA))

import generate_corpus
from corpus import registry
from corpus.spec import DEFAULT_TIER, TIERS


class RegistryTest(unittest.TestCase):
    def test_claims_cover_every_registered_or_excepted_suffix_exactly_once(self):
        claimed = []
        for line in (TESTDATA / "claims.tsv").read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or not line.strip():
                continue
            parts = line.split("\t")
            if len(parts) < 3:
                continue
            claimed.extend(e.strip().lstrip(".") for e in parts[2].split(";") if e.strip())
        # F-07：语料契约 = 认领全集 = 「有写入器并生成」 + 「明确例外不生成」，两集合互斥。
        self.assertEqual(len(registry.REGISTRY), 71)
        self.assertEqual(len(set(registry.SUFFIXES)), 71)
        self.assertEqual(len(set(claimed)), 152)
        self.assertEqual(set(registry.SUFFIXES) & set(registry.GENERATION_EXCEPTIONS), set())
        self.assertEqual(set(claimed), set(registry.SUFFIXES) | set(registry.GENERATION_EXCEPTIONS))
        writers = TESTDATA / "corpus" / "formats"
        for e in registry.REGISTRY:
            self.assertTrue(
                (writers / f"fmt_{e.ext}.py").is_file(),
                f"registered suffix {e.ext} has no synthetic writer",
            )

    def test_only_selects_exact_suffixes(self):
        selected = registry.select("png,jpg,qoi")
        self.assertEqual([e.ext for e in selected], ["jpg", "png", "qoi"])

    def test_unknown_suffix_is_rejected(self):
        with self.assertRaises(ValueError):
            registry.select("png,not_a_format")

    def test_generation_exceptions_are_documented(self):
        doc = (TESTDATA / "GENERATION_EXCEPTIONS.md").read_text(encoding="utf-8")
        claimed_set = set()
        for line in (TESTDATA / "claims.tsv").read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or not line.strip():
                continue
            parts = line.split("\t")
            if len(parts) >= 3:
                claimed_set.update(e.strip().lstrip(".") for e in parts[2].split(";") if e.strip())
        self.assertIn("crm", registry.GENERATION_EXCEPTIONS)
        self.assertIn("qtk", registry.GENERATION_EXCEPTIONS)
        for ext, reason in registry.GENERATION_EXCEPTIONS.items():
            self.assertIn(ext, claimed_set)
            self.assertIn(f".{ext}", doc)
            self.assertTrue(reason.strip())


class CliTest(unittest.TestCase):
    def test_default_tier_is_10m(self):
        args = generate_corpus.parse_args([])
        self.assertEqual(args.tier, DEFAULT_TIER)
        self.assertEqual(DEFAULT_TIER, "10M")
        self.assertEqual(len(args.only_entries), 71)

    def test_default_out_is_temp_testdata(self):
        args = generate_corpus.parse_args([])
        self.assertEqual(args.out, (TESTDATA.parent.parent / ".temp" / "testdata").resolve())

    def test_all_is_explicit(self):
        args = generate_corpus.parse_args(["--tier", "all"])
        self.assertEqual(args.tier, "all")
        self.assertEqual(set(TIERS), {"1M", "10M", "100M"})
