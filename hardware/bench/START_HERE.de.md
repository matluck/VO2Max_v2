# Schnellstart – VO2Max_v2 v0.2 (Windows, deutsch)

[DE](START_HERE.de.md) · [EN](START_HERE.md) · [ES](START_HERE.es.md) · [FR](START_HERE.fr.md) · [IT](START_HERE.it.md) · [简体中文](START_HERE.zh-CN.md)

 [Technische Hardwaredokumentation](README.md) · [Firmware](../../firmware/bench/README.md)

> **Entwicklungsstand: Sensor-Prüfstand, kein Atemmessgerät.** Die Firmware wurde automatisch für den ESP32 gebaut; ein kompletter realer Aufbau ist noch nicht geprüft. Nicht mit Maske, Atemschlauch oder am Menschen betreiben. Der 22-mm-Maskenanschluss ist erst eine designseitige Festlegung für eine spätere Version.

## 1. Was bekomme ich am Ende?

Eine Datei auf dem Windows-PC mit Rohmesswerten der drei Sensoren, Zeitstempeln und Fehlermeldungen. Noch keine VO2max-Zahl, keine kalibrierte Sauerstoffkonzentration und kein Atemvolumen. Alle Programme und Projektdokumente sind offen auf GitHub verfügbar.

```mermaid
flowchart LR
  A["ESP32"] -->|"USB · Strom + Daten"| PC["Windows-PC"]
  DP["Differenzdruck"] --- A
  O["O₂-Sensor"] --- A
  E["Umgebung"] --- A
  PC --> F["Rohdaten-Datei · JSONL"]
```

Der Aufbau ist modular. Begonnen wird mit dem PC und dem ESP32 allein; die Sensoren kommen später einzeln hinzu. Kein 3D-Druck und keine eigene Leiterplatte nötig. Die endgültige lötfreie Montage ist noch nicht bestätigt.

## 2. Einkaufsliste – erst prüfen, dann bestellen

| Teil | Genau darauf achten | Richtpreis |
|---|---|---:|
| ESP32 DevKit | Klassischer ESP32-WROOM-32, nicht C3/S3; USB, beschriftete Stiftleisten | 8–12 € |
| BME280-Modul | Echter BME280 (nicht BMP280), 3,3-V-I²C-kompatibel, montierte Stiftleiste | 5–10 € |
| DFRobot SEN0322 | Gravity I²C O₂-Sensor, exakte Modellnummer | 55–65 € |
| Sensirion SDP810-500Pa | Genau die 500-Pa-Variante; passende elektrische Anschlussmöglichkeit vor Bestellung klären | 28–40 € |
| Kabel/Stecker | USB-**Datenkabel**, isolierte kurze Modulverbindungen passend zu den tatsächlichen Steckern | 5–10 € |

Richtsumme: **101–137 €** für den geplanten Sensor-Prüfstand. Versand, Werkzeug, Gehäuse, Akku und Atemeinheit fehlen. Die Preise sind Schätzungen, keine Angebote. [Bearbeitbare Stückliste](BOM.csv).

Für Schritt 3–5 brauchst du noch gar keine Hardware. Falls du nicht weißt, wie du Spannung, Strombedarf, Pinbelegung und I²C-Pull-ups prüfst, hole für Schritt 7 jemanden mit Elektronikerfahrung hinzu. Wir haben die Einkaufsliste und mechanischen Verbindungen noch nicht an einem realen Aufbau verifiziert.

## 3. Software herunterladen (ohne Git-Kenntnisse)

1. Öffne [den Entwicklungsbranch cycling-lab-v0.2](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.2).
2. Klicke **Code → Download ZIP**. Die ZIP-Datei vollständig entpacken (nicht darin arbeiten).
3. Öffne den entpackten Ordner, in dem **firmware** und **hardware** sichtbar sind.
4. Rechtsklick in den leeren Bereich → **In Terminal öffnen** (Windows 11) oder PowerShell öffnen und mit `cd` zum Ordner wechseln.
5. Prüfe, dass du im richtigen Ordner bist:

```powershell
Test-Path .\firmware\bench\platformio.ini
```

Erwartet: `True`. Wenn `False`, befindest du dich im falschen Ordner.

## 4. Python und Werkzeuge installieren

