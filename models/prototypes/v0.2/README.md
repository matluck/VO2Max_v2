# Mechanik V0.2 · Öffnungsprobe für den Prüfstand

**NEW · EXPERIMENTAL · 18.12.2026 · matluck / VO2Max_v2 · GPLv3**  
**Nur trockene, stromlose Passprobe.** Keine Maske anschließen, keine Person testen, keinen Akku einsetzen. Die schmale Messstrecke kann die Atmung gefährlich behindern.  
**Dry fit only. No breathing, human testing, mask or live battery.**

[Sechs Einzelteile als STEP-Baugruppe](Montage.step) · [Parametrische Quelle](build.py) · [Prüfergebnis](Test.txt) · [Risiken und Nachweise](Pruefplan.csv)

## Interaktive 3D-Montage · NEW · 19.12.2026

[VO2Max-3D.html](VO2Max-3D.html) öffnen, rechts oben **Download raw file** wählen und die heruntergeladene HTML-Datei im Browser starten. Die sechs STL-Netze sind enthalten. Die Ansicht funktioniert offline. GitHub zeigt die Datei als Quelltext.

- Mausrad vorwärts montiert, rückwärts trennt die Teile. Alternativ den Regler, die Endpositionen oder „Ablauf“ verwenden. Auf Touchscreens zwei Finger auseinanderziehen oder zusammenführen.
- Ziehen dreht, rechte Maustaste und Ziehen verschiebt. Umschalt + Mausrad oder + und − verändern die Vergrößerung. In der Einzelansicht zoomt das Rad direkt.
- Ein Teil anklicken und „Einzeln“ wählen oder per Häkchen verdeckende Teile ausblenden. „Baugruppe“ holt alle Teile zurück.
- „Maße · mm“ zeigt die montierte Gruppe oder ein gewähltes Teil von oben, vorn und von der Seite. Die Tabelle ergänzt die Maßlinien. CAD-Nennmaße ohne Toleranzangaben. Die Öffnungsbewegung illustriert die Anordnung nach Entfernen der Schrauben. Keine physikalische Simulation.

Für Entwickler aktualisiert [pack.py](pack.py) mit Python und NumPy die eingebetteten Netze aus den sechs STLs im selben Ordner. Bei Geometrieänderungen auch Z-Versätze, Maßdaten, Beschriftungen und Bewegungen mit build.py abgleichen.

![Links die grüne Messstrecke, rechts das blaue Fach mit orangefarbener Attrappe. Schrauben sind ausgeblendet.](Ansicht.jpg)

## Was wir prüfen wollen

Lässt sich die gesamte Kanaloberfläche nach dem Öffnen einsehen? Lassen sich Messkopf und Stromversorgungsmodul unabhängig wechseln? Die separate Grundplatte hält beide Baugruppen nebeneinander. Sie übernimmt das Lochraster 39 × 22,5 mm der [früheren Platte](../bau.py). Bohrungen, Höhen und Funktion sind geändert. Kein direkter Ersatz im bisherigen Gerät. Das alte Gehäuse bleibt unverändert.

Der offene Kanal läuft in X-Richtung von der kurzen Einlaufseite zur langen Erweiterung. Die Breite fällt von 12 auf 8 mm und steigt wieder auf 12 mm, bei 10 mm Höhe. P1 liegt bei x = −25 mm, P2 bei −6 mm. Beide Bohrungen sind gerade, Ø 2 mm. Alle Maße sind neue Versuchsmaße. Die ursprüngliche Venturi-Kennlinie gilt hier nicht. Der Deckel schafft eine neue, bislang ungedichtete Fuge. Es gibt keine funktionierende Maskenkupplung, Ventile, Schläuche, Elektronik oder Gasentnahme.

## Passprobe in fünf Schritten

