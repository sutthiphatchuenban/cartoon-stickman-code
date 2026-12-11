#!/usr/bin/env python3
"""Fast, zero-dependency catalog search over catalog/assets.jsonl.

Examples:
    python tools/search_catalog.py ผี --cat creatures,characters
    python tools/search_catalog.py --cat loc ตลาด กลางคืน
    python tools/search_catalog.py --cat sounds rain --limit 15
    python tools/search_catalog.py --plate teen_boy_spiky
    python tools/search_catalog.py --stats
"""
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_DIR = ROOT / "catalog"
ASSETS_JSONL = CATALOG_DIR / "assets.jsonl"

CAT_ALIASES = {
    "char": "characters", "character": "characters", "characters": "characters",
    "act": "acting", "acting": "acting", "pose": "acting",
    "cre": "creatures", "creature": "creatures", "creatures": "creatures",
    "prop": "props", "props": "props",
    "scen": "scenery", "scenery": "scenery",
    "loc": "locations", "location": "locations", "locations": "locations", "set": "locations",
    "fx": "effects", "eff": "effects", "effect": "effects", "effects": "effects",
    "sfx": "sounds", "snd": "sounds", "sound": "sounds", "sounds": "sounds", "audio": "sounds",
}

MOODS = frozenset(("day", "dusk", "night", "horror", "memory",
                   "firstlight", "overcast", "golden", "bluehour", "misty"))

THAI_MOOD_HINTS = {
    "กลางวัน": "day",
    "เย็น": "dusk", "โพล้เพล้": "dusk",
    "กลางคืน": "night",
    "สยองขวัญ": "horror",
    "ความทรงจำ": "memory",
    "แสงแรก": "firstlight",
    "ฟ้าครึ้ม": "overcast",
    "แดดสีทอง": "golden",
    "ฟ้าสีน้ำเงิน": "bluehour",
    "หมอกลง": "misty",
}


def _ensure_utf8():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def load_records():
    if not ASSETS_JSONL.is_file():
        sys.exit(
            f"Missing {ASSETS_JSONL}. Generate it first with:\n"
            f"  python -m stickman.catalog --index"
        )
    records = []
    with ASSETS_JSONL.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def parse_cats(raw_list):
    if not raw_list:
        return None
    out = set()
    for chunk in raw_list:
        for token in chunk.split(","):
            key = token.strip().lower()
            if not key:
                continue
            if key not in CAT_ALIASES:
                valid = ", ".join(sorted(set(CAT_ALIASES.values())))
                sys.exit(f"Unknown category '{token}'. Valid: {valid}")
            out.add(CAT_ALIASES[key])
    return out


def parse_packs(raw_list, known_packs):
    if not raw_list:
        return None
    out = set()
    for chunk in raw_list:
        for token in chunk.split(","):
            key = token.strip().lower()
            if not key:
                continue
            if known_packs and key not in known_packs:
                sys.exit(f"Unknown pack '{token}'. Valid: {', '.join(sorted(known_packs))}")
            out.add(key)
    return out


def plate_cell(rec):
    """(plate_path, row, col) for a catalog sheet cell, or None for sounds/missing."""
    if rec["cat"] == "sounds" or not rec.get("plate") or not rec.get("n"):
        return None
    per = 20 if rec["cat"] in ("locations", "effects") else 25
    cols = 4 if rec["cat"] in ("locations", "effects") else 5
    k = (rec["n"] - 1) % per
    return CATALOG_DIR / rec["plate"], k // cols + 1, k % cols + 1


def format_row(rec, extra_note=""):
    tags = ", ".join(rec.get("tags", []))
    pack = rec.get("pack", "-")
    if rec["cat"] == "sounds":
        loop = " loop" if rec.get("loop") else ""
        tail = f"{rec.get('dur', '')}s{loop}"
    else:
        cell = plate_cell(rec)
        tail = f"catalog/{rec['plate']}" + (f" cell r{cell[1]}c{cell[2]}" if cell else "")
        if rec.get("angles"):
            tail += f" | angles: {','.join(rec['angles'])}"
    id_str = rec["id"] + (f" {extra_note}" if extra_note else "")
    return f"{rec['cat']:10s} | {pack:9s} | {id_str:38s} | {rec['th']} | [{tags}] | {tail}"


def cmd_stats(records):
    by_cat = Counter(r["cat"] for r in records)
    by_pack = Counter(r.get("pack", "unknown") for r in records)
    print(f"Total assets: {len(records):,}")
    for cat, count in by_cat.items():
        if cat == "locations":
            layouts = len({r.get("layout") for r in records if r["cat"] == "locations"})
            print(f"  {cat:11s}: {count:5,d}  ({layouts} layouts x {count // max(layouts, 1)} moods)")
        else:
            print(f"  {cat:11s}: {count:5,d}")
    print("By pack:")
    for pack, count in by_pack.most_common():
        print(f"  {pack:11s}: {count:5,d}")


