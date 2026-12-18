# Démarrage rapide – VO2Max_v2 v0.2 (Windows, français)

[DE](START_HERE.de.md) · [EN](START_HERE.md) · [ES](START_HERE.es.md) · [FR](START_HERE.fr.md) · [IT](START_HERE.it.md) · [简体中文](START_HERE.zh-CN.md)

> **Uniquement un banc d’essai de capteurs.** Ne raccordez pas ce prototype à un circuit respiratoire, ne le portez pas et ne l’utilisez pas sur une personne. Le firmware a été compilé en CI, mais l’assemblage physique complet n’a pas été vérifié. L’interface de masque de 22 mm reste prévue pour une version ultérieure.

## 1. Que vais-je construire ?

Un PC Windows enregistre par USB les données brutes horodatées et les états d’erreur de trois capteurs. Aucune concentration d’O₂, aucun débit respiratoire ni VO2/VO2max étalonnés. Commencez sans capteurs. Le banc ne nécessite ni imprimante 3D ni circuit imprimé sur mesure. Un câblage entièrement sans soudure n’a pas encore été vérifié.

```mermaid
flowchart LR
  DP["Pression différentielle"] --- A["ESP32"]
  O["Capteur O₂"] --- A
  E["Ambiance"] --- A
  A -->|"USB · alimentation et données"| PC["PC Windows"]
  PC --> F["Données brutes · JSONL"]
```

## 2. Composants – vérifier avant achat

| Composant | Variante à vérifier | Prix estimé |
|---|---|---:|
| ESP32 DevKit | ESP32-WROOM-32 classique, pas C3/S3, USB et broches montées et étiquetées | 8–12 € |
| BME280 | Véritable BME280, pas BMP280 ; compatible I²C 3,3 V | 5–10 € |
| DFRobot SEN0322 | Capteur O₂ Gravity I²C | 55–65 € |
| Sensirion SDP810-500Pa | Variante exacte 500 Pa ; vérifier le connecteur avant commande | 28–40 € |
| Câbles | USB de données et fils courts isolés adaptés aux connecteurs réels | 5–10 € |

**101–137 €** estimés pour le banc, hors livraison, outils, boîtier, batterie, composants respiratoires et matériel de validation. Ni tarifs en direct ni liste d’achat approuvée. [Nomenclature modifiable](BOM.csv).

Les étapes 3–5 ne nécessitent aucun matériel. Pour l’étape 7, demandez l’aide d’une personne expérimentée si vous ne savez pas vérifier le brochage, la charge, la tension du bus et les résistances de tirage.

## 3. Télécharger

1. Ouvrez la [branche cycling-lab-v0.2](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.2).
2. Sélectionnez **Code → Download ZIP** et extrayez l’archive.
3. Ouvrez le dossier extrait contenant firmware et hardware.
4. Ouvrez Windows Terminal/PowerShell dans ce dossier. Vérifiez :

```powershell
Test-Path .\firmware\bench\platformio.ini
```

Résultat attendu : `True`. Sinon, placez-vous dans le bon dossier.

## 4. Installer les outils

