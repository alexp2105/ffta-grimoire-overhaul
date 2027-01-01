# Engine foundation research

## Upstream engine-hack source

The starting point is [LeonarthCG/FFTA_Engine_Hacks](https://github.com/LeonarthCG/FFTA_Engine_Hacks).
It is an Event Assembler project for the USA FFTA ROM and includes source for its
engine changes. Its documented feature set includes JP ability purchase, job/race
customization hooks, movement abilities, manual sorting, deterministic level-ups,
Morpher animation changes, and optional judge/law removal.

This is a foundation, not an FFTA2 conversion. In particular:

- Job/race customization support does not itself provide finished Gria/Seeq content.
- JP learning does not automatically provide FFTA2's full equipment mastery system.
- Removing judges is not equivalent to a redesigned optional-law challenge system.
- No evidence currently establishes a safe implementation of regenerating MP,
  additional mission objective types, or expanded summon/Scion content.

## Buildfile configuration baseline

The upstream `ROM Buildfile.event` is the source of truth for option names and
installer ordering. The first candidate configuration should enable the documented
JP learning, 1-bit abilities, custom names, movement abilities, Morpher animation
fixes, manual sorting, quick start, and intro skip. Optional judge/law removal is
not enabled by default because the target design calls for a redesigned law system,
not simply deleting it.

The candidate must be assembled against the clean USA ROM and tested before any
option is treated as working in this project.

## Toolchain limitation

The upstream instructions use Event Assembler and ColorzCore's Windows executable.
The current execution environment has neither Wine/.NET nor the assembler binaries.
The original ROM and upstream source archive are present in the project workspace,
and the ROM identity check matches the expected USA dump (SHA-1
`4ac05441f4de70a4ec3dd932116346c61b8783d9`, 16 MiB), but a ROM build cannot yet
be truthfully claimed from this environment.
