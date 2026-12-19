# V0.4 · Was verzerrt den Spitzenwert im Rampentest?

**NEW · EXPERIMENTAL · 19.12.2026 · matluck / VO2Max_v2 · GPLv3**

Ausschließlich synthetische Daten. Keine Anleitung für einen Test am Menschen. Keine Änderungen am Gerät, an der Firmware oder an der Windows-Liveanzeige. Die [Sicherheitsanforderungen](../../../PRODUCT_SAFETY.md) bleiben offen.

## Entscheidung

Vor einem Sensorkauf untersuchen, ob die O₂-Probe das gesamte ausgeatmete Volumen repräsentiert. Die ausgewählte Form des Gasverlaufs dominiert in diesem Versuch. Die neue Auswertung verwirft Rampen mit Bereichsüberschreitung. Die experimentelle Zeitkorrektur bleibt deaktiviert für reale Anwendungen.

![Modellkurven für die 600 Sekunden lange Rampe](ramp.svg)

## Vergleich mit demselben künstlichen Eingang

Referenz ist der höchste vollständige 30-s-Mittelwert des Produkts aus bekanntem Momentanfluss und bekanntem O₂-Defizit. Die Einheit ist l/min unter gleichen Gasbedingungen. Dieser vereinfachte O₂-only-Vergleich isoliert Messkettenfehler. Er ist weder eine physiologische Referenz noch eine VO₂max-Bestimmung.

| Variante | Spitzenwert in l/min | Abweichung zur jeweiligen Referenz |
|---|---:|---:|
| Referenz des Hauptfalls | 4,625 | – |
| Kontinuierliche Mischung, 1 l, T90 15 s | 5,289 | +14,36 % |
| Gleiche Daten mit versuchsweiser Trendkorrektur | 5,288 | +14,33 % |
| Nur T90 auf 1 s verkürzt | 5,102 | +10,31 % |
| Nur Mischvolumen auf 2 l erhöht | 4,939 | +6,79 % |
| Ideale volumenproportionale Probe je abgeschlossenem Impuls, T90 15 s | 4,588 | −0,79 % |
| Gegenprobe mit gleichförmigem O₂-Anteil innerhalb des Impulses, 1 l, T90 15 s | 4,583 | −0,84 % |

Die Gegenprobe hat eine eigene Referenz von 4,621 l/min. Sie zeigt, warum sich die +14,36 % nicht auf das reale Gerät übertragen lassen. Auch die −0,79 % sind kein erreichter Genauigkeitsnachweis. Die ideale Probe erhält im Modell das exakte flussgewichtete Gasgemisch aus den Eingangsdaten. Dieser Informationsvorteil lässt sich aus einem einzelnen trägen Sensorsignal nicht einfach per Software zurückgewinnen. Die Volumina sind Rechengrößen, keine Bauvorgaben.

## Drei getrennte Entwicklungsfragen

**Test.** Die künstliche Rampe steigt von 150 auf 400 W. Verglichen werden 15, 25 und 30 W/min bei gleicher normierter Eingangsform. Die Belastungsdauer ändert sich, die modellierte Physiologie reagiert darauf nicht. Aus dem Vergleich folgt keine optimale Rampensteigung für eine Person. Je 60 s vor und nach der Rampe gehören nur zur Signalerzeugung. Pro Sekunde endet ein Auswertefenster. Nur volle 30 s innerhalb der Rampe zählen. Bei 25 W/min ergeben sich 571 Fenster.

**Software.** Das Modell erfasst 50 Werte pro Sekunde, bildet die Drei-Werte-Schwelle bei 1 Pa aus [V0.3](../v0.3/) nach und verwendet für jeden Kopf die zugehörige ideale Kennlinie. Bei einem Start werden die vier Werte zusammen verbucht. Dadurch entsteht an Zeitfenstergrenzen eine kleine Zuordnungsabweichung. Bei einem simulierten Wert über 500 Pa bleiben beide auszugebenden Spitzenwerte im Vergleich leer. IN_RANGE bezeichnet nur den Druckbereich. Für reale Daten muss die Software auch Ausfälle, festhängende Grenzwerte und unbekannte Kalibrierungen erkennen. Die Versuchsvariante addiert zur gemessenen Defizitfraktion die Differenz zweier aufeinanderfolgender 5-s-Mittel geteilt durch 5 s und multipliziert mit 15 s / ln(10). Sie setzt auch bei schnelleren Sensoren absichtlich dieselbe Zeitkonstante an. Für den Geschwindigkeitsvergleich immer raw_pct verwenden.

