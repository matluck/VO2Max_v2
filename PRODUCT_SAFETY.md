# Produktsicherheit bei jeder Änderung

**EXPERIMENTAL · 18.12.2026 · Keine Freigabe für Menschen oder Selbstversuche.** Nur trockener, begrenzter Prüfstand mit stromloser Zellattrappe. [Sofortmaßnahmen](SAFETY.md) · [Gefahrenübersicht](RISK_ASSESSMENT.md)

Für die Planung gilt folgende Reihenfolge. Gefahren möglichst konstruktiv beseitigen, verbleibende Risiken durch unabhängige Schutzmaßnahmen begrenzen und deren Wirkung nachweisen. Warnungen allein schließen keine offene Gefährdung. Kosten, Reparierbarkeit und einfache Montage bleiben nachrangig, wenn ein Schutzkonflikt besteht.

[Kontaktregister mit elf Prüfpositionen](models/prototypes/Kontaktregister.csv) · [Bewertung des Luftwegs](models/prototypes/LUFTWEG.md)

[E1 · Vier Akkuanforderungen](BATTERY_SAFETY.md) · [H1 · Sichtprüfung der Druckwege](models/prototypes/HYGIENE.md)

## Offene Anforderungen am gegenwärtigen Entwurf

| ID und Bereich | Befund am Entwurf | Ziel der nächsten Konstruktion | Benötigter Nachweis |
|---|---|---|---|
| M1 · Stoffe und Partikel | Gedruckter Grundkörper, Dichtungen, Oberflächen, Sensoren und Bearbeitungsrückstände sind nicht für Atemkontakt bewertet. | Potenziell luft-, haut- oder kondensatberührte Teile vollständig erfassen. Ungeprüfte Druckteile auf die äußere, vom Luftweg getrennte Struktur beschränken. Für eine spätere patientennahe Baugruppe einen separaten, rückverfolgbaren, geeigneten Luftweg untersuchen. | Stückliste mit exaktem Typ, Charge, Herstellprozess, Additiven und Kontaktart. Fachbewertung des fertigen Systems einschließlich Partikeln, flüchtigen Stoffen, Auslaugung durch Kondensat, Hautkontakt und Alterung. Eine Lebensmittel- oder Filamentangabe allein genügt nicht. |
| E1 · Elektrik, Wärme und Akku | Die seitliche Auszugsprobe erfasst keine Kontakte, Kabel, Schutzschaltung oder Ladefehler. Die alten Haltelippen wurden teilweise entfernt. | Keine aktive Zelle in diesem Gehäuse. Stromversorgung, Schweiß und Luftweg räumlich trennen. Berührungsschutz, sichere Rückhaltung, Zugentlastung und Schutz gegen Fehlerströme, Kurzschluss, Verpolung und Übertemperatur vorsehen. Keine externe Lade-, USB- oder Netzverbindung bei einem denkbaren späteren Tragebetrieb. | Fachprüfung des gesamten Systems unter Normalbedingungen und Einzelfehlern einschließlich Feuchte, mechanischer Beanspruchung und Erwärmung. Kein absichtlich herbeigeführter Akkufehler im Heimversuch. |
| K1 · Verschlucken und Einatmen | Schrauben, Flachdichtung, Sensor-O-Ringe, Ventilmembranen, Halter, mögliche Druckreste und Bruchstücke sind zu prüfen. Der Verbleib bei Defekt ist offen. | Keine losen oder zugänglichen Kleinteile am Gesicht oder im möglichen Luftweg. Schrauben unverlierbar außerhalb des Luftwegs, Dichtungen und Ventilteile formschlüssig gefangen. Auch bei Fehlmontage oder Bruch darf kein Teil Richtung Mund oder Nase gelangen. | Dokumentierte Rückhalte-, Montagefehler-, Fall-, Vibrations-, Alterungs- und Reinigungsprüfung mit Kontrolle auf Fragmente. Kein alleiniger Größenvergleich. Zusatzgitter nur nach Prüfung von Widerstand und Verstopfung. |
| H1 · Hygiene | Die zwei gebogenen 2-mm-Druckwege, Schichtlinien, Spalten und Dichtsitze können Rückstände halten. Durchgängigkeit belegt keine Sauberkeit. | Luft- und Kondensatwege einschließlich Messabzweigen vollständig abtrennbar, inspizierbar, reinigbar und trocknend gestalten oder durch geeignete wechselbare Einheiten ersetzen. Keine gemeinsame Nutzung. | Für die tatsächlichen Werkstoffe und schwierigsten Stellen ein fachlich validiertes Verfahren mit Reinigung, erforderlicher Desinfektion, Rückstandskontrolle, Trocknung, Lagerung, Wechselintervallen und maximalen Zyklen. Keine improvisierte Hitzebehandlung oder Chemikalienfreigabe. |
| A1 · Atemmechanik und Notfall | Gesamter Widerstand, Totraum, Rückatmung, Feuchteverhalten und Ventilausfall sind ungeprüft. | Freies Absetzen mit einer Hand, auch bei Stromausfall. Ausreichende unabhängige Atemmöglichkeit bei Blockade oder Ausfall untersuchen. Keine sicherheitskritische Abhängigkeit von App, Firmware oder Alarm. | Unabhängige Simulatorprüfung beider Flussrichtungen, ungünstiger Strömungen und Fehlerfälle einschließlich nasser oder blockierter Wege, Lecks und Ventilversagen. Messung von CO₂-Rückatmung und Gesamtdruckabfall unabhängig vom eingebauten Sensor. |

