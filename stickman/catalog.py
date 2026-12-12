# -*- coding: utf-8 -*-
"""Build the visual catalog: contact sheets (PNG) + catalog/index.md for every category.

    py -m stickman.catalog                 # everything
    py -m stickman.catalog characters props  # only some categories
    py -m stickman.catalog --gallery       # only rewrite catalog/gallery/*.md from existing sheets
Sheets: catalog/<category>_<n>.png  (25 assets per sheet, ID printed under each cell)
"""
import os, sys, math, json, re, importlib
import cairo
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from .core import *

ROOT = os.path.abspath(os.path.join(PKG, ".."))
OUT = os.path.join(ROOT, "catalog")
INDEX_DIR = os.path.join(OUT, "index")
ASSETS_JSONL = os.path.join(OUT, "assets.jsonl")
CATS = ["characters", "acting", "creatures", "props", "scenery", "locations", "effects", "sounds"]


def _per_plate(cat):
    return 20 if cat in ("locations", "effects") else 25


def _plate_for(cat, idx):
    if cat == "sounds":
        return None
    return f"{cat}_{idx // _per_plate(cat) + 1}.png"

def _font(size):
    for f in (r"C:\Windows\Fonts\tahoma.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()

def _bg(c, w, h, night=False, ground=True):
    vgrad(c, (0, 0, w, h), [(0,(37,58,66) if night else (100,132,133)),
          (.68,(84,100,104) if night else (203,209,193)),(1,(49,65,72) if night else (161,159,141))])
    glow(c,w*.24,h*.24,w*.79,(249,222,173),.13 if night else .34)
    if not ground:
        return
    c.save(); c.translate(w*.51,h*.89); c.scale(w*.32,h*.036)
    g=cairo.RadialGradient(0,0,0,0,0,1)
    g.add_color_stop_rgba(0,.055,.077,.08,.33); g.add_color_stop_rgba(1,.055,.077,.08,0)
    c.set_source(g); c.arc(0,0,1,0,TAU); c.fill(); c.restore()

def sheet(cat, items, draw_cell, cell=(384, 384), cols=5, per=25, night=False):
    os.makedirs(OUT, exist_ok=True)
    fnt = _font(18); small = _font(15); display = _font(32)
    files = []
    for si in range(0, len(items), per):
        chunk = items[si:si + per]
        rows = math.ceil(len(chunk) / cols)
        cw, ch = cell
        pad, header, footer = 16, 80, 38
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, cw * cols+2*pad, header+(ch+footer)*rows+pad)
        c = cairo.Context(surf)
        src(c, (24, 35, 40)); c.paint()
        for i, it in enumerate(chunk):
            x0, y0 = pad+(i % cols)*cw, header+(i // cols)*(ch+footer)
            c.save(); c.rectangle(x0 + 2, y0 + 2, cw - 4, ch - 4); c.clip(); c.translate(x0, y0)
            try:
                draw_cell(c, it, cw, ch)
            except Exception as e:
                raise RuntimeError(f"Could not draw {cat}/{it.id}") from e
            c.restore()
        arr = surf_np(surf)[..., :3][..., ::-1].copy()
        im = Image.fromarray(arr); d = ImageDraw.Draw(im)
        gold = (233,192,124)
        d.text((pad+2,9),"STICKMAN   /   ASSET STUDIES",font=small,fill=gold)
        d.text((pad,28),cat.capitalize(),font=display,fill=(247,241,223))
        d.text((im.width-pad,42),f"PLATE  {si//per+1:02d}  /  {math.ceil(len(items)/per):02d}",
               anchor="ra",font=fnt,fill=gold)
        for i, it in enumerate(chunk):
            x0, y0 = pad+(i % cols)*cw, header+(i // cols)*(ch+footer)
            d.text((x0+5,y0+ch+5),f"{si+i+1:03d}",fill=gold,font=small)
            font=fnt
            if d.textlength(it.id,font=font)>cw-53:
                font=_font(max(8,int(18*(cw-53)/d.textlength(it.id,font=font))))
            d.text((x0+45,y0+ch+3),it.id,fill=(235,235,225),font=font)
        fn = os.path.join(OUT, f"{cat}_{si // per + 1}.png")
        im.save(fn, compress_level=4); files.append(fn)
    return files

# ----------------------------------------------------------------- per category cell painters
def cell_character(c, a, w, h):
    _bg(c, w, h)
    from . import characters as ch
    a.draw(c, w / 2, h * .9, h * .8, t=1.3, look=Look(t=1.3))

def cell_acting(c, a, w, h):
    _bg(c, w, h)
    from . import characters as ch, acting
    spec = a.params.get("demo", "teen_boy_spiky")
    acting.draw(c, spec, a.id, w / 2, h * .9, h * .78, t=1.3)

def cell_generic(c, a, w, h, night=False):
    sky="sky" in a.tags
    _bg(c, w, h, night or (sky and ("night" in a.tags or "storm" in a.tags)),ground=not sky)
    hh = min(h * .78, w * .86 / max(a.aspect, .2))
    a.draw(c, w / 2, h * .9, hh, t=.04 if a.id=="lightning_bolt" else 1.3)

_MOUNTED = set(("flashlight bulb_hanging fluorescent lantern_paper curtain wall_clock calendar photo_frame "
                "window_wood window_bars sacred_thread sarong_hanging chain_hanging amulet garland "
                "key_old lottery_ticket talisman_paper blackboard bloody_handprint").split())

def cell_prop(c, a, w, h):
    # Catalog only: register the solid drawing, not the glow radius or nominal height.
    probe=cairo.ImageSurface(cairo.FORMAT_ARGB32,640,400)
    a.draw(cairo.Context(probe),320,286,128,t=1.3)
    ys,xs=np.nonzero(surf_np(probe)[...,3]>112)
    l,r=(xs.min()-320)/128,(xs.max()+1-320)/128
    top,bottom=(ys.min()-286)/128,(ys.max()+1-286)/128
    hh=min(.84*w/(r-l),.78*h/(bottom-top))
    mounted=a.id in _MOUNTED
    _bg(c,w,h,ground=not mounted)
    anchor=h*.5-(top+bottom)*hh*.5 if mounted else h*.89-bottom*hh
    a.draw(c,w*.5-(l+r)*hh*.5,anchor,hh,t=1.3)

def location_scout(items, files):
    layouts = [(i,a) for i,a in enumerate(items) if a.params["mood"]=="day"]
    im = Image.new("RGB",(1440,182*math.ceil(len(layouts)/4)),(24,37,38))
    d = ImageDraw.Draw(im); fnt = _font(17)
    atlas=[entry for entry in layouts if entry[1].id.startswith("atlas_")]
    boards=[Image.new("RGB",(1400,900),(27,38,44)) for _ in range(math.ceil(len(atlas)/30))]
    slots={a.id:i for i,(_,a) in enumerate(atlas)}
    for slot,(i,a) in enumerate(layouts):
        x=18+(i%4)*480; y=82+(i%20//4)*238
        with Image.open(files[i//20]) as sheet_image:
            tile=sheet_image.crop((x,y,x+476,y+196)).resize((360,150),Image.Resampling.LANCZOS)
        xx,yy=slot%4*360,slot//4*182
        im.paste(tile,(xx,yy));d.text((xx+6,yy+154),a.params["layout"],font=fnt,fill=(237,201,153))
        if a.id in slots:
            n=slots[a.id];board=boards[n//30];xx=n%5*280;yy=(n%30//5)*150
            board.paste(tile.resize((280,117),Image.Resampling.LANCZOS),(xx,yy))
            ImageDraw.Draw(board).text((xx+4,yy+121),a.th.split(" (")[0],font=_font(14),fill=(245,223,178))
    im.save(os.path.join(OUT,"location_scout.jpg"),quality=94)
    for n,board in enumerate(boards,1):board.save(os.path.join(OUT,f"atlas_destinations_{n}.jpg"),quality=94)

GALLERY = [  # (category, English title, Thai title, cover image)
    ("characters", "Characters", "ตัวละคร", "characters_1.png"),
    ("acting", "Acting and expressions", "ท่าทางและสีหน้า", "acting_1.png"),
    ("creatures", "Creatures and animals", "สิ่งมีชีวิตและสัตว์", "creatures_1.png"),
    ("props", "Story props", "ของประกอบเรื่อง", "props_1.png"),
    ("scenery", "Scenery and set pieces", "ต้นไม้ ฉาก และองค์ประกอบ", "scenery_1.png"),
    ("locations", "Locations and lighting moods", "สถานที่และบรรยากาศแสง", "location_scout.jpg"),
    ("effects", "Animated visual effects", "เอฟเฟกต์ภาพเคลื่อนไหว", "effects_1.png"),
    ("sounds", "Procedural sounds and music", "เสียงประกอบและดนตรี", None),
]

ATLAS_PREFIX=("ensemble_", "vignette_", "fauna_", "object_", "setpiece_", "atlas_", "visual_", "audio_")

def atlas_gallery():
    """Make a short route into the expansion without forcing artists through hundreds of plates."""
    import subprocess
    w,band=274,204
    board=Image.new("RGB",(w*6,7*band),(27,38,44))
    d=ImageDraw.Draw(board)
    page=["# Story Atlas · ชุดขยายใหม่", "",
          "[← กลับแกลเลอรี](README.md) · [ตาราง ID ทั้งหมด](../index.md)", "",
          "![ตัวอย่าง 42 รายการจากเพลตจริง](../atlas_sampler.jpg)", "",
          "[ฟังเสียงตัวอย่าง 6 แบบตามลำดับในหมวดเสียง](../atlas_sampler.mp3)", "",
          "[แผนที่สถานที่ใหม่ 1–30](../atlas_destinations_1.jpg) · [แผนที่สถานที่ใหม่ 31–60](../atlas_destinations_2.jpg)", ""]
    for row,((cat,en,th,_),prefix) in enumerate(zip(GALLERY,ATLAS_PREFIX)):
        mod=importlib.import_module("stickman."+cat)
        entries=[(i,a) for i,a in enumerate(mod.REG.values()) if a.id.startswith(prefix)]
        if not entries:raise ValueError(f"No {prefix} entries in {cat}")
        wide=cat in ("locations","effects")
        cw,ch,cols=(480,200,4) if wide else (384,384,5);per=cols*5
        page += [f"## {th} · {len(entries):,} รายการใหม่", "",
                 f"ค้นด้วย `{prefix}` ใน [ตาราง {cat}](../index/{cat}.md)", ""]
        if cat!="sounds":
            first=entries[0][0]//per+1
            page += [f"[เปิดเพลตแรกที่มีชุดใหม่](../{cat}_{first}.png) · [แผ่นทั้งหมด](./{cat}.md)", ""]
            d.text((7,row*band+3),th+"  /  "+en,font=_font(18),fill=(245,214,155))
        audio=[]
        for col in range(6):
            i,a=entries[col*len(entries)//6 + (7,63,29,81,48,93)[col]*len(entries)//600]
            page += [f"- `{a.id}` — {a.th}"]
            if cat=="sounds":
                audio.extend((mod.make(a.id,dur=min(3,a.dur)).astype("<f4"),np.zeros((mod.SR//3,2),"<f4")));continue
            x=16+i%cols*cw;y=80+i%per//cols*(ch+38)
            with Image.open(os.path.join(OUT,f"{cat}_{i//per+1}.png")) as plate:
                tile=plate.crop((x+3,y+3,x+cw-3,y+ch-3));tile.thumbnail((w-4,145),Image.Resampling.LANCZOS)
            xx=col*w;yy=row*band+31;board.paste(tile,(xx+(w-tile.width)//2,yy+(145-tile.height)//2))
            label=a.id[len(prefix):];font=_font(15)
            if d.textlength(label,font=font)>w-10:font=_font(max(8,int(15*(w-10)/d.textlength(label,font=font))))
            d.text((xx+5,yy+147),label,font=font,fill=(227,233,229))
        page.append("")
        if audio:
            subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(mod.SR),"-ac","2",
                            "-i","pipe:0","-b:a","160k",os.path.join(OUT,"atlas_sampler.mp3")],
                           input=np.concatenate(audio).tobytes(),check=True)
    board.save(os.path.join(OUT,"atlas_sampler.jpg"),quality=94)
    with open(os.path.join(OUT,"gallery","atlas.md"),"w",encoding="utf-8") as f:f.write("\n".join(page))

def workshop_preview():
    """Stage six contrasting situations from the real registries rather than drawing promo art."""
    import subprocess
    from . import acting, creatures, locations, props, sounds
    scenes=(
        ("tide_reed","pilot","glider","firstlight","reach_up_wonder","เครื่องร่อนหน้าถ้ำสังข์","approach"),
        ("ember_lens","mender","beetle","golden","read_decipher","ช่างตรวจเบ้าหลอมทองแดง","single"),
        ("grove_coil","scout","hopper","day","beckon_reunited","นัดพบที่สะพานยอดไม้","answer"),
        ("echo_vane","caller","moth","bluehour","listen_eavesdrop","เสียงจากช่องเขาระฆังลม","hesitate"),
        ("dune_vane","runner","ray","dusk","run_uplift","แข่งกับเรือทรายยามเย็น","urgent"),
        ("frost_lens","seer","snail","overcast","kneel_decipher","ตรวจปริซึมในโถงกระจก","finish"),
    )
    w,h=640,268; im=Image.new("RGB",(2*w,3*(h+65)),(28,38,44))
    d=ImageDraw.Draw(im); samples=[]
    for n,(team,role,pet,mood,act,title,cue) in enumerate(scenes):
        x=n%2*w; y=n//2*(h+65);loc=locations.get(f"{team}_{mood}")
        surf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h);c=cairo.Context(surf)
        loc.thumb(c,w,h,ss=.5)
        c.scale(w/W,h/H)
        acting.draw(c,f"{team}_{role}","mission_"+act,790,745,487,t=.82,k=loc.k)
        creatures.REG.draw(c,f"{team}_{pet}",1240,722,260,t=.82,k=loc.k)
        props.REG.draw(c,f"{team}_core_field",1040,739,132,t=.82,k=loc.k)
        loc.free()
        im.paste(Image.fromarray(surf_np(surf)[:,:,:3][:,:,::-1]),(x,y))
        d.text((x+13,y+h+3),title,font=_font(23),fill=(250,219,160))
        d.text((x+13,y+h+35),f"{team}_{role}   /   {team}_{pet}",font=_font(17),fill=(226,228,223))
        samples.extend((sounds.make(f"{team}_call_{cue}").astype("<f4"),np.zeros((sounds.SR//3,2),"<f4")))
    im.save(os.path.join(OUT,"workshop_preview.jpg"),quality=93)
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(sounds.SR),"-ac","2",
                    "-i","pipe:0","-b:a","160k",os.path.join(OUT,"workshop_calls.mp3")],
                   input=np.concatenate(samples).tobytes(),check=True)

def thai_life_pack():
    """Plates for the Thai everyday-life pack only (new sets, props, cast and framings), so the
    genuinely different assets are easy to find. Writes catalog/pack_*.png and gallery/thai_life.md."""
    from . import locations as L, props as PR, characters as CH, effects as FX
    from .thai_life_sets import NAMES
    from .cast_thai import CAST, random_cast
    from . import city_life_props, framing_fx
    import inspect, re
    def ids_in(mod, deco):
        return re.findall(deco + r'\("([a-z0-9_]+)"', inspect.getsource(mod))
    locs = [L.REG[f"{n}_day"] for n in NAMES] + [L.REG[f"{n}_night"] for n in NAMES]
    def location_cell(c, a, w, h):
        a.thumb(c, w, h); L.get(a.id).free()
    pages = [("pack_locations", "สถานที่ใหม่ 17 แบบ (กลางวัน / กลางคืน)", sheet("pack_locations", locs, location_cell, cell=(480, 200), cols=4, per=40))]
    pages.append(("pack_props", "ของใช้และยานพาหนะร่วมสมัย",
                  sheet("pack_props", [PR.REG[i] for i in ids_in(city_life_props, "@prop")], cell_prop, cols=6, per=48)))
    cast = [CH.REG[c[0]] for c in CAST]
    class _Extra:
        pass
    for i, s in enumerate(random_cast(3, 12)):
        e = _Extra(); e.id = f"random_cast(3)[{i}]"; e.draw = (lambda c, *a, _s=s, **k: CH.draw(c, _s, *a, **k)); cast.append(e)
    pages.append(("pack_cast", "ตัวละครอาชีพใหม่ + ตัวประกอบสุ่ม", sheet("pack_cast", cast, cell_character, cell=(300, 340), cols=10, per=50)))
    pages.append(("pack_framing", "มุมกล้องผ่านกรอบ เอฟเฟกต์เปลี่ยนฉาก และสัญลักษณ์การ์ตูน",
                  sheet("pack_framing", [FX.REG[i] for i in ids_in(framing_fx, "@effect")], lambda c, a, w, h: a.thumb(c, w, h),
                        cell=(480, 200), cols=4, per=40)))
    gdir = os.path.join(OUT, "gallery"); os.makedirs(gdir, exist_ok=True)
    page = ["# Thai life pack · ชุดชีวิตไทยร่วมสมัย", "",
            "[← All categories · ทุกหมวด](README.md) · [IDs, Thai names and tags · รหัสและชื่อไทย](../index.md)", "",
            "สถานที่ใหม่ใช้ `@N` ต่อท้ายเพื่อสุ่มของตกแต่งได้ เช่น `soi_alley_night@3` "
            "(โครงฉากและ spots เดิม แต่รถ ป้าย ต้นไม้ ผ้าตาก และไฟหน้าต่างเปลี่ยน)", "",
            "ตัวประกอบไม่ซ้ำหน้า: `from stickman.cast_thai import random_cast; random_cast(seed, n, age=, gender=)`", ""]
    for _, title, files in pages:
        page += [f"## {title}", ""]
        for f in files:
            page += [f"![{title}](../{os.path.basename(f)})", ""]
    open(os.path.join(gdir, "thai_life.md"), "w", encoding="utf-8").write("\n".join(page))
    return pages

def _plates(cat):
    import re
    found = [(int(m.group(1)), f) for f in os.listdir(OUT) if (m := re.fullmatch(rf"{cat}_(\d+)\.png", f))]
    return [f for _, f in sorted(found)]

def _index_counts():
    if os.path.exists(ASSETS_JSONL):
        counts = {}
        with open(ASSETS_JSONL, encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    cat = json.loads(line)["cat"]
                    counts[cat] = counts.get(cat, 0) + 1
        if counts:
            return counts
    p = os.path.join(OUT, "index.md")
    txt = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
    found = {m.group(1): int(m.group(2)) for m in re.finditer(r"^## (\w+) \((\d+)\)", txt, re.M)}
    if found:
        return found
    return {m.group(1): int(m.group(2).replace(",", ""))
            for m in re.finditer(r"^\| `(\w+)` \| ([\d,]+) \|", txt, re.M)}

def face_study():
    """Keep styling, age, light and expression identical so anatomy can be judged alone."""
    from . import characters as ch
    names=("kid_boy_spiky","teen_boy_spiky","elder_grandma_bun","chibi_blazer_host",
           "tide_reed_pilot","ember_lens_mender","grove_coil_scout","echo_vane_caller",
           "dune_vane_runner","frost_lens_seer","man_monk","lantern_stitch")
    w,h=228,200
    im=Image.new("RGB",(4*w,3*(h+33)+64),(31,40,44));d=ImageDraw.Draw(im)
    d.text((14,12),"หัวกลมเดียวกัน  /  สีผิว อายุ แสง และสีหน้าเหมือนกัน",font=_font(27),fill=(242,220,183))
    for n,key in enumerate(names):
        x=n%4*w;y=64+n//4*(h+33)
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h);c=cairo.Context(s)
        src(c,(202,207,202));c.paint();c.translate(w/2,h*.54);c.scale(81,81)
        cast=ch.resolve(key)
        spec=dict(face_id=cast["face_id"],skin=cast["skin"],age="adult",hair="none")
        ch.draw_head(c,ch.CharacterPen(c,ol=.027),spec,Look())
        im.paste(Image.fromarray(surf_np(s)[:,:,:3][:,:,::-1]),(x,y))
        d.text((x+8,y+h+4),key,font=_font(16),fill=(240,235,222))
    im.save(os.path.join(OUT,"face_study.jpg"),quality=94)

def galleries():
    """Write catalog/gallery/: one page per category showing EVERY plate, plus a hub README.
    The hub uses the cards in docs/readme/ (tools/readme_art.py) when present, else the first plates."""
    gdir = os.path.join(OUT, "gallery"); os.makedirs(gdir, exist_ok=True)
    counts = _index_counts()
    cards = os.path.join(ROOT, "docs", "readme")
    hub = ['<div align="center">', "", "# Visual catalog · แคตตาล็อกภาพ", "",
           f"**{sum(counts.values()):,} code-drawn assets in 8 categories · ของที่วาดด้วยโค้ด {sum(counts.values()):,} ชิ้นใน 8 หมวด**", "",
           "[ดูชุดใหม่ Story Atlas ทั้งแปดหมวด](atlas.md) · [ชุดชีวิตไทยร่วมสมัย (สถานที่ ของใช้ ตัวละคร มุมกล้อง)](thai_life.md)", "",
           "![หกฉากจากชุดฮีโร่และเวิร์กช็อป](../workshop_preview.jpg)", "",
           "[ฟังเสียงจากหกฉากตามลำดับภาพ](../workshop_calls.mp3) · [เลือกชุดจากเนื้อเรื่อง](../../references/04-assets.md#story-starters)", "",
           "Click a card to see every plate. IDs are printed under each picture.  ",
           "กดการ์ดเพื่อดูภาพทุกแผ่น รหัสพิมพ์อยู่ใต้ภาพแต่ละช่อง", "",
           "[← Back to README · กลับหน้าหลัก](../../README.md) · "
           "[ID tables with Thai names and tags · ตารางรหัสและชื่อไทย](../index.md)", "", "</div>", "", "<table>"]
    nav = " · ".join(f"[{en}]({cat}.md)" for cat, en, _, _ in GALLERY)
    for i, (cat, en, th, cover) in enumerate(GALLERY):
        n = counts.get(cat, 0); plates = _plates(cat)
        card = os.path.join(cards, f"card_{cat}.jpg")
        img = f"../../docs/readme/card_{cat}.jpg" if os.path.exists(card) else (f"../{cover}" if cover else None)
        info = f"{n} assets · {len(plates)} plates" if plates else f"{n} sounds · preview MP3"
        cell = (f'<td width="50%" valign="top"><a href="{cat}.md">'
                + (f'<img src="{img}" alt="{en}">' if img else f"<b>{en}</b>")
                + f'</a><br><sub><a href="{cat}.md"><b>{en} · {th}</b></a> — {info}</sub></td>')
        hub += (["<tr>"] if i % 2 == 0 else []) + [cell] + (["</tr>"] if i % 2 == 1 else [])
        anchor = f"../index/{cat}.md"
        page = [f"# {en} · {th} ({n})", "",
                f"[← All categories · ทุกหมวด](README.md) · [IDs, Thai names and tags · รหัสและชื่อไทย]({anchor})", "",
                f"<sub>{nav}</sub>", ""]
        if os.path.exists(card):
            page[1:1] = ["", f'<img src="../../docs/readme/card_{cat}.jpg" alt="{en}" width="560">']
        if cat=="characters":
            page += ["[ชุดแต่งกายปัจจุบันของตัวละคร 6 ID ในท่าและแสงเดียวกัน (ภาพจากคลังล่าสุด)](../wardrobe_comparison.jpg)", "",
                     "## หัวกลมทรงเดียวกัน เทียบเฉพาะตา คิ้ว จมูก และปาก", "",
                     "![Neutral casting study](../face_study.jpg)", ""]
        page += ["[Story Atlas · โดดไปยังชุดใหม่](atlas.md)", ""]
        if cat == "locations":
            from .locations import LAYOUTS
            page += [f"## Overview: {len(LAYOUTS)} layouts · ภาพรวม {len(LAYOUTS)} แบบ", "",
                     "[Compare mapped and legacy locations across four angles](../location_angles_preview.jpg)", "",
                     "Find the new layouts with `tools/search_catalog.py --pack mapped`.", "",
                     "![Location layouts](../location_scout.jpg)", "",
                     "Each layout comes in 10 lighting moods, shown below. · แต่ละแบบมีแสง 10 บรรยากาศ ดูด้านล่าง", ""]
        if cat == "sounds":
            page += [f"All {n} sounds play in table order in one preview file. GitHub cannot play audio inline: "
                     "open the file, then choose **View raw** or **Download**.", "",
                     f"ไฟล์ตัวอย่างเดียวเล่นเสียงครบ {n} รายการตามลำดับตาราง GitHub เล่นเสียงในหน้าไม่ได้ "
                     "ให้เปิดไฟล์แล้วกด **View raw** หรือ **Download**", "",
                     "[▶ sounds_all_preview.mp3](../sounds_all_preview.mp3)", "",
                     f"[Sound IDs, lengths and tags · รายการรหัสเสียง]({anchor})", ""]
        for k, f in enumerate(plates, 1):
            page += [f"### Plate {k} / {len(plates)}", "", f"![{en} plate {k}](../{f})", ""]
        prev_ = GALLERY[i - 1] if i else None; next_ = GALLERY[i + 1] if i + 1 < len(GALLERY) else None
        foot = []
        if prev_:
            foot.append(f"[← {prev_[1]}]({prev_[0]}.md)")
        foot.append("[All categories · ทุกหมวด](README.md)")
        if next_:
            foot.append(f"[{next_[1]} →]({next_[0]}.md)")
        page += ["---", "", " · ".join(foot), ""]
        open(os.path.join(gdir, f"{cat}.md"), "w", encoding="utf-8").write("\n".join(page))
    if len(GALLERY) % 2:
        hub.append("<td></td></tr>")
    hub += ["</table>", ""]
    open(os.path.join(gdir, "README.md"), "w", encoding="utf-8").write("\n".join(hub))

_CAT_NOTES = {
    "characters": "base cast, `chibi_blazer_host`, 38 Thai jobs, `exp_*`, `ensemble_*`, 50 ghosts",
    "acting": "body gesture + facial reaction presets, `vignette_*`, `mission_*`, `exp_*`",
    "creatures": "ghosts, animals, folklore, fantasy beasts, `fauna_*`, `exp_*`",
    "props": "objects, story clues, modern Thai vehicles/appliances, `object_*`, `exp_*`",
    "scenery": "trees, buildings, grounded setpieces, landmarks, `setpiece_*`, `exp_*`",
    "locations": "{layouts} layouts × {moods} moods (`@N` dressing, `atlas_*`, `ang_*`, `mapped_*`)",
    "effects": "weather, particles, transitions, `frame_*` framings, `visual_*`, `exp_*`",
    "sounds": "tonal ambience, score, event & foley cues (`audio_*`, `exp_*`, no hiss)",
}


_PACK_NOTES = {
    "core": "Original hand-crafted Thai stickman library (best baseline for Thai stories)",
    "thai_life": "Modern Thai everyday sets (`@N` dressing), 43 props, 38 jobs, `frame_*` framings",
    "hero": "Workshop / Hero teams (`tide_*`, `ember_*`, `grove_*`, `echo_*`, `dune_*`, `frost_*`, `chibi_blazer_host`)",
    "atlas": "Story Atlas stylized worldbuilding (`ensemble_`, `vignette_`, `fauna_`, `object_`, `setpiece_`, `atlas_`, `visual_`, `audio_`)",
    "exp": "Genre expansion packs (300/category: modern, horror, period, fantasy, sci-fi)",
    "ghosts": "50 Thai & international ghosts with horror face overlays",
    "angles": "10 dedicated multi-angle perspective sets (`ang_*`)",
    "mapped": "Mapped location layouts (`mapped_*`), with lighting moods and four painted views",
}


def _pack_classifier():
    """Return classify(cat, asset) -> pack name. Imports registries first so pack tables are populated."""
    import inspect
    for cat in CATS:
        importlib.import_module("stickman." + cat)
    from . import (thai_life_sets, cast_thai, city_life_props, framing_fx,
                   exp_ghosts, exp_characters, exp_acting, exp_creatures,
                   exp_props, exp_scenery, exp_effects, exp_sounds)

    def _ids_in(mod, deco):
        return set(re.findall(deco + r'\("([a-z0-9_]+)"', inspect.getsource(mod)))

    thai_life_ids = {
        "characters": {c[0] for c in cast_thai.CAST},
        "props": _ids_in(city_life_props, "@prop"),
        "locations": set(thai_life_sets.NAMES),
        "effects": _ids_in(framing_fx, "@effect"),
    }
    exp_ids = {
        "characters": {x[0] for x in exp_characters.CHARACTERS_300},
        "acting": {x[0] for x in exp_acting.ACTING_300},
        "creatures": {x[0] for x in exp_creatures.CREATURES_300},
        "props": {x[0] for x in exp_props.PROPS_300},
        "scenery": {x[0] for x in exp_scenery.SCENERY_300},
        "effects": {x[0] for x in exp_effects.EFFECTS_300},
        "sounds": {x[0] for x in exp_sounds.SOUNDS_300},
    }
    ghost_ids = {x[0] for x in exp_ghosts.GHOSTS_50}
    atlas_by_cat = dict(zip(CATS, ATLAS_PREFIX))
    hero_teams = tuple(f"{a}_{b}_" for a in ("tide", "ember", "grove", "echo", "dune", "frost")
                       for b in ("loom", "reed", "lens", "coil", "vane"))

    def classify(cat, a):
        aid = a.id
        if cat == "characters" and aid in ghost_ids:
            return "ghosts"
        if cat == "locations":
            lay = a.params.get("layout", "")
            if lay.startswith("mapped_"):
                return "mapped"
            if lay.startswith("ang_"):
                return "angles"
            if lay.startswith("exp_"):
                return "exp"
            if lay in thai_life_ids["locations"]:
                return "thai_life"
            if lay.startswith(atlas_by_cat["locations"]):
                return "atlas"
            if any(aid.startswith(p) for p in hero_teams):
                return "hero"
            return "core"
        if aid in thai_life_ids.get(cat, ()):
            return "thai_life"
        if aid in exp_ids.get(cat, ()):
            return "exp"
        if aid.startswith(atlas_by_cat[cat]):
            return "atlas"
        if aid == "chibi_blazer_host" or aid.startswith("mission_") or any(aid.startswith(p) for p in hero_teams):
            return "hero"
        return "core"

    return classify


def write_indexes():
    """Write lightweight AI-friendly catalog hub (catalog/index.md), per-category tables
    (catalog/index/<cat>.md), and machine-readable index (catalog/assets.jsonl)."""
    os.makedirs(INDEX_DIR, exist_ok=True)
    classify = _pack_classifier()
    title_map = {cat: (en, th) for cat, en, th, _ in GALLERY}
    nav = " · ".join(f"[{cat}]({cat}.md)" for cat in CATS)
    counts = {}
    pack_counts = {}
    plate_counts = {}
    jsonl_lines = []
    location_moods = []

    for cat in CATS:
        mod = importlib.import_module("stickman." + cat)
        items = list(mod.REG.values())
        counts[cat] = len(items)
        en, th = title_map[cat]
        plates = _plates(cat)
        plate_counts[cat] = len(plates)

        for i, a in enumerate(items):
            plate = _plate_for(cat, i)
            pack = classify(cat, a)
            pack_counts[pack] = pack_counts.get(pack, 0) + 1
            rec = {"cat": cat, "n": i + 1, "id": a.id, "pack": pack, "th": a.th, "tags": list(a.tags)}
            if plate:
                rec["plate"] = plate
            if cat == "locations":
                rec["layout"] = a.params.get("layout")
                rec["mood"] = a.params.get("mood")
                rec["angles"] = list(mod.angle_kit(rec["layout"]))
            elif cat == "sounds":
                rec["dur"] = a.dur
                rec["loop"] = bool(a.loop)
            jsonl_lines.append(json.dumps(rec, ensure_ascii=False, separators=(",", ":")))

        if cat == "locations":
            layouts = []
            seen = {}
            for i, a in enumerate(items):
                lay = a.params.get("layout")
                mood = a.params.get("mood")
                if mood and mood not in location_moods:
                    location_moods.append(mood)
                base_th = a.th.rsplit(" (", 1)[0] if a.th.endswith(")") else a.th
                if lay not in seen:
                    seen[lay] = {"n": len(layouts) + 1, "layout": lay, "pack": classify(cat, a),
                                 "angles": list(mod.angle_kit(lay)),
                                 "th": base_th, "tags": [t for t in a.tags if t != mood],
                                 "day_plate": _plate_for(cat, i)}
                    layouts.append(seen[lay])
                elif mood == "day":
                    seen[lay]["th"] = base_th
                    seen[lay]["day_plate"] = _plate_for(cat, i)
            mood_list = ", ".join(f"`{m}`" for m in location_moods)
            lines = [
                f"# Locations · {th} ({len(layouts)} layouts × {len(location_moods)} moods = {len(items):,} IDs · 4 real angles each)",
                "",
                f"[← Catalog hub](../index.md) · [Visual gallery](../gallery/{cat}.md) · [Overview scout](../location_scout.jpg) · [4-angle preview](../location_angles_preview.jpg)",
                "",
                f"<sub>{nav}</sub>",
                "",
                f"- **ID pattern:** `<layout>_<mood>` where mood is one of {mood_list}.",
                "- **Dressing variants:** append `@1`, `@2`, ... (e.g. `soi_alley_night@3`).",
                f"- **4 real angles per map ({sum(len(row['angles']) for row in layouts):,} painted views):** append `#<angle>` or pass `angle=` using the layout's 4-angle kit below (plus universal `#ots_l`, `#ots_r`, `#dutch_l`, `#dutch_r`, `#3q_r`).",
                "- **Plates:** live in `catalog/<plate>` (20 entries per plate). Full mood-level plate mapping is in `catalog/assets.jsonl`.",
                "",
                "| # | layout | pack | angles (4 real views) | ชื่อไทย | tags | day plate |",
                "|---|---|---|---|---|---|---|",
            ]
            for row in layouts:
                angs = ", ".join(f"`{ag}`" for ag in row["angles"])
                lines.append(
                    f"| {row['n']} | `{row['layout']}` | `{row['pack']}` | {angs} | {row['th']} | {', '.join(row['tags'])} | `{row['day_plate']}` |"
                )
        elif cat == "sounds":
            lines = [
                f"# Sounds · {th} ({len(items):,})",
                "",
                f"[← Catalog hub](../index.md) · [Visual gallery](../gallery/{cat}.md) · [▶ Preview MP3](../sounds_all_preview.mp3)",
                "",
                f"<sub>{nav}</sub>",
                "",
                "Listen in table order via [sounds_all_preview.mp3](../sounds_all_preview.mp3).",
                "",
                "| # | id | pack | ชื่อไทย | sec | loop | tags |",
                "|---|---|---|---|---|---|---|",
            ]
            for i, a in enumerate(items):
                lines.append(
                    f"| {i + 1} | `{a.id}` | `{classify(cat, a)}` | {a.th} | {a.dur} | {'yes' if a.loop else ''} | {', '.join(a.tags)} |"
                )
        else:
            lines = [
                f"# {en} · {th} ({len(items):,})",
                "",
                f"[← Catalog hub](../index.md) · [Visual gallery ({len(plates)} plates)](../gallery/{cat}.md)",
                "",
                f"<sub>{nav}</sub>",
                "",
                f"Plates live in `catalog/<plate>` ({_per_plate(cat)} assets per plate). "
                "Search fast with `python tools/search_catalog.py --cat " + cat + " <query>`.",
                "",
                "| # | id | pack | ชื่อไทย | tags | plate |",
                "|---|---|---|---|---|---|",
            ]
            for i, a in enumerate(items):
                lines.append(
                    f"| {i + 1} | `{a.id}` | `{classify(cat, a)}` | {a.th} | {', '.join(a.tags)} | `{_plate_for(cat, i)}` |"
                )
        lines.append("")
        with open(os.path.join(INDEX_DIR, f"{cat}.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    with open(ASSETS_JSONL, "w", encoding="utf-8") as f:
        f.write("\n".join(jsonl_lines) + "\n")

    template = os.path.join(PKG, "catalog_browser.html")
    with open(template, encoding="utf8") as source:
        browser = source.read().replace("__ROWS__", "[" + ",\n".join(jsonl_lines).replace("<", "\\u003c") + "]")
    with open(os.path.join(OUT, "browse.html"), "w", encoding="utf8") as dest:
        dest.write(browser)

    total = sum(counts.values())
    hub = [
        f"# Stickman Asset Catalog ({total:,} assets)",
        "",
        "Every asset is drawn by Python code (`pycairo`). This hub replaces the single 13k-line index with",
        "per-category tables (`catalog/index/<category>.md`) and a fast searchable index (`catalog/assets.jsonl`).",
        "",
        "[Browse by category and tag](browse.html)", "",
        "## Fast search (recommended for AI & scripts)",
        "",
        "```powershell",
        "python tools/search_catalog.py ผี --cat creatures,characters",
        "python tools/search_catalog.py --cat locations --pack core,thai_life ตลาด กลางคืน",
        "python tools/search_catalog.py --cat loc --pack mapped",
        "python tools/search_catalog.py --plate teen_boy_spiky",
        "```",
        "",
        "- **Instant text/grep search:** search `catalog/assets.jsonl` (1 JSON object per line with `cat`, `id`, `pack`, `th`, `tags`, `plate`).",
        "- **Visual inspection:** open `catalog/<plate>` with the `view` tool (IDs are printed under every cell).",
        "- **Drawing API:** `REG.draw(ctx, id, x, y_ground, height_px, t=t, k=light)` — see [references/04-assets.md](../references/04-assets.md).",
        "",
        "## Categories",
        "",
        "| category | count | plates | index table | visual gallery | highlights |",
        "|---|---:|---:|---|---|---|",
    ]
    for cat in CATS:
        pinfo = str(plate_counts[cat]) if cat != "sounds" else "MP3"
        hub.append(
            f"| `{cat}` | {counts[cat]:,} | {pinfo} | [index/{cat}.md](index/{cat}.md) | "
            f"[gallery/{cat}.md](gallery/{cat}.md) | {_CAT_NOTES[cat].format(layouts=len(layouts), moods=len(location_moods))} |"
        )
    hub += [
        "",
        "## Visual style packs (filter with `--pack`)",
        "",
        "| pack | count | style & recommended use |",
        "|---|---:|---|",
    ]
    for pack, note in _PACK_NOTES.items():
        if pack in pack_counts:
            hub.append(f"| `{pack}` | {pack_counts[pack]:,} | {note} |")
    hub += [
        "",
        "## Curated packs & shortcuts",
        "",
        "- [Thai life pack · ชุดชีวิตไทยร่วมสมัย](gallery/thai_life.md) — 17 modern Thai locations, 43 props, 38 jobs, `frame_*` framings, `@N` dressing",
        "- [Story Atlas · ชุดขยาย 8 หมวด](gallery/atlas.md) — prefixes `ensemble_`, `vignette_`, `fauna_`, `object_`, `setpiece_`, `atlas_`, `visual_`, `audio_`",
        "- [Story starters · เลือกชุดจากพล็อตเรื่อง](../references/04-assets.md#story-starters)",
        "- [Location scout overview · ภาพรวมสถานที่](location_scout.jpg) · [Sound preview MP3 · ตัวอย่างเสียงทั้งหมด](sounds_all_preview.mp3)",
        "",
        "## Location modifiers",
        "",
        "- **10 moods:** `day`, `dusk`, `night`, `horror`, `memory`, `firstlight`, `overcast`, `golden`, `bluehour`, `misty`",
        "- **Dressing variants:** `<loc_id>@1`, `@2`, ... (e.g. `soi_alley_night@3`)",
        f"- **4 real painted angles per location ({len(layouts)} × 4 = {sum(len(row['angles']) for row in layouts):,} views):** see each layout's 4-angle kit in [index/locations.md](index/locations.md) (`#reverse`, `#doorway`, `#high`, `#low`, `#side_track`, `#top_down`, `#3q_l`, `#dash_rev`), plus `#ots_l`, `#ots_r`, `#dutch_l`, `#dutch_r`",
        "- **4-angle visual showcase:** [location_angles_preview.jpg](location_angles_preview.jpg)",
        "",
    ]
    with open(os.path.join(OUT, "index.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(hub))
    print(f"Wrote catalog/index.md, {len(CATS)} category tables in catalog/index/, and {total:,} records in catalog/assets.jsonl.")
    return counts


def location_angles_preview():
    """Render a 4-column visual contact sheet showing 8 iconic locations x their 4 real angles."""
    from . import locations as L
    samples = [
        ("bedroom_night", "Room (Thai Wood)"),
        ("mapped_delta_seed_exchange_day", "Mapped"),
        ("mapped_rail_lost_luggage_night", "Mapped"),
        ("soi_alley_night", "Corridor (Alley)"),
        ("mapped_craft_silk_dryers_dusk", "Mapped"),
        ("rooftop_dusk", "Vertical (Rooftop)"),
        ("temple_golden", "Open (Temple)"),
        ("bus_interior_night", "Vehicle (Bus)"),
    ]
    cw, ch, pad, hdr, ftr = 460, 192, 16, 66, 34
    im = Image.new("RGB", (pad * 2 + cw * 4, hdr + len(samples) * (ch + ftr) + pad), (22, 31, 36))
    d = ImageDraw.Draw(im)
    d.text((pad, 14), f"4 REAL ANGLES PER LOCATION  /  {len(L.LAYOUTS)} LAYOUTS x 4 VIEWS",
           font=_font(26), fill=(245, 214, 155))
    fnt = _font(16)
    for row, (lid, label) in enumerate(samples):
        loc = L.get(lid)
        y0 = hdr + row * (ch + ftr)
        for col, ang in enumerate(loc.angle_kit):
            x0 = pad + col * cw
            surf = cairo.ImageSurface(cairo.FORMAT_RGB24, cw - 8, ch)
            c = cairo.Context(surf)
            loc.thumb(c, cw - 8, ch, ss=.45, angle=ang)
            tile = Image.fromarray(surf_np(surf)[..., :3][..., ::-1])
            im.paste(tile, (x0 + 4, y0))
            cap = f"{loc.layout}  #{ang}" if col else f"{label}: {lid}  (#{ang})"
            d.text((x0 + 8, y0 + ch + 5), cap, font=fnt, fill=(238, 234, 220) if col else (245, 214, 155))
        loc.free()
    out = os.path.join(OUT, "location_angles_preview.jpg")
    im.save(out, quality=92)
    print("Wrote", out)
    return out


def build(cats=None):
    cats = cats or CATS
    for cat in cats:
        mod = importlib.import_module("stickman." + cat)
        reg = mod.REG
        items = list(reg.values())
        if cat == "characters":
            files = sheet(cat, items, cell_character)
            face_study()
        elif cat == "acting":
            files = sheet(cat, items, cell_acting)
        elif cat == "props":
            files = sheet(cat, items, cell_prop)
        elif cat in ("creatures", "scenery"):
            night = cat == "creatures"
            files = sheet(cat, items, lambda c, a, w, h: cell_generic(c, a, w, h, night))
        elif cat == "locations":
            def location_cell(c, a, w, h):
                a.thumb(c,w,h)
                mod.get(a.id).free()
            files = sheet(cat, items, location_cell, cell=(480, 200), cols=4, per=20)
            location_scout(items,files)
        elif cat == "effects":
            files = sheet(cat, items, lambda c, a, w, h: a.thumb(c, w, h), cell=(480, 200), cols=4, per=20)
        else:
            files = []
            if cat == "sounds":
                import subprocess
                subprocess.run([sys.executable, "-m", "stickman.sounds", "--all-mp3", os.path.join(OUT, "sounds_all_preview.mp3")],
                               check=True, cwd=ROOT)
        print(cat, len(items), "assets" + (f" -> {len(files)} sheets" if files else ""))
    if set(cats) == set(CATS):
        workshop_preview()
        write_indexes()
    galleries()
    if set(cats)==set(CATS):
        atlas_gallery()
        thai_life_pack()

if __name__ == "__main__":
    if sys.argv[1:] == ["--gallery"]:
        galleries()
    elif sys.argv[1:] == ["--pack"]:
        thai_life_pack()
    elif sys.argv[1:] == ["--index"]:
        location_angles_preview()
        write_indexes()
        galleries()
    elif sys.argv[1:] == ["--angles-preview"]:
        location_angles_preview()
    else:
        build(sys.argv[1:] or None)
