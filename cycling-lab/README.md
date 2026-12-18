# OpenVO₂ Cycling Lab — Version 0.1.0

**Offline-Entwicklerversion / Prüfstand. Keine freigegebene Firmware, kein Medizinprodukt.**

Ein günstiges, reparierbares Open-Source-Projekt für die Untersuchung der Sauerstoffaufnahme beim Radtraining. Version 0.1 entwickelt und überprüft das Messmodell ohne tatsächliche Atemgase oder Hardware.

## In 3 Schritten unter Windows ausprobieren

1. Repository herunterladen oder klonen und den Ordner `cycling-lab` öffnen. Python 3.10 oder neuer installieren, falls noch nicht vorhanden: https://www.python.org/downloads/windows/ (keine weiteren Python-Pakete nötig).
2. Im entpackten Ordner auf `run_demo.cmd` doppelklicken. Das Skript führt die automatisierten Tests aus und erstellt simulierte CSV-Dateien.
3. Im Unterordner `demo-output` die Resultate ansehen. Dezimaltrennzeichen sind Punkte; CSV-Trennzeichen ist Komma. In der deutschen Excel-Oberfläche ggf. als CSV importieren und Gebietsschema Englisch (USA) auswählen. Die enthaltenen Dateien sind bereits erzeugte Beispieldaten.

Alternativ in einer Eingabeaufforderung, im entpackten Ordner:

    py -3 -m unittest discover -s tests -v
    py -3 -m openvo2.cli demo --out demo-output

**Du benötigst noch keine Sensoren.** Python läuft lokal und das Programm überträgt keine Daten ins Internet.

## Entwicklungsstand

| Umgesetzt | Noch nicht umgesetzt |
|---|---|
| Offline-Berechnung mit O₂ und expliziter RER-Annahme | Live-Anbindung an ESP32 |
| Optionales Haldane-Modell mit O₂ + CO₂ (synthetische Daten) | Tatsächlicher CO₂-Sensor |
| Volumengewichtete Gasfraktionen | Messung und Korrektur des Sensorverzugs |
| Korrekte STPD- und Feuchteformeln als Hilfsfunktionen | Sensor-spezifische Feuchte-/Druckkompensation |
| Mehrpunkt-Flow-Kalibrierkurve und Integration mit echten Zeitstempeln | Reale Referenzmessungen |
| Prüfung von fehlenden/ungültigen Eingaben und 60-s-Fenstern | Validierter Atemgasweg, Maskenprüfung und Einsatz am Menschen |
| Fehlerhafte Fenster führen zu leerem Ergebnis | Windows-Live-Dashboard, BLE, Trainer-Anbindung |
| Kleiner Upstream-Patch (nur Entwurf; trocken geprüft) | Firmware-Kompilierung, Flashen und Integration des neuen Modells |

**Ein modell_ok-Fenster bedeutet nur, dass die übergebenen Werte die Softwareprüfungen bestehen.** Es bedeutet weder, dass die reale Gasprobe repräsentativ ist, noch dass das Ergebnis eine VO₂max ist. Das Programm ist für synthetische oder geeignete Prüfstandsdaten ausgelegt. Nicht für Selbsttests mit angeschlossenem Atemgerät, Diagnosen, Trainingsentscheidungen oder medizinische Anwendung benutzen.

## Vergleich der simulierten 60-s-Fenster

Beispiel 360–420 s, frei gewähltes Körpergewicht 75 kg, simulierte Leistung 340 W und künstlich vorgegebene Sauerstoffaufnahme 4,400 L/min (58,67 ml/kg/min). Dies ist **keine Messung des Nutzers**.

| Modell | Ergebnis L/min STPD | ml/kg/min | Abweichung zur Vorgabe |
|---|---:|---:|---:|
| Ungewichteter O₂-Differenzansatz (vereinfachter Vergleich zum Original) | 4,658 | 62,11 | +5,9 % |
| Volumengewichtet, O₂-only mit RER-Annahme 1,0 | 4,492 | 59,89 | +2,1 % |
| Haldane-Modell mit simuliertem CO₂ | 4,400 | 58,67 | ~0 % |

In den simulierten Daten wurden 22 Fenster erzeugt; drei wurden wegen eines absichtlich eingefügten Sensorausfalls verworfen. Die verbleibenden Unterschiede stammen aus dem konstruierten Szenario, nicht aus gemessener Gerätegenauigkeit. Das Rundlaufmodell erzeugt Werte mit derselben physikalischen Bilanz, die anschließend rekonstruiert wird. Dies prüft die Rechnung, ersetzt aber keine unabhängige Messvalidierung.

## Eigene Prüfstands-CSV auswerten (später)

Daten müssen bereits normiert, vollständig und repräsentativ sein. Das Schema steht in [docs/MESSMODELL.md](docs/MESSMODELL.md).

    py -3 -m openvo2.cli analyze demo-output/synthetic_intervals.csv demo-output/my_analysis.csv --mode o2_only --kg 75 --rer 1.0 --window 60

Für **synthetisch verfügbare CO₂-Daten** kann `--mode haldane` verwendet werden. Es gibt keinen fake CO₂-Wert in O₂-only.

## Dateien

- `openvo2/core.py`: Einheiten, Modelle und Fenster
- `openvo2/calibration.py`: Prüfstand-Korrekturkurve und Zeitintegration
- `openvo2/sim.py`: synthetische Referenzdaten
- `openvo2/cli.py`: lokale Kommandozeile, Datenimport/-export
- `tests/`: automatisierte Tests
- `upstream-patches/`: geprüfter, **nicht flashbereiter** Änderungsvorschlag zum Original
- `docs/MESSMODELL.md`: Formeln, Datenformat und Grenzen
- `docs/PROJEKTPLAN.md`: Anforderungen, Backlog, Abnahmekriterien
- `docs/UPSTREAM.md`: Basisversion, Quellen, Patch-Anwendung
- `docs/TESTRESULTATE.txt`: Protokoll des lokalen Testlaufs
- `demo-output/`: simulierte CSV-Daten und berechnete Fenster

## Open Source

Neue Quellen in diesem Paket: GPL-3.0-or-later (siehe LICENSE). Das Originalprojekt von Lauri Peltonen (zanppa) ist GPLv3; vorhandene Copyright- und Lizenzvermerke bleiben erhalten. Die bearbeitete Upstream-Python-Datei trägt ursprünglich eine MIT-Lizenz, die der Patch nicht ändert. Drittkomponenten behalten ihre jeweiligen Lizenzen.

Der Entwurf ist unabhängig und nicht mit dem ursprünglichen Autor abgestimmt. Die Entwicklung liegt im Fork matluck/VO2Max_v2. Dieser Entwurf ist kein freigegebener Firmware-Release und es wurde kein Pull Request an das Upstream-Projekt gesendet.
