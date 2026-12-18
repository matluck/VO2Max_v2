# Credits and provenance

VO2Max_v2 / OpenVO₂ Cycling Lab is an independent fork and extension of the original project. It is not endorsed, manufactured, tested, or maintained by the upstream developers on our behalf.

## Previous work

- **[Lauri Peltonen (zanppa), VO2Max](https://github.com/zanppa/VO2Max)** — direct upstream project, GPLv3. This fork starts from commit [fd9d4d2](https://github.com/zanppa/VO2Max/commit/fd9d4d23c226db82083edc773c42148b402ae845).
- **[Ivor Hewitt, VO2max](https://github.com/ihewitt/VO2max)** — predecessor credited by zanppa's original README.
- **[Rabbitcreek, Accurate VO2 Max for Zwift and Strava](https://www.instructables.com/Accurate-VO2-Max-for-Zwift-and-Strava/)** — predecessor credited by zanppa's original README.

Thanks to these authors and the contributors to their respective projects.

## Existing third-party source notices

The upstream sources retain their original file headers and licenses, including:

- MartinL1 — BMP388 sensor code (MIT; [original notice](Src-PlatformIO/src/LICENSE_BMP388sensor.txt)).
- Danylo Ulianych — SDP sensor code (MIT; [original notice](Src-PlatformIO/src/LICENSE_sdpsensor.txt)).
- DFRobot Co. Ltd / ZhixinLiu — [DFRobot oxygen sensor driver](https://github.com/DFRobot/DFRobot_OxygenSensor) (MIT; original header in `Src-PlatformIO/src/DFRobot_OxygenSensor.cpp`).
- damianjwilliams — [udpplotscroll](https://github.com/damianjwilliams/udpplotscroll), credited in the upstream PC real-time plotting script; the MIT notice and Lauri Peltonen's 2024 modification notice remain intact.

This list supplements, rather than replaces, the notices in the files and the licenses of external libraries. See [LICENSE](LICENSE) and the [original README](README.md#vo2max).

## Our changes

2026-12-18 — OpenVO₂ Cycling Lab v0.1: Added an offline Python reference model, simulation and calibration tests, documentation, and a draft firmware/software patch. The original source files have not been changed by the work package. The patch carries dated modification notices; its changes have not been released as validated firmware. New reference code is offered under GPL-3.0-or-later; individual upstream files retain their licenses.

See [Changelog](cycling-lab/CHANGELOG.md) and [the v0.1 work package](cycling-lab/README.md).
