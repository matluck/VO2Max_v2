# Primeros pasos – VO2Max_v2 v0.2 (Windows, español)

[DE](START_HERE.de.md) · [EN](START_HERE.md) · [ES](START_HERE.es.md) · [FR](START_HERE.fr.md) · [IT](START_HERE.it.md) · [简体中文](START_HERE.zh-CN.md)

> **Solo banco de pruebas de sensores.** No conectes este prototipo a un circuito respiratorio, no lo lleves puesto ni lo uses en personas. El firmware ha compilado en CI, pero el montaje físico completo todavía no se ha verificado. La interfaz de mascarilla de 22 mm es una propuesta para una futura versión.

## 1. ¿Qué voy a construir?

Un sistema que registra en un PC con Windows los datos brutos y los errores de tres sensores, con marcas de tiempo, por USB. No proporciona concentraciones de O₂, flujo respiratorio ni VO2/VO2max calibrados. Empieza sin sensores. No se necesita impresora 3D ni una placa electrónica personalizada para el banco. Un cableado completamente sin soldadura aún no se ha verificado.

```mermaid
flowchart LR
  DP["Presión diferencial"] --- A["ESP32"]
  O["Sensor O₂"] --- A
  E["Ambiente"] --- A
  A -->|"USB · alimentación y datos"| PC["PC Windows"]
  PC --> F["Datos brutos · JSONL"]
```

## 2. Componentes: comprobar antes de comprar

| Componente | Variante que debes comprobar | Precio estimado |
|---|---|---:|
| ESP32 DevKit | ESP32-WROOM-32 clásico, no C3/S3; USB y pines montados y etiquetados | 8–12 € |
| BME280 | BME280 auténtico, no BMP280; compatible con I²C de 3,3 V | 5–10 € |
| DFRobot SEN0322 | Sensor O₂ Gravity I²C | 55–65 € |
| Sensirion SDP810-500Pa | Variante exacta de 500 Pa; confirmar conector eléctrico antes de pedir | 28–40 € |
| Cables | USB de datos y cables cortos aislados compatibles con los conectores reales | 5–10 € |

**101–137 €** estimados para el banco, sin envío, herramientas, caja, batería, componentes respiratorios ni equipos de validación. No son precios en tiempo real ni una lista de compra aprobada. [Lista editable](BOM.csv).

Los pasos 3–5 no requieren hardware. Para el paso 7, pide ayuda a una persona con experiencia en electrónica si no puedes verificar pines, carga, tensión y resistencias pull-up del bus.

## 3. Descargar el proyecto

1. Abre la [rama cycling-lab-v0.2](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.2).
2. Selecciona **Code → Download ZIP** y extrae el archivo.
3. Abre la carpeta extraída que contiene firmware y hardware.
4. Abre Windows Terminal/PowerShell allí. Compruébalo:

```powershell
Test-Path .\firmware\bench\platformio.ini
```

Resultado esperado: `True`. Si no, cambia a la carpeta correcta.

## 4. Instalar herramientas

