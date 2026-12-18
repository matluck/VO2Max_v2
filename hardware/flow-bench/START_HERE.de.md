# v0.3 – Durchfluss-Kalibrierung ohne Hardware ausprobieren

[English technical guide](README.md) · [Prüfstand v0.2](../bench/START_HERE.de.md)

**Noch kein fertiger Messkopf und keine Atemmessung am Menschen.** Wir entwickeln zuerst eine nachvollziehbare Auswertung für einen späteren, fachgerecht geprüften Messkopf.

## Was brauche ich?
Nur Windows, Python 3.12 und die Dateien des [Branches cycling-lab-v0.3](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.3) (Code → Download ZIP, entpacken). Öffne PowerShell im entpackten Hauptordner. Wenn Python fehlt, folge der [v0.2-Anleitung, Abschnitt 4](../bench/START_HERE.de.md).

## 1. Künstliche Testdaten erzeugen
```powershell
py -3.12 hardware/flow-bench/flow_cal.py demo flow-demo
```
Zwei erfundene Datensätze werden erstellt: einer zum Ermitteln der Kurve, der andere zur unabhängigen numerischen Prüfung.

## 2. Kalibrierkurve berechnen
```powershell
py -3.12 hardware/flow-bench/flow_cal.py fit flow-demo/synthetic-fit.csv flow-demo/model.json
```
Die Software berücksichtigt den Nullpunkt und beide Durchflussrichtungen. Erfundene Testwerte sind keine echten Kalibrierwerte.

## 3. Mit getrennten Daten prüfen
```powershell
py -3.12 hardware/flow-bench/flow_cal.py verify flow-demo/model.json flow-demo/synthetic-verify.csv flow-demo/report.json
Get-Content flow-demo/report.json
```
Der Bericht zeigt Fehler der interpolierten Zahlen gegenüber den erfundenen Referenzwerten, getrennt nach Richtung, und wie viele Beobachtungen außerhalb der Kurve liegen. Er stellt keine Sicherheits- oder Messgenauigkeitsfreigabe dar.

Für einen erneuten Durchlauf verwende einen neuen Ordnernamen statt flow-demo. Dateien werden absichtlich nicht überschrieben.

## Hardwareentscheidung

Wir halten am austauschbaren nominalen 22-mm-Anschluss fest. Ein passiver, bidirektionaler Differenzdruck-Messkopf ist eine Untersuchungshypothese. Beatmungsgeräte-Flow-Sensoren sind nicht automatisch für hohe sportliche Spitzenflüsse geeignet; hochwertige kommerzielle Sensoren können das Gesamtbudget bereits allein überschreiten. Deshalb wählen wir noch keinen endgültigen Messkopf oder Adapter.

Die echte Kalibrierung benötigt eine geeignete unabhängige Durchflussreferenz und einen fachgerecht ausgelegten Prüfstand. Keine Atem-, Blas- oder Drucktests durch Nachbauer. Details und Referenzen stehen in [der technischen Anleitung](README.md).
