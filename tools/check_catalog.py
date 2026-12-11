"""Verify the shipped index, illustrated plates and local links: python -m tools.check_catalog."""
import importlib
import json
from pathlib import Path
import re
import subprocess

from PIL import Image

from stickman.catalog import CATS, ROOT, _plate_for


def check():
    root = Path(ROOT)
    catalog = root / "catalog"
    index_dir = catalog / "index"
    hub = (catalog / "index.md").read_text(encoding="utf-8")
    jsonl_path = catalog / "assets.jsonl"
    assert jsonl_path.is_file(), "missing catalog/assets.jsonl"
    jsonl_rows = [json.loads(line) for line in jsonl_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    by_cat = {cat: [] for cat in CATS}
    for row in jsonl_rows:
        by_cat[row["cat"]].append(row)

    total = plates = 0
    for cat in CATS:
        reg = importlib.import_module("stickman." + cat).REG
        hub_match = re.search(rf"^\| `{cat}` \| ([\d,]+) \|", hub, re.M)
        assert hub_match and int(hub_match[1].replace(",", "")) == len(reg), f"{cat}: stale hub count"

        cat_file = index_dir / f"{cat}.md"
        assert cat_file.is_file(), f"{cat}: missing {cat_file}"
        cat_txt = cat_file.read_text(encoding="utf-8")

        # Verify full ordered records in assets.jsonl
        jrows = by_cat[cat]
        assert [(r["n"], r["id"]) for r in jrows] == [(n, key) for n, key in enumerate(reg, 1)], f"{cat}: jsonl order"
        assert all(r.get("pack") for r in jrows), f"{cat}: missing pack in jsonl"
        if cat != "sounds":
            assert [r["plate"] for r in jrows] == [_plate_for(cat, i) for i in range(len(reg))], f"{cat}: jsonl plates"

        # Verify per-category Markdown table
        if cat == "locations":
            from stickman import camera_cinema as CAM
            expected_layouts = []
            seen = set()
            for a in reg.values():
                lay = a.params["layout"]
                if lay not in seen:
                    seen.add(lay)
                    expected_layouts.append(lay)
            md_rows = re.findall(r"^\| (\d+) \| `([^`]+)` \| `[^`]+` \| ([^|]+) \| .* \| `([^`]+\.png)` \|$", cat_txt, re.M)
            assert [(n, lay) for n, lay, _, _ in md_rows] == [(str(i), lay) for i, lay in enumerate(expected_layouts, 1)], "locations: layout table"
            for lay in expected_layouts:
                kit = importlib.import_module("stickman.locations").angle_kit(lay)
                assert len(kit) == 4 and kit[0] == "eye" and len(set(kit)) == 4, f"{lay}: must have 4 distinct angles starting with eye ({kit})"
                assert all(ag in CAM.ANGLES for ag in kit), f"{lay}: unknown angle in {kit}"
            assert all(len(r.get("angles", [])) == 4 for r in jrows), "locations: missing 4-angle kit in assets.jsonl"
        elif cat == "sounds":
            md_rows = re.findall(r"^\| (\d+) \| `([^`]+)` \| `[^`]+` \|", cat_txt, re.M)
            assert md_rows == [(str(n), key) for n, key in enumerate(reg, 1)], "sounds: index order"
        else:
            md_rows = re.findall(r"^\| (\d+) \| `([^`]+)` \| `[^`]+` \| .* \| `([^`]+\.png)` \|$", cat_txt, re.M)
            assert md_rows == [(str(n), key, _plate_for(cat, n - 1)) for n, key in enumerate(reg, 1)], f"{cat}: index order/plate"

        total += len(reg)
        if cat == "sounds":
            continue
        wide = cat in ("locations", "effects")
        w, h, cols = (480, 200, 4) if wide else (384, 384, 5)
        per = cols * 5
        names = [f"{cat}_{i//per+1}.png" for i in range(0, len(reg), per)]
        assert sorted(names) == sorted(p.name for p in catalog.glob(f"{cat}_[0-9]*.png")), cat
        for i, name in enumerate(names):
            with Image.open(catalog / name) as im:
                num = min(per, len(reg) - i*per)
                assert im.size == (32 + cols*w, 96 + ((num+cols-1)//cols)*(h+38)), name
                im.verify()
        plates += len(names)
    for page in [root / "README.md", root / "SKILL.md", root / "AGENTS.md", catalog / "index.md",
                 *index_dir.glob("*.md"), *catalog.glob("gallery/*.md"), *root.glob("references/*.md")]:
        for link, attr in re.findall(r'\]\(([^)]+)\)|(?:src|href)="([^"]+)"', page.read_text(encoding="utf-8")):
            target = (link or attr).partition("#")[0]
            if target and "://" not in target:
                assert (page.parent / target).is_file(), f"{page}: missing {target}"
    for name in ("sounds_all_preview.mp3", "atlas_sampler.mp3", "workshop_calls.mp3"):
        fmt = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "a:0",
                                       "-show_entries", "stream=codec_name,sample_rate,channels",
                                       "-of", "csv=p=0", str(catalog / name)], text=True).strip()
        assert fmt == "mp3,48000,2", f"{name}: {fmt}"
    print(f"{total:,} ordered catalog entries, {plates} verified plates, local links and stereo previews OK.")


if __name__ == "__main__":
    check()
