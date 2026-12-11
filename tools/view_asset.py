#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Crop one catalog asset/scene out of a plate so it can actually be LOOKED AT.

The plates are contact sheets (25 props/cells, 20 scenes/cells).  Reading only the
ID or the Thai name is what caused wrong staging in the past; this tool writes a
single-cell PNG (plus its plate row/col) to .cache/view/ and prints the path.

Examples:
    python tools/view_asset.py motorbike
    python tools/view_asset.py soi_alley_night
    python tools/view_asset.py --layout soi_alley --mood horror
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_DIR = ROOT / "catalog"
ASSETS_JSONL = CATALOG_DIR / "assets.jsonl"
OUT_DIR = ROOT / ".cache" / "view"

# catalog.sheet geometry
GEOM = {
    "locations": dict(cell=(480, 200), cols=4, per=20),
    "effects": dict(cell=(480, 200), cols=4, per=20),
}
DEFAULT_GEOM = dict(cell=(384, 384), cols=5, per=25)
PAD, HEADER, FOOTER = 16, 80, 38


def _ensure_utf8():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def load_records():
    if not ASSETS_JSONL.is_file():
        sys.exit(f"Missing {ASSETS_JSONL}; run: python -m stickman.catalog --index")
    rows = []
    with ASSETS_JSONL.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def find(records, target, layout=None, mood=None):
    if layout:
        hits = [r for r in records if r.get("cat") == "locations" and r.get("layout") == layout]
        if mood:
            picks = [r for r in hits if r.get("mood") == mood]
            hits = picks or hits
        return hits[:1]
    hits = [r for r in records if r["id"] == target]
    if not hits and "@" in str(target):
        hits = [r for r in records if r["id"] == str(target).split("@")[0]]
    if not hits and layout:
        hits = [r for r in records if r.get("layout") == layout]
    return hits[:1]


def main(argv=None):
    p = argparse.ArgumentParser(description="Crop a catalog asset/scene cell for visual review.")
    p.add_argument("target", nargs="?", help="Exact asset id (e.g. motorbike) or location id (soi_alley_night)")
    p.add_argument("--layout", help="Location layout name (e.g. soi_alley)")
    p.add_argument("--mood", help="Location mood (day/dusk/night/horror/memory)")
    p.add_argument("--out", help="Output PNG path (default .cache/view/<id>.png)")
    p.add_argument("--info", action="store_true", help="Only print the cell location, do not crop")
    args = p.parse_args(argv)

    if not args.target and not args.layout:
        p.error("give an asset id or --layout")
    _ensure_utf8()
    records = load_records()
    hits = find(records, args.target, args.layout, args.mood)
    if not hits:
        sys.exit(f"Asset not found: {args.target or args.layout}. Try tools/search_catalog.py first.")
    r = hits[0]
    if r.get("cat") == "sounds" or not r.get("plate"):
        sys.exit(f"{r['id']} has no plate (category {r.get('cat')}); use catalog/index/<cat>.md")
    g = GEOM.get(r["cat"], DEFAULT_GEOM)
    cw, ch = g["cell"]
    per, cols = g["per"], g["cols"]
    k = (r["n"] - 1) % per
    row, col = k // cols + 1, k % cols + 1
    plate = CATALOG_DIR / r["plate"]
    box = (PAD + (col - 1) * cw, HEADER + (row - 1) * (ch + FOOTER),
           PAD + col * cw, HEADER + (row - 1) * (ch + FOOTER) + ch + FOOTER)
    print(f"{r['cat']} | {r['id']} | {r['th']}")
    print(f"plate: {plate}  cell row {row} col {col}  box={box}")
    if args.info:
        return
    from PIL import Image
    img = Image.open(plate).crop(box)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = Path(args.out) if args.out else OUT_DIR / f"{r['id']}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    print("view ->", out)
    print("LOOK at this image before deciding size/placement; the cell is the actual art, not the name.")


if __name__ == "__main__":
    main()
