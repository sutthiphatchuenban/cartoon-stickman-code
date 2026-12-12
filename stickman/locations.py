# -*- coding: utf-8 -*-
"""100 ready-made locations = 20 layouts x 5 moods (day, dusk, night, horror, memory).

    from stickman import locations
    loc = locations.get("village_night")          # Location object (cached)
    loc.floor_y          # ground line where mid-distance feet stand (world y)
    loc.spots["door"]    # named ground anchor (x, y) for placing characters
    loc.k                # light tint -> pass to characters/props drawn in this place
    loc.height_at(y)     # adult height in px for a character standing at ground y
    loc.layers           # [Layer] back-to-front ; layers with p > 1 are FOREGROUND (drawn after actors)
    loc.overlay(ctx, t)  # moving fog/dust/fireflies etc (screen space, after actors)
    loc.ambience         # suggested sound id for this place+mood
World space: picture is 1920 x 800 at camera (960, 400, zoom 1). Locations extend from x=-300 to 2700
so the camera can pan. Ground for actors is between y = floor_y and ~ floor_y + 140.
"""
import math, random
import cairo
from .core import *
from . import scenery as SC, props as PR
from . import set_paint as art
from . import place_art

X0, X1, Y0, Y1 = -320, 2720, -160, 960
Q = dict(ss=1.5)            # texture resolution used while building layers (lower = faster previews)

MOODS = {
    "day": dict(th="กลางวัน", sky=((0, (118, 168, 214)), (.7, (190, 216, 234)), (1, (226, 236, 240))), k=(1, 1, 1),
                haze=(200, 216, 226), lights=False, celestial="sun", stars=0, fog=((226, 234, 238), .10), grade=None,
                dust=(255, 250, 230), win_night=False),
    "dusk": dict(th="เย็น/โพล้เพล้", sky=((0, (40, 36, 74)), (.5, (150, 88, 104)), (.85, (236, 150, 92)), (1, (250, 192, 124))),
                 k=(1.0, .84, .72), haze=(220, 150, 120), lights=True, celestial="sunset", stars=0, fog=((230, 160, 120), .18),
                 grade=None, dust=(255, 210, 160), win_night=False),
    "night": dict(th="กลางคืน", sky=((0, (4, 6, 14)), (.6, (14, 22, 40)), (1, (30, 44, 62))), k=(.58, .68, .9),
                  haze=(40, 56, 76), lights=True, celestial="moon", stars=700, fog=((110, 130, 156), .28), grade=None,
                  dust=(200, 215, 235), win_night=True),
    "horror": dict(th="สยองขวัญ", sky=((0, (2, 6, 4)), (.6, (8, 22, 16)), (1, (22, 42, 32))), k=(.46, .6, .52),
                   haze=(30, 60, 46), lights=False, celestial="moon_dim", stars=150, fog=((80, 140, 110), .42), grade="cold",
                   dust=(170, 230, 190), win_night=True),
    "memory": dict(th="ความทรงจำ (ซีเปีย)", sky=((0, (150, 180, 206)), (.7, (206, 220, 226)), (1, (232, 232, 226))), k=(1.0, .96, .88),
                   haze=(226, 220, 200), lights=False, celestial="sun", stars=0, fog=((236, 222, 196), .14), grade="sepia",
                   dust=(255, 245, 220), win_night=False),
}

# ================================================================ Layer
class Layer:
    def __init__(self, draw, p=1.0, box=(X0, Y0, X1, Y1), ss=None):
        self.draw_fn, self.p, self.box, self.ss = draw, p, box, ss
        self.surf = None
        self.recorded = []          # catalog draws baked into this layer (id, x, y, h)

    def build(self, ss=None):
        ss = ss or self.ss or Q["ss"]
        x0, y0, x1, y1 = self.box
        self.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, int((x1 - x0) * ss), int((y1 - y0) * ss))
        c = cairo.Context(self.surf); c.scale(ss, ss); c.translate(-x0, -y0)
        old = Q["ss"]; Q["ss"] = ss
        self.recorded = []
        with record_draws(self.recorded):
            self.draw_fn(c)
        Q["ss"] = old
        self.surf.flush(); self._ss = ss

    def paint(self, ctx, alpha=1.0):
        if self.surf is None:
            self.build()
        ctx.save(); ctx.translate(self.box[0], self.box[1]); ctx.scale(1 / self._ss, 1 / self._ss)
        ctx.set_source_surface(self.surf, 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR)
        if alpha < 1:
            ctx.paint_with_alpha(alpha)
        else:
            ctx.paint()
        ctx.restore()

# ================================================================ painting helpers
def sky(c, M, y1=700, seed=11):
    src(c,M["sky"][-1][1]); c.paint()
    vgrad(c, (X0, Y0, X1, y1), [(o, col) for o, col in M["sky"]])
    if M["stars"]:
        r = random.Random(7)
        for _ in range(M["stars"]):
            x, y = r.uniform(X0, X1), r.uniform(Y0, y1 * .7); s = r.uniform(.6, 1.8)
            fill_ellipse(c, x, y, s, s, (220, 228, 240), r.uniform(.2, .8) * (1 - (y - Y0) / (y1 - Y0)) ** .5)
    ce = M["celestial"]
    if ce == "sun":
        sx=420+M.get("place_seed",0)%1160
        glow(c,sx,108,500,(255,240,200),.28)
        fill_ellipse(c,sx,108,46,46,(255,246,214))
    elif ce == "sunset":
        glow(c, 1500, y1 - 230, 800, (255, 170, 100), .35); fill_ellipse(c, 1500, y1 - 230, 70, 70, (255, 200, 130))
    elif ce == "moon":
        glow(c, 1760, 70, 260, (170, 200, 230), .3)
        c.push_group(); c.arc(1760, 70, 34, 0, TAU); src(c, (236, 238, 228)); c.fill()
        c.set_operator(cairo.OPERATOR_CLEAR); c.arc(1745, 60, 31, 0, TAU); c.fill(); c.pop_group_to_source(); c.paint()
    elif ce == "moon_dim":
        glow(c, 1760, 70, 300, (150, 220, 170), .22); fill_ellipse(c, 1760, 70, 34, 34, (200, 226, 200), .8)
    paint_noise(c, (X0, Y0, X1, y1 * .6), mix(M["haze"], (255, 255, 255), .2), 280, .18, 11, gamma=2.2, ss=.2)
    c.save(); c.scale(1,.34)
    paint_noise(c,(X0,110/.34,X1,(y1*.67)/.34),mix(M["haze"],M["sky"][-1][1],.5),
                230,.37,46,gamma=1.7,ss=.18)
    c.restore()
    art.cloudbank(c,M,seed+M.get("place_seed",0),180 if y1>550 else 125)

def far_col(M, base=(40, 60, 50), amt=.55):
    return mix(lit(base, M["k"]), M["haze"], amt)

def ground(c, M, y0, col, seed=1, y1=Y1, tuft_col=None, speck=True):
    k = M["k"]; base = lit(col, k)
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *C(mix(base, M["haze"], .35))); g.add_color_stop_rgba(.25, *C(base)); g.add_color_stop_rgba(1, *C(shade(base, .55)))
    c.rectangle(X0, y0, X1 - X0, y1 - y0); c.set_source(g); c.fill()
    c.save(); c.rectangle(X0, y0, X1 - X0, y1 - y0); c.clip()
    paint_noise(c, (X0, y0, X1, y1), shade(base, .6), 160, .35, seed, gamma=1.4, ss=.3)
    if speck:
        mask_speckles(c, (X0, y0, X1, y1), .012, mix(base, (255, 255, 255), .3), seed + 1, .45, 1, 2, .2, .9, Q["ss"])
        mask_speckles(c, (X0, y0, X1, y1), .012, shade(base, .55), seed + 2, .45, 1, 2, .2, .9, Q["ss"])
    c.restore()
    if "place_seed" in M:place_art.surface(c,M,y0,seed+M["place_seed"],"grass" if tuft_col else "earth")
    if tuft_col:
        r = random.Random(seed)
        tc = lit(tuft_col, k)
        for _ in range(int((X1 - X0) * .35)):
            x, y = r.uniform(X0, X1), r.uniform(y0 + 4, y1)
            hh = r.uniform(6, 16) * (.6 + .9 * (y - y0) / (y1 - y0))
            for d in (-1, 0, 1):
                round_line(c, [(x, y), (x + d * hh * .45 + r.uniform(-2, 2), y - hh)], tc, 1.6, .75)

def put(c, reg, id, x, y, h, M, far=0.0, **kw):
    """Draw a scenery/prop asset into a layer; far>0 fades it toward the haze colour (distance)."""
    if far > 0:
        reg.draw(c, id, x, y, h, k=M["k"], silhouette=far_col(M, (60, 70, 66), far), **kw) if reg is SC.REG else reg.draw(c, id, x, y, h, k=M["k"], **kw)
    else:
        reg.draw(c, id, x, y, h, k=M["k"], **kw)

def treeline(c, M, y, h, seed, amt=.6, kinds=("tree_round", "tree_dark", "tree_mango", "tree_tamarind"), n=24, x0=X0, x1=X1):
    r = random.Random(seed)
    # A continuous understory ties individual crowns to the ground, not a row of cutouts.
    P=Pen(c)
    edge=[(x,y-h*(.32+.11*math.sin(x/91+seed)+.08*math.sin(x/27)+r.uniform(-.05,.05)))
          for x in range(x0-40,x1+51,24)]
    P.poly(edge+[(x1+50,y+12),(x0-40,y+12)],far_col(M,(49,82,67),amt+.07),False)
    for i in range(n):
        x = x0 + (i + r.uniform(-.3, .3)) * (x1 - x0) / n
        SC.REG.draw(c, r.choice(kinds), x, y + r.uniform(-6, 6), h * r.uniform(.75, 1.2), k=M["k"],
                    silhouette=far_col(M, (40, 66, 48), amt), seed=i)

