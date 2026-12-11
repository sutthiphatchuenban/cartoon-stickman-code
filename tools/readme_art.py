# -*- coding: utf-8 -*-
"""Build the README art in docs/readme/ from the production code and a rendered example film.

    .venv\\Scripts\\python.exe tools\\readme_art.py <project folder> <final mp4>
e.g. tools\\readme_art.py E:\\films\\krasue_v2 E:\\films\\krasue_v2\\krasue_180s_1080p60.mp4

hero.jpg     a film frame drawn by the engine, titled with the location_label caption effect
frames.jpg   six frames from the finished MP4 (with burned-in Thai subtitles)
demo.webp    a short motion clip from the MP4 (animated WebP)
card_*.jpg   one card per asset category, cut from the catalog plates
"""
import hashlib, os, subprocess, sys
import numpy as np
from PIL import Image

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SKILL)
from stickman.core import text_mask, SKILL_FONT_DIR  # noqa: E402

CAT = os.path.join(SKILL, "catalog")
OUT = os.path.join(SKILL, "docs", "readme")
BG = (17, 24, 28)
GOLD = (233, 192, 124)
INK = (247, 242, 230)
MUTED = (170, 178, 176)

def text(img, s, font, size, x, y, col, align="left"):
    """Draw Thai/Latin text (libass + bundled Prompt) with its left (or right) middle at (x, y)."""
    key = "readme_" + hashlib.sha256(f"{img.size}{s}{font}{size}{y}".encode()).hexdigest()[:16]
    m = text_mask([(s, font, size, 10, y, False, "")], img.width, img.height, key, fontsdir=SKILL_FONT_DIR)
    xs = np.nonzero(m.max(0) > .03)[0]
    if not len(xs):
        return
    m = m[:, xs.min():xs.max() + 1]
    a = Image.fromarray((m * 255).astype(np.uint8))
    img.paste(Image.new("RGB", a.size, col), (int(x - a.width if align == "right" else x), 0), a)

def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *args], check=True)

# ---------------------------------------------------------------- hero (engine render + new caption)
def hero(project):
    os.chdir(project)
    from stickman import engine
    st = engine.load_story(".")
    spec = {s["id"]: s for s in st.SHOTS}
    sid = next(s["id"] for s in st.SHOTS if s.get("loc") == "village_dusk")
    spec[sid]["fx"] = [e for e in spec[sid].get("fx", [])
                       if not (isinstance(e, (list, tuple)) and e and e[0] in ("location_label", "time_label"))]
    spec[sid]["fx"].append(("location_label", 0.0, {
        "text": "Cartoon Stickman Code", "sub": "การ์ตูนไทยที่วาดด้วยโค้ดทั้งเรื่อง", "d": 60}))
    film = engine.Film(st, 1.0)
    t0 = next(s["start"] for s in film.tl["shots"] if s["id"] == sid)
    fr = film.frame(T=t0 + 6.0)[..., ::-1]
    pic = Image.fromarray(np.ascontiguousarray(fr[140:940]))
    pic.resize((1600, 667), Image.Resampling.LANCZOS).save(os.path.join(OUT, "hero.jpg"), quality=92)

# ---------------------------------------------------------------- frames + gif from the finished film
FRAME_TIMES = (6, 54, 84, 120, 133, 150)

