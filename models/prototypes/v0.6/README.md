# V0.6 · Interaktive Geräteansicht

**NEW · EXPERIMENTAL · 19.12.2026 · matluck / VO2Max_v2 · GPLv3**

**Digitale Bauraumstudie. Nicht fertigen, nicht an Personen anschließen, keine Atemversuche, kein Akku.** Der Ventilblock ist ein offener Hohlraum ohne Schutzfunktion. [Sicherheit](../../../SAFETY.md) · [Offene Anforderungen](../../../PRODUCT_SAFETY.md)

[OpenVO2-V06.html](OpenVO2-V06.html) auf GitHub öffnen, **Download raw file** wählen und die lokale Datei in einem aktuellen Edge oder Chrome starten. Die HTML-Datei enthält das 3D-Modell. Sie verwendet keine externen Skripte oder Dienste. [Layout.step.gz](Layout.step.gz) enthält dieselbe Anordnung der starren CAD-Teile. Nach dem Entpacken lässt sich Layout.step etwa in FreeCAD öffnen.

![Offene Elektronikbox und Druckleitungen vor der schematischen Messstrecke](view0.jpg)

## In welcher Reihenfolge ansehen?

1. **Gesamt** zeigt die Anordnung mit ausgeblendeten Deckeln. „Montiert“ schließt die Box. Die blauen und violetten Linien verbinden P1 und P2 mit dem Drucksensor. Die orange Linie endet an einem Platzhalter für die Gasentnahme.
2. **Maskensitz** zeigt die Kupplung im Längsschnitt. Mit dem Mausrad oder Regler trennen und zusammenführen.
3. **Luftweg** zeigt die Verengung und den Übergang in den Mischraum. Türkise Pfeile markieren nur die beabsichtigte Richtung. Teile sind für den Schnitt halbiert.
4. **Elektronik** zeigt die Platinenplätze von oben. Haken neben der Probenhaube entfernen, um die O₂-Zelle freizulegen. Die Attrappe liegt rechts vom ESP32.
5. **Service** zeigt die Elektronik in Ebenen. „Ablauf“ bewegt die Teile zwischen beiden Endlagen. Die Animation trennt Baugruppen zur Anschauung. Sie simuliert keine durchgehend kollisionsfreie Bewegung.

Ziehen dreht, rechte Maustaste und Ziehen verschiebt. Umschalt + Rad oder + und − verändern die Vergrößerung. Auf einem Touchscreen lassen sich zwei Finger auseinanderziehen. Ein Bauteil auswählen und „Einzeln“ drücken. „Maße“ zeigt X, Y, Z des umschließenden Quaders in Einbaulage. Bei einem Schnitt beziehen sich die Maße weiterhin auf das ganze Bauteil. „↺ Ansicht“ setzt die aktuelle Ansicht zurück.

![Schnitt durch die symbolische 22F-Aufnahme, das gelbe 22M-Gegenstück und die Ventilreserve](view1.jpg)

## Was ist belegt?