**Geometrie.** Die virtuelle T400-Kennlinie erreicht bei einer Endventilation von 125 l/min rund 330 Pa, bei 160 l/min rund 540 Pa. V0.2 überschreitet in beiden Fällen die Grenze. Die ursprüngliche Firmware-Kennlinie bleibt mit 158 bzw. 259 Pa darunter, ist jedoch bei kleinen Flüssen weniger empfindlich. Dies sind ideale Messstellendifferenzen. Ein Nachweis von Gesamtwiderstand, sicherem Gasweg, realer Kopfform oder Fertigungstoleranzen fehlt. T400 bleibt eine Vergleichskurve. Keine neue STL aus diesen Daten ableiten.

## Modellannahmen und Grenzen

- Halbwellensinus über 60 % jeder Periode, anschließend Nullfluss. Frequenz linear von 22 bis 50 Impulsen pro Minute. Ventilation linear von 35 bis 125 oder 160 l/min. Die Spitze liegt bei etwa dem 2,62-Fachen der momentanen Ventilationsvorgabe.
- Das mittlere O₂-Defizit fällt von 4,5 auf 3,7 Prozentpunkte. Im Hauptfall variiert es mit dem Faktor 1 − 0,65 cos(πu), u ist die relative Ausatemphase. Dadurch ist zu Beginn mehr Sauerstoff in der Gasprobe als am Ende. Die Gegenprobe verwendet Faktor 1. Diese frei gewählten Kurven sind keine Messwerte.
- Im kontinuierlichen Modell verdrängt der Impuls Gas in einem ideal durchmischten Volumen. Pro Schritt wird der Anteil 1 − exp(−ΔV/V) ersetzt. Während des Nullflusses bleibt die letzte Mischung am Sensor. Der Sensor läuft weiter, obwohl in dieser Phase kein Volumen zur Referenz beiträgt. Das kann späte Gasanteile übergewichten. Im idealen Chargenmodell wird nach Ende jedes Impulses sein volumenproportionaler Mittelwert bis zum nächsten Ergebnis gehalten.
- Der modellierte Sensor folgt einem Verzögerungsglied erster Ordnung mit frei gewähltem T90 von 1, 7,5 oder 15 s. Rundung der O₂-Konzentration auf 0,15 oder 0,10 Vol.-% oder ohne Rundung. Diese Parameter bilden keine vermessene Hardware ab.
- Die 55 Szenarien sind deterministische Varianten, keine unabhängigen Wiederholungen. Keine Aussage zu Streuung, CO₂-Korrektur, Gastransport in Schläuchen, Feuchte, Leckage, Drift oder menschlicher Leistungsfähigkeit.

## Reproduzieren unter Windows

Python 3, keine Zusatzpakete. In diesem Ordner ausführen. Die letzten beiden Befehle ersetzen die drei CSV-Dateien und die Grafik.

```powershell
py -3 -m unittest -v
py -3 ramp.py
py -3 chart.py
```

[Simulation](ramp.py) · [Tests](test_ramp.py) · [Grafikcode](chart.py) · [55 Szenarien](comparison.csv) · [Sekundenwerte des Hauptfalls](trace.csv) · [30-s-Fenster](windows.csv)

Bei den CSV-Dateien gilt Komma als Trennzeichen und Punkt als Dezimalzeichen. Die Prozentsätze beziehen sich auf die getrennt bestimmten Maxima. Die Nennleistung in trace.csv ist der letzte Punkt der jeweiligen Sekunde. Die Sekundenwerte des Hauptfalls beginnen vor Rampenstart. Für den Vergleich mit Hardware wären die synchronisierten Rohdaten erforderlich.

## Nächster Prüfentscheid

Für eine unabhängige Prüfung zuerst zeitlich synchronisierte Referenzsignale für Fluss und Gasanteil mit unterschiedlichen Verläufen innerhalb eines Impulses beschaffen. Zeitantwort der gesamten Probenleitung bestimmen. Daten zur Anpassung und Bewertung trennen. Erst danach entscheiden, ob eine kontinuierliche Probe genügt und welche Temperatur-, Gas- und Durchflusssensorik das Budget rechtfertigt. Keine Freigabe aus Simulationswerten.
