"""CLI for generating synthetic 800-patient cohorts and inspecting adversarial EHR benchmark cases."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Sequence

from .generator import (
    AUTHORIZED_FIELDS,
    EXTRACTION_PRESETS,
    NL_COHORT_PRESETS,
    generate_synthetic_cohort,
)


def _cmd_generate(args: argparse.Namespace) -> int:
    rows = generate_synthetic_cohort(
        n_ckd=args.n_ckd,
        n_lung=args.n_lung,
        n_cross=args.n_cross,
        seed=args.seed,
    )
    out_path = Path(args.out).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.suffix.lower() == ".csv":
        with out_path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
    else:
        out_path.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Generated {len(rows)} 100% synthetic patients ({args.n_ckd} CKD, {args.n_lung} LungCA, {args.n_cross} Cross-Specialty) -> {out_path}")
    print("[Hospital Registry Demo & Sandbox] https://med.kaixinstudy.cn/hospital-solution")
    return 0


def _cmd_summary(_args: argparse.Namespace) -> int:
    rows = generate_synthetic_cohort()
    # Ground-truth count for cross-specialty query in adversarial_benchmark_cases.json:
    # has_ckd & has_lung_cancer & age >= 55 & (med_cisplatin or med_ici)
    gt_cross = sum(
        1 for r in rows
        if r["has_ckd"] and r["has_lung_cancer"] and r["age"] >= 55 and (r["med_cisplatin"] or r["med_ici"])
    )
    print(f"Synthetic Cohort Total:          {len(rows)} patients")
    print(f"Authorized Schema Fields:        {len(AUTHORIZED_FIELDS)} fields across 7 clinical domains")
    print(f"Adversarial Note Presets:        {len(EXTRACTION_PRESETS)} multi-specialty trap cases")
    print(f"NL-to-Cohort Query Presets:      {len(NL_COHORT_PRESETS)} queries (Cross-Specialty Ground Truth = {gt_cross} patients)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ehr-bench",
        description="Clinical EHR & Specialty Disease Registry 10-Dimension Benchmark Toolkit.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_gen = sub.add_parser("generate", help="Generate deterministic N=800 synthetic multi-specialty cohort (JSON or CSV).")
    p_gen.add_argument("--out", default="synthetic_cohort_800.json", help="Output .json or .csv path.")
    p_gen.add_argument("--n-ckd", type=int, default=420)
    p_gen.add_argument("--n-lung", type=int, default=300)
    p_gen.add_argument("--n-cross", type=int, default=80)
    p_gen.add_argument("--seed", type=int, default=202612)
    p_gen.set_defaults(func=_cmd_generate)

    p_sum = sub.add_parser("summary", help="Print benchmark schema & deterministic ground-truth summary.")
    p_sum.set_defaults(func=_cmd_summary)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
