# ARM64 and XNU platform requirements

This is a research assessment, not a platform implementation. Generic ARM64 support in XNU does not provide a Moto G60 board port.

## Upstream source inspection

The public XNU snapshot inspected for this note is commit [`f6217f891ac0bb64f3d375211650a4c1ff8ca1ea`](https://github.com/apple-oss-distributions/xnu/commit/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea), whose commit message identifies it as `xnu-12377.1.9`. This is an inspected public source snapshot, **not** a selected build baseline or a claim that it matches a particular iOS image.

At that revision, [`osfmk/arm64/start.s`](https://github.com/apple-oss-distributions/xnu/blob/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/osfmk/arm64/start.s) documents boot-argument and per-CPU-data pointers on entry and reads kernel virtual base, physical base, and memory size from the boot-argument structure before creating bootstrap mappings. [`osfmk/arm64/machine_routines.c`](https://github.com/apple-oss-distributions/xnu/blob/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/osfmk/arm64/machine_routines.c) routes machine startup through platform configuration and kernel bootstrap. [`osfmk/kern/startup.c`](https://github.com/apple-oss-distributions/xnu/blob/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/osfmk/kern/startup.c) orders VM bootstrap, scheduler startup, and the point where interrupts are enabled. The source therefore exposes concrete architecture and boot interfaces, but it does not establish that the Motorola bootloader provides the required XNU structures or platform services.

XNU combines machine-independent kernel subsystems with machine-dependent code and BSD/IOKit integration. Memory management, scheduling, IPC, and much of the BSD layer are potential upstream reuse areas only when their build configuration, dependencies, and license permit. ARM exception vectors, reset/startup assembly, MMU tables, timer, interrupt controller, SMP bring-up, platform discovery, and device drivers require compatible hardware descriptions and board-specific work. Public source files remain subject to their own license headers; review and preserve the applicable Apple Public Source License and third-party notices. Do not treat all Apple repositories or files as carrying one blanket license.

## Requirements to resolve for `hanoip`

| Area | XNU/platform requirement | Moto G60 evidence today | Work still needed |
|---|---|---|---|
| CPU entry | Define entry exception level, register state, cache state, stack, and boot arguments | ARM64 is reported by the audit; no runtime entry contract is known | Obtain authorized boot-chain documentation and compare it with XNU entry assumptions |
| Exception handling | Install vectors and handle synchronous, IRQ, FIQ, and SError paths | No XNU vector or board implementation | Map supported exception-level transitions and interrupt routing |
| MMU and memory | Establish page size, physical/virtual ranges, reserved regions, and initial tables | No target memory map or reserved-region evidence | Recover a public, variant-matched memory map and write a reviewed handoff specification |
| Interrupts | Identify interrupt controller, distributor/redistributor layout, affinities, and IPI path | Not investigated | Identify controller and prove the required registers/interrupts are accessible at the intended EL |
| Timers | Select a supported architectural or SoC timer and counter frequency | Not investigated | Identify timer source, frequency, IRQ, and suspend behavior |
| SMP | Start secondary CPUs with correct release protocol, coherency, and per-CPU data | ARM64 Android build metadata names CPU variants, but no XNU bring-up evidence | Determine power-controller/PSCI or vendor mechanism and validate in a supported test platform |
| Device discovery | Translate Android DT/FDT or another handoff into XNU's expected platform/device model | Public Android build metadata exists; exact installed tree/handoff is unknown | Inspect a lawful public DTS revision and design a documented adapter or native description |
| Drivers | Provide XNU-native bus, storage, console, display, input, network, and power drivers | Android/Linux driver observations only | Scope each interface and use a supported, licensed implementation path |
| User space | Provide compatible launch, filesystem, libraries, services, and system interfaces | Android 12 is the reference environment; no Darwin user space exists here | Define an independent, lawful user-space target; public XNU alone is not a complete OS |

## Reuse and adaptation boundaries

- **Potentially reusable:** public XNU kernel subsystems and public Darwin/Apple components only after their source revision, build dependencies, and individual license are reviewed.
- **Requires adaptation:** ARM64 machine-dependent code, startup/boot-argument handling, platform initialization, and hardware-specific frameworks.
- **Cannot be assumed reusable:** Android/Linux drivers, Android HALs, vendor services, kernel modules, device firmware, or private Apple components. These use distinct interfaces and licenses; a Linux module is not an XNU driver.
- **Independent work likely:** the Moto-specific handoff, platform description, drivers, firmware-loading policy, and any non-Apple user-space environment.

## Build feasibility

The upstream XNU README documents a macOS-oriented build system with SDK and product-configuration inputs. This repository has no XNU checkout, no selected XNU configuration, and no Apple SDK/Xcode environment. The current Windows Codex workspace cannot establish a supported XNU build. No kernel compilation has been attempted or claimed. The next safe build milestone is to select a documented, publicly buildable upstream configuration and reproduce it in its supported host environment before considering a handset platform.

References: [XNU build README](https://github.com/apple-oss-distributions/xnu/blob/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/README.md), [XNU startup lifecycle](https://github.com/apple-oss-distributions/xnu/blob/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/doc/lifecycle/startup.md), [Apple Public Source License](https://opensource.apple.com/apsl/).
