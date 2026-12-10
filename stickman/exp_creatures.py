# -*- coding: utf-8 -*-
"""Expansion Pack: 300 genuinely distinct creatures across 4 worlds:
- 75 Thai/Asian Folklore, Ghosts & Horror Monsters
- 75 Real-World Animals (Mammals, Birds, Reptiles, Marine & Insects — strictly no tigers/big cats)
- 75 Fantasy & Mythical Beasts
- 75 Sci-Fi Robots, Mechs, Drones & Aliens

Each creature is built from dedicated anatomical archetypes with distinct silhouettes,
appendages, markings, lighting/glow, and subtle living motion over `t`.
"""
import math
from types import SimpleNamespace
from .core import Pen, asset_frame, glow, mix, shade, INK, TAU
from . import horror_face


# ---------------------------------------------------------------- anatomical painters (unit space: feet at 0,0, top at -1)
def _eyes(P, pts, col=(28, 30, 34), r=.035, glowing=False, c=None):
    for ex, ey in pts:
        if glowing and c is not None:
            glow(c, ex, ey, r * 4.5, col, .55)
        P.circ(ex, ey, r, col)
        P.circ(ex - r * .28, ey - r * .28, r * .28, (255, 255, 255), False)


def _draw_wings(P, cx, cy, span, col, style="feather", fl=0.0):
    for s in (-1, 1):
        if style == "bat":
            P.poly([(cx, cy), (cx + s * span * .55, cy - span * .52 + fl), (cx + s * span, cy - span * .12 + fl),
                    (cx + s * span * .72, cy + span * .28 + fl * .5), (cx + s * span * .36, cy + span * .14)], col, shade=.5)
        elif style == "insect":
            P.ell(cx + s * span * .52, cy - span * .24 + fl, span * .48, span * .22, col, a=.68)
            P.ell(cx + s * span * .38, cy + span * .08 - fl * .4, span * .34, span * .15, mix(col, (255, 255, 255), .3), a=.60)
        else:
            P.curve([(cx, cy), (cx + s * span * .52, cy - span * .48 + fl), (cx + s * span, cy - span * .08 + fl),
                     (cx + s * span * .78, cy + span * .28 + fl * .5), (cx + s * span * .32, cy + span * .18)], col, shade=.4)


def _draw_horns(P, cx, cy, col, style="curved"):
    for s in (-1, 1):
        if style == "antler":
            P.line([(cx + s * .07, cy), (cx + s * .22, cy - .16), (cx + s * .30, cy - .26)], col, .022)
            P.line([(cx + s * .18, cy - .12), (cx + s * .14, cy - .24)], col, .016)
            P.line([(cx + s * .22, cy - .16), (cx + s * .32, cy - .14)], col, .015)
        elif style == "straight":
            P.poly([(cx + s * .06, cy), (cx + s * .13, cy - .22), (cx + s * .12, cy + .02)], col)
        elif style == "uni":
            if s == 1:
                P.poly([(cx - .03, cy), (cx, cy - .26), (cx + .03, cy)], col)
        elif style == "crown":
            if s == 1:
                P.poly([(cx - .11, cy), (cx - .08, cy - .14), (cx - .03, cy - .07), (cx, cy - .18), (cx + .03, cy - .07), (cx + .08, cy - .14), (cx + .11, cy)], col)
        else:
            P.curve([(cx + s * .07, cy), (cx + s * .22, cy - .08), (cx + s * .20, cy - .24), (cx + s * .12, cy - .12)], col)


def _draw_ghost_back_hair(P, hx, hy, hr, t, hair_col=(20, 20, 26)):
    sw = math.sin(t * 2.1) * hr * .18
    P.curve([
        (hx - hr * 1.18, hy - hr * .25),
        (hx - hr * 1.48 + sw, hy + hr * 2.35),
        (hx - hr * .56 + sw, hy + hr * 2.60),
        (hx + hr * .56 + sw, hy + hr * 2.55),
        (hx + hr * 1.48 + sw, hy + hr * 2.30),
        (hx + hr * 1.18, hy - hr * .25),
        (hx, hy - hr * 1.24),
    ], hair_col, shade=.35)


def _draw_ghost_head(c, P, hx, hy, hr, preset_name, t, hair_col=(20, 20, 26), long_hair=True):
    """Render a chilling horror face in head-unit space at (hx, hy) with radius hr."""
    c.save()
    c.translate(hx, hy)
    c.scale(hr, hr)
    P_h = Pen(c, P.k, ol=max(.04, P.ol / max(hr, .05)))
    P_h.circ(0, 0, 1.0, (220, 224, 220), True, shade=.25)
    horror_face.draw_ghost_face(c, P_h, {"ghost_face": preset_name}, SimpleNamespace(t=t))
    c.restore()
    if long_hair:
        # Thin side locks framing cheeks (keeps body/sabai/ribs completely visible!)
        sw = math.sin(t * 2.1) * hr * .14
        for s in (-1, 1):
            P.curve([
                (hx + s * hr * .76, hy - hr * .65),
                (hx + s * hr * 1.16, hy - hr * .10),
                (hx + s * hr * 1.24 + sw, hy + hr * 1.28),
                (hx + s * hr * .88 + sw, hy + hr * 1.10),
                (hx + s * hr * .86, hy + hr * .02),
            ], hair_col, shade=.3)


def _draw_ghost(c, P, t, col, acc, feat="", eye_col=(180, 255, 200), float_y=True):
    bob = math.sin(t * 2.4) * .032 if float_y else 0.0
    sw = math.sin(t * 1.9) * .038
    cy = -.10 + bob if float_y else 0.0

    # Pure fantasy / sci-fi elemental spirits (non-horror)
    if feat in ("wisp", "aura"):
        glow(c, 0, -.52 + cy, .62, acc, .44)
        P.curve([(-.22, -.64 + cy), (.22, -.64 + cy), (.32 + sw, -.20 + cy), (.12 + sw, -.02 + cy),
                 (0 + sw, -.16 + cy), (-.16 + sw, -.02 + cy), (-.30 + sw, -.20 + cy)], col, a=.86, shade=.4)
        for k in (-1, 1):
            P.line([(k * .18, -.54 + cy), (k * .40, -.42 + cy + sw * k)], acc, .035, smooth_=True)
        P.circ(0, -.80 + cy, .155, mix(col, (245, 252, 255), .35), shade=.3)
        _eyes(P, [(-.055, -.80 + cy), (.055, -.80 + cy)], eye_col, .032, glowing=True, c=c)
        return

    # Japanese Kasa-obake (red paper umbrella yokai — col[0] > 160 & feat == "one_leg")
    if feat == "one_leg" and col[0] > 160:
        hop = abs(math.sin(t * 5.0)) * -.08
        # Wooden geta leg & sandal
        P.line([(0, -.34 + hop), (0, -.05 + hop)], (156, 114, 72), .045)
        P.rect(-.11, -.06 + hop, .22, .04, (134, 92, 54), r=.01)
        # Folded crimson paper umbrella body
        P.poly([(0, -.98 + hop), (-.32, -.34 + hop), (.32, -.34 + hop)], col, shade=.5)
        for dx in (-.16, 0, .16):
            P.line([(0, -.96 + hop), (dx, -.34 + hop)], shade(col, .55), .012)
        P.line([(0, -.98 + hop), (0, -1.04 + hop)], (78, 56, 40), .024)
        # Giant staring yokai eye
        P.ell(0, -.64 + hop, .13, .085, (246, 244, 232))
        P.circ(0, -.64 + hop, .052, (26, 20, 22))
        P.circ(-.018, -.66 + hop, .016, (255, 255, 255), False)
        # Long flapping tongue
        P.curve([(-.07, -.50 + hop), (.07, -.50 + hop), (.12 + sw, -.30 + hop), (.02 + sw, -.24 + hop), (-.05 + sw, -.36 + hop)], (214, 52, 68), shade=.3)
        return

    # Atmospheric eerie aura behind horror ghosts
    if feat in ("tani", "takhian", "pop", "phong", "banshee", "wraith", "krahang", "long_arm", "crown", "talisman", "shadow"):
        glow(c, 0, -.52 + cy, .62, acc, .36)

    # Back-hair curtain BEHIND body shroud so garments/sabai/exposed ribs show clearly in front
    if feat in ("pop", "long_arm", "tani", "takhian", "one_leg", "hollow_back", "hair", "spider_woman", "banshee"):
        _draw_ghost_back_hair(P, 0.0, -.82 + cy, .17, t)

    # ---- BACK PROPS & APPENDAGES ----
    if feat == "krahang":
        # Two woven bamboo winnowing baskets (กระด้ง) + wooden rice pestle (สาก)
        for s in (-1, 1):
            P.ell(s * .45, -.56 + cy, .27, .17, (192, 156, 94), shade=.45)
            P.ell(s * .45, -.56 + cy, .21, .12, None, (132, 98, 52))
            for k in (-1, 0, 1):
                P.line([(s * .45 - .16, -.56 + cy + k * .05), (s * .45 + .16, -.56 + cy + k * .05)], (146, 110, 62), .010)
        P.line([(-.10, -.02 + cy), (.12, -.76 + cy)], (134, 92, 54), .044)
    elif feat == "tani":
        # Banana leaves fanning behind Nang Tani
        for s in (-1, 1):
            P.curve([(0, -.48 + cy), (s * .44, -.76 + cy), (s * .52, -.48 + cy), (s * .28, -.28 + cy)], (56, 118, 62), shade=.4)
            P.line([(0, -.48 + cy), (s * .46, -.64 + cy)], (96, 168, 92), .014)
    elif feat == "spider_woman":
        for s in (-1, 1):
            for k in range(4):
                yy = -.42 + k * .075
                P.line([(s * .14, yy), (s * (.42 + k * .06), yy - .16 + math.sin(t * 5 + k) * .03), (s * (.56 + k * .04), 0)], (32, 28, 36), .024)
    elif feat == "tengu":
        _draw_wings(P, 0, -.56 + cy, .52, (42, 38, 46), "feather", math.sin(t * 3) * .05)
    elif feat == "tv":
        # Retro static CRT television in back/left
        P.rect(-.48, -.54, .54, .46, (52, 56, 62), r=.04, shade=.5)
        P.rect(-.42, -.48, .38, .32, (168, 190, 204))
        for k in range(5):
            P.line([(-.41, -.45 + k * .06), (-.05, -.45 + k * .06)], (232, 242, 248), .012, .55)
        P.line([(-.30, -.54), (-.42, -.70)], (82, 86, 94), .016)
        P.line([(-.22, -.54), (-.10, -.70)], (82, 86, 94), .016)

    # ---- BODY / SHROUD / GARMENT ----
    if feat == "shadow":
        # Towering dark sleep-paralysis smoke entity (ผีอำ)
        P.curve([(-.28, -.68 + cy), (.28, -.68 + cy), (.38 + sw, -.16 + cy), (.18 + sw, -.02 + cy),
                 (0 + sw, -.18 + cy), (-.18 + sw, -.02 + cy), (-.38 + sw, -.16 + cy)], (22, 20, 28), shade=.5)
        for s in (-1, 1):
            P.line([(s * .20, -.56 + cy), (s * .44, -.42 + cy), (s * .38, -.28 + cy)], (24, 22, 30), .045, smooth_=True)
    elif feat == "jiangshi":
        P.rect(-.20, -.64 + cy, .40, .58, col, r=.04, shade=.5)
        P.rect(-.07, -.56 + cy, .14, .18, acc, r=.02)
        P.line([(-.18, -.52 + cy), (.54, -.54 + cy)], col, .054)
        P.line([(.12, -.48 + cy), (.58, -.48 + cy)], col, .054)
        # Clawed pale hands
        P.circ(.56, -.54 + cy, .034, (186, 198, 188))
        P.circ(.60, -.48 + cy, .034, (186, 198, 188))
    elif feat == "takhon":
        # Colorful patchwork Phi Ta Khon tunic + legs
        for s in (-1, 1):
            P.line([(s * .10, -.26), (s * .12, -.02)], (48, 44, 52), .05)
        P.poly([(-.24, -.64), (.24, -.64), (.32, -.20), (-.32, -.20)], col, shade=.45)
        P.poly([(-.22, -.42), (.22, -.42), (.28, -.24), (-.28, -.24)], acc, shade=.35)
        for s in (-1, 1):
            P.line([(s * .22, -.56), (s * .38, -.34 + sw * s)], col, .048)
    elif feat == "one_leg":
        # Phi Kong Koi (one-legged jungle hopping ghoul)
        hop = abs(math.sin(t * 6.0)) * -.08
        P.line([(0, -.38 + hop), (0, -.02 + hop)], (92, 76, 66), .055)
        P.curve([(-.20, -.64 + hop), (.20, -.64 + hop), (.24, -.30 + hop), (-.24, -.30 + hop)], col, shade=.5)
        for s in (-1, 1):
            P.line([(s * .18, -.58 + hop), (s * .34, -.40 + hop)], (104, 88, 76), .036)
        cy = hop
    elif feat == "tv":
        # Ghost crawling out to the right of the CRT screen
        P.curve([(-.12, -.42), (.26, -.44), (.36, -.12), (.04, -.12)], (218, 224, 226), shade=.4)
        P.line([(.24, -.34), (.46, -.22), (.54, -.04)], (214, 220, 220), .034, smooth_=True)
        P.line([(.12, -.26), (.34, -.14), (.40, -.02)], (214, 220, 220), .034, smooth_=True)
    elif feat == "tani" or feat == "takhian":
        # Thai traditional spectral sabai + flowing floating shroud
        P.curve([(-.20, -.66 + cy), (.20, -.66 + cy), (.28 + sw, -.14 + cy), (.14 + sw, -.02 + cy),
                 (0 + sw, -.14 + cy), (-.14 + sw, -.02 + cy), (-.28 + sw, -.14 + cy)], col, shade=.45)
        P.poly([(-.20, -.66 + cy), (-.04, -.66 + cy), (.22, -.34 + cy), (.06, -.34 + cy)], acc, shade=.35)
        for s in (-1, 1):
            P.line([(s * .18, -.58 + cy), (s * .32, -.36 + cy + sw * s)], (206, 214, 208), .032)
    elif feat == "long_arm":
        # Mae Nak in dark Thai sarong & pale sabai + dramatically elongated reaching pale arm
        P.curve([(-.20, -.66 + cy), (.20, -.66 + cy), (.26 + sw, -.08 + cy), (-.26 + sw, -.08 + cy)], col, shade=.48)
        P.poly([(-.18, -.66 + cy), (-.02, -.66 + cy), (.18, -.36 + cy), (.02, -.36 + cy)], (196, 188, 174), shade=.35)
        P.line([(-.18, -.58 + cy), (-.32, -.36 + cy)], (214, 218, 214), .032)
        P.line([(.16, -.58 + cy), (.56, -.50 + cy + sw), (.88, -.36 + cy)], (218, 222, 218), .036, smooth_=True)
        # Bony clutching fingers at the end of Mae Nak's stretched arm
        for ang in (-.35, 0, .35):
            P.line([(.88, -.36 + cy), (.96, -.36 + cy + ang * .12)], (218, 222, 218), .016)
    elif feat == "hollow_back":
        # Phi Lang Kluang with gaping bloody ribcage cavity on back
        P.curve([(-.22, -.66 + cy), (.22, -.66 + cy), (.28 + sw, -.08 + cy), (-.28 + sw, -.08 + cy)], col, shade=.48)
        P.ell(.08, -.44 + cy, .12, .20, (54, 14, 18))
        for k in range(4):
            P.line([(.00, -.56 + k * .065 + cy), (.16, -.56 + k * .065 + cy)], (226, 218, 202), .018)
        P.line([(.08, -.28 + cy), (.08, -.16 + cy)], (146, 20, 26), .022)
    elif feat == "rahu":
        # Cosmic dark demon torso emerging from clouds
        P.curve([(-.36, -.22 + cy), (-.26, -.64 + cy), (.26, -.64 + cy), (.36, -.22 + cy), (.14, -.08 + cy), (-.14, -.08 + cy)], col, shade=.5)
        for s in (-1, 1):
            P.line([(s * .24, -.54 + cy), (s * .40, -.40 + cy), (s * .22, -.32 + cy)], col, .055, smooth_=True)
    elif feat == "talisman":
        # Floating cursed Thai cloth yantra ghost
        P.curve([(-.24, -.68 + cy), (.24, -.68 + cy), (.32 + sw, -.14 + cy), (0 + sw, -.02 + cy), (-.32 + sw, -.14 + cy)], (44, 38, 42), shade=.5)
        P.poly([(-.14, -.62 + cy), (.14, -.62 + cy), (.16 + sw, -.20 + cy), (-.12 + sw, -.20 + cy)], (232, 202, 86), shade=.35)
        for y0 in (-.52, -.42, -.32):
            P.line([(-.08, y0 + cy), (.08, y0 + cy)], (188, 28, 32), .016)
    else:
        # Tattered floating ghost shroud (pop, phong, banshee, wraith, crown, hair, rokuro, spider_woman, kappa, oni, tengu)
        P.curve([(-.21, -.66 + cy), (.21, -.66 + cy), (.30 + sw, -.16 + cy), (.16 + sw, -.02 + cy),
                 (0 + sw, -.14 + cy), (-.16 + sw, -.02 + cy), (-.28 + sw, -.16 + cy)], col, shade=.48)
        if feat in ("pop", "banshee", "wraith", "phong", "hair"):
            for s in (-1, 1):
                P.line([(s * .18, -.58 + cy), (s * .36, -.40 + cy + sw * s)], (210, 214, 210) if feat != "wraith" else (196, 192, 180), .030)

    # ---- HEAD & HORROR FACE ----
    hx, hy, hr = 0.0, -.82 + cy, .17
    if feat == "rokuro":
        P.line([(0, -.64 + cy), (.18 + sw, -.78 + cy), (-.10 + sw, -.94 + cy)], (216, 220, 218), .058, smooth_=True)
        hx, hy, hr = -.10 + sw, -.94 + cy, .155
    elif feat == "tv":
        hx, hy, hr = .18, -.54, .165

    _HORROR_PRESET = {
        "pop": ("phi_pop", True),
        "krahang": ("phi_krahang", False),
        "phong": ("phi_phong", False),
        "shadow": ("phi_am", False),
        "long_arm": ("mae_nak", True),
        "crown": ("phi_kuman", False),
        "tani": ("nang_tani", True),
        "takhian": ("nang_takhian", True),
        "one_leg": ("phi_pop", True),
        "hollow_back": ("phi_tai_hong", True),
        "jiangshi": ("jiangshi", False),
        "hair": ("yuki_onna", True),
        "rokuro": ("kayako", True),
        "spider_woman": ("kuchisake", True),
        "tv": ("sadako", True),
        "banshee": ("banshee", True),
        "wraith": ("grim_reaper", False),
        "talisman": ("phi_shaman", False),
    }

    if feat in _HORROR_PRESET:
        preset, has_hair = _HORROR_PRESET[feat]
        # Hood behind head for wraith
        if feat == "wraith":
            P.curve([(hx - .24, hy + .14), (hx - .22, hy - .16), (hx, hy - .26), (hx + .22, hy - .16), (hx + .24, hy + .14)], (28, 30, 38), shade=.5)
        _draw_ghost_head(c, P, hx, hy, hr, preset, t, long_hair=has_hair)
        # Extra headgear over horror face
        if feat == "jiangshi":
            P.rect(hx - .20, hy - .20, .40, .10, (36, 38, 48), r=.02)
            P.circ(hx, hy - .21, .035, (206, 42, 46))
        elif feat == "crown":
            _draw_horns(P, hx, hy - .14, acc, "crown")
        elif feat == "phong":
            # Glowing emerald flame from nostrils
            glow(c, hx, hy + .04, .22, (112, 255, 148), .55)
            P.circ(hx - .025, hy + .04, .022, (152, 255, 178), False)
            P.circ(hx + .025, hy + .04, .022, (152, 255, 178), False)
        return

    # Bespoke fierce folklore faces (takhon, rahu, oni, tengu, kappa)
    P.circ(hx, hy, hr, col if feat in ("rahu", "oni", "tengu", "kappa") else (234, 232, 224), shade=.4)
    if feat == "takhon":
        P.poly([(hx - .17, hy - .08), (hx, hy - .42), (hx + .17, hy - .08)], acc, shade=.45)
        P.line([(hx - .12, hy - .18), (hx + .12, hy - .18)], (186, 48, 48), .024)
        P.poly([(hx - .03, hy - .01), (hx + .28, hy + .04), (hx - .03, hy + .10)], (214, 48, 44), shade=.35)
        _eyes(P, [(hx - .065, hy - .03), (hx + .065, hy - .03)], (24, 24, 28), .034)
        P.rect(hx - .07, hy + .08, .14, .045, (248, 246, 236))
    elif feat == "rahu":
        _draw_horns(P, hx, hy - .14, acc, "crown")
        _eyes(P, [(hx - .065, hy - .03), (hx + .065, hy - .03)], (246, 82, 52), .036, glowing=True, c=c)
        P.circ(hx, hy + .11, .115, (248, 226, 122))
        glow(c, hx, hy + .11, .28, (248, 226, 122), .42)
        for s in (-1, 1):
            P.poly([(hx + s * .07, hy + .04), (hx + s * .05, hy + .12), (hx + s * .02, hy + .04)], (246, 244, 236))
    elif feat == "oni":
        _draw_horns(P, hx, hy - .14, acc, "straight")
        _eyes(P, [(hx - .065, hy - .02), (hx + .065, hy - .02)], eye_col, .034, glowing=True, c=c)
        P.ell(hx, hy + .08, .08, .045, (36, 14, 18))
        for s in (-1, 1):
            P.poly([(hx + s * .05, hy + .11), (hx + s * .03, hy + .04), (hx + s * .01, hy + .11)], (246, 244, 234))
    elif feat == "tengu":
        P.line([(hx, hy + .02), (hx + .30, hy + .04)], (206, 48, 44), .046)
        for s in (-1, 1):
            P.line([(hx + s * .02, hy - .06), (hx + s * .11, hy - .10)], (242, 242, 238), .022)
        _eyes(P, [(hx - .06, hy - .02), (hx + .06, hy - .02)], eye_col, .032, glowing=True, c=c)
    elif feat == "kappa":
        P.ell(hx, hy - .15, .13, .042, (132, 214, 226))
        P.ell(-.15, -.46 + cy, .12, .20, (74, 118, 66), shade=.45)
        P.poly([(hx - .04, hy + .04), (hx + .14, hy + .06), (hx - .04, hy + .10)], (218, 178, 64))
        _eyes(P, [(hx - .06, hy - .02), (hx + .06, hy - .02)], (242, 224, 72), .030)


