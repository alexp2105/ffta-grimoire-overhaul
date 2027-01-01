# FFTA: Grimoire Overhaul — GBA ROM-hack track

This directory is the separate **Game Boy Advance ROM-hack** track. It is intentionally
kept separate from the existing native recompilation project at the repository root.

## Goal

Create a patch for the USA release of *Final Fantasy Tactics Advance* that keeps the
original campaign, characters, setting, and GBA presentation while bringing selected
systems closer to *Final Fantasy Tactics A2*. The intended output is a BPS patch, not
a redistributed game ROM.

## Build inputs

- A legally obtained USA FFTA ROM supplied by the player at build time.
- The compatible Event Assembler / ColorzCore toolchain.
- The ROM-hack source and assets in this directory (to be added and validated in
  implementation milestones).

The copyrighted ROM must never be committed, uploaded as a public artifact, or stored
in Git history. Build outputs derived from it must remain local to the user.

## Important status

**This is a project scaffold, not a playable build.** No ROM changes are claimed here.
A feature is only marked implemented after its source is present, the assembler succeeds,
and the resulting ROM or patch passes validation and emulator testing.

## Milestone order

1. Establish reproducible USA-ROM identification and a clean build pipeline.
2. Integrate and validate safe engine-level foundations from FFTA_Engine_Hacks.
3. Implement data-only balance and progression changes.
4. Implement job/race and ability-system expansions where engine capacity permits.
5. Add mission/law/clan/terrain systems in independently testable increments.
6. Replace or enhance graphics and UI assets, checking GBA palette, tile, and VRAM limits.
7. Produce a BPS patch and a compatibility/test report.

See [FEATURE_SPEC.md](FEATURE_SPEC.md) for the target design and [STATUS.md](STATUS.md)
for evidence-based progress.