Instala Python 3.12 desde [python.org](https://www.python.org/downloads/windows/), con el lanzador/opción PATH si está disponible. Abre una terminal nueva.

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install platformio==6.1.18 pyserial==3.5
```

El entorno virtual aísla las herramientas sin cambiar la política de ejecución de PowerShell.

## 5. Probar sin dispositivo

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s firmware/bench/host -v
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench
```

Resultados esperados: pruebas `OK` y PlatformIO `SUCCESS`. La primera ejecución descarga herramientas adicionales: necesita internet. Las pruebas no validan los sensores físicos.

## 6. Probar solo el ESP32

1. Conecta únicamente el ESP32 nuevo y compatible por USB de datos; sin sensores, batería ni alimentación externa.
2. Identifica el puerto COM en el Administrador de dispositivos (Puertos COM y LPT) o con:

```powershell
.\.venv\Scripts\python.exe -m platformio device list
```

3. Sustituye COM5 por tu puerto. La carga sobrescribe el firmware del ESP32 seleccionado:

```powershell
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench -t upload --upload-port COM5
```

4. Registra 20 segundos; si es necesario, pulsa EN/RESET tras iniciar la captura para incluir el arranque:

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 board-001.jsonl --seconds 20
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect board-001.jsonl
```

Se esperan registros boot/init y sensores not_ready, porque no hay sensores conectados. Un mensaje de arranque puede marcarse como malformado. No es una medición fisiológica ni una prueba del sistema completo.

## 7. Añadir sensores solo tras comprobar la electrónica

El cableado exacto aún no es un montaje verificado. Antes de alimentar los módulos, comprueba con una persona experimentada la numeración física de pines, cables, carga del regulador y resistencias pull-up combinadas de I²C. No te fíes del color de los cables ni del aspecto del conector.

| Señal | ESP32 |
|---|---|
| 3,3 V | 3V3 (solo tras comprobar capacidad) |
| Masa | GND |
| Datos I²C | GPIO21 |
| Reloj I²C | GPIO22 |

Consulta [wiring.csv](wiring.csv) y la [referencia de hardware](README.md) para cada módulo; atención a la numeración del SDP810 vista desde abajo. No uses pull-ups de 5 V en GPIO del ESP32. Desconecta USB antes de cada conexión; añade y prueba los módulos uno a uno (BME280, SEN0322, SDP810). Desconecta de inmediato si hay calor excesivo, olor extraño o corriente anómala. No alimentes desde el PC y una batería a la vez.

No se incluyen respiración humana, suministro de gas, recipientes de presión sellados ni tubos respiratorios.

## 8. Registrar e inspeccionar datos

Tras las comprobaciones eléctricas de cada módulo, registra en aire ambiente seco y condiciones estáticas:

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 bench-001.jsonl --seconds 240
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect bench-001.jsonl
```

Utiliza un nombre nuevo cada vez. Ctrl+C detiene la captura. No se sobrescriben archivos.

| Resultado | Significado |
|---|---|
| sdp:read_ok | Trama de presión leída y CRC comprobado |
| o2:read_ok | Bytes brutos del registro O₂ |
| bme:read_ok | Lecturas ADC ambientales brutas |
| not_ready / short_read / crc_error | Módulo ausente o fallo de datos/comunicación |
| o2_warming_records | Tiempo estimado por firmware, no prueba de estabilidad |
| missing_records / missed_slots | Datos perdidos o intervalos omitidos |

No hay calibración automática. read_ok no garantiza exactitud.

## 9. Solución de problemas

| Problema | Qué revisar |
|---|---|
| py no encontrado | Instalación de Python/lanzador; reinicia terminal |
| Test-Path False | Carpeta extraída correcta |
| No aparece COM | Cable USB de datos y controlador oficial del chip serie real |
| Puerto ocupado | Cierra otras aplicaciones serie |
| Error al cargar | Placa/puerto e instrucciones BOOT/EN del fabricante |
| Sensores not_ready con ESP32 solo | Normal |
| BME280 not_ready conectado | Desconecta alimentación y confirma chip y dirección configurada |
| Archivo ya existente | Elige otro nombre |
| Muchos errores, reinicios o calor anormal | Desconecta USB, conserva el registro y pide revisión |

Para informar de errores: modelos exactos, revisión, rama/commit, paso fallido, mensaje completo y resumen de inspect. Comparte solo datos no personales del banco, sin personas.

## 10. Próximas etapas

Cableado modular verificado y montaje mecánico ilustrado, interfaz compatible de 22 mm, cabezal de flujo y calibración, batería protegida reemplazable y registro móvil. [Decisión de interfaz](../decisions/001-mask-interface.md). No son instrucciones para uso humano. Antes de cualquier uso en personas se requiere validación independiente del sistema respiratorio completo.

Referencias: [PlatformIO](https://docs.platformio.org/en/latest/) · [Espressif ESP32-DevKitC](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/index.html) · [DFRobot SEN0322](https://wiki.dfrobot.com/sen0322/) · [Sensirion SDP8xx-Digital datasheet](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf) · [Bosch BME280](https://www.bosch-sensortec.com/products/environmental-sensors/humidity-sensors-bme280/)

Licencia: GPL-3.0-or-later. [Créditos](../../CREDITS.md).
