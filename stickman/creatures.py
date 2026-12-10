# -*- coding: utf-8 -*-
"""100 creatures: 40 ghosts/spirits + 60 animals (NO tigers / big cats - copyright rule of this skill).

    from stickman.creatures import REG
    REG.draw(ctx, "dog_thai", x, y_ground, h, t=t, k=k, flip=False, walk=True, look=None)

Unit space: bottom-centre on the ground, height 1 = top of creature. Animals face RIGHT; flip=True faces left.
Common kwargs: walk (bool, animate legs), speed (walk cycles / s), look (core.Look for eyes),
glow (0..1 for supernatural glow), sway.
"""
import math, random
import cairo
from .core import *
from . import characters, horror_face

REG = Registry()

def _eyes(c, P, x, y, r, L=None, col=INK, glow_col=None, gaze=(0, 0), t=0.0, seed=0):
    bl = (L.blink if L else blink_curve(t, seed, 4.2))
    ry = r * (1 - .9 * bl)
    if glow_col:
        P.glow(x, y, r * 4, glow_col, .5)
    P.ell(x + gaze[0] * r * .3, y + gaze[1] * r * .3, r, max(ry, r * .08), glow_col or col, False)
    if bl < .6 and not glow_col:
        fill_ellipse(c, x + r * .35, y - ry * .35, r * .33, r * .33 * (ry / r), (250, 250, 250))

# ================================================================ quadruped
def quadruped(c, t, k, s, walk=False, speed=1.0, look=None, sway=0.0, **_):
    """s keys: body(rx,ry), col, belly, leg_len, leg_w, head(r), snout(len,h), ear(type), tail(type), neck, spots..."""
    P = Pen(c, k, ol=.012)
    col = s["col"]; dk = shade(col, .72)
    bw, bh = s.get("body", (.42, .17))
    leg = s.get("leg", .32); lw = s.get("leg_w", .06)
    by = -(leg + bh * .7)
    ph = t * speed * 1.4 if walk else 0
    bob = -abs(math.sin(ph * TAU)) * .012 if walk else math.sin(t * 1.8) * .004
    by += bob
    legs = [(-bw * .62, 0.0, False), (bw * .6, .5, False), (-bw * .62, .5, True), (bw * .6, 0.0, True)]
    def draw_leg(lx, off, near):
        if not near:
            lx -= bw*.17
        u = (ph + off) % 1.0
        if walk:
            if u < .6:
                fx = lx + .1 - .2 * (u / .6); fy = 0
            else:
                v = (u - .6) / .4; fx = lx - .1 + .2 * smooth(v); fy = -math.sin(math.pi * v) * .05
        else:
            fx, fy = lx, 0
        top = (lx, by + bh * .3)
        cc = col if near else dk
        if s.get("short_legs"):
            P.taper([top, (fx, fy - .01)], lw * 1.3, lw, cc, outline=True)
        elif lx < 0:
            thigh=(lx+leg*.25,top[1]+(fy-top[1])*.42)
            hock=(fx-leg*.14,fy-leg*.24)
            P.taper([top,thigh,hock,(fx,fy-.012)],lw*1.85,lw*.52,cc,outline=True)
        else:
            knee = ik2(top, (fx, fy - .01), leg * .52, leg * .52, -1 if lx > 0 else 1)
            P.taper([top, knee, (fx, fy - .01)], lw * 1.2, lw * .8, cc, outline=True)
        if s.get("hoof"):
            P.rect(fx - lw * .55, fy - .03, lw * 1.1, .03, (40, 34, 30), False)
        else:
            P.ell(fx + .015, fy - .012, lw * .75, .016, shade(cc, .9))
    for lx, off, near in legs[:2]:
        draw_leg(lx, off, near)
    # tail
    tt = s.get("tail", "thin")
    tw = math.sin(t * 2.4 + (ph * TAU if walk else 0)) * .06
    tx0 = -bw * .95
    if tt == "thin":
        P.taper([(tx0, by - bh * .2), (tx0 - .12, by - bh * .1 + tw), (tx0 - .2, by + bh * .5 + tw)], .035, .015, col, outline=True)
    elif tt == "curl":
        P.taper([(tx0, by - bh * .3), (tx0 - .08, by - bh * 1.2), (tx0 + .02, by - bh * 1.5 + tw * .3)], .05, .03, col, outline=True)
    elif tt == "bushy":
        P.curve([(tx0, by - bh * .2), (tx0 - .14, by - bh * .9 + tw), (tx0 - .24, by - bh * .2 + tw), (tx0 - .1, by + bh * .2)], col)
    elif tt == "tuft":
        P.taper([(tx0, by - bh * .1), (tx0 - .06, by + bh * .6 + tw * .3), (tx0 - .07, by + bh * 1.4)], .025, .02, col, outline=True)
        P.ell(tx0 - .07, by + bh * 1.5, .025, .045, dk)
    elif tt == "stub":
        P.circ(tx0 - .01, by - bh * .3, .04, col)
    elif tt == "long_up":
        P.taper([(tx0, by - bh * .2), (tx0 - .15, by - bh * .8 + tw), (tx0 - .2, by - bh * 1.8 + tw)], .045, .02, col, outline=True)
    # body
    # Rump, tucked flank and brisket instead of a single sausage-shaped oval.
    c.save(); c.translate(0,by); c.scale(bw,bh)
    c.move_to(-1,-.14); c.curve_to(-.99,-.83,-.62,-1.1,-.24,-.91)
    c.curve_to(.16,-.79,.50,-1.10,.80,-.88); c.curve_to(1.08,-.60,1.03,.41,.78,.77)
    c.curve_to(.56,1.10,.15,.96,-.18,.65); c.curve_to(-.51,.48,-.70,.94,-.91,.58)
    c.curve_to(-1.03,.38,-1.04,.12,-1,-.14); c.close_path()
    c.restore(); body = c.copy_path(); P._finish(col,True,1,1)
    c.save(); c.append_path(body); c.clip()
    if s.get("belly"):
        fill_ellipse(c, 0, by + bh * .8, bw * .85, bh * .45, lit(s["belly"], k))
    for sx_, sy_, sr in s.get("spots", []):
        c.save(); ellipse_path(c, 0, by, bw, bh); c.clip()
        fill_ellipse(c, sx_ * bw, by + sy_ * bh, sr * bw, sr * bh * 1.2, lit(s.get("spot_col", (40, 36, 34)), k)); c.restore()
    for x,y in ((-.76,-.37),(-.65,-.47),(-.53,-.37),(.38,-.33),(.53,-.39),(.62,-.21)):
        P.line([(bw*x,by+bh*y),(bw*(x-.08),by+bh*(y+.13)),(bw*(x-.11),by+bh*(y+.28))],
               mix(col,(242,222,184),.46),.005,.72,True)
    c.restore()
    if s.get("wool"):
        for i in range(12):
            a = i / 12 * TAU
            P.circ(math.cos(a) * bw * .85, by + math.sin(a) * bh * .8, bh * .4, s["wool"], True)
    if s.get("hump"):
        P.ell(bw * .35, by - bh * .9, bw * .25, bh * .5, col, True)
    for lx, off, near in legs[2:]:
        draw_leg(lx, off, near)
    # neck + head
    hr = s.get("head", .12)
    nx, ny = bw * .85, by - bh * .4
    hx, hy = nx + s.get("neck_x", .1), ny - s.get("neck", .12) + math.sin(t * 1.3) * .004
    P.taper([(nx - .04, by), (hx - .02, hy + hr * .3)], s.get("neck_w", bh * 1.2), hr * 1.1, col)
    ear = s.get("ear", "point")
    def ears(back):
        ex = hx - hr * (.35 if back else -.05)
        ec = dk if back else col
        if ear == "point":
            P.poly([(ex - hr * .35, hy - hr * .6), (ex - hr * .1, hy - hr * 1.6), (ex + hr * .25, hy - hr * .7)], ec)
            P.poly([(ex-hr*.23,hy-hr*.75),(ex-hr*.105,hy-hr*1.38),(ex+hr*.11,hy-hr*.77)],
                   mix(ec,(123,73,65),.65),False)
        elif ear == "flop":
            P.curve([(ex - hr * .2, hy - hr * .8), (ex - hr * .55, hy - hr * .2), (ex - hr * .45, hy + hr * .6), (ex - hr * .05, hy - hr * .2)], shade(ec, .85))
        elif ear == "round":
            P.circ(ex - hr * .05, hy - hr * .9, hr * .35, ec)
        elif ear == "long":
            P.ell(ex - hr * .1, hy - hr * 1.6, hr * .22, hr * .9, ec)
        elif ear == "side":
            P.ell(ex - hr * .5, hy - hr * .5, hr * .45, hr * .2, ec)
        elif ear == "big":
            P.curve([(ex - hr * .2, hy - hr * .9), (ex - hr * 1.3, hy - hr * .5), (ex - hr * 1.2, hy + hr * .9), (ex - hr * .2, hy + hr * .4)], shade(ec, .9))
    if not s.get("no_ears"):
        ears(True)
    P.circ(hx, hy, hr, col, True, shade=.4)
    sl, sh_ = s.get("snout", (.1, .07))
    if sl:
        P.ell(hx + hr * .7, hy + hr * .25, sl, sh_, s.get("snout_col", mix(col, (240, 230, 210), .4)), True)
        P.ell(hx + hr * .7 + sl * .85, hy + hr * .1, .02, .016, (30, 26, 26), False)
    if s.get("trunk"):
        P.taper([(hx + hr * .6, hy + hr * .2), (hx + hr * 1.2, hy + hr * .9), (hx + hr * 1.1, hy + hr * 1.8 + math.sin(t * 1.5) * .03)], hr * .5, hr * .25, col, outline=True)
    if s.get("horns"):
        hc = s.get("horn_col", (220, 210, 180))
        if s["horns"] == "wide":
            for sgn in (-1, 1):
                P.taper([(hx, hy - hr * .7), (hx + sgn * hr * 1.3, hy - hr * 1.1), (hx + sgn * hr * 1.6, hy - hr * .5)], .04, .015, hc, outline=True)
        elif s["horns"] == "short":
            P.taper([(hx, hy - hr * .8), (hx + hr * .2, hy - hr * 1.5)], .035, .012, hc, outline=True)
        elif s["horns"] == "antler":
            for a0 in (-.3, .2):
                P.line([(hx + a0 * hr, hy - hr * .8), (hx + a0 * hr * 2, hy - hr * 2.2), (hx + a0 * hr * 3.5, hy - hr * 2.8)], (170, 140, 100), .025)
                P.line([(hx + a0 * hr * 2, hy - hr * 2.2), (hx + a0 * hr * 1.2, hy - hr * 2.9)], (170, 140, 100), .02)
    if not s.get("no_ears"):
        ears(False)
    if s.get("mane"):
        for i in range(6):
            P.poly([(hx - hr * .6 - i * .03, hy - hr * .7 + i * .05), (hx - hr * 1.3 - i * .03, hy - hr * .2 + i * .05), (hx - hr * .7 - i * .03, hy + i * .05)], s["mane"], False)
    if s.get("cheek"):
        fill_ellipse(c, hx + hr * .15, hy + hr * .35, hr * .3, hr * .18, lit((230, 140, 140), k), .45)
    if s.get("face_mask"):
        fill_ellipse(c, hx + hr * .2, hy, hr * .55, hr * .4, lit(s["face_mask"], k), .9)
    _eyes(c, P, hx + hr * .35, hy - hr * .15, hr * .2, look, glow_col=s.get("eye_glow"), t=t, seed=int(col[0]))
    if s.get("whiskers"):
        for d in (-1, 0, 1):
            P.line([(hx + hr * .9, hy + hr * .3), (hx + hr * 1.6, hy + hr * .3 + d * hr * .2)], INK, .006)
    if s.get("collar"):
        P.rect(nx - .02, hy + hr * .7, .06, .04, s["collar"], False)

