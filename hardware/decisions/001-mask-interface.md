# ADR 001 — Interchangeable mask interface

Status: accepted design direction for v0.3; mechanical and respiratory validation pending.

## Decision

Use the nominal 22 mm conical connector family referenced in [ISO 5356-1:2015](https://www.iso.org/standard/54851.html) as the target interface between the commercial facepiece and the future measurement assembly. Prefer commercially available mating connectors with documented dimensions and material. Do not equate the nominal connector size with the internal flow passage diameter. Verify cone/socket orientation, dimensions, retention and compatibility for each exact part before selection. No claim of standards compliance or patient-use safety is made.

The facepiece is replaceable and not a proprietary dependency. Target a locally available, anatomically fitting, reusable, soft silicone facepiece with replaceable headgear, multiple sizes and minimal face loading. Target mask price below EUR 20 where available; this is a design goal, not a verified worldwide price. No 3D printer should be necessary for the basic build.

### Candidates for non-human bench work only

- HUM AERObag HBM05-4V / HBM05-5V (lower-price candidate, German availability; exact connector and headgear compatibility to confirm). [Manufacturer catalogue](https://www.hum-online.de/downloads/Katalog_DE/PDF/AERObag.pdf)
- VBM Bi-Mask (alternative, manufacturer documents a 22 mm I.D. connection, soft rim, multiple sizes). [Manufacturer](https://www.vbm-medical.de/en/products/airway-management/face-masks/bi-mask/)
- Other regional products require separate evaluation. International catalogue presence does not establish local availability, fit, affordability or interchangeability.

## Consequences

Keep the mask, future measurement head and electronics independently serviceable. No custom mask modification or proprietary attachment is assumed. The mask holder and mechanical connection must not transmit avoidable weight or cable forces to the user's face. Document compatible models only after verifying exact variants.

## Validation gate

Before a human breathing circuit is contemplated, independently evaluate the complete assembly's pressure-flow behaviour in both directions, leakage, effective dead space and CO2 rebreathing, condensation, fit and retention, hygienic reprocessing, and safe removal/failure behaviour. A connector standard alone does not establish respiratory system suitability. The v0.2 sensor bench is explicitly not for human use.

No flow head geometry, adapter assembly, valve configuration or human test procedure is released by this decision. These remain future work subject to independent engineering review.

License: GPL-3.0-or-later for this project document. Commercial components and referenced standards retain their respective rights.
