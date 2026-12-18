# Changelog

## 0.1.0 — 2026-12-18

First offline reference implementation for VO2Max_v2 / OpenVO₂ Cycling Lab.

- Added a standalone Python gas-balance model in dry STPD units, explicit O₂-only RER assumption, optional Haldane calculation, volume-weighted windows, flow and dry-gas corrections.
- Added deterministic synthetic datasets, missing-data checks, and 30 automated tests.
- Added Windows demo launcher and documentation.
- Prepared an upstream review patch for O₂ reference, air density and unit labels (not applied to firmware).
- Added project credits and kept upstream and third-party license notices.
- Used a generic, synthetic 75 kg example for this public repository; no personal training or measurement data included.

This is a research prototype for offline verification, not a medical device or human-use release.
