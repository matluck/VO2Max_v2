# Compact V0.8 · A8 und A7

**Nur digitale Bauraumstudie und trockener Prüfstand. Der Atemweg ist absichtlich blockiert. Niemals aufsetzen, hindurchatmen oder eine echte Zelle einsetzen.** Keine Freigabe für Sport oder Selbsttests. [Produktsicherheit](../../../PRODUCT_SAFETY.md)

[OpenVO2-V08.html](OpenVO2-V08.html) herunterladen und lokal in einem aktuellen Edge oder Chrome öffnen. Mausrad bewegt die Teile zusammen und auseinander, Umschalt + Mausrad zoomt. Zum Vergleich in der Seitenansicht A8 und A7 umschalten. Für Maße eine Baugruppe wählen und die Bemaßung einschalten. Die Maße beschreiben Hüllkästen ohne Toleranzen.

![Aufbau, offene Fächer und Seitenansicht](V08.jpg)

[Explosionsansicht](p04.jpg) · [STEP-Baugruppe als ZIP](A8-STEP.zip) · [Vergleichsdaten](comparison.csv)

## Was sich am Kopf ändern würde

Die Seitengehäuse beginnen jetzt 18 mm hinter der Buchsenebene. Das bringt die Module 20 mm näher zur Maskenschale. Die Mitte ragt noch 43 statt 55 mm vor. Einschließlich des Rückversatzes beträgt die gesamte Bautiefe der Frontgruppe 61 mm. Breite und Höhe ändern sich von 102 × 86 auf 103 × 83 mm.

| Modellgröße | A7 | A8 |
|---|---:|---:|
| Anbau | 143 g | 137,4 g |
| Mit angenommener Maske | 218 g | 212,4 g |
| Horizontaler Abstand Schwerpunkt zur Polsterebene | 74,82 mm | 64,94 mm |
| Statisches Moment um diese Ebene | 0,160 Nm | 0,135 Nm |

Das Ziel von unter 120 g Anbau und unter 200 g insgesamt bleibt offen. Moment = Gesamtmasse × 9,81 m/s² × horizontaler Abstand bei waagerechter Buchsenachse. Das ist kein gemessenes Drehmoment am Nacken. Die orange Linie im Profil betrachtet nur die Gehäusekante. Die Maskenschale kann das Sichtfeld stärker begrenzen.

Annahmen in Gramm je Gruppe sind Maske mit gedachten Bändern 75, Stopfen 5, Messkopf 15, O₂ 19, Differenzdruck 6, Controller 8, Pack 25, Reserve 10 bei x = 12 mm. Für übrige Teile gilt CAD-Volumen × 1,1 g/cm³. Die Randwerte in der CSV variieren nur die Dichte. Tatsächlicher Messkopf, Befestigungen, Leitungen und Elektrik können die Rechnung erheblich verändern.

## Montageidee und offene Passungen

Zwei seitliche Bügel sollen über einen Querträger die Last in vier Bandpunkte leiten. Der zentrale Stopfen dient der Lageansicht. Er ist weder eine geprüfte 22F-Verbindung noch als alleinige Halterung vorgesehen. Kontaktflächen haben keine Befestigung. Die Bänder selbst fehlen. Die Maske ist eine Referenzform ohne konkretes Kaufmodell.

