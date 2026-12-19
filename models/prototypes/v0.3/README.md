# V0.3 · Messbereich und Fehlerquellen

**NEW · EXPERIMENTAL · 19.12.2026 · matluck / VO2Max_v2 · GPLv3**  
Reines Rechenmodell. Keine Hardwareänderung, keine Atemversuche, kein Akkubetrieb. Die [Sicherheitsanforderungen](../../../PRODUCT_SAFETY.md) bleiben offen. Modellwerte beziehen sich auf einen simulierten Prüfstand und erlauben keine Aussage über die Sicherheit oder die erreichbare VO₂max-Genauigkeit.

## Entscheidung bei 200 bis 250 € Gesamtziel

Zuerst den Zusammenhang zwischen Durchfluss, Differenzdruck und Software klären. Den vorhandenen SEN0322 als Vergleich belassen. Noch keinen O₂-Sensor kaufen. Den SDP811-500Pa als Schlauchvariante mit Adresse 0x26 prüfen, einen vorhandenen SDP801 als Referenz behalten. Die Schlauchvariante erleichtert den Austausch. Die Dynamik der Leitungen bleibt zu messen.

| Rechenmodell | 1 Pa erreicht bei l/min | 500 Pa erreicht bei l/min | Druckdifferenz bei 300 l/min |
|---|---:|---:|---:|
| FW26_19 · idealisierte Firmware-Geometrie | 26,0 | 580,8 | 133 Pa |
| V02 · Öffnungsprobe | 8,3 | 185,9 | 1.302 Pa |
| T400 · hypothetische Kennlinie | 18,0 | 402,5 | 278 Pa |

Die Spitzen sind Momentanwerte. Der Druckunterschied der Messstellen ist kein Maß für den gesamten Atemwiderstand. T400 ist eine frei gewählte Vergleichskurve mit 400 Pa bei 360 l/min und 100 Pa Reserve im Modell. Sie legt weder eine Geometrie noch einen zulässigen Atemwiderstand fest.

## Zwei Fehler getrennt betrachten

1. **Falsche Umrechnung.** [sensorTask.cpp](../../../Src-PlatformIO/src/sensorTask.cpp) verwendet Kreisdurchmesser 26 und 19 mm. [V0.2](../v0.2/build.py) hat 120 und 80 mm². Bei identischer Druckdifferenz, gleicher Dichte und ohne Korrektur ergibt die Firmware idealisiert das 3,124-Fache des V0.2-Flusses. Dieser Faktor ist keine Kalibrierung. Die tatsächliche Form des Originalkanals kann ebenfalls von den Firmware-Annahmen abweichen.
2. **Grenzen der Erfassung.** Für die folgenden Impulse wird jedes Modell mit seiner eigenen richtigen Kennlinie zurückgerechnet. Damit lassen sich zusätzliche Effekte aus Abtastung, Start-/Stoppregel und einer angenommenen Begrenzung isolieren.

| Spitze eines 1-s-Halbsinus | FW26_19 | V02 | T400 |
|---|---:|---:|---:|
| 20 l/min | kein Start | −5,2 bis −4,1 % | −46,6 bis −43,9 % |
| 60 l/min | −6,1 bis −5,0 % | −0,28 bis −0,05 % | −2,1 bis −1,4 % |
| 300 l/min | −0,06 bis +0,02 % | außerhalb, simuliert ca. −22,6 % | −0,03 bis +0,02 % |

Abweichung des integrierten Volumens vom mathematischen Soll über 20 Abtastphasen. Außerhalb des Sensorbereichs ist das Ergebnis grundsätzlich ungültig. Das Modell deckelt bei 500 Pa nur zur Veranschaulichung. Das reale Verhalten kann anders sein. Auch T400 scheitert bei kleinen Impulsen. Den Startschwellwert erst nach Messung von Rauschen und Nullpunktdrift verändern.

## Wie viel würde eine feinere O₂-Anzeige bringen?

Isolierte Empfindlichkeiten bei 120 l/min, O₂-Differenz 4,00 Prozentpunkten und identischen Bezugsbedingungen. Die vereinfachte Gleichung ohne CO₂ liefert hier 4,80 l/min. Jeder Effekt wird einzeln betrachtet.

| Änderung | Betrag der VO₂-Änderung | Relativ |
|---|---:|---:|
| Volumenfehler 3 % | 144 ml/min | 3 % |
| O₂-Versatz 0,10 Prozentpunkte | 120 ml/min | 2,50 % |
| Halber Schritt bei 0,15 Vol.-% | 90 ml/min | 1,875 % |
| Halber Schritt bei 0,10 Vol.-% | 60 ml/min | 1,25 % |

