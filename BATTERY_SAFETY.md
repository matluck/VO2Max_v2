# E1 · Akku und elektrische Sicherheit

**OFFEN · 18.12.2026 · Nur stromlose Attrappe.** Keine Zelle einlegen, anschließen oder laden. Keine Kurzschluss-, Überhitzungs- oder Beschädigungsversuche zu Hause. [Produktsicherheit](PRODUCT_SAFETY.md)

Im [CAD-Entwurf](models/prototypes/bau.py) fehlen reale Kontakte, Leitungen, Schutzelektronik und thermische Nachweise. Die Aussparungen schwächen die ursprüngliche Rückhaltung. Die [Auszugsprüfung](models/prototypes/entnahme.txt) zeigt lediglich den freien Entnahmeweg einer Attrappe. Die Bänder sind für mechanische Attrappenversuche vorgesehen.

Für einen späteren Entwurf ein dokumentiertes, geschlossenes Wechselmodul mit geschützten Kontakten untersuchen. Das ist eine Anforderung, keine bestätigte Lösung. Die bisherige Baugröße 14500 ist keine Freigabe für eine bestimmte Zelle.

| Anforderung | Entscheidungskriterium vor einer weiteren Verwendung | Status |
|---|---|---|
| E1.1 Berührungsschutz | Pole, Kontakte und Leitungen gegen unbeabsichtigtes Berühren und Überbrücken durch leitende Gegenstände sichern, auch beim Wechsel und im ausgebauten Zustand. Verpolung, Feuchte und beschädigte Isolation bewerten. | OFFEN |
| E1.2 Rückhaltung | Formschlüssige Verriegelung mit bewusster Entriegelung. Keine Abhängigkeit von Kabeln, Reibung oder losen Bändern. Haltekraft, Sturz, Vibration, Verschleiß und Fehlmontage mit passender Attrappe prüfen. | OFFEN |
| E1.3 Kurzschluss und Überstrom | Schutzkonzept für Modul, Leiter, Stecker, Ladepfad und Gerät einschließlich Überladung und Tiefentladung. Unabhängig von Anwendungssoftware wirksame Schutzabschaltung und deren Grenzen fachlich nachweisen. | OFFEN |
| E1.4 Wärme | Herstellergrenzen, maximal zulässige Berührtemperaturen, Temperaturüberwachung, Abschaltung und Verhalten bei Sensorfehler oder Softwareausfall vorab festlegen. Wärme und mögliche austretende Gase vom Gesicht und Luftweg fernhalten. Keine Ladeverbindung im Tragebetrieb. | OFFEN |

Für jeden Punkt vor der Prüfung Akzeptanzkriterien aus den tatsächlichen Bauteildaten und der Risikobeurteilung ableiten. Fachstelle, Prüfling, Schaltplanrevision, Bericht, Ergebnis und Restrisiko festhalten. Ein dokumentiertes Modul ersetzt keine Systemprüfung. Ohne tragfähiges Schutzkonzept bleibt die Energiequelle außerhalb der gesichtsnahen Baugruppe.

[IEC 62133-2](https://webstore.iec.ch/en/publication/70017) dient der Orientierung für portable Lithiumzellen und -batterien. Keine Konformität behauptet.