def cmd_plate(records, target_id, as_json):
    matches = [r for r in records if r["id"] == target_id]
    if not matches:
        matches = [r for r in records if r.get("layout") == target_id and r.get("mood") == "day"]
    if not matches:
        sys.exit(f"Asset '{target_id}' not found in {ASSETS_JSONL.name}.")
    if as_json:
        for r in matches:
            if "plate" in r:
                r = dict(r, plate_path=str(CATALOG_DIR / r["plate"]))
            print(json.dumps(r, ensure_ascii=False))
        return
    for r in matches:
        print(format_row(r))
        cell = plate_cell(r)
        if cell:
            print(f"  plate_path: {cell[0]}")
            print(f"  cell: row {cell[1]}, col {cell[2]}  (read this cell before using the asset)")
        if not as_json and r.get("cat") == "locations" and r.get("layout"):
            print(f"  staging review: py tools/staging_review.py --layout {r['layout']} --mood {r.get('mood', 'day')}")


def main(argv=None):
    _ensure_utf8()
    p = argparse.ArgumentParser(description="Search stickman asset catalog without importing cairo.")
    p.add_argument("query", nargs="*", help="Keywords to match across id, Thai name, tags, category (AND logic)")
    p.add_argument("-c", "--cat", action="append", help="Category filter (comma-separated or repeatable; aliases like loc, char, fx, sfx work)")
    p.add_argument("--pack", action="append", help="Pack filter (comma-separated or repeatable; see --stats for all packs)")
    p.add_argument("-t", "--tag", action="append", default=[], help="Require tag substring (repeatable)")
    p.add_argument("-p", "--prefix", help="Require ID prefix (e.g. mapped_, ang_, frame_)")
    p.add_argument("-m", "--mood", help="Filter location mood (e.g. night, horror)")
    p.add_argument("--all-moods", action="store_true", help="Do not collapse matching location layouts to 1 row")
    p.add_argument("--plate", metavar="ID", help="Lookup exact asset ID (or location layout) and print its plate path")
    p.add_argument("--stats", action="store_true", help="Print catalog summary counts")
    p.add_argument("-n", "--limit", type=int, default=30, help="Max rows to print (default: 30, 0 = all)")
    p.add_argument("--json", action="store_true", help="Output JSON lines")
    args = p.parse_args(argv)

    records = load_records()
    if args.stats:
        cmd_stats(records)
        return
    if args.plate:
        cmd_plate(records, args.plate, args.json)
        return

    cats = parse_cats(args.cat)
    known_packs = {r["pack"] for r in records if "pack" in r}
    packs = parse_packs(args.pack, known_packs)
    terms = [q.lower() for q in args.query]
    req_tags = [t.lower() for t in args.tag]
    req_mood = args.mood.lower() if args.mood else None
    preferred_mood = req_mood
    if not preferred_mood:
        for t in terms:
            if t in MOODS:
                preferred_mood = t
                break
            if t in THAI_MOOD_HINTS:
                preferred_mood = THAI_MOOD_HINTS[t]
                break
    query_has_mood = bool(req_mood) or any(t in MOODS for t in terms)

    matched = []
    for r in records:
        if cats and r["cat"] not in cats:
            continue
        if packs and r.get("pack") not in packs:
            continue
        if args.prefix and not r["id"].startswith(args.prefix):
            continue
        if req_mood and r.get("mood") != req_mood:
            continue
        if req_tags:
            rtags = " ".join(r.get("tags", [])).lower()
            if not all(t in rtags for t in req_tags):
                continue
        if terms:
            hay = f"{r['cat']} {r['id']} {r['th']} {' '.join(r.get('tags', []))}".lower()
            if not all(t in hay for t in terms):
                continue
        matched.append(r)

    # Collapse location mood duplicates unless user asked for a specific mood or --all-moods
    collapsed = []
    if not args.all_moods and not query_has_mood:
        loc_groups = {}
        for r in matched:
            if r["cat"] == "locations" and r.get("layout"):
                lay = r["layout"]
                if lay not in loc_groups:
                    loc_groups[lay] = [r]
                    collapsed.append([r, loc_groups[lay]])
                else:
                    loc_groups[lay].append(r)
            else:
                collapsed.append([r, None])
        if preferred_mood:
            for item in collapsed:
                grp = item[1]
                if grp:
                    for g in grp:
                        if g.get("mood") == preferred_mood:
                            item[0] = g
                            break
        collapsed = [(r, grp) for r, grp in collapsed]
    else:
        collapsed = [(r, None) for r in matched]

    total = len(collapsed)
    shown = collapsed if args.limit <= 0 else collapsed[:args.limit]

    if args.json:
        for r, grp in shown:
            out = dict(r)
            if "plate" in out:
                out["plate_path"] = str(CATALOG_DIR / out["plate"])
            if grp and len(grp) > 1:
                out["matched_moods"] = [g["mood"] for g in grp]
            print(json.dumps(out, ensure_ascii=False))
        return

    if not shown:
        print("No matches.")
        return

    for r, grp in shown:
        note = f"(+{len(grp) - 1} moods)" if grp and len(grp) > 1 else ""
        print(format_row(r, note))

    if total > len(shown):
        print(f"... showing {len(shown)} of {total} matches (use --limit 0 for all)")
    else:
        print(f"({total} match{'es' if total != 1 else ''})")


if __name__ == "__main__":
    main()
