# Current status

**Overall:** Research documentation plus host-side metadata validation; no kernel or device implementation yet.

| Component | Status |
|---|---|
| Repository documentation | Started |
| Upstream XNU source selected | Not yet; one public source snapshot inspected for architecture research |
| Reproducible emulator build | Not yet |
| XNU emulator boot test | Not yet |
| Moto G60 hardware inventory | Initial owner-supplied audit confirmed; component research remains incomplete |
| Moto G60 device support | Not implemented |
| iOS 26 user-space compatibility | Not implemented |
| Bootable phone image | Does not exist |

## Next research tasks

1. Select and record an exact upstream XNU source tag/commit.
2. Identify the emulator target and dependencies documented by that source revision.
3. Gather and cite public Moto G60 kernel/device-tree sources.
4. Publish a feasibility assessment before considering device-specific implementation.

This status file should be updated only when there is reproducible evidence. Do not infer progress from plans or from another phone's results.

## Audit update

The initial audit reports model XT2135-2, codename `hanoip`, ARM64, and Android 12 as the reference environment. Its read-only ADB observations are transcribed in [MOTO-G60-AUDIT.md](MOTO-G60-AUDIT.md); they were not independently collected in this session. The exact Wi-Fi chipset remains unverified. No XNU source has been selected as a build baseline, compiled, or booted on a phone.

The [compatibility tracker](HARDWARE-COMPATIBILITY.md) records Wi-Fi as W.I.P., all other uninvestigated peripherals as NOT INVESTIGATED, and no component as SUPPORTED. The new compatibility validator and its unit tests are host-side metadata checks only.