def _quad(id, th, tags, aspect=1.5, **s):
    def fn(c, x, y, h, t=0.0, k=(1, 1, 1), flip=False, **kw):
        asset_frame(c, x, y, h, flip)
        quadruped(c, t, k, s, **kw)
        c.restore()
    REG.add(id, th, ["animal"] + tags, fn, aspect=aspect)

# ================================================================ bird
def bird(c, t, k, s, fly=False, peck=False, look=None, **_):
    P = Pen(c, k, ol=.012)
    col = s["col"]; wing = s.get("wing_col", shade(col, .8))
    leg = s.get("leg", .25)
    by = -(leg + .2)
    pk = max(0, math.sin(t * 3)) ** 6 if peck else 0
    if not fly:
        for lx in (-.04, .05):
            P.line([(lx, by + .12), (lx, -.005)], s.get("leg_col", (200, 140, 60)), .02)
            P.line([(lx - .04, 0), (lx + .06, 0)], s.get("leg_col", (200, 140, 60)), .015)
    tl = s.get("tail", "short")
    if tl == "long":
        P.curve([(-.2, by - .02), (-.55, by - .35), (-.5, by - .1), (-.2, by + .08)], s.get("tail_col", wing))
    elif tl == "fan":
        for a in range(5):
            P.ell(-.32 + a * .02, by - .15 + a * .05, .18, .05, s.get("tail_col", wing))
    else:
        P.poly([(-.18, by - .02), (-.42, by - .08), (-.4, by + .06), (-.18, by + .08)], s.get("tail_col", wing))
    bw, bh = s.get("body", (.26, .18))
    P.ell(0, by, bw, bh, col, True, shade=.5)
    if s.get("belly"):
        c.save(); ellipse_path(c, 0, by, bw, bh); c.clip(); fill_ellipse(c, .06, by + bh * .5, bw * .8, bh * .6, lit(s["belly"], k)); c.restore()
    flap = math.sin(t * 14) if fly else 0
    if fly:
        P.curve([(-.05, by - .05), (-.15, by - .35 - flap * .2), (.15, by - .45 - flap * .25), (.12, by - .05)], wing)
    else:
        P.curve([(.12, by - .08), (-.1, by - .1), (-.22, by + .05), (.0, by + .1)], wing)
    for j in range(4):
        if fly:
            tip=(-.13+j*.071,by-.32-j*.029-flap*(.19+j*.012))
            base=(j*.023,by-.09)
        else:
            tip=(-.23+j*.027,by+.038+j*.018)
            base=(.045+j*.015,by-.058+j*.012)
        mid=((tip[0]+base[0])*.5,(tip[1]+base[1])*.5+.012)
        P.taper([base,mid,tip],.034,.003,mix(wing,col,.12+j*.09))
        P.line([base,mid,tip],mix(wing,(234,214,176),.34),.003,.8,True)
    hx, hy = bw * .75, by - bh * .9 + pk * .12
    if s.get("neck"):
        P.taper([(bw * .5, by), (hx, hy)], .12, .08, col)
    hr = s.get("head", .1)
    if s.get("comb"):
        for i in range(3):
            P.circ(hx - hr * .3 + i * hr * .35, hy - hr * 1.0, hr * .28, (200, 50, 50))
        P.ell(hx + hr * .55, hy + hr * .95, hr * .2, hr * .3, (200, 50, 50))
    P.circ(hx, hy, hr, s.get("head_col", col), True)
    if s.get("crest"):
        P.poly([(hx - hr * .3, hy - hr * .8), (hx - hr * .9, hy - hr * 1.7), (hx + hr * .2, hy - hr * .9)], s.get("head_col", col))
    bl = s.get("beak", (.09, .04)); bc = s.get("beak_col", (220, 160, 60))
    if s.get("beak_type") == "duck":
        P.ell(hx + hr + bl[0] * .5, hy + hr * .15, bl[0] * .7, bl[1], bc)
    elif s.get("beak_type") == "hook":
        P.curve([(hx + hr * .7, hy - hr * .3), (hx + hr + bl[0], hy - hr * .1), (hx + hr + bl[0] * .7, hy + hr * .5), (hx + hr * .7, hy + hr * .3)], bc)
    else:
        P.poly([(hx + hr * .8, hy - hr * .25), (hx + hr + bl[0], hy + hr * .05), (hx + hr * .8, hy + hr * .35)], bc)
    if s.get("owl"):
        for sgn in (-.45, .45):
            P.circ(hx + hr * sgn * .9 + hr * .2, hy, hr * .42, (240, 226, 190))
            _eyes(c, P, hx + hr * sgn * .9 + hr * .2, hy, hr * .25, look, glow_col=s.get("eye_glow"), t=t, seed=3)
    else:
        _eyes(c, P, hx + hr * .35, hy - hr * .2, hr * .22, look, glow_col=s.get("eye_glow"), t=t, seed=int(col[1]))

def _bird(id, th, tags, aspect=1.1, **s):
    def fn(c, x, y, h, t=0.0, k=(1, 1, 1), flip=False, **kw):
        asset_frame(c, x, y, h, flip)
        bird(c, t, k, s, **kw)
        c.restore()
    REG.add(id, th, ["animal", "bird"] + tags, fn, aspect=aspect)

# ================================================================ special small animals
def _special(id, th, tags, aspect=1.4):
    def deco(fn):
        def wrap(c, x, y, h, t=0.0, k=(1, 1, 1), flip=False, **kw):
            asset_frame(c, x, y, h, flip)
            fn(c, Pen(c, k, ol=.014), t, k, **kw)
            c.restore()
        REG.add(id, th, tags, wrap, aspect=aspect)
        return fn
    return deco

def snake(c, P, t, k, col=(60, 90, 50), band=None, hood=False, raise_=0.6, **_):
    pts = []
    for i in range(16):
        u = i / 15
        x = -.9 + u * 1.25
        y = -.08 + math.sin(u * 9 - t * 3) * .05 * (1 - u)
        pts.append((x, y))
    up = raise_
    pts += [(.38, -.1 - up * .3), (.42, -.2 - up * .6), (.4, -.25 - up * .7)]
    P.taper(pts, .06, .13, col, outline=True)
    if band:
        for i in range(0, 15, 2):
            fill_ellipse(c, pts[i][0], pts[i][1], .03, .05, lit(band, k), .9)
    hx, hy = pts[-1]
    if hood:
        P.ell(hx - .02, hy + .12, .14, .2, shade(col, .9))
        P.ell(hx - .02, hy + .14, .06, .12, mix(col, (240, 230, 200), .4), False)
    P.ell(hx + .05, hy, .11, .07, col)
    _eyes(c, P, hx + .08, hy - .02, .022, t=t, seed=7)
    if math.sin(t * 2) > .6:
        P.line([(hx + .16, hy + .02), (hx + .24, hy + .02), (hx + .27, hy - .01)], (200, 50, 60), .008)
        P.line([(hx + .24, hy + .02), (hx + .27, hy + .05)], (200, 50, 60), .008)

