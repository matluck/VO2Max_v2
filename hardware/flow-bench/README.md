# v0.3 — Flow fixture selection and offline calibration

[Deutsche Kurzfassung](START_HERE.de.md) · [v0.2 electronics bench](../bench/README.md) · [22 mm decision](../decisions/001-mask-interface.md)

**Non-human development bench only. No human breathing, pressure fixture assembly, respiratory circuit, or mask attachment is released.** This work package is a numerical tool and component investigation, not a validated flow head. Do not purchase or repurpose components for training use on the basis of this document.

## Why this step matters

A pressure sensor measures pressure difference, not flow. The relation depends on the fixture geometry, direction, gas properties and conditions. The 22 mm interface specifies a nominal connector, not useful bore, permissible resistance or complete respiratory suitability. A pressure-to-flow curve must be characterized for the exact fixture and direction. A maximum instantaneous flow is not the same quantity as minute ventilation.

For context, athlete peak-exercise minute ventilation can approach or exceed 200 L/min ([ACC overview](https://www.acc.org/Latest-in-Cardiology/Articles/2021/04/13/13/12/Cardiopulmonary-Exercise-Testing-in-Athletes)); published professional CORTEX MetaMax 3B data describes a reusable flow turbine rated near 20 L/s ([product brochure](https://www.suessmed.com/wp-content/uploads/2018/03/METAMAX-3B_DEUTSCH_web.pdf)). These are context, not project specifications or evidence that a specific connector, flow head, or sensor is suitable.

## Candidate scan (no part approved)

| Candidate | Published information | Project decision |
|---|---|---|
| Hamilton proximal differential-pressure head, PN 281637 | Manufacturer specifies adult/pediatric ventilator use, continuous 180 L/min, short-term 260 L/min, single use; connector family includes 15/22 mm. | Reject as a default sports head: range, intended use and recurring consumable costs. Bench comparison only if independently cleared. |
| Sensirion SFM3300-AW | Digital bidirectional ±250 slm nominal range, reusable, factory calibrated for specified gases, 22 mm medical connector; 5 V supply. Example distributor single-unit listing ~EUR 205, subject to change. | Not a budget candidate; range and humid mixed-gas behaviour require assessment. Different sensing principle from SDP810; not supported by this calibration tool. |
| Professional CPET / spirometry turbine | Example MetaMax 3B reusable turbine has a much wider specified flow range. A professional proprietary turbine is not automatically a standalone electrical or mechanical component. | Reference class. Investigate available parts and protocols; do not assume interchangeability or compatibility. |
| Replaceable passive differential-pressure measurement head | Could use the existing SDP810 and software if a documented, characterized component is found, with no custom facepiece or glued assembly. | Preferred investigation path; no approved part, construction geometry, price or performance claim yet. |

Supplier and manufacturer references:
- [Hamilton technical specification, 689568 (adult/pediatric)](https://www.hamilton-medical.com/dam/jcr%3Ab8ef47c8-c2fa-47d5-8378-7fb9198ff7fc/Flow-sensor-tech-specs-EN-689568.00.pdf)
- [Sensirion SFM3300-AW](https://sensirion.com/products/catalog/SFM3300-AW)
- [Mouser listing](https://www.mouser.de/de/c/sensors/flow-sensors/?pg=3&q=HT)
- [ATS/ERS spirometry technical statement 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6794117/) (context for separation of calibration and verification; spirometry requirements are not automatically CPET requirements)
- [Sensirion SDP8xx-Digital datasheet](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf)

The EUR 150 **complete-device** target remains unresolved. Prefer components sold individually, internationally available, mechanically replaceable, with documented intended application and appropriate reprocessing. Reference instruments and validation costs are separate development costs, not omitted evidence.

## Numerical workflow (Windows, no hardware)

From the repository root with Python 3.12:

```powershell
py -3.12 hardware/flow-bench/flow_cal.py demo flow-demo
py -3.12 hardware/flow-bench/flow_cal.py fit flow-demo/synthetic-fit.csv flow-demo/model.json
py -3.12 hardware/flow-bench/flow_cal.py verify flow-demo/model.json flow-demo/synthetic-verify.csv flow-demo/report.json
Get-Content flow-demo/report.json
```

All files are newly created, never overwritten; choose a fresh directory for a new demo. Synthetic data is wholly invented and cannot be used for a real sensor. The program requires only Python's standard library. The model and report carry an explicit **NON-HUMAN BENCH ONLY** notice. No output goes into v0.1 physiological computation or v0.2 firmware.

### Input contract for later laboratory data

CSV exact header:

```csv
data_kind,fixture_id,reference_id,condition_id,run_id,level_id,dp_pa,reference_lps
```

The intended input is a set of paired, synchronized reference-flow and differential-pressure plateau **observations** prepared independently by a qualified test laboratory. This tool does not acquire reference data, operate a pressure source, select dwell times, or tell the user how to connect a fixture. No blowing, suction by mouth, improvised pressure source, or testing on humans. Reference instrumentation and a safe test method must be selected by the responsible expert. Keep original time series, specimen/fixture ID, sensor settings, reference calibration traceability, temperature/humidity/pressure and uncertainty separately; the IDs in the CSV must point to those immutable records. Rows are never created by inferring flow from this pressure sensor.

- data_kind: synthetic or bench; never mix.
- fixture_id: exact head, sensor, tubing and orientation configuration, never a generic product name.
- reference_id: reference instrument and calibration record.
- condition_id: exact documented test conditions.
- run_id: independent run, different for fit and verification.
- level_id: reference setpoint group; reserve zero for the zero-reference group.
- dp_pa: pressure in Pa from a verified pressure data frame, not ADC counts; no sensor range-edge or failed-frame measurements.
- reference_lps: measured signed volume flow in L/s, **not** L/min, slm, or inferred target speed. Use a fixed sign convention documented with the fixture. The input software does not correct conditions or synchronisation.

Software data-quality requirements: at least three observations per level, explicitly identified zero with three observations, at least three distinct nonzero levels in each direction and strictly monotonic median pressure versus median reference flow. These are software input rules, not calibration or safety requirements. Each observed pressure is rejected at or outside ±495 Pa (a conservative frame-range guard for the v0.2 SDP810-500Pa stream; not respiratory safety). The tool rejects contradictory direction and duplicate/nonmonotonic knots rather than forcing a fit.

Calibration uses medians per group and a piecewise-linear interpolation between them. The zero-pressure offset comes from the explicit zero group, not from an assumed constant. No extrapolation or clamping. The individual group spans are recorded instead of hidden. A model applies only to the same fixture/reference/condition/data_kind and retains the input SHA-256 and run IDs.

Verification requires separate run IDs, same documented context and three direction categories. It reports per-direction signed bias, absolute error, RMSE, max absolute error and the number of excluded out-of-range observations. Exclusions cannot silently become good readings. Run IDs and condition IDs are declarations; software cannot establish their real independence or validity. No clinical acceptance criteria, no physiological metric, no automatic approval.

## Tests

```powershell
py -3.12 -m unittest discover -s hardware/flow-bench -v
```

Tests include synthetic fit/holdout, rejection of overlapping runs, metadata mismatches, out-of-range handling, invalid pressure, nonmonotone curves, synthetic/bench separation, and overwrite prevention. Numerical demo results are not measurement accuracy.

## Release gate before physical work

A qualified reviewer must establish the actual application-specific transient flow envelope, allowable resistance, dead space, leakage, CO2 rebreathing, moisture, fit, emergency removal, hygiene, materials, power loss and fault behaviour. The full assembly, not merely a 22 mm connector or calibrated flow curve, needs independent evaluation. Separate gas timing/response and oxygen/CO2 accuracy issues remain unresolved. Do not use any configuration on people on the basis of these files.

License: GPL-3.0-or-later. See [credits](../../CREDITS.md).