1. Für eine erste Ansicht unter Windows die STL-Links direkt auf GitHub öffnen. Für die günstigste mechanische Probe genügen [Kanal](Kanal.stl) und [Druckplatte](Druckplatte.stl). Beim Druckdienst mm, 100 % und die hinterlegte flache Orientierung angeben. Keine Stützen in die Bohrungen legen. Vor einem Auftrag Preis und erreichbare Toleranzen prüfen.
2. Druckplatte abheben. Kanal und Übergänge mit Licht ansehen. Beide Druckbohrungen von beiden Seiten prüfen. Bei Graten, Rissen, losen Resten oder verschlossenen Öffnungen abbrechen und Befund fotografieren. Die Zapfen sind keine geprüften Schlauchanschlüsse.
3. [Basis](Basis.stl) mit engem Vierlochbild nach vorn legen. Kanal und Druckplatte aufsetzen. P1 muss über dem breiten Einlauf und P2 über der Engstelle sitzen. Das symmetrische Lochbild erlaubt Fehlmontage. Vor und nach dem Aufsetzen Lage prüfen.
4. [Fach](Fach.stl) hinten aufsetzen, nur den [stromlosen Block](Block.stl) einlegen und mit dem [Deckel](Deckel.stl) schließen. Block 50 × 25 × 16 mm, nominell 0,5 mm Spiel je Seite und oben. Die Maße dienen nur der Platzplanung. Keine Kontakte, Rückhalteprüfung, Wärmeabfuhr oder elektrische Schutzfunktion.
5. Für die komplette Probe je vier M3-Durchgangsschrauben mit Kopf-Ø maximal 6 mm und Muttern verwenden. Klemmlängen vorne 22 mm, hinten 26,5 mm. Schraubenlänge nach Mutter und Scheiben wählen. Muttern liegen unter der Platte, daher auf zwei Randauflagen abstellen. Nur von Hand leicht anlegen. Bei Verzug oder Klemmen stoppen. Nacheinander beide Seiten öffnen und auf vollständig entnehmbare Teile prüfen. Lose Befestiger zählen und wieder einsammeln.

## Was bereits geprüft wurde

Mit CadQuery 2.7.0 und NumPy in einer Arbeitskopie `python build.py` ausführen. Überschreibt STEP und STL im selben Ordner. Der Code prüft Volumenkörper, STL-Kanten und Dreiecke, Kollisionen, Schraubenfreiraum, senkrechte Entnahme nach Lösen der Schrauben, Druckbohrungen und drei Kanalquerschnitte. Der STEP-Export enthält sechs Teile in Montagelage, die STLs liegen einzeln auf der Druckebene. CAD-Prüfungen erfassen weder Fertigungstoleranzen noch Dichtheit, Reinigbarkeit oder Haltbarkeit.

## Welche Teile könnten den gedruckten Messkopf ersetzen?

| Vergleichskandidat | Herstellerangabe | Offene Entscheidung |
|---|---|---|
| [Hamilton 281637, Datenblatt S. 1](https://www.hamilton-medical.com/dam/jcr%3Ab8ef47c8-c2fa-47d5-8378-7fb9198ff7fc/Flow-sensor-tech-specs-EN-689568.00.pdf) | Differenzdruck, Klappe, patientenseitig OD22/ID15, 0–180 l/min, kurzzeitig 260 l/min, funktioneller Totraum unter 11 ml | Spitzenfluss, Druckkennlinie, Leitungsdynamik, Wiederverwendung und Kosten klären. Der Minutenmittelwert allein reicht nicht. |
| [Intersurgical 2742000, Datenblatt S. 2](https://www.intersurgical.com/content/files/60076/-471991130) | Separater Erwachsenensensor, Verpackungseinheit 25. Für das Set 2740000 sind 9,5 ml Totraum angegeben. | Einzelbezug, Anschlusszeichnung, Grenzwerte und Kennlinie für den Einzelsensor anfordern. |

Beide sind Vergleichsobjekte. Keine Passung oder Eignung für Sportmessungen belegt. Erst das konkrete Maskenmodell und die Zeichnung des Messkopfs entscheiden über 22F oder 22M. Zusätzliche Adapter möglichst vermeiden. [ISO 5356-1](https://www.iso.org/standard/54851.html) betrifft die Steckgeometrie. Ein 22-mm-Nennmaß belegt keine Konformität. Die [TPU-Studie](https://www.nature.com/articles/s41598-025-25851-2) untersucht ein anderes System.

Für das Gesamtziel von 150 € vor der Beschaffung Bruttopreis, Mindestpackung, Versand, Druckdienst, Messmittel und Ersatzteile getrennt erfassen. Derzeit liegt kein belastbarer Gesamtpreis vor.

## Hygiene und nächste Entscheidung

Beim künftigen Wechselkopf gehören beide Druckabzweige und alle feuchteexponierten Leitungen zur entnehmbaren Einheit. Einmalteile nach Vorgabe verwerfen. Für Mehrwegteile müssen Reinigung, Trocknung, zulässige Zyklen und Prüfung nach der Aufbereitung dokumentiert sein. Eine hydrophobe Barriere allein verhindert keine Kondensation. O₂-Probenleitung und Wasserabscheider separat bewerten. Keine pauschale Harz- oder Epoxidfreigabe. Siehe [Hygieneanalyse](../HYGIENE.md).

Alle fünf [Sicherheitsbereiche](../../../PRODUCT_SAFETY.md) bleiben offen. Vor einer weiteren Stufe Prüfgrenzen begründen und unabhängig prüfen lassen. Keine automatisierte Freigabe durch bestandene Tests. [Akkuanforderungen](../../../BATTERY_SAFETY.md) · [Projektursprung](../../../CREDITS.md)