Installiere Python 3.12 über [python.org](https://www.python.org/downloads/windows/) (eine verfügbare 3.12-Ausgabe für Windows). Achte auf die Installationsoption für den Python-Launcher/PATH. Terminal danach neu öffnen.

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install platformio==6.1.18 pyserial==3.5
```

Erwartet: Python 3.12.x und eine abgeschlossene Paketinstallation ohne Fehler. Die virtuelle Umgebung hält die Werkzeuge getrennt von anderen Python-Projekten. Kein Aktivierungsskript und keine Änderung der PowerShell-Ausführungsrichtlinie erforderlich.

## 5. Softwaretest ohne Gerät

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s firmware/bench/host -v
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench
```

Die erste Zeile prüft die Rohdatenverarbeitung anhand synthetischer Testwerte. Die zweite lädt beim ersten Mal zusätzliche Werkzeuge und übersetzt die ESP32-Firmware. Erwartet: Tests `OK` und PlatformIO `SUCCESS`. Ein Internetzugang ist beim ersten Aufbau erforderlich.

**Checkpoint:** Erst wenn beide Befehle erfolgreich sind, weitermachen. Ein erfolgreicher Build bedeutet nicht, dass die Sensoren richtig messen.

## 6. ESP32 allein prüfen (kein Sensor angeschlossen)

1. Nur das ESP32-Board mit einem USB-Datenkabel am PC anschließen. Keine externe Stromversorgung und kein Akku.
2. Im Windows-Geräte-Manager unter Anschlüsse (COM & LPT) den neu erschienenen Port notieren. Bei Bedarf:

```powershell
.\.venv\Scripts\python.exe -m platformio device list
```

3. Beispiel: Dein Port ist COM5. In den folgenden Befehlen COM5 durch deinen tatsächlichen Port ersetzen. Firmware nur auf das neue, passende ESP32-Board schreiben (ein vorhandenes Programm wird überschrieben).

```powershell
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench -t upload --upload-port COM5
```

4. Aufzeichnung für 20 Sekunden starten. Direkt danach falls nötig einmal den EN/RESET-Knopf am Board drücken, damit Startinformationen enthalten sind.

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 board-001.jsonl --seconds 20
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect board-001.jsonl
```

Erwartet: Einträge mit `boot`, `init` und Sensorstatus `not_ready`. Das ist **normal**, da noch keine Sensoren angeschlossen sind. Eine Reset-Bootmeldung kann als fehlerhafte Zeile erscheinen. Es darf keine kalibrierte Messung angezeigt werden. Die Datei enthält unveränderte serielle Daten.

## 7. Sensoren ergänzen – Elektronikfreigabe erforderlich

Der nächste Schritt ist erst ausführbar, wenn die genauen Stecker, Versorgungslast und Pinbelegungen für die ausgewählten Module geprüft wurden. Das gilt insbesondere für den SDP810. **Keine Verbindung anhand von Kabelfarben oder der Form eines Steckers herstellen.** Für Elektronik-Einsteiger ist eine Überprüfung durch einen erfahrenen Helfer nötig, bevor Spannung angelegt wird.

| Signal | ESP32-Pin | Funktion |
|---|---|---|
| 3V3 | 3V3 | 3,3-V-Versorgung (nur nach Lastprüfung) |
| GND | GND | Gemeinsamer Bezugspunkt |
| SDA | GPIO21 | Datenleitung |
| SCL | GPIO22 | Taktleitung |

Alle drei Module nutzen denselben I²C-Bus. Die vollständige modellspezifische Zuordnung steht in [wiring.csv](wiring.csv) und in der [technischen Anleitung](README.md), **nicht** als fertiger, geprüfter Kabelbaum. GPIO21 und GPIO22 dürfen nicht durch 5-V-Pull-ups belastet werden. Die Sensoren ausschließlich einzeln und bei abgezogenem USB-Kabel verbinden; die Versorgungsschaltung muss vorher geprüft sein. Keine Lötarbeiten an angeschlossener Stromversorgung.

Empfohlene Prüfreihenfolge nach fachkundiger Freigabe: BME280 → SEN0322 → SDP810. Nach jedem einzelnen Anschluss einen neuen Log erstellen und das Ergebnis untersuchen. Nicht mehrere neue Fehlerquellen gleichzeitig hinzufügen. Wenn ein Modul warm wird, riecht oder unerwarteten Strom zieht, sofort USB trennen.

## 8. Rohdaten kontrollieren

Beispiel für einen vollständigen Prüfstand in trockener Raumluft, ohne Atemverbindung, Druckschläuche oder Gaseinleitung:

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 bench-001.jsonl --seconds 240
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect bench-001.jsonl
```

Für jede weitere Messung einen neuen Dateinamen wählen (`bench-002.jsonl`, usw.). Dateien werden absichtlich nicht überschrieben. Aufzeichnung bei Bedarf mit Strg+C beenden. An den Sensoren keine Kalibrierbefehle senden.

| Eintrag | Bedeutung |
|---|---|
| sdp:read_ok | Gelesener und auf CRC geprüfter Differenzdruck-Rohwert |
| o2:read_ok | O₂-Registerbytes gelesen; noch keine Prozentzahl |
| bme:read_ok | ADC-Rohwerte gelesen; noch keine berechnete Raumtemperatur/Luftfeuchte |
| not_ready / short_read / crc_error | Lesefehler, fehlendes Modul oder ungültiger Datenrahmen |
| o2_warming_records | O₂-Wartezeit in der Firmware, kein Beweis stabiler Messwerte |
| missing_records / missed_slots | Fehlende Datensätze / verpasste Messintervalle |

`read_ok` bedeutet nur, dass der entsprechende Datenrahmen gelesen wurde, nicht Messgenauigkeit. Druck-, O₂- und BME-Rohwerte dürfen noch nicht als physiologische Messdaten verwendet werden.

## 9. Häufige Probleme

| Problem | Was tun? |
|---|---|
| `py` nicht gefunden | Python-Installationsoptionen prüfen, Terminal neu starten. |
| `Test-Path` gibt False | In den entpackten Projektordner wechseln. |
| Kein COM-Port | Anderes USB-Datenkabel, Windows-Geräte-Manager, offiziellen Treiber für den tatsächlichen USB-Seriell-Chip prüfen. |
| COM-Port belegt | Andere serielle Programme schließen, Port erneut prüfen. |
| ESP32-Upload schlägt fehl | Boardmodell und Port prüfen; für die richtige BOOT/EN-Bedienung das Herstellerhandbuch nutzen. |
| Sensoren im Board-allein-Test nicht bereit | Erwartet. Erst nach fachkundiger Prüfung Module anschließen. |
| BME280 bleibt nicht bereit | Strom trennen, Chipmodell und tatsächliche I²C-Adresse prüfen lassen. |
| Aufzeichnung existiert bereits | Neuen Dateinamen wählen. |
| Viele Datenfehler oder Neustarts | Nicht weiterbauen; USB trennen, Aufbau und Versorgung prüfen lassen. Rohlog behalten. |

## 10. Das brauchen wir für einen hilfreichen Fehlerbericht

- Boardmodell und genaue Sensorbezeichnung/Revision.
- Git-Branch und, falls bekannt, Commit-SHA.
- Welcher Schritt fehlschlägt und die vollständige Fehlermeldung.
- Ergebnis von `inspect` und bei Bedarf ein kurzes Rohlog des **nicht am Menschen betriebenen** Prüfstands. Keine persönlichen Daten veröffentlichen.

## 11. Wie geht es weiter?

- Freigegebener Kabelbaum und bebilderte, variantenspezifische Montageanleitung.
- Kompatible Steckverbindungen, sichere Stromversorgung und mechanische Befestigung.
- 22-mm-Maskenschnittstelle, Durchflussmesskopf, Kalibrierung und unabhängige Sicherheitsvalidierung. [Designentscheidung](../decisions/001-mask-interface.md)
- Austauschbarer Akku und mobiles Logging; aktuell nur PC-USB.

**Noch keine Bestellung des vollständigen Atemsystems, keine Maske am Menschen testen und keine DIY-VO2max-Messung am Rad.** Diese Anleitung bietet einen nachvollziehbaren Einstieg in den Sensor-Prüfstand. Der vollständige Nachbau braucht später eine freigegebene Anleitung für das tatsächlich geprüfte Gerät.

### Hersteller- und Werkzeugreferenzen

[PlatformIO](https://docs.platformio.org/en/latest/) · [Espressif ESP32-DevKitC](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/index.html) · [DFRobot SEN0322](https://wiki.dfrobot.com/sen0322/) · [Sensirion SDP8xx-Digital Datenblatt](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf) · [Bosch BME280](https://www.bosch-sensortec.com/products/environmental-sensors/humidity-sensors-bme280/)

Lizenz: GPL-3.0-or-later. Siehe auch [Credits](../../CREDITS.md).