Die letzten beiden Zeilen modellieren nur Rundung einer einzelnen ausgeatmeten Konzentration bei exakt bekanntem Eingangswert. Der Unterschied von 30 ml/min entspricht bei 74 kg etwa 0,41 ml/kg/min. Keine garantierte Verbesserung. Keine Addition der Zeilen zu einer Gesamtgenauigkeit. Offen bleiben Gaslaufzeit, Drift, Wasserdampf, Leckage, dynamische Antwort, Volumenbezug und die Näherung gleicher ein- und ausgeatmeter Volumina ohne CO₂.

Der [SEN0322](https://www.dfrobot.com/product-2052.html) bietet 0,15 Vol.-% und eine angegebene Antwortzeit bis 15 s. Der [SEN0465](https://wiki.dfrobot.com/sen0465/) bietet 0,10 Vol.-% und T90 bis 15 s. Die Angaben belegen keine schnellere dynamische Messung. Der Treiber der Ausgangsfirmware adressiert den SEN0322. Für den SEN0465 wären Schnittstelle, Protokoll und Messverhalten separat zu prüfen.

## Budgetentscheidung

Gerundete Preisorientierung für Einzelstücke inklusive deutscher MwSt., ohne Versand, Stand der Recherche 19.12.2026. Vor Bestellung neu prüfen.

| Sensorpaar | Kosten ungefähr | Rest bei 200 € | Rest bei 250 € |
|---|---:|---:|---:|
| [SEN0322](https://www.digikey.de/de/products/detail/dfrobot/SEN0322/13166313) + [SDP811](https://www.digikey.de/de/products/detail/sensirion-ag/SDP811-500PA-D/22169051) | 88 € | 112 € | 162 € |
| [SEN0465](https://www.digikey.de/de/products/detail/dfrobot/SEN0465/15997364) + SDP811 | 122 € | 78 € | 128 € |

Die übrigen Komponenten, Druckdienst, Messmittel und Versand sind aus dem Rest zu decken. Kein Nachweis eines vollständigen Geräts unter 250 €. Zugang zu Referenzmessungen zuerst klären, gegebenenfalls leihen. Kein Aufpreis für ein Display vorgesehen.

## Nächster Prüfentscheid

- Für jede Messkopf-ID eine eigene Kennlinie und Gültigkeitsgrenzen dokumentieren. Unbekannte Kombination oder Bereichsüberschreitung muss später die Auswertung sperren. Die Bestandsfirmware wurde hier nicht geändert.
- Zuerst trockene Referenzdaten mit Zeitstempel, Referenzfluss, Differenzdruck, Temperatur, Druck und Kopf-ID auswerten. Nullsignal und mehrere Spitzen bei identischen Leitungen vergleichen. Kalibrierung und unabhängige Verifikation mit getrennten Datensätzen durchführen.
- Vorläufiges Entwicklungsziel für den definierten Nutzbereich sind maximal 3 % Volumenabweichung je unabhängig geprüftem Profil und keine unerkannte Bereichsüberschreitung. Den tatsächlichen Nutzbereich erst aus Referenzprofilen begründen. Messunsicherheit der Referenz berücksichtigen.
- O₂-Kandidaten getrennt auf Offset, Drift und Zeitantwort gegenüber einer qualifizierten Referenz prüfen. Erst ein Systemvergleich kann eine Aussage zur VO₂-Genauigkeit liefern.

## Reproduktion unter Windows

Im Ordner mit Python 3 ohne Zusatzpakete ausführen.

```powershell
py -3 -m unittest -v
py -3 simulate.py
```

[simulate.py](simulate.py) erzeugt [pulse.csv](pulse.csv) neu. [Tests](test_simulate.py) prüfen Einheiten, Umkehrung, Geometriegrenzen, Schwelle und Begrenzung. Ausgangsstand 387bfb1. Ideale stationäre Bernoulli-Beziehung je Zeitschritt, Luftdichte 1,20 kg/m³, Durchflusskoeffizient 1. K = A₂ / √(1 − (A₂/A₁)²) in mm². Q = 0,06 K √(2 Δp / ρ) in l/min. Analytisches Referenzvolumen 2 Qmax T / (60 π) in Litern.

Die isolierten positiven Halbsinusimpulse dauern 1 s. Abtastung alle 20 ms, Startoffset 0 bis 19 ms. Bei drei Werten ab 1 Pa wird der Vorwert mitgezählt. Nach drei Werten bis 1 Pa endet die Integration. Kein vollständiger Firmware-Emulator. Sensorfehler, Leitungen, Turbulenz, Fertigung, Hysterese, Feuchte und Gastransport sind nicht simuliert. Siehe [Sensirion SDP8xx, Datenblatt](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf).
