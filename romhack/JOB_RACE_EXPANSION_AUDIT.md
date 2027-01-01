# Job and race expansion audit — first pass

Reviewed against the pinned upstream engine source:
`LeonarthCG/FFTA_Engine_Hacks` commit
`14ad10060ee21474c56272fd94bcc21d5a92264c`.

## Confirmed engine structures

- The customization layer defines `highestJob 0x73`; compatibility/job scans are bounded by this configured value.
- The job ability table is indexed from `0x00` through `0x73` and stores four pointers per entry: ability-list override, extra unlock condition, visibility condition, and job-change visibility condition.
- The source marks many entries as `neverShow`, particularly monster entries, and reserves character-specific conditions for existing special jobs. These are not automatically safe free job slots.
- The replacement job-selection display is split into race pages and supports up to 42 icons per race page. This is a UI ceiling, not proof that the engine can safely support 42 additional jobs.
- Race-facing data is distributed across multiple independent structures: equip-race list, race-specific name ranges, mission dialogue offsets, dismissal text, post-battle text, portrait/palette tables, party sprites, job icons, job ability tables, and animation mappings.
- The existing upstream data currently declares five playable race pages: Hume, Bangaa, Nu Mou, Viera, and Moogle.

## Consequence for Gria and Seeq

Adding Gria and Seeq is not a one-table edit. Each race needs coordinated entries across the structures above, plus validated battle sprites, portraits/palettes, job access, animation coverage, recruit/character creation behavior, and save compatibility. The current source does not provide complete Gria/Seeq assets or a ready-made implementation.

## Consequence for additional jobs

A job ID must not be allocated solely because an entry appears blank or hidden in the table. Before allocating IDs, audit every consumer of the job ID, the maximum-ID checks, ability learning, job-change menu, AI/job dispatch, job icon and portrait lookup, animation selection, and party sprite handling. Then add a machine-checked table inventory and test each proposed ID in a ROM build.

## Next implementation gate

1. Extract the complete existing job/race table inventory from the pinned source.
2. Identify genuinely unused IDs and all references/upper bounds that constrain them.
3. Select one low-risk pilot job using an existing playable race and existing animation/weapon support.
4. Implement its job data, unlock conditions, ability list, icon and text as one isolated change.
5. Build and test job visibility, change, learning, battle animation, AI, save/load, and regression behavior before expanding the roster.

## Status

This is a source audit, not a gameplay feature. No new race or job is claimed as implemented.