def frames(mp4):
    tw, th, gap = 528, 297, 8
    sheet = Image.new("RGB", (tw * 3 + gap * 2, th * 2 + gap), BG)
    tmp = os.path.join(OUT, "_f.png")
    for i, t in enumerate(FRAME_TIMES):
        ffmpeg("-ss", str(t), "-i", mp4, "-frames:v", "1", tmp)
        im = Image.open(tmp).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        sheet.paste(im, ((i % 3) * (tw + gap), (i // 3) * (th + gap)))
    os.remove(tmp)
    sheet.save(os.path.join(OUT, "frames.jpg"), quality=90)

def demo_clip(mp4, start=74.5, dur=7.0):
    """Animated WebP: far smaller than GIF with no banding; GitHub shows it inline."""
    vf = "fps=24,crop=1920:800:0:140,scale=960:-1:flags=lanczos"
    ffmpeg("-ss", str(start), "-t", str(dur), "-i", mp4, "-vf", vf, "-c:v", "libwebp_anim",
           "-quality", "72", "-compression_level", "6", "-loop", "0", "-an", os.path.join(OUT, "demo.webp"))

# ---------------------------------------------------------------- category cards
CW, CH, STRIP = 800, 440, 290
CARDS = [  # (category, item numbers from catalog/index/<cat>.md (1-based), EN, TH)
    ("characters", (717, 301, 1114), "Characters", "ตัวละคร ทีมฮีโร่ และนักเล่าเรื่อง"),
    ("acting", (68, 724, 1086), "Acting & expressions", "ท่าทาง สีหน้า และจังหวะเข้าฉาก"),
    ("creatures", (63, 782, 1073), "Creatures & animals", "สัตว์ ผี และสิ่งมีชีวิตในโลกนิทาน"),
    ("props", (81, 778, 1127), "Story props", "ของใช้ เครื่องมือ และเบาะแส"),
    ("scenery", (6, 794, 1110), "Scenery & set pieces", "ชิ้นฉากและสิ่งปลูกสร้าง"),
    ("locations", ("village_day", "soi_alley_night", "mapped_delta_seed_exchange_day", "mapped_craft_silk_dryers_dusk"),
         "Locations", "{layouts} สถานที่ × {moods} บรรยากาศแสง"),
    ("effects", (8, 705, 922, 1184), "Visual effects", "ปรากฏการณ์ แสง และเอฟเฟกต์เล่าเรื่อง"),
]
WIDE = {"locations", "effects"}  # 4 x 5 cells of 480 x 200; others are 5 x 5 cells of 384 x 384


def _live_count(cat):
    import importlib
    return len(importlib.import_module("stickman." + cat).REG)

def _cell(cat, n):
    per = 20 if cat in WIDE else 25
    im = Image.open(os.path.join(CAT, f"{cat}_{(n - 1) // per + 1}.png")).convert("RGB")
    i = (n - 1) % per
    if cat not in WIDE:
        x, y = 16 + (i % 5) * 384, 80 + (i // 5) * 422
        return im.crop((x + 2, y + 2, x + 382, y + 382))
    x, y = 16 + (i % 4) * 480, 80 + (i // 4) * 238
    return im.crop((x + 2, y + 2, x + 478, y + 198))

def _card_base(title, sub, count):
    card = Image.new("RGB", (CW, CH), BG)
    y = STRIP + 52
    text(card, title, "Prompt SemiBold", 40, 32, y, INK)
    text(card, sub, "Prompt Regular", 25, 32, y + 52, MUTED)
    text(card, f"{count}", "Prompt SemiBold", 54, CW - 32, y + 4, GOLD, "right")
    text(card, "ASSETS", "Prompt Medium", 17, CW - 34, y + 50, MUTED, "right")
    card.paste(Image.new("RGB", (64, 3), GOLD), (32, STRIP + 14))
    return card

def card(name, cells, title, sub, count=None):
    count = _live_count(name) if count is None else count
    if name == "locations":
        from stickman.locations import REG
        numbers = {key: i for i, key in enumerate(REG, 1)}
        cells = [numbers[key] for key in cells]
        sub = sub.format(layouts=len({a.params['layout'] for a in REG.values()}),
                         moods=len({a.params['mood'] for a in REG.values()}))
    c = _card_base(title, sub, count)
    if len(cells) == 3:
        w = CW // 3
        for k, i in enumerate(cells):
            im = _cell(name, i).resize((STRIP, STRIP), Image.Resampling.LANCZOS)
            off = (STRIP - w) // 2
            c.paste(im.crop((off, 0, off + w + (CW - 3 * w if k == 2 else 0), STRIP)), (k * w, 0))
    else:
        w, h = CW // 2, STRIP // 2
        for k, i in enumerate(cells):
            im = _cell(name, i).resize((w, int(w * 196 / 476)), Image.Resampling.LANCZOS)
            top = (im.height - h) // 2
            c.paste(im.crop((0, top, w, top + h)), ((k % 2) * w, (k // 2) * h))
    c.save(os.path.join(OUT, f"card_{name}.jpg"), quality=90)

def sound_card(count=None):
    count = _live_count("sounds") if count is None else count
    c = _card_base("Sounds & music", "บรรยากาศ ดนตรี และเสียงประกอบสังเคราะห์", count)
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", os.path.join(CAT, "sounds_all_preview.mp3"),
                          "-ac", "1", "-ar", "4000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    s = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    bars = 72; seg = len(s) // bars
    env = np.array([np.sqrt(np.mean(s[i * seg:(i + 1) * seg] ** 2)) for i in range(bars)])
    env = np.clip(np.sqrt(env / (env.max() + 1e-6)), .08, 1)
    arr = np.zeros((STRIP, CW, 3), np.uint8); arr[:] = (22, 33, 38)
    arr[STRIP // 2, 40:CW - 40] = (52, 66, 70)
    bw = (CW - 80) / bars
    for i, e in enumerate(env):
        h = max(2, int(e * STRIP * .34))
        x0 = int(40 + i * bw + bw * .22); x1 = int(40 + (i + 1) * bw - bw * .22)
        col = np.array(GOLD) * (.45 + .55 * e)
        arr[STRIP // 2 - h:STRIP // 2 + h, x0:x1] = col.astype(np.uint8)
    c.paste(Image.fromarray(arr), (0, 0))
    c.save(os.path.join(OUT, "card_sounds.jpg"), quality=90)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1:] == ["--cards"]:
        for args in CARDS:
            card(*args)
        sound_card()
        print("README cards ->", OUT)
        sys.exit(0)
    if len(sys.argv) != 3:
        sys.exit(__doc__ + "\nOr regenerate category cards only:\n    .venv\\Scripts\\python.exe tools\\readme_art.py --cards\n")
    project, mp4 = map(os.path.abspath, sys.argv[1:])
    for args in CARDS:
        card(*args)
    sound_card()
    frames(mp4)
    demo_clip(mp4)
    hero(project)
    print("README art ->", OUT)
