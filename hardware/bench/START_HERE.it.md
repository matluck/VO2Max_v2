# Guida rapida – VO2Max_v2 v0.2 (Windows, italiano)

[DE](START_HERE.de.md) · [EN](START_HERE.md) · [ES](START_HERE.es.md) · [FR](START_HERE.fr.md) · [IT](START_HERE.it.md) · [简体中文](START_HERE.zh-CN.md)

> **Solo banco prova per sensori.** Non collegare questo prototipo a un circuito respiratorio, non indossarlo e non usarlo su persone. Il firmware è stato compilato in CI, ma il montaggio fisico completo non è ancora verificato. L’interfaccia da 22 mm per la maschera è prevista per una versione futura.

## 1. Cosa costruirò?

Un PC Windows registra via USB i dati grezzi di tre sensori, con marcature temporali e stati di errore. Non fornisce concentrazioni calibrate di O₂, flusso respiratorio o VO2/VO2max. Inizia senza sensori. Per il banco non servono stampante 3D né circuito stampato personalizzato. Il cablaggio completamente senza saldature non è ancora verificato.

```mermaid
flowchart LR
  DP["Pressione differenziale"] --- A["ESP32"]
  O["Sensore O₂"] --- A
  E["Ambiente"] --- A
  A -->|"USB · alimentazione e dati"| PC["PC Windows"]
  PC --> F["Dati grezzi · JSONL"]
```

## 2. Componenti – verificare prima di acquistare

| Componente | Variante da verificare | Costo stimato |
|---|---|---:|
| ESP32 DevKit | ESP32-WROOM-32 classico, non C3/S3; USB e pin montati ed etichettati | 8–12 € |
| BME280 | BME280 autentico, non BMP280; compatibile I²C a 3,3 V | 5–10 € |
| DFRobot SEN0322 | Sensore O₂ Gravity I²C | 55–65 € |
| Sensirion SDP810-500Pa | Esatta variante 500 Pa; verificare il connettore prima di ordinare | 28–40 € |
| Cavi | Cavo USB dati e cavi corti isolati compatibili con i connettori reali | 5–10 € |

**101–137 €** stimati per il banco, esclusi spedizione, attrezzi, contenitore, batteria, componenti respiratori e strumenti di validazione. Non sono prezzi in tempo reale né una lista d’acquisto approvata. [Distinta modificabile](BOM.csv).

I passaggi 3–5 non richiedono hardware. Per il passaggio 7 chiedi aiuto a una persona esperta se non sai verificare piedinatura, carico, tensione del bus e resistenze di pull-up.

## 3. Scaricare

1. Apri il [branch cycling-lab-v0.2](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.2).
2. Seleziona **Code → Download ZIP** ed estrai l’archivio.
3. Apri la cartella estratta che contiene firmware e hardware.
4. Apri Windows Terminal/PowerShell in questa cartella. Verifica:

```powershell
Test-Path .\firmware\bench\platformio.ini
```

Risultato previsto: `True`. In caso contrario, entra nella cartella corretta.

## 4. Installare gli strumenti

