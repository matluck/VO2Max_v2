# v0.5 – Optional printable electronics fit-check mockup

**Unpowered fit-check only; not a finished medical or sports enclosure.** Not for wearing, breathing gas, battery mounting, charging, sealed powered electronics or outdoor use. Exact module and connector dimensions, mechanical retention, temperature, material and electrical safety remain unverified. The standard commercial enclosure / no-printer plan remains the primary path.

## Editable source and export

[OpenSCAD source](electronics_mockup.scad) · [STL export folder](stl/) · [German soldering basics](../assembly/LOETANLEITUNG.de.md)

| Part | Default dimensions | Function |
|---|---|---|
| tray.stl | 133 × 78 × 3 mm | Removable slotted electronics mockup plate, also candidate for a purchased enclosure |
| base.stl | 165 × 110 × 48 mm | Open shell with removable tray support and lid post placeholders |
| lid.stl | 165 × 110 × 3 mm | Flat cover for unpowered fit checks, intentionally no plug cutouts |

The dimensions are **provisional design decisions**, not measured fit with an actual ESP32/SEN0322/SDP810/BME280 set. No model-specific holes, cable exits, mask/flow path, battery cavity, sealing, charging circuit or validated heat management is included. Do not mount or power the device based on this mockup. Module attachment requires a later measured layout including insulation, strain relief and clearances. M3-size nominal clearance holes are candidates, not a released fastener specification.

Models are exported in millimetres. Use OpenSCAD to modify dimensions, then render and export each part by setting the part variable:

```sh
openscad --export-format asciistl -D 'part="tray"' -o stl/tray.stl electronics_mockup.scad
openscad --export-format asciistl -D 'part="base"' -o stl/base.stl electronics_mockup.scad
openscad --export-format asciistl -D 'part="lid"' -o stl/lid.stl electronics_mockup.scad
python validate_stl.py
```

On Windows, use the OpenSCAD GUI (set part to tray/base/lid, render F6, export STL) or adapt quote syntax for the installed CLI. Slice with your usual filament/profile for unpowered test models only; no validated material, strength or print tolerance is claimed. Check printed dimensions against dummy components before designing production holes.

The generated STL files were checked for closed connected meshes and correct nominal external bounds using the included validator. A topological check does not prove printability, physical fit, insulation, enclosure fire safety or suitability as a respiratory device. No actual print has been tested. Do not print a breathing head from these files.

## No-printer path

Use a commercial screw-fastened enclosure with compatible internal dimensions, removable commercial mounting plate and manufacturer-approved mounting hardware. Use the same eventual module layout and service access; do not make drilling templates until exact hardware is measured. A supplier-print option remains optional.

All project-created CAD source and exports: GPL-3.0-or-later.
