# V0.7 Compact · Drei Varianten direkt an der Maske

**NEW · EXPERIMENTAL · 19.12.2026 · matluck / VO2Max_v2 · GPLv3**

**Gesperrtes Modell. Niemals aufsetzen, an einen Atemweg anschließen oder mit einer Zelle bestücken.** Der massive Stopfen ist absichtlich geschlossen. Keine Bauvorlage für eine funktionsfähige Atemmaske. [Sicherheit](../../../SAFETY.md) · [Produktsicherheit](../../../PRODUCT_SAFETY.md)

[OpenVO2-Compact.html](OpenVO2-Compact.html) über „Download raw file“ speichern und lokal im aktuellen Edge oder Chrome öffnen. [Compact-STEP.zip](Compact-STEP.zip) enthält A.step, B.step und C.step zur CAD-Ansicht. Die [V0.6-Tischstudie](../v0.6/) bleibt erhalten.

![Drei Varianten von vorn, offen und im Profil](Vergleich.jpg)

## Was passt und was bleibt offen?

Alle Entwürfe haben dieselbe Maskenhülle, einen gesperrten Messkopfplatz und vier gleich große Modulattrappen. Die Ausrichtung ändert sich. Die Elektronik sitzt unmittelbar um die mittige Reserve herum. Die Seitenbügel zeigen einen möglichen zusätzlichen Lastpfad zu vier Gurtpositionen. Die reale Befestigung fehlt.

| Kriterium | A · Seitlich | B · Vertikal | C · Ring |
|---|---:|---:|---:|
| Frontbreite × Höhe × Tiefe ab Anschluss, mm | 102 × 86 × 55 | 86 × 102 × 55 | 109 × 109 × 55 |
| Anbaumasse inkl. Bügel, geschätzt | 143 g | 143 g | 144 g |
| Gesamt mit angenommener Maske | 218 g | 218 g | 219 g |
| Schwerpunkt vor Bezugsebene der Maske | 74,8 mm | 74,8 mm | 74,9 mm |
| Statisches Nickmoment | 0,160 Nm | 0,160 Nm | 0,161 Nm |
| Gehäusewinkel im vereinfachten Profil | 14,1° | 10,7° | 9,1° |
| Deckel für Akku / O₂ / Druck | 1 / 1 / 1 | 1 / 1 / 1 | 1 / 2 / 2 |

**A ist der Kandidat für die nächste Bauraumprüfung.** A ragt am wenigsten nach oben und erleichtert den Zugriff auf die Sensoren gegenüber C. B ist bei knapper Frontbreite interessant. Die Breite des Querträgers von 96 mm kommt als eigene Randbedingung hinzu. Der Ring bringt in dieser Aufteilung keinen messbaren Gewichtsvorteil. Unterschiede unter einem Gramm sind bei diesen Annahmen praktisch bedeutungslos.

Die frühere Zielbox 90 × 75 × 55 mm und die Ziele unter 120 g Anbau bzw. 200 g Gesamtmasse bleiben verfehlt. 55 mm bezeichnen nur den Überstand ab Anschluss. Bis zur hintersten Polsterkante sind es insgesamt 144 mm. Auch die 250 € sind mit diesen Platzhaltern nicht nachgewiesen.

## Im Viewer prüfen

1. **Montage** zeigt den geschlossenen Entwurf. A, B und C wechseln, ohne das Modell neu auszurichten. Ziehen dreht. Rechte Maustaste und Ziehen verschiebt. Umschalt + Rad oder + und − verändern die Vergrößerung.
2. **Innen** zeigt die vier Modulplätze von vorn. Die Deckel lassen sich gemeinsam oder einzeln schalten. Ein Teil wählen und „Einzeln“ drücken. Maße sind umschließende Quader X × Y × Z in Einbaulage.
3. **Profil** zeigt den Schwerpunkt S der kompletten montierten Baugruppe. Er bleibt ein Gesamtwert, wenn Einzelteile ausgeblendet sind. Der Winkel ist ein reiner Geometrievergleich.
4. **Akku** zeigt Deckel II entfernt. Rad oder Schieberegler bewegt nur die Attrappe. Bei C müssen zum Ausbau der seitlichen Sensoren beide Hälften ab.
5. **Zerlegung** öffnet die Baugruppe. Die Animation illustriert die Anordnung nach dem Lösen. Sie ersetzt keine geprüfte Montagefolge.

