# -*- coding: utf-8 -*-
"""100 effects. Most are SCREEN-SPACE overlays drawn after the scene (picture area 1920x800).

    from stickman import effects as FX
    FX.REG.draw(ctx, "rain_heavy", t=t)                      # continuous effect
    FX.REG.draw(ctx, "flash_white", t=t, start=12.0)          # one-shot: starts at shot time `start`
    FX.REG.draw(ctx, "fade_black", u=0.4)                     # transition: u = progress 0..1
    FX.REG.draw(ctx, "speech_bubble", x=800, y=300, text_key="hi")  # positional ones take x,y

Every effect: fn(ctx, t=0, u=None, start=0, dur=None, x=None, y=None, a=1.0, **options)
`a` scales strength. One-shots compute their own progress from (t - start) / dur.
Effects in shot specs: fx=[("rain_heavy",), ("flash_white", "K19"), ("shake", "K19", 0.8)].
"""
import math, random
import hashlib
from functools import lru_cache
import numpy as np
import cairo
from .core import *
from . import ink_fx as ink

REG = Registry()

def effect(id, th, tags, dur=None):
    def deco(fn):
        def wrap(c, x=None, y=None, h=None, t=0.0, k=(1, 1, 1), flip=False, u=None, start=0.0, a=1.0, d=None, **kw):
            dd = d or dur or 1.0
            if u is None:
                u = clamp((t - start) / dd) if dur else 0.0
            if a<=0:return
            c.save()
            try:
                c.set_line_join(cairo.LINE_JOIN_ROUND)
                c.set_line_cap(cairo.LINE_CAP_ROUND)
                # Preserve cue boundaries and the centre of a cut.
                if dur:
                    u=u+.045*math.sin(TAU*u)
                elif not id.startswith("fx_"):
                    t=t*.93+.036*math.sin(t*1.62)
                opts=dict(t=t,u=u,a=clamp(a),x=x,y=y,start=start,dur=dd,**kw)
                if not id.startswith("fx_") and ("frame" in tags or id.startswith("frame_")):
                    ink.framing(c,fn,opts)
                else:
                    fn(c,**opts)
            finally:
                c.restore()
        REG.add(id, th, ["effect"] + tags, wrap, aspect=W / H)
        REG[id].default_dur = dur
        REG[id].thumb = (lambda c, w, h_, _id=id: _thumb(c, w, h_, _id))
        return fn
    return deco

# ---------------------------------------------------------------- shared animated helpers (also used by locations)
_fogc = {}
def fog_band(c, t, col, alpha, speed=12, y0=0, y1=H, seed=1, base=260, gamma=1.4, soft=.35):
    key = (tuple(int(v) for v in col), seed, int(y0), int(y1), base, gamma, soft)
    if key not in _fogc:
        w, h = 1400, max(8, int((y1 - y0) / 2))
        n = fbm(w, h, base / 2, 4, seed) ** gamma
        yy = np.linspace(0, 1, h)[:, None]
        band = np.clip(np.minimum(yy / soft, (1 - yy) / soft), 0, 1) ** 1.5 if soft > 0 else 1
        e = 200; r_ = np.linspace(0, 1, e)[None, :]
        n[:, :e] = n[:, :e] * r_ + n[:, -e:] * (1 - r_)
        n = n[:, :w - e]
        _fogc[key] = (np_surface(col, n * band), n.shape[1], h)
    s, w, h = _fogc[key]
    sx = 2.0; off = (t * speed) % (w * sx)
    for kk in (0, 1, 2):
        c.save(); c.translate(-off + kk * w * sx - 60, y0); c.scale(sx, (y1 - y0) / h)
        c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR)
        c.paint_with_alpha(alpha); c.restore()

def dust_motes(c, t, n, seed, col, box=(0, 0, W, H), size=(1.0, 2.2), vel=(3, -4), amp=14, a=.4, glowing=False):
    r = random.Random(seed)
    x0, y0, x1, y1 = box
    for i in range(n):
        bx, by = r.uniform(x0, x1), r.uniform(y0, y1)
        sp = r.uniform(.5, 1.5); ph = r.uniform(0, TAU); sz = r.uniform(*size)
        x = (bx + vel[0] * sp * t + math.sin(t * .4 * sp + ph) * amp - x0) % (x1 - x0) + x0
        y = (by + vel[1] * sp * t + math.cos(t * .33 * sp + ph) * amp * .6 - y0) % (y1 - y0) + y0
        tw = .55 + .45 * math.sin(t * (1.5 + sp) + ph * 3)
        if glowing:
            glow(c, x, y, sz * 7, col, a * tw * .5)
        if i%4==0:ink.spark(c,x,y,sz*2.1,col,a*tw,ph+t*.55)
        else:fill_ellipse(c,x,y,sz*(.68+.28*math.sin(ph+t)),sz*1.4,col,a*tw)

def fireflies(c, t, n, seed, col=(210, 255, 160)):
    dust_motes(c, t, n, seed, col, (0, 200, W, H), (1.6, 2.6), (5, -2), 40, .8, glowing=True)

@lru_cache(maxsize=12)
def _vapor_stamp(seed):
    n=128
    yy,xx=np.mgrid[-1:1:complex(n),-1:1:complex(n)]
    density=fbm(n,n,32,4,seed)
    edge=np.clip((1-xx*xx-yy*yy)*1.8,0,1)
    return np_surface((255,255,255),edge**2*density**1.45,keep=False)

def vapor(c,x,y,rx,ry,angle,seed,col,alpha):
    if alpha<=0: return
    c.save();c.translate(x,y);c.rotate(angle);c.scale(rx/64,ry/64)
    src(c,col,alpha);c.mask_surface(_vapor_stamp(seed%12),-64,-64);c.restore()

def _thumb(c, w, h, id):
    from . import characters, locations
    c.save(); c.scale(w / W, h / H)
    e=REG[id]
    stage="village_dusk"
    if "sea" in e.tags or id=="ripple": stage="beach_dusk"
    elif id in ("moonbeam_window","hand_shadow_wall","lamp_flicker","ghost_afterimage"):
        stage="bedroom_night"
    elif "magic" in e.tags or "festival" in e.tags or id in ("shooting_star","lightning_flash"):
        stage="village_night"
    elif "nature" in e.tags or id=="god_rays": stage="forest_path_day"
    loc=locations.get(stage)
    for layer in loc.layers:
        if layer.surf is None:
            layer.build(.35)
        layer.paint(c)
    fill_ellipse(c,705,727,65,10,(37,33,40),.34)
    characters.draw(c,"teen_boy_spiky",705,724,410,t=1.3,k=loc.k)
    active_time={"lightning_flash":.05,"lamp_flicker":.22,"green_wisp_screen":9.5,
                 "birds_cross":6.4}
    phase=.24 if id.startswith("visual_") and "transition" in e.tags else .45
    kw = dict(t=e.default_dur*phase if e.default_dur else active_time.get(id,1.3),
              u=phase, start=0.0)
    if "positional" in e.tags:
        kw.update(x=1180,y=348)
    if id in ("possession_aura","aura_gold","halo_light_beam"):kw.update(x=705,y=495)
    if id in ("ripple","sacred_circle"):kw.update(x=705,y=716)
    if id=="mist_breath":kw.update(x=730,y=400)
    if id=="frame_keyhole":kw.update(x=705,y=440)
    e.draw(c, **kw)
    c.restore()

# ================================================================ weather (16)
def rain(c, t, n, speed, length, col=(200, 215, 230), a=.5, wind=.15, seed=1):
    ink.rain(c,t,n,speed,length,col,a,wind,seed)

@effect("rain_light", "ฝนปรอยๆ", ["weather", "rain"])
def _(c, t, a, **_): rain(c, t, 160, 900, 22, a=.35 * a)
@effect("rain_heavy", "ฝนตกหนัก", ["weather", "rain"])
def _(c, t, a, **_):
    rain(c, t, 520, 1400, 40, a=.5 * a, seed=2); src(c, (40, 50, 64), .18 * a); c.paint()
@effect("rain_storm", "พายุฝนเอียง", ["weather", "rain", "storm"])
def _(c, t, a, **_):
    rain(c, t, 700, 1700, 52, a=.55 * a, wind=.45, seed=3); src(c, (30, 36, 50), .25 * a); c.paint()
