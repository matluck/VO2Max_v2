# 快速入门 – VO2Max_v2 v0.2（Windows，简体中文）

[DE](START_HERE.de.md) · [EN](START_HERE.md) · [ES](START_HERE.es.md) · [FR](START_HERE.fr.md) · [IT](START_HERE.it.md) · [简体中文](START_HERE.zh-CN.md)

> **仅用于传感器开发测试台。** 请勿将此原型连接至呼吸回路、佩戴或用于人体。固件已通过自动化 CI 编译，但完整的实物装配尚未验证。22 mm 面罩接口是未来版本的设计方向。

## 1. 我将搭建什么？

通过 USB 在 Windows 电脑上记录三个传感器的带时间戳原始数据及故障状态。当前不输出经过校准的氧气浓度、呼吸流量、VO2 或 VO2max。先不连接任何传感器。测试台开发不需要 3D 打印机或定制电路板；完全免焊接的线束尚未验证。

```mermaid
flowchart LR
  DP["压差传感器"] --- A["ESP32"]
  O["氧气传感器"] --- A
  E["环境传感器"] --- A
  A -->|"USB · 供电和数据"| PC["Windows 电脑"]
  PC --> F["原始数据 · JSONL"]
```

## 2. 零件清单：购买前核对

| 零件 | 必须核对的型号和条件 | 估计价格 |
|---|---|---:|
| ESP32 DevKit | 经典 ESP32-WROOM-32，非 C3/S3；带 USB 和已安装、标记清晰的排针 | 8–12 欧元 |
| BME280 模块 | 真正的 BME280，而非 BMP280；兼容 3.3 V I²C | 5–10 欧元 |
| DFRobot SEN0322 | Gravity I²C 氧气传感器 | 55–65 欧元 |
| Sensirion SDP810-500Pa | 确认是 500 Pa 型号，购买前确认合适的电气连接器 | 28–40 欧元 |
| 线缆 | USB 数据线及与实际连接器匹配的短绝缘模块线缆 | 5–10 欧元 |

测试台零件估计 **101–137 欧元**，不含运费、工具、外壳、电池、呼吸部件及验证设备。这不是实时报价或已批准的采购清单。[可编辑物料清单](BOM.csv)。

第 3–5 步无需硬件。第 7 步如无法确认引脚、供电负载、总线电压和上拉电阻，请有电子经验的人员协助。

## 3. 下载项目

1. 打开 [cycling-lab-v0.2 开发分支](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.2)。
2. 选择 **Code → Download ZIP** 并解压。
3. 打开包含 firmware 和 hardware 的解压目录。
4. 在该目录中打开 Windows Terminal 或 PowerShell，检查路径：

```powershell
Test-Path .\firmware\bench\platformio.ini
```

预期：`True`。否则请先切换至正确的目录。

## 4. 安装工具

