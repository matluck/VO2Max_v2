# Projektanforderungen und Entwicklungs-Backlog

## Nicht verhandelbare Ziele

- Erste Version für Smarttrainer; perspektivisch mobil für Radfahren/Laufen.
- Günstige, verfügbare Standardmodule; Ziel Gesamtgerät 150 EUR, nicht als abgesicherter Preis.
- Vollständige Quellen, Schaltplan, editierbare CAD-Dateien, Stückliste, Bau-/Reparaturanleitung und Kalibrierverfahren offen veröffentlichen.
- Betrieb lokal ohne Abo, Windows-Unterstützung, CSV.
- Möglichst wenig Löten, keine eigene Platinenfertigung, kein eigener 3D-Drucker nötig.
- Integriertes leicht wechselbares, geschütztes und sicher konfiguriertes Akkumodul, dafür kompatible Anschlüsse dokumentieren. Keine Nutzung während des Ladens einplanen; elektrische Sicherheit fachlich prüfen.
- Jedes Verschleißmodul separat zugänglich. Keine verklebten Verbrauchsteile. Keine Notwendigkeit proprietärer Verbrauchskartuschen.
- CO₂ als spätere Erweiterung vorbereiten, nicht für v1 verpflichtend.
- Atemgasführung, Totraum, Atemwiderstand, Rückatmung, Leckagen, Kondensation und Hygiene fachlich prüfen. Kein Test am Menschen mit ungeprüftem System.

## 0.1: Softwarebasis (dieses Paket)

- [x] Referenz-Gasmodell und explizite Einheiten
- [x] O₂-only-Annahme sichtbar, optionales CO₂-Modell getestet
- [x] Volumengewichtung bei nachweislich passenden Gasproben
- [x] Repräsentativitäts- und Integritätsprüfung für vorbereitete Daten
- [x] Referenz-Flowkurve und tatsächliche Zeitintegration
- [x] Reproduzierbare Simulationsdaten und Vergleichs-CSV
- [x] Dokumentierter kleiner Upstream-Patch, Vorab-Anwendungsprüfung
- [ ] ESP32-Integration, Firmware-Build und Hardware-Test (nächste Phase)

## 0.2: Messdaten-Vertrag und Hardware-Prüfstand

1. Definiere eine versionierte Aufnahme-Schnittstelle mit monotonen Zeitstempeln, Sequenzzählern, Einheiten, Sensorausfallstatus, Kalibrier-ID und Modellmodus.
2. Prüfe Sensor-Firmware inkl. Adressen und Schnittstellen. SDP810-500Pa (Schlauchanschluss) hat laut Datenblatt I²C-Adresse 0x25; Original SDP801 0x26. Der bisherige Patch ändert diese nicht.
3. Definiere und verifiziere den Differenzdruck-/Durchflussmesskopf auf einem Prüfstand mit Referenzvolumen und mehreren Volumenströmen. Beurteile Bias und Wiederholbarkeit statt nur Korrekturfaktor. Keine STPD-Vermischung mit Kalibrierung.
4. Gasmodul separat überprüfen: Ansprechverhalten, Wiederholbarkeit, Drift und Feuchteeinfluss; repräsentative gemischte Gasprobe und zeitliche Zuordnung sind zentrale offene Designfragen. Keine Schätzung einer angeblich schnellen Sensorantwort aus bloßem häufigen Abfragen.
5. Dokumentiere Versorgung, Ersatzteile, Steckertypen, mechanische Befestigung und Austauschverfahren. Die endgültige Hardwareauswahl ist noch nicht freigegeben.
6. Softwareausfall führt zu verworfener Messung; niemals als klinische Sicherheitsfunktion ausgeben.

## 0.3 und später

- Prüfstandskalibrierung mit geeigneten Referenzen (bekannte Gaszusammensetzungen und Referenzvolumen/-fluss).
- Fachliche Prüfung des gesamten Atemsystems, der elektr. Sicherheit und Hygiene; erst danach externe Validierung unter professioneller Aufsicht.
- Windows-Live-Anwendung, Trainer-/HF-Daten synchronisieren, CSV, Kalibrierassistent. Lokaler Betrieb.
- CO₂-Hardware nachrüstbar; ihre Kennwerte und Messbereich für Ausatemgas prüfen.
- Änderungen im Fork matluck/VO2Max_v2 reviewen, danach schrittweise integrieren. Upstream-PRs nur nach Review und Validierung.
