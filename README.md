# VO2Max_v2 – Open Source Community Edition

> [!WARNING]
> [Produktsicherheit · fünf offene Anforderungen](PRODUCT_SAFETY.md) · Werkstoffe, Elektrik, Kleinteile, Hygiene und Atemmechanik sind ungeprüft. Auch keine Selbsttests.  
> **EXPERIMENTAL · Nur trockener Prüfstand mit stromloser Zellattrappe.** Nicht durch das Gerät atmen, keine Maske anlegen und keine echte Akkuzelle einsetzen. Blockade und CO₂-Rückatmung können schwere Verletzungen verursachen. Keine Trainings- oder Diagnoseentscheidungen aus Messwerten ableiten.  
> **Dry bench only.** Never breathe through the device or fit it to anyone. No live battery, exercise or medical use. Blockage and rebreathing can cause serious injury.  
> [Sicherheit / Safety](SAFETY.md) · [Zweck / Scope](INTENDED_USE.md) · [Haftung / Liability](DISCLAIMER.md)

**[Compact V0.8](models/prototypes/v0.8/)** · [Interaktive Ansicht](models/prototypes/v0.8/OpenVO2-V08.html) mit zurückgesetzten Modulen und direktem Vergleich zu A7. Gesperrte Bauraummodelle. Niemals aufsetzen.

**[Compact V0.7 · Drei Maskenvarianten](models/prototypes/v0.7/)** · [Interaktive Ansicht](models/prototypes/v0.7/OpenVO2-Compact.html) mit Schwerpunkt, Deckeln und Modulvergleich. Gesperrte Bauraummodelle. Niemals aufsetzen.

**[Geräteansicht V0.6](models/prototypes/v0.6/)** · [Offline-3D-Modell](models/prototypes/v0.6/OpenVO2-V06.html) mit Maskenschnitt, Leitungen und Elektronikbox. Digitale Bauraumstudie ohne Funktionsfreigabe.

**[OpenVO₂ Ramp Studio · Browser 0.5](tools/ramp-studio/)** · [OpenVO2.html](tools/ramp-studio/OpenVO2.html) herunterladen und offline öffnen. Separater Workout-Planer mit Export und Aktivitätsvergleich. Keine Verbindung zum Atemmessgerät.

**[V0.4 · Synthetischer Rampentest](models/prototypes/v0.4/)** · 55 Szenarien zu Gasproben, Sensorzeit und Messbereich. Keine Messung am Menschen.

**[V0.3 · Messbereich und Fehlerquellen](models/prototypes/v0.3/)** · Simulation mit 540 Prüfläufen. Keine Änderung der Hardware oder Firmware.

**[Interaktive 3D-Montage mit Maßen](models/prototypes/v0.2/)** · [HTML-Datei](models/prototypes/v0.2/VO2Max-3D.html) herunterladen und offline im Browser öffnen.

**[Mechanik V0.2 · Öffnungsprobe und sechs STL-Dateien](models/prototypes/v0.2/)** · Neuer separater Prüfaufbau mit offen zugänglicher Messstrecke und stromloser Modulattrappe. Nur zur Passprobe.

[Offene Risiken](RISK_ASSESSMENT.md) · [Prüfnachweise](VALIDATION.md) · [Datenschutz](PRIVACY.md) · [Problem melden](SECURITY.md) · [Mitwirken](CONTRIBUTING.md)

**Weiterentwicklung von [matluck](https://github.com/matluck) auf Basis von [VO2Max](https://github.com/zanppa/VO2Max) von Lauri Peltonen (zanppa).**  
Independent fork maintained by matluck. [Original snapshot](https://github.com/matluck/VO2Max_v2/tree/fd9d4d23c226db82083edc773c42148b402ae845) · [Credits](CREDITS.md) · [GPLv3](LICENSE)

[DE](docs/DE/) · [EN](docs/EN/) · [ES](docs/ES/) · [FR](docs/FR/) · [IT](docs/IT/) · [ZH](docs/ZH/)

## Was hat sich gegenüber dem Original geändert?

| Bereich | Original von zanppa | Beitrag von VO2Max_v2 | Herkunft |
|---|---|---|---|
| Messung | Venturi, Druckwege, ESP32-Firmware | Unverändert übernommen | 🟦 ORIGINAL |
| [Gehäuse](models/prototypes/Druck/) | Hauptkörper und Deckel v12 | Schraubaufnahmen, geänderte Deckelkanten und seitlicher Akkuzugang | 🟩 MODIFIED |
| [Maskenseite](models/prototypes/CAD/) | Maskenhalter v10 | Separate Prüfplatte mit Dichtnut und Flanschprobe | 🟪 NEW |
| [Auslass](models/prototypes/CAD/Diffusor-Versuch.step) | Enger Kanalaustritt | Separater Diffusor für den Prüfstand | 🟪 NEW |
| [PC-Monitor](tools/vo2max_realtime_data.py) | Python-Liveanzeige und CSV | Einheiten, Qt-Start und UDP-Paketprüfung korrigiert | 🟩 MODIFIED |
| [Dokumentation](models/prototypes/START.md) | Englische Bauanleitung | Deutsche Montageanleitung und sechs Kurzstarts | 🟪 NEW |

**⬜ PLANNED** · 22-mm-Maskenkupplung, sichere Akkuhalterung und Kondensatschutz. Die aktuelle Prüfbohrung ist keine genormte Kupplung.

**Herkunft** · 🟦 ORIGINAL unverändert übernommen · 🟩 MODIFIED aus dem Original abgeleitet · 🟪 NEW im Fork neu entwickelt.  
**Status** · 🟧 EXPERIMENTAL praktisch noch nicht validiert · ⬜ PLANNED noch nicht umgesetzt.

[Originalmodelle](models/) · [7 STL-Dateien](models/prototypes/Druck/) · [CAD](models/prototypes/CAD/) · [Quellmodelle](models/prototypes/Quelle/) · [Änderungen](CHANGELOG.md)

[![CAD-Montageansicht des Forks](models/prototypes/VO2-Montage.png)](models/prototypes/)

## PC-Monitor

Nur synthetische oder nicht personenbezogene Prüfwerte im isolierten Netz verwenden. Die CSV-Aufzeichnung ist standardmäßig aus. Mit `python tools/vo2max_realtime_data.py --record` werden lokale Klartextdateien erzeugt. [Datenhinweise](PRIVACY.md)

## Historische Referenz / Upstream reference

Die [Originaldokumentation von Lauri Peltonen](https://github.com/matluck/VO2Max_v2/blob/fd9d4d23c226db82083edc773c42148b402ae845/README.md) beschreibt eine andere Entwicklungsstufe. Ihre Hinweise zu Atemtests, Training und Stromversorgung gelten nicht für diesen Umbau. Für den aktuellen Stand siehe [Prüfstandsanleitung](models/prototypes/START.md).  
Historical material is provided for attribution only. Do not follow its human-use or battery instructions for this fork.

### Original notices · Lauri Peltonen

The historical disclaimer below refers to upstream materials. For this fork see [DISCLAIMER.md](DISCLAIMER.md). Mandatory liability remains unaffected.

#### Upstream disclaimer
This is not a medical device! Use at your own responsibility.

This repository contains code, models and similar for educational purposes only and are supposed 
to be used for reference. Everything is provided as is, without any warranty. The author is not 
liable for any damages or other liability arising from use of anything provided here.

#### Copyright
Copyright 2024, 2025 Lauri Peltonen

Licensed under GPLv3.

Drivers included in this repository may have their own licenses which are included in the relevant 
source files.

