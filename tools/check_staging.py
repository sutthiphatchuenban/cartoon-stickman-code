#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit staging safety: named actor spots vs vehicles baked into set layers.

    python tools/check_staging.py --layout soi_alley --mood night
    python tools/check_staging.py --all --mood night --angles eye,reverse
    python tools/check_staging.py --project path/to/project

A spot is unsafe when an actor standing there would intersect a baked vehicle
(motorbike/bicycle/car/truck) at that angle.  Fix by moving the prop, removing it
from the set (stage it as a checked `thing`), or moving the spot.

With --project, also runs the engine's shot staging report (overlaps, scale,
mounts, clutter, actor collisions).
"""
import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from stickman import locations as LOC, staging as STG


def angle_spot_names(loc, angle):
    kit = tuple(loc.angle_kit or ("eye",))
    out = {}
    for name, sp in loc.spots.items():
        if not isinstance(sp, (tuple, list)) or len(sp) < 2:
            continue
        pref = next((p for p in STG.VIEW_PREFIXES if name.startswith(p + "_")), "")
        if pref:
            if pref != angle or pref not in kit:
                continue
        elif angle != "eye":
            continue
        out[name] = sp
    return out


def audit_location(lid, angles):
    loc = LOC.get(lid)
    issues = []
    for angle in angles:
        obs = [o for o in loc.ensure_obstacles(angle) if STG.is_baked_hazard(o["label"])]
        for name, sp in angle_spot_names(loc, angle).items():
            x, y = sp[0], sp[1]
            h = sp[2] if len(sp) >= 3 else loc.height_at(y)
            body, head = STG.actor_boxes(x, y, h)
            for o in obs:
                _, rb, _, ix, _ = STG.overlap(body, o)
                _, rh, _, _, _ = STG.overlap(head, o)
                if rb > .12 or rh > .03:
                    issues.append(
                        f"{lid} #{angle} spot '{name}': baked {o['label']} intersects "
                        f"body {rb*100:.0f}% / head {rh*100:.0f}% "
                        f"(prop x {o['x0']:.0f}..{o['x1']:.0f}, y {o['y0']:.0f}..{o['y1']:.0f})")
    LOC.release()
    return issues


def discover(layouts_mode, mood):
    if layouts_mode and layouts_mode != "all":
        names = [x.strip() for x in layouts_mode.split(",") if x.strip()]
        return [f"{n}_{mood}" for n in names]
    out = []
    for lid, a in LOC.REG.items():
        p = a.params or {}
        if "layout" not in p or p.get("mood") != mood:
            continue
        if layouts_mode == "all" or a.params.get("layout") in LOC.LAYOUTS:
            # default = built-in LAYOUTS table (classic + thai_life + mapped + exp)
            if a.tags and ("mapped" in a.tags or "exp" in " ".join(a.tags)):
                if layouts_mode != "all":
                    continue
            out.append(lid)
    return sorted(set(out))


def project_audit(project):
    from stickman import engine
    story = engine.load_story(project)
    errs, warns = engine.check_story(story)
    print("story check:", "OK" if not errs else f"{len(errs)} errors")
    for w in warns:
        print(" WARN ", w)
    for e in errs:
        print(" ERROR", e)
    issues = engine.staging_report(story)
    st_errs = engine.print_staging(issues)
    return errs + [i["msg"] for i in st_errs]


def main(argv=None):
    ap = argparse.ArgumentParser(description="Audit baked set hazards against actor spots.")
    ap.add_argument("--layout", help="Comma-separated layout names (default: all built-in layouts)")
    ap.add_argument("--all", action="store_true", help="Include mapped_*/exp_* layouts too")
    ap.add_argument("--mood", default="day", help="Mood(s), comma-separated (default day)")
    ap.add_argument("--angles", default="eye", help="Angles, comma-separated (default eye; use all for a full kit)")
    ap.add_argument("--project", help="Also audit a project's shots")
    a = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass

    bad = []
    if a.project:
        bad += project_audit(a.project)
    # --project on its own means "audit the film", not "audit all 177 layouts too".
    if a.project and not a.layout and not a.all:
        print("\nstaging audit:", "ALL PASS" if not bad else f"{len(bad)} issue(s)")
        return not bad
    for mood in [m.strip() for m in a.mood.split(",") if m.strip()]:
        lids = discover("all" if a.all else (a.layout or None), mood)
        mode = a.angles or "eye"
        print(f"\n== baked-hazard audit: {len(lids)} location(s), mood {mood} ==")
        for lid in lids:
            try:
                loc = LOC.get(lid)
                angles = list(loc.angle_kit or ("eye",)) if mode == "all" else [x.strip() for x in mode.split(",")]
                found = audit_location(lid, angles)
            except Exception as e:
                print(f" SKIP {lid}: {e}")
                continue
            for f in found:
                print(" FAIL ", f)
            bad += found
            if not found:
                print(" ok  ", lid)
    print("\nstaging audit:", "ALL PASS" if not bad else f"{len(bad)} issue(s)")
    return not bad


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