| Platz | Grundlage | Freiraum bis Deckel |
|---|---|---:|
| I oben | [DFRobot SEN0322](https://www.dfrobot.com/product-2052.html) 37 × 27 × 24,5 mm | 11,5 mm |
| I unten | [Sensirion SDP811-500Pa](https://sensirion.com/products/catalog/SDP811-500Pa) 29 × 18 × 27,05 mm | 8,95 mm |
| II oben | [Seeed XIAO ESP32C3](https://wiki.seeedstudio.com/XIAO_ESP32C3_Getting_Started/) 21 × 17,8 mm, Höhe angenommen 5,6 mm | 15,4 mm |
| II unten | Stromlose Attrappe 46 × 24 × 16,4 mm | 4,6 mm |

Pro Modul sind zwei rückseitige Auflagen vorgesehen. Jeder Deckel hat zwei Bohrungen Ø 2,6 mm im Abstand 76 mm über Ø 2 mm Sacklöchern. Die Auflagen halten die Module noch nicht fest. Schrauben, Gewinde, Toleranzen und Sicherung gegen Herausfallen fehlen. Bauteilkonturen, Stecker und Stutzen sind schematisch. Es gibt keine geprüften Platinenlochbilder oder reservierten Wege für Schläuche, Kabel, externe Antenne, BMP390 oder SHT4x. Die restliche Tiefe allein garantiert keinen passenden Biegeradius.

Die CAD-Prüfung umfasst 276 Teilepaare, vier Bohrungsachsen und die geraden Entnahmewege beider Deckel und aller vier Module nach Öffnen des jeweiligen Fachs. Sie prüft keine Montage mit Leitungen oder Werkzeug, keine Festigkeit und keine Passform am Gesicht.

## Kann eine kleine Gasprobe repräsentativ sein?

[sampling.csv](sampling.csv) vergleicht 24 synthetische Szenarien aus [V0.4](../v0.4/ramp.py). Das gelbe Volumensymbol Ø 18 × 8 mm ist massiv. Sein rechnerisches Volumen beträgt 2,036 ml. Es ist kein funktionsfähiger Gasweg.

Bei idealer Durchmischung bestimmt der Quotient aus Probenstrom und Volumen die Austauschgeschwindigkeit. Ein ideal proportionaler Teilstrom von 0,2035752 % hat im Modell bei 2,036 ml dieselbe Dynamik wie der volle Strom bei 1 l. Der Code prüft die Gleichheit vor Rundung. Das garantiert noch keine repräsentative Probe.

Die Simulation verwendet 50 Hz, 60 s Vorlauf, 600 s Rampe von 150 bis 400 W, synthetischen Endwert 125 l/min und einen angenommenen O₂-T90 von 15 s. 400 W ist nur eine Modellgrenze. Verglichen werden die höchsten vollständigen 30-s-Mittelwerte von Fluss × O₂-Differenz im Sekundenraster, einmal mit wahrem und einmal mit simuliertem Gassignal. Das ist eine Hilfsgröße, keine VO₂max-Bestimmung.

| O₂-Differenz im Ausatemabschnitt bei obigem Teilstrom | ohne Verzug | 40 ms Regelverzug |
|---|---:|---:|
| Konstant innerhalb des Abschnitts | +0,25 % | +0,25 % |
| Innerhalb des Abschnitts ansteigend | +13,47 % | +21,30 % |

Nur die Regelung des Teilstroms folgt dem verzögerten Fluss. Bei Nullfluss stoppt die Entnahme. Das Gas wird ohne Transportverzug angenommen. Der Sensor läuft auch in den Pausen weiter. Idealer Durchfluss, keine Quantisierung, keine Feuchte, keine Druckverluste und keine Leckage. Die Zahlen sind keine Vorhersagen für Menschen oder Sensorfehler. Eine kontinuierliche Probe wird vorerst nicht als Messlösung übernommen.

## Nächster Prüfstand

1. Reale Maske und Module vermessen und wiegen. Stecker, Schlauchradien, Verriegelungen und Werkzeugzugang zuerst am offenen CAD prüfen.
2. Ausschließlich am Prüfkopf mit Gewichtsattrappen die Last auf beide Seitenbügel geben. Bei identischen Nick- und Drehbewegungen A7 und A8 auf Relativbewegung, bleibenden Versatz, gelöste Teile und Risse vergleichen. Schon ein gelöstes Teil beendet den Versuch.
3. Separat auf dem Gasprüfstand eine volumenanteilig gesammelte Probe pro Zeitfenster gegen kontinuierlichen Teilstrom und eine zeitlich synchronisierte Referenz vergleichen. Phasenfehler und Kondensat gesondert untersuchen. Ventile, Atemwiderstand, Totraum, CO₂-Rückatmung und Hygiene bleiben ungeklärt.

## Reproduktion

Neue Arbeit im Fork matluck/VO2Max_v2 auf Basis von V0.7. Ursprungsprojekt von Lauri Peltonen, siehe [Projekt](../../../README.md). GPL-3.0. Aus diesem Ordner mit den Nachbarversionen im Checkout ausführen.

- Python mit CadQuery und NumPy für `python layout.py`, danach `python pack.py`.
- Node 20+ für `node test.cjs --preview`. Der Test rendert beide Varianten in einer simulierten Browserumgebung. Für die optionalen Vorschaubilder folgt `python previews.py` unter Linux mit Pillow, Inkscape und DejaVu Sans.
- Python für `python sampling.py`.
