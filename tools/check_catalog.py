"""Verify the shipped index, illustrated plates and local links: python -m tools.check_catalog."""
import importlib
from pathlib import Path
import re
import subprocess

from PIL import Image

from stickman.catalog import CATS, ROOT


def check():
    root = Path(ROOT)
    catalog = root / "catalog"
    index = (catalog / "index.md").read_text(encoding="utf-8")
    total = plates = 0
    for cat in CATS:
        reg = importlib.import_module("stickman." + cat).REG
        match = re.search(rf"^## {cat} \((\d+)\)\n(.*?)(?=^## |\Z)", index, re.M | re.S)
        assert match and int(match[1]) == len(reg), f"{cat}: stale heading"
        rows = re.findall(r"^\| (\d+) \| `([^`]+)`", match[2], re.M)
        assert rows == [(str(n), key) for n, key in enumerate(reg, 1)], f"{cat}: index order"
        total += len(reg)
        if cat == "sounds":
            continue
        wide = cat in ("locations", "effects")
        w, h, cols = (480, 200, 4) if wide else (384, 384, 5)
        per = cols * 5
        names = [f"{cat}_{i//per+1}.png" for i in range(0, len(reg), per)]
        assert sorted(names) == sorted(p.name for p in catalog.glob(f"{cat}_[0-9]*.png")), cat
        assert re.findall(r"!\[[^]]+\]\(([^)]+\.png)\)", match[2]) == names, cat
        for i, name in enumerate(names):
            with Image.open(catalog / name) as im:
                num = min(per, len(reg) - i*per)
                assert im.size == (32 + cols*w, 96 + ((num+cols-1)//cols)*(h+38)), name
                im.verify()
        plates += len(names)
    for page in [root / "README.md", root / "SKILL.md", catalog / "index.md",
                 *catalog.glob("gallery/*.md"), *root.glob("references/*.md")]:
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
