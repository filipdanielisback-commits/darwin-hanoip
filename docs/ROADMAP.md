# Research roadmap

All milestones are exploratory. A milestone is complete only when its evidence and limitations are documented.

## Phase 0 — Project setup

- [x] Create repository and document scope.
- [x] Link the official XNU source.
- [ ] Record the selected upstream XNU tag and commit SHA.
- [ ] Add source references for the Moto G60 platform.

## Phase 1 — Emulator research

- [ ] Identify an officially documented emulator target supported by the selected XNU source.
- [ ] Set up a reproducible build environment using upstream documentation.
- [ ] Record required tools, SDKs, headers, and build limitations.
- [ ] Build only for the documented emulator target.
- [ ] Capture logs and record whether the result boots in that emulator.

## Phase 2 — Moto G60 platform study

- [ ] Confirm device codename, board identifiers, SoC, memory, storage, display, and peripherals from reliable sources.
- [ ] Locate and review public Android kernel and device-tree sources.
- [ ] Map which required hardware interfaces have public documentation.
- [ ] Document missing source, firmware, and driver dependencies.
- [ ] Assess boot-chain and platform compatibility at a high level without modifying a device.

## Phase 3 — Feasibility assessment

- [ ] Compare the upstream XNU platform assumptions with the documented Moto G60 hardware.
- [ ] Identify the minimum platform components that would be needed.
- [ ] Separate technically plausible work from unsupported assumptions.
- [ ] Publish a go/no-go report before any device-specific implementation is considered.

## Phase 4 — Compatibility research

Only proceed if the feasibility report identifies a lawful, technically credible path. Keep development in an emulator or other supported test environment. Do not create or distribute a phone installer or flashable image as part of this roadmap.

## Explicitly not promised

A bootable Moto G60 image, iOS 26 user space, Apple services, App Store, activation, cellular, camera, GPU acceleration, Wi-Fi, Bluetooth, touchscreen, or battery reporting. Each would require separate evidence and implementation.

## Device-specific milestone status

This status map connects the project phases above to the current Moto G60 evidence. Only the initial audit milestone is confirmed; research notes and plans do not count as implementation or hardware testing.

| Milestone | Status | Evidence or gate |
|---|---|---|
| 1. Moto G60 device audit | CONFIRMED | [Owner-supplied audit record](MOTO-G60-AUDIT.md); ADB observations were not re-collected in this session |
| 2. Hardware compatibility investigation | W.I.P. | [Compatibility tracker](HARDWARE-COMPATIBILITY.md); Wi-Fi evidence only so far |
| 3. Darwin/XNU source investigation | W.I.P. | [Upstream XNU notes](UPSTREAM_XNU.md); snapshot inspected, no build baseline selected |
| 4. ARM64 compatibility research | W.I.P. | [ARM64 platform assessment](architecture/ARM64-PORTING.md) |
| 5. Boot architecture research | W.I.P. | [Boot architecture notes](BOOT_ARCHITECTURE.md); production handoff remains unknown |
| 6. Kernel adaptation | NOT IMPLEMENTED | No Moto-specific XNU kernel changes exist |
| 7. Initial boot development | NOT IMPLEMENTED | No bootable artifact or handset boot attempt exists |
| 8. Hardware driver development | NOT IMPLEMENTED | No Moto G60 Darwin drivers exist |
| 9. Wi-Fi driver research and implementation | W.I.P. | Android observations recorded; chipset and XNU interface not established; no driver implemented |
| 10. Hardware testing | NOT INVESTIGATED | No Darwin/XNU hardware test has been performed |
| 11. Further operating-system integration | NOT IMPLEMENTED | No Darwin user-space integration exists |

Status labels follow [the compatibility tracker](HARDWARE-COMPATIBILITY.md). A milestone changes only when its stated evidence gate is met.

