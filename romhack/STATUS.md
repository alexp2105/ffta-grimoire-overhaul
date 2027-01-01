# Implementation status

Last reviewed: 2027-01-01

## Current state

- [x] Created a separate branch for the GBA ROM-hack track.
- [x] Added the feature specification and acceptance criteria.
- [x] Original USA ROM located and identity-checked (16 MiB; SHA-1 matches expected AFXE dump).
- [x] Upstream Event Assembler engine-hack source located and inspected.
- [x] Added a candidate Event Assembler buildfile for the first engine foundation pass (not yet assembled).
- [ ] Reproducible assembler toolchain configured.
- [ ] Baseline ROM build completed.
- [ ] BPS patch generated.
- [ ] Emulator boot and regression tests passed.

## Inputs and constraints

The original USA ROM and the previously uploaded FFTA_Engine_Hacks source were
available in an earlier conversation context, but their binary files are not present
in the current execution workspace. They have not been copied into this repository.
The ROM must remain outside Git history; a private, local build input is required.

The repository root is an existing native static-recompilation project. This branch
keeps that project intact and introduces the ROM-hack work under `romhack/`.

## Evidence policy

Do not mark a feature complete based on a design document, generated concept art,
or a successful source upload. Completion requires:
- source and data changes present;
- successful assembler/build output;
- ROM/patch integrity checks;
- emulator boot and representative gameplay tests;
- documented limitations and known incompatibilities.