@_special("snake_cobra", "งูเห่า", ["animal", "snake", "danger"], 1.4)
def _(c, P, t, k, **kw): snake(c, P, t, k, (90, 80, 50), None, True, 1.0)
@_special("snake_green", "งูเขียว", ["animal", "snake"], 1.4)
def _(c, P, t, k, **kw): snake(c, P, t, k, (80, 150, 70), None, False, .4)
@_special("snake_krait", "งูสามเหลี่ยม (ลายเหลืองดำ)", ["animal", "snake", "danger"], 1.4)
def _(c, P, t, k, **kw): snake(c, P, t, k, (30, 30, 34), (230, 200, 60), False, .3)
@_special("python", "งูเหลือม", ["animal", "snake", "big"], 1.6)
def _(c, P, t, k, **kw): snake(c, P, t, k, (120, 100, 60), (70, 50, 30), False, .5)

def gecko(c, P, t, k, col=(150, 160, 150), spots=(220, 120, 80), wall=True, **_):
    g = math.sin(t * 1.2) * .03
    P.taper([(-.7, -.4), (-.45, -.42 + g), (-.25, -.4)], .03, .08, col, outline=True)
    for lx, ly, d in ((-.15, -.4, -1), (.2, -.4, 1)):
        for s_ in (-1, 1):
            P.line([(lx, ly), (lx + d * .06, ly + s_ * .14), (lx + d * .1, ly + s_ * .16)], col, .035)
            P.circ(lx + d * .1, ly + s_ * .16, .025, col, False)
    P.ell(0, -.4, .3, .1, col, True, shade=.4)
    for i in range(6):
        fill_ellipse(c, -.22 + i * .09, -.4 + (i % 2 - .5) * .05, .025, .025, lit(spots, k))
    P.ell(.38, -.4, .12, .08, col)
    _eyes(c, P, .42, -.43, .03, t=t, seed=11)

@_special("gecko_tokay", "ตุ๊กแก", ["animal", "house", "omen"], 1.6)
def _(c, P, t, k, **kw): gecko(c, P, t, k)
@_special("house_lizard", "จิ้งจก", ["animal", "house"], 1.6)
def _(c, P, t, k, **kw): gecko(c, P, t, k, (220, 206, 180), (200, 190, 170))

@_special("frog", "กบ", ["animal", "pond", "night"], 1.1)
def _(c, P, t, k, **kw):
    j = max(0, math.sin(t * 2)) ** 8 * .15
    col = (90, 150, 80)
    for s_ in (-1, 1):
        P.curve([(s_ * .25, -.08 - j), (s_ * .5, -.02), (s_ * .45, 0), (s_ * .2, -.02 - j)], shade(col, .85))
    P.ell(0, -.3 - j, .38, .26, col, True, shade=.5)
    fill_ellipse(c, 0, -.2 - j, .26, .14, lit((210, 220, 170), k))
    for s_ in (-1, 1):
        P.circ(s_ * .2, -.55 - j, .12, col)
        _eyes(c, P, s_ * .2, -.56 - j, .07, t=t, seed=13 + s_)
    th = .02 + .12 * max(0, math.sin(t * 4.5)) ** 4
    P.ell(0, -.2 - j, .12, th, (220, 220, 180), True, a=.85)

@_special("toad", "คางคก", ["animal", "pond"], 1.1)
def _(c, P, t, k, **kw):
    col = (130, 110, 70)
    P.ell(0, -.3, .42, .28, col, True, shade=.6)
    r = random.Random(3)
    for i in range(14):
        fill_ellipse(c, r.uniform(-.3, .3), r.uniform(-.5, -.15), .03, .03, lit((90, 70, 40), k))
    for s_ in (-1, 1):
        P.circ(s_ * .2, -.55, .11, col)
        _eyes(c, P, s_ * .2, -.56, .06, t=t, seed=15 + s_)

def fish(c, P, t, k, col=(120, 150, 170), fin=None, whisk=False, **_):
    sw = math.sin(t * 6) * .08
    P.poly([(-.38, -.5), (-.62, -.7 + sw), (-.62, -.3 + sw)], fin or shade(col, .8))
    P.ell(0, -.5, .42, .2, col, True, shade=.6)
    P.line([(.17,-.64),(.126,-.55),(.135,-.46),(.19,-.40)],shade(col,.62),.009,.9,True)
    if not whisk:
        for row in range(3):
            for j in range(7):
                x=-.30+j*.060+(row%2)*.025; y=-.56+row*.055
                P.line([(x,y),(x-.019,y+.024),(x-.002,y+.043)],
                       mix(col,(243,231,198),.46),.005,.86,True)
    P.poly([(-.05, -.66), (.12, -.82), (.18, -.66)], fin or shade(col, .8))
    _eyes(c, P, .26, -.54, .04, t=t, seed=17)
    if whisk:
        for d in (-1, 1):
            P.line([(.38, -.46), (.55, -.4 + d * .08)], INK, .008)
    round_line(c, [(.4, -.45), (.34, -.44)], lit(INK, k), .01)

@_special("fish_plain", "ปลา", ["animal", "fish", "river"], 1.6)
def _(c, P, t, k, **kw): fish(c, P, t, k)
@_special("catfish", "ปลาดุก", ["animal", "fish", "river"], 1.6)
def _(c, P, t, k, **kw): fish(c, P, t, k, (90, 84, 76), None, True)

@_special("crab", "ปู", ["animal", "sea", "river"], 1.5)
def _(c, P, t, k, **kw):
    col = (190, 80, 50); w = math.sin(t * 4) * .03
    for s_ in (-1, 1):
        for i in range(3):
            P.line([(s_ * .2, -.2), (s_ * (.4 + i * .05), -.25 + i * .06), (s_ * (.5 + i * .05), -.02)], col, .03)
        P.line([(s_ * .25, -.3), (s_ * .42, -.5 + w)], col, .04)
        P.curve([(s_ * .38, -.5 + w), (s_ * .52, -.68 + w), (s_ * .58, -.52 + w), (s_ * .45, -.45 + w)], col)
    P.ell(0, -.25, .3, .17, col, True, shade=.5)
    for s_ in (-1, 1):
        P.line([(s_ * .08, -.38), (s_ * .1, -.48)], col, .02)
        _eyes(c, P, s_ * .1, -.5, .03, t=t, seed=19)

@_special("turtle", "เต่า", ["animal", "pond", "temple"], 1.6)
def _(c, P, t, k, **kw):
    col = (120, 130, 80); sk = (150, 150, 110)
    hx = .45 + math.sin(t * .8) * .03
    for lx in (-.25, .22):
        P.ell(lx, -.06, .08, .06, sk)
    P.ell(hx, -.2, .12, .08, sk)
    _eyes(c, P, hx + .05, -.23, .025, t=t, seed=21)
    P.curve([(-.45, -.12), (-.35, -.5), (0, -.62), (.35, -.5), (.45, -.12)], col, shade=.6)
    for i in range(-2, 3):
        P.line([(i * .16, -.15), (i * .12, -.52)], shade(col, .7), .012)
    P.line([(-.42, -.3), (.42, -.3)], shade(col, .7), .012)

@_special("rat", "หนู", ["animal", "house", "night"], 1.6)
def _(c, P, t, k, walk=False, **kw):
    col = (120, 110, 104); ph = t * 3 if walk else 0
    P.taper([(-.3, -.15), (-.6, -.1 + math.sin(t * 3) * .04), (-.8, -.2)], .03, .01, (200, 160, 160), outline=False)
    for lx in (-.15, .15):
        P.line([(lx, -.12), (lx + math.sin(ph * TAU + lx * 9) * .04, 0)], (200, 160, 160), .02)
    P.ell(0, -.2, .3, .16, col, True, shade=.5)
    P.curve([(.2, -.3), (.48, -.2), (.2, -.1)], col)
    P.circ(.18, -.36, .08, (200, 160, 160))
    _eyes(c, P, .32, -.25, .025, t=t, seed=23)
    P.circ(.48, -.2, .02, (40, 30, 30), False)

@_special("bat", "ค้างคาว", ["animal", "night", "horror"], 1.6)
def _(c, P, t, k, **kw):
    f = math.sin(t * 12)
    col = (40, 36, 44)
    for s_ in (-1, 1):
        P.poly([(s_ * .08, -.55), (s_ * .55, -.75 - f * .2), (s_ * .7, -.45 - f * .1), (s_ * .5, -.4), (s_ * .35, -.48), (s_ * .2, -.4)], col)
    P.ell(0, -.5, .1, .14, col)
    for s_ in (-1, 1):
        P.poly([(s_ * .03, -.6), (s_ * .1, -.74), (s_ * .1, -.58)], col)
    for s_ in (-1, 1):
        P.circ(s_ * .04, -.56, .018, (230, 60, 60), False)

@_special("butterfly", "ผีเสื้อ", ["animal", "insect", "garden"], 1.2)
def _(c, P, t, k, col=(230, 150, 60), **kw):
    f = abs(math.sin(t * 9)) * .7 + .3
    for s_ in (-1, 1):
        c.save(); c.translate(0, -.5); c.scale(s_ * f, 1)
        P.curve([(0, 0), (.25, -.35), (.45, -.2), (.3, .02)], col)
        P.curve([(0, .02), (.3, .05), (.32, .3), (.1, .25)], shade(col, .85))
        P.circ(.25, -.18, .05, (40, 30, 30), False)
        c.restore()
    P.ell(0, -.5, .03, .18, (40, 34, 30))
    P.line([(0, -.66), (-.08, -.8)], INK, .01); P.line([(0, -.66), (.08, -.8)], INK, .01)

