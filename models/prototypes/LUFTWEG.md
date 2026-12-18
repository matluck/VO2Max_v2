# Luftweg und Gehäuse getrennt bewerten

**CONCEPT · 18.12.2026** · [Sicherheit](../../SAFETY.md) · [Kontaktregister](Kontaktregister.csv) · [Prüfanforderungen](../../PRODUCT_SAFETY.md)

Nur trockener Prüfstand mit stromloser Zellattrappe. Keine Atemversuche, auch nicht zur Dichtheitsprüfung. Dieser Entwurf beschreibt eine mögliche Weiterentwicklung. Er ändert keine druckbare Geometrie.

## Was der Bestand zeigt

Das [STEP-Modell des Grundkörpers](CAD/Grundkoerper.step) im [geprüften Stand](https://github.com/matluck/VO2Max_v2/tree/7c383dc23544d05c5fc4a191dbeec4cf6b0c907a) wurde als ein gültiger Volumenkörper eingelesen. Im CAD liegen die Mündungen der beiden Druckabgriffe bei Y ≈ 25,0 und 48,1 mm. Ihr Durchmesser beträgt jeweils 2 mm. Die umlaufende Wand der Messkammer, der verengte Kanal und beide Abzweige gehören zum selben Teil wie die Elektronikhalterungen. Die abnehmbare Prüfplatte trennt nur den Eingang. Sie lässt die übrigen benetzten Flächen im Gehäuse.

Das Register unterscheidet den vorgesehenen Ausatemweg von möglicher Exposition bei Rückfluss, Leckage oder Ventilfehler. Eine mögliche Exposition ist keine Aussage über ihre tatsächliche Höhe. Werkstoff, Prozess, Charge und Nachweis getrennt belegen. Unbekannte Angaben bleiben offen.

## Entscheidung für den nächsten Entwurf

| Option | Vorteil | Offene Grenze | Entscheidung |
|---|---|---|---|
| Bestehender einteiliger Druck | Geringster Umbau, vorhandene Auswertung | Verdeckte Kanäle bleiben im Grundkörper | Als trockene Referenz behalten |
| Dokumentierter, austauschbarer Durchflusskopf | Kann den Fertigungs- und Reinigungsaufwand für den Luftweg senken | Kennlinie, Druckbereich, Rückhaltung, Gasanschluss, Aufbereitung und Preis unbekannt | Zuerst Unterlagen und Abmessungen vergleichen |
| Eigener herausnehmbarer Einsatz | Form und Schnittstellen frei wählbar | Zusätzliche Dichtstellen und vollständiger eigener Material- und Hygieneaufwand | Erst weiterverfolgen, wenn kein vorhandener Kopf passt |

Die gesamte Messstrecke einschließlich Messkammer, Druckabzweigen und der gasberührten O₂-Schnittstelle betrachten. Ein gekaufter Durchflusskopf allein löst die Feuchte- und Hygienefragen an den Sensoren nicht. Außerhalb dieser Grenze sollen Deckel, Display, Elektronik und Zellfach verbleiben. Den bisherigen Entwurf als geometrische Referenz erhalten. Ob das vorhandene Gehäuse passt, ist erst mit den Maßen des Messkopfs feststellbar.

## Vor einer Bestellung

1. Für jeden Kandidaten Artikelnummer, Maßzeichnung, Kontaktwerkstoffe, Herstellerzweck, Einmalgebrauch oder Aufbereitung, dokumentierte Druckverlustkurve, Kennlinie, zulässige Feuchte, Einbaulage, Totraum und Lieferkosten erfassen. Fehlende Angaben als offen markieren.
2. Anschluss und Strömungsrichtung mit dem tatsächlichen Gegenstück prüfen. Die 22,4-mm-Prüfbohrung ist keine Kupplung. Keine neue Geometrie allein aus dem Nennmaß ableiten.
3. Druckbereich, Nullpunkt, Ansprechzeit und Datenformat mit der Originalelektronik abgleichen. Eine andere Messstrecke braucht eine eigene Kennlinie. Kosten einschließlich Sensoren, Adapter, Druckdienst und Ersatzteilen mit dem 150-Euro-Ziel vergleichen.
4. Erst bei ausreichenden Unterlagen eine unbestromte Passprobe und einen trockenen Referenzvergleich planen. Keine Sicherheitsfreigabe aus CAD-Passung oder einzelnen Materialangaben ableiten.

## Quellen und Grenzen

- [FDA zur Aufbereitung enger Kanäle](https://www.fda.gov/medical-devices/reprocessing-reusable-medical-devices/factors-affecting-quality-reprocessing) als technische Orientierung.
- [Sensirion SDP8xx, Medienverträglichkeit](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf) und [DFRobot SEN0322](https://www.dfrobot.com/product-2052.html). Kondensierende Bedingungen sind nicht abgedeckt.
- Die Prüfung umfasst die CAD-Geometrie. Materialverträglichkeit, Reinigbarkeit, tatsächliche Rückströmung, elektrische Sicherheit und Eignung für Menschen sind nicht nachgewiesen.
