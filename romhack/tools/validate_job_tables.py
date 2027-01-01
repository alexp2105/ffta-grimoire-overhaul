#!/usr/bin/env python3
"""Validate the dimensions and key invariants of the pinned FFTA job tables."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1] / "upstream-engine" / "Engine Hacks" / "jobAndRaceCustomization"

def read(name: str) -> str:
    path = ROOT / name
    if not path.is_file():
        raise SystemExit(f"FAIL: missing source table: {path}")
    return path.read_text(encoding="utf-8-sig")

def indexed_rows(source: str, pattern: str, label: str, expected: int) -> list[int]:
    ids = [int(x, 16) for x in re.findall(pattern, source, re.MULTILINE)]
    # The upstream ability table intentionally defines job 0x1E twice:
    # the first row is a conditional Viera Red Mage override; the second is fallback.
    if label == "job ability table" and len(ids) == expected + 1 and ids.count(0x1E) == 2:
        duplicate = ids.index(0x1E) + 1
        if ids[duplicate] == 0x1E:
            ids.pop(duplicate)
    wanted = list(range(expected))
    if ids != wanted:
        raise SystemExit(
            f"FAIL: {label}: expected {expected} sequential IDs 0x00..0x{expected-1:02X}; "
            f"found {len(ids)} entries: {ids[:5]} ... {ids[-5:] if ids else []}"
        )
    print(f"PASS: {label}: {len(ids)} sequential entries")
    return ids

def main() -> None:
    ability = read("jobAbilityTable.event")
    icons = read("jobIconTableVanilla.event")
    party = read("jobAndCharacterPartyTable.event")
    portraits = read("jobPortraitTable.event")
    palettes = read("jobPortraitPaletteTable.event")
    data = read("data.event")
    options = read("options.event")

    indexed_rows(ability, r"^/\*0x([0-9A-Fa-f]{2})\*/\s+POIN", "job ability table", 0x74)
    indexed_rows(icons, r"^/\*0x([0-9A-Fa-f]{2})\*/\s+POIN", "job icon table", 0x74)
    indexed_rows(party, r"^/\*0x([0-9A-Fa-f]{2})\*/\s+WORD", "party sprite table", 0x74)
    indexed_rows(portraits, r"^/\*0x([0-9A-Fa-f]{2})\*/\s+POIN", "portrait table", 0x100)
    indexed_rows(palettes, r"^/\*0x([0-9A-Fa-f]{2})\*/\s+POIN", "portrait palette table", 0x100)

    if not re.search(r"^#define\s+highestJob\s+0x73\s*$", options, re.MULTILINE):
        raise SystemExit("FAIL: highestJob is not 0x73; update table bounds and this validator together.")
    print("PASS: highestJob matches 0x73 and 0x74 job entries")

    race_match = re.search(r"^equipRaces:\s*\n([^\n]+)", data, re.MULTILINE)
    if not race_match:
        raise SystemExit("FAIL: equipRaces list was not found")
    race_tokens = race_match.group(1).strip().split()
    if not race_tokens or race_tokens[0] != "BYTE":
        raise SystemExit("FAIL: equipRaces is not a BYTE list")
    race_ids = [int(token, 0) for token in race_tokens[1:]]
    # equipRaces is a zero-terminated BYTE list; the final 0 is not a race page.
    if race_ids and race_ids[-1] == 0:
        race_ids.pop()
    if race_ids != [1, 2, 3, 4, 5]:
        raise SystemExit(f"FAIL: expected the five existing race pages [1,2,3,4,5], got {race_ids}")
    print("PASS: five existing playable race pages are present")

    for job_id in (0x50, 0x51, 0x52, 0x55):
        if not re.search(rf"removeUnusedFF\(0x{job_id:02X}\)", read("../newAbilities.event"), re.IGNORECASE):
            raise SystemExit(f"FAIL: expected neutralisation marker for job ID 0x{job_id:02X}")
    print("PASS: known neutralised IDs remain explicitly marked (0x50, 0x51, 0x52, 0x55)")
    print("Job/race table validation passed.")

if __name__ == "__main__":
    main()