@effect("rain_splashes", "น้ำกระเด็นบนพื้น", ["weather", "rain"])
def _(c, t, a, y=None, **_):
    r = random.Random(203)
    gy = y or 700
    for i in range(40):
        x = r.uniform(0,W); yy=gy+r.uniform(-40,90)
        phase=(t*r.uniform(1.4,2.7)+r.random())%1
        radius=(.2+phase)*r.uniform(8,19)
        ellipse_path(c,x,yy,radius,radius*.23)
        src(c,(220,230,240),.69*a*(1-phase)); c.set_line_width(1.5); c.stroke()
        for side in (-1,1):
            fill_ellipse(c,x+side*radius*.67,yy-24*phase*(1-phase),1.6,2.1,
                         (224,235,241),a*(1-phase)**2)
@effect("drip_roof", "น้ำหยดจากชายคา", ["weather", "rain", "house"])
def _(c, t, a, **_):
    r = random.Random(5)
    for i in range(14):
        x = r.uniform(0, W); ph = r.uniform(0, 1)
        u = (t * .9 + ph) % 1
        yy=20+u*u*760
        taper(c,[(x,yy-3-15*u),(x,yy)],.7,3.4,(211,227,237),.7*a)
        fill_ellipse(c,x,yy,1.9,2.8,(236,244,246),.72*a)
@effect("fog_low", "หมอกลอยต่ำ", ["weather", "fog"])
def _(c, t, a, **_): fog_band(c, t, (150, 170, 186), .45 * a, 12, 380, 800, seed=11)
@effect("fog_thick", "หมอกหนาทั้งจอ", ["weather", "fog", "horror"])
def _(c, t, a, **_):
    fog_band(c, t, (170, 186, 196), .45 * a, 10, 0, 800, seed=12, soft=0); fog_band(c, t, (150, 166, 180), .35 * a, 22, 300, 800, seed=13)
@effect("fog_green", "หมอกเขียวหลอน", ["weather", "fog", "horror"])
def _(c, t, a, **_): fog_band(c, t, (80, 160, 120), .4 * a, 9, 200, 800, seed=14)
@effect("fog_red", "หมอกแดง", ["weather", "fog", "horror"])
def _(c, t, a, **_): fog_band(c, t, (160, 50, 40), .35 * a, 9, 200, 800, seed=15)
@effect("mist_breath", "ไอหมอกเย็น (ลมหายใจ)", ["weather", "cold"], dur=1.6)
def _(c, t, u, a, x=None, y=None, **_):
    x = x or 960; y = y or 380
    for i in range(6):
        v = clamp(u * 1.3 - i * .05)
        vapor(c,x+v*145+i*4,y-v*36+8*math.sin(i+v*4),13+v*67,9+v*32,
              -.28+i*.12+v*.28,i,(225,234,236),.65*a*(1-v)*smooth(v*10))
@effect("wind_leaves", "ใบไม้ปลิวตามลม", ["weather", "wind", "nature"])
def _(c, t, a, **_):
    r = random.Random(7)
    for i in range(36):
        y0 = r.uniform(0, H); sp = r.uniform(.6, 1.4); ph = r.uniform(0, TAU)
        x = (r.uniform(0, W) + t * 260 * sp) % (W + 100) - 50; y = y0 + math.sin(t * 2 * sp + ph) * 40
        c.save(); c.translate(x, y); c.rotate(t * 3 * sp + ph); c.scale(1, .45 + .35 * math.sin(t * 5 + ph))
        col=((164,120,60),(108,137,68),(180,96,49))[i%3]
        catmull(c,[(-14,3),(-6,-4),(4,-6),(13,-4),(7,2),(-2,5)])
        src(c,col,.94*a);c.fill()
        smooth_line(c,[(-16,5),(-4,1),(9,-3)],mix(col,(229,197,133),.54),1.6,.82*a);c.restore()
@effect("petals_falling", "กลีบดอกไม้ร่วง", ["weather", "nature", "romance"])
def _(c, t, a, **_):
    r = random.Random(9)
    for i in range(40):
        x0 = r.uniform(0, W); sp = r.uniform(.5, 1.2); ph = r.uniform(0, TAU)
        y = (r.uniform(0, H) + t * 60 * sp) % (H + 40) - 20; x = x0 + math.sin(t * sp + ph) * 50
        c.save();c.translate(x,y);c.rotate(t*1.4+ph);c.scale(1,.69+.27*math.sin(t*2+ph))
        catmull(c,[(-8,2),(-5,-4),(-1,-7),(2,-5),(6,-6),(8,-1),(4,4)])
        src(c,((249,198,199),(231,159,175),(248,216,203))[i%3],.9*a);c.fill()
        taper(c,[(-7,2),(-1,0),(4,-3)],1.4,.3,(191,121,141),.68*a);c.restore()
@effect("dust_motes", "ฝุ่นลอยในแสง", ["weather", "light", "ambient"])
def _(c, t, a, **_): dust_motes(c, t, 90, 21, (255, 246, 220), a=.45 * a)
@effect("embers", "สะเก็ดไฟลอย", ["fire", "ambient"])
def _(c, t, a, **_): dust_motes(c, t, 60, 23, (255, 160, 60), (0, 0, W, H), (1.2, 3), (6, -60), 30, .9 * a, glowing=True)
@effect("ash_falling", "ขี้เถ้าร่วง", ["fire", "ambient", "horror"])
def _(c, t, a, **_): dust_motes(c, t, 80, 25, (160, 156, 150), (0, 0, W, H), (1.5, 3), (4, 30), 20, .6 * a)
@effect("snow", "หิมะ/ละอองขาว", ["weather", "cold"])
def _(c, t, a, **_): dust_motes(c, t, 160, 27, (250, 250, 255), (0, 0, W, H), (1.5, 3.5), (8, 60), 25, .8 * a)

# ================================================================ light (16)
@effect("god_rays", "ลำแสงส่องลงมา", ["light"])
def _(c, t, a, x=None, **_):
    x = 1300 if x is None else x
    c.set_operator(cairo.OPERATOR_ADD)
    for i in range(6):
        xx = x + i * 90 - 220; sw = math.sin(t * .4 + i) * 10
        c.save();c.translate(xx+sw,0);c.transform(cairo.Matrix(1,0,-.42,1,0,0))
        w=36+9*(i%3);g=cairo.LinearGradient(-w,0,w,0)
        for u,b in [(0,0),(.26,.43),(.52,1),(.77,.47),(1,0)]:
            g.add_color_stop_rgba(u,1,.92,.72,.15*a*b)
        c.set_source(g);fade=cairo.LinearGradient(0,0,0,H)
        fade.add_color_stop_rgba(0,1,1,1,.98);fade.add_color_stop_rgba(1,1,1,1,.06)
        c.mask(fade);c.restore()
@effect("moonbeam_window", "แสงจันทร์ลอดหน้าต่าง", ["light", "night"])
def _(c, t, a, x=None, **_):
    x = x or 1300
    ink.shafts(c,x+90,t,a,True)
@effect("spotlight", "สปอตไลต์วงกลม", ["light", "stage"], )
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 520
    ink.shape(c,[(x-45,0),(x+45,0),(x+268,y),(x-268,y)],ink.PAPER,a*.10)
    fill_ellipse(c,x,y,267,54,ink.PAPER,.16*a)
    g = cairo.RadialGradient(x, y, 132, x, y, 480); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .85 * a)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
@effect("lamp_flicker", "ไฟกะพริบ (ห้องมืดลง)", ["light", "horror"])
def _(c, t, a, **_):
    f = math.sin(t * 23) * math.sin(t * 7.1) * math.sin(t * 3.3)
    if f < -.25:
        src(c, (0, 0, 0), .65 * a); c.paint()
@effect("blackout", "ไฟดับ (มืดทั้งจอ)", ["light", "horror"], dur=.4)
def _(c, t, u, a, **_): src(c, (0, 0, 0), .93 * a * smooth(u * 2.28)); c.paint()
@effect("flash_white", "แฟลชขาว (ตกใจ)", ["light", "shock", "transition"], dur=.6)
def _(c, t, u, a, **_): src(c, (255, 255, 255), a * (1 - smooth(u))); c.paint()
@effect("flash_red", "แฟลชแดง", ["light", "shock", "horror"], dur=.6)
def _(c, t, u, a, **_): src(c, (200, 20, 20), .7 * a * (1 - smooth(u))); c.paint()
@effect("lightning_flash", "ฟ้าแลบ (สว่างวาบเป็นจังหวะ)", ["light", "storm"])
def _(c, t, a, **_):
    ph = t % 5.0
    v = max(0,1-ph/.16)**2 + .38*max(0,1-abs(ph-.24)/.077)
    if v:
        src(c, (230, 236, 255), .75 * a * v); c.paint()
