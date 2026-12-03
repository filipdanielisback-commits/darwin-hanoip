# Moto G60 device audit — confirmed

This document records the initial read-only audit supplied for this project. The handset was not connected to this Codex session, so ADB observations below are transcribed from the audit record rather than independently repeated here.

## Device identity

| Field | Value | Evidence and limit |
|---|---|---|
| Manufacturer | Motorola | Project audit record |
| Device | Moto G60 | Project audit record |
| Model | XT2135-2 | Project audit record; exact retail SKU has not been cross-checked against an OEM document in this session |
| Codename | `hanoip` | Project audit record; also used by the public community device tree linked below |
| CPU architecture | ARM64 | Project audit record; the public Android device configuration declares `TARGET_ARCH := arm64` |
| Reference environment | Android 12 | Project audit record; the public LineageOS 20 device configuration is a separate Android build context and does not establish this handset's installed version |

The audit marks the device identity as **CONFIRMED** for project tracking. Keep the provenance visible: the identity and installed Android version were supplied by the project owner; this session did not read them from a live handset.

## Read-only ADB observations supplied with the audit

| Observation | Result | Interpretation |
|---|---|---|
| Network interfaces | `wlan0`, `p2p0` | Android exposes station and peer-to-peer WLAN interfaces; this does not establish Darwin support |
| Qualcomm platform path | `/sys/devices/platform/soc/18800000.qcom,icnss` | ICNSS platform device was observed |
| Platform driver | `icnss` | Android/Linux driver binding evidence only |
| WLAN kernel module | `qca_cld3_wlan.ko` | Filename observed; exact source revision, configuration, chipset match, and license remain to be established |
| WLAN configuration | `/vendor/etc/wifi/WCNSS_qcom_cfg.ini` | Android vendor configuration path observed; its contents were not accessed or copied |
| Android service | `wificond` was running | Android user-space WLAN service evidence only |
| Firmware directory access | `/vendor/firmware` returned `Permission denied` | Contents remain unknown; no permissions were bypassed |
| WLAN device uevent access | `/sys/class/net/wlan0/device/uevent` returned `Permission denied` | Device identifiers remain unknown; no permissions were bypassed |

The exact WLAN chipset has **not** been identified. Permission-denied results are not evidence that a file, device, or capability is absent.

## Public Android source inspected

The public [`motorola-sm6150-devs/device_motorola_hanoip`](https://github.com/motorola-sm6150-devs/device_motorola_hanoip) repository describes itself as a Moto G40 Fusion/Moto G60 (`hanoip`) Android device tree. Its `lineage-20` `BoardConfig.mk` declares ARM64, the board name `hanoip`, the Android platform label `sm6150`, kernel image name `Image`, boot header version 3, a separate DTBO, and a vendor firmware search path. The `sm6150` string is a build configuration label here; this audit does not use it to identify the exact silicon. These are properties of that community Android build configuration, not proof of the exact XT2135-2 production boot chain or Android 12 image layout. The adjacent `device.mk` inherits a `vendor/motorola/hanoip` product file, showing that the Android configuration expects vendor-specific components; it does not identify which proprietary files are needed by this handset's Wi-Fi.

Sources: [device-tree README](https://github.com/motorola-sm6150-devs/device_motorola_hanoip/blob/lineage-20/README.md), [`BoardConfig.mk`](https://github.com/motorola-sm6150-devs/device_motorola_hanoip/blob/lineage-20/BoardConfig.mk), [`device.mk`](https://github.com/motorola-sm6150-devs/device_motorola_hanoip/blob/lineage-20/device.mk).

## Unknown hardware details

- Exact SoC and silicon revision for this XT2135-2 handset.
- RAM size, physical memory map, reserved regions, and secure-world carve-outs.
- Exact display panel, touch controller, GPU, audio codec, storage devices, sensors, camera modules, and modem configuration.
- Exact boot ROM/bootloader stages, execution level at kernel entry, handoff registers, loaded image format, and device-tree source used by the installed Android 12 build.
- Exact Wi-Fi chipset, firmware filenames and versions, firmware redistribution terms, and the relationship between the observed module and the public kernel source.

Do not fill these gaps from another Moto G60 variant or a related phone without variant-specific evidence.

## Remaining compatibility questions

See [hardware compatibility](HARDWARE-COMPATIBILITY.md), [Wi-Fi investigation](hardware/WIFI.md), [ARM64/XNU requirements](architecture/ARM64-PORTING.md), and [boot architecture](BOOT_ARCHITECTURE.md). No XNU kernel has been built for or booted on this handset. No component is marked **SUPPORTED**.