def _draw_quadruped(c, P, t, col, acc, body=(.42, .24), neck=(.28, -.58), head_r=.14, legs_h=.36,
                    ears="point", tail="curve", snout=.14, horn=None, spots=None, stripes=False, shell=False, trunk=False, mane=False, hump=False):
    bw, bh = body
    cy = -(legs_h + bh * .75)
    st = math.sin(t * 4.0) * .05
    # Tail
    tx, ty = -bw * .92, cy - bh * .15
    if tail == "fluffy":
        P.curve([(tx, ty), (tx - .24, ty - .26), (tx - .34, ty - .06), (tx - .14, ty + .12)], acc, shade=.35)
    elif tail == "short":
        P.circ(tx - .05, ty - .02, .07, acc)
    elif tail == "long_tuft":
        P.line([(tx, ty), (tx - .22, ty + .16), (tx - .30, ty + .28)], col, .024, smooth_=True)
        P.ell(tx - .31, ty + .29, .06, .04, acc)
    elif tail == "beaver":
        P.ell(tx - .18, ty + .12, .18, .07, shade(col, .65))
    elif tail == "kangaroo":
        P.curve([(tx, ty + .06), (tx - .42, -.04), (tx - .12, -.02), (tx + .08, ty + .14)], col, shade=.45)
    elif tail == "nine":
        for k in range(5):
            a = -2.6 + k * .32
            P.curve([(tx, ty), (tx + math.cos(a) * .36, ty + math.sin(a) * .36), (tx + math.cos(a + .2) * .22, ty + math.sin(a + .2) * .22)], acc, shade=.3)
    elif tail == "scorpion":
        P.line([(tx, ty), (tx - .18, ty - .26), (tx - .02, ty - .42)], acc, .038, smooth_=True)
    else:
        P.line([(tx, ty), (tx - .18, ty - .10 + st), (tx - .28, ty - .16)], col, .026, smooth_=True)

    # Back legs
    for lx, sgn in ((-bw * .62, -1), (bw * .52, 1)):
        P.line([(lx, cy + bh * .5), (lx + st * sgn, -.02)], shade(col, .78), max(.045, bw * .14))
    # Torso
    P.ell(0, cy, bw, bh, col, shade=.45)
    if hump:
        P.ell(-.06, cy - bh * .85, bw * .42, bh * .68, col, shade=.4)
    if shell:
        P.ell(0, cy - .04, bw * 1.06, bh * 1.08, acc, shade=.5)
        for k in range(-2, 3):
            P.line([(k * bw * .32, cy - bh), (k * bw * .38, cy + bh * .7)], shade(acc, .6), .016)
    if stripes:
        for k in range(-2, 3):
            P.line([(k * bw * .30, cy - bh * .85), (k * bw * .24, cy + bh * .45)], acc, .032)
    if spots == "dots":
        for sx, sy in ((-.16, -.04), (.06, -.08), (.18, .04), (-.04, .06)):
            P.circ(sx * bw * 2, cy + sy * bh * 2, .048, acc, False)
    elif spots == "belly":
        P.ell(0, cy + bh * .28, bw * .68, bh * .52, acc, False)
    elif spots == "armor":
        for k in range(-3, 4):
            P.line([(k * bw * .26, cy - bh * .95), (k * bw * .22, cy + bh * .65)], shade(col, .55), .024)
    # Front legs
    for lx, sgn in ((-bw * .42, 1), (bw * .68, -1)):
        P.line([(lx, cy + bh * .45), (lx - st * sgn, -.02)], col, max(.045, bw * .14))
    # Neck & head
    hx, hy = bw * .78 + neck[0] * .45, cy + neck[1] * .55
    P.line([(bw * .56, cy - bh * .2), (hx, hy)], col, head_r * 1.08)
    if mane:
        P.ell((bw * .56 + hx) * .5 - .06, (cy + hy) * .5, head_r * .9, head_r * 1.35, acc, shade=.35)
    P.circ(hx, hy, head_r, col, shade=.4)
    if snout > 0:
        P.ell(hx + head_r * .85, hy + head_r * .14, head_r * snout * 4.2, head_r * .56, acc if spots == "belly" else col, shade=.35)
    if trunk:
        P.line([(hx + head_r * .7, hy + .02), (hx + head_r * 1.5, hy + .22), (hx + head_r * 1.3, hy + .44 + st)], col, .062, smooth_=True)
        P.line([(hx + head_r * .65, hy + .10), (hx + head_r * 1.35, hy + .16)], (242, 236, 218), .032)
    # Ears
    if ears == "big":
        P.ell(hx - head_r * .6, hy + .04, head_r * .85, head_r * 1.05, shade(col, .88), shade=.35)
    elif ears == "long":
        for dx in (-.05, .04):
            P.ell(hx + dx, hy - head_r * 1.45, .048, .15, col)
    elif ears == "round":
        for dx in (-.08, .08):
            P.circ(hx + dx, hy - head_r * .85, head_r * .42, acc)
    elif ears == "flop":
        P.ell(hx - head_r * .55, hy + .04, .055, .11, acc)
    elif ears == "point":
        P.poly([(hx - .08, hy - head_r * .65), (hx - .02, hy - head_r * 1.55), (hx + .05, hy - head_r * .72)], acc)
    if horn:
        _draw_horns(P, hx, hy - head_r * .7, acc, horn)
    _eyes(P, [(hx + head_r * .38, hy - head_r * .16)], (26, 28, 32), max(.024, head_r * .22))


def _draw_bird(c, P, t, col, acc, body_y=-.46, neck_h=.20, beak="short", crest=None, tail="short", legs_h=.34, wing_spread=False):
    fl = math.sin(t * 6.0) * .06
    for dx in (-.06, .06):
        P.line([(dx, body_y + .14), (dx, -.02)], (196, 146, 72), .022)
        P.line([(dx - .04, -.02), (dx + .08, -.02)], (196, 146, 72), .020)
    # Tail
    if tail == "peacock":
        for k in range(-4, 5):
            a = -math.pi * .5 + k * .22
            px, py = -.16 + math.cos(a) * .48, body_y - .06 + math.sin(a) * .48
            P.line([(-.12, body_y), (px, py)], (52, 148, 122), .028)
            P.circ(px, py, .055, (48, 96, 186))
            P.circ(px, py, .026, (236, 198, 72), False)
    elif tail == "long":
        P.poly([(-.16, body_y), (-.58, body_y + .18), (-.46, body_y + .28), (-.12, body_y + .12)], acc, shade=.4)
    else:
        P.poly([(-.16, body_y), (-.34, body_y - .06), (-.28, body_y + .10)], acc)
    # Body
    P.ell(0, body_y, .24, .18, col, shade=.45)
    if wing_spread:
        _draw_wings(P, 0, body_y - .06, .52, acc, "feather", fl)
    else:
        P.ell(-.02, body_y + .02, .18, .10, acc, shade=.4)
    # Neck & head
    hx, hy = .18, body_y - neck_h
    if neck_h > .18:
        P.line([(.12, body_y - .08), (.06, body_y - neck_h * .55), (hx, hy)], col, .062, smooth_=True)
    P.circ(hx, hy, .11, col, shade=.35)
    # Beak
    if beak == "toucan":
        P.curve([(hx + .08, hy - .06), (hx + .34, hy - .02), (hx + .30, hy + .08), (hx + .08, hy + .06)], (238, 174, 48))
    elif beak == "hornbill":
        P.curve([(hx + .08, hy - .06), (hx + .36, hy + .02), (hx + .08, hy + .06)], (232, 198, 86))
        P.rect(hx + .06, hy - .13, .14, .08, (214, 72, 48), r=.03)
    elif beak == "hook":
        P.curve([(hx + .08, hy - .04), (hx + .22, hy + .02), (hx + .16, hy + .10), (hx + .08, hy + .04)], (224, 184, 72))
    elif beak == "pelican":
        P.line([(hx + .08, hy - .02), (hx + .34, hy - .02)], (234, 188, 72), .036)
        P.curve([(hx + .08, hy), (hx + .32, hy), (hx + .22, hy + .16), (hx + .08, hy + .08)], (238, 174, 96))
    elif beak == "long":
        P.line([(hx + .08, hy), (hx + .32, hy + .08)], (224, 134, 62), .028)
    else:
        P.poly([(hx + .08, hy - .04), (hx + .20, hy), (hx + .08, hy + .04)], (232, 178, 56))
    if crest == "plume":
        for k in range(3):
            P.line([(hx - .02, hy - .09), (hx - .12 - k * .04, hy - .22 + k * .02)], acc, .022)
    elif crest == "comb":
        for k in range(3):
            P.circ(hx - .04 + k * .05, hy - .12, .035, (212, 48, 48))
    _eyes(P, [(hx + .03, hy - .02)], (24, 26, 30), .024)