@effect("police_lights", "ไฟตำรวจแดงน้ำเงิน", ["light", "city"])
def _(c, t, a, **_):
    on = int(t * 4) % 2
    g = cairo.RadialGradient(0 if on else W, 0, 0, 0 if on else W, 0, W * .8)
    col = (1, .1, .1) if on else (.1, .3, 1)
    g.add_color_stop_rgba(0, *col, .35 * a); g.add_color_stop_rgba(1, *col, 0); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
@effect("warm_glow", "แสงอุ่น (ย้อนความทรงจำ)", ["light", "memory", "tint"])
def _(c, t, a, **_): glow(c,W*.24,H*.18,W*.67,(255,193,108),.32*a)
@effect("cold_tint", "โทนเย็นหม่น", ["tint", "sad"])
def _(c, t, a, **_): ink.grade(c,(114,156,182),(27,42,76),a)
@effect("green_tint", "โทนเขียวหลอน", ["tint", "horror"])
def _(c, t, a, **_): ink.grade(c,(104,152,95),(12,53,52),a)
@effect("red_tint", "โทนแดงอันตราย", ["tint", "danger"])
def _(c, t, a, **_): ink.grade(c,(204,73,48),(78,13,31),a)
@effect("night_vision", "ภาพกล้องอินฟราเรด", ["tint", "camera"])
def _(c, t, a, **_):
    c.set_operator(cairo.OPERATOR_MULTIPLY); src(c,(114,237,143),a);c.paint()
    c.set_operator(cairo.OPERATOR_OVER)
    for y in range(0,H,8):
        c.rectangle(0,y,W,2)
    src(c,ink.INK,.24*a);c.fill()
    glow(c,945,390,670,(181,236,109),.13*a)
@effect("candle_glow_screen", "แสงเทียนกระเพื่อม", ["light", "night"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 500
    fl = .8 + .2 * math.sin(t * 17) * math.sin(t * 6.2)
    glow(c, x, y, 600 * fl, (255, 170, 80), .25 * a)
@effect("vignette_strong", "ขอบมืดหนัก", ["light", "mood"])
def _(c, t, a, **_):
    g = cairo.RadialGradient(W / 2, H / 2, H * .27, W / 2, H / 2, W * .52)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .9 * a); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()

# ================================================================ horror (16)
@effect("heartbeat_vignette", "ขอบจอเต้นตามหัวใจ", ["horror", "tension"])
def _(c, t, a, bpm=110, **_):
    ph = (t * bpm / 60) % 1
    p = math.exp(-ph * 9) + .6 * math.exp(-max(0, ph - .22) * 9) * (ph > .22)
    g = cairo.RadialGradient(W / 2, H / 2, H * (.45 - .08 * p), W / 2, H / 2, W * .62)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .25, 0, 0, (.6 + .3 * p) * a); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
@effect("blood_drip", "เลือดไหลจากขอบจอ", ["horror", "gore"])
def _(c, t, a, **_):
    r = random.Random(3)
    for i in range(14):
        x = r.uniform(0, W); ln = r.uniform(60, 300) * clamp(t / 4 + r.uniform(0, .5)); w_ = r.uniform(8, 20)
        taper(c, [(x, -5), (x + 1, ln * .5), (x, ln)], w_, w_ * .6, (130, 10, 16), .9 * a)
        fill_ellipse(c, x, ln, w_ * .45, w_ * .55, (130, 10, 16), .9 * a)
@effect("static_noise", "สัญญาณรบกวน (ซ่า)", ["horror", "glitch", "tv"])
def _(c, t, a, **_):
    r = random.Random(int(t * 30))
    for i in range(900):
        x, y = r.uniform(0, W), r.uniform(0, H); v = r.randint(80, 255)
        c.rectangle(x, y, r.uniform(2, 8), 2); src(c, (v, v, v), .5 * a); c.fill()
@effect("glitch", "ภาพกระตุก/เพี้ยน", ["horror", "glitch"])
def _(c, t, a, **_):
    r = random.Random(int(t * 12))
    if r.random() < .5:
        return
    for i in range(8):
        y = r.uniform(0, H); hh = r.uniform(4, 30)
        c.rectangle(0, y, W, hh); src(c, ((255, 0, 80), (0, 255, 220), (255, 255, 255))[i % 3], .25 * a); c.fill()
@effect("dark_pulse", "มืดวูบเป็นจังหวะ", ["horror", "tension"])
def _(c, t, a, **_): src(c, (0, 0, 0), (.3 + .3 * math.sin(t * 2.2)) * a); c.paint()
@effect("shadow_pass", "เงาดำวิ่งผ่านจอ", ["horror", "jump"], dur=.8)
def _(c, t, u, a, **_):
    x = -400 + u * (W + 800)
    for i, w_ in enumerate((400, 300, 220)):
        fill_ellipse(c, x, H * .5, w_, H * .7, (0, 0, 0), .4 * a)
@effect("eyes_glow_dark", "ดวงตาเรืองแสงในมืด", ["horror", "positional"])
def _(c, t, a, x=None, y=None, col=(255, 60, 60), **_):
    x = x or 960; y = y or 400
    bl = blink_curve(t, 4, 3.5)
    for d in (-24, 24):
        glow(c, x + d, y, 60, col, .4 * a)
        fill_ellipse(c, x + d, y, 12, 6 * (1 - bl * .9), col, a)
@effect("hand_shadow_wall", "เงามือบนผนัง", ["horror", "shadow"])
def _(c, t, a, **_):
    x = 1300 + math.sin(t * .6) * 30
    fill_ellipse(c, x, 400, 70, 90, (0, 0, 0), .55 * a)
    for i, ang in enumerate((-.7, -.35, 0, .35)):
        taper(c, [(x + math.sin(ang) * 50, 340), (x + math.sin(ang) * 120, 160 + abs(ang) * 60)], 30, 18, (0, 0, 0), .55 * a)
@effect("chromatic_split", "ภาพแยกสี (มึนงง)", ["horror", "dizzy"])
def _(c, t, a, **_):
    for dx, col in ((-146, (252, 58, 77)), (146, (42, 188, 234))):
        g = cairo.RadialGradient(W / 2 + dx, H / 2, H * .3, W / 2 + dx, H / 2, W * .6)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, *C(col, .18 * a)); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
@effect("ghost_afterimage", "ภาพซ้อนหลอน", ["horror"])
def _(c, t, a, **_):
    for i in range(3):
        fill_ellipse(c, 960 + math.sin(t + i) * 200, 400, 120, 260, (230, 240, 236), .05 * a)
@effect("whisper_text", "ตัวหนังสือกระซิบลอย", ["horror", "text", "positional"])
def _(c, t, a, x=None, y=None, text="...", **_):
    x = x or 960; y = y or 300
    for i in range(3):
        v = (t * .3 + i / 3) % 1
        c.save(); c.translate(x + math.sin(t + i) * 80, y - v * 120); src(c, (220, 230, 224), .5 * a * (1 - v))
        c.select_font_face("Tahoma"); c.set_font_size(30); c.move_to(0, 0); c.show_text(text); c.restore()