def room(c, M, wall=(150, 112, 80), floor=(120, 86, 60), fy=650, kind="planks", base=True):
    k = M["k"]
    wc = lit(wall, k)
    vgrad(c, (X0, Y0, X1, fy), [(0, shade(wc, .7)), (1, wc)])
    if kind == "planks":
        for i, x in enumerate(range(X0, X1, 64)):
            src(c, shade(wc, .9 + (i * 37 % 11) / 60)); c.rectangle(x, Y0, 62, fy - Y0); c.fill()
            src(c, shade(wc, .55)); c.rectangle(x + 62, Y0, 2, fy - Y0); c.fill()
            cy=fy-85-(i*73)%370; cx=x+18+(i*11)%26
            for j in (0,1,2):
                span=14+j*14
                smooth_line(c,[(cx-j*2,cy-span*2),(cx-3-j*2,cy-span*.4),
                               (cx+1-j*2,cy),(cx-j*2,cy+span)],
                            shade(wc,.63),1.3,.61)
    elif kind == "plaster":
        paint_noise(c, (X0, Y0, X1, fy), shade(wc, .8), 220, .4, 5, gamma=1.5, ss=.3)
    elif kind == "tiles":
        for x in range(X0, X1, 60):
            for y in range(int(fy) - 300, int(fy), 60):
                c.rectangle(x, y, 58, 58); src(c, mix(wc, (255, 255, 255), .25)); c.fill()
    if base:
        c.rectangle(X0, fy - 26, X1 - X0, 26); src(c, shade(wc, .6)); c.fill()
    fc = lit(floor, k)
    c.rectangle(X0, fy, X1 - X0, Y1 - fy); src(c, fc); c.fill()
    for depth in (.08,.20,.38,.66,.98):
        yy=fy+(Y1-fy)*depth
        round_line(c,[(X0,yy),(X1,yy)],shade(fc,.6),1+depth,.63)
        round_line(c,[(X0,yy+1+depth),(X1,yy+1+depth)],mix(fc,wc,.55),1+depth,.72)
    vx=1130
    for x in range(X0-300,X1+300,128):
        round_line(c, [(x,fy),(vx+(x-vx)*1.84,Y1)],shade(fc,.67),2,.7)
    vgrad(c, (X0, fy, X1, Y1), [(0, (0, 0, 0), .35), (.3, (0, 0, 0), 0), (1, (0, 0, 0), .35)])
    P=Pen(c)
    for edge,corner in ((X0,170),(X1,1830)):
        P.poly([(edge,Y0),(corner,72),(corner,fy),(edge,fy+157)],shade(wc,.69),False)
        P.line([(edge,fy+131),(corner,fy-23)],shade(wc,.49),12)
    P.poly([(X0,Y0),(X1,Y0),(1830,72),(170,72)],shade(wc,.72),False)
    P.rect(170,70,1660,15,shade(wc,.58),False)
    P.rect(170,86,1660,4,mix(wc,fc,.35),False)
    if kind=="planks":
        for x in (170,576,1224,1814):
            art.timber(c,M,(x,84),(x,fy-18),23)
    else:
        P.rect(170,fy-153,1660,116,shade(wc,.91),False)
        P.rect(170,fy-156,1660,5,shade(wc,.7),False)
    vgrad(c,(X0,86,X1,265),[(0,(38,31,29),.21),(1,(38,31,29),0)])

    if "place_seed" in M:place_art.room_trim(c,M,fy,wc,kind)

def window(c, M, x, y, w, h, bars=0, shutters=True, curtain=None):
    k = M["k"]
    c.save(); c.rectangle(x, y, w, h); c.clip()
    vgrad(c, (x, y, x + w, y + h), [(0, M["sky"][0][1]), (1, M["sky"][-1][1])])
    if M["celestial"] in ("moon", "moon_dim"):
        fill_ellipse(c, x + w * .7, y + h * .3, w * .08, w * .08, (230, 236, 224))
    SC.REG.draw(c, "tree_round", x + w * .3, y + h * 1.1, h * .9, k=M["k"], silhouette=far_col(M, (40, 60, 50), .3))
    c.restore()
    for i in range(1, bars + 1):
        round_line(c, [(x + i * w / (bars + 1), y), (x + i * w / (bars + 1), y + h)], lit((50, 50, 54), k), 6)
    fr = lit((86, 60, 42), k)
    c.rectangle(x - 10, y - 10, w + 20, h + 20); src(c, fr); c.set_line_width(14); c.stroke()
    round_line(c, [(x + w / 2, y), (x + w / 2, y + h)], fr, 8)
    if shutters:
        for s_ in (-1, 1):
            xx = x - 10 if s_ < 0 else x + w + 10
            c.move_to(xx, y - 10); c.line_to(xx + s_ * w * .35, y - 16); c.line_to(xx + s_ * w * .35, y + h + 16); c.line_to(xx, y + h + 10)
            c.close_path(); src(c, lit((120, 84, 56), k)); c.fill()
            for j in range(1,9):
                yy=y+j*h/10
                round_line(c,[(xx,yy),(xx+s_*w*.32,yy+(j-4)*1.6)],lit((77,58,43),k),4)
    Pen(c,k).poly([(x-18,y+h+6),(x+w+25,y+h+6),(x+w+34,y+h+15),(x-24,y+h+15)],(141,106,79),False)
    if curtain:
        PR.REG.draw(c, "curtain", x + w / 2, y + h + 10, h + 30, k=k, col=curtain)
    if M["lights"] is False and M["win_night"]:
        pass

def light_shafts(c, M, x, y, w, h, n=4, a=.07):
    col = mix(M["sky"][-1][1], (255, 255, 255), .4)
    for i in range(n):
        xx = x + i * w / n
        c.move_to(xx, y); c.line_to(xx + w / n * .5, y); c.line_to(xx + w / n * .5 - 320, y + h); c.line_to(xx - 320, y + h); c.close_path()
        src(c, col, a); c.fill()

def _var(M, salt=0):
    """Seeded dressing for '<id>@N'. Returns None for the plain id so the original picture is unchanged."""
    s = M.get("seed", 0)
    return random.Random(s * 7919 + salt) if s else None

def _pick(R, default, options):
    return R.choice(options) if R else default

CURTAINS = [(150, 70, 70), (80, 110, 140), (106, 139, 129), (190, 150, 80), (130, 90, 140), (200, 190, 170)]
RUNNERS = [(125, 78, 63), (114, 70, 62), (70, 96, 120), (120, 110, 70), (96, 70, 100)]

def lamp_pool(c, M, x, y, r=420, col=(255, 190, 110), a=.3):
    if M["lights"]:
        glow(c, x, y, r, col, a)

# ================================================================ Location
class Location:
    def __init__(self, id, layout, mood, th, spec, seed=0):
        self.id, self.layout, self.mood, self.th = id, layout, mood, th
        self.seed = seed
        self.M = place_art.palette(MOODS[mood],layout,mood,seed)
        self.k = self.M["k"]
        self.grade = self.M["grade"]
        self.floor_y = spec.get("floor", 640)
        self.spots = spec.get("spots", {})
        self.adult_h = spec.get("adult_h", 330)
        self.interior = spec.get("interior", False)
        amb=spec.get("amb", {})
        self.ambience = amb.get(mood,amb.get(self.M.get("amb_mood"),amb.get("any")))
        self.tags = spec.get("tags", [])
        self._spec = spec
        self._layers = None
        self._angle_layers = {}
        self._obstacles = {}
        from . import location_angles as LA
        self.angle_kit = LA.get_kit(layout, spec)
        self.fog_band = spec.get("fog_band", (self.floor_y - 260, self.floor_y + 160))

    def painted_layers(self, specs):
        layers=[Layer(fn,p) for p,fn in specs]
        back=next(layer for layer in reversed(layers) if layer.p<=1)
        draw=back.draw_fn
        def paint(c):
            c.save()
            draw(c)
            c.restore()
            place_art.finish(c,self.M,self.interior)
        back.draw_fn=paint
        return layers

    @property
    def layers(self):
        if self._layers is None:
            self._layers = self.painted_layers(self._spec["layers"](self.M))
        return self._layers

    def has_real_angle(self, angle):
        from . import location_angles as LA
        return bool(angle) and (angle in LA.REAL_PAINTED_ANGLES or angle in (self._spec.get("angles") or {}))

    def layers_for(self, angle="eye"):
        if not angle or angle in ("eye", "front") or not self.has_real_angle(angle):
            return self.layers
        if angle not in self._angle_layers:
            from . import location_angles as LA
            self._angle_layers[angle] = self.painted_layers(LA.build_layers(self, angle))
        return self._angle_layers[angle]

    def height_at(self, y, base=None):
        """Perspective: adult height at ground y (feet). Further up the screen = smaller."""
        base = base or self.adult_h
        return base * (1 + (y - self.floor_y - 60) / 520)

    def ensure_obstacles(self, angle="eye"):
        """Baked ground props in this view: [{x0,x1,y0,y1,label}, ...] world coords.

        Built from the draw calls recorded while the background layers were painted,
        so it sees wheel/fender overhang of the actual art rather than a guess.
        Only prop-registry pieces standing on the actor ground band are kept.
        """
        cached = self._obstacles.get(angle)
        if cached is not None:
            return cached
        from .staging import (solid_width, mount_for, screen_box, is_hazard,
                              is_baked_hazard)
        out, seen = [], set()
        for L in self.layers_for(angle):
            if L.p > 1.0:            # foreground layer paints in front of actors
                continue
            if L.surf is None:
                L.build()
            for id, x, y, h in getattr(L, "recorded", ()):
                if h < 10:
                    continue
                if id in PR.REG:
                    kind = "prop"
                elif id in SC.REG and (is_hazard(id) or is_baked_hazard(id)):
                    kind = "scenery"      # carts/stalls/shrines baked as scenery
                else:
                    continue
                if not (self.floor_y - 70 <= y <= self.floor_y + 170):
                    continue
                if mount_for(id) != "floor":
                    continue
                key = (id, round(x, 1), round(y, 1), round(h, 1))
                if key in seen:
                    continue
                seen.add(key)
                reg = PR.REG if kind == "prop" else SC.REG
                wu = solid_width(id, kind) or reg[id].aspect or .5
                out.append(screen_box(x, y, h, wu, kind="obstacle", label=id))
        self._obstacles[angle] = out
        return out

    def overlay(self, ctx, t, cam=(960, 400, 1)):
        M = self.M
        fc, fa = M["fog"]
        y0, y1 = self.fog_band
        if fa > 0:
            from .effects import fog_band
            fog_band(ctx, t, fc, fa, 12, y0, y1, seed=3)
            if self.mood in ("night", "horror"):
                fog_band(ctx, t, shade(fc, .8), fa * .7, 22, y0 + 120, H, seed=4)
        from .effects import dust_motes, fireflies
        dust_motes(ctx, t, 50, 5, M["dust"], a=.3)
        if self.mood in ("night", "horror") and not self.interior and "forest" in self.tags + [self.layout]:
            fireflies(ctx, t, 14, 9, (190, 255, 170) if self.mood == "horror" else (220, 255, 170))

    def thumb(self, c, w, h, ss=.3, angle="eye"):
        sc = w / W
        c.save(); c.scale(sc, h / H)
        c.translate(W / 2, H / 2); c.translate(-960, -400)
        for L in self.layers_for(angle):
            if L.surf is None or getattr(L, "_ss", 0) < ss:
                L.build(ss)
            L.paint(c)
        c.restore()
        c.save(); c.scale(sc, h / H); self.overlay(c, 1.3); c.restore()
        if self.grade == "sepia":
            src(c, (112, 84, 40), .32); c.rectangle(0, 0, w, h); c.fill()
        elif self.grade == "cold":
            src(c, (20, 50, 40), .2); c.rectangle(0, 0, w, h); c.fill()

    def free(self):
        self._layers = None
        self._angle_layers = {}
        self._obstacles = {}

