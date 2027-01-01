# Job ID inventory (pinned engine tables)

This inventory consolidates the job-indexed custom tables in the pinned upstream engine:
`LeonarthCG/FFTA_Engine_Hacks` at `14ad10060ee21474c56272fd94bcc21d5a92264c`.

It is a table-level inventory, not a claim that a job is unused in the original ROM. The custom tables deliberately fall back to vanilla data whenever a pointer is zero.

## ID ranges and custom-table behaviour

| Job ID | Custom visibility / use | Notes |
|---|---|---|
| `0x00–0x01` | Always hidden | Both use `neverShow` in the job ability table; icon table has no equip-list entry. |
| `0x02–0x2B` | Ordinary playable job range | Job icons are enabled on the race equip pages. `0x1E` has a conditional ability-list override when `fixRedMages` is enabled. |
| `0x2C–0x4C` | Hidden monster-job range | Job ability entries use `neverShow`; icon table excludes them from equip pages. Party sprite table contains monster-specific assets for much of this range. |
| `0x4D` | Conditional special job | Visibility is gated by `isEquippedOfficial`; icon table does not expose it on the ordinary equip list. |
| `0x4E–0x52` | Hidden / not established as free | All five use `neverShow`. IDs `0x50–0x52` are additionally modified by `removeUnusedFF`; `0x4E` and `0x4F` are not thereby proven free. |
| `0x53` | Babus-exclusive | Gated by character ID `0x09`. |
| `0x54` | Ezel-exclusive | Gated by character ID `0x0A`. |
| `0x55` | Hidden / explicitly neutralised | Uses `neverShow` and is modified by `removeUnusedFF`. Not a ready-made slot. |
| `0x56–0x57` | Llednar-exclusive | Gated by character ID `0x0D`; party sprite table references Llednar artwork. |
| `0x58–0x59` | Queen-exclusive | Gated by character ID `0x0E`; party sprite table references Queen artwork. |
| `0x5A–0x65` | Hidden special/monster range | Ability table marks these `neverShow`; the icon and party-sprite tables include some special handling, so do not treat them as free. |
| `0x66` | Conditional Magestorm command | Gated by whether job `0x66` is equipped; intended as a secondary-command-only entry. |
| `0x67–0x72` | Hidden range | Ability table marks these `neverShow`; several icon entries still have vanilla icon data but are not exposed as normal jobs. |
| `0x73` | Cid-exclusive | Gated by character ID `0x5E`. |

## Table dimensions confirmed

- `highestJob = 0x73`: the custom logic scans IDs through this inclusive maximum.
- Job records: base `0x521A14`, stride `0x34`; race field at offset `+0x04), unlock requirement index at `+0x30).
- Custom job ability table: 0x74 entries × 16 bytes, four pointers per entry.
- Custom job icon table: 0x74 entries × 8 bytes.
- Custom party sprite table: 0x74 entries × 16 bytes.
- Custom portrait and portrait-palette tables extend to 0x100 entries, but that larger capacity does not create additional job records.
- Race equip pages are explicitly `1, 2, 3, 4, 5` (Hume, Bangaa, Nu Mou, Viera, Moogle), terminated by zero; each page supports up to 42 displayed icons.

## Pilot-job decision

No ID in the `0x4E–0x55` range is approved for reuse by this inventory. The safe next step is to inspect the actual ROM job records and the relevant vanilla job data before selecting an ID. The most conservative first feature remains a new job built by cloning a fully understood existing playable job record and then updating every dependent table, rather than guessing from a hidden custom-table row.

## Sources inspected

- `jobAndRaceCustomization/options.event`
- `jobAndRaceCustomization/data.event`
- `jobAndRaceCustomization/jobAbilityTable.event`
- `jobAndRaceCustomization/jobIconTableVanilla.event`
- `jobAndRaceCustomization/jobAndCharacterPartyTable.event`
- `jobAndRaceCustomization/jobPortraitTable.event`
- `jobAndRaceCustomization/jobPortraitPaletteTable.event`
- `newAbilities.event`
