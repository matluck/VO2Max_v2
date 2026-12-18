> Historical review before the mechanical changes. See the [current prototype](../models/prototypes/) and [changelog](../CHANGELOG.md).

# Stock-first optimization / Bestandsoptimierung

Basis: original fork main, commit `fd9d4d23c226db82083edc773c42148b402ae845` (upstream [zanppa/VO2Max](https://github.com/zanppa/VO2Max)). This branch is independent of the earlier experimental drafts. Preserve upstream attribution and license. No changes to the airflow path, firmware, PCB or enclosure are proposed in this first patch.

## Verified inventory

- Existing integrated mask-mounted main body, separate mask holder, cover, inlet and outlet valve models; the firmware already computes Venturi flow from a differential pressure sensor.
- Original electronics: LilyGO T-Display ESP32, DFRobot SEN0322, Sensirion SDP801, BMP388, simple sensor distribution PCB. Existing design includes a replaceable 14500 cell and an integrated display.
- Checked the actual original STEP files from the pinned fork revision using CadQuery/Open CASCADE. Each imported as one valid solid. Individual axis-aligned bounding boxes (not assembled dimensions):
  - `models/Main model v12.step`: 74.50 × 112.00 × 39.00 mm
  - `models/Mask holder v10.step`: 94.00 × 47.39 × 7.05 mm
  - `models/Cover v12.step`: 103.86 × 124.20 × 44.00 mm
- The valve STL inventory was identified, but valve function, assembly fit, leakage, material safety and printability were not tested.

## First minimal fixes — original Windows/PC monitor

- Correct mislabeled VO2/VCO2 CSV and VO2 plot units from L/min/kg to mL/min/kg, consistent with the existing firmware's sensorData scaling. Old CSV files stay unchanged.
- Create a single Qt application before creating widgets rather than instantiating another application after widget construction.
- Receive the complete UDP datagram before checking length, so oversized datagrams cannot be mistaken for an exact-length packet due to truncation. No changes to the firmware wire format or port.

Validation: Python byte compilation passed. Isolated original socketparse function exercised with simulated UDP reads: exact valid packet, oversized packet, undersized packet, wrong status, no data — all five passed. Source checks for unit labels and application initialization passed. Full GUI on Windows, real Wi-Fi/ESP32 and sensor calibration not tested.

## Prioritized next changes (not implemented)

1. **Keep the original housing and Venturi geometry.** Inspect the mask holder and interfaces in assembled CAD; assess whether a replaceable 22 mm standard adapter and seal can be added without modifying the flow geometry. Verify connector mating dimensions, sealing, mechanical retention and potential changes in dead space and breathing resistance. Do not assume compatibility from a nominal diameter.
2. **Serviceability:** the original battery is replaceable but the documented contact/switch mount uses glue and fitting work. Assess a mechanically removable, suitably rated protected battery holder, strain relief, and accessible fasteners without changing the existing electrical requirements. Preserve sensor modules unless there is a measured reason to replace them. Investigate labelled detachable connectors and bus pull-ups on the existing PCB; no unverified PCB redesign.
3. **Measurement quality:** existing firmware raises its O2 baseline when a larger value is read; investigate fixed calibrated baseline and explicit invalid data. Its humid-air density calculation uses total pressure for the dry-air term; add reference tests before a firmware correction. Investigate sampling timing, integration timeout, sensor range, drift, calibration at multiple flows and O2-only assumptions. CO2 is not implemented; do not claim measured VCO2 or an independently measured RER.
4. **Build accessibility:** use the original CAD/PCB and document the exact part revisions, source files, assembly photos, tool list and troubleshooting in beginner-friendly DE/EN first, then ES/FR/IT/ZH. Verify actual current component and fabrication prices against the EUR 150 target. Upstream's historical listed electronic component subtotal was approximately EUR 103 and excludes the other parts; this is not a current full BOM estimate.
5. **Variants:** only consider alternate sensor modules after a validated common baseline; no separate Budget/Medium/Pro housing. Indoor bench first; outdoor requirements (weather, vibration, condensation, motion) later.

## Safety and scope

This is an experimental measurement instrument, not a medically validated VO2max device. CAD validity does not establish safety. No human-worn or exercise tests before independent review and bench validation of breathing resistance across flow, dead space/rebreathing, valve fail-safe behavior, leakage, moisture, electrical and material safety. No changes to the airflow path are released by this patch.

## Deutsch — Leitlinie

Den Originalbestand erhalten. Nur konkrete, nachweisbare Schwächen beheben und pro Änderung einen Prüfnachweis dokumentieren. Gehäuse, Maske, Venturi, Sensoren und Firmware bleiben in diesem ersten Schritt unverändert. Die früheren experimentellen Entwürfe sind keine Voraussetzung für diese Bestandsoptimierung.
