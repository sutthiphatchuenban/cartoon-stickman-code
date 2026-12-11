#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Annotated staging sheets: LOOK at spots, obstacles and prop boxes before staging.

Two modes:
  Location blocking sheet (4 real angles + named spots + baked hazards):
      python tools/staging_review.py --layout soi_alley --mood night
  Project shot review (real frames with actor/thing/obstacle boxes + issues):
      python tools/staging_review.py --project path/to/project [--shots S01,S05] [--at 0.5]

Outputs go to .cache/staging/ (location sheets) or <project>/build/staging/ (shots).
Everything is labeled so a wrong overlap is visible instead of guessed from IDs.
"""
import argparse
import math
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from PIL import Image, ImageDraw, ImageFont

from stickman import engine, locations as LOC, staging as STG
from stickman.core import W, H, FW, FH, BAR

OUT_LOC = ROOT / ".cache" / "staging"
COL_ACTOR = (90, 255, 140)
COL_HEAD = (90, 220, 255)
COL_THING = (255, 90, 220)
COL_OBS = (255, 190, 60)
COL_SPOT = (255, 255, 255)
COL_ERR = (255, 80, 80)
COL_WARN = (255, 200, 80)


def _font(size):
    for f in (r"C:\Windows\Fonts\tahoma.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def _proj(cam):
    """World point -> picture pixel, matching SpecShot.cam_tf."""
    cx, cy, z = cam[0], cam[1], cam[2]
    rot = cam[3] if len(cam) > 3 else 0.0
    ca, sa = math.cos(rot), math.sin(rot)

    def f(x, y):
        X, Y = (x - cx) * z, (y - cy) * z
        return 960 + ca * X - sa * Y, 400 + sa * X + ca * Y
    return f


def _poly(draw, pts, colour, width=2):
    draw.line(list(pts) + [pts[0]], fill=colour, width=width)


def _box_pts(draw, box, proj, colour, label, bar=0, scale=1.0, font=None, labels=True):
    def scr(pt):
        return pt[0] * scale, pt[1] * scale + bar
    pts = [scr(proj(box["x0"], box["y0"])), scr(proj(box["x1"], box["y0"])),
           scr(proj(box["x1"], box["y1"])), scr(proj(box["x0"], box["y1"]))]
    _poly(draw, pts, colour)
    if labels and font:
        x, y = min(p[0] for p in pts), min(p[1] for p in pts)
        draw.text((x + 2, max(0, y - 13 * scale)), label, fill=colour, font=font)


def _spot(draw, x, y, h, proj, colour, label, bar=0, scale=1.0, font=None):
    px, py = proj(x, y)
    dist = math.hypot(*(a - b for a, b in zip(proj(x, y - h), (px, py))))
    draw.line([(px * scale, py * scale + bar), (px * scale, (py - dist) * scale + bar)],
              fill=colour, width=1)
    draw.ellipse([px * scale - 4, py * scale + bar - 4, px * scale + 4, py * scale + bar + 4],
                 outline=colour, width=2)
    if font:
        draw.text((px * scale + 5, py * scale + bar - 14), label, fill=colour, font=font)


def location_sheet(layout, mood, out=None):
    lid = f"{layout}_{mood}"
    if not LOC.exists(lid):
        sys.exit(f"unknown location {lid}; try: py tools/search_catalog.py --cat loc {layout} {mood}")
    loc = LOC.get(lid)
    angles = list(loc.angle_kit or ("eye", "reverse", "side_track", "top_down"))
    cw, ch = 960, 400
    pad, header = 12, 34
    cols, rows = 2, math.ceil(len(angles) / 2)
    sheet = Image.new("RGB", (cw * cols + pad * 3, header + (ch + pad) * rows + pad + 34), (14, 15, 18))
    d = ImageDraw.Draw(sheet)
    fnt, big = _font(14), _font(20)
    d.text((pad, 6), f"{layout}_{mood}  spots= white  baked-hazards= orange  (4 real angles)",
           fill=(235, 235, 225), font=big)
    for i, angle in enumerate(angles):
        x0 = pad + (i % 2) * (cw + pad)
        y0 = header + (i // 2) * (ch + pad)
        surf = _thumb(loc, angle, cw, ch)
        im = Image.frombuffer("RGB", (cw, ch), surf.get_data(), "raw", "BGRX", surf.get_stride(), 1)
        d.text((x0 + 6, y0 + 4), f"#{angle}", fill=(255, 220, 130), font=big)
        tile = Image.new("RGB", (cw, ch)); tile.paste(im)
        td = ImageDraw.Draw(tile)
        n = 0
        for o in loc.ensure_obstacles(angle):
            if STG.is_baked_hazard(o["label"]):
                _box_pts(td, o, lambda x, y: (x / 2, y / 2), COL_OBS, f"{o['label']}", font=fnt)
                n += 1
        seen_marks = set()
        for name, sp in loc.spots.items():
            if not isinstance(sp, (tuple, list)) or len(sp) < 2:
                continue
            pref = next((p for p in STG.VIEW_PREFIXES if name.startswith(p + "_")), "")
            if pref:
                if pref != angle or pref not in (loc.angle_kit or ()):
                    continue
            elif angle != "eye":
                continue
            mark = (round(sp[0]), round(sp[1]))
            if mark in seen_marks:      # mapped packs repeat eye_* and base names
                continue
            seen_marks.add(mark)
            h = sp[2] if len(sp) >= 3 else loc.height_at(sp[1])
            _spot(td, sp[0], sp[1], h, lambda x, y: (x / 2, y / 2), COL_SPOT, name, font=fnt)
        sheet.paste(tile, (x0, y0))
        d.text((x0 + 6, y0 + ch - 18), f"{angle}: {n} baked hazard(s)", fill=COL_OBS, font=fnt)
    out = Path(out) if out else OUT_LOC / f"{layout}_{mood}.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out, quality=90)
    print("staging sheet ->", out)
    print("LOOK at it: clear spot circles/boxes, then choose spot= or move the prop.")
    return out


def _thumb(loc, angle, w, h):
    import cairo
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
    loc.thumb(cairo.Context(surf), w, h, ss=.5, angle=angle)
    surf.flush()
    return surf


def project_sheet(project, shots=None, at=(.2, .5, .8), scale=.5):
    story = engine.load_story(project)
    tl = engine.provisional_timeline(story)
    film = engine.Film(story, scale=scale, timeline=tl)
    sel = set(shots) if shots else None
    outdir = Path(project) / "build" / "staging"
    outdir.mkdir(parents=True, exist_ok=True)
    fnt, big = _font(14), _font(18)
    print("staging review (provisional timeline; final TTS can shift times slightly)")
    for info in tl["shots"]:
        if sel and info["id"] not in sel:
            continue
        sh = film.get(info)
        dur = info["end"] - info["start"]
        ts = [info["start"] + dur * u for u in at]
        issues = sh.staging_issues()
        cells = []
        for T in ts:
            tl_t = T - info["start"]
            pic = Image.fromarray(film.frame(T=T)[..., ::-1])
            dr = ImageDraw.Draw(pic)
            bar = int(BAR * scale)
            cam = sh.cam(tl_t)
            proj = _proj(cam)
            A, Th = sh._staged(tl_t)
            for o in (sh.loc.ensure_obstacles(sh.angle) if sh.loc else []):
                if STG.is_baked_hazard(o["label"]):
                    _box_pts(dr, o, proj, COL_OBS, o["label"], bar=bar, scale=scale, font=fnt)
            for a in A:
                _box_pts(dr, a["body"], proj, COL_ACTOR, f"actor #{a['i']}", bar=bar, scale=scale, font=fnt)
                _box_pts(dr, a["head"], proj, COL_HEAD, "", bar=bar, scale=scale, font=fnt, labels=False)
            for th in Th:
                _box_pts(dr, th["box"], proj, COL_THING, f"{th['th']['id']} z={th['z']:.0f}",
                         bar=bar, scale=scale, font=fnt)
            my = [i for i in issues if abs(i["time"] - tl_t) < .35]
            cw = int(FW * scale)
            tile = Image.new("RGB", (cw, int(FH * scale) + 46), (12, 13, 15))
            tile.paste(pic, (0, 0))
            td = ImageDraw.Draw(tile)
            td.text((4, int(FH * scale) + 2), f"{info['id']}  t={tl_t:.2f}s", fill=(255, 220, 120), font=big)
            for j, ev in enumerate(my[:2]):
                td.text((4, int(FH * scale) + 22 + j * 13), f"{ev['code']}: {ev['msg'][:120]}",
                        fill=COL_ERR if ev["level"] == "ERROR" else COL_WARN, font=fnt)
            p = outdir / f"{info['id']}_{tl_t:05.2f}.jpg"
            pic.save(p, quality=88)
            cells.append(tile)
        if cells:
            sw = sum(c.width for c in cells) + 8 * (len(cells) - 1)
            sh_h = max(c.height for c in cells)
            sheet = Image.new("RGB", (sw, sh_h + 26), (14, 15, 18))
            x = 0
            for c in cells:
                sheet.paste(c, (x, 26)); x += c.width + 8
            d = ImageDraw.Draw(sheet)
            errs = sum(1 for i in issues if i["level"] == "ERROR")
            d.text((6, 4), f"{info['id']}  {info['start']:.2f}-{info['end']:.2f}s  "
                           f"{errs} ERR / {len(issues) - errs} WARN", fill=(255, 220, 120), font=big)
            p = outdir / f"{info['id']}_sheet.jpg"
            sheet.save(p, quality=90)
            print("  ", p, f"({errs} errors, {len(issues) - errs} warnings)")
            for i in issues:
                print(f"     {i['level']:5s} {i['code']}: {i['msg']}")
    print("shot frames ->", outdir)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Annotated staging sheets for a location or a project.")
    ap.add_argument("--layout", help="Location layout, e.g. soi_alley")
    ap.add_argument("--mood", default="day", help="Location mood (default day)")
    ap.add_argument("--project", help="Project folder (has story.py)")
    ap.add_argument("--shots", help="Comma-separated shot ids for --project")
    ap.add_argument("--at", default="0.2,0.5,0.8", help="Fractions of each shot (default 0.2,0.5,0.8)")
    ap.add_argument("--scale", type=float, default=.5, help="Render scale for --project (default .5)")
    ap.add_argument("--out", help="Output PNG for --layout")
    a = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass
    if a.project:
        project_sheet(a.project, [s.strip() for s in a.shots.split(",")] if a.shots else None,
                      tuple(float(x) for x in a.at.split(",")), a.scale)
    elif a.layout:
        location_sheet(a.layout, a.mood, a.out)
    else:
        ap.error("give --layout LAYOUT [--mood M] or --project DIR")


if __name__ == "__main__":
    main()