@effect("sacred_circle", "วงสายสิญจน์เรืองแสง", ["spiritual", "magic", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 680
    for w_, al in ((14, .08), (8, .14), (3, .6)):
        c.save(); c.translate(x, y); c.scale(380, 80); c.arc(0, 0, 1, 0, TAU); c.restore()
        src(c, (255, 250, 220), al * a * (.8 + .2 * math.sin(t * 3))); c.set_line_width(w_); c.stroke()
@effect("possession_aura", "รัศมีถูกสิง (ควันดำรอบตัว)", ["horror", "magic", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 500
    for i in range(14):
        v = (t * .5 + i / 14) % 1; ang = i / 14 * TAU + t * .3
        vapor(c,x+math.cos(ang)*(120+v*60),y+math.sin(ang)*220-v*100,
              40+v*58,66+v*83,ang*.3+v,i,(18,15,28),.74*a*math.sin(math.pi*v))
@effect("screen_crack", "จอแตก", ["horror", "impact"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 1100; y = y or 350
    r = random.Random(4)
    for i in range(12):
        ang = i / 12 * TAU + r.uniform(-.2, .2); ln = r.uniform(200, 700)
        pts = [(x, y)]
        for j in range(4):
            pts.append((pts[-1][0] + math.cos(ang + r.uniform(-.3, .3)) * ln / 4, pts[-1][1] + math.sin(ang + r.uniform(-.3, .3)) * ln / 4))
        ink.stroke(c,pts,ink.INK,7,.8*a)
        round_line(c,pts,(240,246,250),2,.86*a)
        for j in (1,2):
            xx,yy=pts[j]
            theta=ang+.56*(-1)**j
            ink.stroke(c,[(xx,yy),(xx+42*math.cos(theta),yy+42*math.sin(theta)),(xx+86*math.cos(theta+.22),yy+86*math.sin(theta+.22))],ink.PAPER,3,a)
@effect("tv_scanlines", "เส้นสแกนจอทีวีเก่า", ["retro", "tv", "camera"])
def _(c, t, a, **_):
    for y in range(0, H, 4):
        c.rectangle(0, y, W, 1.5); src(c, (0, 0, 0), .25 * a); c.fill()
    yy = (t * 120) % H
    c.rectangle(0, yy, W, 30); src(c, (255, 255, 255), .05 * a); c.fill()
@effect("jumpscare_zoom", "ซูมพุ่ง (ใช้คู่กับกล้อง)", ["horror", "jump"], dur=.5)
def _(c, t, u, a, **_):
    g = cairo.RadialGradient(W / 2, H / 2, 0, W / 2, H / 2, W * .6)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .8 * a * (1 - u)); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()

# ================================================================ transitions (12) - use u 0..1
@effect("fade_black", "เฟดดำ", ["transition"], dur=1.0)
def _(c, t, u, a, **_): src(c, (0, 0, 0), smooth(u) * a); c.paint()
@effect("fade_from_black", "เฟดจากดำ", ["transition"], dur=1.0)
def _(c, t, u, a, **_): src(c, (0, 0, 0), (1 - smooth(u)) * a); c.paint()
@effect("fade_white", "เฟดขาว", ["transition", "memory"], dur=1.0)
def _(c, t, u, a, **_): src(c, (255, 255, 255), smooth(u) * a); c.paint()
@effect("dip_black", "จุ่มดำแล้วกลับ", ["transition"], dur=1.0)
def _(c, t, u, a, **_): src(c, (0, 0, 0), math.sin(math.pi * u) * a); c.paint()
@effect("wipe_left", "ปาดจอไปซ้าย", ["transition"], dur=.6)
def _(c, t, u, a, **_): ink.wipe(c,u,a,-1)
@effect("wipe_right", "ปาดจอไปขวา", ["transition"], dur=.6)
def _(c, t, u, a, **_): ink.wipe(c,u,a,1)
@effect("iris_close", "วงกลมปิด", ["transition", "comic"], dur=.8)
def _(c, t, u, a, x=None, y=None, **_):
    x = x or W / 2; y = y or H / 2
    c.rectangle(0, 0, W, H); c.arc_negative(x, y, max(1, (1 - smooth(u)) * W * .7), 0, -TAU); src(c, (0, 0, 0), a); c.fill()
@effect("iris_open", "วงกลมเปิด", ["transition", "comic"], dur=.8)
def _(c, t, u, a, x=None, y=None, **_):
    x = x or W / 2; y = y or H / 2
    c.rectangle(0, 0, W, H); c.arc_negative(x, y, max(1, smooth(u) * W * .7), 0, -TAU); src(c, (0, 0, 0), a); c.fill()
@effect("blur_edges_dream", "ขอบฝันเบลอขาว", ["transition", "memory", "dream"])
def _(c, t, a, **_):
    g = cairo.RadialGradient(W / 2, H / 2, H * .3, W / 2, H / 2, W * .6)
    g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.55,1,.83,.65,.18*a); g.add_color_stop_rgba(1, 1, .97, .9, .88 * a); c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
@effect("bars_in", "แถบดำเลื่อนเข้า (โหมดภาพยนตร์)", ["transition", "cinema"], dur=1.0)
def _(c, t, u, a, **_):
    hh = 90 * smooth(u)
    c.rectangle(0, 0, W, hh); c.rectangle(0, H - hh, W, hh); src(c, (0, 0, 0), a); c.fill()
@effect("flash_cut", "ตัดฉับขาววาบ", ["transition", "shock"], dur=.25)
def _(c, t, u, a, **_): src(c, (255, 255, 255), (1 - u) * .9 * a); c.paint()
@effect("smoke_wipe", "ควันปาดเปลี่ยนฉาก", ["transition", "magic"], dur=1.2)
def _(c, t, u, a, **_):
    for i in range(18):
        x = -300 + (u * 1.6 - i * .02) * (W + 600); y = (i % 6) * 150 + 30
        vapor(c,x,y,369,276,i*.36-u,i,(231,234,229),a*math.sin(math.pi*clamp(u)))

# ================================================================ text & comic marks (14)  (positional)
def _thai_label(c, text, x, y, size, col, key, a=1.0, box=None):
    from .core import text_surface
    s, g, w_, h_ = text_surface(text, size, "Leelawadee UI", col, key=key)
    if s is None:
        return
    if box:
        c.rectangle(x - w_ / 2 - 10, y - h_ / 2 - 4, w_ + 20, h_ + 8); src(c, box, .65 * a); c.fill()
    c.set_source_surface(s, x - w_ / 2, y - h_ / 2); c.paint_with_alpha(a)

# ---- film title captions (location / time): no boxes, bundled Prompt font, animated reveal
_TITLE_POS = {  # pos -> (x, y of the main line's vertical centre, align)
    "top_left": (120, 118, "left"), "bottom_left": (120, 640, "left"),
    "top_right": (W - 120, 118, "right"), "bottom_right": (W - 120, 640, "right"),
    "center": (W / 2, H * .40, "center"),
}

@lru_cache(maxsize=96)
def _title_glyphs(text, size, font, col):
    """-> (text surface, shadow surface, width, height, pad) or None. Line box is fixed by size,
    so lines with and without Thai upper marks share the same vertical centre (h / 2)."""
    key = "ttl_" + hashlib.sha256(f"{font}\0{size}\0{text}".encode("utf-8")).hexdigest()[:20]
    w = int(size * (len(text) * .66 + 2)) + 160; h = int(size * 2.4)
    m = text_mask([(text, font, size, 60, h // 2, False, "")], w, h, key, fontsdir=SKILL_FONT_DIR)
    xs = np.nonzero(m.max(0) > .03)[0]
    if not len(xs):
        return None
    pad = 26
    y0 = max(0, int(h / 2 - size * .85) - pad); y1 = min(h, int(h / 2 + size * .85) + pad)
    m = np.ascontiguousarray(m[y0:y1, max(0, xs.min() - pad):xs.max() + pad])
    shadow = blurred_surface(np.clip(m * 1.6, 0, 1), max(4, size * .12), (0, 0, 0))
    return np_surface(col, m), shadow, m.shape[1], m.shape[0], pad

def _paint_wipe(c, surf, x0, y0, w, prog, alpha, soft=90):
    """Paint surf at (x0, y0) revealed left->right with a soft edge (prog 0..1)."""
    if alpha <= 0 or prog <= 0:
        return
    edge = x0 + (w + soft) * prog
    g = cairo.LinearGradient(edge - soft, 0, edge, 0)
    g.add_color_stop_rgba(0, 0, 0, 0, alpha); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source_surface(surf, x0, y0); c.mask(g)

def _title_block(c, el, dur, a, main, sub, x, y, align, main_font, main_size,
                 col=(250, 246, 236), accent=(232, 190, 120), sub_col=(226, 222, 212)):
    """Cinematic caption: main line + thin accent rule + optional small sub line, with soft scrim."""
    out = 1 - ramp(el, dur - .7, dur)
    if a * out <= 0 or el < 0:
        return
    g_main = _title_glyphs(main, main_size, main_font, col)
    if g_main is None:
        return
    sub_size = max(30, int(main_size * .44))
    g_sub = _title_glyphs(sub, sub_size, "Prompt Regular", sub_col) if sub else None
    ms, msh, mw, mh, mp = g_main
    ink_w = mw - 2 * mp
    sc = min(1.0, (W - 240) / max(1, ink_w))
    rule = min(150, max(60, ink_w * .22))
    sub_w = (g_sub[2] - 2 * g_sub[4]) if g_sub else 0
    row2 = rule + (24 + sub_w if g_sub else 0)
    block_w = max(ink_w * sc, row2)
    left = {"left": x, "center": x - block_w / 2, "right": x - block_w}[align]
    left = clamp(left, 60, W - 60 - block_w)
    cx = left + block_w / 2
    drift = (1 - out) * -8
    y2 = y + main_size * sc * .78 + drift

    # soft scrim: an unbounded dark falloff that keeps light skies readable without a visible box
    sa = .5 * a * ramp(el, 0, .6) * out
    if sa > 0:
        c.save(); c.translate(cx, y + main_size * .35); c.scale(block_w * .5 + 300, main_size * 1.35 + 110)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
        g.add_color_stop_rgba(0, 0, 0, 0, sa); g.add_color_stop_rgba(.5, 0, 0, 0, sa * .6)
        g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.set_source(g); c.arc(0, 0, 1, 0, TAU); c.fill(); c.restore()

    # main line: rises 18px and wipes in
    rv = ease_out((el - .1) / .95); rise = (1 - ease_out((el - .1) / 1.1)) * 18
    mx = {"left": left, "center": cx - ink_w * sc / 2, "right": left + block_w - ink_w * sc}[align]
    c.save(); c.translate(mx, y + rise + drift); c.scale(sc, sc); c.translate(-mp, -mh / 2)
    _paint_wipe(c, msh, mp, 4, ink_w, rv, .75 * a * out)
    _paint_wipe(c, ms, mp, 0, ink_w, rv, a * out)
    c.restore()

    # accent rule grows, then the sub line slides in next to it
    gr = ease_out((el - .45) / .7)
    sub_a = a * out * ramp(el, .75, 1.3); slide = (1 - ease_out((el - .75) / .8)) * 14
    if align == "center":
        segs = [(cx - sub_w / 2 - 22 - rule * gr, rule * gr), (cx + sub_w / 2 + 22, rule * gr)] if g_sub \
            else [(cx - rule * gr, rule * 2 * gr)]
        sx = cx - sub_w / 2
    elif align == "right":
        segs = [(left + block_w - rule * gr, rule * gr)]
        sx = left + block_w - rule - 24 - sub_w - slide
    else:
        segs = [(left, rule * gr)]
        sx = left + rule + 24 + slide
    for x0, ln in segs:
        if ln > .5:
            c.rectangle(x0, y2 + 1.5, ln, 2.6); src(c, (0, 0, 0), .35 * a * out); c.fill()
            c.rectangle(x0, y2 - 1.3, ln, 2.6); src(c, accent, .95 * a * out); c.fill()
    if g_sub and sub_a > 0:
        ss, ssh, sw, sh, sp = g_sub
        c.set_source_surface(ssh, sx - sp, y2 - sh / 2 + 2); c.paint_with_alpha(.7 * sub_a)
        c.set_source_surface(ss, sx - sp, y2 - sh / 2); c.paint_with_alpha(sub_a)

def _caption(c, t, u, a, dur, text, sub, x, y, pos, default_pos, font, size, accent):
    px, py, align = _TITLE_POS.get(pos or default_pos, _TITLE_POS[default_pos])
    _title_block(c, u * dur, dur, a, text, sub, px if x is None else x, py if y is None else y,
                 align, font, size, accent=accent)

@effect("location_label", "ชื่อสถานที่ (ไตเติลแบบหนัง)", ["text", "ui"], dur=4.0)
def _(c, t, u, a, dur, text="หมู่บ้าน", sub=None, x=None, y=None, pos=None,
      accent=(232, 190, 120), **_):
    _caption(c, t, u, a, dur, text, sub, x, y, pos, "top_left", "Prompt SemiBold", 96, accent)
@effect("time_label", "ป้ายบอกเวลา (ไตเติลแบบหนัง)", ["text", "ui"], dur=3.5)
def _(c, t, u, a, dur, text="02:13 น.", sub=None, x=None, y=None, pos=None,
      accent=(214, 120, 96), **_):
    _caption(c, t, u, a, dur, text, sub, x, y, pos, "top_right", "Prompt Medium", 80, accent)
@effect("chapter_card", "การ์ดบท (ตัวหนังสือกลางจอ)", ["text", "title"], dur=3.0)
def _(c, t, u, a, text="บทที่ 1", **_):
    src(c, (0, 0, 0), .7 * a * pulse(u, 0, 1, .2)); c.paint()
    _thai_label(c, text, W / 2, H / 2, 80, (240, 236, 226), "chap_" + str(abs(hash(text)) % 10 ** 8), a * pulse(u, .05, .95, .2))
@effect("speech_bubble", "บอลลูนคำพูด", ["comic", "text", "positional"])
def _(c, t, a, x=None, y=None, text="!", **_):
    x = x or 960; y = y or 250
    P = Pen(c, (1, 1, 1), ol=3)
    P.ol=5
    y+=4*math.sin(2.36*t)
    P.curve([(x-109,y-30),(x-66,y-55),(x+53,y-57),(x+113,y-27),(x+118,y+18),
             (x+68,y+52),(x+7,y+56),(x-55,y+93),(x-35,y+53),(x-104,y+34),(x-121,y)],
            (251,246,225),True,a=a,tension=.65)
    _thai_label(c, text, x, y, 44, (20, 20, 24), "bub_" + str(abs(hash(text)) % 10 ** 8), a)
@effect("thought_bubble", "บอลลูนความคิด", ["comic", "text", "positional"])
def _(c, t, a, x=None, y=None, text="...", **_):
    x = x or 960; y = y or 250
    P = Pen(c, (1, 1, 1), ol=3)
    for i, (dx, r_) in enumerate(((-30, 30), (-60, 18), (-80, 10))):
        P.circ(x + dx, y + 80 + i * 30, r_, (255, 255, 255), True, a=a)
    for i in range(8):
        ang = i / 8 * TAU
        P.circ(x + math.cos(ang) * 100, y + math.sin(ang) * 45, 42, (255, 255, 255), True, a=a)
    P.ell(x, y, 110, 55, (255, 255, 255), False, a=a)
    _thai_label(c, text, x, y, 40, (20, 20, 24), "th_" + str(abs(hash(text)) % 10 ** 8), a)
@effect("exclamation", "เครื่องหมาย ! เหนือหัว", ["comic", "positional"], dur=.8)
def _(c, t, u, a, x=None, y=None, **_):
    x = x or 960; y = y or 200
    s = 1 + .4 * math.sin(math.pi * clamp(u * 2)) * (u < .5)
    c.translate(x, y); c.scale(s, s)
    P = Pen(c, (1, 1, 1), ol=3)
    P.poly([(-12, -70), (12, -70), (6, 10), (-6, 10)], (230, 50, 50), True, a=a); P.circ(0, 32, 11, (230, 50, 50), True, a=a)
@effect("question_mark", "เครื่องหมาย ? เหนือหัว", ["comic", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 200
    c.translate(x, y + math.sin(t * 3) * 6)
    c.arc(0, -40, 26, math.pi * 1.1, math.pi * 2.3); src(c, (240, 200, 60), a); c.set_line_width(12); c.stroke()
    round_line(c, [(10, -20), (0, 8)], (240, 200, 60), 12, a); fill_ellipse(c, 0, 32, 8, 8, (240, 200, 60), a)
@effect("sweat_marks", "ขีดเหงื่อตก (การ์ตูน)", ["comic", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 250
    for i in range(3):
        sweat_drop(c, x + 60 + i * 26, y - 20 + i * 20 + math.sin(t * 6 + i) * 4, 14, (1, 1, 1), a)
@effect("anger_vein", "สัญลักษณ์โกรธ", ["comic", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 220
    s = 1 + .1 * math.sin(t * 10)
    for ang in (0, 1.57, 3.14, 4.71):
        c.save(); c.translate(x, y); c.rotate(ang + .78); c.scale(s, s)
        c.arc(22, 0, 18, 2.2, 4.1); src(c, (220, 40, 40), a); c.set_line_width(8); c.stroke(); c.restore()
@effect("hearts_float", "หัวใจลอย", ["comic", "love", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 260
    for i in range(5):
        v = (t * .5 + i / 5) % 1
        hx, hy = x + math.sin(t * 2 + i) * 50, y - v * 160
        c.save(); c.translate(hx, hy); c.scale(18, 18)
        c.move_to(0, .9); c.curve_to(-1.1, .1, -1.0, -.9, -.4, -.9); c.curve_to(-.1, -.9, 0, -.6, 0, -.45)
        c.curve_to(0, -.6, .1, -.9, .45, -.9); c.curve_to(1.0, -.9, 1.1, .1, 0, .9); c.restore()
        src(c, (240, 80, 110), a * (1 - v)); c.fill()
@effect("zzz_sleep", "Zzz หลับ", ["comic", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 260
    for i in range(3):
        v = (t * .4 + i / 3) % 1; s = 20 + v * 20
        c.save(); c.translate(x + v * 60, y - v * 120)
        round_line(c, [(-s / 2, -s / 2), (s / 2, -s / 2), (-s / 2, s / 2), (s / 2, s / 2)], (230, 236, 250), 5, a * (1 - v)); c.restore()
@effect("music_notes", "โน้ตดนตรีลอย", ["comic", "happy", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 260
    for i in range(3):
        v = (t * .45 + i / 3) % 1
        nx, ny = x + math.sin(t * 2 + i) * 60 + v * 40, y - v * 150
        fill_ellipse(c, nx, ny, 12, 9, (40, 40, 44), a * (1 - v)); round_line(c, [(nx + 10, ny), (nx + 10, ny - 40), (nx + 28, ny - 32)], (40, 40, 44), 4, a * (1 - v))
@effect("speed_lines", "เส้นความเร็ว", ["comic", "action"])
def _(c, t, a, **_):
    ink.streaks(c,t,a)
@effect("impact_burst", "ระเบิดกระแทก (ปัง!)", ["comic", "action", "positional"], dur=.5)
def _(c, t, u, a, x=None, y=None, **_):
    x = x or 960; y = y or 400
    s = .4 + .8 * smooth(u * 2)
    pts = []
    for i in range(16):
        ang = i / 16 * TAU; rr = (160 if i % 2 else 80) * s
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    P = Pen(c, (1, 1, 1), ol=4)
    P.poly(pts, (255, 220, 80), True, a=a * (1 - u * .6))

# ================================================================ memory / retro (8)
@effect("sepia_overlay", "โทนซีเปีย (ทับภาพ)", ["memory", "tint"])
def _(c, t, a, **_):
    c.set_operator(cairo.OPERATOR_MULTIPLY); src(c, (238, 205, 166), a); c.paint()
    c.set_operator(cairo.OPERATOR_OVER);ink.grade(c,(221,166,87),(81,44,26),.48*a)
@effect("film_scratches", "รอยขีดข่วนฟิล์มเก่า", ["memory", "retro"])
def _(c, t, a, **_):
    r = random.Random(139)
    for i in range(4):
        v=(t*r.uniform(.6,1.2)+r.random())%1
        x=r.uniform(0,W)+14*math.sin(t*.8+i)
        smooth_line(c,[(x,0),(x+3,240),(x-2,510),(x+4,H)],(237,220,187),
                    r.uniform(1,2),.32*a*max(0,math.sin(TAU*v)))
    r.seed(int(t*12))
    for i in range(10):
        fill_ellipse(c, r.uniform(0, W), r.uniform(0, H), r.uniform(1, 3), r.uniform(1, 3), (30, 26, 20), .6 * a)
@effect("film_flicker", "ฟิล์มกะพริบ", ["memory", "retro"])
def _(c, t, a, **_):
    r = random.Random(int(t * 24)); src(c, (255, 240, 210) if r.random() > .5 else (0, 0, 0), .06 * a); c.paint()
@effect("oval_vignette", "กรอบวงรีภาพเก่า", ["memory", "frame"])
def _(c, t, a, **_):
    c.rectangle(0, 0, W, H); c.save(); c.translate(W / 2, H / 2); c.scale(W * .48, H * .48); c.arc_negative(0, 0, 1, 0, -TAU); c.restore()
    src(c, (30, 22, 14), .85 * a); c.fill()
@effect("polaroid_frame", "กรอบรูปโพลารอยด์", ["memory", "frame"])
def _(c, t, a, **_):
    c.rectangle(0, 0, W, H); c.rectangle(300, 60, W - 600, H - 200); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); src(c, (240, 236, 226), a); c.fill()
@effect("light_leak", "แสงรั่วฟิล์ม", ["memory", "retro"])
def _(c, t, a, **_):
    x = W * (.2 + .6 * (.5 + .5 * math.sin(t * .3)))
    c.set_operator(cairo.OPERATOR_ADD); glow(c, x, 0, 700, (255, 120, 60), .25 * a)
@effect("rec_camera", "หน้าจอกล้องอัด REC", ["ui", "camera", "found-footage"])
def _(c, t, a, **_):
    if int(t * 2) % 2:
        fill_ellipse(c, 90, 80, 16, 16, (230, 30, 30), a)
    for (x0, y0, dx, dy) in ((40, 30, 1, 1), (W - 40, 30, -1, 1), (40, H - 30, 1, -1), (W - 40, H - 30, -1, -1)):
        round_line(c, [(x0, y0 + dy * 60), (x0, y0), (x0 + dx * 60, y0)], (255, 255, 255), 4, .8 * a)
    c.select_font_face("Tahoma"); c.set_font_size(36); src(c, (255, 255, 255), .85 * a); c.move_to(120, 94); c.show_text("REC")
    c.move_to(W - 300, H - 50); c.show_text("%02d:%02d:%02d" % (int(t // 3600), int(t // 60 % 60), int(t % 60)))
@effect("cctv", "ภาพกล้องวงจรปิด", ["ui", "camera"])
def _(c, t, a, **_):
    c.set_operator(cairo.OPERATOR_MULTIPLY); src(c, (190, 200, 190), a); c.paint(); c.set_operator(cairo.OPERATOR_OVER)
    for y in range(0, H, 3):
        c.rectangle(0, y, W, 1); src(c, (0, 0, 0), .2 * a); c.fill()
    for dx,dy in ((1,1),(-1,1),(-1,-1),(1,-1)):
        xx=960+dx*886;yy=400+dy*320
        round_line(c,[(xx-dx*60,yy),(xx,yy),(xx,yy-dy*48)],ink.PAPER,4,.7*a)
    fill_ellipse(c,1810,48,10,10,(245,71,56),a*(.56+.36*math.cos(t*5)))
    c.select_font_face("Tahoma"); c.set_font_size(30); src(c, (255, 255, 255), .8 * a); c.move_to(40, 60); c.show_text("CAM 02")

# ================================================================ magic / spiritual (10)
@effect("aura_gold", "รัศมีทองศักดิ์สิทธิ์", ["magic", "spiritual", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 400
    c.set_operator(cairo.OPERATOR_ADD)
    glow(c, x, y, 300 + 20 * math.sin(t * 2), (255, 210, 120), .35 * a)
    for i in range(12):
        ang = i / 12 * TAU + t * .3
        round_line(c, [(x + math.cos(ang) * 120, y + math.sin(ang) * 120), (x + math.cos(ang) * 260, y + math.sin(ang) * 260)], (255, 230, 160), 4, .25 * a)
@effect("energy_orb", "ลูกพลังงาน", ["magic", "positional"])
def _(c, t, a, x=None, y=None, col=(120, 200, 255), **_):
    x = x or 960; y = y or 400
    radius=33+3*math.sin(t*4)
    glow(c,x,y,160,col,.58*a)
    for i in range(3):
        c.save();c.translate(x,y);c.rotate(t*.64+i*2.1);c.scale(1,.46)
        c.arc(0,0,radius*(1.3+i*.27),t+i,t+i+4.1);c.restore()
        src(c,mix(col,(246,244,216),i*.17),a*.77);c.set_line_width(2.8);c.stroke()
    glow(c,x,y,radius*1.32,col,a);glow(c,x-4,y-4,radius*.78,(246,251,241),a)
@effect("sparkles", "ประกายระยิบ", ["magic", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 400
    r = random.Random(8)
    for i in range(20):
        ph = r.uniform(0, TAU); px, py = x + r.uniform(-200, 200), y + r.uniform(-200, 200)
        s = 6 + 10 * max(0, math.sin(t * 3 + ph))
        round_line(c, [(px - s, py), (px + s, py)], (255, 250, 220), 2, a); round_line(c, [(px, py - s), (px, py + s)], (255, 250, 220), 2, a)
@effect("smoke_puff", "ควันพวยพุ่ง (ปรากฏ/หายตัว)", ["magic", "positional"], dur=1.2)
def _(c, t, u, a, x=None, y=None, **_):
    x = x or 960; y = y or 500
    r = random.Random(3)
    for i in range(16):
        ang = r.uniform(0, TAU); d = smooth(u) * r.uniform(80, 220)
        vapor(c,x+math.cos(ang)*d,y+math.sin(ang)*d*.64-u*94,
              65+u*89,49+u*76,ang+u*.64,i,(226,228,221),a*(1-u))
@effect("talisman_burn", "ยันต์ลุกไหม้", ["magic", "spiritual", "positional"], dur=2.0)
def _(c, t, u, a, x=None, y=None, **_):
    x = x or 960; y = y or 400
    c.rectangle(x - 50, y - 120 + 240 * u, 100, 240 * (1 - u)); src(c, (230, 200, 80), a); c.fill()
    P = Pen(c, (1, 1, 1))
    for i in range(4):
        P.flame(x - 40 + i * 27, y - 120 + 240 * u, 18, t + i, a)
@effect("ripple", "คลื่นวงน้ำ/คลื่นพลัง", ["magic", "water", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 600
    for i in range(3):
        v = (t * .6 + i / 3) % 1
        c.save(); c.translate(x, y); c.scale(1, .3); c.arc(0, 0, v * 400, 0, TAU); c.restore()
        src(c, (220, 240, 255), .6 * a * (1 - v)); c.set_line_width(3); c.stroke()
@effect("spirit_wisps", "ดวงวิญญาณลอยรอบ", ["magic", "spiritual", "horror"])
def _(c, t, a, **_):
    for i in range(6):
        ph = i / 6 * TAU
        x = 960 + math.cos(t * .5 + ph) * 600; y = 400 + math.sin(t * .7 + ph) * 200
        glow(c, x, y, 80, (150, 220, 255), .35 * a); fill_ellipse(c, x, y, 7, 7, (240, 250, 255), a)
@effect("green_wisp_screen", "แสงไฟเขียวลอยผ่าน (กระสือ)", ["magic", "horror", "thai"])
def _(c, t, a, **_):
    x = 2100 - (t * 120) % 2400; y = 420 + math.sin(t * 1.3) * 30
    c.set_operator(cairo.OPERATOR_ADD); glow(c, x, y + 60, 360, (40, 140, 70), .3 * a)
    c.set_operator(cairo.OPERATOR_OVER); glow(c, x, y, 90, (180, 255, 190), .55 * a); fill_ellipse(c, x, y, 10, 10, (235, 255, 230), a)
@effect("halo_light_beam", "ลำแสงสวรรค์ลงตัว", ["magic", "spiritual", "positional"])
def _(c, t, a, x=None, **_):
    x = x or 960
    c.set_operator(cairo.OPERATOR_ADD)
    g = cairo.LinearGradient(x - 160, 0, x + 160, 0)
    g.add_color_stop_rgba(0, 1, .95, .8, 0); g.add_color_stop_rgba(.5, 1, .95, .8, .3 * a); g.add_color_stop_rgba(1, 1, .95, .8, 0)
    c.rectangle(x - 160, 0, 320, H); c.set_source(g); c.fill()
    ink.shafts(c,x,t,a,False)
@effect("dark_portal", "ช่องมิติมืด", ["magic", "horror", "positional"])
def _(c, t, a, x=None, y=None, **_):
    x = x or 960; y = y or 420
    for i in range(6):
        c.save(); c.translate(x, y); c.rotate(t * .5 + i * .5); c.scale(1, .6)
        c.arc(0, 0, 60 + i * 30, 0, TAU * .8); c.restore(); src(c, (120, 40, 160), .4 * a); c.set_line_width(8); c.stroke()
    fill_ellipse(c, x, y, 70, 45, (6, 0, 10), a)

# ================================================================ nature / sky (8)
@effect("shooting_star", "ดาวตก", ["nature", "night", "sky"], dur=1.2)
def _(c, t, u, a, **_):
    x = 300 + u * 1200; y = 80 + u * 300
    taper(c, [(x - 220, y - 55), (x, y)], 1, 5, (240, 246, 255), a * (1 - abs(u - .5) * 1.6))
@effect("birds_cross", "ฝูงนกบินผ่าน", ["nature", "sky"])
def _(c, t, a, **_):
    r = random.Random(4)
    for i in range(9):
        bx = 2100 - (t * 140 + r.uniform(0, 400)) % 2600; by = r.uniform(80, 300) + math.sin(t + i) * 8
        f = math.sin(t * 8 + i); s = r.uniform(8, 14)
        round_line(c, [(bx - s, by - f * s * .6), (bx, by), (bx + s, by - f * s * .6)], (30, 24, 28), 3, a)
@effect("clouds_drift", "เมฆเคลื่อนช้า", ["nature", "sky"])
def _(c, t, a, **_):
    r = random.Random(6)
    for i in range(5):
        x = (r.uniform(0, W) + t * 15 * r.uniform(.5, 1.5)) % (W + 600) - 300; y = r.uniform(40, 220)
        for dx, dy, rr in ((-60, 10, 50), (0, -10, 70), (70, 5, 55)):
            vapor(c,x+dx,y+dy,rr*1.9,rr*.85,.03,i,(226,231,233),.76*a)
@effect("fireworks", "พลุ", ["festival", "night", "sky"])
def _(c, t, a, **_):
    for i, (x, y, col) in enumerate(((500, 200, (255, 120, 120)), (1300, 150, (120, 220, 255)), (900, 260, (255, 230, 120)))):
        v = (t * .5 + i * .33) % 1
        for j in range(20):
            ang = j / 20 * TAU
            ang+=.07*math.sin(j*12+i)
            speed=170+58*math.sin(j*7.1+i)
            def path(q):
                reach=speed*(1-math.exp(-2*q))
                return x+math.cos(ang)*reach,y+math.sin(ang)*reach+q*q*103
            pts=[path(max(0,v-d)) for d in (.128,.076,.032,0)]
            taper(c,pts,.6,3.6,col,a*(1-v))
            xx,yy=pts[-1];glow(c,xx,yy,10,col,.65*a*(1-v))
            fill_ellipse(c,xx,yy,2.3,2.3,mix(col,(255,250,218),.68),a*(1-v))
@effect("sky_lanterns_rise", "โคมลอยขึ้นฟ้า", ["festival", "night", "sky"])
def _(c, t, a, **_):
    r = random.Random(12)
    for i in range(14):
        x = r.uniform(0, W) + math.sin(t * .3 + i) * 30; y = (r.uniform(0, H) - t * 25 * r.uniform(.6, 1.2)) % (H + 100) - 50
        s = r.uniform(8, 18)
        glow(c, x, y, s * 4, (255, 170, 90), .4 * a); fill_ellipse(c, x, y, s * .7, s, (255, 200, 130), a)
@effect("waves_foam", "ฟองคลื่น", ["nature", "sea"])
def _(c, t, a, y=None, **_):
    y = y or 620
    for i in range(3):
        off = math.sin(t * .8 + i) * 20
        pts = [(x, y + i * 20 + off + 8 * math.sin(x / 120 + t + i)) for x in range(-50, W + 60, 40)]
        smooth_line(c, pts, (240, 250, 250), 4, .5 * a)
_gap = {}
@effect("peek_floor_gap", "มองลอดร่องกระดาน (POV แอบมอง)", ["pov", "horror", "frame"])
def _(c, t, a, y0=250, y1=560, **_):
    key = (int(y0), int(y1))
    if key not in _gap:
        yy = np.arange(H)[:, None].astype(np.float32); xx = np.arange(W)[None, :].astype(np.float32)
        e0 = y0 + 14 * np.sin(xx / 70) + 8 * np.sin(xx / 23); e1 = y1 + 12 * np.sin(xx / 90 + 1) + 7 * np.sin(xx / 31)
        inside = np.clip(np.minimum(yy - e0, yy * 0 + e1 - yy) / 5, 0, 1)
        n = fbm(W // 2, H // 2, 30, 3, 401)
        n = np.kron(n, np.ones((2, 2), np.float32))[:H, :W]
        gl = (np.sin(xx / 9 + 3 * n) * .5 + .5) ** 3
        rgb = np.stack([16 + 18 * n + 10 * gl, 11 + 12 * n + 6 * gl, 8 + 8 * n + 4 * gl], -1) / 255
        rim = np.clip(1 - np.minimum(np.abs(yy - e0), np.abs(yy - e1)) / 10, 0, 1)
        rgb = np.clip(rgb + rim[..., None] * np.array([.10, .16, .11]), 0, 1)
        _gap[key] = np_surface(rgb.astype(np.float32), 1 - inside)
    c.set_source_surface(_gap[key], 0, math.sin(t * .8) * 3); c.paint_with_alpha(a)
@effect("sunrise_glow", "แสงอรุณขึ้น", ["nature", "sky", "morning"], dur=6.0)
def _(c, t, u, a, **_):
    glow(c, 960, H, 1400 * smooth(u), (255, 190, 120), .45 * a)

def _particle_cue(form,label,palette,thai,col,accent):
    @effect(f"{form}_{palette}",f"{label} — {thai}",["magic","positional",form,palette],dur=1.8)
    def paint(c,t,u,a,x=None,y=None,**kw):
        if not 0<u<1 or a<=0: return
        x=W*.5 if x is None else x;y=H*.5 if y is None else y
        alpha=a*math.sin(math.pi*u)**.7
        for i in range(24):
            ang=TAU*i/24+.071*math.sin(i*7+col[0]); z=(i*17%31)/31
            def path(v):
                if form=="pinwheel": r=(45+145*v)*(1-.38*z); theta=ang+v*3.7
                elif form=="halo": r=90+34*math.sin(math.pi*v)+9*z;theta=ang+v*.56
                elif form=="inrush": r=(1-v)**1.5*(210-65*z)+6;theta=ang+.8*v
                elif form=="bloom": r=(55+105*abs(math.cos(ang*3)))*math.sin(math.pi*v*.66);theta=ang+.12*v
                elif form=="fountain": return x+(z-.5)*280*v,y-550*v*(1-v)+56*z*v
                elif form=="weave": return x+(v-.5)*310+z*55,y+math.sin(ang+v*7)*42
                elif form=="cascade": return x+(z-.5)*230+12*math.sin(ang+v*4),y-120+(195+56*z)*v*v
                elif form=="updraft": return x+math.sin(ang+v*4)*(40+50*v),y+70-(145+90*z)*v
                elif form=="ripple_arc": return x+math.cos(ang)*(30+180*v),y+math.sin(ang)*(16+67*v)
                else: r=32+(185-75*z)*v;theta=ang
                return x+r*math.cos(theta),y+r*math.sin(theta)
            v=clamp((u-.125*z)/(1-.16*z))
            if not 0<v<1:continue
            v=1-(1-v)**1.34
            pigment=accent if i%4==0 else col
            tail=max(0,v-.105-.095*z)
            pts=[path(tail+(v-tail)*j/9) for j in range(10)]
            strength=alpha*min(1,v*10,(1-v)*9)
            ink.stroke(c,pts,mix(col,ink.INK,.44),9+9*z,strength*.7)
            ink.stroke(c,pts,pigment,6+8*z,strength)
            if i%3==0:ink.spark(c,*pts[-1],9+11*z,accent,strength,ang+v)
            else:fill_ellipse(c,*pts[-1],3+4*z,4+4*z,accent,strength)

for form,label in [("pinwheel","ประกายกังหัน"),("halo","วงแสงหมุน"),("inrush","แสงรวมศูนย์"),
                   ("bloom","ประกายกลีบดอก"),("fountain","สายแสงพุ่งโค้ง"),("weave","ริ้วแสงถัก"),
                   ("cascade","ประกายร่วง"),("updraft","ประกายลอยขึ้น"),("ripple_arc","วงกระเพื่อม"),
                   ("starburst","ประกายแผ่รัศมี")]:
    for palette,thai,col,accent in [
        ("amber","อำพัน",(247,169,69),(255,230,156)),("jade","หยก",(77,183,134),(200,240,167)),
        ("pearl","มุก",(229,223,209),(174,211,229)),("orchid","กล้วยไม้",(182,112,210),(252,193,220)),
        ("indigo","คราม",(92,112,205),(181,203,250)),("copper","ทองแดง",(202,108,73),(249,189,127)),
        ("rose","กุหลาบ",(224,109,143),(253,207,193)),("ice","น้ำแข็ง",(110,199,222),(226,250,255)),
        ("lime","ใบอ่อน",(155,191,68),(239,240,145)),("ember","ถ่านไฟ",(222,76,47),(254,176,75)),
    ]:
        _particle_cue(form,label,palette,thai,col,accent)
from .story_worlds import WORLDS
from .world_art import object_art

def _story_marker(world,theme,col,icon,mode,label):
    @effect(f"{world}_{mode}",f"{label} — {theme}",[world,"positional","story_marker"],dur=2.4)
    def paint(c,t,u,a,x=None,y=None,**kw):
        if u<=0 or u>=1 or a<=0:return
        x=W*.50 if x is None else x;y=H*.50 if y is None else y
        c.save();c.translate(x,y);c.push_group()
        size=1.16*(1-.36*math.exp(-u*11)*math.cos(u*22))
        c.scale(size,size);c.rotate(-.053+.027*math.sin(TAU*u))
        p=Pen(c,(1,1,1),ol=3)
        ink.marker(c,u,col,mode)
        c.save();c.translate(0,39);c.scale(99,99)
        object_art(Pen(c,(1,1,1),ol=.009),icon,col,t);c.restore()
        fg=mix(col,ink.INK,.64);v=1-(1-min(1,u*2))**3
        if mode=="scan":
            yy=-61+122*u;ink.stroke(c,[(-108+j*12,yy+3*math.sin(j*.35)) for j in range(19)],fg,9)
        elif mode=="lock":
            for sx in (-1,1):
                for sy in (-1,1):
                    dx=sx*(102-18*v);dy=sy*(82-18*v)
                    p.line([(dx-sx*20,dy),(dx,dy),(dx,dy-sy*17)],fg,4)
        elif mode=="progress":
            p.rect(-82,70,164,12,(57,61,62));p.rect(-80,72,160*u,8,fg,False)
        elif mode=="route":
            pts=[(-124,71),(-92,84),(-72,66),(-54,70)]
            p.line(pts,fg,3);p.circ(-124+70*u,74+9*math.sin(u*TAU),6,fg)
        elif mode=="confirmed":
            p.line([(52,38),(66,53),(69+28*v,53-38*v)],fg,8)
        elif mode=="question":
            c.translate(0,-8*math.sin(u*TAU))
            p.line([(64,-43),(68,-63),(91,-64),(98,-48),(80,-28),(79,-21)],fg,4,smooth_=True)
            p.circ(79,-12,4,fg)
        elif mode=="compare":
            for side in (-1,1):
                xx=side*(122-14*v);p.line([(xx,-31),(xx-side*16,0),(xx,31)],fg,5)
        elif mode=="countdown":
            for j in range(8):
                ang=j*TAU/8;p.circ(92*math.cos(ang),75*math.sin(ang),7,fg if j>=int(u*8) else (73,78,82))
        elif mode=="pin":
            p.poly([(-17,57),(0,93-7*math.sin(u*math.pi)),(17,57)],fg);p.ell(0,98,21,5,None,fg)
        else:
            for j in range(3):
                r=79+(j+u)*13;p.ell(0,0,r,r*.8,None,fg,a=.7-.17*j)
        c.pop_group_to_source();c.paint_with_alpha(a*min(1,u*9,(1-u)*8));c.restore()

from .hero_pack import worlds as hero_worlds
from .elemental_cues import elemental_cue

for world,(theme,col,icons,*_) in (*WORLDS.items(), *hero_worlds()):
    for j,(mode,label) in enumerate((("scan","กวาดตรวจ"),("lock","จับจุดสำคัญ"),("progress","แสดงความคืบหน้า"),
        ("route","แสดงเส้นทาง"),("confirmed","ยืนยันสำเร็จ"),("question","ตั้งข้อสงสัย"),("compare","เทียบสองด้าน"),
        ("countdown","นับถอยหลัง"),("pin","หมุดจุดหมาย"),("pulse","เรียกความสนใจ"))):
        if world in WORLDS:
            _story_marker(world,theme,col,icons.split()[j%2],mode,label)
        else:
            elemental_cue(effect,world,theme,col,mode,label)
from .visual_scores import install as _install_visual_scores
_install_visual_scores(REG, _thumb)
from .framing_fx import install as _install_framing
_install_framing(effect)
from .exp_effects import install as _install_exp
_install_exp(effect)
REG_COUNT = len(REG)
