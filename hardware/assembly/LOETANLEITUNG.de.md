# Ganz einfach löten – Schritt für Schritt (Deutsch)

> **Lötübung ohne Strom, ohne Akku und ohne Atemmessgerät.** Kein Netzspannungsgerät öffnen, keine Lithiumzelle löten oder verändern. Der konkrete Kabelbaum und die spätere Trägerplatine sind noch nicht freigegeben. Die folgenden Schritte üben das Löten einer gewöhnlichen 2,54-mm-Stiftleiste auf einer unbestückten Übungsplatine. Nicht an empfindlichen Sensoren anfangen.

## 1. Was muss ich für unser Projekt löten?

Möglichst wenig. ESP32 und BME280 bevorzugt mit bereits verlöteten Stiftleisten, SEN0322 mit passendem Herstellerkabel. Für den SDP810 die passende Verbindung erst nach Prüfung der tatsächlichen Sensorvariante wählen. Falls eine Stiftleiste werkseitig montiert ist, **nicht erneut löten**. Der zukünftige Träger soll austauschbare Steckmodule statt direkt eingelöteter Sensoren verwenden.

## 2. Werkzeug und Arbeitsplatz

- Temperaturgeregelte Lötstation mit geeigneter kleiner Spitze und sicherem Ablageständer.
- Elektronik-Lötzinn (bleifrei, mit geeignetem Elektronikflussmittel; keine Sanitär-/säurehaltigen Flussmittel). Herstellerangaben zu Temperatur und Material beachten.
- Hitzefeste Unterlage, Halterung oder kleine dritte Hand, Schutzbrille, gute Beleuchtung.
- Geeignete lokale Lötrauchabsaugung. Kopf aus dem Rauch halten, nicht über die Lötstelle beugen.
- Einfache Lochraster-Übungsplatine, 2,54-mm-Stiftleiste, Multimeter; bei Bedarf Entlötlitze.

Nie neben Lebensmitteln arbeiten, nachher Hände waschen. Kinder/Haustiere fernhalten. Spitze, frisch gelötete Teile und ausgetretenes Lötzinn nicht berühren. Lötkolben immer in den Ständer ablegen. Alle Stromquellen vorher trennen. Keine Leistung, Batterie oder USB am Übungsstück.

## 3. Erst üben – eine Stiftleiste, vier Pins

### Schritt A: Positionieren

Stecke die Stiftleiste gerade durch die vorgesehenen Löcher einer Übungsplatine. Die Kunststoffleiste sitzt an der Oberseite; die zu verlötenden Pinenden stehen auf der Unterseite heraus. Nicht an der falschen Seite des Steckers löten. Mit einer Halterung sichern.

    Steckseite
       | | | |
      [=======]  Kunststoffleiste
    ═══════════  Platine
       | | | |
    Lötseite

### Schritt B: Lötkolben vorbereiten

Station einschalten, Temperatur gemäß den Angaben des Lötzinn- und Platinenherstellers einstellen. Spitze reinigen und mit einer dünnen Zinnschicht benetzen. Nicht überhitzen. Lötrauchabsaugung vor Beginn einschalten.

### Schritt C: Ersten Pin anlöten

1. Spitze gleichzeitig an das **Lötauge und den Pin** halten, damit beide erwärmt werden.
2. Eine kleine Menge Lötzinn an die erwärmte Verbindung führen, nicht nur auf die Spitze.
3. Sobald die Verbindung benetzt ist, erst das Zinn wegnehmen, dann den Kolben. Lötkolben zurück in den Ständer.
4. Nicht bewegen, bis die Verbindung abgekühlt ist. Wenn das Zinn nicht schnell fließt, abbrechen und abkühlen lassen. Nicht lange an einem Pin heizen.

    Pin  |
         |        Lötzinn →
       __|__  Lötauge
    ═════════ Platine
          ▲
       Lötspitze berührt Pin und Lötauge

### Schritt D: Ausrichtung prüfen

Nach dem ersten Pin prüfen, ob die Stiftleiste noch gerade sitzt. Ist sie schief, nicht mit Gewalt biegen. Bei der Korrektur oder Entlötung im Zweifel erfahrene Hilfe holen.

### Schritt E: Restliche Pins löten

Die übrigen Pins nacheinander genauso löten. Lötspitze bei Bedarf reinigen und neu dünn verzinnen. Abkühlen lassen.

## 4. Sichtkontrolle und Durchgangstest (stromlos)

| Gut | Problem |
|---|---|
| Lötzinn hat Pin und Lötauge gleichmäßig benetzt. | Zinnkugel sitzt nur auf dem Pin oder Lötauge. |
| Kein Kontakt zu den Nachbarpins. | Lötbrücke zwischen zwei Pins. |
| Stift gerade und fest. | Stift wackelt, Lötauge abgelöst, Kunststoff geschmolzen. |

Bleifreies Lot muss nicht glänzend sein; matt allein ist kein sicherer Fehlerindikator. Mit einer Lupe prüfen. Mit dem Multimeter im Durchgangsmodus am **stromlosen isolierten Übungsstück** kontrollieren: Pin zu seinem eigenen Lötauge soll verbunden sein, benachbarte einzelne Lötaugen dagegen nicht. Bei einer tatsächlich bestückten Leiterplatte können Nachbarpins konstruktiv verbunden sein – dort nur nach geprüftem Schaltplan beurteilen.

Wenn eine Brücke, ein beschädigtes Lötauge oder ein unklarer Messwert vorliegt: **nicht einschalten**. Übe an einer neuen Übungsplatine oder hole fachkundige Hilfe. Ein erfolgreicher Übungsdurchgang ersetzt die elektrische Überprüfung des realen Aufbaus nicht.

## 5. Erst danach das Projekt

1. Kaufen wir möglichst Module mit vormontierten Pins.
2. Beim echten Aufbau werden genaue Fotos, Steckrichtung, Pinbezeichnung und Platzierung pro Modul veröffentlicht, wenn die realen Teile geprüft sind.
3. Die [v0.2-Prüfstandsanleitung](../bench/START_HERE.de.md) erklärt die Software und dokumentierte Sensoranbindung. Vor Sensoranschluss sind Pinbelegung, 3,3-V-Kompatibilität, Last und I²C-Pull-ups fachkundig zu prüfen.
4. Zukünftige Trägerplatine: erst mit Schaltplan, Layout, Stückliste und geprüfter Anschlussfolge löten. Keine Batterie anschließen oder laden, keine Atemverbindung herstellen, keine unbekannte Stromversorgung testen.

Für die endgültige Version werden die Schritte durch echte Fotos der tatsächlich ausgewählten Platine und Module ergänzt. Derzeit ist dieses Dokument **eine Lötübung**, keine fertig validierte Montageanleitung für das VO2Max-Gerät.

## Referenzen

- [Adafruit Guide to Excellent Soldering](https://learn.adafruit.com/adafruit-guide-excellent-soldering)
- [HSE: Solder fume exposure](https://www.hse.gov.uk/asthma/solderers.htm)
- [Espressif DevKitC](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide_v2.html)

GPL-3.0-or-later.
