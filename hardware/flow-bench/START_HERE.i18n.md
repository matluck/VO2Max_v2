# v0.3 — Quick start / Inicio / Démarrage / Avvio / 快速入门

[Deutsch](START_HERE.de.md) · [English technical guide](README.md) · [Español](#español) · [Français](#français) · [Italiano](#italiano) · [简体中文](#简体中文)

## Español

**Solo software para banco sin personas; no es una medición respiratoria, ni un cabezal validado.** Descarga el [branch v0.3](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.3) en ZIP y extráelo. Instala Python 3.12 como en la [guía v0.2](../bench/START_HERE.es.md). Abre PowerShell en la carpeta principal. Ejecuta los cuatro comandos comunes de abajo, en orden: datos ficticios, ajuste, comprobación con datos separados y lectura del informe. Los errores numéricos no demuestran exactitud real ni seguridad. No reutilices el mismo nombre de carpeta en otro ensayo. No realices pruebas de respiración, soplado o presión. Una calibración real exige referencia independiente y banco validado por expertos.

## Français

**Logiciel de banc sans personne uniquement ; ni débitmètre validé ni mesure respiratoire.** Téléchargez la [branche v0.3](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.3) en ZIP, extrayez-la. Installez Python 3.12 selon le [guide v0.2](../bench/START_HERE.fr.md). Ouvrez PowerShell à la racine du dossier. Exécutez les quatre commandes communes ci-dessous : données fictives, ajustement, vérification sur des données séparées, lecture du rapport. Les erreurs numériques ne prouvent ni précision réelle ni sécurité. Changez de nom de dossier pour recommencer. Pas d'essai respiratoire, de soufflage ou de pression par l'utilisateur. Un étalonnage réel exige une référence indépendante et un banc validé par des spécialistes.

## Italiano

**Solo software per un banco senza persone; non è un misuratore di flusso validato né una misura respiratoria.** Scarica il [branch v0.3](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.3) come ZIP ed estrailo. Installa Python 3.12 come nella [guida v0.2](../bench/START_HERE.it.md). Apri PowerShell nella cartella principale. Esegui i quattro comandi comuni: dati fittizi, adattamento, verifica con dati separati e lettura del rapporto. Gli errori numerici non dimostrano precisione reale o sicurezza. Per ripetere scegli un nuovo nome di cartella. Non effettuare prove respiratorie, soffiando o sotto pressione. Una calibrazione reale richiede un riferimento indipendente e un banco validato da esperti.

## 简体中文

**仅用于无人体参与的测试台软件；不是经过验证的流量测量头，也不是呼吸测量。** 将 [v0.3 分支](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.3) 下载为 ZIP 并解压。按照 [v0.2 指南](../bench/START_HERE.zh-CN.md) 安装 Python 3.12。在项目根目录打开 PowerShell，依次执行下列四个通用命令：生成虚构数据、拟合曲线、用独立数据进行数值检查、读取报告。数值误差不代表实际精度或安全性。再次运行时请使用新的目录名。用户不得进行人体呼吸、吹气或压力测试。实际校准需要独立的参考流量计以及经过专家验证的测试台。

## Windows PowerShell – common commands

```powershell
py -3.12 hardware/flow-bench/flow_cal.py demo flow-demo
py -3.12 hardware/flow-bench/flow_cal.py fit flow-demo/synthetic-fit.csv flow-demo/model.json
py -3.12 hardware/flow-bench/flow_cal.py verify flow-demo/model.json flow-demo/synthetic-verify.csv flow-demo/report.json
Get-Content flow-demo/report.json
```

GPL-3.0-or-later.
