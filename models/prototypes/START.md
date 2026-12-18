# VO₂Max · Mechanik für den trockenen Prüfstand

> [!WARNING]
> [Produktsicherheit · fünf offene Anforderungen](../../PRODUCT_SAFETY.md) · Werkstoffe, Elektrik, Kleinteile, Hygiene und Atemmechanik sind ungeprüft. Auch keine Selbsttests.  
> **EXPERIMENTAL · Nur trockener Prüfstand mit stromloser Zellattrappe.** Nicht durch das Gerät atmen, keine Maske anlegen und keine echte Akkuzelle einsetzen. Blockade und CO₂-Rückatmung können schwere Verletzungen verursachen. Keine Trainings- oder Diagnoseentscheidungen aus Messwerten ableiten.  
> **Dry bench only.** Never breathe through the device or fit it to anyone. No live battery, exercise or medical use. Blockage and rebreathing can cause serious injury.  
> [Sicherheit / Safety](../../SAFETY.md) · [Zweck / Scope](../../INTENDED_USE.md) · [Haftung / Liability](../../DISCLAIMER.md)

Basis [zanppa/VO2Max](https://github.com/zanppa/VO2Max), [Fork matluck](https://github.com/matluck/VO2Max_v2/tree/fd9d4d23c226db82083edc773c42148b402ae845). Bearbeitung vom 18.12.2026 unter Beibehaltung der Projektlizenz, siehe [LICENSE](../../LICENSE). Die Venturi und die Sensorwege behalten ihre bisherige Geometrie. Das Paket ist ein mechanischer Versuch ohne Elektronik und ohne Freigabe zur Verwendung am Menschen.

## Der erste Auftrag für den Druckdienst

Nur diese drei Dateien aus Druck bestellen. Jede einmal in mm, 100 % Maßstab, Ausrichtung beibehalten. Die Teile bleiben voneinander getrennt.

1. Flanschprobe.stl bildet die Schraubpunkte und eine ebene Auflage nach. Sie ist eine vereinfachte Lehre und wird nicht in das Gerät eingebaut.
2. Pruefplatte.stl ist das abnehmbare Gegenstück. Die Dichtnut liegt beim Druck oben.
3. Probe-Druckkanaele.stl ist die bisherige 39 mm hohe Probe mit zwei gebogenen Druckwegen. Diese müssen frei bleiben. Keine Stützstrukturen in die Kanäle setzen.

Für einen FDM-Versuch mit 0,4-mm-Düse und 0,16-mm-Schichten beginnen. Schichtvorschau und eventuell nötige Außenstützen mit dem Druckdienst klären. Die Lage der Bohrungen im aufrecht gedruckten Grundkörper weicht von der Lage in der flachen Flanschprobe ab. Daher auch die endgültigen Bohrungen kontrollieren. Die drei Proben ersetzen keinen Dichtheitsnachweis. Ein Preisangebot wurde nicht eingeholt.

## Schritt für Schritt am Tisch

1. Stützreste entfernen. Trocken prüfen, ob die Platte plan auf der Flanschprobe liegt. Die vier Löcher haben Abstände von 39 und 22,5 mm. Die 3,2 mm starke Platte hat 3-mm-Durchgangslöcher. Die 2-mm-Kernlöcher sind 5,9 mm tief. Vier gewindeformende Kunststoffschrauben 2,5 × 8 mm aus derselben Familie wie die Originalschrauben sind ein Versuchswert. Die nominale Einschraubtiefe ist 4,8 mm. Auf der Probe von Hand über Kreuz anziehen und bei Rissen oder hohem Widerstand abbrechen. Die Platte ist kein Tragegriff. Wiederholtes Einschrauben kann Kunststoffgewinde verschleißen.
2. Für den mechanischen Dichtversuch eine flache elastische Ringprobe mit 37,2 mm außen, 32,8 mm innen und 1 mm Dicke vorsehen. Nutdurchmesser 38,3 und 31,7 mm, Tiefe 0,8 mm. Die angenommene Stauchung von 20 % ist ein Entwurfswert. Das STEP stellt die angenommene komprimierte Form vereinfacht dar. Dichtungswerkstoff, Rückstellvermögen und Anpresskraft sind offen. Die Dichtung gehört zwischen Grundkörper und Platte. Sie dichtet keinen Maskenkonus ab.
3. Die zentrale Bohrung Ø 22,4 mm ist eine Platzhalterbohrung für eine Passprobe. Eine echte 22-mm-Kupplung braucht das genaue Gegenstück, dessen Konus, Einstecktiefe, Befestigung, Dichtsitz und Ventilkonzept. Die Originalaufnahme und der ursprüngliche Maskenhalter sind für diesen Umbau nicht als kompatibel bestätigt. Die Platte nicht als Atemadapter benutzen.
4. [Druckwege P1 und P2](HYGIENE.md) nur am trockenen, begrenzten Prüfstand ohne Sensor auf Durchgang prüfen. Beide münden in denselben Hauptkanal. Luft am jeweils anderen Anschluss beweist daher allein keine Leckage. Eine unerwünschte Querverbindung lässt sich erst mit einer geeigneten Vorrichtung beurteilen, die beide Mündungen getrennt erfasst. Durchgang belegt weder Dichtheit noch Sauberkeit. Keine Werkzeuge einführen. Beide kleinen Sensordichtungen vor der Montage prüfen.
5. Erst nach den Proben Grundkoerper.stl und Deckel-Fase.stl bestellen. Grundkörper stehend, Auslass unten, äußerer Brim um etwa 6 mm als Ausgangspunkt. Stützen an den vier neuen Domen, an der Kammer und den Ausschnitten im Slicer kontrollieren. Keine eingeschlossenen Stützen. Die Deckelpassung bleibt stellenweise mit etwa 0,12 mm knapp. Erst leer anprobieren.
6. Bei abgenommenem Deckel die stromlose Zellattrappe Ø 14,2 × 50 mm seitlich einsetzen und herausnehmen. Die Griffmulden und vier Schlitze für zwei abnehmbare, isolierende Bänder sind neu. Je Band sind zwei gegenüberliegende Schlitze vorgesehen. Nur mit Attrappe testen, ob sich die Bänder lösen lassen und die Attrappe ohne Verrutschen halten. Die alten Haltelippen sind im Entnahmebereich entfernt. Ohne Rückhaltung kann die Attrappe herausfallen. Kontakte, Isolation, tatsächliche Zellmaße, Kabel, Schutzschaltung, Zugentlastung und mechanische Sicherung sind ungeprüft. Keine echte Zelle einsetzen. [Vier offene Akkuanforderungen](../../BATTERY_SAFETY.md).
7. Für eine spätere steckbare Verkabelung die Originalplatine beibehalten. Vor dem Löten Adern und Gegenstecker an beiden Enden beschriften. Leitungen bei der Trockenmontage aus dem Auszug, den Dichtflächen und dem Schraubenbereich führen. Die Stecker und die Platine sind nicht modelliert.

## Strömung und Feuchte

Der grüne Diffusor ist ein separates Vergleichsteil ohne Befestigung. Seine Öffnung wächst von 37 × 8 auf 43 × 12 mm mit halbkreisförmigen Enden über 36 mm. Die Flächen betragen rund 282 und 485 mm². Bei 120 l/min und 1,123 kg/m³ beträgt die ideale Obergrenze für die statische Druckrückgewinnung rund 18,6 Pa. Reibung, Strömungsablösung und das tatsächliche Geschwindigkeitsprofil sind darin nicht enthalten. Die Wirkung kann wesentlich kleiner ausfallen. Die ursprüngliche Kalibrierung kann sich verändern.

Für den Vergleich eine separate Aufnahme am Prüfstand verwenden. Stoß bündig ausrichten und Leckage prüfen. Jeweils ohne und mit Diffusor bei 0, 30, 60, 120, 180 und 240 l/min mit unabhängigem Referenzfluss dreimal messen. Druck zwischen Kammerzulauf und Umgebung separat vom Differenzdruck P1–P2 erfassen. Hohe Flüsse nur innerhalb der Grenzen des Prüfstands. Mit pulsierendem Volumen wiederholen. Diffusor nur weiterverfolgen, wenn der Gesamtwiderstand reproduzierbar sinkt und der kalibrierte Messfehler nicht zunimmt. Leere Messvorlage siehe Vergleich.csv.

[Sensirion SDP8xx](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf) und [DFRobot SEN0322](https://www.dfrobot.com/product-2052.html) setzen kondensationsfreie Bedingungen voraus. Kein zusätzliches Ablaufloch im Messweg, da Leckage die Messung verändern könnte. Nur mit trockener Prüfluft arbeiten. Bei Tropfen stoppen und Sensoren vor der Reinigung ausbauen. Kein wirksamer Kondensatschutz nachgewiesen. Vor einer späteren Nutzung müssen insbesondere Rückatmung, Totraum, Ventilausfall, Gesamtwiderstand, Materialien und Gaswechsel unabhängig geprüft werden.

## Dateien und Reproduktion

CAD enthält die bearbeitbaren Einzelteile. Flanschprobe und Grundkörper alternativ öffnen. Die übrigen Teile liegen in Montagekoordinaten, die STL separat in Drucklage. Unter Quelle liegen Hauptkörper v12 und der schon zuvor entlastete Deckel. Die für den früheren Druckkanal-Test verwendete Probe ist als STL beigefügt. Sie lässt sich aus dem originalen Hauptkörper per Schnitt mit einem Quader von (−39,14,−29,5) bis (−14,53,−10,5) in mm gewinnen, anschließend um −90° um X drehen.

Für erneute Berechnung Python mit CadQuery, NumPy und SciPy nutzen. Im entpackten Ordner bau.py, auslass.py, entnahme.py, wege.py, clean.py und validate.py nacheinander ausführen. Die Skripte ersetzen die erzeugten Dateien. Die Protokolle enthalten Volumenkontrollen in mm³, die Auszugshülle, Achsenproben und die Netzprüfung. Keine CFD, kein Slicer-Test, kein physischer Test. Maßhaltigkeit, Verschraubung und Dichtheit sind offen.