| Bereich | Grundlage | Grenzen |
|---|---|---|
| Maskenreferenz | [Intersurgical Alterna ClearFlex](https://www.intersurgical.com/products/anaesthesia/alterna-clearflex-economy-silicone-anaesthetic-face-masks), 8848004, Größe 4, 22F | Nur Schnittstellenwahl. Die Hülle ist frei modelliert. Gesichtsform, Befestigung, Dichtsitz und Eignung für Sport fehlen. |
| Kupplung | Komplementäres 22M als Ziel | Symbolische Zylinder mit 18 mm Überdeckung. Kein geprüfter Konus, keine Dichtung, keine Rückhaltung. |
| Ventilraum | Platzreserve am Anschluss | Keine Ventile. Keine getrennten funktionierenden Atemwege, Blockadesicherung oder Begrenzung der Rückatmung. |
| Messkopf | [Firmware](../../../Src-PlatformIO/src/sensorTask.cpp) mit Ø 26 und 19 mm als Rechengrundlage | Kreisquerschnitte mit frei gewählten Übergängen. Weder der ursprüngliche gedruckte Kanal noch eine kalibrierte Geometrie. |
| Gasweg | [V0.4](../v0.4/) als Größenvergleich | Der leere Zylinder Ø 90 × 160 mm hat rechnerisch 1,018 l. Keine nachgewiesene Durchmischung. Im Modell ist nur die kontinuierliche Variante zu sehen. Die ideale volumenproportionale Probe aus V0.4 bleibt ein Rechenvergleich. |
| O₂ | [DFRobot SEN0322](https://www.dfrobot.com/product-2052.html) mit 37 × 27 × 24,5 mm | Nur der umschließende Quader ist durch das Datenblatt belegt. Zelle und Stecker sind symbolisch. Die Haube reserviert Bauraum. Entnahme, Rückführung und Feuchteschutz fehlen. |
| Differenzdruck | [Sensirion SDP811-500Pa](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf) mit zwei Schlauchanschlüssen als Kandidat | Keine Nachbildung der Herstellerzeichnung. Rohrabstand, Gehäuse, Durchführung und Steckverbindung offen. |
| Elektronik und Akku | Entwurf einer Box mit 246 × 118 × 49 mm einschließlich Deckel | ESP32, BMP390, SHT4x und Wechselmodul sind reservierte Bauräume. Keine funktionale Leiterplatte, elektrischen Kontakte oder Schutzschaltungen. |
| Tischauflage | Zwei Sättel unter der externen Kammer | Kein Tragsicherheitsnachweis. Der lange starre Aufbau visualisiert die Reihenfolge auf dem Tisch. Er darf nicht an der Maske hängen. |

## Was wurde digital geprüft?

![Serviceansicht mit angehobenen Platinen, Deckeln und stromloser Attrappe](view4.jpg)

- 28 CAD-Einträge in 18 auswählbaren Baugruppen. Der Modellgenerator filtert 378 Paare über die Hüllquader und berechnet bei möglicher Durchdringung das Schnittvolumen. Beim Ausgangsstand gab es keine überlappenden Einträge oberhalb 0,00001 mm³.
- Die seitlichen Durchführungen wurden oben geöffnet. Für den senkrechten Ausbau prüft das Skript die überstrichenen Quader nach dem Abnehmen der vorherigen Gruppen. Reihenfolge laut [Prüflog](CAD-check.txt), nummeriert im Code ab 0. Zuerst beide Deckel, dann Haube, O₂, Drucksensor, ESP32, Umweltsensoren, Attrappe und Trägerplatine.
- STEP-Rückimport ergab 62 gültige Volumenkörper, da einzelne Einträge mehrere Körper enthalten. Die drei farbigen Verbindungslinien sind nur im HTML-Viewer zu sehen. Die Linien liegen als Orientierung über der Ansicht und können verdeckte Stellen markieren.
- Kein Test von Toleranzen, Druckbarkeit, Steckkräften, Schlauchbiegung, Kabelverlauf, Schraubenzugang, Wärme, Spülbarkeit, Kosten oder Masse. Die modellierten Komponenten schweben teilweise auf reservierten Montagehöhen. Mechanische Befestiger fehlen.
- Der nächste Schritt ist der Abgleich der Anschlusszeichnungen und einer tatsächlich erhältlichen sicheren Ventileinheit, bevor die Schnittstelle festgelegt werden kann. Der bisherige Budgetansatz von 250 € ist offen.

## Reproduktion

In einer Arbeitskopie im Verzeichnis V0.6 mit Python, CadQuery 2.7.0 und NumPy ausführen. Die Befehle überschreiben die generierten Dateien. Node.js ab 20 ist nur für die Rendererprüfung erforderlich.

```powershell
py -3 layout.py
py -3 pack.py
node test.cjs
```

[CAD-Quelle](layout.py) · [Viewer-Quelltext](viewer.tpl) · [Packskript](pack.py) · [Rendererprüfung](test.cjs) · [Herkunft des Forks](../../../CREDITS.md). Der Viewer nutzt DecompressionStream und einen lokalen Software-Renderer. Der Node-Test prüft die fünf Ansichten, alle Einzelansichten und weitere Zustände mit nachgebildetem DOM. Ein Test der Bedienung in Windows ist noch offen.
