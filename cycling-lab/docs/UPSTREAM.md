# Upstream

Basis: https://github.com/zanppa/VO2Max
Autor: Lauri Peltonen (zanppa), Copyright der jeweiligen Originaldateien bleibt erhalten.
Untersuchte Revision: fd9d4d23c226db82083edc773c42148b402ae845 (main, Commit vom 25.08.2025).
Lizenz: GPLv3, einzelne Driver/PC-Tools mit eigenen Lizenzvermerken.

Der kleine Patch korrigiert:
1. Kein automatisches Anheben des Anfangs-O₂-Werts während der Datenerfassung. Explizite Anfangswertsetzung/Kalibrierung bleibt möglich.
2. Partialdruck der trockenen Luft in der Dichteformel statt Verwendung des Gesamtdrucks dort.
3. CSV-/Plot-Beschriftungen für relative VO₂ und CSV-VCO₂: ml/min/kg statt l/min/kg.

Der Patch bezieht sich auf sensorTask.cpp und tools/vo2max_realtime_data.py. Er fügt **nicht** das neue Python-Modell in die Firmware ein. Die O₂-Volumengewichtung, Kalibrierung, Zeitstempel, Gültigkeitsbits und Fensterauswertung liegen in Version 0.1 im Offline-Python-Modell und müssen in einer späteren Firmware-Iteration mit einem definierten physischen Gas-Messverfahren zusammengeführt werden. Die restliche Original-Firmware hat weiterhin bekannte und möglicherweise unbekannte Probleme.

## Prüfung auf einer lokalen Kopie (für Entwickler, nicht für den Betrieb)

    git clone https://github.com/zanppa/VO2Max.git
    cd VO2Max
    git checkout fd9d4d23c226db82083edc773c42148b402ae845
    git switch -c openvo2-v01-review
    git apply --check /path/to/0001-reference-density-and-units.patch
    git apply /path/to/0001-reference-density-and-units.patch
    git diff

Unter Windows den Pfad zur Patchdatei entsprechend anpassen und bei Leerzeichen in Anführungszeichen setzen. Der Patch wurde mit git apply --check auf den zwei relevanten, aus diesem Commit abgerufenen Dateien geprüft. Die vollständige Firmware wurde in diesem Schritt nicht kompiliert und nicht geflasht.

Quellstellen (unveränderte Revision):
- https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/sensorTask.cpp#L296-L354
- https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/Src-PlatformIO/src/sensorTask.cpp#L357-L464
- https://github.com/zanppa/VO2Max/blob/fd9d4d23c226db82083edc773c42148b402ae845/tools/vo2max_realtime_data.py#L33-L49

Der Fork matluck/VO2Max_v2 enthält diesen Patch als Review-Datei. Der internationale Upstream-Code bleibt unverändert; dies ist keine Freigabe und kein Pull Request an das Originalprojekt.
