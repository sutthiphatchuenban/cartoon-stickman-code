#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rebuild the standalone study/comparison images in catalog/ from CURRENT plates.

The catalog build regenerates the 633 plates, face study, location scout, samplers,
workshop preview and MP3s, but these editorial study boards were one-off art:

    illustrated_selection.jpg
    props_scenery_comparison.jpg
    tamarind_banana_study.jpg
    scenery_audit_comparison.jpg
    wardrobe_comparison.jpg

This tool recreates them from the freshly rendered plates (cells cropped from
catalog/<cat>_<n>.png), so every panel matches the current library.  Run after:

    .venv\\Scripts\\python.exe -m stickman.catalog
    .venv\\Scripts\\python.exe tools\\catalog_studies.py
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAT = ROOT / "catalog"
ASSETS = CAT / "assets.jsonl"
BG = (17, 24, 30)
GOLD = (233, 192, 124)
INK = (243, 240, 230)
MUTED = (165, 176, 176)

from PIL import Image, ImageDraw, ImageFont


def _font(size):
    for f in (r"C:\Windows\Fonts\tahoma.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def _records():
    if not ASSETS.is_file():
        sys.exit(f"missing {ASSETS}; run: python -m stickman.catalog")
    return {r["id"]: r for r in (json.loads(x) for x in ASSETS.read_text(encoding="utf-8").splitlines() if x.strip())}


def _cell(rec, box_w, box_h):
    """Crop the painted area of one catalog cell (no caption footer), contained in a tile."""
    if rec["cat"] == "sounds" or not rec.get("plate"):
        raise KeyError(f"{rec['id']} has no plate")
    per = 20 if rec["cat"] in ("locations", "effects") else 25
    cols = 4 if rec["cat"] in ("locations", "effects") else 5
    cw, ch = (480, 200) if rec["cat"] in ("locations", "effects") else (384, 384)
    pad, header, footer = 16, 80, 38
    k = (rec["n"] - 1) % per
    x0 = pad + (k % cols) * cw
    y0 = header + (k // cols) * (ch + footer)
    im = Image.open(CAT / rec["plate"]).convert("RGB").crop((x0 + 2, y0 + 2, x0 + cw - 2, y0 + ch - 2))
    im.thumbnail((box_w, box_h), Image.Resampling.LANCZOS)
    return im


def _tile(rec, w, h, art_h=None):
    tile = Image.new("RGB", (w, h), BG)
    im = _cell(rec, w - 16, (art_h or h - 52) - 10)
    tile.paste(im, ((w - im.width) // 2, 8 + ((art_h or h - 52) - 10 - im.height) // 2))
    d = ImageDraw.Draw(tile)
    d.text((10, h - 36), rec["id"], fill=INK, font=_font(18))
    d.text((10, h - 18), rec["cat"], fill=MUTED, font=_font(13))
    return tile


def grid(path, title, subtitle, ids, cols, tile, art_h=None, header=84):
    recs = _records()
    missing = [i for i in ids if i not in recs]
    if missing:
        sys.exit(f"{path.name}: missing ids {missing}")
    rows = (len(ids) + cols - 1) // cols
    tw, th = tile
    canvas = Image.new("RGB", (cols * tw + 24, header + rows * (th + 16) + 20), BG)
    d = ImageDraw.Draw(canvas)
    d.text((24, 18), title, fill=GOLD, font=_font(30))
    d.text((24, 54), subtitle, fill=MUTED, font=_font(17))
    for i, aid in enumerate(ids):
        x = 24 + (i % cols) * tw
        y = header + (i // cols) * (th + 16)
        canvas.paste(_tile(recs[aid], tw, th, art_h), (x, y))
    canvas.save(CAT / path, quality=93)
    print("wrote", CAT / path)


def main():
    recs = _records()
    grid("illustrated_selection.jpg",
         "ILLUSTRATED SELECTION  /  CURRENT CATALOG ART",
         "Characters · acting · creatures · props · scenery · effects · locations — every panel cut from a fresh plate",
         ["kid_girl_pigtails", "teen_boy_spiky", "woman_mother_bun", "man_police",
          "terrified", "ghost_white_lady", "oil_lamp", "motorbike",
          "banana_plant", "tree_banyan", "rain_heavy", "village_day"],
         cols=3, tile=(470, 330), art_h=260)

    grid("props_scenery_comparison.jpg",
         "PROPS & SCENERY  /  MATERIAL STUDY (CURRENT ART)",
         "Compare construction and material treatment at catalog size",
         ["oil_lamp", "motorbike", "water_jar", "banana_plant", "tree_banyan", "house_stilt"],
         cols=3, tile=(470, 330), art_h=260)

    grid("scenery_audit_comparison.jpg",
         "SCENERY  /  SIXTEEN CURRENT STUDIES",
         "Silhouettes, canopy structure, ground contact and material planes",
         ["banana_plant", "tree_banyan", "tree_tamarind", "tree_mango",
          "tree_rain", "tree_dark", "tree_willow", "tree_round",
          "bush", "grass_tall", "rice_plants", "water_hyacinth",
          "house_stilt", "house_stilt_dark", "sala", "hut_field"],
         cols=4, tile=(330, 250), art_h=192)

    grid("wardrobe_comparison.jpg",
         "WARDROBE  /  SIX CURRENT CAST IDS",
         "Same daylight background and full-body framing; judge silhouette, cloth layers and tools",
         ["kid_girl_pigtails", "teen_boy_spiky", "woman_mother_bun",
          "man_police", "elder_grandma_bun", "man_monk"],
         cols=3, tile=(390, 470), art_h=400)

    # two large silhouette panels at the same scale
    a, b = recs.get("tree_tamarind"), recs.get("banana_plant")
    if a and b:
        w, h, art_h = 620, 560, 460
        canvas = Image.new("RGB", (w * 2 + 36, h + 80), BG)
        d = ImageDraw.Draw(canvas)
        d.text((24, 18), "TAMARIND & BANANA  /  SAME-SCALE SILHOUETTE STUDY", fill=GOLD, font=_font(26))
        for i, r in enumerate((a, b)):
            canvas.paste(_tile(r, w, h, art_h), (24 + i * (w + 12), 66))
        canvas.save(CAT / "tamarind_banana_study.jpg", quality=93)
        print("wrote", CAT / "tamarind_banana_study.jpg")


if __name__ == "__main__":
    main()
