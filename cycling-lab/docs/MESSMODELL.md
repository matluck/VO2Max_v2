# Referenz-Messmodell v0.1 — offline

## Voraussetzungen

- Offener Atemgaskreislauf, Umgebungsluft als Referenz.
- Repräsentativer, mengenbezogener, zeitlich passender Mittelwert des Ausatemgases.
- O₂- und CO₂-Anteile **trocken**, als dimensionslose Fraktionen (z.B. 0,2093).
- Ein- und Ausatemvolumina auf derselben STPD-Basis (0 °C, 1013,25 hPa, trocken).
- Keine automatische Annahme der Temperatur, Feuchte oder Kalibrierung eines realen Messgeräts.
- STPD-Ventilation ist nicht BTPS-Ventilation. VO₂ wird in L/min STPD ausgegeben; relative VO₂ in ml/kg/min.
- Die Algorithmen sind kein Ersatz für Atemwegprüfung, Gasanalysator-Validierung oder professionelle Spiroergometrie.

## 1. Volumen und Gasfraktion

Vor jeder Umrechnung die Messung auf mehrpunktkalibrierten Volumenstrom in tatsächlichem L/s beziehen. Die Kalibrierfunktion ist eine monotone, stückweise lineare Referenztabelle. Roh- und Referenzpunkte müssen in derselben physikalischen Zustandsbasis vorliegen; keine Extrapolation. Die Kalibrierkurve wird hier nicht aus echten Sensordaten geschätzt.

Zeitintegration in tatsächlichen Sekunden mittels Trapezregel; negative, außerhalb des kalibrierten Bereichs liegende oder zeitlich fehlende Abtastungen werden abgelehnt. Die Funktion akzeptiert ausschließlich einen separat validierten, nichtnegativen exspiratorischen Kanal.

Normierung:

    V_STPD = V_actual * [273.15 / (T_C + 273.15)] * [(P_abs - P_H2O) / 1013.25]
    F_dry = F_wet * P_abs / (P_abs - P_H2O)

Voraussetzung der zweiten Gleichung: Messwert ist eine tatsächliche feuchte Gasfraktion. Das Verhalten des konkreten elektrochemischen Sensors hängt von seinem Messprinzip, seiner Kalibrierung und Partialdruckabhängigkeit ab. Die Funktion darf nicht pauschal auf dessen Rohsignal angewandt werden.

Vaporpartialdruck muss als tatsächliche Größe bereitgestellt werden. Feuchtesensor und Kondensationsstrategie sind noch zu entwickeln. Die Dichtefunktion modelliert trockene Luft + Wasserdampf näherungsweise als ideales Gasgemisch, nicht die genaue Zusammensetzung ausgeatmeter Luft.

## 2. Aggregation

    F_E_mean = sum(V_E_i * F_E_i) / sum(V_E_i)
    VE = sum(V_E_i) * 60 / Fensterdauer_s

Nur vollständige, zusammenhängende Intervalle des exakt passenden Fensters werden ausgewertet. Das ist bei gemischten Gasproben wichtig: Ohne weitere Information kann man nicht beliebige Teile des Intervalls einem anderen Zeitfenster zuordnen.

Kein Vorwärtsfüllen, keine automatische Interpolation fehlender Messintervalle, keine automatische Erhöhung der O₂-Referenz. Default 60 s; bei echten Gasproben muss erst durch Prüfstandsmessung ein zulässiges Fenster samt Verzögerung festgelegt werden.

## 3. O₂-only

Annahme R = VCO2/VO2; standardmäßig R = 1,0, explizit dokumentiert.

    VI - VE = (1 - R) * VO2
    VO2 = VI * F_IO2 - VE * F_EO2
    VO2 = VE * (F_IO2 - F_EO2) / [1 - F_IO2 * (1 - R)]

Ist R = 1, resultiert die einfache O₂-Differenzmethode mit gleichgesetztem VI und VE. Bei abweichendem wahrem RER bleibt systematische Unsicherheit; eine RER-Annahme ist keine Messung. VCO2 und gemessener RER bleiben ohne CO₂ leer. VI ist eine Modellgröße.

## 4. Optional: Haldane (synthetisch)

Inerte Gase (v.a. N₂) werden im offenen Kreislauf als erhalten modelliert:

    F_IN = 1 - F_IO2 - F_ICO2
    F_EN = 1 - F_EO2 - F_ECO2
    VI = VE * F_EN / F_IN
    VO2 = VI * F_IO2 - VE * F_EO2
    VCO2 = VE * F_ECO2 - VI * F_ICO2
    RER = VCO2 / VO2

Die Einheit von VI, VE, VO2 und VCO2 ist L/min STPD, unter den oben genannten Voraussetzungen. Nicht für jede Situation ist die Haldane-Transformation geeignet. Eine relative VO₂ ist 1000 * VO2 / Körpergewicht_kg.

## 5. CSV-Vertrag

Eingabedatei: UTF-8, komma-separiert, Dezimalpunkt; alle folgenden Spalten nötig.

| Feld | Bedeutung |
|---|---|
| start_s, end_s | Beginn und Ende des belegten Zeitintervalls, monoton, ohne Überlappung |
| expired_l_stpd | Positives Gasvolumen für genau dieses Intervall, L STPD |
| feo2_dry | Repräsentative trockene O₂-Fraktion, 0..1 |
| feco2_dry | Trockene CO₂-Fraktion, in O₂-only leer möglich |
| status | Nur ok gilt als vollständig; sonst Fenster ablehnen |
| representative | true/false (oder 1/0); nur true darf in ein Fenster eingehen |

Die Werte status und representative sind explizite Zusicherungen der vorgelagerten Erfassung, keine vom Programm nachgewiesenen Eigenschaften. Die physikalische Repräsentativität der Gasprobe ist bei langsamem O₂-Sensor noch zu zeigen. Ungeprüfte oder aus dem Original-Livestream stammende Rohdaten dürfen nicht einfach als repräsentativ markiert werden: Das Original liefert in UDP weder passende integrierte Einzelgasvolumina noch die für diese Anwendung notwendigen Zeit-/Gültigkeitsnachweise.

Ausgabe: getrennte Einheiten, Modus, Eingabe-Qualitätsstatus, Grund bei Ablehnung; ungültige Analyseeinträge ohne Ergebnis. Der höchste Wert aus den gültigen Modellfenstern ist ein **modellierter Fenster-Peak**. Er ist keine VO₂max und keine Empfehlung zur Belastung. In O₂-only sind VCO₂ und gemessener RER nicht befüllt.

Der Vergleichswert legacy_unweighted_vo2_l_min ist ein absichtlich vereinfachter gleichgewichteter O₂-Differenzansatz auf denselben Simulationsintervallen. Er ist kein vollständiger Emulator der ursprünglichen Firmware (die einzelne Atemzüge und zeitgesteuerte Berechnung benutzt).

## 6. Quellen und Abgrenzung

- ADInstruments, Gasbilanz VO₂/VCO₂ und STPD: https://www.adinstruments.com/support/knowledge-base/how-calculate-vo2-and-vco2-channel-calculation
- ERS standardisation of cardiopulmonary exercise testing, 2019, doi:10.1183/16000617.0101-2018: https://publications.ersnet.org/lookup/doi/10.1183/16000617.0101-2018
- DFRobot SEN0322: https://wiki.dfrobot.com/sen0322/ — Hersteller nennt bis 15 s Ansprechzeit und keine Kondensation.
- Referenzcode des Originalprojekts: siehe UPSTREAM.md.
