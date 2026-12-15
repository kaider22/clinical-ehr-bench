# Clinical-EHR-Bench (`ehr-bench`)

[![CI](https://github.com/kaider22/clinical-ehr-bench/actions/workflows/ci.yml/badge.svg)](https://github.com/kaider22/clinical-ehr-bench/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-0284c7.svg)](LICENSE)
[![Hospital & Lead PI Solutions](https://img.shields.io/badge/Hospital%20%26%20PI%20Solutions-Specialty%20Registries-0f766e.svg)](https://med.kaixinstudy.cn/hospital-solution)
[![De-Identified AI Sandbox](https://img.shields.io/badge/Live%20Demo-De--Identified%20AI%20Sandbox-2563eb.svg)](https://med.kaixinstudy.cn/ai-sandbox)
[![Interactive 10-Dim Matrix](https://img.shields.io/badge/GitHub%20Pages-10--Dim%20Interactive%20Matrix-0284c7.svg)](https://kaider22.github.io/clinical-ehr-bench/)
[![Telegram Triage](https://img.shields.io/badge/Telegram-%40MedPaperLab__Bot-1d4ed8.svg?logo=telegram&logoColor=white)](https://t.me/MedPaperLab_Bot?start=gh_ehr_bench)

**Open-source 10-Dimension adversarial evaluation specification, tilted/red-stamped synthetic hospital scan testbed, and `N=800` multi-specialty cohort generator for auditing Hospital Clinical Data Retrieval & Specialty Disease Research Platforms.**

> **For Clinical Department Chairs (Lead PIs), Hospital CIOs & Research Offices**:  
> Explore our turnkey on-premise Specialty Disease Registry architecture → **[https://med.kaixinstudy.cn/hospital-solution](https://med.kaixinstudy.cn/hospital-solution)** · Interactive De-Identified Sandbox → **[https://med.kaixinstudy.cn/ai-sandbox](https://med.kaixinstudy.cn/ai-sandbox)**  
> *Companion RWE Biostatistics & EQUATOR Manuscript Toolkit*: **[`clinical-research-toolkit`](https://github.com/kaider22/clinical-research-toolkit)**

---

## Why `Clinical-EHR-Bench` Exists

Generic medical QA benchmarks (`MedQA`, `USMLE` multiple-choice) fail to predict whether a clinical data engine will survive **real hospital deployment**. In production tertiary hospitals, specialty disease registry projects fail on concrete engineering hazards:
1. **Cross-Organ Staging Contamination**: Pulling a patient's historical 2021 colon cancer `pT3N1bM0 IIIB` stage into their 2025 primary lung adenocarcinoma `pT1cN0M0 IA3` registry field.
2. **Red-Stamped, Tilted & Faxed External Scans**: Lightweight OCR pipelines drop rows, mangle decimal points (`1.85` vs `185`), or confuse Oxford renal biopsy codes (`M1E0S1T1C0` vs `O`) under official red hospital stamps.
3. **Multi-Year Longitudinal Conflict Arbitration**: Distinguishing a suspected outpatient recurrence later ruled out by biopsy, or transient contrast-induced AKI vs permanent ESRD dialysis (`T0 → T1` survival days must have **0-day error**).
4. **Role-Based Governance & Power-Loss Resilience**: Enforcing two-tier PI + Research Office export approval, zero deformed-PII leakage, and `0` data loss / `0` duplicate rows under unexpected power interruption (`SIGKILL`).

`Clinical-EHR-Bench` open-sources the **10-Dimension Hospital Acceptance Standard**, **adversarial test cases**, **6 synthetic hospital scan images**, and a **deterministic `N=800` zero-PII multi-specialty cohort generator** (`CKD`, `Lung Cancer`, and `Cardio-Onco-Nephrology`) so hospitals and clinical AI teams can benchmark platforms objectively before procurement.

---

## Synthetic Hospital Scan Testbed Preview (`benchmarks/sample_scans/`)

*(100% computer-synthesized test fixtures—zero real patient records or hospital identifiers)*

| Tilted 2.8° + Red-Stamped Lung NGS Report (`scan_01`) | Multi-Page Lab Continuation Decimal Audit (`scan_03`) |
| :---: | :---: |
| ![Synthetic NGS Scan](benchmarks/sample_scans/scan_01_ngs_stamped_tilted.png) | ![Synthetic Lab Scan](benchmarks/sample_scans/scan_03_lab_decimals.png) |

All 6 synthetic scan challenges (`scan_01` through `scan_06`, including renal biopsy `MEST-C`, MDT cisplatin discontinuation, header PII redaction, and low-resolution multi-cancer fax) are located in [`benchmarks/sample_scans/`](benchmarks/sample_scans/).

---

## Reference 8-Dimension Factory Baseline (67 Adversarial Test Cases)

Full methodology and A/B analysis (Traditional Lightweight OCR vs. Native Multimodal Vision + Medical Coding Dictionary Guard) are documented in:
- **[10-Dimension Hospital Acceptance Specification (中文全景规范)](docs/ten_dim_benchmark_spec.md)**
- **[8-Dimension 67-Case Empirical Baseline Report (中文实证基线报告)](docs/benchmark_summary_public.md)**

| Dimension | Evaluation Scope | Cases | Reference Baseline | Key Acceptance Threshold |
| :---: | :--- | :---: | :---: | :--- |
| **01** | Dirty EHR Governance & Unit Normalization (`CKD-EPI 2021`) | 4 | **100% (4/4)** | `0` conversion error; 100% physiological/temporal outlier block |
| **02-A** | Multi-Cancer `TNM` & `alk`/`walk` Word-Boundary Extraction | 8 | **100% (8/8)** | `0` cross-organ staging bleed; `0` false-positive `ALK` |
| **02-B** | Stamped / Tilted / Faxed Hospital Scans (Vision vs. OCR A/B) | 6 | **0.0% decimal error** | Multimodal Vision `8/8` decimals exact vs. Legacy OCR `2/6` pass |
| **03** | 3- to 4-Year Longitudinal Timeline Arbitration (54 Notes) | 3 | **100% (3/3)** | **`0`-day error** on `T0 → T1` survival days (`789d`, `1299d`, `934d`) |
| **04** | Natural-Language Nested Boolean Cohort Retrieval (`N=800`) | 8 | **100% (8/8)** | `0` hallucinated schema fields; exact match to ground truth (`59` cases) |
| **05** | RWE Biostatistics (`MICE` + `1:1 PSM` + `Cox PH` + Temporal `DCA`) | 7 | **100% (7/7)** | Post-match max `SMD = 0.074 < 0.10`; `HR` diff `< 0.001`; `AUC = 0.908` |
| **06** | Zero-Code Cold-Start Generalization (ICU Sepsis & Severe Pneumonia) | 10 | **100% (10/10)** | `<= 1` day schema onboarding without code changes |
| **07** | 5-Role RBAC, Two-Tier Export Approval & `SHA-256` Audit Chain | 16 | **100% (16/16)** | `0%` deformed-PII leak; 100% unauthorized export block |
| **09** | 20-Way Burst Concurrency & Mid-Batch `SIGKILL` Crash Recovery | 5 | **100% (5/5)** | `120/120` exact checkpoint resume (`0` lost rows, `0` duplicates) |

*(Dimensions **08** [Live HIS/LIS/CDR Zero-Intrusion Integration] and **10** [50–100 Case Clinician Double-Blind Kappa & Time-ROI Trial] execute on-site during hospital pilot deployment.)*

---

## Quickstart (`ehr-bench` CLI)

```bash
git clone https://github.com/kaider22/clinical-ehr-bench.git
cd clinical-ehr-bench
pip install -e .

# Inspect benchmark schema & verify deterministic ground-truth counts
ehr-bench summary

# Generate N=800 zero-PII synthetic multi-specialty cohort (JSON or CSV)
ehr-bench generate --out synthetic_cohort_800.csv
```

> *Privacy Notice*: Every patient name, national ID, phone number, address, and clinical scan included in `DIRTY_DATA_PRESET` and `sample_scans/` is **100% computer-generated synthetic test data** created solely to evaluate de-identification (`PII` redaction) and multimodal extraction accuracy.

---

## Hospital Specialty Disease Registry & Research Pilot Inquiries

Planning a department-level or hospital-wide **Specialty Disease Database** (Oncology, Nephrology, Cardiology, ICU, Surgery, or Traditional Chinese & Western Integrative Medicine) with **100% on-premise data sovereignty**?

- **Turnkey Hospital & Lead PI Architecture**: [https://med.kaixinstudy.cn/hospital-solution](https://med.kaixinstudy.cn/hospital-solution)
- **Interactive De-Identified Clinical AI Sandbox**: [https://med.kaixinstudy.cn/ai-sandbox](https://med.kaixinstudy.cn/ai-sandbox)
- **10-in-1 Free Clinical Biostatistics & EQUATOR Web Tools**: [https://med.kaixinstudy.cn/tools](https://med.kaixinstudy.cn/tools)
- **Request a Custom Specialty Pilot Assessment**: [@MedPaperLab_Bot](https://t.me/MedPaperLab_Bot?start=gh_ehr_bench)

## License & Citation

Released under the [MIT License](LICENSE). Citable via [`CITATION.cff`](CITATION.cff).
