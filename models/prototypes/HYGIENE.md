# H1 · Zugänglichkeit der Druckwege

**OFFEN · 18.12.2026 · Keine Anwendung am Menschen.** [Produktsicherheit](../../PRODUCT_SAFETY.md) · [Kontaktregister](Kontaktregister.csv)

Der einteilige Grundkörper bleibt ein trockener Prüfstand. Für eine spätere wiederverwendbare Ausführung ist keine ausreichende Reinigung oder Trocknung nachgewiesen. Die abnehmbare Platte legt die Innenflächen der beiden Messabzweige nicht frei.

## Geometrische Stichprobe

Geprüft wurde [Grundkoerper.stl](Druck/Grundkoerper.stl), Git-Blob `bba6876518ced0460768eef728666142439825cd`. Das zugehörige STEP hat den Git-Blob `638e8c8275cb5751801d81068cb0b0eb60b0e0c9`. Für jeden Abzweig wurden in drei parallelen Ebenen je 241 Stationen zwischen dem inneren Sitz und der Mündung im Hauptkanal ausgewertet.

| Abzweig | Ungefährer seitlicher Versatz in CAD-Y | Gerade innerhalb der untersuchten Ausschnitte |
|---|---|---|
| P1 | 2,0 mm | In allen drei Ebenen rechnerisch möglich. Nicht alle Wände sind dadurch einsehbar. |
| P2 | 12,5 mm | In keiner der drei Ebenen möglich. Die Biegung verdeckt Teile des Innenwegs. |

[Python-Skript](sichtpruefung.py) mit NumPy und SciPy im Ordner der Prototypen ausführen. [Rohdaten](sichtpruefung.txt). Für jeden Schnitt wird der kleinste Abstand in Y-Richtung zwischen einer Geraden und den beiden Wänden maximiert. Ein negativer Wert bedeutet eine Wandüberschneidung. Der Wert ist kein zulässiger Werkzeugradius. Die Ebenen liegen mittig und bei ±0,25 mm. Diese Stichprobe beantwortet weder die Frage nach allen räumlichen Blickwinkeln noch die nach Benetzung, Restfeuchte, realer Druckrauheit oder mikrobiologischer Sicherheit.

## Konstruktionsentscheidung

- Dichtnut und Ring separat betrachten. Zugänglichkeit nach Abnahme der Platte ist kein Nachweis der Rückstandsfreiheit.
- Kammer, P1, P2 und beide Sensoreingänge als zusammenhängenden Kontaktweg bewerten. Eine wechselbare Hauptstrecke mit fest angeschlossenen, unzugänglichen Abzweigen reicht nicht aus.
- Für den nächsten Entwurf einen vollständig abnehmbaren, inspizierbaren oder für den jeweiligen Einsatz geeigneten austauschbaren Messweg einschließlich beider Abzweige priorisieren. Die Trennung vor den Sensoren muss Feuchteeintrag verhindern und die Druckmessung erhalten. Kein ungeprüfter Filter oder Ablauf als nachträgliche Lösung.
- Restfeuchte, Materialverträglichkeit, Reinigungsrückstände und Wiederholbarkeit am fertigen Teil durch eine geeignete Fachstelle bewerten lassen. Keine improvisierte Desinfektion, kein Durchblasen mit dem Mund und keine Flüssigkeiten in die Sensoranschlüsse geben. Bei Feuchtigkeit den Versuch beenden.

Die [FDA](https://www.fda.gov/medical-devices/reprocessing-reusable-medical-devices/factors-affecting-quality-reprocessing) beschreibt enge Innenkanäle als mögliche Rückstandsstellen. Die Herstellerangaben von [Sensirion](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf) und [DFRobot](https://www.dfrobot.com/product-2052.html) setzen kondensationsfreie Bedingungen voraus.