## Dokumentation und Entscheidung

Alle fünf Punkte sind **OFFEN**. Eine einzelne bestandene Prüfung hebt keine andere Sperre auf. Der aktuelle Stand sieht keinen Versuch mit Personen vor. Auch eine vollständig ausgefüllte Tabelle ist keine Freigabe. Vor einer Änderung dieses Zwecks müssen eine unabhängige fachliche Risikobeurteilung, die Prüfung der einschlägigen rechtlichen Anforderungen und eine dokumentierte Entscheidung über verbleibende Risiken erfolgen. Ein Selbstversuch ist kein Ersatz für diese Nachweise.

Für jeden Entwurf und jede Ersatzteiländerung die betroffenen IDs auswerten. Vor der Prüfung begründete Akzeptanzkriterien festlegen. Pro Nachweis Version, Konfiguration, verantwortliche Prüfstelle, Bericht, Ergebnis und Restrisiko festhalten. Unbekannte Werte nicht als bestanden markieren. Bei Material-, Fertigungs-, Lieferanten-, Software- oder Geometriewechsel betroffene Nachweise neu bewerten.

| ID | Version / betroffene Baugruppe | Zustand | Nächster Nachweis |
|---|---|---|---|
| M1 | v12-Umbau, gesamter Luftweg | OFFEN | Kontaktregister angelegt, Materialbelege fehlen |
| E1 | Zellfach und Stromversorgung | OFFEN | Stromlaufplan, mechanische Sicherung, Schutzkonzept |
| K1 | Prüfplatte, Dichtungen und Ventile | OFFEN | Teileliste mit Rückhalteprinzip und Fehlerbetrachtung |
| H1 | Kammer und beide Messleitungen | OFFEN | Trenn- und Hygienekonzept für alle benetzten Oberflächen |
| A1 | Maske, Ventile und Messstrecke | OFFEN | Unabhängiger Prüfplan für Ausfall und Rückatmung |

## Fachliche Orientierung

Die Anwendbarkeit und aktuelle Fassung sind für die konkrete Konstruktion und den späteren Zweck zu prüfen. Diese Verweise behaupten keine Konformität.

- [ISO 14971 – Risikomanagement](https://committee.iso.org/standard/14971)
- ISO 18562 – [Emissionen](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfStandards/detail.cfm?standard__identification_no=45211) und [Kondensat](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfStandards/detail.cfm?standard__identification_no=45230) in Atemgaswegen
- [FDA – konstruktive Hindernisse bei der Aufbereitung](https://www.fda.gov/medical-devices/reprocessing-reusable-medical-devices/factors-affecting-quality-reprocessing)
- [IEC 62133-2 – Lithiumzellen und Batterien](https://webstore.iec.ch/en/publication/70017). Ein Zellnachweis allein bewertet das Gesamtsystem nicht.