@_special("moth_death", "ผีเสื้อกลางคืน (ลางร้าย)", ["animal", "insect", "night", "omen"], 1.2)
def _(c, P, t, k, **kw):
    f = abs(math.sin(t * 8)) * .6 + .4
    for s_ in (-1, 1):
        c.save(); c.translate(0, -.5); c.scale(s_ * f, 1)
        P.curve([(0, -.05), (.4, -.3), (.55, .05), (.1, .25)], (90, 80, 64))
        P.circ(.3, -.05, .07, (200, 190, 150), False)
        c.restore()
    P.ell(0, -.5, .04, .2, (50, 44, 36))

@_special("firefly_swarm", "ฝูงหิ่งห้อย", ["animal", "insect", "night", "magic"], 1.6)
def _(c, P, t, k, n=18, **kw):
    r = random.Random(5)
    for i in range(n):
        bx, by = r.uniform(-.7, .7), r.uniform(-.9, -.1); ph = r.uniform(0, TAU)
        x = bx + math.sin(t * .6 + ph) * .08; y = by + math.cos(t * .5 + ph) * .06
        a = .4 + .6 * max(0, math.sin(t * 2 + ph))
        P.ell(x-.009,y-.010,.006,.013,(80,65,38),False)
        P.ell(x+.008,y-.014,.009,.004,(189,201,171),False,a=.64)
        glow(c, x, y, .06, (200, 255, 140), .6 * a); fill_ellipse(c, x, y, .008, .008, (240, 255, 200), a)

@_special("spider", "แมงมุม", ["animal", "insect", "horror"], 1.2)
def _(c, P, t, k, thread=True, **kw):
    yy = -.5 + math.sin(t * 1.2) * .05
    if thread:
        P.line([(0, -1.0), (0, yy - .1)], (220, 220, 220), .006)
    for s_ in (-1, 1):
        for i in range(4):
            a = -.6 + i * .4
            P.line([(0, yy), (s_ * .2, yy - .12 + i * .06), (s_ * .32, yy + .05 + i * .06)], (30, 28, 30), .018)
    P.ell(0, yy + .02, .09, .1, (30, 28, 30)); P.circ(0, yy - .1, .06, (30, 28, 30))
    for s_ in (-1, 1):
        P.circ(s_ * .025, yy - .11, .012, (220, 60, 60), False)

@_special("centipede", "ตะขาบ", ["animal", "insect", "danger"], 2.0)
def _(c, P, t, k, **kw):
    for i in range(12):
        x = -.8 + i * .13; y = -.08 + math.sin(i * .9 - t * 4) * .02
        for s_ in (-1, 1):
            P.line([(x, y), (x + .02, y + s_ * .08)], (190, 120, 50), .012)
        P.circ(x, y, .06, (120, 40, 30) if i < 11 else (200, 100, 40))

@_special("crow", "อีกา", ["animal", "bird", "omen", "horror"], 1.1)
def _(c, P, t, k, **kw):
    bird(c, t, k, dict(col=(34, 34, 40), beak_col=(40, 40, 44), leg_col=(40, 40, 40), tail="short", beak=(.12, .05)), peck=kw.get("peck", False))

@_special("ant_line", "แถวมด", ["animal", "insect"], 3.0)
def _(c, P, t, k, **kw):
    for i in range(9):
        x = ((i * .22 + t * .1) % 2.0) - 1.0
        for j in (-1,0,1):
            toe=.009*math.sin(t*9+i+j)
            P.line([(x+j*.011,-.032),(x+j*.020,-.024),(x+j*.026+toe,-.007)],(71,52,44),.005)
        P.line([(x+.035,-.034),(x+.055,-.057),(x+.069,-.055)],(63,48,40),.004)
        for j, (dx, r) in enumerate(((-.03, .018), (0, .014), (.03, .02))):
            P.circ(x + dx, -.03, r, (40, 30, 26), False)

@_special("snail", "หอยทาก", ["animal", "garden"], 1.4)
def _(c, P, t, k, **kw):
    P.curve([(-.5, 0), (-.4, -.1), (.4, -.1), (.55, -.25), (.6, -.05), (.5, 0)], (190, 170, 140))
    P.circ(-.05, -.35, .28, (160, 110, 70), True, shade=.5)
    c.arc(-.05, -.35, .16, 0, 5); src(c, lit((100, 70, 40), k)); c.set_line_width(.03); c.stroke()
    for d in (-.05, .05):
        P.line([(.5, -.2), (.55 + d, -.42)], (190, 170, 140), .02)
        P.circ(.55 + d, -.43, .02, INK, False)

@_special("bee", "ผึ้ง", ["animal", "insect"], 1.0)
def _(c, P, t, k, **kw):
    yy = -.5 + math.sin(t * 3) * .05
    f = abs(math.sin(t * 25))
    for s_ in (-.08, .08):
        P.ell(s_, yy - .18, .1, .14 * f + .02, (230, 240, 250), True, a=.7)
    P.ell(0, yy, .2, .13, (230, 180, 50), True)
    for x in (-.06, .06):
        c.save(); ellipse_path(c, 0, yy, .2, .13); c.clip(); c.rectangle(x - .025, yy - .2, .05, .4); src(c, lit(INK, k)); c.fill(); c.restore()
    _eyes(c, P, .14, yy - .03, .025, t=t, seed=29)

# ================================================================ register quadrupeds / birds
_quad("dog_thai", "หมาไทย", ["dog", "house", "village"], col=(196, 150, 100), belly=(232, 210, 180), ear="point", tail="curl", head=.13)
_quad("dog_black", "หมาดำ", ["dog", "night", "omen"], col=(40, 38, 40), ear="point", tail="curl", head=.13, eye_glow=None)
_quad("dog_spotted", "หมาด่าง", ["dog", "village"], col=(232, 226, 214), ear="flop", tail="thin", spots=[(-.3, -.2, .25), (.3, .1, .2)], head=.13)
_quad("puppy", "ลูกหมา", ["dog", "cute"], body=(.3, .15), leg=.2, col=(214, 170, 110), ear="flop", tail="stub", head=.16, cheek=True)
_quad("dog_white_soi", "หมาขาวเฝ้าบ้าน", ["dog", "house", "guard"], col=(226, 222, 212), ear="point", tail="curl", head=.13, collar=(180, 50, 50))
_quad("cat_orange", "แมวส้ม", ["cat", "house"], body=(.34, .14), leg=.24, col=(220, 150, 80), ear="point", tail="long_up", head=.12, whiskers=True, snout=(.05, .04))
_quad("cat_black", "แมวดำ (ลางร้าย)", ["cat", "omen", "night", "horror"], body=(.34, .14), leg=.24, col=(34, 32, 38), ear="point", tail="long_up", head=.12, whiskers=True, snout=(.05, .04), eye_glow=(230, 220, 90))
_quad("cat_siamese", "แมววิเชียรมาศ", ["cat", "thai", "house"], body=(.34, .14), leg=.24, col=(230, 220, 200), ear="point", tail="thin", head=.12, whiskers=True, snout=(.05, .04), face_mask=(90, 70, 60))
_quad("cat_white", "แมวขาว", ["cat", "house"], body=(.34, .14), leg=.24, col=(240, 238, 232), ear="point", tail="long_up", head=.12, whiskers=True, snout=(.05, .04))
_quad("kitten", "ลูกแมว", ["cat", "cute"], body=(.24, .12), leg=.17, col=(160, 150, 140), ear="point", tail="long_up", head=.14, whiskers=True, snout=(.04, .03), cheek=True)
_quad("buffalo", "ควาย", ["farm", "village", "thai"], body=(.5, .22), leg=.3, col=(70, 70, 74), ear="side", tail="tuft", head=.15, horns="wide", horn_col=(190, 180, 160), hoof=True, snout=(.1, .08), snout_col=(100, 100, 104), aspect=1.7)
_quad("cow", "วัว", ["farm", "village"], body=(.48, .21), leg=.32, col=(200, 170, 130), ear="side", tail="tuft", head=.14, horns="short", hoof=True, snout=(.09, .07), hump=True, aspect=1.6)
_quad("pig", "หมู", ["farm"], body=(.42, .2), leg=.14, col=(230, 170, 170), ear="point", tail="curl", head=.15, snout=(.06, .07), snout_col=(240, 150, 160), short_legs=True)
_quad("pig_black", "หมูดำ", ["farm", "village"], body=(.42, .2), leg=.14, col=(60, 56, 60), ear="point", tail="curl", head=.15, snout=(.06, .07), snout_col=(110, 100, 104), short_legs=True)
_quad("goat", "แพะ", ["farm"], body=(.36, .16), leg=.3, col=(230, 226, 214), ear="side", tail="stub", head=.12, horns="short", hoof=True, snout=(.07, .05))
_quad("horse", "ม้า", ["farm"], body=(.48, .19), leg=.44, col=(140, 90, 60), ear="point", tail="bushy", head=.12, neck=.28, neck_x=.12, hoof=True, snout=(.13, .07), mane=(60, 40, 30), aspect=1.5)
_quad("elephant", "ช้าง", ["thai", "big", "temple"], body=(.5, .3), leg=.36, leg_w=.13, col=(150, 150, 156), ear="big", tail="thin", head=.2, trunk=True, snout=(0, 0), aspect=1.4)
_quad("deer", "กวาง", ["forest"], body=(.4, .16), leg=.42, col=(170, 120, 80), belly=(230, 210, 180), ear="point", tail="stub", head=.11, neck=.24, horns="antler", hoof=True, snout=(.09, .05), spots=[(-.3, -.3, .06), (0, -.4, .06), (.3, -.3, .06)], spot_col=(240, 230, 210))
_quad("rabbit", "กระต่าย", ["cute", "forest"], body=(.24, .17), leg=.1, col=(230, 226, 218), ear="long", tail="stub", head=.13, short_legs=True, snout=(.04, .04), cheek=True)
_quad("monkey", "ลิง", ["forest", "temple"], body=(.25, .2), leg=.28, col=(140, 110, 80), ear="round", tail="long_up", head=.15, face_mask=(220, 190, 160), snout=(.05, .05), snout_col=(220, 190, 160))
_quad("bear", "หมี", ["forest", "big"], body=(.46, .26), leg=.26, leg_w=.1, col=(50, 44, 42), ear="round", tail="stub", head=.17, snout=(.08, .07), snout_col=(160, 130, 100), belly=(220, 200, 130))
_quad("boar", "หมูป่า", ["forest"], body=(.44, .2), leg=.2, col=(84, 70, 60), ear="point", tail="thin", head=.15, snout=(.1, .07), horns="short", horn_col=(240, 236, 220), mane=(50, 40, 36))
_quad("squirrel", "กระรอก", ["forest", "garden"], body=(.2, .12), leg=.12, col=(150, 100, 60), ear="point", tail="bushy", head=.11, snout=(.04, .03), short_legs=True)
_quad("crocodile", "จระเข้", ["river", "danger"], body=(.6, .1), leg=.08, col=(80, 100, 60), ear="round", no_ears=True, tail="thin", head=.1, snout=(.3, .05), short_legs=True, aspect=2.4)
_quad("dog_ghost", "หมาผี (ตาแดง)", ["dog", "ghost", "horror"], col=(30, 30, 34), ear="point", tail="thin", head=.13, eye_glow=(240, 60, 60))

