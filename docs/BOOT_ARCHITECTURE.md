# Moto G60 boot architecture research

**Status:** W.I.P. research; no boot image or handset test exists.

## What is documented so far

The project audit identifies the reference environment as Android 12. The public community [`hanoip` Android device configuration](https://github.com/motorola-sm6150-devs/device_motorola_hanoip/blob/lineage-20/BoardConfig.mk) declares an ARM64 Android kernel image named `Image`, boot header version 3, a separate DTBO, `BOARD_KERNEL_BASE := 0x00000000`, 4096-byte pages, and `BOARD_INCLUDE_DTB_IN_BOOTIMG := true`. This is configuration for that repository's LineageOS 20 build branch, not a measured XT2135-2 memory map or verified stock Android 12 boot layout. The `device.mk` file also names `boot`, `dtbo`, `vbmeta`, and `vendor_boot` among its A/B partitions; that describes the community Android product config, not an XNU boot contract.

The Android Open Source Project documents boot-image header versions and Verified Boot as part of Android's boot process. Android 12 can use header v3 or v4 depending on the device design; a community build setting alone does not establish which exact format is used by this handset's installed system. Verified Boot links each boot stage to the next and verifies executable images. The current phone's lock state, OEM policy, keys, rollback state, and exact Motorola bootloader behavior have not been investigated.

## XNU handoff gap

XNU's public ARM64 entry code consumes an XNU boot-argument structure with kernel virtual/physical bases, memory size, and per-CPU data. Android's generic kernel handoff, boot image, bootconfig, and device tree do not by themselves prove that those XNU inputs exist. A port would need a documented, lawful way to load the kernel and supply an equivalent, validated platform description before XNU's early MMU, exception, timer, interrupt, and SMP setup.

## Unknowns

- Exact production boot ROM and bootloader stages and their supported image formats.
- CPU exception level, register values, cache/MMU state, and interrupt masks at kernel entry.
- Whether the loader passes a flattened device tree, which revision it uses, and the memory ranges it describes.
- Physical RAM map, secure-world reservations, kernel placement, initrd/ramdisk placement, and DTB/DTBO addresses for XT2135-2.
- How an alternative kernel would be authenticated, and which hardware-backed rollback or verified-boot rules apply.
- The relationship between the public community `BoardConfig.mk` values and the actual reference Android 12 installation.
- Any supported development/debug interface that can test a different kernel without risking the user's phone.

## Safe research requirements

1. Continue with public source and read-only documentation only. Do not unlock the bootloader, change boot settings, flash, wipe, or modify the phone.
2. Match device-tree and kernel source to the exact model variant and record the commit hashes and licenses.
3. Document an XNU-compatible entry contract on paper before writing startup code; include entry level, registers, memory ownership, interrupt state, and the platform-description format.
4. Validate that contract in an explicitly supported emulator or development board before considering any device-specific experiment.

There is no bootable kernel, `boot.img`, system image, or installer in this project. No boot attempt has occurred.

References: [AOSP boot image header](https://source.android.com/docs/core/architecture/bootloader/boot-image-header), [AOSP bootloader overview](https://source.android.com/docs/core/architecture/bootloader), [AOSP Verified Boot](https://source.android.com/docs/security/features/verifiedboot), [XNU ARM64 startup](https://github.com/apple-oss-distributions/xnu/blob/f6217f891ac0bb64f3d375211650a4c1ff8ca1ea/osfmk/arm64/start.s).
