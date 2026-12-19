# OpenVO₂ Ramp Studio · Browser 0.5

**NEW · EXPERIMENTAL · 19.12.2026 · matluck / VO2Max_v2 · GPLv3**

[OpenVO2.html](OpenVO2.html) auf GitHub öffnen und über **Download raw file** speichern. Im Windows-Explorer doppelklicken. Kein Server, Konto, Installationspaket oder Netzwerkzugriff erforderlich. Deutsch, English, Español, Français, Italiano und 中文 stehen im Menü oben rechts.

**Eigenständiger Workout-Planer.** Keine Verbindung zum DIY-Atemmessgerät, keine VO₂-, Laktat- oder FTP-Bestimmung. Kein automatischer Trainerzugriff. [Sicherheit des Prototyps](../../SAFETY.md) beachten. Nie mit der DIY-Maske trainieren. Maximalbelastungen nur bei geklärter Eignung. Vorab die Stoppfunktion am Zielgerät prüfen. Bei Beschwerden sofort abbrechen. Die Pläne sind unvalidierte Entwürfe. Der Generator prüft weder medizinische Eignung noch Leistungsgrenzen des Trainers.

## In vier Schritten

1. **Profil prüfen.** 300 W und 74 kg sind Beispielwerte. FTP aktualisieren. Die letzte Rampenspitze oder eine eigene Schätzung ist optional. Ohne FTP auf Manuell wechseln, FTP leeren, Spitze sowie Start und Anstieg eingeben. Gewicht ist optional und dient nur der relativen Leistungsanzeige.
2. **Kurve ansehen.** Adaptiv startet bei gerundeten 40 % der FTP und schätzt ohne Vorwert die Spitze auf 140 % der FTP. Das sind veränderbare Planannahmen. Der Anstieg wird aus der Differenz und der Zieldauer berechnet und auf 0,1 W/min gerundet. Bei 300 W FTP und zehn Minuten resultieren 120 W Start und 30 W/min. Der Regler zeigt die einzelnen Sekunden. Das Protokoll passt sich während der Fahrt nicht an.
3. **Protokoll sichern.** JSON enthält Einstellungen und Phasen. Beim erneuten Laden prüft die Software ihre Übereinstimmung. Für Folgetests gleiche Datei und Leistungsquelle nutzen. Die Zahlen werden nach dem Schließen nur über bewusst gespeicherte Dateien wiederhergestellt.
4. **Workout exportieren.** Das Format der Zielsoftware wählen. Vor jeder Nutzung nach dem Import die Zeiten, Wattwerte, FTP, Stufenzahl und Abschaltmöglichkeit prüfen. Wenn eine Plattform kürzt oder umrechnet, ist keine Gleichwertigkeit belegt.

## Grenze einer Workout-Datei

Drei Minuten locker bei 60 % der Startleistung, zwei Minuten bei Startleistung, Rampe mit optionaler Reserve und fünf Minuten locker. Kein automatisch ausreichendes individuelles Aufwärmprogramm. Der Marker bezeichnet den rechnerischen Schnittpunkt der linearen Rampe mit der erwarteten Leistung. Bei Stufen zählt jeweils der gerundete Sollwert zum Stufenbeginn, auch bei einer verkürzten letzten Stufe. Die tatsächlich höchste Stufe kann daher von der Marke abweichen.

Das Beispiel hat 22 Minuten und 75 Schritte. Die Marke liegt nach 15 Minuten Gesamtzeit. Die voreingestellte Reserve erhöht den Sollwert zwei weitere Minuten bis zur letzten Stufe von 475 W. Sie kann auf 0 gesetzt werden. Ein Abbruch kann jederzeit vor der Marke nötig sein. Danach folgt in der Datei Erholung. Eine ausgeschöpfte Datei ist kein Beweis für Ausbelastung.

| Datei | Verwendung und Grenzen |
|---|---|
| JSON | Festhalten und erneutes Laden des Protokolls in dieser Version |
| CSV | Sollwerte pro Sekunde, Zeit ab 0, Dezimalpunkt. Kein Aktivitätsimport |
| FIT | Binäres Rad-Workout mit absoluten Wattzielen, nur für Stufen. Gerätespezifische Schrittgrenzen beachten |
| ZWO | Relativ zur FTP. Für glatte Rampen wird ein Ramp-Abschnitt erzeugt |
| ERG | Watt als Zeitpunkte, zwei Punkte zur Darstellung eines Lastsprungs |
| MRC | Wie ERG, relativ zur FTP in Prozent |

Bei ZWO und MRC muss die App dieselbe FTP verwenden. Reale Importe auf Wahoo, Garmin, COROS, MyWhoosh, Zwift oder einem Trainer sind noch ungeprüft. Keine universelle Gerätekompatibilität zugesichert. [FIT Workout File](https://developer.garmin.com/fit/file-types/workout/)

## Ist-Leistung vergleichen

Zuerst den ursprünglichen Plan laden. Eine einzelne FIT-Aktivität mit Zeitstempeln und Wattdaten oder eine eigene UTF-8-CSV laden. Bei CSV werden einfache Spalten ohne Anführungszeichen, getrennt durch Komma oder Semikolon, erwartet. Bei Semikolon ist ein Dezimalkomma möglich. Beispiel für drei Sekunden direkt am Rampenbeginn einer vollständigen Aufzeichnung

```csv
elapsed_s,power_w,hr_bpm
300,120,112
301,122,113
302,119,113
```

Der Zeitpunkt 0 ist bei FIT der erste zeitgestempelte Record. CSV nutzt die übergebene Sekundenzahl. Für 30 s zusätzliche Voraufnahme den Planstart auf 30 setzen. Beginnt die Aufnahme erst bei der Rampe, −300 eingeben. Keine automatische Pausenkorrektur. Das Programm nutzt die verstrichene Zeit, pro Sekunde den letzten Record. Die violette Kurve zeigt die Ist-Leistung. Der mittlere absolute Wattfehler vergleicht nur vorhandene Werte der Rampe einschließlich Reserve mit dem Soll. Fehlende Werte werden nicht als 0 interpretiert. Ein frühzeitiger Abbruch verringert die Abdeckung. Die höchste aufgezeichnete Herzfrequenz in der Rampe wird bei vorhandenen Pulsdaten angezeigt. Keine automatische Diagnose der Ausbelastung.

Der lokale Import ist auf 16 MB und 100.000 Zeilen bzw. Records begrenzt. Unterstützt wird eine einzelne binäre FIT-Aktivität mit standardisierten Record-Feldern, kein ZIP, keine Workout-Datei als Ist-Daten. Daten bleiben im Arbeitsspeicher. Heruntergeladene Protokolle enthalten persönliche Leistungsdaten und ggf. das Gewicht.

## Entwicklung

JavaScript, CSS und Übersetzungen sind in der HTML-Datei enthalten. Ohne Abhängigkeiten. Für Entwickler prüft `node test.cjs` die Rechenlogik, Sprachtexte, Formularzustände mit simuliertem DOM, Exportstruktur, FIT-Prüfsummen und synthetische Aktivitätsdaten. Dies ersetzt keinen Browser- oder Gerätetest.