Installa Python 3.12 da [python.org](https://www.python.org/downloads/windows/), con il launcher/opzione PATH se disponibile. Apri un nuovo terminale.

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install platformio==6.1.18 pyserial==3.5
```

L’ambiente virtuale isola gli strumenti senza modificare i criteri di esecuzione PowerShell.

## 5. Provare senza dispositivo

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s firmware/bench/host -v
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench
```

Risultati previsti: test `OK` e PlatformIO `SUCCESS`. La prima esecuzione scarica strumenti aggiuntivi, quindi serve Internet. I test non validano i sensori fisici.

## 6. Verificare il solo ESP32

1. Collega soltanto l’ESP32 nuovo e compatibile con un cavo USB dati. Nessun sensore, batteria o alimentatore esterno.
2. Trova la porta COM in Gestione dispositivi (Porte COM e LPT) oppure:

```powershell
.\.venv\Scripts\python.exe -m platformio device list
```

3. Sostituisci COM5 con la tua porta effettiva. Il caricamento sovrascrive il firmware dell’ESP32 selezionato:

```powershell
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench -t upload --upload-port COM5
```

4. Registra per 20 secondi; se necessario premi EN/RESET dopo l’inizio della cattura per includere l’avvio:

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 board-001.jsonl --seconds 20
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect board-001.jsonl
```

Sono previsti boot/init e sensori not_ready perché non ci sono sensori collegati. Un messaggio di avvio può essere segnalato come non valido. Non è una misura fisiologica o una prova del sistema completo.

## 7. Aggiungere i sensori solo dopo i controlli elettronici

Il cablaggio esatto non è ancora verificato. Prima di alimentare i moduli controlla con una persona esperta la numerazione fisica dei pin, i cavi, il carico del regolatore e le resistenze pull-up complessive I²C. Non fidarti dei colori dei cavi o dell’aspetto dei connettori.

| Segnale | ESP32 |
|---|---|
| 3,3 V | 3V3 (solo dopo verifica della capacità) |
| Massa | GND |
| Dati I²C | GPIO21 |
| Clock I²C | GPIO22 |

Consulta [wiring.csv](wiring.csv) e la [documentazione hardware](README.md) per i singoli moduli; attenzione alla numerazione SDP810 vista dal basso. Nessun pull-up a 5 V sui GPIO ESP32. Scollega USB prima di ogni connessione; aggiungi e verifica un modulo alla volta (BME280, SEN0322, SDP810). Scollega immediatamente in caso di surriscaldamento, odori o corrente anomala. Non alimentare contemporaneamente tramite USB del PC e batteria.

Questa guida esclude respirazione umana, introduzione di gas, apparecchiature sigillate in pressione e tubi respiratori.

## 8. Registrare e controllare i dati

Dopo i controlli elettrici dei singoli moduli, registra in aria ambiente asciutta e condizioni statiche:

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 bench-001.jsonl --seconds 240
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect bench-001.jsonl
```

Usa un nuovo nome file ogni volta. Ctrl+C interrompe la cattura. Nessun file viene sovrascritto.

| Risultato | Significato |
|---|---|
| sdp:read_ok | Frame di pressione letto e CRC verificato |
| o2:read_ok | Byte grezzi del registro O₂ |
| bme:read_ok | Valori ADC ambientali grezzi |
| not_ready / short_read / crc_error | Modulo assente oppure errore dati/comunicazione |
| o2_warming_records | Stima temporale del firmware, non prova di stabilità |
| missing_records / missed_slots | Dati mancanti o intervalli saltati |

Nessuna calibrazione automatica. read_ok non dimostra l’accuratezza.

## 9. Risoluzione dei problemi

| Problema | Cosa verificare |
|---|---|
| py non trovato | Installazione/launcher Python; riavvia terminale |
| Test-Path False | Cartella estratta corretta |
| Nessuna porta COM | Cavo USB dati e driver ufficiale del chip seriale effettivo |
| Porta occupata | Chiudi gli altri programmi seriali |
| Caricamento fallito | Scheda, porta e istruzioni BOOT/EN del produttore |
| Sensori not_ready con solo ESP32 | Normale |
| BME280 non pronto dopo collegamento | Scollega alimentazione e conferma chip e indirizzo configurato |
| File già esistente | Scegli un nome nuovo |
| Molti errori, riavvii o calore anomalo | Scollega USB, conserva il log e fai verificare l’elettronica |

Per segnalare un problema: modelli esatti, revisione, branch/commit, passaggio, messaggio completo e riepilogo inspect. Condividi solo dati non personali del banco, senza prove su persone.

## 10. Sviluppi futuri

Cablaggio modulare verificato, montaggio meccanico illustrato, interfaccia compatibile da 22 mm, misuratore di flusso e calibrazione, batteria protetta sostituibile e registrazione mobile. [Decisione sull’interfaccia](../decisions/001-mask-interface.md). Non sono istruzioni per uso umano. Prima dell’uso su persone occorre una validazione indipendente del sistema respiratorio completo.

Riferimenti: [PlatformIO](https://docs.platformio.org/en/latest/) · [Espressif ESP32-DevKitC](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/index.html) · [DFRobot SEN0322](https://wiki.dfrobot.com/sen0322/) · [Sensirion SDP8xx-Digital datasheet](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf) · [Bosch BME280](https://www.bosch-sensortec.com/products/environmental-sensors/humidity-sensors-bme280/)

Licenza: GPL-3.0-or-later. [Crediti](../../CREDITS.md).