def _draw_marine(c, P, t, col, acc, shape="fish", fin="normal", horn=None, tentacles=0, glow_lure=False):
    sw = math.sin(t * 3.2) * .04
    cy = -.48 + sw
    if shape == "whale":
        P.curve([(-.56, cy + .04), (-.32, cy - .20), (.24, cy - .22), (.56, cy - .02), (.48, cy + .18), (-.22, cy + .18), (-.52, cy + .08)], col, shade=.45)
        P.curve([(-.52, cy + .06), (-.74, cy - .16), (-.64, cy + .06), (-.74, cy + .24)], col)
        P.ell(.12, cy + .12, .32, .08, acc, False)
        P.poly([(.04, cy + .10), (-.08, cy + .30), (.12, cy + .14)], col)
        if horn == "narwhal":
            P.line([(.52, cy - .04), (.88, cy - .14)], (240, 234, 212), .026)
        _eyes(P, [(.34, cy - .02)], (24, 26, 30), .028)
    elif shape == "shark":
        P.curve([(-.56, cy), (-.12, cy - .16), (.48, cy - .06), (.60, cy + .04), (.36, cy + .14), (-.24, cy + .12)], col, shade=.5)
        P.poly([(-.04, cy - .14), (.08, cy - .36), (.16, cy - .12)], col)
        P.poly([(-.52, cy), (-.74, cy - .22), (-.62, cy), (-.70, cy + .18)], col)
        if fin == "hammer":
            P.rect(.46, cy - .16, .12, .30, col, r=.03)
        _eyes(P, [(.38, cy - .02)], (20, 22, 26), .024)
    elif shape == "ray":
        P.curve([(-.52, cy), (0, cy - .28 + sw), (.54, cy), (0, cy + .22 - sw)], col, shade=.45)
        P.line([(-.48, cy), (-.82, cy + .08 + sw)], shade(col, .75), .024, smooth_=True)
        _eyes(P, [(.26, cy - .06), (.26, cy + .06)], (24, 26, 30), .022)
    elif shape == "octopus":
        P.ell(0, cy - .14, .22, .24, col, shade=.45)
        for k in range(max(6, tentacles)):
            u = (k / (max(6, tentacles) - 1)) * 2 - 1
            P.line([(u * .16, cy + .04), (u * .44, cy + .24 + math.sin(t * 4 + k) * .06), (u * .52, cy + .42)], col, .042, smooth_=True)
        _eyes(P, [(-.08, cy - .10), (.08, cy - .10)], acc, .036, glowing=glow_lure, c=c)
    elif shape == "jelly":
        if glow_lure:
            glow(c, 0, cy - .08, .54, acc, .42)
        P.curve([(-.28, cy), (-.24, cy - .26), (0, cy - .32), (.24, cy - .26), (.28, cy)], col, a=.82, shade=.35)
        for k in range(-3, 4):
            P.line([(k * .07, cy), (k * .09 + math.sin(t * 3 + k) * .06, cy + .38)], acc, .016, smooth_=True)
    elif shape == "crab":
        P.ell(0, -.30, .28, .18, col, shade=.45)
        for s in (-1, 1):
            for k in range(3):
                P.line([(s * .22, -.28 + k * .06), (s * (.42 + k * .04), -.18 + k * .04), (s * (.46 + k * .05), -.02)], col, .026)
            P.line([(s * .18, -.38), (s * .38, -.58)], col, .036)
            P.circ(s * .42, -.64, .09, acc)
        _eyes(P, [(-.10, -.46), (.10, -.46)], (24, 26, 30), .028)
    elif shape == "turtle":
        P.ell(0, cy, .32, .20, acc, shade=.5)
        P.circ(.38, cy - .04, .10, col)
        P.ell(.14, cy + .18, .16, .07, col)
        P.ell(-.24, cy + .16, .12, .06, col)
        _eyes(P, [(.41, cy - .06)], (24, 26, 30), .022)
    elif shape == "seahorse":
        P.curve([(0, cy - .32), (.16, cy - .18), (.12, cy + .04), (-.06, cy + .24), (.08, cy + .36), (-.10, cy + .32), (-.12, cy + .08), (-.08, cy - .18)], col, shade=.45)
        P.line([(.10, cy - .26), (.26, cy - .22)], col, .032)
        _eyes(P, [(.05, cy - .27)], (24, 26, 30), .022)
    else:
        # Fish / puffer / angler / betta / koi
        rx = .30 if fin != "puffer" else .26
        ry = .18 if fin != "puffer" else .26
        P.ell(0, cy, rx, ry, col, shade=.45)
        if fin == "betta":
            P.curve([(-.24, cy), (-.64, cy - .26), (-.56, cy), (-.64, cy + .28)], acc, shade=.35)
            P.curve([(-.08, cy - .16), (-.34, cy - .38), (.16, cy - .16)], acc)
        else:
            P.poly([(-rx + .04, cy), (-rx - .22, cy - .16), (-rx - .18, cy), (-rx - .22, cy + .16)], acc)
            P.poly([(-.06, cy - ry + .02), (.04, cy - ry - .14), (.14, cy - ry + .04)], acc)
        if glow_lure:
            P.line([(.18, cy - .16), (.42, cy - .32), (.48, cy - .18)], acc, .016, smooth_=True)
            glow(c, .48, cy - .16, .24, (142, 246, 224), .6)
            P.circ(.48, cy - .16, .04, (224, 255, 244))
        _eyes(P, [(rx * .55, cy - .04)], (24, 26, 30), .030)


def _draw_reptile(c, P, t, col, acc, kind="lizard"):
    sw = math.sin(t * 3.0) * .04
    if kind == "snake":
        P.line([(-.48, -.04), (-.24, -.16), (.02, -.04), (.24, -.28), (.16, -.64 + sw), (.28, -.78 + sw)], col, .095, smooth_=True)
        if acc:
            P.ell(.22, -.66 + sw, .16, .18, acc, shade=.35)
        P.ell(.32, -.78 + sw, .12, .08, col)
        P.line([(.42, -.78 + sw), (.54, -.76 + sw)], (218, 48, 52), .014)
        _eyes(P, [(.34, -.81 + sw)], (236, 198, 62), .024)
    elif kind == "croc":
        P.ell(-.08, -.16, .48, .12, col, shade=.5)
        P.poly([(-.52, -.16), (-.82, -.10 + sw), (-.52, -.22)], col)
        P.rect(.32, -.24, .38, .14, col, r=.04)
        for dx in (.40, .50, .60):
            P.circ(dx, -.11, .022, (244, 242, 232), False)
        for lx in (-.28, .22):
            P.line([(lx, -.12), (lx + .06, -.02)], col, .05)
        _eyes(P, [(.38, -.26)], (236, 206, 62), .028)
    elif kind == "frog":
        P.ell(0, -.24 + abs(sw), .24, .18, col, shade=.45)
        P.ell(0, -.20 + abs(sw), .16, .10, acc, False)
        for s in (-1, 1):
            P.line([(s * .16, -.16), (s * .28, -.08), (s * .22, -.02)], col, .048)
            P.circ(s * .11, -.40 + abs(sw), .068, col)
        _eyes(P, [(-.11, -.40 + abs(sw)), (.11, -.40 + abs(sw))], (238, 198, 62), .036)
    else:
        P.ell(-.04, -.22, .38, .12, col, shade=.45)
        P.line([(-.40, -.22), (-.68, -.12 + sw), (-.78, -.22)], col, .045, smooth_=True)
        P.ell(.38, -.28, .14, .09, col)
        for lx in (-.24, .18):
            P.line([(lx, -.16), (lx + .04, -.02)], col, .042)
        if kind == "axolotl":
            for s in (-1, 1):
                for k in range(3):
                    P.line([(.30, -.32 + k * .04), (.20, -.44 + k * .06)], acc, .024)
        _eyes(P, [(.42, -.30)], (24, 26, 30), .026)


def _draw_insect(c, P, t, col, acc, kind="beetle"):
    fl = math.sin(t * 14.0) * .06
    if kind == "butterfly":
        _draw_wings(P, 0, -.54, .56, col, "insect", fl)
        P.ell(0, -.52, .05, .20, acc)
        for s in (-1, 1):
            P.line([(0, -.70), (s * .12, -.84)], INK, .014)
    elif kind == "spider":
        P.circ(-.14, -.32, .18, col, shade=.5)
        P.circ(.12, -.28, .12, acc)
        for s in (-1, 1):
            for k in range(4):
                P.line([(.04, -.28), (.04 + s * (.24 + k * .08), -.48 + k * .06), (.04 + s * (.36 + k * .09), -.02)], col, .022)
        _eyes(P, [(.18, -.32), (.22, -.28)], (218, 48, 52), .022)
    elif kind == "mantis":
        P.line([(-.22, -.24), (.06, -.44), (.24, -.72)], col, .055, smooth_=True)
        P.poly([(.16, -.74), (.32, -.78), (.26, -.66)], col)
        P.line([(.14, -.54), (.34, -.44), (.24, -.34)], acc, .032)
        for lx in (-.18, -.02):
            P.line([(lx, -.28), (lx - .08, -.02)], col, .022)
        _eyes(P, [(.28, -.74)], (24, 26, 30), .026)
    elif kind == "dragonfly":
        P.line([(-.46, -.54), (.28, -.54)], col, .048)
        _draw_wings(P, .04, -.56, .48, acc, "insect", fl)
        P.circ(.32, -.54, .075, col)
        _eyes(P, [(.35, -.56)], (236, 198, 72), .028)
    elif kind == "scorpion":
        P.ell(0, -.22, .26, .10, col, shade=.5)
        P.line([(-.24, -.22), (-.44, -.42), (-.26, -.62), (-.06, -.58)], col, .048, smooth_=True)
        for s in (-1, 1):
            P.line([(.22, -.22), (.42, -.30 + s * .08)], col, .032)
            P.circ(.46, -.30 + s * .08, .06, acc)
        for k in range(3):
            P.line([(-.14 + k * .12, -.16), (-.16 + k * .12, -.02)], col, .022)
    else:
        P.ell(0, -.28, .28, .18, col, shade=.5)
        P.circ(.28, -.26, .11, acc)
        if kind == "stag":
            P.line([(.36, -.28), (.54, -.42), (.46, -.48)], acc, .032)
            P.line([(.36, -.22), (.54, -.16)], acc, .028)
        elif kind == "bee":
            _draw_wings(P, 0, -.44, .34, (226, 240, 248), "insect", fl)
            for dx in (-.12, 0, .12):
                P.line([(dx, -.44), (dx, -.12)], (34, 34, 38), .036)
        for k in range(3):
            P.line([(-.16 + k * .16, -.16), (-.20 + k * .18, -.02)], (42, 42, 46), .022)
        _eyes(P, [(.33, -.29)], (24, 26, 30), .024)


def _draw_dragon(c, P, t, col, acc, wing="bat", heads=1, orient="quad", glow_c=None):
    fl = math.sin(t * 3.6) * .09
    if glow_c:
        glow(c, .22, -.72, .45, glow_c, .35)
    if orient == "eastern":
        pts = [(-.58, -.22), (-.34, -.52), (-.06, -.26), (.22, -.58), (.42, -.72 + fl * .4)]
        P.line(pts, col, .12, smooth_=True)
        P.line(pts, acc, .035, smooth_=True)
        hx, hy = .46, -.74 + fl * .4
        P.ell(hx, hy, .14, .10, col)
        _draw_horns(P, hx, hy - .08, acc, "antler")
        _eyes(P, [(hx + .06, hy - .02)], (246, 206, 72), .028, glowing=True, c=c)
        return
    _draw_wings(P, -.02, -.56, .62, acc, wing, fl)
    P.ell(-.06, -.36, .34, .18, col, shade=.5)
    P.line([(-.38, -.34), (-.68, -.22 + fl), (-.80, -.36)], col, .055, smooth_=True)
    for lx in (-.24, .16):
        P.line([(lx, -.24), (lx + .04, -.02)], col, .062)
    for k in range(heads):
        off = (k - (heads - 1) / 2) * .22
        hx, hy = .34 + off * .5, -.74 + abs(off) * .22 + fl * .3
        P.line([(.18, -.42), (hx, hy)], col, .085, smooth_=True)
        P.ell(hx, hy, .14, .10, col, shade=.4)
        _draw_horns(P, hx - .02, hy - .08, acc, "curved")
        _eyes(P, [(hx + .06, hy - .02)], glow_c or (246, 198, 62), .028, glowing=bool(glow_c), c=c)


def _draw_biped_monster(c, P, t, col, acc, kind="golem", horn=None, wings=None, eye_col=(246, 206, 72), glow_c=None):
    bob = math.sin(t * 2.5) * .03
    if glow_c:
        glow(c, 0, -.54, .58, glow_c, .35)
    if wings:
        _draw_wings(P, 0, -.64 + bob, .56, acc, wings, math.sin(t * 4) * .06)
    # Legs
    for s in (-1, 1):
        P.line([(s * .14, -.36 + bob), (s * .18, -.02)], col, .10 if kind in ("golem", "ogre", "minotaur", "yeti") else .065)
    # Torso
    tw = .30 if kind in ("golem", "ogre", "minotaur", "yeti", "yaksha") else .20
    P.curve([(-tw, -.72 + bob), (tw, -.72 + bob), (tw * .78, -.32 + bob), (-tw * .78, -.32 + bob)], col, shade=.5)
    if kind == "skeleton":
        for k in range(3):
            P.line([(-.14, -.62 + k * .08 + bob), (.14, -.62 + k * .08 + bob)], (236, 232, 222), .028)
    elif kind == "treant":
        P.ell(0, -.86 + bob, .36, .20, acc, shade=.4)
    elif kind == "yaksha":
        P.poly([(-tw * .8, -.68 + bob), (tw * .8, -.68 + bob), (0, -.36 + bob)], acc, shade=.4)
    elif kind == "crystal":
        for dx, dy in ((-.16, -.78), (.16, -.78), (0, -.92)):
            P.poly([(dx - .06, dy + .16), (dx, dy), (dx + .06, dy + .16)], acc)
    # Arms
    for s in (-1, 1):
        P.line([(s * tw, -.66 + bob), (s * (tw + .20), -.42 + bob + math.sin(t * 3 + s) * .04)], col, .085 if tw > .24 else .052)
    # Head
    hy = -.82 + bob
    P.circ(0, hy, .15, col, shade=.4)
    if horn:
        _draw_horns(P, 0, hy - .12, acc, horn)
    if kind == "cyclops":
        _eyes(P, [(0, hy - .01)], eye_col, .056, glowing=bool(glow_c), c=c)
    else:
        _eyes(P, [(-.055, hy - .02), (.055, hy - .02)], eye_col, .030, glowing=bool(glow_c), c=c)


def _draw_slime_sprite(c, P, t, col, acc, kind="slime", crown=False):
    sq = math.sin(t * 4.2) * .04
    if kind == "slime":
        glow(c, 0, -.28, .44, acc, .3)
        P.curve([(-.36 - sq, -.02), (-.34, -.36 + sq), (0, -.52 + sq), (.34, -.36 + sq), (.36 + sq, -.02)], col, a=.88, shade=.45)
        P.ell(-.12, -.34 + sq, .07, .04, (255, 255, 255), False, a=.45)
        if crown:
            _draw_horns(P, 0, -.52 + sq, (238, 198, 72), "crown")
        _eyes(P, [(-.10, -.24 + sq), (.10, -.24 + sq)], (24, 26, 30), .036)
    elif kind == "mushroom":
        P.rect(-.10, -.36, .20, .34, (236, 224, 198), r=.04)
        P.curve([(-.36, -.34), (-.28, -.68), (0, -.76), (.28, -.68), (.36, -.34)], col, shade=.45)
        for sx, sy in ((-.16, -.54), (.02, -.64), (.18, -.50)):
            P.circ(sx, sy, .05, acc, False)
        _eyes(P, [(-.05, -.22), (.05, -.22)], (24, 26, 30), .024)
    elif kind == "wisp":
        bob = math.sin(t * 3.0) * .06
        glow(c, 0, -.52 + bob, .48, col, .55)
        P.curve([(-.16, -.44 + bob), (0, -.78 + bob), (.16, -.44 + bob), (0, -.32 + bob)], acc)
        _eyes(P, [(-.05, -.50 + bob), (.05, -.50 + bob)], (255, 255, 255), .028)
    else:
        # Kodama / Lantern spirit / Mimic
        if kind == "mimic":
            P.rect(-.32, -.46, .64, .44, col, r=.04, shade=.5)
            P.poly([(-.32, -.46), (-.24, -.74), (.36, -.66), (.32, -.46)], shade(col, .85))
            P.rect(-.28, -.46, .56, .12, (168, 42, 48))
            for dx in (-.20, -.08, .04, .16):
                P.poly([(dx, -.46), (dx + .04, -.38), (dx + .08, -.46)], (244, 240, 228))
            _eyes(P, [(-.12, -.56), (.12, -.56)], (246, 212, 62), .032, glowing=True, c=c)
        else:
            P.ell(0, -.26, .14, .22, col, shade=.35)
            P.circ(0, -.58, .18, col, shade=.35)
            _eyes(P, [(-.06, -.60), (.06, -.58)], (28, 30, 34), .030)
            P.circ(0, -.50, .028, (28, 30, 34))


