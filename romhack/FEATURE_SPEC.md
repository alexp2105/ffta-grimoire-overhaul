# Feature specification

## Design pillars

- Preserve the original FFTA campaign, cast, world, and readable GBA-era presentation.
- Use FFTA2 as a systems reference, not as a promise that every FFTA2 feature can be
  transplanted into the smaller GBA engine.
- Prefer stable, data-driven changes before invasive battle-engine rewrites.
- Keep all custom graphics within GBA tile, palette, sprite-size, and VRAM constraints.
- Preserve compatibility with existing saves where feasible; document any unavoidable
  incompatibility before a release.

## Target features

| Area | Intended change | Acceptance requirement |
|---|---|---|
| Jobs | Broader job roster and clearer progression, inspired by FFTA2 | Unlock rules, job stats, action lists, and sprite mappings all validated |
| Races | Add Gria and Seeq as playable races while retaining the original races | Character creation/recruitment, job access, sprites, portraits, and AI all tested |
| Ability learning | Equipment-based learning and JP-oriented progression | Learn/equip/forget flows and save persistence tested |
| MP | Regenerating MP model, if safely supportable | Turn-by-turn behavior and all existing MP users regression-tested |
| Laws | FFTA2-inspired laws with optional objectives/rewards rather than opaque punishment | Rule selection, display, enforcement, and reward flow tested |
| Clan | Expand clan privileges and progression | UI, save data, and battle effects tested |
| Missions | Add objective variety: escort, defend, retrieve, hunt, survive, and waves | Objective state, victory/failure, and mission text tested |
| Battlefield | Expand traps and terrain interactions | Tile effects, AI pathing, status interactions, and map boundaries tested |
| Summons | Expand summon/Scion variety and presentation | Targeting, costs, animation, damage, and sound tested |
| Balance | Rebalance jobs, abilities, enemies, bosses, and equipment | Data audit plus representative early/mid/late-game playtests |
| Graphics/UI | Improve battle sprites, portraits, icons, environments, spell/summon effects, and menus | Palette/tile/VRAM audit and hardware-accurate emulator review |

## Implementation rules

1. Do not assign new race/job IDs until the original tables and all consumers are mapped.
2. Do not assume the engine supports more entries merely because a data table has spare
   bytes; audit lookup bounds, save serialization, menus, AI, and battle dispatch.
3. New abilities must have explicit action type, target rules, range, costs, animation,
   sound, status behavior, and learn source.
4. New mission types must define objective state transitions and failure conditions.
5. Graphics are not considered integrated when they are only concept sheets or preview
   renders. They must be converted into game-compatible tiles/palettes and tested in-game.
6. Keep changes isolated by feature so regressions can be bisected.

## Initial implementation priority

**Phase 1 — foundation:** ROM identity check, reproducible toolchain, baseline build,
patch generation, and emulator boot test.

**Phase 2 — low-risk improvements:** validated existing engine options, ability learning
and sorting improvements, balance tables, item/ability text, and UI clarity.

**Phase 3 — systems expansion:** additional jobs and race support, then MP, laws, clan
perks, mission objectives, and battlefield mechanics.

**Phase 4 — visual pass:** custom sprite/portrait/icon/UI conversion and spell/summon
effects, followed by performance and memory audits.

This order is deliberate: new races and jobs touch many interconnected tables and
runtime paths. They should not be attempted as a blind bulk data edit.
