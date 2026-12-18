# v0.4 – Profile quick start / Profil-Schnellstart

[Technical reference](README.md) · [DE](#deutsch) · [EN](#english) · [ES](#español) · [FR](#français) · [IT](#italiano) · [简体中文](#简体中文)

## Deutsch

Budget / Medium / Pro nutzen dieselbe geplante Grundplattform. Nur Budget-Rohdatentreiber sind implementiert; Medium/Pro sind Konzepte. Kein Gerät ist für Atemmessungen am Menschen freigegeben. Lade den [v0.4-Branch](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.4) als ZIP herunter, entpacke ihn und öffne PowerShell im Hauptordner. Installiere Python nach [v0.2](../bench/START_HERE.de.md). Führe die vier gemeinsamen Befehle unten aus. Sie zeigen Profile, erstellen **künstliche** Daten und prüfen die deklarierte Konfiguration. Erwartet: synthetic_demo_only. Es wird keine echte Sensoridentität, Messgenauigkeit oder Sicherheit nachgewiesen. Beim Wiederholen einen neuen Dateinamen wählen.

## English

Budget / Medium / Pro share a planned platform. Only Budget raw drivers are implemented; Medium/Pro are concepts. No human breathing use is approved. Download the [v0.4 branch](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.4) ZIP, extract, open PowerShell in its root and install Python as in [v0.2](../bench/START_HERE.md). Run the four common commands below to list profiles, show Budget, create synthetic data and inspect declared configuration. Expected: synthetic_demo_only. No actual sensor identification, measurement accuracy or safety is established. Use a fresh filename when repeating.

## Español

Budget / Medium / Pro comparten una plataforma prevista. Solo se han implementado los controladores de datos brutos Budget; Medium y Pro son conceptos. No hay autorización para uso respiratorio humano. Descarga el [branch v0.4](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.4) en ZIP, extráelo, abre PowerShell en la carpeta principal e instala Python según [v0.2](../bench/START_HERE.es.md). Ejecuta los cuatro comandos comunes para ver perfiles, crear datos ficticios y comprobar la configuración declarada. Resultado esperado: synthetic_demo_only. No demuestra identidad real, exactitud ni seguridad. Usa otro nombre de archivo cada vez.

## Français

Budget / Medium / Pro partagent une plateforme prévue. Seuls les pilotes bruts Budget sont implémentés ; Medium et Pro sont des concepts. Aucun usage respiratoire humain n’est autorisé. Téléchargez la [branche v0.4](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.4) en ZIP, extrayez-la, ouvrez PowerShell à la racine et installez Python selon [v0.2](../bench/START_HERE.fr.md). Exécutez les quatre commandes communes pour afficher les profils, créer des données fictives et vérifier la configuration déclarée. Résultat attendu : synthetic_demo_only. Cela ne démontre ni identité physique, ni précision, ni sécurité. Choisissez un nouveau nom de fichier à chaque essai.

## Italiano

Budget / Medium / Pro condividono una piattaforma prevista. Sono implementati soltanto i driver per dati grezzi Budget; Medium e Pro sono concetti. Nessun uso respiratorio umano è approvato. Scarica il [branch v0.4](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.4) come ZIP, estrailo, apri PowerShell nella cartella principale e installa Python come in [v0.2](../bench/START_HERE.it.md). Esegui i quattro comandi comuni per visualizzare i profili, creare dati sintetici e verificare la configurazione dichiarata. Risultato previsto: synthetic_demo_only. Non dimostra identità reale, accuratezza o sicurezza. Per ripetere usa un nuovo nome file.

## 简体中文

Budget / Medium / Pro 共用规划中的基础平台。仅实现 Budget 原始数据驱动；Medium 和 Pro 仍是设计概念。任何配置均未获准用于人体呼吸测量。下载 [v0.4 分支](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.4) ZIP 文件并解压，在根目录打开 PowerShell，按照 [v0.2 指南](../bench/START_HERE.zh-CN.md) 安装 Python。执行下列四个通用命令，列出配置、查看 Budget、生成虚构数据并检查声明的配置。预期结果：synthetic_demo_only。这不能证明实际传感器身份、精度或安全性。重复测试时须使用新的文件名。

## Windows PowerShell – common commands

```powershell
py -3.12 firmware/bench/host/profile_check.py list
py -3.12 firmware/bench/host/profile_check.py show budget
py -3.12 firmware/bench/host/profile_check.py demo synthetic-profile.jsonl
py -3.12 firmware/bench/host/profile_check.py check budget synthetic-profile.jsonl
```

GPL-3.0-or-later.