从 [python.org](https://www.python.org/downloads/windows/) 安装 Python 3.12，如有选项，请启用 Python 启动器及 PATH。重新打开终端。

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install platformio==6.1.18 pyserial==3.5
```

虚拟环境可以隔离项目工具，无需更改 PowerShell 执行策略。

## 5. 不连接设备的软件测试

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s firmware/bench/host -v
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench
```

预期：测试显示 `OK`，PlatformIO 显示 `SUCCESS`。首次运行将下载额外工具，需要联网。软件测试成功不代表实际传感器已经验证。

## 6. 单独测试 ESP32

1. 仅通过 USB 数据线连接新的兼容 ESP32 开发板，不连接传感器、电池或外部电源。
2. 在 Windows 设备管理器的“端口 (COM 和 LPT)”中查找 COM 端口，或者：

```powershell
.\.venv\Scripts\python.exe -m platformio device list
```

3. 将示例中的 COM5 替换为实际端口。上传操作将覆盖所选 ESP32 中原有固件：

```powershell
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench -t upload --upload-port COM5
```

4. 记录 20 秒。必要时在开始记录之后按开发板的 EN/RESET 键，以记录启动信息：

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 board-001.jsonl --seconds 20
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect board-001.jsonl
```

因为未连接传感器，出现 boot/init 和 not_ready 状态属于预期结果。启动信息可能被标记为格式错误。这不是生理测量，也不是完整系统验证。

## 7. 完成电子检查后才能添加传感器

线束还没有经过实物装配验证。模块通电前，请在有经验的人员协助下核对实际引脚编号、线缆、稳压器负载和 I²C 总线上拉电阻。不要根据线缆颜色或接头外观来猜测接线。

| 信号 | ESP32 |
|---|---|
| 3.3 V | 3V3（仅在验证供电能力后使用） |
| 地 | GND |
| I²C 数据 | GPIO21 |
| I²C 时钟 | GPIO22 |

请参阅 [wiring.csv](wiring.csv) 和[硬件参考文档](README.md)中的各模块连接信息；特别注意 SDP810 的底视图引脚编号。ESP32 GPIO 不得使用 5 V 上拉。每次接线前拔掉 USB；依次连接并单独测试 BME280、SEN0322、SDP810，不能同时添加。如发生过热、异常气味或异常电流，请立即断开连接。不要同时通过电脑 USB 和电池为开发板供电。

本指南不包含人体呼吸、气体输送、密闭压力装置或呼吸管路。

## 8. 记录并检查测试台数据

各模块通过电气检查后，在干燥的室内空气和静态条件下进行记录：

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 bench-001.jsonl --seconds 240
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect bench-001.jsonl
```

每次记录使用新的文件名。按 Ctrl+C 停止记录。不会覆盖已有文件。

| 输出 | 含义 |
|---|---|
| sdp:read_ok | 已读取压差数据帧并检查 CRC |
| o2:read_ok | 已读取未经解释的氧气寄存器字节 |
| bme:read_ok | 已读取环境传感器原始 ADC 数据 |
| not_ready / short_read / crc_error | 模块未连接或数据/通信故障 |
| o2_warming_records | 仅为固件计时估计，并非传感器稳定性验证 |
| missing_records / missed_slots | 数据缺失或跳过采样时隙 |

没有自动校准。read_ok 仅表示数据帧状态，不证明测量准确。

## 9. 常见问题

| 问题 | 检查事项 |
|---|---|
| 找不到 py | 检查 Python 安装和启动器，重启终端 |
| Test-Path 显示 False | 切换到正确的解压目录 |
| 无 COM 端口 | 检查 USB 数据线及实际 USB 串口芯片的官方驱动 |
| 端口被占用 | 关闭其他串口程序 |
| 上传失败 | 核对开发板、端口与厂家 BOOT/EN 操作说明 |
| 只连接 ESP32 时传感器 not_ready | 正常 |
| BME280 连接后仍未就绪 | 断电，确认芯片型号和配置的地址 |
| 文件已经存在 | 使用新文件名 |
| 大量错误、重启或异常发热 | 拔掉 USB，保留日志，请专业人员检查电路 |

报告问题时请提供准确的开发板和传感器型号、版本、分支/commit、失败步骤、完整错误及 inspect 摘要。仅分享不含个人信息、未进行人体测试的测试台数据。

## 10. 后续开发阶段

验证模块化线束和图解机械装配；兼容 22 mm 接口；流量测量头及校准；可更换的受保护电池和移动记录。[面罩接口设计决策](../decisions/001-mask-interface.md)。以上不是已经发布的人体使用指南。在用于人体之前，完整呼吸系统必须经过独立验证。

参考资料：[PlatformIO](https://docs.platformio.org/en/latest/) · [Espressif ESP32-DevKitC](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/index.html) · [DFRobot SEN0322](https://wiki.dfrobot.com/sen0322/) · [Sensirion SDP8xx-Digital datasheet](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf) · [Bosch BME280](https://www.bosch-sensortec.com/products/environmental-sensors/humidity-sensors-bme280/)

许可证：GPL-3.0-or-later。[致谢](../../CREDITS.md)。
