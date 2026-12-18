# Prüfnachweise und Grenzen

[Produktsicherheit · fünf offene Anforderungen](PRODUCT_SAFETY.md) · Werkstoffe, Elektrik, Kleinteile, Hygiene und Atemmechanik sind ungeprüft. Auch keine Selbsttests.

**Gesamtstand EXPERIMENTAL · 18.12.2026. Keine Freigabe für Menschen.**

| Bereich | Bisher dokumentiert | Offen |
|---|---|---|
| Gehäuse | [CAD-Prüfung](models/prototypes/protokoll.txt), [Entnahmeweg](models/prototypes/entnahme.txt), [Netzkanten](models/prototypes/Netze.txt) | Realer Druck, Passung, Festigkeit und Dichtigkeit |
| Diffusor | [Geometrie](models/prototypes/diffusor.txt) | Druckverlust und Messabweichung mit Referenzgerät. [CSV-Vorlage](models/prototypes/Vergleich.csv) enthält keine Messergebnisse. |
| PC-Monitor | [Frühere isolierte Pakettests](docs/STOCK_OPTIMIZATION.md). Am 18.12.2026 mit simuliertem UDP und nachgebildeter Oberfläche geprüft. Standardstart ohne Datei, mit `--record` eine Kopfzeile und ein gültiger Datensatz. Drei ungültige Pakete verworfen. | Windows-GUI und End-to-End-Test mit Hardware |
| H1 | [Sichtlinien in drei Schnitten](models/prototypes/HYGIENE.md) | Reale Sauberkeit, Trocknung und Verfahren |
| E1 | [Vier offene Sicherheitsanforderungen](BATTERY_SAFETY.md) | Rückhaltung und elektrische sowie thermische Systemprüfung |
| Atemweg, O₂-Messung | [Offene Risiken](RISK_ASSESSMENT.md) | Physische Sicherheits- und Leistungsnachweise |

## Status je Bauteil und Prüfzweck

- **CONCEPT** bezeichnet eine Idee ohne Funktionsnachweis.
- **EXPERIMENTAL** kennzeichnet Entwürfe und rechnerische Untersuchungen.
- **BENCH_TESTED** setzt für einen bezeichneten Versuch einen dokumentierten realen Aufbau, Kriterien und Ergebnisse voraus.
- **VALIDATED** setzt für einen eng benannten Zweck vorab festgelegte Anforderungen, nachvollziehbare Belege und dokumentierte Prüfung voraus. Der Status allein hat keine behördliche Wirkung.

Für jeden Versuch Datum, Commit, Bauteil, Prüfzweck, Grenzwerte, Referenz, Unsicherheit, Rohdaten ohne Personenbezug, Abweichungen und Ergebnis festhalten. Eine Einzelprüfung ändert den Status des Gesamtaufbaus nicht.
