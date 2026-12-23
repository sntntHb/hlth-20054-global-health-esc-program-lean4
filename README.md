# HLTH-20054: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20054: Ethical, Social and Cultural Program in Global Health, Efficacy-Acceptability Supermodularity, and Trust Retention

[![Verify Lean 4](https://github.com/sntntHb/hlth-20054-global-health-esc-program-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20054-global-health-esc-program-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25486697.svg)](https://doi.org/10.5281/zenodo.25486697)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20054** (Peter A. Singer, Andrew D. Taylor, Abdallah S. Daar, Ross E. G. Upshur, Jerome A. Singh, and James V. Lavery, *"Grand Challenges in Global Health: The Ethical, Social and Cultural Program"*, *PLOS Medicine*, 2007, `doi:10.1371/journal.pmed.0040265`).

## Verification
```bash
lean -o GlobalHealthESCProgramResolution.olean GlobalHealthESCProgramResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25486697`](https://doi.org/10.5281/zenodo.25486697)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25486696`](https://doi.org/10.5281/zenodo.25486696)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
