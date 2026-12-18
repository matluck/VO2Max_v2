# Vorläufige Gefahrenübersicht · EXPERIMENTAL

[Produktsicherheit · fünf offene Anforderungen](PRODUCT_SAFETY.md) · Werkstoffe, Elektrik, Kleinteile, Hygiene und Atemmechanik sind ungeprüft. Auch keine Selbsttests.

Stand 18.12.2026. Diese Liste dokumentiert offene Fragen. Eintrittswahrscheinlichkeit und Restrisiko wurden nicht abschließend bewertet. Es liegt keine normgerechte Risikofreigabe vor.

| Gefahr und mögliche Folge | Vorsichtsmaßnahme im aktuellen Versuch | Fehlender Nachweis |
|---|---|---|
| Verengung, Fremdkörper oder klemmende Ventile können die Atmung blockieren | Keine Person anschließen. Druckquelle begrenzen und abschaltbar halten. | Gesamtwiderstand, Ausfallverhalten und Materialablösung |
| Totraum oder Leckage können CO₂-Rückatmung und unzureichende Belüftung verursachen | Nur trockene Prüfluft. Keine Maske tragen. | Strömung, Leckage, Totraum und Rückatmung am Simulator |
| Ungeeignete Werkstoffe, Druckrückstände und Keime | Keine Berührung mit menschlichen Atemwegen | Werkstoff-, Emissions- und Hygienenachweise |
| Kondensat kann Druckkanäle blockieren oder Elektronik beschädigen | Bei Feuchte abbrechen | Feuchteschutz und Fehlererkennung |
| Lose Zelle, beschädigte Isolation, Kurzschluss oder Brand | Nur stromlose Attrappe. Keine echte Zelle laden oder einsetzen. | Kontaktierung, Haltekraft, thermische und elektrische Sicherheit |
| Drift, falsche Kalibrierung, Verzögerung oder veraltete Daten können Fehlentscheidungen auslösen | Keine Entscheidungen über Training oder Gesundheit | Referenzvergleich, dynamische Signale, Ausfall- und Plausibilitätsprüfung |
| UDP-Pakete können mitgelesen oder vorgetäuscht werden. CSV-Dateien können sensible Daten enthalten. | Isoliertes Testnetz und synthetische Daten. CSV standardmäßig aus. | Schutzkonzept vor Verarbeitung personenbezogener Daten |

Bei neuen Erkenntnissen betroffene Version, Maßnahme, Beleg und offene Punkte im [Prüfprotokoll](VALIDATION.md) und [Changelog](CHANGELOG.md) ergänzen. [Sicherheitsmeldung](SECURITY.md)