_bird("chicken", "ไก่", ["farm", "village"], col=(232, 222, 200), wing_col=(210, 196, 170), comb=True, tail="fan", tail_col=(60, 60, 60))
_bird("rooster", "ไก่ชน", ["farm", "thai", "morning"], col=(170, 70, 40), wing_col=(40, 90, 60), head_col=(220, 140, 50), comb=True, tail="long", tail_col=(30, 50, 40), leg=.3)
_bird("chick", "ลูกเจี๊ยบ", ["farm", "cute"], col=(250, 220, 100), body=(.18, .14), head=.11, leg=.12, beak=(.05, .03))
_bird("duck", "เป็ด", ["farm", "pond"], col=(240, 238, 230), beak_type="duck", beak_col=(240, 170, 60), leg=.12, tail="short", neck=True)
_bird("owl", "นกฮูก (ลางร้าย)", ["night", "omen", "forest"], col=(140, 110, 80), owl=True, head=.16, body=(.2, .24), leg=.08, beak=(.04, .05), beak_type="hook")
_bird("owl_white", "นกแสก", ["night", "omen", "horror"], col=(230, 220, 200), owl=True, head=.16, body=(.2, .24), leg=.08, beak=(.04, .05), beak_type="hook")
_bird("eagle", "นกอินทรี", ["sky"], col=(110, 80, 50), head_col=(240, 236, 228), beak_type="hook", beak_col=(240, 200, 60), body=(.3, .2), leg=.15)
_bird("parrot", "นกแก้ว", ["pet", "forest"], col=(80, 170, 80), head_col=(90, 180, 90), wing_col=(50, 110, 160), beak_type="hook", beak_col=(220, 80, 60), tail="long", tail_col=(50, 110, 160))
_bird("peacock", "นกยูง", ["temple", "garden"], col=(40, 90, 150), head_col=(50, 110, 170), crest=True, tail="long", tail_col=(40, 120, 90), neck=True, leg=.3)
_bird("heron", "นกกระยาง", ["pond", "field"], col=(240, 240, 236), neck=True, leg=.45, beak=(.18, .03), beak_col=(220, 200, 80), body=(.2, .13))
_bird("hornbill", "นกเงือก", ["forest", "thai"], col=(40, 40, 44), head_col=(40, 40, 44), beak=(.2, .07), beak_col=(240, 200, 60), crest=True, tail="long", tail_col=(230, 230, 220))
_bird("crow_fly", "อีกาบิน", ["omen", "sky", "horror"], col=(34, 34, 40), beak_col=(40, 40, 44), tail="short")

# ================================================================ ghosts & spirits (40)
GHOST_K = (1, 1, 1)

def ghost_person(c, x, y, h, t, k, spec, look_kw, pose="ghost_float", float_=True, glow_col=(150, 230, 190), alpha=1.0, wobble=True, flip=False, **_):
    dy = (math.sin(t * 1.4) * h * .02 - h * .04) if float_ else 0
    if glow_col:
        glow(c, x, y - h * .5 + dy, h * .7, glow_col, .25)
    L = Look(t=t, **look_kw)
    if alpha < 1:
        c.push_group()
    characters.draw(c, spec, x + (math.sin(t * 2.3) * h * .006 if wobble else 0), y + dy, h, t=t, k=k, look=L, pose=pose, flip=flip)
    if alpha < 1:
        c.pop_group_to_source(); c.paint_with_alpha(alpha)
    if float_:
        fill_ellipse(c, x, y + h * .01, h * .12, h * .02, (0, 0, 0), .25)

def _ghost(id, th, tags, spec, look=None, pose="ghost_float", aspect=.6, **kw0):
    def fn(c, x, y, h, t=0.0, k=(1, 1, 1), flip=False, **kw):
        p = dict(kw0); p.update(kw)
        ghost_person(c, x, y, h, t, k, spec, dict(look or {}), pose=p.pop("pose", pose), flip=flip, **p)
    REG.add(id, th, ["ghost", "horror"] + tags, fn, aspect=aspect)

WL = dict(hair="long", hair_len=2.4, hair_col="black", top="dress", top_col=(224, 228, 224), bottom="none", shoes="bare", skin="ghost", cover=.45, ghost_face="sadako")
_ghost("ghost_white_lady", "ผีผู้หญิงชุดขาว ผมปิดหน้า", ["female", "classic"], dict(WL, cover=.85, ghost_face="sadako"), dict(mouth="line", auto_blink=False))
_ghost("ghost_white_lady_face", "ผีผู้หญิงชุดขาว เห็นหน้า", ["female"], dict(WL, cover=.05, ghost_face="kayako"), dict(dead=True, mouth="line"))
_ghost("ghost_mae_nak", "แม่นาก (อุ้มลูก)", ["female", "thai", "classic"], dict(WL, top="sabai", top_col=(186, 162, 134), sash_col=(142, 112, 82), bottom="sarong", bottom_col=(82, 62, 54), cover=.0, ghost_face="mae_nak"),
       dict(mouth="line", auto_blink=False), pose="hold_front", glow_col=(120, 210, 160))
_ghost("ghost_kid", "ผีเด็ก", ["child"], dict(age="child", hair="bob", top="dress", top_col=(214, 218, 216), bottom="none", skin="ghost", shoes="bare", ghost_face="phi_kid"), dict(dead=True, mouth="line"), pose="stand")
_ghost("ghost_kuman_thong", "กุมารทอง", ["child", "thai", "spiritual"], dict(age="child", hair="topknot", hair_col="black", top="bare", top_col=(226, 190, 96), bottom="sarong", bottom_col=(186, 48, 44), skin="gold", shoes="bare", sleeve=False, ghost_face="phi_kuman"),
       dict(mouth="smile", eye=(0, 0)), pose="stand", glow_col=(255, 196, 72))
_ghost("ghost_old_woman", "ผียายแก่", ["elder", "female"], dict(age="elder", hair="long", hair_col="white", hair_len=1.6, top="blouse", top_col=(194, 194, 190), bottom="sarong", bottom_col=(62, 62, 68), skin="ghost", shoes="bare", build="thin", ghost_face="phi_elder"),
       dict(mouth="grin", pupil=.5, auto_blink=False), pose="beckon")
_ghost("ghost_old_man", "ผีตาแก่", ["elder", "male"], dict(age="elder", hair="bald", hair_col="white", top="singlet", top_col=(204, 204, 198), bottom="pants", bottom_col=(72, 72, 78), skin="ghost", build="thin", shoes="bare", ghost_face="phi_elder"),
       dict(dead=True, mouth="o", mouth_amt=.4))
_ghost("ghost_schoolgirl", "ผีนักเรียนหญิง", ["female", "school"], dict(age="teen", hair="long", hair_len=2.2, top="uniform", top_col=(216, 222, 218), bottom="skirt", bottom_col=(44, 52, 72), skin="ghost", cover=.18, shoes="black", ghost_face="phi_schoolgirl"),
       dict(mouth="line", auto_blink=False), pose="stand")
_ghost("ghost_monk", "ผีพระ (สีซีด)", ["male", "temple"], dict(hair="shaved", top="robe", top_col=(156, 126, 98), bottom="none", skin="ghost", shoes="bare", ghost_face="phi_monk"), dict(squint=1, mouth="line", auto_blink=False), pose="wai")
_ghost("ghost_soldier", "ผีทหาร", ["male", "war"], dict(hair="crew", hat="helmet", hat_col=(74, 80, 56), top="shirt", top_col=(82, 88, 56), bottom="pants", bottom_col=(82, 88, 56), skin="ghost", belt=True, ghost_face="phi_tai_hong"),
       dict(dead=True, mouth="line"), pose="stand")
