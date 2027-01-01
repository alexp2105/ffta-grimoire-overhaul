# Job and race expansion audit — implementation gate

Reviewed against the pinned upstream engine source:
`LeonarthCG/FFTA_Engine_Hacks` commit
`14ad10060ee21474c56272fd94bcc21d5a92264c`.

## Confirmed engine structures

- The customization layer defines `highestJob 0x73`; compatibility and job scans are bounded by this configured value.
- The custom job ability table has one 16-byte entry for each job ID from `0x00` through `0x73`. Its four pointers represent an ability-list override, extra unlock condition, visibility condition, and job-change visibility condition.
- The job record table is addressed at `0x521A14), with records spaced `0x34` bytes apart. The race byte is read at record offset `+4`; the job unlock requirement index is read at `+0x30`.
- The custom job-selection display has separate race pages and allows up to 42 icons per page. This is a UI ceiling, not proof that 42 new jobs can be added safely.
- Race-facing data is distributed across independent structures: equip-race list, race-specific name ranges, mission dialogue offsets, dismissal text, post-battle text, portrait/palette tables, party sprites, job icons, job ability tables, and animation mappings.
- Existing upstream data declares five playable race pages: Hume, Bangaa, Nu Mou, Viera, and Moogle.

## Important finding: apparently blank IDs are not free slots

The upstream `newAbilities.event` explicitly calls `removeUnusedFF(0x50)`, `removeUnusedFF(0x51)`, `removeUnusedFF(0x52)`, and `removeUnusedFF(0x55)`. That macro writes zero to byte `+5` of those job records. The custom ability table also marks these IDs `neverShow`, while their icon entries are empty. These IDs are deliberately neutralised by the foundation, not ready-to-use jobs.

Other entries that look blank in the custom tables may still have vanilla records, race assignments, weapon/animation dependencies, or special handling. A blank custom pointer means “fall back to vanilla” in several tables; it does not mean the underlying job is unused.

## Consequence for additional jobs

A job ID must not be allocated solely because an entry appears blank or hidden. A safe pilot needs all of the following to agree:

1. A valid job record with the intended race, stat growth, equipment flags, and unlock-requirement pointer.
2. A valid unlock/visibility entry in the custom ability table.
3. An ability list whose ability IDs and weapon-learning item data are valid.
4. A visible icon and matching race-page entry.
5. Supported battle, weapon, special, party-menu, and job-change animations/sprites.
6. Correct handling in enemy AI and mission data, not just player job selection.
7. Save/load and regression testing on a clean ROM and an existing save.

## Consequence for Gria and Seeq

Adding Gria and Seeq is not a one-table edit. Each race needs coordinated entries across the structures above, plus validated battle sprites, portraits/palettes, job access, animation coverage, recruit/character creation behavior, and save compatibility. The pinned source does not provide complete Gria/Seeq assets or a ready-made implementation.

## Next implementation gate

1. Build a machine-readable inventory of all 0x74 job records, including race, requirement index, unlock condition, ability-list override, icon, sprite, and animation coverage.
2. Trace every hard-coded job-ID range and every table indexed by job ID in the pinned engine and vanilla ROM.
3. Select one pilot only after its base job record and all dependent resources are identified. Prefer a Hume job that can reuse existing animation families and equipment classes, but do not repurpose a neutralised ID without replacing every dependent record.
4. Implement the job as one isolated patch and add automated table-bound checks to the build.
5. Build and test job visibility, job change, ability learning, equipment teaching, battle animation, enemy AI, save/load, and regression behavior before expanding the roster.

## Status

This is a source-level implementation gate, not a gameplay feature. No new race or job is claimed as implemented. The source audit has ruled out treating IDs 0x50, 0x51, 0x52, and 0x55 as ready-made free slots.