def _draw_mech(c, P, t, col, acc, kind="biped", glow_c=(72, 232, 248)):
    bob = math.sin(t * 3.2) * .025
    if kind == "spider_tank":
        for s in (-1, 1):
            for k in range(2):
                P.line([(s * .22, -.34), (s * (.44 + k * .12), -.42 + k * .08), (s * (.52 + k * .14), -.02)], shade(col, .75), .048)
        P.rect(-.30, -.54, .60, .28, col, r=.08, shade=.5)
        P.line([(.28, -.44), (.62, -.48)], acc, .055)
        _eyes(P, [(0, -.42)], glow_c, .055, glowing=True, c=c)
    elif kind == "drone":
        hov = math.sin(t * 4.5) * .05
        glow(c, 0, -.54 + hov, .42, glow_c, .35)
        P.circ(0, -.56 + hov, .22, col, shade=.5)
        P.ell(0, -.56 + hov, .38, .08, acc)
        _eyes(P, [(0, -.56 + hov)], glow_c, .068, glowing=True, c=c)
    elif kind == "turret":
        for dx in (-.26, 0, .26):
            P.line([(0, -.36), (dx, -.02)], shade(col, .7), .042)
        P.rect(-.22, -.64, .44, .30, col, r=.06, shade=.5)
        P.line([(.20, -.52), (.56, -.52)], acc, .052)
        P.line([(.20, -.44), (.52, -.44)], acc, .036)
        _eyes(P, [(.10, -.52)], glow_c, .042, glowing=True, c=c)
    elif kind == "robodog":
        for lx in (-.24, .22):
            P.line([(lx, -.26), (lx + math.sin(t * 5) * .04, -.02)], shade(col, .75), .05)
        P.rect(-.32, -.44, .64, .22, col, r=.06, shade=.5)
        P.rect(.28, -.54, .22, .16, acc, r=.04)
        _eyes(P, [(.42, -.46)], glow_c, .036, glowing=True, c=c)
    elif kind == "rover":
        for wx in (-.26, 0, .26):
            P.circ(wx, -.10, .09, (42, 44, 50))
            P.circ(wx, -.10, .04, acc)
        P.rect(-.34, -.34, .68, .22, col, r=.05, shade=.5)
        P.line([(.12, -.34), (.12, -.68)], acc, .035)
        P.rect(.02, -.74, .24, .12, col, r=.03)
        _eyes(P, [(.16, -.68)], glow_c, .032, glowing=True, c=c)
    elif kind == "retro":
        for s in (-1, 1):
            P.rect(s * .14 - .06, -.30, .12, .28, shade(col, .8), r=.03)
        P.rect(-.22, -.64, .44, .36, col, r=.05, shade=.5)
        P.rect(-.16, -.92, .32, .24, col, r=.05, shade=.45)
        P.line([(0, -.92), (0, -1.04)], acc, .022)
        P.circ(0, -1.06, .035, glow_c)
        for s in (-1, 1):
            P.line([(s * .24, -.56), (s * .38, -.36 + bob)], acc, .045)
        _eyes(P, [(-.07, -.80), (.07, -.80)], glow_c, .034, glowing=True, c=c)
    else:
        # Heavy battle mech
        for s in (-1, 1):
            P.rect(s * .18 - .08, -.38, .16, .36, shade(col, .78), r=.04, shade=.45)
        P.poly([(-.32, -.78 + bob), (.32, -.78 + bob), (.24, -.36 + bob), (-.24, -.36 + bob)], col, shade=.5)
        for s in (-1, 1):
            P.rect(s * .36 - .09, -.76 + bob, .18, .38, acc, r=.05, shade=.45)
        P.rect(-.14, -.94 + bob, .28, .18, col, r=.04)
        _eyes(P, [(0, -.86 + bob)], glow_c, .046, glowing=True, c=c)


def _draw_alien(c, P, t, col, acc, kind="grey", glow_c=(112, 246, 178)):
    hov = math.sin(t * 2.8) * .04
    if kind == "brain":
        glow(c, 0, -.54 + hov, .52, glow_c, .38)
        P.ell(0, -.58 + hov, .26, .22, col, shade=.45)
        for k in range(-2, 3):
            P.line([(k * .08, -.38 + hov), (k * .12 + math.sin(t * 4 + k) * .04, -.08 + hov)], acc, .020, smooth_=True)
        _eyes(P, [(0, -.54 + hov)], glow_c, .055, glowing=True, c=c)
    elif kind == "sandworm":
        P.line([(-.52, -.04), (-.24, -.34), (.12, -.58), (.34, -.72)], col, .24, smooth_=True)
        P.ell(.38, -.74, .14, .16, (52, 24, 28))
        for k in range(6):
            a = k * TAU / 6
            P.circ(.38 + math.cos(a) * .12, -.74 + math.sin(a) * .14, .024, acc, False)
    elif kind == "orb":
        glow(c, 0, -.54 + hov, .58, glow_c, .48)
        P.circ(0, -.54 + hov, .24, col, shade=.5)
        P.ell(0, -.54 + hov, .44, .10, None, acc)
        P.ell(0, -.54 + hov, .10, .44, None, acc)
        _eyes(P, [(0, -.54 + hov)], glow_c, .072, glowing=True, c=c)
    elif kind == "insectoid":
        for s in (-1, 1):
            for k in range(2):
                P.line([(s * .14, -.34), (s * (.34 + k * .12), -.24), (s * (.30 + k * .14), -.02)], col, .036)
        P.ell(0, -.52, .20, .24, col, shade=.5)
        _draw_wings(P, 0, -.58, .48, acc, "insect", math.sin(t * 9) * .05)
        P.poly([(-.14, -.82), (0, -.96), (.14, -.82), (0, -.70)], col)
        _eyes(P, [(-.06, -.82), (.06, -.82), (0, -.88)], glow_c, .026, glowing=True, c=c)
    else:
        # Classic grey / slender / 3-eyed alien
        for s in (-1, 1):
            P.line([(s * .09, -.36), (s * .12, -.02)], col, .048)
            P.line([(s * .14, -.64), (s * .30, -.38)], col, .038)
        P.ell(0, -.50, .14, .20, col, shade=.45)
        P.curve([(-.16, -.84), (0, -.98), (.16, -.84), (.08, -.68), (-.08, -.68)], col, shade=.4)
        pts = [(-.07, -.82), (.07, -.82)] if kind != "three_eye" else [(-.08, -.80), (.08, -.80), (0, -.88)]
        _eyes(P, pts, glow_c, .036, glowing=(kind != "grey"), c=c)


# ---------------------------------------------------------------- 300 genuinely distinct creature specs
def _cr(cid, th, tags, aspect, fn_name, kw):
    return (cid, th, tags, aspect, fn_name, kw)