_ghost("ghost_bride", "ผีเจ้าสาว", ["female", "wedding"], dict(WL, top="sabai", top_col=(232, 226, 208), sash_col=(214, 192, 112), bottom="sarong", bottom_col=(214, 192, 112), hat="crown", cover=.0, ghost_face="phi_bride"),
       dict(dead=True, mouth="smile"), pose="hold_front")
_ghost("ghost_drowned", "ผีพราย (จมน้ำ)", ["water", "river"], dict(WL, skin=(164, 198, 200), top_col=(128, 162, 164), hair_col=(18, 34, 36), cover=.15, ghost_face="phi_drowned"),
       dict(mouth="o", mouth_amt=.5, auto_blink=False), glow_col=(112, 200, 224))
_ghost("ghost_hanging_tongue", "ผีลิ้นยาว", ["female", "creepy"], dict(WL, cover=.0, ghost_face="phi_hanging_tongue"), dict(dead=True, mouth="wail", mouth_amt=.6))
_ghost("ghost_headless", "ผีหัวขาด", ["male", "creepy"], dict(hair="short", top="shirt", top_col=(154, 144, 134), bottom="pants", bottom_col=(56, 56, 62), skin="ghost", headless=True), {}, pose="zombie", glow_col=None, float_=False)
_ghost("ghost_headless_woman", "ร่างผู้หญิงไม่มีหัว (ผ้าถุง)", ["female", "creepy", "krasue"], dict(hair="long", top="blouse", top_col=(210, 194, 168), bottom="sarong", bottom_col=(92, 54, 92), skin="light", headless=True), {}, pose="stand", glow_col=None, float_=False)
_ghost("zombie", "ซอมบี้", ["undead"], dict(hair="messy", top="shirt", top_col=(104, 106, 94), bottom="pants", bottom_col=(54, 56, 64), skin=(162, 186, 152), ghost_face="zombie"), dict(dead=True, mouth="open", mouth_amt=.5), pose="zombie", float_=False, glow_col=None)
_ghost("jiangshi", "ผีจีน (กระโดด)", ["undead", "chinese"], dict(hair="crew", hat="cap", hat_col=(36, 36, 46), top="robe", top_col=(44, 54, 94), bottom="none", skin=(182, 196, 186), ghost_face="jiangshi"), dict(dead=True, mouth="line"), pose="zombie", float_=False, glow_col=None)
_ghost("ghost_shaman_evil", "หมอผีมนต์ดำ", ["male", "evil", "spiritual"], dict(age="elder", hair="long", hair_col="grey", hair_len=1.4, top="robe", top_col=(26, 26, 30), bottom="none", beads=True, skin="pale", tattoo_face=True, beard=True, beard_col="grey", ghost_face="phi_shaman"),
       dict(mouth="grin", brow="angry", squint=.4), pose="point_forward", glow_col=(214, 48, 48), float_=False)
_ghost("ghost_possessed_man", "คนถูกผีเข้า", ["possessed"], dict(hair="messy", top="singlet", top_col=(216, 216, 210), bottom="pants", bottom_col=(56, 56, 62), skin="pale", ghost_face="phi_possessed"), dict(dead=True, mouth="grin"), pose="possessed", float_=False, glow_col=None)
_ghost("ghost_possessed_girl", "เด็กหญิงถูกสิง", ["possessed", "child"], dict(age="child", hair="long", hair_len=1.8, top="dress", top_col=(196, 184, 196), bottom="none", skin="pale", ghost_face="phi_possessed"), dict(dead=True, mouth="grin"), pose="possessed", float_=False, glow_col=None)

def _sp(id, th, tags, aspect=.8):
    def deco(fn):
        def wrap(c, x, y, h, t=0.0, k=(1, 1, 1), flip=False, **kw):
            asset_frame(c, x, y, h, flip)
            fn(c, Pen(c, k, ol=.012), t, k, **kw)
            c.restore()
        REG.add(id, th, ["ghost", "horror"] + tags, wrap, aspect=aspect)
        return fn
    return deco

def organs(c, P, t, k, glow_amt=1.0, trail=0.0, top=-.5, s=.25):
    top = top - s * .15
    glow(c, 0, top + s * 1.8, s * 2.2, (120, 255, 150), .22 * glow_amt)
    for x0, ln, ph in ((-.28, 2.3, 0), (-.08, 3.1, 1.3), (.12, 2.7, 2.1), (.3, 2.0, 3.2), (.0, 1.6, 4.0)):
        pts = []
        for i in range(12):
            u = i / 11; yy = 1.0 + ln * u
            pts.append(((x0 + math.sin(yy * 2.0 + t * 2.2 + ph) * .16 * u + trail * u * u * .9) * s, top + yy * s))
        taper(c, pts, .34 * s, .14 * s, (255, 90, 110), .12 * glow_amt)
        taper(c, pts, .17 * s, .06 * s, lit((206, 92, 104), k))
        tip = pts[-1]; dt = (t * .8 + ph) % 1.0
        fill_ellipse(c, tip[0], tip[1] + dt * .9 * s, .035 * s, .05 * s, (255, 120, 120), .8 * (1 - dt) * glow_amt)
    beat = 1 + .08 * max(0, math.sin(t * 7.5)) ** 4
    glow(c, .04 * s, top + 1.42 * s, .75 * s, (255, 60, 70), .4 * glow_amt)
    c.save(); c.translate(.04 * s, top + 1.42 * s); c.scale(.3 * s * beat, .3 * s * beat)
    c.move_to(0, .9); c.curve_to(-1.1, .1, -1.0, -.9, -.4, -.9); c.curve_to(-.1, -.9, 0, -.6, 0, -.45)
    c.curve_to(0, -.6, .1, -.9, .45, -.9); c.curve_to(1.0, -.9, 1.1, .1, 0, .9); c.close_path()
    c.restore(); src(c, lit((180, 30, 44), k)); c.fill()

def floating_head(c, P, t, k, s, spec, look, tilt=0.0, glow_col=(110, 255, 140), body=None, trail=0.0):
    yy = -.72 + math.sin(t * 1.5) * .02
    c.save(); c.translate(0, yy); c.rotate(tilt)
    if glow_col:
        glow(c, 0, 0, s * 2.6, glow_col, .2)
    HP = P.__class__(c, k, ol=.03)
    c.save(); c.scale(s, s)
    characters.hair_back(c, HP, spec, look, length=spec.get("hair_len", 1.0))
    c.restore()
    if body:
        body(c, P, t, k, top=-s * .1, s=s, trail=trail)
    c.save(); c.scale(s, s)
    characters.draw_head(c, HP, spec, look, back=False)
    if spec.get("ghost_face"):
        horror_face.draw_ghost_face(c, HP, spec, look)
    c.restore(); c.restore()

KRASUE_HEAD = dict(hair="long", hair_len=1.05, hair_col="black", skin="ghost", lips=(150, 20, 34), cover=0.0, ghost_face="krasue")

@_sp("krasue", "กระสือ (หัว+ไส้ เรืองแสง)", ["thai", "classic", "female"], .5)
def _(c, P, t, k, cover=0.0, grin=0.0, trail=0.0, **kw):
    L = Look(t=t, dead=False, pupil=.8, mouth="grin" if grin > .5 else "smile", auto_blink=False)
    floating_head(c, P, t, k, .2, dict(KRASUE_HEAD, cover=cover), L, body=organs, trail=trail)
    c.save(); c.translate(0, -.72 + math.sin(t * 1.5) * .02); c.scale(.2, .2)
    c.restore()

@_sp("krasue_hidden", "กระสือ ผมปิดหน้า", ["thai", "female"], .5)
def _(c, P, t, k, **kw):
    floating_head(c, P, t, k, .2, dict(KRASUE_HEAD, cover=1.0), Look(t=t), body=organs)

@_sp("krasue_wisp", "แสงกระสือ (ดวงไฟเขียว)", ["thai", "light"], .8)
def _(c, P, t, k, **kw):
    fl = .85 + .15 * math.sin(t * 6.3) * math.sin(t * 2.1)
    yy = -.5 + math.sin(t * 1.3) * .03
    glow(c, 0, yy, .7, (90, 255, 140), .25 * fl); glow(c, 0, yy, .2, (180, 255, 190), .6 * fl)
    P.taper([(.015,yy),(-.04,yy-.09),(.025,yy-.18),(.04*math.sin(t*3),yy-.27)],.067,.002,(163,247,170),.56*fl)
    fill_ellipse(c, 0, yy, .04, .04, (235, 255, 230))

@_sp("phi_krahang", "กระหัง (ชายบินกับกระด้ง)", ["thai", "male", "flying"], 1.3)
def _(c, P, t, k, **kw):
    f = math.sin(t * 6) * .12
    for s_ in (-1, 1):
        c.save(); c.translate(s_ * .3, -.6 + f * s_ * .2); c.rotate(s_ * (.3 + f))
        P.ell(s_ * .25, 0, .28, .07, (190, 160, 100), True); c.restore()
    characters.draw(c, dict(hair="crew", top="bare", top_col=(168, 146, 124), bottom="shorts", bottom_col=(58, 42, 34), skin="tan", sleeve=False, shoes="bare", ghost_face="phi_krahang"),
                    0, 0, 1.0, t=t, k=k, look=Look(t=t, dead=True, mouth="grin"), pose="ghost_float")

