# Hardware compatibility tracker

This table tracks evidence and implementation status for `hanoip`. The machine-readable source is [`devices/hanoip/compatibility.json`](../devices/hanoip/compatibility.json); run `python tools/validate_compatibility.py` to check that this table matches it and that status claims meet the evidence rules.

<!-- compatibility-table:start -->
| Component | Status |
|---|---|
| Moto G60 device audit | CONFIRMED |
| ARM64 architecture | CONFIRMED |
| Wi-Fi | W.I.P. |
| Bluetooth | NOT INVESTIGATED |
| Display | NOT INVESTIGATED |
| Touchscreen | NOT INVESTIGATED |
| GPU | NOT INVESTIGATED |
| Audio | NOT INVESTIGATED |
| Storage | NOT INVESTIGATED |
| USB | NOT INVESTIGATED |
| Battery and charging | NOT INVESTIGATED |
| Sensors | NOT INVESTIGATED |
| Camera | NOT INVESTIGATED |
| Cellular modem | NOT INVESTIGATED |
<!-- compatibility-table:end -->

## Status definitions

- **CONFIRMED** — verified with cited evidence. This does not mean Darwin support.
- **W.I.P.** — investigation or implementation work is active.
- **NOT INVESTIGATED** — no meaningful investigation has been completed.
- **NOT IMPLEMENTED** — the implementation does not exist.
- **BLOCKED** — a documented technical obstacle prevents the next step.
- **TESTING** — an implementation exists and is being tested.
- **SUPPORTED** — demonstrated to work in the actual target operating system on the target hardware, with reproducible evidence.

Android functionality, a Linux driver, a device-tree declaration, or a successful host-side check never qualifies as **SUPPORTED**. A **SUPPORTED** record must include target OS, test name, test date, result, and evidence in the JSON record.

## Evidence notes

- The audit and ARM64 rows are confirmed for project tracking from the owner-supplied audit and the cited Android board configuration. They do not imply XNU compatibility.
- Wi-Fi is **W.I.P.** because Android-side observations are available but the exact chipset, firmware requirements, XNU driver, and Darwin tests are missing.
- The remaining peripherals have not yet had a meaningful component-level investigation in this repository.
