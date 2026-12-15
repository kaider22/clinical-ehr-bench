"""Automated test suite for clinical_ehr_bench fixtures, scans, and synthetic cohort ground truth."""

from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from clinical_ehr_bench import (
    AUTHORIZED_FIELDS,
    EXTRACTION_PRESETS,
    calc_ckd_epi_2021,
    generate_synthetic_cohort,
)
from clinical_ehr_bench.cli import main

REPO_ROOT = Path(__file__).resolve().parent.parent


class ClinicalEhrBenchTestCase(unittest.TestCase):
    def test_synthetic_cohort_800_and_ground_truth_59(self) -> None:
        rows = generate_synthetic_cohort(n_ckd=420, n_lung=300, n_cross=80, seed=202612)
        self.assertEqual(len(rows), 800)
        gt = sum(
            1 for r in rows
            if r["has_ckd"] and r["has_lung_cancer"] and r["age"] >= 55 and (r["med_cisplatin"] or r["med_ici"])
        )
        cases = json.loads((REPO_ROOT / "benchmarks" / "adversarial_benchmark_cases.json").read_text(encoding="utf-8"))
        nested_case = next(c for c in cases["categories"] if c["id"] == "nested_or_cohort_and_outcome_guard")
        self.assertEqual(gt, nested_case["expected_ground_truth_in_800"])

    def test_six_synthetic_scans_present_and_non_empty(self) -> None:
        scans = list((REPO_ROOT / "benchmarks" / "sample_scans").glob("scan_0*.png"))
        self.assertEqual(len(scans), 6)
        for s in scans:
            self.assertGreater(s.stat().st_size, 10_000)

    def test_authorized_fields_and_presets(self) -> None:
        self.assertGreaterEqual(len(AUTHORIZED_FIELDS), 25)
        self.assertEqual(len(EXTRACTION_PRESETS), 3)
        self.assertAlmostEqual(calc_ckd_epi_2021(88.4, 55, "男"), 89.2, delta=5.0)

    def test_cli_summary_and_csv_export(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["summary"])
        self.assertEqual(rc, 0)
        self.assertIn("800 patients", buf.getvalue())

        with tempfile.TemporaryDirectory() as tmp:
            csv_out = Path(tmp) / "cohort.csv"
            with redirect_stdout(io.StringIO()):
                rc2 = main(["generate", "--out", str(csv_out), "--n-ckd", "20", "--n-lung", "10", "--n-cross", "5"])
            self.assertEqual(rc2, 0)
            self.assertTrue(csv_out.exists())


if __name__ == "__main__":
    unittest.main()
