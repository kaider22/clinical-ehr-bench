"""Clinical EHR & Specialty Disease Registry Benchmark Suite (`clinical_ehr_bench`)."""

from .generator import (
    AUTHORIZED_FIELDS,
    CLINICAL_MODEL_DICTIONARY,
    DIRTY_DATA_PRESET,
    EXTRACTION_PRESETS,
    NL_COHORT_PRESETS,
    calc_ckd_epi_2021,
    egfr_to_stage,
    generate_synthetic_cohort,
)

__version__ = "1.0.0"
__all__ = [
    "__version__",
    "AUTHORIZED_FIELDS",
    "CLINICAL_MODEL_DICTIONARY",
    "DIRTY_DATA_PRESET",
    "EXTRACTION_PRESETS",
    "NL_COHORT_PRESETS",
    "calc_ckd_epi_2021",
    "egfr_to_stage",
    "generate_synthetic_cohort",
]
