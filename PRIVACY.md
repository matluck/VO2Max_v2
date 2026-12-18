# Daten im PC-Monitor / Data handling

Der [Python-Monitor](tools/vo2max_realtime_data.py) empfängt UDP-Pakete auf Port 8008 über alle lokalen IPv4-Schnittstellen. Er authentifiziert und verschlüsselt die Pakete nicht. Nur ein isoliertes Testnetz und synthetische oder nicht personenbezogene Prüfwerte verwenden. Keine Portweiterleitung ins Internet.

Der Monitor verarbeitet die Daten zur Anzeige auch ohne Speicherung. CSV-Aufzeichnung ist standardmäßig deaktiviert. Mit `--record` schreibt er Zeitstempel, Status, Druck, Gaswerte, Temperaturen und Felder wie Herzfrequenz und RR-Intervall im Klartext in das aktuelle Arbeitsverzeichnis. Dateien mit dem Namen `*_vo2_record.csv` werden nicht automatisch gelöscht. Ältere Versionen zeichneten standardmäßig auf. Auch synchronisierte Ordner und Sicherungen prüfen.

Keine personenbezogenen Daten, Gesundheitswerte, Zugangsdaten oder identifizierenden Screenshots in Issues, Commits oder Anhänge stellen. Die Hinweise gelten für dieses Skript. Sie sind keine vollständige Datenschutzerklärung für andere Dienste. Für GitHub gilt die [Datenschutzerklärung der Plattform](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).

**English** · Use synthetic or non-personal bench data only. The monitor listens on all local IPv4 interfaces on UDP 8008 without authentication or encryption. CSV logging is off by default. `--record` saves plaintext records in the working directory until manually deleted. Older versions logged by default. Do not publish personal data.
