# Upstream XNU source

## Official source locations

- Repository: https://github.com/apple-oss-distributions/xnu
- Apple Open Source releases: https://opensource.apple.com/releases/

Use Apple's official release pages and repository tags to select a source snapshot. Record the exact tag or commit SHA in research notes before attempting a build.

## iOS 26 version family

Public kernel build metadata for the original iOS 26.0 release identifies the kernel version as `25.0.0` and the build identifier as `12377.2.8~1`. This places it in the `xnu-12377` source-version family.

Important distinctions:

- `xnu-12377` is a source-version family, not a complete iOS 26 source release.
- A kernel build identifier such as `12377.2.8~1` is not necessarily the exact Git tag name.
- Later iOS 26 updates can use different kernel build identifiers and source snapshots.
- Do not assume the newest public XNU tag is a drop-in match for every iOS 26 device build.

Before selecting a baseline, record:
1. iOS release and build number being researched.
2. Corresponding kernel version/build identifier, with a source reference.
3. Exact Apple XNU tag or commit selected.
4. Relevant license and notice files.
5. Known differences between the public source snapshot and the target build.

## What Apple publishes—and what it does not

The public XNU repository is kernel source. It is not the complete iOS operating system. It does not provide all iOS applications and frameworks, all device-specific drivers, firmware, private SDKs, signing infrastructure, or every platform component.

An ARM64 code path in XNU does not establish support for a Qualcomm-based Motorola phone. Device-specific platform code and drivers are a separate, substantial research problem.

## Repository policy

This project links to Apple's upstream repository rather than vendoring a second copy. Do not add proprietary Apple system images, firmware, signing keys, or other restricted materials here. Preserve upstream copyright and license notices for any source excerpts that are legally appropriate to include.

## Initial ARM64 source inspection

For platform research, the public XNU commit [`f6217f891ac0bb64f3d375211650a4c1ff8ca1ea`](https://github.com/apple-oss-distributions/xnu/commit/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea) was inspected. Its commit message names `xnu-12377.1.9`; this snapshot is **not** selected as a Moto G60 build baseline. In particular, it is not evidence that the project has matched a target iOS kernel build.

The [`arm64/start.s`](https://github.com/apple-oss-distributions/xnu/blob/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/osfmk/arm64/start.s) entry code consumes XNU boot arguments and builds early virtual/physical mappings; [`arm64/machine_routines.c`](https://github.com/apple-oss-distributions/xnu/blob/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/osfmk/arm64/machine_routines.c) starts the machine-dependent bootstrap; [`kern/startup.c`](https://github.com/apple-oss-distributions/xnu/blob/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/osfmk/kern/startup.c) orders VM, scheduler, and interrupt-enable phases. These establish ARM64 source paths and interfaces, not Moto G60 support. See [the platform requirements assessment](architecture/ARM64-PORTING.md).

XNU and related Apple open-source repositories have per-file and per-project license conditions. Review the applicable license and notices before adapting source; do not assume public XNU includes proprietary iOS user space, device firmware, private SDKs, or every required platform driver.