REG = Registry()
LAYOUTS = {}

def angle_kit(layout_name):
    from . import location_angles as LA
    return LA.get_kit(layout_name, LAYOUTS.get(layout_name))

def layout(name, th, tags, floor=640, spots=None, amb=None, interior=False, adult_h=330, fog_band=None,
           angles=None, angle_kit=None):
    def deco(fn):
        LAYOUTS[name] = dict(layers=fn, floor=floor, spots=spots or {}, amb=amb or {}, interior=interior, adult_h=adult_h,
                             tags=tags, th=th,
                             **({"fog_band": fog_band} if fog_band else {}),
                             **({"angles": angles} if angles else {}),
                             **({"angle_kit": tuple(angle_kit)} if angle_kit else {}))
        for mood, M in MOODS.items():
            lid = f"{name}_{mood}"
            REG.pop(lid, None); _cache.pop(lid, None)   # allow re-definition (story.py is re-loaded by render workers)
            REG.add(lid, f"{th} ({M['th']})", tags + [mood], None, dict(layout=name, mood=mood), aspect=W / H)
            REG[lid].thumb = (lambda c, w, h, _l=lid: get(_l).thumb(c, w, h))
        return fn
    return deco

_cache = {}
def split_angle(lid):
    """'soi_alley_night@3#reverse' -> ('soi_alley_night@3', 'reverse'). Plain ids return None."""
    clean, sep, ang = str(lid).partition("#")
    return clean, (ang.strip() if sep and ang.strip() else None)

def split_variant(lid):
    """'soi_alley_night@3[#angle]' -> ('soi_alley_night', 3). Plain ids return seed 0."""
    clean, _ = split_angle(lid)
    base, _, n = clean.partition("@")
    return base, (int(n) if n.isdigit() else (None if n else 0))

def exists(lid):
    base, seed = split_variant(lid)
    return base in REG and seed is not None

def get(lid):
    lid, _ = split_angle(lid)
    if lid not in _cache:
        base, seed = split_variant(lid)
        if base not in REG or seed is None:
            raise KeyError(f"unknown location '{lid}'. See catalog/index.md (locations); variants look like 'soi_alley_night@3'")
        name, mood = REG[base].params["layout"], REG[base].params["mood"]
        _cache[lid] = Location(lid, name, mood, REG[base].th, LAYOUTS[name], seed)
    return _cache[lid]

def release(keep=()):
    for k_ in list(_cache):
        if k_ not in keep:
            _cache[k_].free(); del _cache[k_]

AMB_EXT = {"day": "amb_birds_day", "dusk": "amb_evening_insects", "night": "amb_crickets_night", "horror": "amb_night_dead_silence", "memory": "amb_birds_day"}
AMB_INT = {"day": "amb_room_day", "dusk": "amb_room_day", "night": "amb_room_night", "horror": "amb_night_dead_silence", "memory": "amb_room_day"}

# ================================================================ 20 layouts
@layout("village", "หมู่บ้านริมทุ่ง", ["exterior", "village", "thai"], floor=660,
        spots=dict(left=(520, 700), center=(960, 710), right=(1400, 700), house_door=(470, 640), far=(1700, 650), road=(1150, 760)),
        amb=AMB_EXT)
def _(M):
    def far(c):
        sky(c, M)
        art.ridge(c,M,463,205,17)
        treeline(c, M, 470, 150, 3, .65)
    def mid(c):
        ground(c, M, 455, (120, 110, 80), 2, tuft_col=(90, 110, 70))
        art.paddies(c,M,454,558,1490,34)
        # Left and right shoulders at each depth. The bend skirts the shrine
        # at (1250, 660), then passes through the road spot at (1150, 760).
        shoulders = [(515,1640,1672), (550,1582,1640), (610,1450,1558),
                     (660,1368,1528), (700,1260,1480), (760,982,1372),
                     (850,774,1430), (Y1,570,1570)]
        P = Pen(c,M["k"])
        P.poly([(l,y) for y,l,r in shoulders] + [(r,y) for y,l,r in reversed(shoulders)],
               (161,124,82),False)
        for u in (.33,.64):
            P.line([(l+(r-l)*u,y) for y,l,r in shoulders],(178,145,104),4,smooth_=True)
        for x, h, sd in ((1500, 340, 1), (1720, 290, 2), (2050, 360, 3), (2350, 300, 4)):
            art.palm(c,M,x,470,h,sd)
        put(c,SC.REG,"sala",1530,530,124,M)
        art.stilt_home(c,M,920,600,231,M["lights"])
        PR.REG.draw(c,"fence_bamboo",180,616,120,k=M["k"])
        art.stilt_home(c,M,380,640,349,M["lights"])
        R = _var(M, 1)
        for x in (150, 700, 1100):
            put(c, SC.REG, "banana_plant", x, 650 + (x % 3) * 10, 200, M, seed=x + (R.randint(1, 999) if R else 0))
        PR.REG.draw(c, "spirit_house", 1250, 660, 150, k=M["k"], t=0)
        if not R or R.random() < .6:
            put(c, SC.REG, "clothesline", 700, 690, 140, M)
        # NOTE: @N variants no longer bake a vehicle at x=1620 next to the `far`
        # spot (x=1700); parked vehicles are staged as checked `things` instead.
    def fg(c):
        r = random.Random(4)
        for x in range(X0, X1, 8):
            hh = r.uniform(30, 90)
            round_line(c, [(x, Y1), (x + r.uniform(-14, 14), Y1 - hh - 40)], lit((14, 16, 12), M["k"]), 3, .9)
    return [(.3, far), (1.0, mid), (1.3, fg)]

@layout("rice_field", "ทุ่งนากว้าง", ["exterior", "field", "farm", "thai"], floor=640,
        spots=dict(left=(500, 690), center=(960, 700), right=(1450, 690), hut=(1650, 600), dike=(960, 650)), amb=AMB_EXT)
def _(M):
    def far(c):
        sky(c, M)
        art.ridge(c,M,463,327,45)
        art.ridge(c,M,479,186,52,True)
        treeline(c, M, 480, 90, 5, .7, n=30)
    def mid(c):
        ground(c, M, 470, (110, 140, 80), 6)
        art.paddies(c,M,470,Y1,1320,18)
        Pen(c,M["k"]).poly([(X0,796),(X0,741),(1580,585),(1680,583)],(150,133,77),False)
        for i, x in enumerate((200, 900, 1600, 2300)):
            art.palm(c,M,x,500,300+(i%2)*60,i)
        SC.REG.draw(c, "hut_field", 1650, 610, 220, k=M["k"])
        PR.REG.draw(c, "scarecrow", 520, 640, 200, k=M["k"])
        for i,(x,y,h) in enumerate([(130,725,70),(415,811,96),(1675,768,91),(1780,805,105),(2170,819,120)]):
            SC.REG.draw(c,"rice_plants",x,y,h,k=M["k"],seed=i,gold=M.get("mood")=="dusk")
    def fg(c):
        SC.REG.draw(c, "grass_tall", -100, Y1, 260, k=M["k"], silhouette=lit((20, 26, 16), M["k"]))
        SC.REG.draw(c, "grass_tall", 2300, Y1, 240, k=M["k"], silhouette=lit((20, 26, 16), M["k"]), seed=3)
    return [(.3, far), (1.0, mid), (1.3, fg)]

@layout("forest_path", "ทางเดินในป่า", ["exterior", "forest"], floor=650,
        spots=dict(left=(450, 700), center=(960, 700), right=(1450, 700), far=(1250, 620)),
        amb={"day": "amb_forest_day", "dusk": "amb_evening_insects", "night": "amb_crickets_night", "horror": "amb_night_dead_silence", "memory": "amb_forest_day"})