Installez Python 3.12 depuis [python.org](https://www.python.org/downloads/windows/), avec le lanceur/l’option PATH si disponible. Ouvrez un nouveau terminal.

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install platformio==6.1.18 pyserial==3.5
```

L’environnement virtuel isole les outils sans modifier la politique d’exécution PowerShell.

## 5. Tester sans appareil

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s firmware/bench/host -v
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench
```

Résultats attendus : tests `OK` et PlatformIO `SUCCESS`. Le premier lancement télécharge des outils supplémentaires : Internet nécessaire. Ces tests ne valident pas les capteurs physiques.

## 6. Tester l’ESP32 seul

1. Raccordez uniquement l’ESP32 neuf et compatible via un câble USB de données. Aucun capteur, batterie ou alimentation externe.
2. Relevez son port COM dans le Gestionnaire de périphériques (Ports COM et LPT) ou avec :

```powershell
.\.venv\Scripts\python.exe -m platformio device list
```

3. Remplacez COM5 par votre port réel. Le téléversement écrase le firmware de l’ESP32 sélectionné :

```powershell
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench -t upload --upload-port COM5
```

4. Enregistrez 20 secondes ; si nécessaire, appuyez sur EN/RESET après le début de la capture pour inclure le démarrage :

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 board-001.jsonl --seconds 20
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect board-001.jsonl
```

Les messages boot/init et not_ready sont attendus sans capteurs. Des messages de démarrage peuvent être signalés comme malformés. Ce n’est ni une mesure physiologique ni une validation du système complet.

## 7. Ajouter les capteurs uniquement après vérification électronique

Le faisceau exact n’est pas encore validé. Avant la mise sous tension, vérifiez avec une personne expérimentée la numérotation physique des broches, les câbles, la charge du régulateur et l’ensemble des résistances de tirage I²C. Ne vous fiez pas à la couleur des fils ni à l’apparence des connecteurs.

| Signal | ESP32 |
|---|---|
| 3,3 V | 3V3 (uniquement après vérification de capacité) |
| Masse | GND |
| Données I²C | GPIO21 |
| Horloge I²C | GPIO22 |

Consultez [wiring.csv](wiring.csv) et la [référence matérielle](README.md) pour chaque module, notamment le brochage du SDP810 vu de dessous. Pas de résistances de tirage 5 V sur les GPIO de l’ESP32. Débranchez l’USB avant chaque connexion ; ajoutez et testez un module à la fois (BME280, SEN0322, SDP810). Débranchez immédiatement en cas de surchauffe, odeur ou courant anormal. N’alimentez jamais simultanément par USB du PC et batterie.

Cette notice exclut toute respiration humaine, alimentation en gaz, montage sous pression fermé ou tuyau respiratoire.

## 8. Enregistrer et inspecter

Après les vérifications électriques de chaque module, enregistrez en air ambiant sec et en conditions statiques :

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 bench-001.jsonl --seconds 240
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect bench-001.jsonl
```

Utilisez un nouveau nom de fichier à chaque fois. Ctrl+C arrête la capture. Aucun fichier n’est écrasé.

| Résultat | Signification |
|---|---|
| sdp:read_ok | Trame pression lue et CRC vérifié |
| o2:read_ok | Octets bruts du registre O₂ |
| bme:read_ok | Valeurs ADC ambiantes brutes |
| not_ready / short_read / crc_error | Module absent ou erreur de données/communication |
| o2_warming_records | Estimation temporelle firmware, pas une preuve de stabilité |
| missing_records / missed_slots | Données manquantes ou créneaux sautés |

Aucun étalonnage automatique. read_ok ne garantit pas la précision.

## 9. Dépannage

| Problème | À vérifier |
|---|---|
| py introuvable | Installation Python/lanceur ; relancer le terminal |
| Test-Path False | Bon dossier extrait |
| Aucun port COM | Câble USB de données et pilote officiel de la puce série réelle |
| Port occupé | Fermer les autres outils série |
| Échec téléversement | Carte, port et instructions BOOT/EN du fabricant |
| Capteurs not_ready avec ESP32 seul | Normal |
| BME280 non prêt après raccordement | Couper l’alimentation ; confirmer puce et adresse configurée |
| Fichier existant | Choisir un autre nom |
| Erreurs, redémarrages ou chaleur anormale | Débrancher USB, conserver le journal et faire vérifier l’électronique |

Pour un signalement : modèles exacts, révision, branche/commit, étape, message complet et résumé inspect. Partagez uniquement des données de banc non personnelles, sans test humain.

## 10. Prochaines étapes

Faisceau modulaire vérifié, montage mécanique illustré, interface 22 mm compatible, tête de mesure du débit et étalonnage, batterie protégée remplaçable et enregistrement mobile. [Décision d’interface](../decisions/001-mask-interface.md). Ce ne sont pas des instructions d’utilisation sur une personne. Une validation indépendante du système respiratoire entier est requise avant tout usage humain.

Références : [PlatformIO](https://docs.platformio.org/en/latest/) · [Espressif ESP32-DevKitC](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/index.html) · [DFRobot SEN0322](https://wiki.dfrobot.com/sen0322/) · [Sensirion SDP8xx-Digital datasheet](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf) · [Bosch BME280](https://www.bosch-sensortec.com/products/environmental-sensors/humidity-sensors-bme280/)

Licence : GPL-3.0-or-later. [Crédits](../../CREDITS.md).
