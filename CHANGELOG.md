# VO2Max_v2

- 19.12.2026 · [V0.8 Compact](models/prototypes/v0.8/) vergleicht Kippmoment, Modulzugang und Bauraum mit A7. Separate Simulation zur Teilstromentnahme.

- 19.12.2026 · [V0.7 Compact](models/prototypes/v0.7/) vergleicht seitliche, vertikale und ringförmige Modulplätze mit drei gesperrten STEP-Modellen und einem Offline-Viewer.

- 19.12.2026 · [V0.6 · Digitale Bauraumstudie](models/prototypes/v0.6/) mit 18 Baugruppen, STEP-Export und interaktiver Schnitt- und Serviceansicht. Keine Änderung der Firmware.

- 19.12.2026 · [OpenVO₂ Ramp Studio](tools/ramp-studio/) als eigenständige Offline-HTML-Datei mit sechs Sprachen, Protokollspeicher, Workout-Export und lokalem Aktivitätsvergleich.

- 19.12.2026 · [V0.4](models/prototypes/v0.4/) vergleicht synthetische Rampen mit 30-s-Fenstern, Mischmodellen und Bereichsprüfung. Hardware und Firmware unverändert.

- 19.12.2026 · [V0.3](models/prototypes/v0.3/) ergänzt das Rechenmodell mit Testfällen und Sensorvergleich für 200 bis 250 €.

- 19.12.2026 · [Offline-3D-Ansicht mit Montage und Bemaßung](models/prototypes/v0.2/) ergänzt. CAD-Geometrie und Prüfstatus unverändert.

- 18.12.2026 · [Mechanik V0.2](models/prototypes/v0.2/) als separate Passprobe. Teilbarer Kanal, entnehmbarer Block, CAD-Tests und offener Prüfplan. Bisherige Modelle unverändert.

- 18.12.2026 · [Hygieneprüfung am Modell](models/prototypes/HYGIENE.md), Korrektur von Montageschritt 4 und [Akkuanforderungen](BATTERY_SAFETY.md). Keine Hardwareänderung oder Freigabe.

- 18.12.2026 · [Kontaktregister und Bewertung des Luftwegs](models/prototypes/LUFTWEG.md) ergänzt. Materialnachweise sind offen. Keine Geometrieänderung.

- 18.12.2026 · [Produktsicherheit](PRODUCT_SAFETY.md) als offene Entwicklungsanforderung für M1, E1, K1, H1 und A1 erfasst. Alle fünf Bereiche sind offen. Die Prüfliste gilt auch für direkte Änderungen. Keine technische Freigabe.

## 2026-12-18 · Sicherheit und Datenschutz

- Nur trockener Prüfstand. Historische Betriebsanleitungen über den Originalstand erreichbar. [Warnhinweise](SAFETY.md) und Grenzen in Dokumentation und PC-Monitor ergänzt.
- CSV-Aufzeichnung im PC-Monitor nur noch mit `--record`. Bisherige lokale Dateien bleiben erhalten. Keine Änderung der Firmware, der CAD-Geometrie oder der Lizenz.

## 2026-12-18 · Herkunft und Prüfstatus

- Vergleich mit dem Original auf der Startseite sowie Herkunftstabellen für Originalmodelle, CAD, Druck und Quelle ergänzt. Geometrie und Programmcode unverändert.

## 2026-12-18 · Prüfstand / bench prototype

- Ausgangspunkt [fd9d4d2](https://github.com/matluck/VO2Max_v2/commit/fd9d4d23c226db82083edc773c42148b402ae845). Originale unter models/ bleiben an ihren bisherigen Pfaden.
- PC-Monitor aus [#6](https://github.com/matluck/VO2Max_v2/pull/6) mit korrigierten Einheiten, Qt-Start und UDP-Längenprüfung. Die ursprüngliche ESP32-Firmware bleibt unverändert.
- [Mechanik](models/prototypes/) mit geänderten Schraubaufnahmen, Dichtungsnut, Akkuzugang, angefastem Deckel, separatem Versuchs-Diffusor und Probestücken. Die Quellskripte und Prüfprotokolle liegen neben der [Anleitung](models/prototypes/START.md).
- Geometrie und STL-Netze rechnerisch geprüft. Druck, Montage, Dichtheit, Atemsicherheit und Messgenauigkeit stehen aus. Die früheren Entwicklungsentwürfe #1–5 sind nicht Bestandteil dieses Stands.