CREATURES_300 = [
    # ==================== 1. THAI/ASIAN FOLKLORE & HORROR MONSTERS (75) ====================
    _cr("cr_phi_pop", "ผีปอบดวงตาวาว", ["horror", "thai", "ghost"], .8, "ghost", dict(col=(68, 52, 56), acc=(214, 62, 58), feat="pop", eye_col=(246, 82, 72))),
    _cr("cr_phi_krahang", "ผีกระหังกระด้งบิน", ["horror", "thai", "ghost"], 1.3, "ghost", dict(col=(96, 76, 60), acc=(196, 158, 92), feat="krahang", eye_col=(242, 186, 72))),
    _cr("cr_phi_takhon", "ผีตาโขนหน้ากากหวด", ["horror", "thai", "festival"], .85, "ghost", dict(col=(186, 56, 52), acc=(236, 198, 72), feat="takhon", eye_col=(255, 255, 255), float_y=False)),
    _cr("cr_phi_phong", "ผีโพงแสงเขียวจมูก", ["horror", "thai", "ghost"], .85, "ghost", dict(col=(56, 72, 60), acc=(112, 246, 152), feat="phong", eye_col=(134, 255, 168))),
    _cr("cr_phi_am", "ผีอำเงาหนักบนอก", ["horror", "thai", "ghost"], .95, "ghost", dict(col=(36, 34, 44), acc=(124, 96, 168), feat="shadow", eye_col=(218, 92, 92))),
    _cr("cr_mae_nak_arm", "ผีแม่นากยืดแขนยาว", ["horror", "thai", "ghost"], 1.35, "ghost", dict(col=(118, 86, 98), acc=(196, 232, 214), feat="long_arm", eye_col=(224, 255, 236))),
    _cr("cr_kuman_thong", "กุมารทองเรืองแสง", ["horror", "thai", "spirit"], .75, "ghost", dict(col=(218, 174, 72), acc=(246, 224, 124), feat="crown", eye_col=(248, 226, 112))),
    _cr("cr_nang_tani", "นางตานีพรายกล้วย", ["horror", "thai", "ghost"], .9, "ghost", dict(col=(78, 134, 82), acc=(142, 244, 156), feat="tani", eye_col=(186, 255, 196))),
    _cr("cr_nang_takhian", "นางตะเคียนต้นไม้ใหญ่", ["horror", "thai", "ghost"], .9, "ghost", dict(col=(112, 78, 56), acc=(236, 194, 98), feat="takhian", eye_col=(246, 214, 126))),
    _cr("cr_phi_kong_koi", "ผีกองกอยขาเดียวกระโดด", ["horror", "thai", "ghost"], .8, "ghost", dict(col=(84, 72, 62), acc=(178, 146, 102), feat="one_leg", eye_col=(236, 212, 92))),
    _cr("cr_phi_lang_kluang", "ผีหลังกลวงเห็นซี่โครง", ["horror", "thai", "ghost"], .85, "ghost", dict(col=(128, 118, 112), acc=(196, 72, 66), feat="hollow_back", eye_col=(236, 236, 224))),
    _cr("cr_yaksha_green", "ยักษ์ทศกัณฐ์เขี้ยวงอ", ["thai", "myth", "guardian"], 1.0, "biped", dict(col=(64, 124, 72), acc=(236, 196, 72), kind="yaksha", horn="crown", eye_col=(246, 78, 62))),
    _cr("cr_yaksha_red", "ยักษ์วัดแจ้งสีชาด", ["thai", "myth", "guardian"], 1.0, "biped", dict(col=(176, 54, 52), acc=(238, 202, 82), kind="yaksha", horn="crown", eye_col=(248, 216, 78))),
    _cr("cr_naga_emerald", "พญานาคเขียวมรกต", ["thai", "myth", "dragon"], 1.4, "dragon", dict(col=(52, 146, 112), acc=(236, 198, 76), orient="eastern", glow_c=(112, 246, 186))),
    _cr("cr_naga_gold", "พญานาคสีทองเจ็ดเศียร", ["thai", "myth", "dragon"], 1.45, "dragon", dict(col=(214, 172, 66), acc=(246, 224, 124), heads=3, wing="feather", glow_c=(255, 224, 112))),
    _cr("cr_garuda_king", "พญาครุฑกางปีกทอง", ["thai", "myth", "guardian"], 1.35, "biped", dict(col=(186, 54, 48), acc=(236, 196, 72), kind="yaksha", wings="feather", horn="crown", eye_col=(248, 224, 92))),
    _cr("cr_rahu_eclipse", "พระราหูอมจันทร์", ["thai", "myth", "night"], .95, "ghost", dict(col=(46, 42, 62), acc=(246, 224, 112), feat="rahu", eye_col=(246, 112, 82))),
    _cr("cr_erawan_elephant", "ช้างเอราวัณเผือกประดับทอง", ["thai", "myth"], 1.35, "quad", dict(col=(236, 234, 226), acc=(234, 194, 76), body=(.46, .28), head_r=.18, ears="big", trunk=True, horn="crown")),
    _cr("cr_hongsa_swan", "หงส์ทองพาหนะสวรรค์", ["thai", "myth", "bird"], 1.1, "bird", dict(col=(234, 196, 82), acc=(248, 226, 142), neck_h=.36, tail="long", crest="plume", wing_spread=True)),
    _cr("cr_makara_sea", "มกรสัตว์หิมพานต์", ["thai", "myth", "sea"], 1.4, "dragon", dict(col=(62, 126, 134), acc=(224, 178, 76), orient="eastern", glow_c=(92, 214, 212))),
    _cr("cr_jiangshi_hop", "ผีดิบจีนเจียงซือแปะยันต์", ["horror", "china", "ghost"], .95, "ghost", dict(col=(48, 56, 92), acc=(236, 212, 88), feat="jiangshi", eye_col=(214, 62, 58), float_y=False)),
    _cr("cr_yuki_onna", "สาวหิมะยูกิอนนะ", ["horror", "japan", "ghost"], .9, "ghost", dict(col=(218, 234, 246), acc=(142, 214, 248), feat="hair", eye_col=(118, 206, 248))),
    _cr("cr_kitsune_nine", "จิ้งจอกเก้าหางไฟวิญญาณ", ["myth", "japan", "fox"], 1.35, "quad", dict(col=(242, 236, 226), acc=(226, 82, 58), body=(.36, .18), tail="nine", ears="point", snout=.14)),
    _cr("cr_tengu_red", "เท็งงูจมูกยาวปีกกา", ["myth", "japan", "horror"], 1.2, "ghost", dict(col=(186, 52, 48), acc=(48, 44, 52), feat="tengu", eye_col=(246, 214, 78))),
    _cr("cr_kappa_river", "กัปปะพรายน้ำกระดองเต่า", ["myth", "japan", "river"], .9, "ghost", dict(col=(88, 152, 86), acc=(142, 218, 224), feat="kappa", eye_col=(24, 26, 30), float_y=False)),
    _cr("cr_oni_blue", "อสูรโอนิสีครามสองเขา", ["myth", "japan", "horror"], .95, "ghost", dict(col=(68, 96, 168), acc=(236, 216, 168), feat="oni", eye_col=(246, 198, 62), float_y=False)),
    _cr("cr_rokurokubi", "ผีคอยาวโรคุโรคุบิ", ["horror", "japan", "ghost"], .95, "ghost", dict(col=(142, 68, 92), acc=(236, 224, 204), feat="rokuro", eye_col=(236, 246, 196))),
    _cr("cr_jorogumo", "ปีศาจแมงมุมหญิงโจโรงุโมะ", ["horror", "japan", "spider"], 1.3, "ghost", dict(col=(156, 48, 62), acc=(42, 38, 46), feat="spider_woman", eye_col=(246, 72, 72), float_y=False)),
    _cr("cr_baku_dream", "บากุสัตว์กินฝันร้าย", ["myth", "japan"], 1.25, "quad", dict(col=(124, 112, 146), acc=(218, 204, 236), body=(.40, .24), trunk=True, spots="belly")),
    _cr("cr_qilin_jade", "กิเลนหยกเขากวาง", ["myth", "china"], 1.3, "quad", dict(col=(72, 158, 128), acc=(236, 206, 86), body=(.40, .22), horn="antler", mane=True, tail="fluffy")),
    _cr("cr_wendigo_skull", "เวนดิโกเขากวางแห่งป่ามืด", ["horror", "forest", "monster"], 1.05, "biped", dict(col=(82, 74, 68), acc=(224, 216, 198), kind="skeleton", horn="antler", eye_col=(246, 72, 62), glow_c=(214, 62, 58))),
    _cr("cr_mimic_chest", "หีบสมบัติปีศาจมิมิก", ["horror", "fantasy", "monster"], 1.15, "slime", dict(col=(136, 86, 48), acc=(218, 184, 72), kind="mimic")),
    _cr("cr_shadow_crawler", "อสูรเงาดำคืบคลาน", ["horror", "monster"], 1.2, "insect", dict(col=(26, 26, 32), acc=(44, 42, 52), kind="spider")),
    _cr("cr_eyeball_orb", "ดวงตาปีศาจลอยกลางอากาศ", ["horror", "monster"], .95, "alien", dict(col=(236, 232, 224), acc=(196, 48, 52), kind="orb", glow_c=(236, 62, 62))),
    _cr("cr_flesh_hound", "หมาปีศาจตาแดงเพลิง", ["horror", "monster"], 1.25, "quad", dict(col=(96, 42, 44), acc=(196, 52, 52), body=(.40, .20), ears="point", snout=.14, stripes=True)),
    _cr("cr_bone_centipede", "ตะขาบกระดูกยักษ์", ["horror", "monster"], 1.45, "reptile", dict(col=(224, 218, 202), acc=(96, 42, 46), kind="snake")),
    _cr("cr_cursed_tv_ghost", "ผีคลานออกจากจอทีวี", ["horror", "modern", "ghost"], 1.15, "ghost", dict(col=(214, 220, 224), acc=(142, 186, 206), feat="tv", eye_col=(214, 244, 255), float_y=False)),
    _cr("cr_mothman_red", "มอธแมนตาแดงปีกมืด", ["horror", "cryptid"], 1.35, "biped", dict(col=(42, 40, 48), acc=(68, 62, 74), kind="yaksha", wings="bat", eye_col=(248, 48, 48), glow_c=(248, 58, 58))),
    _cr("cr_plague_raven", "อีกากาฬโรคดวงตาเรืองแสง", ["horror", "bird"], 1.05, "bird", dict(col=(34, 34, 40), acc=(58, 56, 66), beak="hook", wing_spread=True)),
    _cr("cr_banshee_wail", "แบนชีวิญญาณกรีดร้อง", ["horror", "ghost"], .95, "ghost", dict(col=(156, 178, 198), acc=(186, 224, 248), feat="banshee", eye_col=(214, 246, 255))),
    _cr("cr_wraith_cloak", "เรธวิญญาณผ้าคลุมมืด", ["horror", "ghost"], .95, "ghost", dict(col=(36, 38, 48), acc=(118, 214, 176), feat="wraith", eye_col=(128, 246, 196))),
    _cr("cr_lich_king", "ลิชราชาโครงกระดูก", ["horror", "fantasy", "undead"], .95, "biped", dict(col=(74, 52, 92), acc=(134, 244, 146), kind="skeleton", horn="crown", eye_col=(142, 255, 148), glow_c=(118, 236, 134))),
    _cr("cr_skeleton_knight", "นักรบโครงกระดูก", ["horror", "fantasy", "undead"], .85, "biped", dict(col=(228, 222, 206), acc=(112, 118, 128), kind="skeleton", eye_col=(236, 72, 62))),
    _cr("cr_gargoyle_stone", "การ์กอยล์หินปีกค้างคาว", ["horror", "gothic"], 1.3, "biped", dict(col=(104, 108, 114), acc=(78, 82, 88), kind="golem", wings="bat", horn="curved", eye_col=(236, 178, 62))),
    _cr("cr_vampire_bat_lord", "ค้างคาวแวมไพร์ยักษ์", ["horror", "vampire"], 1.45, "dragon", dict(col=(46, 34, 44), acc=(148, 38, 48), wing="bat", glow_c=(236, 52, 62))),
    _cr("cr_werewolf_beast", "มนุษย์หมาป่าหอนคืนเพ็ญ", ["horror", "monster"], 1.05, "biped", dict(col=(78, 72, 68), acc=(118, 110, 104), kind="ogre", horn="straight", eye_col=(246, 206, 62))),
    _cr("cr_swamp_sludge", "อสูรโคลนหนองน้ำ", ["horror", "monster"], 1.1, "slime", dict(col=(64, 82, 54), acc=(112, 142, 74), kind="slime")),
    _cr("cr_cursed_lantern", "ผีโคมไฟญี่ปุ่นโชจินโอบาเกะ", ["horror", "japan", "ghost"], .85, "slime", dict(col=(214, 168, 92), acc=(196, 54, 48), kind="wisp")),
    _cr("cr_umbrella_ghost", "ผีร่มกระดาษคาสะโอบาเกะ", ["horror", "japan", "ghost"], .85, "ghost", dict(col=(196, 72, 62), acc=(236, 206, 146), feat="one_leg", eye_col=(255, 244, 186))),
    _cr("cr_kodama_spirit", "โคดามะวิญญาณป่าขาว", ["myth", "japan", "forest"], .75, "slime", dict(col=(236, 242, 236), acc=(178, 224, 196), kind="kodama")),
    _cr("cr_ghost_cat_bakeneko", "แมวผีสองหางบาเกะเนโกะ", ["horror", "japan", "cat"], 1.2, "quad", dict(col=(46, 44, 54), acc=(134, 244, 186), body=(.34, .18), ears="point", tail="nine", snout=.08)),
    _cr("cr_tanuki_spirit", "ทานูกิแปลงกายใบไม้บนหัว", ["myth", "japan"], 1.15, "quad", dict(col=(136, 102, 72), acc=(82, 62, 46), body=(.36, .22), tail="fluffy", ears="round", spots="belly")),
    _cr("cr_komainu_guard", "สุนัขเฝ้าศาลเจ้าโคมะอินุ", ["myth", "japan", "guardian"], 1.2, "quad", dict(col=(176, 182, 178), acc=(124, 134, 128), body=(.38, .22), mane=True, tail="fluffy")),
    _cr("cr_hellhound_fire", "สุนัขนรกขนลุกเป็นไฟ", ["horror", "fantasy"], 1.25, "quad", dict(col=(42, 34, 38), acc=(236, 102, 42), body=(.40, .20), ears="point", mane=True, tail="long_tuft")),
    _cr("cr_cerberus_three", "เซอร์เบอรัสหมาสามหัว", ["myth", "horror"], 1.35, "dragon", dict(col=(56, 48, 52), acc=(186, 58, 48), heads=3, wing="bat", glow_c=(246, 98, 52))),
    _cr("cr_blood_slime", "สไลม์โลหิตสยอง", ["horror", "monster"], 1.1, "slime", dict(col=(168, 32, 38), acc=(224, 72, 72), kind="slime")),
    _cr("cr_bone_hound", "หมาโครงกระดูกสุสาน", ["horror", "undead"], 1.25, "quad", dict(col=(228, 224, 210), acc=(92, 86, 82), body=(.38, .18), stripes=True, ears="point")),
    _cr("cr_phantom_owl", "นกฮูกวิญญาณเรืองแสง", ["horror", "ghost", "bird"], 1.0, "bird", dict(col=(178, 224, 232), acc=(118, 192, 212), beak="hook", wing_spread=True)),
    _cr("cr_grave_worm", "หนอนสุสานยักษ์", ["horror", "monster"], 1.35, "alien", dict(col=(136, 118, 108), acc=(236, 224, 198), kind="sandworm")),
    _cr("cr_cursed_talisman_spirit", "วิญญาณผ้ายันต์ลอยได้", ["horror", "thai", "ghost"], .8, "ghost", dict(col=(196, 178, 122), acc=(206, 54, 48), feat="talisman", eye_col=(246, 212, 82))),
    _cr("cr_drowned_kelpie", "ม้าพรายน้ำเคลปี", ["horror", "myth", "sea"], 1.3, "quad", dict(col=(54, 96, 98), acc=(118, 212, 192), body=(.44, .22), neck=(.28, -.68), mane=True, tail="long_tuft")),
    _cr("cr_gorgon_medusa", "เมดูซ่าผมงูพิษ", ["myth", "horror"], .95, "biped", dict(col=(78, 128, 86), acc=(142, 196, 92), kind="treant", eye_col=(246, 224, 72), glow_c=(134, 236, 112))),
    _cr("cr_harpy_claw", "ฮาร์ปี้นกปีศาจ", ["myth", "horror"], 1.3, "biped", dict(col=(134, 104, 86), acc=(92, 62, 54), kind="yaksha", wings="feather", eye_col=(236, 186, 62))),
    _cr("cr_mummy_wrap", "มัมมี่พันผ้าดิบฟื้นคืนชีพ", ["horror", "egypt", "undead"], .85, "biped", dict(col=(214, 202, 172), acc=(142, 128, 98), kind="skeleton", eye_col=(142, 246, 152), glow_c=(128, 236, 142))),
    _cr("cr_franken_monster", "อสูรแฟรงเกนสไตน์", ["horror", "classic"], .95, "biped", dict(col=(118, 152, 114), acc=(62, 66, 72), kind="ogre", eye_col=(236, 236, 224))),
    _cr("cr_headless_horse", "อาชาดำไร้ผู้ขี่", ["horror", "ghost"], 1.3, "quad", dict(col=(34, 34, 40), acc=(196, 62, 52), body=(.44, .24), neck=(.28, -.68), mane=True)),
    _cr("cr_chupacabra", "ชูปาคาบราสัตว์ประหลาด", ["horror", "cryptid"], 1.2, "quad", dict(col=(88, 92, 78), acc=(186, 62, 58), body=(.36, .20), stripes=True, horn="straight")),
    _cr("cr_jersey_devil", "ปีศาจเจอร์ซีย์มีปีก", ["horror", "cryptid"], 1.3, "dragon", dict(col=(92, 68, 56), acc=(62, 44, 40), wing="bat", glow_c=(236, 82, 54))),
    _cr("cr_bigfoot_yeti", "บิ๊กฟุตแห่งป่าลึก", ["horror", "cryptid", "forest"], 1.0, "biped", dict(col=(96, 68, 48), acc=(68, 46, 32), kind="yeti", eye_col=(236, 198, 72))),
    _cr("cr_abominable_yeti", "เยติหิมะหิมาลัย", ["myth", "cryptid", "ice"], 1.0, "biped", dict(col=(224, 234, 242), acc=(156, 186, 212), kind="yeti", eye_col=(82, 196, 246))),
    _cr("cr_loch_ness", "เนสซีสัตว์ประหลาดทะเลสาบ", ["myth", "cryptid", "sea"], 1.4, "dragon", dict(col=(62, 108, 114), acc=(98, 154, 152), orient="eastern")),
    _cr("cr_cursed_spider_queen", "ราชินีแมงมุมแม่ม่ายดำยักษ์", ["horror", "spider"], 1.3, "insect", dict(col=(32, 30, 36), acc=(214, 44, 48), kind="spider")),
    _cr("cr_shadow_wisp_blue", "ดวงไฟวิญญาณสีฟ้า", ["horror", "ghost", "night"], .8, "slime", dict(col=(72, 178, 246), acc=(196, 242, 255), kind="wisp")),
    _cr("cr_shadow_wisp_red", "ดวงไฟอาฆาตสีแดง", ["horror", "ghost", "night"], .8, "slime", dict(col=(236, 58, 58), acc=(255, 196, 168), kind="wisp")),
    _cr("cr_hanuman_white", "หนุมานวานรเผือก", ["thai", "myth", "hero"], .95, "biped", dict(col=(242, 242, 238), acc=(236, 194, 72), kind="yaksha", horn="crown", eye_col=(28, 30, 34))),

    # ==================== 2. REAL-WORLD ANIMALS (75 — NO BIG CATS!) ====================
    _cr("ani_thai_elephant", "ช้างไทยงางาม", ["animal", "thai", "wildlife"], 1.35, "quad", dict(col=(134, 136, 140), acc=(108, 110, 116), body=(.46, .28), head_r=.18, ears="big", trunk=True)),
    _cr("ani_water_buffalo", "ควายไทยเขาโค้ง", ["animal", "thai", "farm"], 1.35, "quad", dict(col=(74, 72, 78), acc=(52, 50, 56), body=(.44, .26), head_r=.16, horn="curved")),
    _cr("ani_siamese_cat", "แมววิเชียรมาศไทย", ["animal", "thai", "pet"], 1.15, "quad", dict(col=(234, 224, 202), acc=(84, 68, 58), body=(.32, .16), ears="point", snout=.08, tail="curve")),
    _cr("ani_bangkaew_dog", "สุนัขบางแก้วขนฟู", ["animal", "thai", "pet"], 1.2, "quad", dict(col=(238, 234, 226), acc=(124, 88, 58), body=(.36, .20), ears="point", tail="fluffy", spots="dots")),
    _cr("ani_corgi_dog", "สุนัขคอร์กี้ขาสั้น", ["animal", "pet", "cute"], 1.2, "quad", dict(col=(218, 148, 76), acc=(244, 240, 232), body=(.38, .18), legs_h=.18, ears="long", tail="short", spots="belly")),
    _cr("ani_shiba_inu", "สุนัขชิบะอินุยิ้ม", ["animal", "pet", "cute"], 1.2, "quad", dict(col=(214, 142, 72), acc=(242, 234, 214), body=(.36, .19), ears="point", tail="fluffy", spots="belly")),
    _cr("ani_capybara", "คาปิบาร่านิ่งชิล", ["animal", "cute", "wildlife"], 1.25, "quad", dict(col=(148, 112, 78), acc=(116, 86, 58), body=(.42, .24), legs_h=.22, ears="round", tail="short", snout=.18)),
    _cr("ani_red_panda", "แพนด้าแดงหางพวง", ["animal", "cute", "wildlife"], 1.25, "quad", dict(col=(192, 86, 48), acc=(62, 46, 42), body=(.34, .18), tail="fluffy", ears="round", spots="belly")),
    _cr("ani_giant_panda", "หมีแพนด้ายักษ์", ["animal", "cute", "wildlife"], 1.2, "quad", dict(col=(242, 242, 240), acc=(36, 36, 40), body=(.42, .26), ears="round", tail="short", spots="dots")),
    _cr("ani_malayan_tapir", "สมเสร็จไทยสองสี", ["animal", "thai", "wildlife"], 1.25, "quad", dict(col=(44, 44, 48), acc=(236, 234, 228), body=(.42, .24), spots="belly", snout=.18)),
    _cr("ani_pangolin", "ตัวนิ่มเกล็ดเกราะ", ["animal", "thai", "wildlife"], 1.3, "quad", dict(col=(128, 108, 86), acc=(96, 78, 60), body=(.40, .20), legs_h=.18, spots="armor", tail="kangaroo")),
    _cr("ani_hippo", "ฮิปโปโปเตมัสอ้วนกลม", ["animal", "wildlife"], 1.35, "quad", dict(col=(126, 118, 128), acc=(162, 142, 152), body=(.48, .28), legs_h=.22, ears="round", tail="short", snout=.22)),
    _cr("ani_rhino", "แรดนอเดียวเกราะหนา", ["animal", "wildlife"], 1.35, "quad", dict(col=(118, 120, 124), acc=(214, 206, 186), body=(.46, .26), horn="uni", spots="armor")),
    _cr("ani_giraffe", "ยีราฟคอยาวลายจุด", ["animal", "wildlife"], 1.0, "quad", dict(col=(232, 188, 92), acc=(148, 92, 46), body=(.34, .18), neck=(.20, -.56), legs_h=.34, spots="dots", horn="straight")),
    _cr("ani_zebra", "ม้าลายขาวดำ", ["animal", "wildlife"], 1.25, "quad", dict(col=(240, 240, 238), acc=(36, 36, 40), body=(.40, .22), neck=(.24, -.64), stripes=True, mane=True)),
    _cr("ani_camel", "อูฐทะเลทรายโหนกสูง", ["animal", "desert"], 1.3, "quad", dict(col=(198, 162, 112), acc=(158, 124, 78), body=(.42, .22), neck=(.32, -.72), legs_h=.44, hump=True)),
    _cr("ani_llama", "ลามะขนฟู", ["animal", "cute", "farm"], 1.15, "quad", dict(col=(236, 228, 212), acc=(196, 178, 148), body=(.34, .19), neck=(.20, -.54), legs_h=.32, ears="long", tail="short")),
    _cr("ani_polar_bear", "หมีขั้วโลกสีขาว", ["animal", "ice", "wildlife"], 1.3, "quad", dict(col=(240, 244, 248), acc=(206, 218, 228), body=(.46, .26), ears="round", tail="short")),
    _cr("ani_grizzly_bear", "หมีกริซลีสีน้ำตาล", ["animal", "forest", "wildlife"], 1.3, "quad", dict(col=(118, 82, 54), acc=(86, 58, 38), body=(.46, .26), ears="round", tail="short")),
    _cr("ani_grey_wolf", "หมาป่าสีเทา", ["animal", "forest", "wildlife"], 1.25, "quad", dict(col=(118, 122, 128), acc=(214, 216, 218), body=(.40, .20), ears="point", tail="fluffy", spots="belly")),
    _cr("ani_red_fox", "สุนัขจิ้งจอกส้มหางขาว", ["animal", "forest", "cute"], 1.2, "quad", dict(col=(214, 108, 48), acc=(244, 238, 228), body=(.34, .17), ears="point", tail="fluffy", spots="belly")),
    _cr("ani_raccoon", "แรคคูนหางปล้อง", ["animal", "forest", "cute"], 1.2, "quad", dict(col=(128, 130, 134), acc=(48, 48, 54), body=(.34, .19), ears="round", tail="fluffy", stripes=True)),
    _cr("ani_river_otter", "นากน้ำขี้เล่น", ["animal", "river", "cute"], 1.25, "quad", dict(col=(116, 86, 62), acc=(186, 158, 126), body=(.40, .15), legs_h=.16, tail="kangaroo", spots="belly")),
    _cr("ani_beaver", "บีเวอร์หางแบน", ["animal", "river"], 1.25, "quad", dict(col=(126, 88, 58), acc=(84, 58, 38), body=(.38, .22), legs_h=.16, tail="beaver", ears="round")),
    _cr("ani_hedgehog", "เม่นแคระหนามฟู", ["animal", "pet", "cute"], 1.1, "quad", dict(col=(118, 96, 78), acc=(196, 178, 156), body=(.34, .22), legs_h=.12, shell=True, tail="short")),
    _cr("ani_squirrel", "กระรอกหางพวง", ["animal", "forest", "cute"], 1.1, "quad", dict(col=(168, 112, 66), acc=(218, 178, 126), body=(.28, .18), tail="fluffy", ears="point")),
    _cr("ani_koala", "โคอาล่าหูกกลม", ["animal", "cute", "wildlife"], 1.0, "quad", dict(col=(154, 158, 162), acc=(232, 234, 236), body=(.32, .22), ears="round", tail="short", spots="belly")),
    _cr("ani_kangaroo", "จิงโจ้หางยาว", ["animal", "wildlife"], 1.25, "quad", dict(col=(178, 128, 82), acc=(224, 194, 152), body=(.34, .24), tail="kangaroo", ears="long", spots="belly")),
    _cr("ani_moose", "กวางมูสเขาใหญ่", ["animal", "forest", "wildlife"], 1.25, "quad", dict(col=(96, 72, 54), acc=(186, 162, 124), body=(.44, .24), legs_h=.42, horn="antler")),
    _cr("ani_reindeer", "กวางเรนเดียร์หิมะ", ["animal", "ice", "holiday"], 1.25, "quad", dict(col=(148, 118, 92), acc=(224, 212, 188), body=(.38, .20), legs_h=.40, horn="antler", spots="belly")),
    _cr("ani_mountain_goat", "แพะภูเขาขาว", ["animal", "mountain"], 1.2, "quad", dict(col=(236, 234, 226), acc=(148, 138, 122), body=(.36, .20), horn="curved", tail="short")),
    _cr("ani_pig_pink", "หมูชมพูตัวอ้วน", ["animal", "farm", "cute"], 1.2, "quad", dict(col=(238, 176, 184), acc=(214, 134, 146), body=(.40, .24), legs_h=.20, ears="flop", tail="short", snout=.16)),
    _cr("ani_dairy_cow", "วัวนมลายขาวดำ", ["animal", "farm"], 1.3, "quad", dict(col=(240, 240, 236), acc=(44, 44, 48), body=(.44, .24), spots="dots", horn="straight", tail="long_tuft")),
    _cr("ani_white_horse", "ม้าขาวสง่างาม", ["animal", "farm", "period"], 1.3, "quad", dict(col=(242, 240, 236), acc=(212, 206, 196), body=(.44, .22), neck=(.28, -.68), mane=True, tail="long_tuft")),
    _cr("ani_rabbit_white", "กระต่ายขาวหูยาว", ["animal", "pet", "cute"], 1.05, "quad", dict(col=(244, 242, 240), acc=(238, 182, 192), body=(.30, .20), legs_h=.14, ears="long", tail="short")),
    _cr("ani_monitor_lizard", "ตัวเหี้ยริมคลองไทย", ["animal", "thai", "reptile"], 1.45, "reptile", dict(col=(82, 86, 68), acc=(168, 162, 108), kind="lizard")),
    _cr("ani_tokay_gecko", "ตุ๊กแกบ้านลายจุดส้ม", ["animal", "thai", "reptile"], 1.35, "reptile", dict(col=(118, 148, 172), acc=(226, 118, 62), kind="lizard")),
    _cr("ani_king_cobra", "งูจงอางแผ่แม่เบี้ย", ["animal", "thai", "reptile"], 1.15, "reptile", dict(col=(74, 82, 58), acc=(196, 178, 104), kind="snake")),
    _cr("ani_python_retic", "งูเหลือมลายตาข่าย", ["animal", "thai", "reptile"], 1.3, "reptile", dict(col=(138, 122, 82), acc=(84, 68, 44), kind="snake")),
    _cr("ani_crocodile", "จระเข้น้ำเค็มปากกว้าง", ["animal", "thai", "reptile"], 1.55, "reptile", dict(col=(78, 108, 68), acc=(134, 152, 98), kind="croc")),
    _cr("ani_chameleon", "กิ้งก่าคาเมเลียนสีสด", ["animal", "reptile"], 1.3, "reptile", dict(col=(82, 178, 98), acc=(232, 196, 72), kind="lizard")),
    _cr("ani_axolotl", "แอกโซลอเติลชมพู", ["animal", "cute", "water"], 1.3, "reptile", dict(col=(244, 186, 202), acc=(218, 98, 134), kind="axolotl")),
    _cr("ani_tree_frog", "กบปาดสีเขียวสด", ["animal", "nature", "cute"], 1.0, "reptile", dict(col=(88, 186, 86), acc=(232, 224, 134), kind="frog")),
    _cr("ani_poison_frog", "กบลูกศรพิษสีฟ้า", ["animal", "forest", "reptile"], 1.0, "reptile", dict(col=(56, 136, 226), acc=(36, 38, 48), kind="frog")),
    _cr("ani_hornbill", "นกเงือกปากใหญ่", ["animal", "thai", "bird"], 1.15, "bird", dict(col=(36, 36, 40), acc=(238, 232, 214), beak="hornbill", tail="long")),
    _cr("ani_peacock", "นกยูงรำแพนหาง", ["animal", "bird", "thai"], 1.2, "bird", dict(col=(42, 108, 168), acc=(52, 158, 128), neck_h=.32, tail="peacock", crest="plume")),
    _cr("ani_flamingo", "นกฟลามิงโกสีชมพู", ["animal", "bird"], .95, "bird", dict(col=(242, 134, 162), acc=(218, 92, 128), body_y=-.54, neck_h=.36, beak="hook", legs_h=.48)),
    _cr("ani_toucan", "นกทูแคนปากสีรุ้ง", ["animal", "bird"], 1.1, "bird", dict(col=(34, 34, 38), acc=(236, 198, 62), beak="toucan")),
    _cr("ani_penguin", "เพนกวินจักรพรรดิ", ["animal", "bird", "ice"], .85, "bird", dict(col=(38, 42, 52), acc=(244, 244, 244), body_y=-.40, neck_h=.22, legs_h=.16)),
    _cr("ani_pelican", "นกกระทุงปากถุง", ["animal", "bird", "sea"], 1.15, "bird", dict(col=(236, 234, 226), acc=(196, 188, 174), beak="pelican", neck_h=.26)),
    _cr("ani_scarlet_macaw", "นกแก้วมาคอว์สีแดง", ["animal", "bird", "tropical"], 1.15, "bird", dict(col=(214, 52, 48), acc=(56, 128, 214), beak="hook", tail="long")),
    _cr("ani_white_cockatoo", "นกกระตั้วหงอนเหลือง", ["animal", "bird", "pet"], 1.05, "bird", dict(col=(244, 244, 240), acc=(242, 206, 62), beak="hook", crest="plume")),
    _cr("ani_rooster_thai", "ไก่ชนไทยหงอนแดง", ["animal", "thai", "farm", "bird"], 1.1, "bird", dict(col=(156, 62, 42), acc=(48, 62, 58), crest="comb", tail="long")),
    _cr("ani_barn_owl", "นกแสกหน้าขาว", ["animal", "bird", "night"], .95, "bird", dict(col=(214, 186, 142), acc=(242, 238, 228), beak="hook", wing_spread=True)),
    _cr("ani_blue_whale", "วาฬสีน้ำเงินยักษ์", ["animal", "sea", "marine"], 1.6, "marine", dict(col=(62, 108, 152), acc=(186, 212, 232), shape="whale")),
    _cr("ani_orca_whale", "วาฬเพชฌฆาตออร์กา", ["animal", "sea", "marine"], 1.6, "marine", dict(col=(32, 34, 40), acc=(244, 244, 244), shape="whale")),
    _cr("ani_narwhal", "วาฬนาร์วาฬงาเกลียว", ["animal", "sea", "ice"], 1.65, "marine", dict(col=(134, 156, 178), acc=(214, 226, 236), shape="whale", horn="narwhal")),
    _cr("ani_hammerhead", "ฉลามหัวค้อน", ["animal", "sea", "marine"], 1.55, "marine", dict(col=(118, 128, 138), acc=(196, 206, 214), shape="shark", fin="hammer")),
    _cr("ani_great_white", "ฉลามขาวเจ้าสมุทร", ["animal", "sea", "marine"], 1.55, "marine", dict(col=(104, 118, 132), acc=(232, 236, 240), shape="shark")),
    _cr("ani_manta_ray", "ปลากระเบนราหู", ["animal", "sea", "marine"], 1.45, "marine", dict(col=(52, 68, 92), acc=(196, 212, 224), shape="ray")),
    _cr("ani_giant_octopus", "หมึกยักษ์แปดหนวด", ["animal", "sea", "marine"], 1.2, "marine", dict(col=(196, 78, 72), acc=(242, 198, 92), shape="octopus", tentacles=8)),
    _cr("ani_sea_turtle", "เต่าทะเลกระดองลาย", ["animal", "sea", "marine"], 1.3, "marine", dict(col=(88, 142, 92), acc=(124, 96, 62), shape="turtle")),
    _cr("ani_seahorse", "ม้าน้ำสีทอง", ["animal", "sea", "marine"], .85, "marine", dict(col=(228, 172, 68), acc=(244, 214, 126), shape="seahorse")),
    _cr("ani_anglerfish", "ปลาแองเกลอร์ไฟล่อเหยื่อ", ["animal", "sea", "deep"], 1.2, "marine", dict(col=(58, 52, 66), acc=(92, 82, 104), shape="fish", glow_lure=True)),
    _cr("ani_pufferfish", "ปลาปักเป้าพองตัว", ["animal", "sea", "cute"], 1.1, "marine", dict(col=(228, 192, 108), acc=(186, 136, 68), shape="fish", fin="puffer")),
    _cr("ani_betta_fish", "ปลากัดไทยหางพริ้ว", ["animal", "thai", "fish"], 1.3, "marine", dict(col=(48, 98, 214), acc=(224, 58, 82), shape="fish", fin="betta")),
    _cr("ani_koi_carp", "ปลาคาร์ปโคฮาคุ", ["animal", "fish", "japan"], 1.25, "marine", dict(col=(244, 242, 238), acc=(218, 62, 48), shape="fish")),
    _cr("ani_jellyfish_pink", "แมงกะพรุนเรืองแสงชมพู", ["animal", "sea", "marine"], .95, "marine", dict(col=(236, 146, 196), acc=(252, 198, 228), shape="jelly", glow_lure=True)),
    _cr("ani_red_crab", "ปูทะเลก้ามใหญ่", ["animal", "sea", "thai"], 1.3, "marine", dict(col=(206, 64, 52), acc=(236, 118, 72), shape="crab")),
    _cr("ani_praying_mantis", "ตั๊กแตนตำข้าวสีเขียว", ["animal", "insect"], 1.2, "insect", dict(col=(96, 178, 78), acc=(142, 214, 108), kind="mantis")),
    _cr("ani_stag_beetle", "ด้วงคีมเขาใหญ่", ["animal", "insect"], 1.25, "insect", dict(col=(78, 48, 38), acc=(112, 68, 48), kind="stag")),
    _cr("ani_monarch_butterfly", "ผีเสื้อจักรพรรดิส้มดำ", ["animal", "insect"], 1.3, "insect", dict(col=(236, 134, 48), acc=(42, 38, 36), kind="butterfly")),
    _cr("ani_dragonfly_blue", "แมลงปอสีฟ้าใส", ["animal", "insect"], 1.3, "insect", dict(col=(56, 152, 218), acc=(186, 232, 248), kind="dragonfly")),
    _cr("ani_honeybee", "ผึ้งงานลายเหลืองดำ", ["animal", "insect", "cute"], 1.15, "insect", dict(col=(242, 198, 52), acc=(44, 40, 38), kind="bee")),
    _cr("ani_scorpion_black", "แมงป่องช้างหางพิษ", ["animal", "insect", "desert"], 1.3, "insect", dict(col=(42, 40, 48), acc=(82, 76, 88), kind="scorpion")),

    # ==================== 3. FANTASY & MYTHICAL BEASTS (75) ====================
    _cr("fan_fire_dragon", "มังกรเพลิงพ่นไฟ", ["fantasy", "dragon", "fire"], 1.45, "dragon", dict(col=(186, 48, 44), acc=(236, 134, 48), wing="bat", glow_c=(248, 168, 56))),
    _cr("fan_ice_wyvern", "ไวเวิร์นน้ำแข็งเยือกเย็น", ["fantasy", "dragon", "ice"], 1.45, "dragon", dict(col=(118, 186, 228), acc=(206, 238, 252), wing="bat", glow_c=(146, 232, 255))),
    _cr("fan_eastern_lung", "มังกรจีนหลงเหินฟ้า", ["fantasy", "dragon", "china"], 1.5, "dragon", dict(col=(206, 56, 52), acc=(238, 198, 72), orient="eastern", glow_c=(248, 212, 92))),
    _cr("fan_hydra_three", "ไฮดราสามหัวแห่งหนองน้ำ", ["fantasy", "dragon", "boss"], 1.5, "dragon", dict(col=(62, 118, 86), acc=(134, 196, 108), heads=3, wing="bat", glow_c=(152, 246, 128))),
    _cr("fan_phoenix_bird", "นกฟีนิกซ์อมตะเปลวเพลิง", ["fantasy", "bird", "fire"], 1.3, "bird", dict(col=(236, 98, 42), acc=(248, 206, 68), neck_h=.26, tail="peacock", crest="plume", wing_spread=True)),
    _cr("fan_griffin_gold", "กริฟฟินเจ้าเวหา", ["fantasy", "myth", "bird"], 1.4, "dragon", dict(col=(206, 158, 76), acc=(238, 216, 152), wing="feather")),
    _cr("fan_pegasus_white", "เพกาซัสม้ามีปีกสวรรค์", ["fantasy", "myth"], 1.4, "dragon", dict(col=(244, 244, 248), acc=(196, 224, 246), wing="feather", glow_c=(214, 238, 255))),
    _cr("fan_unicorn_pure", "ยูนิคอร์นเขาทอง", ["fantasy", "myth", "cute"], 1.3, "quad", dict(col=(246, 244, 248), acc=(238, 198, 86), body=(.42, .22), neck=(.26, -.66), horn="uni", mane=True, tail="fluffy")),
    _cr("fan_minotaur_axe", "มิโนทอร์วัวกระทิงเขาวงกต", ["fantasy", "myth", "monster"], 1.0, "biped", dict(col=(118, 76, 52), acc=(224, 212, 186), kind="minotaur", horn="curved", eye_col=(246, 78, 56))),
    _cr("fan_cyclops_giant", "ไซคลอปส์ยักษ์ตาเดียว", ["fantasy", "myth", "monster"], 1.0, "biped", dict(col=(142, 126, 108), acc=(96, 82, 68), kind="cyclops", eye_col=(246, 196, 68))),
    _cr("fan_stone_golem", "โกเล็มศิลาโบราณ", ["fantasy", "golem", "earth"], 1.05, "biped", dict(col=(128, 132, 136), acc=(92, 186, 124), kind="golem", eye_col=(112, 246, 178), glow_c=(92, 236, 168))),
    _cr("fan_crystal_golem", "โกเล็มผลึกคริสตัล", ["fantasy", "golem", "magic"], 1.05, "biped", dict(col=(96, 178, 214), acc=(178, 238, 252), kind="crystal", eye_col=(224, 255, 255), glow_c=(118, 228, 252))),
    _cr("fan_magma_golem", "โกเล็มลาวาภูเขาไฟ", ["fantasy", "golem", "fire"], 1.05, "biped", dict(col=(62, 54, 56), acc=(246, 118, 42), kind="crystal", eye_col=(255, 206, 68), glow_c=(246, 108, 42))),
    _cr("fan_treant_elder", "ทรีแอนท์ต้นไม้เดินได้", ["fantasy", "nature", "forest"], 1.1, "biped", dict(col=(112, 78, 52), acc=(78, 148, 72), kind="treant", eye_col=(236, 218, 92))),
    _cr("fan_slime_king", "ราชาสไลม์สวมมงกุฎทอง", ["fantasy", "slime", "cute"], 1.15, "slime", dict(col=(68, 168, 236), acc=(156, 224, 252), kind="slime", crown=True)),
    _cr("fan_slime_fire", "สไลม์เพลิงสีส้ม", ["fantasy", "slime", "fire"], 1.1, "slime", dict(col=(238, 112, 48), acc=(252, 206, 92), kind="slime")),
    _cr("fan_slime_poison", "สไลม์พิษสีม่วง", ["fantasy", "slime", "poison"], 1.1, "slime", dict(col=(148, 68, 186), acc=(212, 134, 244), kind="slime")),
    _cr("fan_slime_emerald", "สไลม์มรกตเรืองแสง", ["fantasy", "slime", "cute"], 1.1, "slime", dict(col=(72, 196, 118), acc=(168, 246, 186), kind="slime")),
    _cr("fan_mushroom_kin", "ภูตเห็ดแดงเดินได้", ["fantasy", "forest", "cute"], .95, "slime", dict(col=(206, 56, 52), acc=(246, 238, 224), kind="mushroom")),
    _cr("fan_mushroom_glow", "ภูตเห็ดเรืองแสงสีฟ้า", ["fantasy", "cave", "cute"], .95, "slime", dict(col=(62, 168, 226), acc=(186, 242, 255), kind="mushroom")),
    _cr("fan_goblin_scout", "ก็อบลินเขียวถืออาวุธ", ["fantasy", "monster"], .85, "biped", dict(col=(96, 146, 74), acc=(134, 96, 62), kind="ogre", eye_col=(246, 198, 62))),
    _cr("fan_orc_warlord", "แม่ทัพออร์คเขี้ยวใหญ่", ["fantasy", "monster", "warrior"], 1.05, "biped", dict(col=(84, 118, 68), acc=(168, 52, 48), kind="ogre", horn="straight", eye_col=(246, 72, 62))),
    _cr("fan_bridge_troll", "โทรลล์ยักษ์ใต้สะพาน", ["fantasy", "monster"], 1.05, "biped", dict(col=(104, 122, 98), acc=(78, 86, 72), kind="yeti", eye_col=(236, 178, 62))),
    _cr("fan_kraken_deep", "คราเคนหมึกยักษ์ล่มเรือ", ["fantasy", "sea", "boss"], 1.35, "marine", dict(col=(76, 48, 88), acc=(236, 86, 86), shape="octopus", tentacles=8, glow_lure=True)),
    _cr("fan_leviathan_sea", "เลเวียธานพญามังกรทะเล", ["fantasy", "sea", "dragon"], 1.55, "dragon", dict(col=(46, 98, 138), acc=(112, 224, 232), orient="eastern", glow_c=(118, 236, 246))),
    _cr("fan_basilisk_serpent", "บาซิลิสก์งูยักษ์ตาสาปหิน", ["fantasy", "reptile", "monster"], 1.35, "reptile", dict(col=(68, 116, 72), acc=(236, 196, 62), kind="snake")),
    _cr("fan_bone_dragon", "มังกรโครงกระดูกอันเดด", ["fantasy", "dragon", "undead"], 1.45, "dragon", dict(col=(224, 218, 202), acc=(134, 244, 152), wing="bat", glow_c=(134, 244, 152))),
    _cr("fan_crystal_dragon", "มังกรผลึกเพชร", ["fantasy", "dragon", "magic"], 1.45, "dragon", dict(col=(148, 212, 242), acc=(226, 246, 255), wing="bat", glow_c=(186, 236, 255))),
    _cr("fan_shadow_dragon", "มังกรทมิฬแห่งความมืด", ["fantasy", "dragon", "villain"], 1.45, "dragon", dict(col=(38, 34, 48), acc=(158, 62, 214), wing="bat", glow_c=(186, 78, 246))),
    _cr("fan_forest_dragon", "มังกรพฤกษาปีกใบไม้", ["fantasy", "dragon", "nature"], 1.45, "dragon", dict(col=(68, 146, 82), acc=(148, 214, 104), wing="feather", glow_c=(158, 238, 118))),
    _cr("fan_thunderbird", "นกสายฟ้าธันเดอร์เบิร์ด", ["fantasy", "bird", "lightning"], 1.3, "bird", dict(col=(62, 118, 186), acc=(248, 224, 72), beak="hook", crest="plume", wing_spread=True)),
    _cr("fan_cockatrice", "ค็อกคาทริซไก่มังกร", ["fantasy", "monster"], 1.2, "bird", dict(col=(156, 98, 52), acc=(186, 48, 48), crest="comb", tail="long", wing_spread=True)),
    _cr("fan_jackalope", "แจ็กคาโลปกระต่ายมีเขา", ["fantasy", "cute"], 1.1, "quad", dict(col=(178, 146, 112), acc=(236, 226, 206), body=(.32, .18), legs_h=.16, ears="long", horn="antler", tail="short")),
    _cr("fan_carbuncle_gem", "คาร์บังเคิลจิ้งจอกอัญมณี", ["fantasy", "cute", "magic"], 1.15, "quad", dict(col=(142, 214, 236), acc=(236, 72, 112), body=(.32, .18), ears="long", tail="fluffy", horn="uni")),
    _cr("fan_moon_rabbit", "กระต่ายจันทราเรืองแสง", ["fantasy", "cute", "night"], 1.05, "quad", dict(col=(234, 242, 255), acc=(246, 216, 112), body=(.30, .19), legs_h=.14, ears="long", tail="short")),
    _cr("fan_cloud_sheep", "แกะเมฆาลอยฟ้า", ["fantasy", "cute", "sky"], 1.15, "quad", dict(col=(244, 248, 252), acc=(186, 212, 238), body=(.38, .26), ears="flop", tail="short")),
    _cr("fan_star_owl", "นกฮูกหมู่ดาวจักรวาล", ["fantasy", "bird", "magic"], 1.05, "bird", dict(col=(48, 58, 112), acc=(244, 214, 104), beak="hook", wing_spread=True)),
    _cr("fan_runic_toad", "คางคกอักขระเวทมนตร์", ["fantasy", "magic", "cute"], 1.05, "reptile", dict(col=(96, 72, 142), acc=(142, 244, 214), kind="frog")),
    _cr("fan_ice_spirit", "ภูตน้ำแข็งลอยฟ้า", ["fantasy", "ice", "magic"], .85, "slime", dict(col=(142, 224, 252), acc=(236, 250, 255), kind="wisp")),
    _cr("fan_flame_imp", "อิมป์เปลวไฟตัวจ้อย", ["fantasy", "demon", "fire"], .95, "biped", dict(col=(206, 62, 48), acc=(246, 186, 62), kind="yaksha", wings="bat", horn="curved", eye_col=(255, 234, 92))),
    _cr("fan_water_elemental", "ภูตธาตุน้ำใส", ["fantasy", "magic", "water"], .95, "ghost", dict(col=(72, 168, 226), acc=(178, 238, 255), feat="wisp", eye_col=(236, 252, 255))),
    _cr("fan_air_djinn", "ภูตธาตุลมหมุน", ["fantasy", "magic", "air"], .95, "ghost", dict(col=(198, 224, 232), acc=(142, 214, 224), feat="aura", eye_col=(255, 255, 255))),
    _cr("fan_earth_spirit", "ภูตธาตุดินคริสตัล", ["fantasy", "magic", "earth"], 1.0, "biped", dict(col=(136, 108, 76), acc=(104, 196, 98), kind="golem", eye_col=(236, 212, 82))),
    _cr("fan_frost_giant", "ยักษ์น้ำแข็งแห่งแดนเหนือ", ["fantasy", "ice", "boss"], 1.05, "biped", dict(col=(128, 178, 214), acc=(214, 240, 252), kind="yeti", horn="curved", eye_col=(236, 250, 255))),
    _cr("fan_fairy_dragon", "มังกรแฟรี่ปีกผีเสื้อ", ["fantasy", "dragon", "cute"], 1.35, "dragon", dict(col=(198, 118, 218), acc=(142, 236, 218), wing="insect", glow_c=(236, 168, 248))),
    _cr("fan_shadow_wolf", "หมาป่าเงาตาฟ้า", ["fantasy", "wolf", "night"], 1.25, "quad", dict(col=(36, 38, 48), acc=(86, 198, 246), body=(.40, .20), ears="point", tail="fluffy")),
    _cr("fan_golden_beetle", "ด้วงทองคำสคารับ", ["fantasy", "egypt", "insect"], 1.2, "insect", dict(col=(224, 184, 62), acc=(92, 186, 178), kind="stag")),
    _cr("fan_crystal_butterfly", "ผีเสื้อผลึกแก้วเวทมนตร์", ["fantasy", "magic", "insect"], 1.3, "insect", dict(col=(136, 218, 248), acc=(236, 186, 246), kind="butterfly")),
    _cr("fan_iron_golem", "โกเล็มเหล็กกล้า", ["fantasy", "golem"], 1.05, "biped", dict(col=(142, 148, 158), acc=(224, 168, 62), kind="golem", eye_col=(246, 192, 62))),
    _cr("fan_sand_golem", "โกเล็มทรายทะเลทราย", ["fantasy", "golem", "desert"], 1.05, "biped", dict(col=(204, 174, 118), acc=(156, 118, 68), kind="golem", eye_col=(246, 142, 52))),
    _cr("fan_lava_hound", "สุนัขลาวาแมกมา", ["fantasy", "fire"], 1.25, "quad", dict(col=(72, 42, 38), acc=(246, 128, 42), body=(.38, .20), stripes=True, ears="point")),
    _cr("fan_forest_stag", "กวางขาวเทพารักษ์", ["fantasy", "forest", "myth"], 1.25, "quad", dict(col=(238, 242, 236), acc=(236, 206, 98), body=(.40, .22), legs_h=.42, horn="antler")),
    _cr("fan_winged_serpent", "พญางูมีปีกเคตซัลโคอัตล์", ["fantasy", "myth", "dragon"], 1.45, "dragon", dict(col=(62, 168, 118), acc=(236, 186, 62), wing="feather", glow_c=(142, 246, 168))),
    _cr("fan_crystal_turtle", "เต่ายักษ์แบกผลึกคริสตัล", ["fantasy", "magic"], 1.3, "quad", dict(col=(92, 134, 126), acc=(134, 218, 242), body=(.42, .24), legs_h=.16, shell=True)),
    _cr("fan_island_turtle", "เต่ายักษ์แบกเกาะป่าไม้", ["fantasy", "nature"], 1.35, "quad", dict(col=(118, 108, 86), acc=(78, 146, 74), body=(.46, .28), legs_h=.16, shell=True)),
    _cr("fan_dream_moth", "ผีเสื้อกลางคืนแห่งความฝัน", ["fantasy", "magic", "night"], 1.3, "insect", dict(col=(136, 98, 186), acc=(236, 206, 118), kind="butterfly")),
    _cr("fan_arcane_jelly", "แมงกะพรุนเวทมนตร์ลอยฟ้า", ["fantasy", "magic"], .95, "marine", dict(col=(156, 112, 236), acc=(224, 186, 255), shape="jelly", glow_lure=True)),
    _cr("fan_ember_fox", "จิ้งจอกเปลวไฟ", ["fantasy", "fire", "cute"], 1.2, "quad", dict(col=(226, 86, 42), acc=(252, 212, 78), body=(.34, .18), ears="point", tail="fluffy")),
    _cr("fan_frost_wolf", "หมาป่าเหมันต์ขนฟ้า", ["fantasy", "ice", "wolf"], 1.25, "quad", dict(col=(168, 212, 238), acc=(236, 248, 255), body=(.40, .20), ears="point", tail="fluffy")),
    _cr("fan_moss_bear", "หมีมอสส์แห่งป่าโบราณ", ["fantasy", "forest"], 1.3, "quad", dict(col=(96, 118, 76), acc=(142, 186, 96), body=(.46, .26), ears="round", tail="short")),
    _cr("fan_golden_ram", "แกะขนทองคำในตำนาน", ["fantasy", "myth"], 1.2, "quad", dict(col=(236, 198, 78), acc=(248, 228, 142), body=(.38, .22), horn="curved", tail="short")),
    _cr("fan_siren_sea", "ไซเรนพรายทะเล", ["fantasy", "sea", "myth"], .95, "ghost", dict(col=(68, 148, 162), acc=(158, 236, 224), feat="hair", eye_col=(142, 246, 236))),
    _cr("fan_scarecrow_alive", "หุ่นไล่กามีชีวิต", ["fantasy", "horror"], .9, "biped", dict(col=(168, 134, 82), acc=(118, 78, 48), kind="treant", eye_col=(246, 186, 52))),
    _cr("fan_gremlin_winged", "เกรมลินปีกค้างคาวซน", ["fantasy", "monster", "comic"], 1.2, "biped", dict(col=(96, 132, 92), acc=(68, 86, 62), kind="yaksha", wings="bat", eye_col=(246, 212, 62))),
    _cr("fan_dire_boar", "หมูป่าอสูรเขี้ยวยาว", ["fantasy", "forest", "monster"], 1.25, "quad", dict(col=(96, 68, 56), acc=(236, 226, 204), body=(.42, .24), horn="straight", mane=True)),
    _cr("fan_giant_snail_magic", "หอยทากยักษ์เปลือกรุ้ง", ["fantasy", "cute", "magic"], 1.2, "quad", dict(col=(178, 196, 168), acc=(168, 118, 214), body=(.38, .24), legs_h=.08, shell=True)),
    _cr("fan_celestial_koi", "ปลาคาร์ปสวรรค์แหวกว่ายฟ้า", ["fantasy", "magic", "fish"], 1.3, "marine", dict(col=(238, 186, 68), acc=(248, 232, 152), shape="fish", fin="betta")),
    _cr("fan_void_squid", "หมึกแห่งความว่างเปล่า", ["fantasy", "boss", "magic"], 1.2, "marine", dict(col=(44, 34, 68), acc=(196, 102, 248), shape="octopus", tentacles=8, glow_lure=True)),
    _cr("fan_giant_crab_rock", "ปูศิลายักษ์เฝ้าถ้ำ", ["fantasy", "sea", "boss"], 1.35, "marine", dict(col=(118, 122, 126), acc=(178, 146, 98), shape="crab")),
    _cr("fan_crystal_scorpion", "แมงป่องคริสตัลทะเลทราย", ["fantasy", "desert", "monster"], 1.3, "insect", dict(col=(118, 198, 232), acc=(212, 244, 255), kind="scorpion")),
    _cr("fan_amber_dragonfly", "แมลงปออำพันยักษ์", ["fantasy", "insect", "magic"], 1.3, "insect", dict(col=(224, 154, 48), acc=(248, 218, 124), kind="dragonfly")),
    _cr("fan_obsidian_gargoyle", "การ์กอยล์ออบซิเดียน", ["fantasy", "gothic", "villain"], 1.3, "biped", dict(col=(36, 36, 44), acc=(196, 54, 62), kind="golem", wings="bat", horn="curved", eye_col=(246, 62, 62), glow_c=(214, 52, 58))),
    _cr("fan_sun_lion_bird", "นกสุริยะปีกทองคำ", ["fantasy", "bird", "sun"], 1.25, "bird", dict(col=(244, 192, 56), acc=(248, 134, 48), beak="hook", crest="plume", wing_spread=True)),
    _cr("fan_emerald_hydra", "มังกรพายุสองหัว", ["fantasy", "dragon", "boss"], 1.5, "dragon", dict(col=(48, 142, 158), acc=(168, 238, 242), heads=2, wing="bat", glow_c=(142, 244, 248))),
    _cr("fan_lantern_wisp", "ภูตตะเกียงทองนำทาง", ["fantasy", "cute", "magic"], .85, "slime", dict(col=(246, 198, 72), acc=(255, 244, 186), kind="wisp")),

    # ==================== 4. SCI-FI ROBOTS, MECHS & ALIENS (75) ====================
    _cr("sf_battle_mech_blue", "หุ่นรบหนักสีน้ำเงิน", ["scifi", "mecha", "robot"], 1.05, "mech", dict(col=(62, 108, 176), acc=(186, 196, 212), kind="biped", glow_c=(92, 236, 252))),
    _cr("sf_battle_mech_red", "หุ่นรบแม่ทัพสีแดง", ["scifi", "mecha", "robot"], 1.05, "mech", dict(col=(186, 48, 52), acc=(236, 196, 72), kind="biped", glow_c=(248, 224, 86))),
    _cr("sf_battle_mech_camo", "หุ่นรบป่าไม้ลายพราง", ["scifi", "mecha", "army"], 1.05, "mech", dict(col=(84, 106, 74), acc=(134, 128, 96), kind="biped", glow_c=(236, 154, 52))),
    _cr("sf_spider_tank", "รถถังแมงมุมสี่ขา", ["scifi", "mecha", "tank"], 1.35, "mech", dict(col=(86, 94, 104), acc=(206, 86, 52), kind="spider_tank", glow_c=(246, 72, 62))),
    _cr("sf_spider_medic", "หุ่นแมงมุมกู้ชีพสีขาว", ["scifi", "mecha", "medical"], 1.35, "mech", dict(col=(236, 240, 244), acc=(206, 52, 56), kind="spider_tank", glow_c=(72, 236, 178))),
    _cr("sf_hover_drone_sec", "โดรนรักษาความปลอดภัยตาแดง", ["scifi", "drone", "cyberpunk"], 1.0, "mech", dict(col=(56, 60, 70), acc=(118, 126, 138), kind="drone", glow_c=(246, 62, 62))),
    _cr("sf_hover_drone_helper", "โดรนผู้ช่วยสีขาวฟ้า", ["scifi", "drone", "cute"], 1.0, "mech", dict(col=(236, 242, 248), acc=(72, 176, 236), kind="drone", glow_c=(92, 236, 252))),
    _cr("sf_hover_drone_gold", "โดรนสำรวจทองคำ", ["scifi", "drone", "space"], 1.0, "mech", dict(col=(214, 178, 76), acc=(92, 98, 108), kind="drone", glow_c=(248, 232, 124))),
    _cr("sf_sentry_turret", "ป้อมปืนอัตโนมัติสามขา", ["scifi", "robot", "defense"], 1.15, "mech", dict(col=(96, 104, 114), acc=(196, 154, 62), kind="turret", glow_c=(246, 82, 62))),
    _cr("sf_laser_turret", "ป้อมเลเซอร์ป้องกันฐาน", ["scifi", "robot", "defense"], 1.15, "mech", dict(col=(224, 230, 236), acc=(62, 134, 214), kind="turret", glow_c=(72, 236, 252))),
    _cr("sf_cyber_hound", "หุ่นยนต์สุนัขลาดตระเวน", ["scifi", "robot", "dog"], 1.25, "mech", dict(col=(226, 186, 58), acc=(52, 56, 64), kind="robodog", glow_c=(72, 236, 248))),
    _cr("sf_cyber_wolf_dark", "หุ่นหมาป่าไซเบอร์สีดำ", ["scifi", "robot", "cyberpunk"], 1.25, "mech", dict(col=(44, 46, 56), acc=(168, 52, 214), kind="robodog", glow_c=(244, 82, 186))),
    _cr("sf_mars_rover", "รถสำรวจดาวอังคารหกล้อ", ["scifi", "space", "robot"], 1.25, "mech", dict(col=(232, 234, 238), acc=(214, 146, 58), kind="rover", glow_c=(82, 224, 246))),
    _cr("sf_delivery_bot", "หุ่นส่งอาหารล้อยางในเมือง", ["scifi", "modern", "robot"], 1.2, "mech", dict(col=(62, 176, 112), acc=(244, 246, 244), kind="rover", glow_c=(142, 248, 186))),
    _cr("sf_retro_tin_bot", "หุ่นกระป๋องเรโทรยุค 50", ["scifi", "retro", "robot"], .85, "mech", dict(col=(156, 168, 178), acc=(206, 62, 56), kind="retro", glow_c=(246, 212, 72))),
    _cr("sf_retro_toy_blue", "หุ่นของเล่นไขลานสีฟ้า", ["scifi", "retro", "cute"], .85, "mech", dict(col=(82, 152, 214), acc=(236, 194, 62), kind="retro", glow_c=(255, 236, 112))),
    _cr("sf_clockwork_bot", "หุ่นกลไกเฟืองทองเหลือง", ["scifi", "steampunk", "robot"], .85, "mech", dict(col=(186, 146, 72), acc=(118, 82, 48), kind="retro", glow_c=(248, 206, 98))),
    _cr("sf_steampunk_spider", "แมงมุมจักรกลสตีมพังก์", ["scifi", "steampunk", "robot"], 1.3, "mech", dict(col=(176, 134, 68), acc=(96, 68, 46), kind="spider_tank", glow_c=(248, 186, 72))),
    _cr("sf_brass_owl", "นกฮูกจักรกลทองเหลือง", ["scifi", "steampunk", "bird"], 1.05, "bird", dict(col=(192, 152, 74), acc=(124, 92, 48), beak="hook", wing_spread=True)),
    _cr("sf_industrial_loader", "หุ่นยกตู้คอนเทนเนอร์สีเหลือง", ["scifi", "mecha", "worker"], 1.05, "mech", dict(col=(234, 186, 52), acc=(54, 56, 62), kind="biped", glow_c=(248, 224, 112))),
    _cr("sf_hazard_mech", "หุ่นกู้ภัยนิวเคลียร์สีส้ม", ["scifi", "mecha", "rescue"], 1.05, "mech", dict(col=(228, 112, 46), acc=(236, 238, 240), kind="biped", glow_c=(92, 246, 168))),
    _cr("sf_stealth_mech", "หุ่นล่องหนสีดำนีออน", ["scifi", "mecha", "cyberpunk"], 1.05, "mech", dict(col=(36, 38, 46), acc=(64, 72, 86), kind="biped", glow_c=(178, 82, 248))),
    _cr("sf_grey_alien", "เอเลี่ยนสีเทาตาโต", ["scifi", "alien"], .8, "alien", dict(col=(168, 178, 174), acc=(118, 128, 124), kind="grey", glow_c=(24, 26, 32))),
    _cr("sf_green_martian", "มนุษย์ดาวอังคารสีเขียวสามตา", ["scifi", "alien", "comic"], .8, "alien", dict(col=(104, 188, 108), acc=(68, 138, 72), kind="three_eye", glow_c=(246, 224, 72))),
    _cr("sf_blue_celestial", "เอเลี่ยนสีฟ้าเรืองแสง", ["scifi", "alien", "space"], .8, "alien", dict(col=(96, 174, 232), acc=(178, 232, 255), kind="three_eye", glow_c=(224, 252, 255))),
    _cr("sf_brain_pod", "สมองต่างดาวลอยหนวด", ["scifi", "alien", "horror"], .95, "alien", dict(col=(224, 146, 168), acc=(186, 98, 128), kind="brain", glow_c=(112, 246, 186))),
    _cr("sf_cyber_brain", "สมองจักรกล AI ลอยตัว", ["scifi", "ai", "cyberpunk"], .95, "alien", dict(col=(82, 134, 186), acc=(158, 224, 248), kind="brain", glow_c=(72, 242, 255))),
    _cr("sf_hive_queen", "ราชินีแมลงต่างดาว", ["scifi", "alien", "boss"], 1.15, "alien", dict(col=(84, 56, 98), acc=(142, 236, 118), kind="insectoid", glow_c=(158, 255, 118))),
    _cr("sf_insectoid_drone", "แมลงต่างดาวลาดตระเวน", ["scifi", "alien"], 1.15, "alien", dict(col=(68, 118, 86), acc=(178, 236, 134), kind="insectoid", glow_c=(246, 212, 72))),
    _cr("sf_dune_sandworm", "หนอนทรายยักษ์ดาวทะเลทราย", ["scifi", "alien", "desert"], 1.4, "alien", dict(col=(178, 142, 98), acc=(242, 234, 212), kind="sandworm")),
    _cr("sf_void_worm", "หนอนอวกาศแห่งหลุมดำ", ["scifi", "alien", "space"], 1.4, "alien", dict(col=(52, 42, 76), acc=(186, 112, 248), kind="sandworm")),
    _cr("sf_sentinel_orb", "ลูกบอลพลังงานเซนติเนล", ["scifi", "robot", "space"], .95, "alien", dict(col=(78, 88, 104), acc=(92, 228, 248), kind="orb", glow_c=(92, 236, 252))),
    _cr("sf_solar_sentinel", "ลูกแก้วสุริยะโบราณ", ["scifi", "space", "magic"], .95, "alien", dict(col=(214, 168, 62), acc=(252, 224, 112), kind="orb", glow_c=(255, 212, 72))),
    _cr("sf_dark_core_ai", "แกนกลาง AI คลั่งสีแดง", ["scifi", "ai", "villain"], .95, "alien", dict(col=(42, 42, 48), acc=(236, 58, 62), kind="orb", glow_c=(248, 52, 58))),
    _cr("sf_space_whale", "วาฬอวกาศไซเบอร์เนติกส์", ["scifi", "space", "marine"], 1.6, "marine", dict(col=(52, 74, 128), acc=(112, 236, 246), shape="whale")),
    _cr("sf_plasma_jelly", "แมงกะพรุนพลาสมาในเนบิวลา", ["scifi", "alien", "space"], .95, "marine", dict(col=(78, 198, 246), acc=(186, 246, 255), shape="jelly", glow_lure=True)),
    _cr("sf_star_squid", "หมึกอวกาศต่างดาว", ["scifi", "alien", "space"], 1.2, "marine", dict(col=(118, 62, 168), acc=(96, 242, 218), shape="octopus", tentacles=8, glow_lure=True)),
    _cr("sf_mech_dragon", "มังกรจักรกลเหล็กไหล", ["scifi", "mecha", "dragon"], 1.45, "dragon", dict(col=(128, 138, 152), acc=(72, 214, 246), wing="bat", glow_c=(72, 232, 252))),
    _cr("sf_cyber_phoenix", "ฟีนิกซ์โฮโลแกรมไซเบอร์", ["scifi", "cyberpunk", "bird"], 1.3, "bird", dict(col=(62, 206, 242), acc=(244, 88, 196), beak="hook", crest="plume", wing_spread=True)),
    _cr("sf_nanobot_swarm", "ฝูงนาโนบอตเรืองแสง", ["scifi", "tech"], .95, "alien", dict(col=(68, 78, 92), acc=(96, 244, 178), kind="orb", glow_c=(96, 244, 178))),
    _cr("sf_silicon_golem", "สิ่งมีชีวิตซิลิคอนคริสตัล", ["scifi", "alien"], 1.05, "biped", dict(col=(168, 118, 218), acc=(236, 178, 255), kind="crystal", eye_col=(244, 212, 255), glow_c=(212, 128, 248))),
    _cr("sf_cyber_shark", "ฉลามไซเบอร์หุ้มเกราะ", ["scifi", "sea", "robot"], 1.55, "marine", dict(col=(96, 108, 122), acc=(72, 224, 246), shape="shark")),
    _cr("sf_holo_cat", "แมวโฮโลแกรมสีฟ้า", ["scifi", "cyberpunk", "cute"], 1.15, "quad", dict(col=(92, 214, 246), acc=(196, 246, 255), body=(.32, .16), ears="point", tail="curve")),
    _cr("sf_holo_fox", "จิ้งจอกโฮโลแกรมสีชมพู", ["scifi", "cyberpunk", "cute"], 1.2, "quad", dict(col=(242, 118, 198), acc=(255, 206, 238), body=(.34, .18), ears="point", tail="fluffy")),
    _cr("sf_bio_raptor", "แรปเตอร์ดัดแปลงพันธุกรรม", ["scifi", "dinosaur", "monster"], 1.35, "reptile", dict(col=(68, 124, 96), acc=(236, 178, 62), kind="lizard")),
    _cr("sf_armored_beetle_bot", "หุ่นด้วงเกราะสอดแนม", ["scifi", "robot", "insect"], 1.2, "insect", dict(col=(78, 92, 112), acc=(92, 224, 246), kind="stag")),
    _cr("sf_cyber_scorpion", "แมงป่องจักรกลเลเซอร์", ["scifi", "robot", "weapon"], 1.3, "insect", dict(col=(62, 66, 76), acc=(246, 72, 62), kind="scorpion")),
    _cr("sf_cyber_mantis", "ตั๊กแตนจักรกลใบมีด", ["scifi", "robot", "cyberpunk"], 1.2, "insect", dict(col=(156, 168, 178), acc=(72, 236, 168), kind="mantis")),
    _cr("sf_quantum_phantom", "ภูตควอนตัมทะลุมิติ", ["scifi", "ghost", "space"], .95, "ghost", dict(col=(78, 112, 214), acc=(142, 236, 255), feat="wisp", eye_col=(214, 252, 255))),
    _cr("sf_void_moth", "ผีเสื้ออวกาศปีกเนบิวลา", ["scifi", "alien", "space"], 1.3, "insect", dict(col=(78, 52, 136), acc=(118, 224, 248), kind="butterfly")),
    _cr("sf_nebula_serpent", "งูเนบิวลาแห่งทางช้างเผือก", ["scifi", "alien", "space"], 1.5, "dragon", dict(col=(96, 62, 168), acc=(244, 126, 218), orient="eastern", glow_c=(236, 134, 248))),
    _cr("sf_solar_ray", "กระเบนใบเรือสุริยะ", ["scifi", "space", "alien"], 1.45, "marine", dict(col=(224, 178, 68), acc=(252, 232, 146), shape="ray")),
    _cr("sf_cryo_crab", "ปูหิมะดาวน้ำแข็ง", ["scifi", "alien", "ice"], 1.3, "marine", dict(col=(136, 206, 238), acc=(224, 246, 255), shape="crab")),
    _cr("sf_toxic_slime_alien", "สไลม์ชีวภาพกัมมันตรังสี", ["scifi", "alien", "lab"], 1.1, "slime", dict(col=(134, 236, 72), acc=(212, 255, 142), kind="slime")),
    _cr("sf_plasma_slime", "สไลม์พลาสมาพลังงานสูง", ["scifi", "alien", "space"], 1.1, "slime", dict(col=(236, 86, 198), acc=(255, 192, 242), kind="slime")),
    _cr("sf_alien_mushroom", "เห็ดต่างดาวปล่อยสปอร์", ["scifi", "alien", "forest"], .95, "slime", dict(col=(156, 72, 214), acc=(112, 246, 214), kind="mushroom")),
    _cr("sf_robo_penguin", "เพนกวินจักรกลน่ารัก", ["scifi", "robot", "cute"], .85, "bird", dict(col=(148, 162, 178), acc=(72, 214, 246), body_y=-.40, neck_h=.22, legs_h=.16)),
    _cr("sf_robo_horse", "ม้าจักรกลเหล็กกล้า", ["scifi", "robot"], 1.3, "quad", dict(col=(162, 170, 178), acc=(72, 206, 246), body=(.44, .22), neck=(.28, -.68), mane=True)),
    _cr("sf_robo_elephant", "ช้างจักรกลขนส่งหนัก", ["scifi", "robot", "thai"], 1.35, "quad", dict(col=(142, 152, 162), acc=(236, 178, 56), body=(.46, .28), head_r=.18, ears="big", trunk=True)),
    _cr("sf_cyber_turtle", "เต่าไซเบอร์กระดองโซลาร์", ["scifi", "robot", "sea"], 1.3, "marine", dict(col=(88, 102, 118), acc=(62, 152, 224), shape="turtle")),
    _cr("sf_orbital_probe", "ดาวเทียมสำรวจอัตโนมัติ", ["scifi", "space", "drone"], 1.0, "mech", dict(col=(196, 204, 212), acc=(62, 128, 206), kind="drone", glow_c=(246, 206, 68))),
    _cr("sf_cleanup_rover", "หุ่นเก็บขยะอวกาศ", ["scifi", "robot", "cute"], 1.2, "mech", dict(col=(228, 168, 56), acc=(96, 102, 112), kind="rover", glow_c=(112, 236, 168))),
    _cr("sf_cyber_spider_mini", "แมงมุมสอดแนมจิ๋ว", ["scifi", "robot", "cyberpunk"], 1.25, "insect", dict(col=(52, 56, 66), acc=(72, 236, 246), kind="spider")),
    _cr("sf_laser_drone_pink", "โดรนแสงเลเซอร์คอนเสิร์ต", ["scifi", "cyberpunk", "music"], 1.0, "mech", dict(col=(52, 46, 68), acc=(244, 88, 198), kind="drone", glow_c=(246, 102, 212))),
    _cr("sf_heavy_turret_green", "ป้อมปืนพลาสมาสีเขียว", ["scifi", "robot", "defense"], 1.15, "mech", dict(col=(78, 96, 76), acc=(142, 236, 98), kind="turret", glow_c=(142, 248, 102))),
    _cr("sf_cyber_frog", "กบไซเบอร์กระโดดไกล", ["scifi", "robot", "cute"], 1.0, "reptile", dict(col=(136, 152, 162), acc=(72, 236, 186), kind="frog")),
    _cr("sf_alien_stag", "กวางต่างดาวเขาส่องแสง", ["scifi", "alien", "forest"], 1.25, "quad", dict(col=(76, 128, 168), acc=(142, 246, 224), body=(.40, .22), legs_h=.42, horn="antler")),
    _cr("sf_plasma_bird", "นกพลังงานพลาสมา", ["scifi", "alien", "bird"], 1.2, "bird", dict(col=(156, 86, 226), acc=(92, 236, 252), beak="hook", wing_spread=True)),
    _cr("sf_cryo_mech", "หุ่นรบขั้วโลกสีขาวฟ้า", ["scifi", "mecha", "ice"], 1.05, "mech", dict(col=(224, 236, 246), acc=(82, 168, 226), kind="biped", glow_c=(142, 236, 255))),
    _cr("sf_lava_mech", "หุ่นสำรวจภูเขาไฟทนความร้อน", ["scifi", "mecha", "fire"], 1.05, "mech", dict(col=(72, 64, 66), acc=(238, 118, 46), kind="biped", glow_c=(252, 186, 62))),
    _cr("sf_cyber_octopus", "หมึกจักรกลแปดแขนกล", ["scifi", "robot", "sea"], 1.2, "marine", dict(col=(118, 126, 138), acc=(72, 224, 246), shape="octopus", tentacles=8, glow_lure=True)),
    _cr("sf_alien_camel", "สัตว์พาหนะดาวทะเลทราย", ["scifi", "alien", "desert"], 1.3, "quad", dict(col=(178, 126, 92), acc=(118, 212, 186), body=(.44, .24), neck=(.28, -.76), legs_h=.44, hump=True, horn="straight")),
    _cr("sf_alien_fish_glow", "ปลาเรืองแสงทะเลดาวอื่น", ["scifi", "alien", "sea"], 1.2, "marine", dict(col=(82, 136, 224), acc=(244, 118, 206), shape="fish", fin="betta", glow_lure=True)),
    _cr("sf_mini_butler_bot", "หุ่นพ่อบ้านจิ๋วสีครีม", ["scifi", "robot", "cute"], .85, "mech", dict(col=(234, 226, 206), acc=(78, 92, 118), kind="retro", glow_c=(92, 236, 212))),
    _cr("sf_bio_hydra", "อสูรชีวภาพสามหัวทดลอง", ["scifi", "alien", "boss"], 1.5, "dragon", dict(col=(78, 134, 108), acc=(224, 92, 168), heads=3, wing="insect", glow_c=(236, 108, 186))),
]

assert len(CREATURES_300) == 300, f"Expected 300 creatures, got {len(CREATURES_300)}"

_DISPATCH = {
    "ghost": _draw_ghost,
    "quad": _draw_quadruped,
    "bird": _draw_bird,
    "marine": _draw_marine,
    "reptile": _draw_reptile,
    "insect": _draw_insect,
    "dragon": _draw_dragon,
    "biped": _draw_biped_monster,
    "slime": _draw_slime_sprite,
    "mech": _draw_mech,
    "alien": _draw_alien,
}


def install(REG):
    for cid, th, tags, aspect, fn_name, kw in CREATURES_300:
        fn = _DISPATCH[fn_name]
        def _make_drawer(_fn=fn, _kw=kw):
            def draw(c, x, y, h, t=0.0, k=(1, 1, 1), flip=False, **_):
                asset_frame(c, x, y, h, flip)
                P = Pen(c, k, ol=.014)
                _fn(c, P, t, **_kw)
                c.restore()
            return draw
        REG.add(cid, th, tags, _make_drawer(), aspect=aspect)