def _(M):
    def far(c):
        sky(c, M, seed=32)
        r = random.Random(1)
        art.ridge(c,M,547,260,13)
        treeline(c,M,558,210,64,.48,n=37)
        for i in range(30):
            x = r.uniform(X0, X1)
            SC.REG.draw(c, "tree_round", x, 560, r.uniform(300, 480), k=M["k"], silhouette=far_col(M, (40, 66, 48), .75), seed=i)
    def mid(c):
        ground(c, M, 540, (96, 84, 60), 8, tuft_col=(70, 100, 60))
        c.move_to(700, 540); c.curve_to(900, 600, 700, 760, 500, Y1); c.line_to(1500, Y1); c.curve_to(1300, 760, 1150, 600, 1200, 540)
        c.close_path(); src(c, lit((150, 120, 84), M["k"]), .55); c.fill()
        art.forest_floor(c,M,8)
        art.bamboo(c,M,1323,593,378,91)
        for x,y,h in [(154,621,114),(492,637,82),(1379,621,97),(1715,648,124)]:
            put(c,SC.REG,"bush",x,y,h,M,seed=x)
        for x, h, kind in ((60, 620, "tree_dark"), (380, 520, "tree_tamarind"), (1620, 560, "tree_round"), (1980, 640, "tree_dark"), (2400, 560, "tree_banyan")):
            SC.REG.draw(c, kind, x, 640, h, k=M["k"], seed=x)
        for x in (250, 1300, 1800):
            SC.REG.draw(c, "fern", x, 660, 120, k=M["k"], t=0)
        SC.REG.draw(c, "log_fallen", 1450, 690, 70, k=M["k"])
        SC.REG.draw(c, "mushrooms", 1530, 690, 40, k=M["k"])
    def fg(c):
        SC.REG.draw(c, "tree_dark", -200, Y1 + 60, 1100, k=M["k"], silhouette=lit((8, 12, 10), M["k"]))
        SC.REG.draw(c, "vines_hanging", 2350, 500, 620, k=M["k"], silhouette=lit((10, 14, 10), M["k"]))
    return [(.35, far), (1.0, mid), (1.3, fg)]

@layout("deep_forest", "ป่าลึกทึบ", ["exterior", "forest", "horror"], floor=650,
        spots=dict(left=(450, 700), center=(960, 710), right=(1450, 700), stand=(300, 650)),
        amb={"day": "amb_forest_day", "dusk": "amb_evening_insects", "night": "amb_crickets_night", "horror": "amb_night_dead_silence", "memory": "amb_forest_day"})
def _(M):
    def far(c):
        sky(c, M)
        r = random.Random(2)
        for i in range(40):
            x = r.uniform(X0, X1); w = r.uniform(10, 34)
            lean=r.uniform(-65,65); tone=far_col(M,(40,54,50),r.uniform(.33,.73))
            P=Pen(c)
            P.poly([(x-w,581),(x+w,581),(x+w*.48+lean,Y0),(x-w*.48+lean,Y0)],tone,False)
            P.taper([(x+lean*.46,286),(x+lean*.55-52,180),(x+lean*.55-120,131)],w*.62,1,tone)
        treeline(c,M,569,174,61,.46,n=45)
        vgrad(c, (X0, 300, X1, 640), [(0, M["haze"], 0), (.6, M["haze"], .55), (1, M["haze"], 0)])
    def mid(c):
        SC.REG.draw(c, "tree_dark", 1000, 160, 900, k=M["k"], silhouette=lit((10, 16, 14), M["k"]))
        ground(c, M, 560, (50, 64, 54), 9, tuft_col=(60, 80, 64))
        art.forest_floor(c,M,29)
        art.bamboo(c,M,733,562,430,62)
        for x in (118,545,1170,1830):
            put(c,SC.REG,"fern",x,619,83,M,seed=x)
        for px, py, rx, ry in ((780, 680, 170, 28), (1350, 760, 210, 34)):
            fill_ellipse(c, px, py, rx, ry, lit((40, 60, 76), M["k"]), .95)
            fill_ellipse(c, px - rx * .2, py - ry * .1, rx * .25, ry * .2, mix(M["sky"][-1][1], (255, 255, 255), .5), .5)
        SC.REG.draw(c, "hunting_stand", 300, 660, 640, k=M["k"])
        PR.REG.draw(c, "sacred_thread", 300, 680, 70, k=M["k"])
        for x in (1250, 1620, 1950, 2300):
            SC.REG.draw(c, "tree_dark", x, 640, 700, k=M["k"], seed=x)
        SC.REG.draw(c, "vines_hanging", 1700, 300, 500, k=M["k"])
    def fg(c):
        SC.REG.draw(c, "bush", 2350, Y1 + 30, 380, k=M["k"], silhouette=lit((6, 9, 8), M["k"]))
        SC.REG.draw(c, "bush", -150, Y1 + 30, 420, k=M["k"], silhouette=lit((6, 9, 8), M["k"]), seed=2)
    return [(.35, far), (1.0, mid), (1.3, fg)]

@layout("under_house", "ใต้ถุนบ้าน", ["exterior", "house", "thai", "horror"], floor=650,
        spots=dict(left=(450, 690), center=(1000, 700), right=(1500, 690), jars=(330, 660), clothes=(950, 640)),
        amb=AMB_EXT, fog_band=(380, 800))
def _(M):
    def back(c):
        sky(c,M,580,seed=54)
        treeline(c,M,523,235,84,.52)
        for i, x in enumerate(range(-150, 2700, 260)):
            SC.REG.draw(c, "banana_plant", x + (i * 47) % 90, 520, 360, k=M["k"], silhouette=far_col(M, (24, 40, 30), .45), seed=i)
        ground(c, M, 500, (70, 64, 50), 12)
        for x in (-120,480,1090,1690,2300):
            art.timber(c,M,(x-170,-58),(x+102,172),46)
        art.timber(c,M,(X0,112),(X1,112),72)
        r = random.Random(302)
        for _ in range(140):
            x, y = r.uniform(X0, X1), r.uniform(510, Y1); a = r.uniform(-.5, .5)
            c.save(); c.translate(x, y); c.rotate(a)
            ellipse_path(c, 0, 0, r.uniform(18, 40), r.uniform(4, 8)); src(c, lit((110, 96, 60), M["k"]), .7); c.fill(); c.restore()
        for x in (420, 900, 1380, 1860):
            art.timber(c,M,(x,544),(x+4,99),28)
        PR.REG.draw(c, "water_jar", 330, 660, 170, k=M["k"]); PR.REG.draw(c, "water_jar", 470, 650, 130, k=M["k"])
        PR.REG.draw(c, "sarong_hanging", 980, 560, 240, k=M["k"])
        PR.REG.draw(c, "bench_bamboo", 1600, 690, 90, k=M["k"])
        SC.REG.draw(c, "woodpile", 2100, 680, 110, k=M["k"])
    def front(c):
        for x in (105,1775,2350):
            art.timber(c,M,(x,880),(x+9,-95),66)
            art.timber(c,M,(x,226),(x+178,46),32)
        art.timber(c,M,(X0,39),(X1,39),89)
        c.rectangle(X0, Y0, X1 - X0, 110); src(c, lit((8, 8, 8), M["k"])); c.fill()
        for x in range(X0, X1, 150):
            c.rectangle(x, -50, 40, 60); src(c, lit((14, 12, 10), M["k"])); c.fill()
        SC.REG.draw(c, "banana_plant", 2550, Y1, 820, k=M["k"], silhouette=lit((8, 12, 10), M["k"]), seed=9)
    return [(1.0, back), (1.15, front)]

@layout("bedroom", "ห้องนอนบ้านไม้", ["interior", "house", "thai"], floor=660, interior=True,
        spots=dict(bed=(960, 700), window=(1530, 660), door=(380, 660), left=(600, 700), right=(1350, 700)), amb=AMB_INT)
def _(M):
    def back(c):
        R = _var(M, 2)
        room(c, M, _pick(R, (130, 96, 70), [(130, 96, 70), (150, 120, 86), (120, 100, 90), (160, 140, 110)]), (110, 80, 56), 660)
        window(c, M, 1400, 170, 260, 260, curtain=_pick(R, (150, 70, 70), CURTAINS))
        PR.REG.draw(c, "door_wood", 380, 660, 420, k=M["k"])
        PR.REG.draw(c, "photo_frame", 800, 330, 110, k=M["k"])
        PR.REG.draw(c, "calendar", 1050, 350, 120, k=M["k"])
        PR.REG.draw(c, "wardrobe_mirror", 2000, 660, 420, k=M["k"])
        art.runner(c,M,956,662,730,100,_pick(R,(125,78,63),RUNNERS))
        if R:
            kind = R.choice(["fan_stand", "basket_bamboo", "cardboard_box", "suitcase", "radio_old", None])
            if kind:
                PR.REG.draw(c, kind, 1720, 690, {"fan_stand": 190, "basket_bamboo": 80, "cardboard_box": 90, "suitcase": 90, "radio_old": 60}[kind], k=M["k"], t=0)
            if R.random() < .5:
                PR.REG.draw(c, "wall_clock", 1250, 260, 80, k=M["k"], time_=R.randint(0, 719))
        PR.REG.draw(c, "bed_wood", 960, 689, 240, k=M["k"])
        PR.REG.draw(c, "mat_mattress", 960, 606, 143, k=M["k"])
        PR.REG.draw(c, "mosquito_net", 960, 690, 380, k=M["k"])
        if M["lights"]:
            PR.REG.draw(c, "oil_lamp", 1300, 690, 90, k=(1, 1, 1))
            glow(c, 1300, 650, 500, (255, 180, 100), .22)
        else:
            light_shafts(c, M, 1400, 170, 260, 600)
    return [(1.0, back)]

@layout("kitchen", "ครัวไทยบ้านไม้", ["interior", "house", "food", "thai"], floor=660, interior=True,
        spots=dict(stove=(520, 690), table=(1260, 700), left=(400, 700), right=(1600, 700), door=(2050, 660)), amb=AMB_INT)