@_sp("phi_pret", "เปรต (สูงผอม ปากเท่ารูเข็ม)", ["thai", "buddhist", "tall"], .35)
def _(c, P, t, k, **kw):
    sway = math.sin(t * .7) * .02
    for s_ in (-1, 1):
        P.line([(s_ * .03, -.55), (s_ * .04 + sway, -.02)], (150, 150, 140), .012)
    P.curve([(-.05, -.82), (-.07, -.55), (0, -.5), (.07, -.55), (.05, -.82)], (150, 150, 140))
    for s_ in (-1, 1):
        P.line([(s_ * .05, -.8), (s_ * .12 + sway, -.55), (s_ * .1 + sway, -.3)], (150, 150, 140), .01)
    P.circ(0, -.9, .075, (182, 186, 176), shade=.45)
    for s_ in (-1, 1):
        P.ell(s_ * .026, -.91, .020, .022, (12, 10, 14), False)
        P.circ(s_ * .026, -.91, .005, (238, 62, 62), False)
        P.line([(s_ * .026, -.89), (s_ * .028, -.85)], (134, 18, 24), .006)
    P.circ(0, -.855, .006, (10, 8, 12), False)
    for i in range(5):
        P.line([(-.06 + i * .03, -.96), (-.07 + i * .035, -.99)], (90, 90, 90), .006)

@_sp("phi_tani", "นางตานี (ผีต้นกล้วย)", ["thai", "female", "plant"], .7)
def _(c, P, t, k, **kw):
    glow(c, 0, -.5, .7, (140, 230, 140), .25)
    ghost_person(c, 0, 0, 1.0, t, k, dict(hair="long", hair_len=2.2, hair_col="black", top="sabai", top_col=(78, 138, 78), sash_col=(52, 108, 52), bottom="sarong", bottom_col=(48, 96, 58), skin=(198, 224, 198), shoes="bare", ghost_face="nang_tani"),
                 dict(mouth="smile", eye=(0, .3)), pose="stand", glow_col=None)

@_sp("phi_takian", "นางตะเคียน", ["thai", "female", "tree"], .7)
def _(c, P, t, k, **kw):
    ghost_person(c, 0, 0, 1.0, t, k, dict(hair="long", hair_len=2.4, hair_col="black", top="sabai", top_col=(136, 46, 48), sash_col=(198, 156, 58), bottom="sarong", bottom_col=(106, 40, 44), skin=(214, 206, 194), necklace=True, shoes="bare", ghost_face="nang_takhian"),
                 dict(mouth="smile", squint=.3), pose="stand", glow_col=(255, 210, 150))

@_sp("phi_am", "ผีอำ (เงาดำทับตัว)", ["thai", "shadow", "night"], .8)
def _(c, P, t, k, **kw):
    for a, sc in ((.25, 1.1), (.5, 1.0), (.95, .92)):
        c.save(); c.scale(sc, sc)
        P.curve([(-.3, 0), (-.34, -.55), (-.2, -.78), (0, -.98), (.2, -.78), (.34, -.55), (.3, 0)], (8, 8, 12), False, a=a)
        c.restore()
    for s_ in (-1, 1):
        P.ell(s_ * .07, -.82, .03, .014, (240, 60, 60), False)
        glow(c, s_ * .07, -.82, .06, (255, 60, 60), .5)

@_sp("shadow_man", "เงาคนดำ", ["shadow"], .45)
def _(c, P, t, k, **kw):
    for a, w in ((.2, 1.25), (.4, 1.1), (.95, 1.0)):
        c.save(); c.scale(w, 1)
        P.curve([(-.18, 0), (-.2, -.5), (-.26, -.7), (-.1, -.76), (-.13, -.95), (0, -1.0), (.13, -.95), (.1, -.76), (.26, -.7), (.2, -.5), (.18, 0)], (6, 6, 10), False, a=a)
        c.restore()
    P.taper([(-.015,-.98),(-.11,-.93),(-.09,-.765),(-.22,-.72)],.007,.021,(91,103,127),.58)

@_sp("eyes_in_dark", "ดวงตาในความมืด", ["eyes", "night"], 1.4)
def _(c, P, t, k, col=(255, 196, 70), pairs=1, **kw):
    for i in range(pairs):
        x = (i - (pairs - 1) / 2) * .5; y = -.5 + (i % 2) * .1
        bl = blink_curve(t, 21 + i, 4.5)
        for d in (-.09, .09):
            glow(c, x + d, y, .18, col, .3)
            c.save(); c.translate(x + d, y); c.scale(.06, max(.004, .03 * (1 - bl)))
            c.move_to(-1, 0); c.curve_to(-.4, -1.2, .4, -1.2, 1, 0); c.curve_to(.4, 1.2, -.4, 1.2, -1, 0)
            c.restore(); src(c, col); c.fill()
            fill_ellipse(c, x + d, y, .008, .025 * (1 - bl), (30, 10, 0))
            fill_ellipse(c,x+d-.014,y-.007*(1-bl),.007,max(.001,.006*(1-bl)),(255,249,210),1-bl)

@_sp("hand_from_ground", "มือโผล่จากดิน", ["undead", "creepy"], .6)
def _(c, P, t, k, **kw):
    u = smooth((t % 6) / 2)
    yy = -.6 * u
    c.save(); c.rectangle(-1, -1.2, 2, 1.2); c.clip()
    P.taper([(0, .2), (0, yy - .1)], .14, .12, (180, 190, 170), outline=True)
    P.circ(0, yy - .18, .1, (180, 190, 170))
    for i, a in enumerate((-.5, -.2, .1, .4)):
        P.line([(math.sin(a) * .08, yy - .22), (math.sin(a) * .18, yy - .42 + abs(a) * .1)], (180, 190, 170), .04)
    c.restore()
    P.ell(0, 0, .3, .05, (60, 46, 34), False)

@_sp("ghost_hands", "มือผีหลายมือ", ["creepy"], 1.2)
def _(c, P, t, k, **kw):
    for i in range(5):
        x = -.6 + i * .3; ph = i * 1.3
        yy = -.4 - .25 * max(0, math.sin(t * .8 + ph))
        P.taper([(x, 0), (x + .03, yy)], .07, .06, (200, 210, 200), outline=True)
        for j in range(4):
            P.line([(x + .03, yy), (x - .04 + j * .03, yy - .12)], (200, 210, 200), .02)

@_sp("skull", "หัวกะโหลก", ["bone", "creepy"], 1.0)
def _(c, P, t, k, **kw):
    P.curve([(-.35, -.45), (-.38, -.75), (0, -.95), (.38, -.75), (.35, -.45), (.2, -.32), (.2, -.12), (-.2, -.12), (-.2, -.32)], (230, 222, 200), shade=.5)
    for s_ in (-1, 1):
        P.ell(s_ * .15, -.55, .1, .12, (30, 26, 26), False)
    P.poly([(0, -.42), (-.04, -.33), (.04, -.33)], (30, 26, 26), False)
    for i in range(-3, 4):
        P.line([(i * .05, -.22), (i * .05, -.12)], (60, 50, 50), .01)

@_sp("skeleton", "โครงกระดูก", ["bone", "undead"], .45)
def _(c, P, t, k, **kw):
    bc = (226, 220, 200)
    sw = math.sin(t * 2) * .02
    P.curve([(-.1, -.86), (-.11, -.96), (0, -1.0), (.11, -.96), (.1, -.86), (.05, -.8), (-.05, -.8)], bc)
    for s_ in (-1, 1):
        P.circ(s_ * .04, -.91, .022, INK, False)
    P.line([(0, -.8), (0, -.45)], bc, .02)
    for i in range(4):
        c.arc(0, -.72 + i * .06, .09, .1 * math.pi, .9 * math.pi); src(c, lit(bc, k)); c.set_line_width(.015); c.stroke()
    for s_ in (-1, 1):
        P.line([(s_ * .1, -.78), (s_ * .16 + sw, -.6), (s_ * .15 + sw, -.42)], bc, .016)
        P.line([(s_ * .05, -.43), (s_ * .07, -.2), (s_ * .08, 0)], bc, .018)
    P.ell(0, -.43, .08, .04, bc)

@_sp("ghost_sheet", "ผีผ้าห่ม (ตลก)", ["comic", "cute"], .6)
def _(c, P, t, k, **kw):
    yy = math.sin(t * 2) * .03
    pts = [(-.3, -.1 + yy)]
    for i in range(7):
        pts.append((-.3 + i * .1, (-.02 if i % 2 else -.1) + yy + math.sin(t * 4 + i) * .02))
    pts += [(.3, -.1 + yy), (.32, -.6 + yy), (0, -.95 + yy), (-.32, -.6 + yy)]
    P.curve(pts, (240, 240, 236), shade=.4, tension=.8)
    for s_ in (-1, 1):
        P.ell(s_ * .1, -.6 + yy, .05, .07, INK, False)
    P.ell(0, -.45 + yy, .05, .06, INK, False)

@_sp("will_o_wisp", "ดวงไฟผี (ฟ้า)", ["light", "spirit"], .8)
def _(c, P, t, k, col=(120, 200, 255), **kw):
    for i in range(3):
        ph = i * 2.1
        x = math.sin(t * .7 + ph) * .25; yy = -.5 + math.cos(t * .9 + ph) * .15
        fl = .8 + .2 * math.sin(t * 7 + ph)
        P.taper([(x,yy),(x-.05,yy+.05),(x-.12,yy+.06),(x-.17,yy+.12)],.048,.002,col,.48*fl)
        glow(c, x, yy, .35, col, .3 * fl); fill_ellipse(c, x, yy, .03, .03, (235, 245, 255))