![A mit geöffnetem Frontmodul](p04.jpg)

## Voraussetzungen der Rechnung

- Koordinaten in mm. X zeigt vom Gesicht weg, Y seitlich und Z nach oben. Den Ursprung bildet die Stirnfläche der Buchse aus V0.6. Die Polster-Bezugsebene liegt bei X = −89. Das vereinfachte Auge für den Seitenvergleich liegt bei X = −94 und Z = 75. Gemessen wird die Absenkung der Linie zur oberen vorderen Gehäusekante bei X = 33,4 gegenüber der Horizontalen. Höhere Winkel bedeuten im Modell mehr freien Raum nach oben. Weder reales Sichtfeld noch Kopfhaltung oder Maskenrand sind damit beurteilt.
- Frei angesetzte Massen in g: Maske inklusive gedachter Bebänderung 75, Blindkupplung 5, Messkopfreserve 15, O₂ 19, Differenzdruck 6, Controller mit Umgebungssensorik 8, Attrappe 25, pauschal 10 für zusätzliche Teile bei X = 12. Die Gruppenschwerpunkte stammen aus den gezeichneten Volumina. Gurte selbst sind nicht gezeichnet. Seitenbügel, Querträger, Rahmen und Deckel werden über das CAD-Volumen und 1,10 g/cm³ gerechnet. Die [Tabelle](comparison.csv) variiert nur diese Dichte von 0,95 bis 1,25. Das ist kein Unsicherheitsintervall der realen Masse.
- Statisches Moment bei horizontaler Achse aus Gesamtmasse × 9,81 m/s² × horizontalem Hebel zur Polsterebene. Keine Kräfte aus Bewegung oder Gurtspannung. Festigkeit, Verwindung, Rutschen unter Schweiß, Schnellabwurf und Befestigung sind ungeprüft.
- Der [SEN0322](https://www.dfrobot.com/product-2052.html) übernimmt nur die äußeren 37 × 27 × 24,5 mm aus V0.6. Die restlichen Modulgrößen sind Planannahmen, insbesondere die verkleinerte 30 × 20 mm Controllerplatine und das 46 × 24 × 16,4 mm Wechselmodul. Das Gehäuse hat keine Platinenhalter, keine vollständigen Dichtungen, Schrauben, Steckwege, elektrischen Anschlüsse, Schutzschaltung oder Leitungen. Das Kabel- und Montagebudget ist offen.
- **Messfunktion offen.** Die externe Kammer entfällt in dieser Platzstudie. Es existiert noch keine nachgewiesene kompakte Alternative. Auch Ventile, Trennung der Atemrichtungen, freie Atemwege, Materialverträglichkeit, Reinigbarkeit und Anschlussgeometrie sind ungeklärt. Vor einer weiteren Verkleinerung müssen die realen Module und diese Funktionen Platz finden.

## Prüfungen und Reproduktion

[layout.py](layout.py) erzeugt aus derselben Modellquelle drei Baugruppen mit je 23 CAD-Einträgen. Je 253 Paare werden auf überschneidende Hüllquader und bei möglicher Durchdringung auf positives Schnittvolumen geprüft. Grenzwert 0,00001 mm³. Für jedes der vier Module wird ein gerader Auszugsraum nach vorne gegen alle übrigen starren Baugruppen geprüft. Die davon betroffenen Deckel werden angegeben. Ohne Toleranzen, Werkzeuge, Rastnasen, Verkabelung und Schlauchführung. Beim STEP-Rückimport ergaben sich je 27 gültige Volumenkörper.

In einer Arbeitskopie im Verzeichnis V0.7 mit CadQuery 2.7.0 und NumPy ausführen. Überschreibt STEP, ZIP, CSV, Zwischenmodell und HTML. Node ab Version 20 wird nur zum Prüfen des Viewers gebraucht.

```powershell
py -3 layout.py
py -3 pack.py
node test.cjs
```

[Viewer](viewer.tpl) · [Packskript](pack.py) · [Rendererprüfung](test.cjs) · [Herkunft](../../../CREDITS.md). Der Viewer basiert auf V0.6. Automatisierte Projektionen im simulierten DOM sind kein Bedienungstest auf Windows.