def _(M):
    def back(c):
        room(c, M, (170, 150, 120), (140, 120, 96), 660, "plaster")
        for x in range(X0, X1, 26):
            for y in range(Y0, 300, 26):
                c.rectangle(x + (y // 26 % 2) * 13, y, 13, 24); src(c, lit((140, 120, 92), M["k"]), .35); c.fill()
        for x in (40, 1000, 1900):
            c.rectangle(x - 22, Y0, 44, 840); src(c, lit((60, 50, 40), M["k"])); c.fill()
        window(c, M, 1400, 160, 200, 180, bars=4, shutters=False)
        art.cabinet(c,M,220,662,586,147,((130,98,66),(190,161,115)))
        for y in (261,355):
            art.shelf(c,M,306,y,474)
        R = _var(M, 3)
        goods = [("rice_pot",76),("sticky_rice_basket",74),("bowl_rice",52),("bottle_liquor",88)]
        if R:
            goods = [R.choice([("rice_pot",76),("sticky_rice_basket",74),("bowl_rice",52),("bottle_liquor",88),("pinto",80),("water_jar",70)]) for _ in range(4)]
        for i,(asset,h) in enumerate(goods):
            PR.REG.draw(c,asset,365+i*110,255,h,k=M["k"],t=0)
        for j in range(4):PR.REG.draw(c,"plate_food",398+j*91,349,44,k=M["k"])
        PR.REG.draw(c, "rice_pot", 520, 510, 187, k=M["k"], fire=True, steam=False, t=0)
        PR.REG.draw(c, "bench_bamboo", 1260, 700, 120, k=M["k"])
        PR.REG.draw(c, "bowl_rice", 1180, 648, 50, k=M["k"]); PR.REG.draw(c, "sticky_rice_basket", 1350, 648, 70, k=M["k"])
        PR.REG.draw(c, "water_jar", 1750, 690, 200, k=M["k"])
        kind = _pick(R, "basket_bamboo", ["basket_bamboo", "gas_cylinder", "plastic_crate", "ice_chest", "bucket"])
        PR.REG.draw(c, kind, 800, 690, {"basket_bamboo": 90, "gas_cylinder": 110, "plastic_crate": 80, "ice_chest": 80, "bucket": 70}[kind], k=M["k"])
        PR.REG.draw(c, "door_slat_thai", 2050, 660, 420, k=M["k"])
        lamp_pool(c, M, 1100, 300, 700, a=.2)
    return [(1.0, back)]

@layout("living_room", "ห้องนั่งเล่น (ทีวี หิ้งพระ)", ["interior", "house"], floor=660, interior=True,
        spots=dict(tv=(500, 690), sofa=(1100, 700), altar=(1700, 600), door=(2150, 660), center=(960, 700)), amb=AMB_INT)
def _(M):
    def back(c):
        R = _var(M, 4)
        room(c, M, _pick(R, (190, 176, 150), [(190, 176, 150), (176, 190, 180), (200, 170, 160), (186, 180, 200)]), (120, 96, 70), 660, "plaster")
        window(c,M,645,142,298,216,shutters=False,curtain=_pick(R,(106,139,129),CURTAINS))
        art.runner(c,M,1120,663,817,132,_pick(R,(114,70,62),RUNNERS))
        art.cabinet(c,M,344,683,344,114,((115,77,51),(164,125,85)))
        PR.REG.draw(c, "tv_old", 500, 563, 230, k=M["k"], on=M["lights"], static=False)
        PR.REG.draw(c, "cabinet", 220, 690, 360, k=M["k"])
        art.settee(c,M,866,696,459)
        PR.REG.draw(c, "altar_buddha", 1700, 420, 200, k=M["k"], t=0)
        PR.REG.draw(c, "photo_frame", 1200, 360, 130, k=M["k"]); PR.REG.draw(c, "wall_clock", 1050, 270, 100, k=M["k"], time_=R.randint(0, 719) if R else 600)
        kind = _pick(R, "fan_stand", ["fan_stand", "fan_stand", "ice_chest", "basket_bamboo", "radio_old"])
        PR.REG.draw(c, kind, 1450, 690, {"fan_stand": 190, "ice_chest": 80, "basket_bamboo": 80, "radio_old": 60}[kind], k=M["k"], on=False)
        PR.REG.draw(c, "door_wood", 2150, 660, 420, k=M["k"])
        window(c, M, 2380, 200, 200, 220, curtain=_pick(R, (80, 110, 140), CURTAINS))
        if M["lights"]:
            PR.REG.draw(c, "bulb_hanging", 1000, 200, 300, k=(1, 1, 1))
            glow(c, 1000, 160, 800, (255, 210, 140), .18)
    return [(1.0, back)]

@layout("temple", "ลานวัด", ["exterior", "temple", "thai", "spiritual"], floor=660,
        spots=dict(left=(500, 700), center=(960, 710), right=(1450, 700), hall=(1300, 620), bell=(300, 660)),
        amb={"day": "amb_temple_day", "dusk": "amb_evening_insects", "night": "amb_crickets_night", "horror": "amb_night_dead_silence", "memory": "amb_temple_day"})
def _(M):
    def far(c):
        sky(c, M)
        treeline(c, M, 520, 200, 11, .6)
        put(c,SC.REG,"pagoda_gold",866,535,373,M)
        put(c,SC.REG,"chedi",1882,539,290,M)
    def mid(c):
        ground(c, M, 520, (196, 186, 166), 13, speck=True)
        art.fieldstone(c,M,X0,527,X1-X0,26,2)
        for y in (572,612,675,775,903):
            round_line(c,[(X0,y),(X1,y)],lit((149,131,108),M["k"]),2,.6)
        R = _var(M, 5)
        for x in (65,668,1786,2262):
            put(c,SC.REG,"bush_flower",x,567,78,M,seed=x + (R.randint(1, 999) if R else 0))
        for i in range(-10, 30):
            round_line(c, [(i * 160, 520), (i * 160 * 1.6 - 600, Y1)], lit((150, 140, 124), M["k"]), 2, .5)
        SC.REG.draw(c, "temple_hall", 1300, 600, 520, k=M["k"])
        SC.REG.draw(c, _pick(R, "tree_banyan", ["tree_banyan", "tree_rain", "tree_tamarind", "tree_mango"]), 380, 640, 560, k=M["k"])
        SC.REG.draw(c, "sala", 2250, 640, 300, k=M["k"])
        SC.REG.draw(c, "buddha_statue", 760, 650, 220, k=M["k"])
        SC.REG.draw(c, "tree_frangipani", 1850, 660, 280, k=M["k"])
        PR.REG.draw(c, "incense", 760, 690, 60, k=M["k"], t=0)
        if R:
            for x in R.sample([1560, 1640, 2050, 2450], R.randint(1, 3)):
                kind = R.choice(["garland", "candle_group", "basket_bamboo", "stool_plastic", "pinto"])
                PR.REG.draw(c, kind, x, 690, {"garland": 90, "candle_group": 80, "basket_bamboo": 100, "stool_plastic": 90, "pinto": 100}[kind], k=M["k"], t=0)
    def fg(c):
        SC.REG.draw(c, "tree_frangipani", -150, Y1 + 40, 700, k=M["k"], silhouette=lit((16, 18, 14), M["k"]))
    return [(.3, far), (1.0, mid), (1.3, fg)]

@layout("cemetery", "ป่าช้า", ["exterior", "cemetery", "horror"], floor=660,
        spots=dict(left=(450, 700), center=(960, 710), right=(1450, 700), gate=(300, 650), grave=(1200, 660)),
        amb={"day": "amb_forest_day", "dusk": "amb_evening_insects", "night": "amb_crickets_night", "horror": "amb_night_dead_silence", "memory": "amb_forest_day"})
def _(M):
    def far(c):
        sky(c, M)
        treeline(c, M, 540, 220, 13, .55, kinds=("tree_dead", "tree_dark", "tree_tamarind"))
    def mid(c):
        ground(c, M, 520, (90, 84, 66), 14, tuft_col=(80, 90, 60))
        for x in range(631,2600,307):
            put(c,SC.REG,"wall_cemetery",x,560,157,M,seed=x)
        P=Pen(c,M["k"])
        P.poly([(269,555),(374,555),(735,694),(1290,Y1),(529,Y1),(608,708)],(121,109,83),False)
        for i,x in enumerate((641,812,1390,1635,1850)):
            PR.REG.draw(c,"chedi_small",x,550+i%2*14,62+i%3*13,k=M["k"])
        put(c,SC.REG,"tree_dead",72,621,413,M)
        SC.REG.draw(c, "cemetery_gate", 300, 650, 360, k=M["k"])
        for i, x in enumerate((800, 1000, 1250, 1500, 1750, 2000)):
            PR.REG.draw(c, "grave_stone" if i % 2 else "chedi_small", x, 620 + (i % 3) * 30, 110 + (i % 2) * 40, k=M["k"])
        SC.REG.draw(c, "tree_dead", 2400, 660, 560, k=M["k"])
        SC.REG.draw(c, "dirt_mound", 1150, 720, 60, k=M["k"])
    def fg(c):
        SC.REG.draw(c, "grass_tall", 2500, Y1, 300, k=M["k"], silhouette=lit((12, 14, 10), M["k"]))
    return [(.3, far), (1.0, mid), (1.3, fg)]

@layout("river", "ท่าน้ำริมแม่น้ำ", ["exterior", "river", "thai"], floor=660,
        spots=dict(pier=(600, 640), left=(400, 700), center=(960, 710), right=(1450, 700), boat=(1500, 600)),
        amb={"day": "amb_river_day", "dusk": "amb_river_day", "night": "amb_river_night", "horror": "amb_river_night", "memory": "amb_river_day"})
def _(M):
    def far(c):
        sky(c, M)
        treeline(c, M, 440, 150, 21, .7, n=30)
        for x in (300, 1100, 1900):
            art.stilt_home(c,M,x,451,123,M["lights"])
    def mid(c):
        g = cairo.LinearGradient(0, 440, 0, 640)
        g.add_color_stop_rgba(0, *C(mix(lit((70, 110, 120), M["k"]), M["sky"][-1][1], .4))); g.add_color_stop_rgba(1, *C(lit((40, 70, 80), M["k"])))
        c.rectangle(X0, 440, X1 - X0, 200); c.set_source(g); c.fill()
        r = random.Random(4)
        for _ in range(160):
            x, y = r.uniform(X0, X1), r.uniform(450, 630)
            round_line(c, [(x, y), (x + r.uniform(20, 60), y)], mix(M["sky"][-1][1], (255, 255, 255), .3), 1.5, .35)
        ground(c, M, 630, (110, 96, 70), 22, tuft_col=(80, 110, 60))
        art.waterlight(c,M,459,626,1420,24)
        P=Pen(c,M["k"])
        P.poly([(X0,621),(315,605),(730,636),(1080,626),(1560,644),(2080,614),
                (X1,631),(X1,659),(2040,642),(1560,664),(1110,647),(710,658),(300,632),(X0,645)],
               (147,137,100),False)
        for x in (103,920,1817):
            put(c,SC.REG,"water_hyacinth",x,614,50,M,seed=x)
        SC.REG.draw(c, "pier", 600, 660, 300, k=M["k"])
        PR.REG.draw(c, "boat_wood", 1500, 615, 110, k=M["k"], t=0)
        SC.REG.draw(c, "water_hyacinth", 2100, 600, 60, k=M["k"])
        SC.REG.draw(c, "tree_willow", 2300, 680, 420, k=M["k"])
        PR.REG.draw(c, "fishing_net", 900, 690, 120, k=M["k"])
        art.palm(c,M,1750,633,334,59)
    def fg(c):
        SC.REG.draw(c, "grass_tall", -150, Y1, 280, k=M["k"], silhouette=lit((14, 18, 12), M["k"]))
    return [(.3, far), (1.0, mid), (1.3, fg)]

@layout("market", "ตลาดสด", ["exterior", "market", "thai", "city"], floor=680,
        spots=dict(left=(450, 720), center=(960, 730), right=(1450, 720), stall=(700, 680), cart=(1700, 690)),
        amb={"day": "amb_market", "dusk": "amb_market", "night": "amb_city_night", "horror": "amb_night_dead_silence", "memory": "amb_market"})
def _(M):
    def far(c):
        sky(c, M)
        for x,y,h in ((-170,619,392),(311,627,444),(802,617,372),(1312,628,505),(1904,624,435),(2435,620,452)):
            put(c,SC.REG,"shophouse",x,y,h,M,lit_=M["lights"])
    def mid(c):
        ground(c, M, 640, (130, 126, 120), 31, speck=True)
        R = _var(M, 6)
        cols = [(170,73,53),(66,123,128),(203,157,69),(101,134,90)]
        if R:
            cols = [R.choice([(170,73,53),(66,123,128),(203,157,69),(101,134,90),(150,70,120),(60,90,150),(214,120,60)]) for _ in cols]
        for (x,y,h,_c0),col in zip(((247,712,364,0),(700,680,307,0),(1292,653,240,0),(2050,704,365,0)),cols):
            put(c,SC.REG,"market_stall",x,y,h,M,col=col)
        SC.REG.draw(c, "noodle_cart", 1720, 700, 230, k=M["k"], t=0)
        PR.REG.draw(c, "stool_plastic", 1850, 720, 70, k=M["k"])
        PR.REG.draw(c, "stool_plastic", 1600, 725, 70, k=M["k"], col=(60, 120, 200))
        smooth_line(c,[(X0,69),(480,186),(1040,220),(1630,166),(X1,32)],lit((73,62,50),M["k"]),4)
        for x,y in ((280,166),(600,201),(920,217),(1280,205),(1630,166)):
            round_line(c,[(x,y),(x,y+25)],lit((70,59,46),M["k"]),2)
            PR.REG.draw(c,"lantern_paper",x,y+92,70,k=M["k"],lit_=M["lights"],t=0)
        for i,(x,y) in enumerate([(57,724),(449,710),(1490,690)]):
            PR.REG.draw(c,"basket_bamboo",x,y,82-i*9,k=M["k"])
    return [(.5, far), (1.0, mid)]

@layout("city_street", "ถนนในเมือง", ["exterior", "city", "road"], floor=680,
        spots=dict(left=(450, 720), center=(960, 730), right=(1450, 720), bus_stop=(1900, 690), shop=(500, 690)),
        amb={"day": "amb_city_day", "dusk": "amb_city_day", "night": "amb_city_night", "horror": "amb_night_dead_silence", "memory": "amb_city_day"})
def _(M):
    def far(c):
        sky(c, M)
        for i, x in enumerate(range(-200, 2800, 260)):
            SC.REG.draw(c, "condo_tower", x, 600, 420 + (i * 97) % 260, k=M["k"], silhouette=far_col(M, (80, 90, 110), .55))
    def mid(c):
        for x,h,kind in [(-85,497,"shophouse"),(486,545,"shophouse"),(1110,362,"house_concrete"),(1656,513,"shophouse"),(2250,464,"shophouse")]:
            put(c,SC.REG,kind,x,640,h,M,lit_=M["lights"])
        ground(c, M, 640, (150, 146, 140), 41, speck=True)
        c.rectangle(X0, 760, X1 - X0, 200); src(c, lit((70, 72, 76), M["k"])); c.fill()
        art.fieldstone(c,M,X0,746,X1-X0,16,1)
        P=Pen(c,M["k"])
        for i in range(6):
            x=846+i*64
            P.poly([(x,774),(x+28,774),(x+106,Y1),(x+63,Y1)],(205,201,178),False)
        for x in range(X0, X1, 220):
            c.rectangle(x, 860, 110, 12); src(c, lit((230, 220, 160), M["k"])); c.fill()
        for x in (300, 1100, 1900):
            SC.REG.draw(c, "electric_pole", x, 650, 560, k=M["k"])
            PR.REG.draw(c, "street_lamp", x + 60, 650, 520, k=M["k"], lit_=M["lights"], t=0)
        SC.REG.draw(c, "bus_stop", 1900, 690, 260, k=M["k"])
        PR.REG.draw(c, "trash_bin", 800, 700, 80, k=M["k"])
        R = _var(M, 7)
        veh = _pick(R, "motorbike", ["motorbike", "car_sedan", "taxi_car", "tuk_tuk", "songthaew", "van_passenger"])
        # Parked in the gap between the center (960) and right (1450) actor spots,
        # not on top of the right spot.  Vehicles that would not fit the gap are
        # still checked by the engine when a story places them as `things`.
        PR.REG.draw(c, veh, 1206, 720, {"motorbike": 140, "car_sedan": 150, "taxi_car": 150, "tuk_tuk": 160, "songthaew": 170, "van_passenger": 170}[veh], k=M["k"],
                    flip=bool(R and R.random() < .5), lights=M["lights"], col=_pick(R, (180, 40, 40), [(180, 40, 40), (40, 80, 150), (220, 220, 214), (30, 30, 34), (90, 130, 90)]))
        if R and R.random() < .6:
            PR.REG.draw(c, R.choice(["vending_machine", "potted_plants_row", "plastic_crate"]), 640, 690, 150, k=M["k"], lit_=M["lights"])
    return [(.4, far), (1.0, mid)]

@layout("classroom", "ห้องเรียน", ["interior", "school"], floor=660, interior=True,
        spots=dict(board=(960, 660), desk1=(600, 760), desk2=(1300, 760), door=(2100, 660), teacher=(1350, 680)),
        amb={"day": "amb_room_day", "dusk": "amb_room_day", "night": "amb_room_night", "horror": "amb_night_dead_silence", "memory": "amb_room_day"})
def _(M):
    def back(c):
        room(c, M, (226, 216, 180), (150, 120, 90), 660, "plaster")
        art.wallmap(c,M,262,188,265,250)
        art.cabinet(c,M,1482,658,284,119,((128,99,71),(175,141,92)))
        art.shelf(c,M,1492,369,240)
        P=Pen(c,M["k"])
        for j in range(15):
            hh=39+(j*19)%45
            P.rect(1507+j*14,363-hh,11,hh,((118,76,63),(91,122,111),(161,133,77))[j%3],False)
        PR.REG.draw(c, "blackboard", 960, 520, 360, k=M["k"])
        P=Pen(c,M["k"])
        P.line([(1024,374),(1090,250),(1164,374),(1024,374)],(198,202,166),3)
        P.line([(1090,250),(1090,374),(1104,374),(1104,360),(1090,360)],(157,178,151),2)
        R = _var(M, 9)
        PR.REG.draw(c, "wall_clock", 1400, 190, 90, k=M["k"], time_=R.randint(420, 960) if R else 480)
        for x in (-150, 2300):
            window(c, M, x, 160, 260, 280, shutters=False)
        PR.REG.draw(c, "door_wood", 2000, 660, 430, k=M["k"], col=(90, 110, 140))
        for i in range(3):
            PR.REG.draw(c, "fluorescent", 400 + i * 600, 57, 70, k=M["k"], lit_=M["lights"] or M.get("mood")=="day", t=0)
    def desks(c):
        for row in range(2):
            for i in range(4):
                R = _var(M, 10 + row * 4 + i)
                if not R or R.random() < .85:
                    PR.REG.draw(c, "school_desk", 350 + i * 420 + row * 60 + (R.uniform(-25, 25) if R else 0), 790 + row * 120, 150 + row * 30, k=M["k"])
    return [(1.0, back), (1.15, desks)]

@layout("school_yard", "หน้าโรงเรียน/สนาม", ["exterior", "school"], floor=660,
        spots=dict(left=(450, 700), center=(960, 710), right=(1450, 700), flag=(1900, 650), tree=(500, 660)), amb=AMB_EXT)
def _(M):
    def far(c):
        sky(c, M)
        treeline(c, M, 500, 160, 31, .6)
    def mid(c):
        ground(c, M, 560, (170, 140, 100), 51)
        c.rectangle(X0, 560, X1 - X0, 40); src(c, lit((150, 150, 146), M["k"])); c.fill()
        P=Pen(c,M["k"])
        P.poly([(690,615),(1470,615),(1950,843),(352,843)],(157,116,80),False)
        P.line([(690,615),(1470,615),(1950,843),(352,843),(690,615)],(212,191,145),4)
        P.line([(1053,615),(1125,843)],(212,191,145),3)
        P.ell(1076,692,91,23,None,(207,185,143))
        put(c,SC.REG,"school_building",492,542,280,M)
        put(c,SC.REG,"school_building",1170,568,549,M)
        SC.REG.draw(c, "tree_rain", 400, 680, 430, k=M["k"])
        round_line(c, [(1900, 680), (1900, 220)], lit((200, 200, 204), M["k"]), 8)
        c.rectangle(1904, 222, 110, 70); src(c, lit((180, 50, 50), M["k"])); c.fill()
        for yy,hh,col in [(234,12,(225,222,203)),(246,23,(52,69,122)),(269,12,(225,222,203))]:
            c.rectangle(1904,yy,110,hh);src(c,lit(col,M["k"]));c.fill()
        SC.REG.draw(c, "swing_tree", 2350, 690, 260, k=M["k"], swing=False)
    return [(.3, far), (1.0, mid)]

@layout("hospital", "ทางเดินโรงพยาบาล", ["interior", "hospital"], floor=660, interior=True,
        spots=dict(left=(450, 700), center=(960, 710), right=(1450, 700), door1=(500, 660), door2=(1500, 660), bed=(2200, 700)),
        amb={"day": "amb_hospital", "dusk": "amb_hospital", "night": "amb_hospital", "horror": "amb_night_dead_silence", "memory": "amb_hospital"})
def _(M):
    def back(c):
        room(c, M, (210, 220, 216), (180, 186, 184), 660, "tiles")
        P=Pen(c,M["k"])
        P.rect(751,234,396,213,(74,102,103),False)
        P.rect(764,248,370,184,(138,178,176),False)
        for i in range(6):
            P.rect(774+i*60,264,44,81,((199,209,187),(170,191,179))[i%2],False)
        P.rect(751,393,396,11,(206,210,191),False)
        art.cabinet(c,M,735,648,430,186,((121,154,146),(199,207,190)))
        for x in (237,1262,1682):
            P.rect(x,348,82,92,(222,224,204),False)
            P.rect(x+32,362,18,44,(77,128,113),False);P.rect(x+18,375,46,17,(77,128,113),False)
        c.rectangle(X0, 420, X1 - X0, 18); src(c, lit((120, 170, 160), M["k"])); c.fill()
        for x in (500, 1500):
            PR.REG.draw(c, "door_wood", x, 660, 430, k=M["k"], col=(190, 196, 200))
            c.rectangle(x - 60, 200, 120, 26); src(c, lit((60, 120, 110), M["k"])); c.fill()
        PR.REG.draw(c, "hospital_bed", 2200, 700, 170, k=M["k"])
        PR.REG.draw(c, "iv_stand", 2450, 700, 280, k=M["k"])
        PR.REG.draw(c, "chair_wood", 1000, 700, 150, k=M["k"])
        for x in (500,1500):
            P.rect(x-92,271,184,157,(131,151,148),False)
            P.rect(x-82,281,164,136,(155,184,182),False)
            P.rect(x-91,542,183,49,(174,178,167),False)
            P.line([(x-46,400),(x+21,296)],(195,211,197),8,.55)
        for i in range(4):
            PR.REG.draw(c, "fluorescent", 200 + i * 650, 64, 70, k=M["k"], lit_=M.get("mood")!="horror", t=0)
    return [(1.0, back)]

@layout("rural_road", "ถนนลูกรังชนบท", ["exterior", "road", "village"], floor=660,
        spots=dict(left=(450, 700), center=(960, 720), right=(1450, 700), far=(1000, 600), sign=(1700, 660)), amb=AMB_EXT)
def _(M):
    def far(c):
        sky(c, M)
        art.ridge(c,M,487,302,41)
        treeline(c, M, 490, 120, 41, .7, n=26)
    def mid(c):
        ground(c, M, 480, (110, 130, 70), 61, tuft_col=(90, 120, 60))
        art.paddies(c,M,480,605,1460,66)
        put(c,SC.REG,"shack",1540,523,141,M)
        c.move_to(940, 480); c.line_to(1060, 480); c.line_to(1700, Y1); c.line_to(300, Y1); c.close_path()
        src(c, lit((170, 124, 84), M["k"])); c.fill()
        r = random.Random(5)
        for _ in range(300):
            y = r.uniform(490, Y1); w_ = (y - 480) / 480
            x = 1000 + r.uniform(-1, 1) * (60 + 640 * w_)
            fill_ellipse(c, x, y, 2 + 3 * w_, 1 + 2 * w_, lit((130, 92, 64), M["k"]), .7)
        for off in (-1,1):
            smooth_line(c,[(1000+off*23,483),(1005+off*110,600),(984+off*235,745),(965+off*398,Y1)],
                        lit((132,99,70),M["k"]),8,.44)
        for i, (x, y, h) in enumerate(((880, 520, 140), (760, 600, 280), (560, 720, 520))):
            SC.REG.draw(c, "electric_pole", x, y, h, k=M["k"])
        PR.REG.draw(c, "signpost_warning", 1700, 660, 160, k=M["k"])
        R = _var(M, 8)
        if R:
            veh = R.choice(["pickup_truck", "songthaew", "motorbike", "oxcart", "bicycle"])
            # Far up the road between the center (960) and right (1450) spots,
            # never on the `far` mark (1000,600).
            PR.REG.draw(c, veh, 1220, 610, {"pickup_truck": 95, "songthaew": 105, "motorbike": 80, "oxcart": 95, "bicycle": 70}[veh], k=M["k"], flip=R.random() < .5, lights=M["lights"])
        SC.REG.draw(c, _pick(R, "tree_round", ["tree_round", "tree_mango", "tree_tamarind", "tree_rain"]), 2200, 640, 360, k=M["k"])
        SC.REG.draw(c, "bush", 1500, 640, 90, k=M["k"])
    return [(.3, far), (1.0, mid)]

@layout("mountain_view", "ยอดเขา/หน้าผา", ["exterior", "mountain"], floor=660,
        spots=dict(left=(450, 700), center=(960, 710), edge=(1500, 680), rock=(600, 680)), amb={"any": "amb_wind_soft"})
def _(M):
    def far(c):
        sky(c, M, 800)
        art.ridge(c,M,471,468,21)
        art.ridge(c,M,570,397,33,True)
        art.cloudbank(c,M,80,524)
        art.ridge(c,M,754,276,16,True)
        art.ridge(c,M,950,179,9,True)
    def mid(c):
        c.move_to(X0, 620); c.curve_to(400, 590, 1000, 600, 1600, 640); c.line_to(1700, Y1); c.line_to(X0, Y1); c.close_path()
        src(c, lit((110, 110, 90), M["k"])); c.fill()
        c.save(); c.move_to(X0, 620); c.curve_to(400, 590, 1000, 600, 1600, 640); c.line_to(1700, Y1); c.line_to(X0, Y1); c.close_path(); c.clip()
        mask_speckles(c, (X0, 580, 1700, Y1), .02, lit((80, 80, 70), M["k"]), 71, .6, 1, 3, .2, 1, Q["ss"])
        c.restore()
        P=Pen(c,M["k"])
        edge=[(1410,633),(1510,620),(1604,642),(1583,691),(1646,719),(1628,780),(1700,826)]
        P.poly(edge+[(1590,Y1),(1430,Y1)],(108,99,84),False)
        for i in range(1,len(edge)-1):
            x,y=edge[i]
            P.poly([(x,y),edge[i+1],(x-30, y+136)],shade((126,113,92),.85+i%2*.18),False)
        SC.REG.draw(c, "tree_pine", 300, 640, 360, k=M["k"]); SC.REG.draw(c, "tree_pine", 120, 660, 300, k=M["k"])
        SC.REG.draw(c, "rock", 600, 690, 110, k=M["k"])
        SC.REG.draw(c, "tent_camp", 900, 680, 120, k=M["k"])
    return [(.25, far), (1.0, mid)]

@layout("abandoned_house", "บ้านร้าง", ["interior", "house", "horror", "abandoned"], floor=660, interior=True,
        spots=dict(left=(450, 700), center=(960, 710), right=(1450, 700), stairs=(1900, 660), mirror=(600, 660)),
        amb={"any": "amb_night_dead_silence", "day": "amb_room_day", "memory": "amb_room_day"})
def _(M):
    def back(c):
        room(c, M, (110, 100, 86), (90, 76, 60), 660, "plaster")
        paint_noise(c, (X0, Y0, X1, 660), (40, 34, 28), 120, .45, 81, gamma=1.6)
        P=Pen(c,M["k"]); r=random.Random(81)
        for x,y,w,h in [(95,101,215,180),(671,390,191,129),(1402,100,267,217),(1692,482,172,142)]:
            rim=[(x+w*.5+math.cos(j*TAU/24)*w*.5*r.uniform(.77,1.08),
                  y+h*.5+math.sin(j*TAU/24)*h*.5*r.uniform(.83,1.08)) for j in range(24)]
            P.poly(rim,(76,66,55),False)
            c.save();c.move_to(*rim[0])
            for q in rim[1:]:c.line_to(*q)
            c.close_path();c.clip();art.fieldstone(c,M,x-22,y-20,w+45,h+42,7);c.restore()
        art.timber(c,M,(156,69),(432,229),23)
        SC.REG.draw(c, "crack_wall", 400, 500, 300, k=M["k"]); SC.REG.draw(c, "crack_wall", 1300, 420, 240, k=M["k"], seed=3)
        SC.REG.draw(c, "cobweb", 267, 297, 218, k=M["k"]); SC.REG.draw(c, "cobweb", 1760, 282, 205, k=M["k"], flip=True)
        window(c, M, 1000, 170, 280, 260, bars=0, shutters=False)
        for i in range(4):
            round_line(c, [(990 + i * 20, 160 + i * 50), (1300 - i * 15, 200 + i * 60)], lit((70, 50, 36), M["k"]), 14)
        PR.REG.draw(c, "mirror_round", 600, 660, 330, k=M["k"])
        PR.REG.draw(c, "stairs_wood", 1900, 660, 560, k=M["k"])
        PR.REG.draw(c, "chair_wood", 1350, 690, 170, k=M["k"])
        PR.REG.draw(c, "doll_creepy", 1350, 590, 70, k=M["k"])
        PR.REG.draw(c, "chain_hanging", 2300, 300, 260, k=M["k"], t=0)
        light_shafts(c, M, 1000, 170, 280, 600, 3, .1)
    return [(1.0, back)]

@layout("beach", "ชายหาด", ["exterior", "beach", "sea"], floor=660,
        spots=dict(left=(450, 700), center=(960, 710), right=(1450, 700), water=(1200, 600)),
        amb={"day": "amb_waves", "dusk": "amb_waves", "night": "amb_waves", "horror": "amb_waves", "memory": "amb_waves"})
def _(M):
    def far(c):
        sky(c, M, 520,seed=72)
        P=Pen(c)
        for x,w,h in [(320,530,62),(1870,428,97)]:
            P.curve([(x,473),(x+w*.2,462),(x+w*.38,471-h*.6),(x+w*.52,471-h),
                     (x+w*.69,471-h*.62),(x+w*.87,459),(x+w,473)],far_col(M,(81,114,111),.5),False)
        g = cairo.LinearGradient(0, 470, 0, 620)
        g.add_color_stop_rgba(0, *C(mix(lit((60, 130, 170), M["k"]), M["sky"][-1][1], .5))); g.add_color_stop_rgba(1, *C(lit((50, 120, 150), M["k"])))
        c.rectangle(X0, 470, X1 - X0, 160); c.set_source(g); c.fill()
        r = random.Random(3)
        for _ in range(200):
            x, y = r.uniform(X0, X1), r.uniform(475, 620)
            round_line(c, [(x, y), (x + r.uniform(15, 50), y)], mix(M["sky"][-1][1], (255, 255, 255), .5), 1.4, .4)
    def mid(c):
        points=[(x,601+24*math.sin(x/410)+7*math.sin(x/97)) for x in range(X0-30,X1+60,24)]
        P=Pen(c,M["k"])
        P.poly(points+[(X1+60,Y1),(X0-30,Y1)],(215,190,141),False)
        P.poly(points+[(x,y+22+8*math.sin(x/154)) for x,y in reversed(points)],(169,164,133),False)
        P.line(points,(226,233,212),6,.84,smooth_=True)
        art.waterlight(c,M,477,572,1470,61)
        r=random.Random(91)
        for _ in range(280):
            x=r.uniform(X0,X1);y=r.uniform(643,Y1)
            fill_ellipse(c,x,y,r.uniform(1.4,5.2),1.2,lit((163,144,112),M["k"]),.6)
        for x,h,seed in ((155,628,83),(306,429,4),(1870,482,19),(2410,602,95)):
            art.palm(c,M,x,702,h,seed)
        PR.REG.draw(c, "boat_wood", 1500, 600, 80, k=M["k"], t=0)
        SC.REG.draw(c, "rocks_small", 900, 720, 60, k=M["k"])
    return [(.3, far), (1.0, mid)]

for mood,base,label,colors,tint,fog,sky_body in [
    ("firstlight","dusk","แสงแรก",[(79,90,137),(200,153,153),(251,211,167)],(.93,.84,.82),.24,"sunset"),
    ("overcast","day","ฟ้าครึ้ม",[(98,115,126),(163,177,178),(202,205,195)],(.77,.83,.85),.20,None),
    ("golden","day","แดดสีทอง",[(127,162,180),(236,183,125),(253,214,145)],(1.08,.90,.66),.12,"sunset"),
    ("bluehour","night","ฟ้าสีน้ำเงินหลังตะวันตก",[(26,40,85),(71,92,143),(147,143,173)],(.65,.72,1.03),.19,"moon"),
    ("misty","day","เช้าหมอกลง",[(139,163,155),(191,204,188),(223,223,201)],(.84,.94,.84),.52,None),
]:
    M=dict(MOODS[base],th=label,sky=tuple(zip((0,.65,1),colors)),k=tint,haze=colors[-1],
           celestial=sky_body,fog=(colors[1],fog),stars=35 if mood=="bluehour" else 0,amb_mood=base)
    MOODS[mood]=M
    for name,spec in LAYOUTS.items():
        lid=f"{name}_{mood}"
        item=REG.add(lid,f"{spec['th']} ({label})",[*spec["tags"],mood],None,dict(layout=name,mood=mood),aspect=W/H)
        item.thumb=lambda c,w,h,_lid=lid: get(_lid).thumb(c,w,h)
for _name,_mood in MOODS.items():
    _mood["mood"]=_name
from .story_worlds import WORLDS

def _world_layout(world,label,col,outdoor,fixtures):
    @layout(world,label,[world,"exterior" if outdoor else "interior"],floor=660,interior=not outdoor,
            spots=dict(left=(420,710),center=(960,722),right=(1510,714),station=(1280,700)),
            amb=AMB_EXT if outdoor else AMB_INT)
    def layers(M):
        def back(c):
            p=Pen(c,M["k"])
            if outdoor:
                sky(c,M,625);art.ridge(c,M,530,147,31);ground(c,M,520,mix(col,(129,123,98),.62),53)
            else:
                room(c,M,mix(col,(190,184,165),.55),shade(col,.83),640,"plaster")
            if world=="rail":
                for x in range(X0,X1,49):p.line([(x,511),(x+17,571)],(106,84,67),8)
                for y in (515,557):p.line([(X0,y),(X1,y+10)],(79,80,78),8)
            elif world=="arena":
                for j in range(6):
                    p.rect(X0,500+j*24,X1-X0,26,(183,112,80),False)
                    p.line([(X0,500+j*24),(X1,500+j*24)],(228,215,177),3)
            elif world in ("reef","orbital"):
                for x in range(50,2300,420):
                    p.circ(x,290,151,(65,77,86));p.circ(x,290,136,(34,70,82) if world=="reef" else (35,41,63))
                    if world=="reef":
                        for j in range(8):p.ell(x-82+j*23,293+24*math.sin(j+x),12,5,(143,192,168),False)
                    else:
                        p.circ(x+33,272,42,(103,145,170));p.ell(x+33,272,68,13,None,(178,174,146))
            elif world=="theatre":
                for x in range(-20,1950,96):p.curve([(x,0),(x+110,0),(x+94,125),(x+45,167),(x,115)],col,False)
                for x in (30,1790):p.poly([(x,0),(x+158,0),(x+90,465),(x+115,635),(x,635)],col)
            elif world=="bakery":
                for x in (330,795,1550):
                    p.rect(x,299,244,226,(163,123,100),r=18);p.rect(x+30,333,184,124,(72,71,64),r=14)
                    for j in range(3):p.ell(x+68+j*53,421,23,13,(208,158,89))
            elif world=="museum":
                for x in (135,666,1290,1830):
                    p.rect(x,124,42,488,(201,187,160));p.rect(x-13,115,68,22,(170,152,125))
            elif world=="print":
                for x in range(140,1850,310):
                    p.line([(x-35,160),(x+241,160)],(84,81,72),4)
                    for j in range(3):
                        p.rect(x+j*78,165,64,94,(220,209,181))
                        for n in range(4):p.line([(x+8+j*78,187+n*13),(x+53+j*78,187+n*13)],col,2)
            elif world=="weather":
                for y in range(170,505,40):p.line([(1630-(y-170)*.16,y),(1630+(y-170)*.16,y+38)],(94,102,101),5)
                for d in (-1,1):p.line([(1630,156),(1630+d*65,535)],(79,88,88),7)
            else:
                art.ridge(c,M,530,415,87,True);art.ridge(c,M,565,260,91,True)
        def dressed(c):
            for (fixture,x,h,y) in fixtures:put(c,SC.REG,f"{world}_{fixture}",x,y,h,M)
        return [(.55,back),(1.0,dressed)]

for world,(label,col,*_) in WORLDS.items():
    sequence={
      "museum":("gateway","showcase","noticeboard"),"rail":("hanging_sign","kiosk","cart"),
      "arena":("flagpole","noticeboard","gateway"),"orbital":("kiosk","workbench","supply_rack"),
      "reef":("showcase","counter","cart"),"bakery":("supply_rack","workbench","counter"),
      "theatre":("hanging_sign","cart","gateway"),"weather":("flagpole","workbench","kiosk"),
      "print":("supply_rack","counter","workbench"),"rescue":("gateway","supply_rack","flagpole"),
    }[world]
    _world_layout(world,label,col,world in ("rail","arena","weather","rescue"),
                  list(zip(sequence,(272,1330,1860),(390,283,337),(626,658,675))))
from .hero_pack import TEAMS
from .workshop_sets import SITES, INDOORS, backdrop

def _hero_base(team,title,col,i,j):
    place,profile,main,side,mx,sx,mh,sh=SITES[i*5+j]
    outdoor=profile not in INDOORS
    floor=(650,615,670,640,620)[j]
    horizon=(470,427,496,451,478)[j] if outdoor else floor-48
    fixture=("workbench","showcase","hanging_sign","kiosk","cart")[(i+j)%5]
    fx=(385 if mx<960 else 1490)+(j-2)*38
    @layout(team,place+" — "+title,[team,profile,"superhero","exterior" if outdoor else "interior"],floor=floor,
            interior=not outdoor,amb=AMB_EXT if outdoor else AMB_INT,
            spots=dict(left=(445,floor+65),center=(938,floor+73),right=(1505,floor+68),station=(fx,floor+23)))
    def layers(M):
        def back(c):
            if outdoor:
                sky(c,M,horizon+155)
                if profile in ("canopy","orchard","thicket","spring","mill"):
                    treeline(c,M,horizon+23,200+j*20,41+i*5+j,n=18)
                elif profile not in ("lagoon","canal","arcade","belfry","truss","dunes"):
                    art.ridge(c,M,horizon-22,140+j*20,41+i*5+j)
                ground(c,M,horizon-8,mix(col,((174,152,123),(170,130,94),(133,149,102),
                                             (153,148,139),(214,181,125),(218,226,228))[i],.78),92+i*5+j)
            elif profile in ("cavern","icecut"):
                sky(c,M,horizon)
                ground(c,M,horizon-12,shade(col,.82),92+i*5+j)
            else:
                room(c,M,mix(col,(174,175,161),.45),shade(col,.74),floor-43,
                     {"boathouse":"planks","lodge":"planks","glasshall":"tiles"}.get(profile,"plaster"))
            backdrop(Pen(c,M["k"],ol=3),profile,col,horizon)
        def middle(c):
            put(c,SC.REG,main,mx,floor-65,mh,M)
            put(c,SC.REG,side,sx,floor-38,sh,M)
        def fixtures(c):
            put(c,SC.REG,f"{team}_{fixture}",fx,floor+3,198+j*18,M)
        return [(.52,back),(.88,middle),(1.,fixtures)]

for team,(title,col,i,j) in TEAMS.items(): _hero_base(team,title,col,i,j)
from . import story_atlas
story_atlas.register()
import sys as _sys
from .thai_life_sets import install as _install_thai_life
_install_thai_life(_sys.modules[__name__])
from .exp_locations import install as _install_exp_locs
_install_exp_locs(_sys.modules[__name__])
from .exp_angles import install as _install_exp_angles
_install_exp_angles(_sys.modules[__name__])
from .mapped_paint import install as _install_mapped
_install_mapped(_sys.modules[__name__])
REG_COUNT = len(REG)