@_sp("ghost_mist_face", "หน้าผีในหมอก", ["face", "mist"], 1.2)
def _(c, P, t, k, **kw):
    a = .35 + .25 * math.sin(t * .8)
    c.save(); c.translate(0,-.5); c.scale(.8,1)
    glow(c,0,0,.52,(220,230,230),a); c.restore()
    for s_ in (-1, 1):
        P.ell(s_ * .12, -.58, .07, .1, (10, 10, 14), False, a=a * 1.5)
    P.ell(0, -.3, .08, .12, (10, 10, 14), False, a=a * 1.5)

@_sp("phi_pop_shadow", "ผีปอบ (เงาหิวโหย)", ["thai", "shadow", "evil"], .6)
def _(c, P, t, k, **kw):
    ghost_person(c, 0, 0, 1.0, t, k, dict(age="elder", hair="long", hair_col=(32, 32, 36), hair_len=1.8, top="blouse", top_col=(44, 38, 40), bottom="sarong", bottom_col=(28, 24, 28), skin=(196, 190, 186), build="thin", shoes="bare", ghost_face="phi_pop"),
                 dict(mouth="wail", mouth_amt=.8, pupil=.4, auto_blink=False, brow="angry"), pose="reach_forward", glow_col=(200, 40, 40), float_=False)

@_sp("ghost_crawler", "ผีคลาน ผมยาว", ["female", "creepy"], 1.6)
def _(c, P, t, k, **kw):
    ph = t * .8
    for i, (sx, off) in enumerate(((-.3, 0), (.3, .5))):
        u = math.sin((ph + off) * TAU)
        P.line([(sx * .5, -.25), (sx + u * .05, -.12), (sx + .1 + u * .06, 0)], INK, .025)
    P.curve([(-.45, -.18), (-.4, -.3), (.2, -.32), (.3, -.2), (-.1, -.12)], (230, 234, 228))
    for i in range(10):
        u = i / 9
        P.line([(.25 + u * .15, -.42), (.35 + u * .2 + math.sin(t * 2 + i) * .02, -.02)], (16, 16, 20), .03)
    P.circ(.36, -.32, .12, (16, 16, 20), False)

@_sp("evil_spirit_smoke", "วิญญาณร้าย (ควันดำ)", ["evil", "smoke"], .8)
def _(c, P, t, k, **kw):
    for i in range(8):
        u = ((t * .3 + i / 8) % 1)
        glow(c,math.sin(u*7+i)*.12,-u*.9,.20+u*.22,(24,19,30),.88*(1-u))
    for s_ in (-1, 1):
        glow(c, s_ * .06, -.62, .06, (255, 50, 50), .6)

def _formation(species, formation, label, members):
    animal=REG[species]
    span=animal.aspect
    def paint(c,x,y,h,t=0,k=(1,1,1),flip=False,**kw):
        asset_frame(c,x,y,h,flip)
        for i,(dx,dy,size,facing) in enumerate(members):
            animal.draw(c,dx*span,dy,size,t=t+i*.37,k=k,flip=facing,**kw)
        c.restore()
    width=max(2*abs(dx)+size for dx,dy,size,facing in members)*span
    REG.add(f"{species}_{formation}",f"{animal.th} — {label}",[*animal.tags,"group",formation],paint,aspect=width)

for species in ("buffalo cow pig goat horse elephant deer rabbit monkey boar squirrel "
                "chicken duck parrot heron hornbill crow_fly bat butterfly fish_plain catfish "
                "turtle frog crab snail").split():
    for formation,label,members in [
        ("pair","คู่หันเข้าหากัน",[(-.38,-.06,.83,False),(.41,0,.88,True)]),
        ("young","ตัวใหญ่กับตัวเล็ก",[(-.20,-.03,.95,False),(.48,0,.43,False)]),
        ("trail","เรียงตามกัน",[(-.66,-.13,.56,False),(-.08,-.065,.74,False),(.64,0,.94,False)]),
        ("cluster","กลุ่มสี่ตัว",[(-.32,-.25,.58,True),(.34,-.21,.63,False),(-.47,-.02,.73,False),(.28,0,.82,True)]),
    ]:
        _formation(species,formation,label,members)
def _field_bird(key,name,col,wing,leg,beak,tail,crest):
    for form,label,n,air,feed in (("perched","เกาะพัก",1,False,False),("foraging","ก้มหาอาหาร",1,False,True),
                                  ("airborne","บินเดี่ยว",1,True,False),("duo","บินคู่",2,True,False),
                                  ("flock","ฝูงบินผ่าน",4,True,False)):
        def draw(c,x,y,h,t=0,k=(1,1,1),flip=False,_n=n,_air=air,_feed=feed,**kw):
            asset_frame(c,x,y,h,flip)
            for i in range(_n):
                c.save();sc=1 if _n==1 else .63+.075*i
                c.translate((i-(_n-1)*.5)*.76,(-.13*(i%2) if _air else 0));c.scale(sc,sc)
                opts=dict(fly=_air,peck=_feed);opts.update(kw)
                bird(c,t+(.83 if _feed else .0)+i*.18,k,dict(col=col,wing_col=wing,leg=leg,
                     beak=beak,tail=tail,crest=crest,belly=mix(col,(236,225,195),.4)),**opts)
                if _feed:
                    for j in range(4):fill_ellipse(c,.20+j*.043,-.01,.013,.007,lit((157,126,78),k))
                c.restore()
            c.restore()
        REG.add(f"{key}_{form}",f"{name} — {label}",["animal","bird","wildlife",form],draw,aspect=max(1.0,n*.84))

for entry in [
 ("kingfisher","นกกระเต็น",(50,138,157),(47,96,138),.13,(.22,.035),"short",False),
 ("bulbul","นกปรอด",(141,124,89),(95,94,70),.20,(.08,.026),"long",True),
 ("myna","นกเอี้ยง",(102,81,63),(66,66,65),.23,(.10,.037),"short",False),
 ("magpie_robin","นกกางเขนบ้าน",(53,62,73),(182,187,184),.22,(.08,.024),"long",False),
 ("sunbird","นกกินปลี",(185,171,70),(79,112,73),.11,(.16,.021),"short",False),
 ("sparrow","นกกระจอก",(164,126,89),(109,83,61),.14,(.061,.045),"short",False),
 ("lapwing","นกกระแตแต้แว้ด",(134,119,89),(74,76,66),.41,(.12,.031),"short",False),
 ("bee_eater","นกจาบคา",(114,161,86),(72,135,115),.10,(.17,.028),"long",False),
 ("tern","นกนางนวลแกลบ",(212,216,213),(145,162,174),.17,(.16,.029),"long",False),
 ("sandpiper","นกชายเลน",(164,150,123),(108,102,85),.31,(.17,.024),"short",False),
 ("dove","นกเขา",(182,157,145),(130,117,109),.17,(.067,.026),"fan",False),
 ("hoopoe","นกกะรางหัวขวาน",(202,143,93),(86,84,76),.20,(.19,.026),"fan",True),
 ("pitta","นกแต้วแล้ว",(70,135,100),(58,109,149),.27,(.106,.041),"short",False),
 ("waxwing","นกแวกซ์วิง",(175,145,120),(105,102,103),.17,(.079,.032),"short",True),
 ("swallow","นกนางแอ่น",(60,86,113),(46,61,85),.09,(.055,.03),"long",False),
 ("canary","นกคีรีบูน",(226,193,82),(168,158,79),.17,(.058,.039),"short",False),
 ("finch","นกฟินช์",(173,121,105),(103,102,91),.15,(.058,.048),"short",False),
 ("starling","นกกิ้งโครง",(82,94,101),(69,81,94),.23,(.125,.027),"short",False),
 ("wagtail","นกเด้าลม",(156,166,159),(70,76,78),.25,(.081,.026),"long",False),
 ("roller_bird","นกตะขาบทุ่ง",(87,155,170),(74,102,151),.18,(.12,.048),"short",False),
]:_field_bird(*entry)
from .hero_pack import TEAMS
from .familiar_anatomy import SPECIES, draw_familiar

def _familiar(team,title,col,form,label):
    power, crest = TEAMS[team][2:]
    def draw(c,x,y,h,t=0,k=(1,1,1),flip=False,**kw):
        asset_frame(c,x,y,h,flip)
        draw_familiar(Pen(c,k,ol=.014),form,power,crest,col,t,kw.get("speed",1))
        c.restore()
    REG.add(f"{team}_{form}",f"{label}แห่ง{title}",["familiar",team,form],draw,aspect=SPECIES[form][1])

for team,(title,col,*_) in TEAMS.items():
    for form,label in (("moth","ผีเสื้อแก้ว"),("glider","ภูตร่อน"),("sprite","ภูตละออง"),
                       ("crawler","แมงลาดตระเวน"),("beetle","ด้วงเกราะ"),("hopper","แมลงกระโดด"),
                       ("snail","หอยส่งสาร"),("ray","กระเบนลอยฟ้า"),("coilworm","หนอนขด"),("imp","ภูตจิ๋ว")):
        _familiar(team,title,col,form,label)
from .fauna_atlas import install as _install_fauna
_install_fauna(REG)
from .exp_creatures import install as _install_exp
_install_exp(REG)
REG_COUNT = len(REG)
