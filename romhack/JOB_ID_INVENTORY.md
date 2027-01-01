# Job ID inventory (pinned engine tables and clean-ROM audit)

This inventory consolidates the job-indexed custom tables in the pinned upstream engine:
`LeonarthCG/FFTA_Engine_Hacks` at `14ad10060ee21474c56272fd94bcc21d5a92264c`.

It distinguishes table visibility from actual ROM job records. A blank custom-table row is not proof that a job slot is unused.

## ROM-backed findings

The clean USA ROM was inspected directly at job-record base `0x521A14`, stride `0x34`. The race byte is at offset `+0x04`; the unlock requirement index is at `+0x30`.

- IDs `0x02–0x2B` contain the 42 ordinary playable job records across the five original races.
- IDs `0x2C–0x47` contain monster-job records.
- IDs `0x48–0x4C` are five genuinely empty record slots in the clean ROM: their race field is zero and the job-specific record payload is blank. These are the first candidate IDs for expansion.
- ID `0x4D` is populated and is not free.
- IDs `0x4E–0x59` contain special/character-specific records and must remain reserved.
- IDs `0x5A–0x73` contain special/monster/command records and must remain reserved.

**Important:** `0x48–0x4C` are candidate slots, not implemented jobs. Before exposing any one of them, its full job record must be populated and the job's ability list, unlock conditions, icon, palette, party sprite, portrait behavior, name/help text, race compatibility, and animation support must be defined. The job wheel and job-change routines must then be tested in-game. No job has been added yet.

## ID ranges and custom-table behaviour

| Job ID | Custom visibility / use | Notes |
|---|---|---|
| `0x00–0x01` | Always hidden | Both use `neverShow`; no equip-list entry. |
| `0x02–0x2B` | Ordinary playable jobs | Existing five-race job roster. `0x1E` has a conditional Viera Red Mage ability override. |
| `0x2C–0x47` | Monster jobs | Existing monster records and party-sprite assets. |
| `0x48–0x4C` | Empty ROM records; candidate expansion slots | Currently hidden by custom tables; no job implementation yet. |
| `0x4D` | Conditional special job | Populated official/judge-related record. |
| `0x4E–0x52` | Hidden/reserved | `0x50–0x52` are also modified by `removeUnusedFF`; not approved for reuse. |
| `0x53` | Babus-exclusive | Gated by character ID `0x09`. |
| `0x54` | Ezel-exclusive | Gated by character ID `0x0A`. |
| `0x55` | Hidden/reserved | Explicitly neutralised by `removeUnusedFF`. |
| `0x56–0x57` | Llednar-exclusive | Gated by character ID `0x0D`. |
| `0x58–0x59` | Queen-exclusive | Gated by character ID `0x0E`. |
| `0x5A–0x65` | Hidden special/monster range | Includes judge/special handling. |
| `0x66` | Conditional Magestorm command | Intended as a secondary-command-only entry. |
| `0x67–0x72` | Hidden range | Includes additional special/command records; not treated as free. |
| `0x73` | Cid-exclusive | Gated by character ID `0x5E`. |

## Table dimensions confirmed

- `highestJob = 0x73`: custom logic scans IDs through this inclusive maximum.
- Job records: base `0x521A14`, stride `0x34`; race field at `+0x04), unlock requirement index at `+0x30).
- Custom job ability table: 0x74 entries × 16 bytes, four pointers per entry.
- Custom job icon table: 0x74 entries × 8 bytes.
- Custom party sprite table: 0x74 entries × 16 bytes.
- Custom portrait and portrait-palette tables extend to 0x100 entries, but that larger capacity does not create additional job records.
- Race equip pages remain `1, 2, 3, 4, 5` (Hume, Bangaa, Nu Mou, Viera, Moogle), terminated by zero; each page supports up to 42 displayed icons.

## Implementation decision

Proceed with job expansion using the five original races only. First pilot target: allocate one of `0x48–0x4C` after defining its complete record and dependencies. The remaining candidate IDs should be held back until the pilot passes menu, learning, battle, save/load, and regression tests.

## Sources inspected

- Clean USA ROM job records at `0x521A14) (16 MiB ROM, SHA-1 `4ac05441f4de70a4ec3dd932116346c61b8783d9`).
- Upstream `jobAndRaceCustomization/options.event`
- Upstream `jobAndRaceCustomization/data.event`
- Upstream `jobAndRaceCustomization/jobAbilityTable.event`
- Upstream `jobAndRaceCustomization/jobIconTableVanilla.event`
- Upstream `jobAndRaceCustomization/jobAndCharacterPartyTable.event`
- Upstream `jobAndRaceCustomization/jobPortraitTable.event`
- Upstream `jobAndRaceCustomization/jobPortraitPaletteTable.event`
- Upstream `newAbilities.event`
