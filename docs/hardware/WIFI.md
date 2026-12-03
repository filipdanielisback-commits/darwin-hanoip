# Wi-Fi investigation — W.I.P.

**Status:** W.I.P.  
**Darwin/XNU driver:** NOT IMPLEMENTED  
**Darwin/XNU Wi-Fi functionality:** NOT TESTED  
**Android observations:** supplied by the initial read-only Moto G60 audit

## Observed Android evidence

The audit record reports:

- Interfaces `wlan0` and `p2p0`.
- Qualcomm ICNSS platform path `/sys/devices/platform/soc/18800000.qcom,icnss` and driver name `icnss`.
- Android WLAN module filename `qca_cld3_wlan.ko`.
- Configuration path `/vendor/etc/wifi/WCNSS_qcom_cfg.ini`.
- Android service `wificond` running.
- Permission denied when reading `/vendor/firmware` and `/sys/class/net/wlan0/device/uevent`.

The exact chipset, board revision, module source revision, loaded firmware, calibration data, and bus/device identifiers are **unverified**. The permission errors remain access limitations; this project does not bypass them or seek restricted files by another route.

## What the public Android tree establishes

The public [`hanoip` LineageOS 20 `BoardConfig.mk`](https://github.com/motorola-sm6150-devs/device_motorola_hanoip/blob/lineage-20/BoardConfig.mk) sets `TARGET_ARCH := arm64`, names the board `hanoip`, uses an Android kernel image named `Image`, selects a boot image header version, and sets `firmware_class.path=/vendor/firmware_mnt/image`. The corresponding [`device.mk`](https://github.com/motorola-sm6150-devs/device_motorola_hanoip/blob/lineage-20/device.mk) inherits a vendor product file. This confirms Android build integration and a vendor-firmware arrangement for that source branch. It does **not** identify this phone's exact WLAN part or prove the observed module's dependencies. Do not infer the chipset from the words `WCNSS`, `ICNSS`, or `qca_cld3` alone.

## Firmware and licensing questions

The observed vendor paths suggest that Android WLAN operation may rely on vendor-provided firmware, configuration, calibration, or board data. The exact files and loading protocol are not known from the permitted observations. Before any driver design, determine from public, authorized sources:

1. The exact WLAN silicon and bus interface for XT2135-2.
2. The public source revision and license corresponding to `qca_cld3_wlan.ko`.
3. Firmware and calibration filenames, interfaces, version coupling, and lawful redistribution terms.
4. Whether documented command, control, data, power, and regulatory interfaces exist independently of Android services.

No proprietary firmware is included or redistributed by this project. Do not bypass Android permissions to obtain it.

## Compatibility approaches to evaluate

- **Native XNU driver:** implement an XNU/IOKit driver for the identified hardware protocol and power lifecycle. This needs public register/protocol documentation and licensed firmware access; neither is established yet.
- **Independent protocol implementation:** use public hardware specifications and permitted firmware to implement the needed transport and control path. Do not copy Linux kernel APIs or assume the Linux module can be loaded by XNU.
- **Separate service or transport layer:** only consider after defining a stable, documented interface and security model. An Android `wificond` service is not available as an XNU system service and is not evidence of portability.

These are research options, not implementations. No driver source has been created because the chipset and interfaces are not yet established.

## Next evidence and test gates

1. Record read-only `getprop`, `uname`, `/proc/device-tree` or other already-authorized public Android identifiers without bypassing access controls; retain only non-personal output and note the collection date.
2. Match the exact model and device-tree revision to public kernel sources; inspect source and declared licenses, not proprietary firmware blobs.
3. Identify the WLAN device from an authorized service record, public board documentation, or a user-provided diagnostic that does not expose private data.
4. Map power, clock, interrupt, bus, firmware-load, calibration, and regulatory dependencies.
5. Implement and test a driver only in a supported development environment. First tests must verify enumeration, firmware-load behavior, scan, association, data transfer, suspend/resume, and regulatory behavior with logs and source revisions.
6. Only mark **SUPPORTED** after those functions work in the actual target Darwin/XNU system on the target hardware with reproducible evidence.

No Wi-Fi test has been performed under Darwin/XNU.
