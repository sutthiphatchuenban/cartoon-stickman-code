# -*- coding: utf-8 -*-
"""Modern Thai everyday props: vehicles, shop fittings, home appliances, office and ritual objects.

Installed by props.py. Every painter works in unit space (bottom-centre at 0,0; top at y=-1).
"""
import math, random
from .core import *

WOOD = (130, 88, 56); WOOD_D = (92, 62, 40); METAL = (150, 154, 160); DARK = (44, 46, 52)
GLASS = (150, 186, 204); RUBBER = (34, 35, 40); CREAM = (232, 226, 206); CHROME = (196, 200, 204)


def _wheel(P, x, y, r, hub=METAL):
    P.circ(x, y, r, RUBBER)
    P.circ(x, y, r * .58, hub)
    P.circ(x, y, r * .24, (78, 82, 88))
    for j in range(5):
        a = j * TAU / 5
        P.line([(x + math.cos(a) * r * .26, y + math.sin(a) * r * .26),
                (x + math.cos(a) * r * .52, y + math.sin(a) * r * .52)], (112, 116, 122), r * .07)


def _glass(P, pts, col=GLASS, night=False):
    P.poly(pts, mix(col, (40, 60, 80), .45) if night else col)
    x0 = min(p[0] for p in pts); x1 = max(p[0] for p in pts)
    y0 = min(p[1] for p in pts); y1 = max(p[1] for p in pts)
    P.line([(x0 + (x1 - x0) * .2, y1 - (y1 - y0) * .15), (x0 + (x1 - x0) * .45, y0 + (y1 - y0) * .15)],
           (232, 242, 246), (y1 - y0) * .07, .55)


def _goods_row(P, x0, x1, y, h, seed, palette=None):
    r = random.Random(seed)
    palette = palette or [(196, 72, 60), (232, 180, 72), (74, 134, 176), (98, 160, 96), (230, 226, 210), (214, 120, 150)]
    x = x0
    while x < x1 - .02:
        w = r.uniform(.035, .075); hh = h * r.uniform(.55, 1.0); col = r.choice(palette)
        kind = r.random()
        if kind < .45:
            P.rect(x, y - hh, w, hh, col, r=.006)
            P.rect(x, y - hh * .62, w, hh * .22, mix(col, (255, 255, 255), .55), False)
        elif kind < .75:
            P.rect(x + w * .18, y - hh, w * .64, hh * .2, mix(col, DARK, .3), r=.004)
            P.rect(x, y - hh * .82, w, hh * .82, col, r=w * .3)
        else:
            P.ell(x + w / 2, y - hh * .4, w / 2, hh * .4, col)
        x += w + .006


def install(prop):
    # ------------------------------------------------------------ vehicles
    @prop("car_sedan", "รถเก๋ง", ["transport", "city", "modern", "car"], 2.5)
    def _(c, P, t, k, col=(184, 58, 52), lights=False, **_):
        P.curve([(-1.18, -.2), (-1.16, -.42), (-.82, -.5), (-.5, -.52), (-.3, -.8), (.36, -.82), (.66, -.54),
                 (1.1, -.48), (1.2, -.32), (1.18, -.18)], col, shade=.6)
        P.rect(-1.2, -.26, 2.4, .1, mix(col, DARK, .45), r=.04)
        _glass(P, [(-.24, -.53), (-.1, -.76), (.08, -.76), (.08, -.53)], night=lights)
        _glass(P, [(.14, -.53), (.14, -.76), (.33, -.76), (.54, -.53)], night=lights)
        P.line([(.11, -.53), (.11, -.78)], mix(col, DARK, .4), .025)
        P.line([(-.2, -.45), (-.08, -.45)], CHROME, .02); P.line([(.2, -.45), (.32, -.45)], CHROME, .02)
        P.line([(-1.0, -.36), (1.04, -.34)], mix(col, (255, 230, 210), .25), .012, .7)
        P.rect(1.1, -.42, .09, .07, (255, 236, 170) if lights else (232, 226, 200), r=.02)
        P.rect(-1.19, -.42, .07, .07, (210, 50, 44), r=.02)
        if lights:
            glow(c, 1.3, -.38, .7, (255, 230, 160), .35); glow(c, -1.2, -.38, .25, (255, 60, 50), .4)
        _wheel(P, -.66, -.17, .19); _wheel(P, .72, -.17, .19)
        P.rect(-.9, -.6, .18, .02, mix(col, DARK, .5), False)

    @prop("taxi_car", "รถแท็กซี่ (หลังคาป้ายไฟ)", ["transport", "city", "modern", "car", "thai"], 2.5)
    def _(c, P, t, k, col=(222, 92, 140), lights=False, **_):
        P.curve([(-1.18, -.2), (-1.16, -.42), (-.82, -.5), (-.5, -.52), (-.3, -.8), (.36, -.82), (.66, -.54),
                 (1.1, -.48), (1.2, -.32), (1.18, -.18)], col, shade=.6)
        P.rect(-1.2, -.26, 2.4, .1, mix(col, DARK, .45), r=.04)
        _glass(P, [(-.24, -.53), (-.1, -.76), (.08, -.76), (.08, -.53)], night=lights)
        _glass(P, [(.14, -.53), (.14, -.76), (.33, -.76), (.54, -.53)], night=lights)
        P.line([(.11, -.53), (.11, -.78)], mix(col, DARK, .4), .025)
        P.rect(-.08, -.9, .34, .09, (250, 238, 200) if lights else (236, 226, 196), r=.02)
        P.rect(-.03, -.88, .24, .05, (60, 60, 64), False)
        if lights:
            glow(c, .09, -.86, .35, (255, 240, 180), .4); glow(c, 1.3, -.38, .7, (255, 230, 160), .35)
        P.line([(-.92, -.36), (1.0, -.34)], (240, 240, 236), .02)
        P.rect(1.1, -.42, .09, .07, (238, 232, 206), r=.02); P.rect(-1.19, -.42, .07, .07, (210, 50, 44), r=.02)
        _wheel(P, -.66, -.17, .19); _wheel(P, .72, -.17, .19)

    @prop("van_passenger", "รถตู้โดยสาร", ["transport", "city", "modern", "car", "thai"], 2.3)
    def _(c, P, t, k, col=(226, 228, 226), lights=False, **_):
        P.curve([(-1.12, -.2), (-1.12, -.92), (-1.0, -.98), (.5, -.98), (.78, -.66), (1.08, -.52), (1.12, -.2)], col, shade=.6)
        P.rect(-1.14, -.27, 2.28, .1, (96, 100, 108), r=.04)
        for i, x in enumerate((-1.0, -.66, -.32, .02)):
            _glass(P, [(x, -.62), (x, -.9), (x + .3, -.9), (x + .3, -.62)], night=lights)
        _glass(P, [(.38, -.62), (.38, -.9), (.5, -.9), (.73, -.62)], night=lights)
        P.line([(-1.08, -.5), (1.06, -.5)], (64, 110, 160), .035)
        P.line([(-1.08, -.46), (1.06, -.46)], (210, 70, 60), .012)
        P.line([(.36, -.6), (.36, -.24)], (170, 172, 172), .01)
        P.rect(1.04, -.44, .08, .07, (255, 236, 170) if lights else (232, 226, 200), r=.02)
        if lights: glow(c, 1.25, -.4, .7, (255, 230, 160), .35)
        _wheel(P, -.68, -.17, .18); _wheel(P, .72, -.17, .18)

    @prop("city_bus", "รถเมล์ประจำทาง", ["transport", "city", "thai", "bus"], 3.0)
    def _(c, P, t, k, col=(210, 70, 56), lights=False, number="8", **_):
        P.rect(-1.5, -.96, 3.0, .78, col, shade=.6, r=.07)
        P.rect(-1.5, -.42, 3.0, .2, CREAM, False)
        P.line([(-1.5, -.42), (1.5, -.42)], mix(col, DARK, .4), .012)
        for i in range(7):
            x = -1.38 + i * .36
            _glass(P, [(x, -.58), (x, -.86), (x + .3, -.86), (x + .3, -.58)], night=lights)
            if lights:
                P.rect(x + .02, -.84, .26, .24, (255, 226, 150), False, a=.35)
        P.rect(1.18, -.86, .22, .64, mix(GLASS, DARK, .2), r=.02)
        P.line([(1.29, -.86), (1.29, -.24)], DARK, .012)
        _glass(P, [(1.42, -.6), (1.42, -.9), (1.5, -.88), (1.5, -.6)], night=lights)
        P.rect(-1.38, -.95, .5, .08, (30, 30, 34), False, r=.01)
        P.rect(-1.36, -.94, .12, .06, (250, 180, 70), False)
        P.rect(-1.5, -.24, 3.0, .06, (70, 72, 78), False)
        P.rect(1.44, -.36, .06, .08, (255, 236, 170) if lights else (240, 232, 206), r=.02)
        if lights: glow(c, 1.6, -.32, .7, (255, 230, 160), .35)
        _wheel(P, -.95, -.17, .19); _wheel(P, .9, -.17, .19)

    @prop("songthaew", "รถสองแถว", ["transport", "thai", "village", "city"], 2.3)
    def _(c, P, t, k, col=(214, 64, 58), **_):
        P.rect(-1.1, -.42, 1.4, .2, col, shade=.5, r=.03)
        for x in (-1.06, -.62, -.18, .26):
            P.line([(x, -.42), (x, -.9)], mix(col, DARK, .35), .03)
        P.poly([(-1.14, -.9), (.34, -.9), (.3, -.98), (-1.1, -.98)], mix(col, (255, 255, 255), .15))
        P.rect(-1.0, -.6, 1.24, .05, (88, 64, 48), False)
        for x in (-.9, -.5, -.1):
            P.line([(x, -.86), (x, -.78)], METAL, .01); P.circ(x, -.76, .02, None, (90, 90, 96))
        P.curve([(.3, -.22), (.3, -.82), (.62, -.82), (.82, -.56), (1.1, -.5), (1.12, -.22)], col, shade=.6)
        _glass(P, [(.36, -.56), (.36, -.76), (.58, -.76), (.74, -.56)])
        P.rect(1.04, -.44, .08, .07, (240, 232, 206), r=.02)
        P.rect(-1.12, -.27, 2.26, .07, (80, 82, 88), r=.03)
        _wheel(P, -.7, -.17, .18); _wheel(P, .74, -.17, .18)

    @prop("longtail_boat", "เรือหางยาว", ["transport", "thai", "river", "boat", "water"], 3.2)
    def _(c, P, t, k, col=(122, 84, 56), bob=True, **_):
        # y=0 is the waterline; the canopy and the garlanded prow carry the silhouette.
        b = math.sin(t * 1.4) * .012 if bob else 0
        c.save(); c.translate(0, b)
        for x in (-.7, .3):
            P.line([(x, -.3), (x, -.86)], WOOD_D, .022); P.line([(x + .5, -.3), (x + .5, -.86)], WOOD_D, .022)
        P.curve([(-.82, -.84), (-.2, -.92), (.92, -.86), (.9, -.8), (-.2, -.84), (-.82, -.78)], (60, 110, 150), shade=.5)
        P.curve([(-1.32, -.42), (-1.0, -.12), (.6, -.06), (1.3, -.22), (1.58, -.98), (1.44, -.5), (1.1, -.36), (-.9, -.34)], col, shade=.6)
        P.line([(-1.24, -.38), (1.32, -.34)], (220, 196, 110), .022)
        P.line([(-1.08, -.24), (1.2, -.2)], (60, 120, 150), .02)
        for j, cl in enumerate(((236, 82, 98), (246, 210, 80), (98, 170, 214), (240, 240, 236))):
            P.line([(1.5 - j * .03, -.9 + j * .05), (1.42 - j * .05, -.62 + j * .06)], cl, .03)
        for x in (-.5, 0, .5):
            P.rect(x - .2, -.36, .4, .04, (154, 112, 76), False)
        P.rect(-1.34, -.6, .26, .2, (60, 62, 66), r=.03)
        P.rect(-1.3, -.66, .14, .07, (90, 92, 98), r=.02)
        P.line([(-1.22, -.48), (-1.58, -.02)], (120, 124, 128), .024)
        P.line([(-1.24, -.56), (-1.0, -.74)], (110, 110, 116), .016)
        c.save(); c.translate(-1.58, -.02); c.rotate(t * 30)
        for j in range(2):
            c.rotate(math.pi * j); P.ell(0, -.05, .016, .05, (100, 104, 108), False)
        c.restore()
        c.restore()
        for j in range(3):
            u = (t * .4 + j / 3) % 1
            P.ell(-1.2 + u * .1, .02, .25 + u * .4, .02, None, (230, 240, 240), a=.5 * (1 - u))

    @prop("wheelchair", "รถเข็นผู้ป่วย (วีลแชร์)", ["hospital", "modern", "elder"], .95)
    def _(c, P, t, k, **_):
        P.circ(-.08, -.34, .33, None, (60, 62, 68)); P.circ(-.08, -.34, .3, None, CHROME)
        for j in range(8):
            a = j * TAU / 8
            P.line([(-.08, -.34), (-.08 + math.cos(a) * .3, -.34 + math.sin(a) * .3)], (180, 184, 188), .006)
        P.line([(-.3, -.92), (-.28, -.42), (.28, -.42), (.36, -.12)], METAL, .03)
        P.rect(-.28, -.48, .58, .08, (60, 86, 120), r=.02)
        P.poly([(-.3, -.9), (-.24, -.9), (-.2, -.48), (-.28, -.48)], (60, 86, 120))
        P.line([(-.32, -.92), (-.42, -.92)], RUBBER, .03)
        P.line([(.3, -.42), (.38, -.22), (.42, -.2)], METAL, .02)
        P.circ(.36, -.06, .06, RUBBER); P.circ(-.08, -.34, .04, DARK)

    @prop("motorbike_helmet", "หมวกกันน็อก", ["transport", "city", "modern"], 1.15)
    def _(c, P, t, k, col=(56, 112, 176), **_):
        c.save(); c.translate(0, -.5); c.scale(.5, .5)
        c.arc(0, 0, .96, math.pi * .96, math.pi * 2.08); c.line_to(.9, .9); c.line_to(-.7, .9); c.close_path()
        P._finish(col, True, 1, .7)
        c.restore()
        P.poly([(.06, -.66), (.5, -.62), (.52, -.3), (.14, -.32)], (40, 44, 52))
        P.line([(.12, -.6), (.24, -.4)], (180, 200, 220), .03, .6)
        P.line([(-.4, -.58), (-.16, -.9)], mix(col, (255, 255, 255), .5), .035, .7)
        P.line([(-.46, -.3), (.46, -.26)], mix(col, DARK, .35), .03)
        P.rect(-.48, -.08, .96, .05, RUBBER, False, r=.02)
        P.line([(-.1, -.06), (0, .0), (.2, -.04)], RUBBER, .02)

    # ------------------------------------------------------------ home appliances
    @prop("fridge", "ตู้เย็น", ["house", "kitchen", "modern"], .5)
    def _(c, P, t, k, col=(214, 220, 218), magnets=True, **_):
        P.rect(-.25, -1.0, .5, .98, col, shade=.6, r=.04)
        P.line([(-.25, -.66), (.25, -.66)], mix(col, DARK, .35), .012)
        P.line([(.19, -.94), (.19, -.74)], CHROME, .025); P.line([(.19, -.6), (.19, -.36)], CHROME, .025)
        P.rect(-.22, -.06, .44, .05, (90, 92, 96), False)
        if magnets:
            P.rect(-.14, -.6, .12, .14, (250, 246, 230)); P.circ(-.08, -.6, .015, (214, 64, 58))
            P.circ(.02, -.86, .025, (240, 190, 60)); P.rect(-.16, -.4, .1, .07, (120, 180, 214))

    @prop("drink_fridge", "ตู้แช่เครื่องดื่มประตูกระจก", ["shop", "store", "modern", "light"], .62)
    def _(c, P, t, k, lit_=True, **_):
        P.rect(-.31, -1.0, .62, .98, (220, 64, 56), shade=.5, r=.03)
        P.rect(-.31, -1.0, .62, .1, (40, 40, 46), False, r=.03)
        P.rect(-.26, -.86, .52, .76, (200, 230, 236) if lit_ else (120, 140, 150), r=.02)
        if lit_: glow(c, 0, -.5, .55, (210, 240, 255), .25)
        for j in range(4):
            y = -.7 + j * .17
            P.line([(-.25, y + .01), (.25, y + .01)], (160, 170, 176), .008)
            _goods_row(P, -.24, .24, y, .13, 40 + j, [(200, 60, 50), (60, 140, 80), (240, 180, 60), (60, 110, 190), (230, 230, 230)])
        P.line([(0, -.86), (0, -.1)], (150, 160, 166), .012)
        P.line([(-.03, -.6), (-.03, -.44)], CHROME, .02); P.line([(.03, -.6), (.03, -.44)], CHROME, .02)
        P.line([(-.2, -.82), (-.1, -.2)], (255, 255, 255), .02, .35)

    @prop("vending_machine", "ตู้กดน้ำอัตโนมัติ", ["city", "modern", "light", "station"], .56)
    def _(c, P, t, k, col=(48, 110, 170), lit_=True, **_):
        P.rect(-.28, -1.0, .56, .98, col, shade=.6, r=.03)
        P.rect(-.23, -.92, .46, .44, (230, 240, 240) if lit_ else (130, 140, 150), r=.02)
        if lit_: glow(c, 0, -.7, .45, (220, 240, 255), .3)
        for j in range(3):
            y = -.79 + j * .14
            _goods_row(P, -.21, .21, y + .1, .1, 70 + j)
            for i in range(4):
                P.rect(-.19 + i * .11, y + .1, .05, .02, (236, 70, 60), False)
        P.rect(.06, -.42, .15, .2, (40, 42, 48), r=.01)
        P.rect(.1, -.38, .07, .03, (120, 230, 140) if lit_ else (60, 70, 60), False)
        P.rect(-.21, -.18, .3, .09, (26, 28, 32), r=.01)

    @prop("ice_chest", "กระติกน้ำแข็ง", ["house", "market", "food", "thai"], 1.1)
    def _(c, P, t, k, col=(214, 64, 58), **_):
        P.rect(-.5, -.78, 1.0, .74, col, shade=.6, r=.07)
        P.rect(-.54, -.86, 1.08, .14, mix(col, (255, 255, 255), .7), r=.05)
        P.line([(-.2, -.9), (-.2, -1.0), (.2, -1.0), (.2, -.9)], (230, 230, 226), .035)
        P.rect(-.38, -.6, .76, .32, (240, 236, 226), r=.03)
        P.rect(-.28, -.5, .56, .12, mix(col, DARK, .2), False, r=.02)
        P.rect(.36, -.2, .1, .1, (200, 200, 204), r=.02)

    @prop("gas_cylinder", "ถังแก๊สหุงต้ม", ["kitchen", "house", "thai"], .55)
    def _(c, P, t, k, col=(60, 120, 176), **_):
        P.rect(-.25, -.8, .5, .78, col, shade=.7, r=.12)
        P.rect(-.25, -.08, .5, .08, mix(col, DARK, .4), False)
        P.rect(-.16, -.94, .32, .16, mix(col, DARK, .2), r=.04)
        P.rect(-.04, -1.0, .08, .07, (196, 170, 70), r=.01)
        P.rect(-.18, -.5, .36, .14, (236, 230, 214), False, r=.02)
        P.line([(-.12, -.45), (.12, -.45)], (200, 60, 50), .015)

    @prop("rice_cooker", "หม้อหุงข้าวไฟฟ้า", ["kitchen", "house", "food"], .95)
    def _(c, P, t, k, steam=True, **_):
        P.rect(-.4, -.6, .8, .56, (238, 232, 220), shade=.6, r=.1)
        P.rect(-.36, -.06, .72, .06, (90, 92, 96), False, r=.02)
        P.curve([(-.44, -.58), (-.36, -.76), (0, -.82), (.36, -.76), (.44, -.58)], (210, 90, 80), shade=.5)
        P.rect(-.1, -.86, .2, .06, (60, 62, 66), r=.02)
        P.rect(-.2, -.4, .4, .14, (60, 64, 70), r=.03)
        P.circ(-.1, -.33, .03, (240, 120, 60)); P.circ(.1, -.33, .03, (120, 200, 120))
        for x in (-.46, .46): P.rect(x - .05, -.6, .1, .06, (90, 92, 96), r=.02)
        P.line([(-.3, -.52), (-.28, -.16)], (255, 255, 255), .03, .5)
        if steam:
            for j in range(3):
                y = -.95 - ((t * .25 + j * .33) % 1) * .5
                fill_ellipse(c, math.sin(t * 2 + j) * .05, y, .06 + (-.95 - y) * .2, .05, (250, 250, 250), .35 * (1 - (-.95 - y) / .5))

    @prop("ceiling_fan", "พัดลมเพดาน (ติดเพดาน ใช้ y=เพดาน, วาดห้อยลง)", ["house", "shop", "mounted"], 2.0)
    def _(c, P, t, k, on=True, **_):
        # Mounted: anchor at the ceiling, so the drawing hangs below y=-1..-0.
        c.save(); c.translate(0, -1)
        P.rect(-.06, 0, .12, .04, (220, 220, 214), r=.01)
        P.line([(0, .04), (0, .62)], (200, 200, 196), .03)
        P.ell(0, .7, .12, .09, (214, 214, 208), shade=.5)
        a = t * 5 if on else .3
        for i in range(3):
            ang = a + i * TAU / 3
            sx, sy = math.cos(ang), math.sin(ang) * .16
            nx, ny = -math.sin(ang) * .09, math.cos(ang) * .02
            P.poly([(sx * .12 + nx * .5, .72 + sy * .12), (sx * .96 + nx, .72 + sy + ny),
                    (sx * .96 - nx, .72 + sy - ny), (sx * .12 - nx * .5, .72 + sy * .12)], (176, 150, 116))
        P.circ(0, .78, .04, (120, 120, 116))
        c.restore()

    @prop("ac_unit", "แอร์ติดผนัง", ["house", "office", "modern", "mounted"], 2.6)
    def _(c, P, t, k, on=False, **_):
        P.rect(-1.3, -1.0, 2.6, .86, (236, 238, 236), shade=.5, r=.12)
        P.rect(-1.2, -.34, 2.4, .12, (210, 214, 214), False, r=.04)
        for j in range(4): P.line([(-1.16, -.31 + j * .025), (1.16, -.31 + j * .025)], (180, 184, 184), .008)
        P.circ(1.05, -.82, .03, (120, 230, 140) if on else (160, 160, 160))
        if on:
            for j in range(4):
                u = (t * .8 + j * .25) % 1
                round_line(c, [(-.8 + j * .5, -.1 + u * .3), (-.7 + j * .5, .0 + u * .4)], (220, 240, 255), .03, .4 * (1 - u))

    @prop("ac_outdoor", "คอมเพรสเซอร์แอร์ (นอกอาคาร)", ["city", "building", "modern"], 1.3)
    def _(c, P, t, k, on=True, **_):
        P.rect(-.64, -.96, 1.28, .9, (220, 222, 218), shade=.6, r=.04)
        P.circ(-.16, -.52, .34, (90, 94, 98))
        c.save(); c.translate(-.16, -.52); c.rotate(t * 12 if on else 0)
        for i in range(3):
            c.rotate(TAU / 3); P.ell(0, -.15, .07, .15, (160, 164, 166), False)
        c.restore()
        for j in range(7): P.line([(-.48, -.84 + j * .05), (.16, -.84 + j * .05)], (130, 134, 136), .008, .6)
        P.rect(.32, -.86, .24, .7, (200, 202, 198), False)
        for x in (-.5, .5): P.rect(x - .05, -.06, .1, .06, (100, 100, 104), False)

    # ------------------------------------------------------------ desk & office
    @prop("laptop", "โน้ตบุ๊ก", ["office", "modern", "school"], 1.3)
    def _(c, P, t, k, on=True, **_):
        P.poly([(-.5, -.9), (.42, -.9), (.5, -.14), (-.42, -.14)], (62, 66, 74))
        P.poly([(-.44, -.84), (.38, -.84), (.44, -.2), (-.36, -.2)], (130, 190, 230) if on else (40, 44, 52))
        if on:
            glow(c, 0, -.5, .6, (170, 210, 255), .28)
            for j in range(4): P.line([(-.3 + j * .01, -.7 + j * .1), (.1 + j * .02, -.7 + j * .1)], (240, 248, 252), .02, .7)
        P.poly([(-.62, -.14), (.62, -.14), (.66, -.02), (-.66, -.02)], (176, 180, 186))
        P.line([(-.18, -.08), (.18, -.08)], (130, 134, 140), .02)

    @prop("desktop_computer", "คอมพิวเตอร์ตั้งโต๊ะ", ["office", "modern"], 1.2)
    def _(c, P, t, k, on=True, **_):
        P.rect(-.5, -1.0, 1.0, .64, (40, 42, 48), r=.03)
        P.rect(-.45, -.95, .9, .54, (120, 176, 214) if on else (34, 38, 46), False, r=.02)
        if on:
            glow(c, 0, -.68, .6, (170, 210, 255), .25)
            P.rect(-.4, -.9, .3, .2, (230, 240, 244), False); P.rect(-.05, -.9, .44, .08, (250, 200, 90), False)
            for j in range(4): P.line([(-.05, -.76 + j * .06), (.36, -.76 + j * .06)], (230, 240, 244), .015, .8)
        P.rect(-.06, -.36, .12, .18, (70, 72, 78), False)
        P.ell(0, -.16, .26, .04, (70, 72, 78))
        P.rect(-.6, -.08, .7, .07, (210, 212, 214), r=.02)
        P.ell(.32, -.05, .07, .04, (210, 212, 214))

    @prop("office_desk", "โต๊ะทำงานออฟฟิศ", ["office", "modern", "furniture"], 1.7)
    def _(c, P, t, k, col=(196, 172, 136), **_):
        P.rect(-.85, -.62, 1.7, .08, col, shade=.5)
        P.rect(-.8, -.54, .06, .54, (110, 112, 118), False)
        P.rect(.32, -.54, .48, .52, mix(col, DARK, .15), shade=.5)
        for j in range(3):
            P.rect(.36, -.5 + j * .17, .4, .14, mix(col, DARK, .05))
            P.line([(.5, -.43 + j * .17), (.62, -.43 + j * .17)], CHROME, .015)

    @prop("office_chair", "เก้าอี้สำนักงาน", ["office", "modern", "furniture"], .62)
    def _(c, P, t, k, col=(52, 56, 66), **_):
        P.curve([(-.24, -.5), (-.27, -.95), (-.1, -1.0), (.12, -.98), (.2, -.9), (.18, -.5)], col, shade=.6)
        P.rect(-.3, -.52, .6, .1, col, shade=.5, r=.04)
        P.line([(0, -.42), (0, -.12)], (150, 154, 160), .04)
        for d in (-1, 0, 1):
            P.line([(0, -.12), (d * .28, -.05)], (80, 82, 88), .03); P.circ(d * .28, -.03, .03, RUBBER)

    @prop("plastic_table_round", "โต๊ะพลาสติกกลม", ["market", "food", "thai", "street"], 1.3)
    def _(c, P, t, k, col=(232, 230, 222), **_):
        P.ell(0, -.62, .64, .09, col, shade=.4)
        P.rect(-.64, -.62, 1.28, .05, mix(col, DARK, .15), False)
        for x in (-.46, -.16, .16, .46):
            P.poly([(x - .03, -.58), (x + .03, -.58), (x * 1.12 + .025, 0), (x * 1.12 - .025, 0)], mix(col, DARK, .08))

    @prop("plastic_chair", "เก้าอี้พลาสติก", ["market", "food", "thai", "street", "furniture"], .6)
    def _(c, P, t, k, col=(214, 64, 58), **_):
        P.curve([(-.22, -.5), (-.24, -.98), (.22, -.98), (.22, -.5)], col, shade=.6)
        for j in range(3): P.rect(-.15, -.9 + j * .11, .3, .05, mix(col, DARK, .45), False, r=.02)
        P.rect(-.28, -.52, .56, .07, col, shade=.5, r=.03)
        for x in (-.24, .24):
            P.poly([(x - .03, -.46), (x + .03, -.46), (x * 1.18 + .03, 0), (x * 1.18 - .03, 0)], mix(col, DARK, .12))

    @prop("locker_row", "ตู้ล็อกเกอร์", ["school", "office", "hospital"], 1.0)
    def _(c, P, t, k, col=(110, 140, 150), **_):
        for i in range(3):
            x = -.5 + i * .34
            P.rect(x, -1.0, .32, .98, col if i != 1 else mix(col, (255, 255, 255), .12), shade=.5)
            for j in range(4): P.line([(x + .08, -.9 + j * .03), (x + .24, -.9 + j * .03)], mix(col, DARK, .45), .01)
            P.rect(x + .24, -.56, .04, .1, CHROME, False)
            P.rect(x + .1, -.74, .12, .06, (240, 236, 220), False)

    @prop("newspaper", "หนังสือพิมพ์", ["paper", "clue", "news"], 1.4)
    def _(c, P, t, k, headline=True, **_):
        P.poly([(-.7, -.05), (-.62, -.95), (.66, -.98), (.7, -.04)], (236, 230, 212))
        P.line([(0, -.96), (0, -.04)], (200, 194, 176), .012)
        if headline:
            P.rect(-.56, -.88, .5, .12, (40, 40, 44), False)
            P.rect(.08, -.88, .52, .12, (40, 40, 44), False)
        P.rect(-.54, -.7, .24, .24, (150, 160, 170), False)
        for j in range(9):
            y = -.7 + j * .07
            P.line([(-.26 if j < 4 else -.54, y), (-.08, y)], (110, 108, 104), .015)
            P.line([(.08, y), (.6, y)], (110, 108, 104), .015)

    @prop("pinto", "ปิ่นโต", ["food", "thai", "temple", "house"], .45)
    def _(c, P, t, k, col=(176, 64, 56), **_):
        for j in range(4):
            y = -.18 - j * .2
            P.rect(-.2, y - .02, .4, .2, col if j % 2 == 0 else mix(col, (240, 220, 160), .4), shade=.6, r=.02)
            P.line([(-.2, y - .02), (.2, y - .02)], (210, 190, 120), .012)
        for x in (-.24, .24): P.line([(x, -.02), (x, -.98)], CHROME, .025)
        P.line([(-.24, -.98), (-.1, -1.0), (.1, -1.0), (.24, -.98)], CHROME, .025)
        P.rect(-.22, -.86, .44, .06, (210, 190, 120), False)

    @prop("store_shelf", "ชั้นวางสินค้า", ["shop", "store", "market"], 1.25)
    def _(c, P, t, k, seed=3, **_):
        P.rect(-.62, -1.0, 1.24, .98, (220, 222, 220), shade=.4)
        for j in range(5):
            y = -.82 + j * .19
            P.rect(-.6, y, 1.2, .025, (170, 174, 176), False)
            _goods_row(P, -.58, .58, y, .15, seed * 11 + j)
            P.rect(-.58, y + .025, 1.16, .02, (250, 220, 90) if j % 2 else (240, 240, 236), False)
        P.rect(-.62, -.04, 1.24, .04, (90, 94, 98), False)

    @prop("cash_counter", "เคาน์เตอร์คิดเงิน", ["shop", "store"], 1.5)
    def _(c, P, t, k, col=(206, 74, 60), **_):
        P.rect(-.75, -.56, 1.5, .54, col, shade=.5)
        P.rect(-.8, -.6, 1.6, .06, (236, 232, 222))
        P.rect(-.6, -.46, 1.2, .12, mix(col, (255, 255, 255), .7), False)
        P.rect(.2, -.86, .38, .26, (52, 54, 60), r=.02)
        P.rect(.24, -.82, .3, .1, (120, 220, 160), False)
        P.poly([(.2, -.6), (.58, -.6), (.62, -.66), (.16, -.66)], (80, 82, 88))
        _goods_row(P, -.7, -.1, -.6, .16, 9, [(240, 190, 70), (200, 70, 60), (90, 160, 210), (240, 240, 236)])

    @prop("shop_shutter", "ประตูเหล็กม้วนหน้าร้าน", ["city", "shop", "thai", "building"], 1.1)
    def _(c, P, t, k, open_=.35, col=(150, 156, 160), **_):
        h = .96 * (1 - clamp(open_))
        P.rect(-.56, -1.0, 1.12, .1, mix(col, DARK, .3), r=.02)
        if h > .02:
            P.rect(-.54, -.92, 1.08, h, col, shade=.5)
            n = int(h / .035)
            for j in range(n): P.line([(-.54, -.9 + j * .035), (.54, -.9 + j * .035)], mix(col, DARK, .35), .006)
            P.rect(-.54, -.92 + h - .03, 1.08, .03, mix(col, DARK, .4), False)
        for x in (-.56, .52): P.rect(x, -.92, .04, .92, (100, 104, 108), False)

    @prop("string_lights", "ไฟระย้าสายไฟ (แขวน)", ["light", "market", "festival", "night", "mounted"], 3.0)
    def _(c, P, t, k, lit_=True, cols=None, **_):
        cols = cols or [(255, 214, 120), (255, 170, 90), (255, 236, 170)]
        pts = [(-1.5 + i * .1, -1.0 + .28 * math.sin(math.pi * i / 30)) for i in range(31)]
        P.line(pts, (40, 40, 44), .012, smooth_=True)
        for i in range(1, 30, 2):
            x, y = pts[i]
            col = cols[(i // 2) % len(cols)]
            fl = .85 + .15 * math.sin(t * 3 + i)
            if lit_: glow(c, x, y + .07, .16, col, .45 * fl)
            P.line([(x, y), (x, y + .03)], (40, 40, 44), .01)
            P.ell(x, y + .07, .035, .045, col if lit_ else (180, 176, 160))

    @prop("potted_plants_row", "กระถางต้นไม้หน้าบ้าน", ["house", "city", "plant", "thai"], 1.7)
    def _(c, P, t, k, seed=2, **_):
        r = random.Random(seed)
        for i, x in enumerate((-.66, -.24, .2, .62)):
            s = r.uniform(.7, 1.0)
            pot = r.choice([(176, 96, 64), (70, 110, 150), (220, 214, 200), (160, 70, 60)])
            for j in range(7):
                a = -math.pi / 2 + (j - 3) * .32 + r.uniform(-.1, .1)
                L = s * r.uniform(.4, .62)
                P.taper([(x, -.3 * s), (x + math.cos(a) * L * .5, -.3 * s + math.sin(a) * L * .6),
                         (x + math.cos(a) * L, -.3 * s + math.sin(a) * L)], .05, .005,
                        r.choice([(70, 120, 66), (90, 140, 70), (60, 104, 70)]))
            if r.random() < .5:
                P.circ(x + r.uniform(-.1, .1), -.62 * s, .04, r.choice([(230, 90, 110), (250, 210, 80), (240, 240, 236)]))
            P.poly([(x - .17 * s, -.32 * s), (x + .17 * s, -.32 * s), (x + .12 * s, 0), (x - .12 * s, 0)], pot, shade=.5)

    @prop("laundry_rack", "ราวตากผ้า", ["house", "city", "rooftop", "thai"], 1.6)
    def _(c, P, t, k, seed=4, **_):
        r = random.Random(seed)
        for x in (-.76, .76):
            P.line([(x, 0), (x, -.86)], METAL, .025)
            P.line([(x - .1, 0), (x + .1, 0)], METAL, .02)
        P.line([(-.8, -.86), (.8, -.86)], METAL, .02)
        x = -.68
        sw = math.sin(t * 1.5) * .015
        while x < .6:
            w = r.uniform(.14, .26); col = r.choice([(220, 90, 80), (80, 130, 190), (240, 236, 220), (230, 190, 80), (110, 160, 110), (200, 140, 170)])
            kind = r.random()
            if kind < .5:
                P.poly([(x, -.86), (x + w, -.86), (x + w + .03 + sw, -.42), (x - .03 + sw, -.42)], col)
                P.poly([(x - .05, -.86), (x + .03, -.86), (x - .03, -.72), (x - .09, -.74)], col)
                P.poly([(x + w - .03, -.86), (x + w + .05, -.86), (x + w + .09, -.74), (x + w + .03, -.72)], col)
            elif kind < .8:
                P.poly([(x, -.86), (x + w, -.86), (x + w + sw, -.3), (x + sw, -.3)], col)
                P.line([(x + w * .3, -.84), (x + w * .3 + sw, -.34)], mix(col, DARK, .2), .008)
            else:
                P.poly([(x, -.86), (x + w, -.86), (x + w - .02 + sw, -.5), (x + w / 2 + sw, -.56), (x + .02 + sw, -.5)], col)
            P.line([(x + .02, -.88), (x + .02, -.83)], (240, 200, 80), .012)
            x += w + .06

    @prop("water_tank_roof", "แท็งก์น้ำบนขาตั้ง", ["rooftop", "city", "house", "thai"], .75)
    def _(c, P, t, k, col=(70, 120, 170), **_):
        for x in (-.3, .3):
            P.line([(x, 0), (x * .8, -.46)], METAL, .03)
        P.line([(-.28, -.1), (.24, -.42)], METAL, .015); P.line([(.28, -.1), (-.24, -.42)], METAL, .015)
        P.rect(-.36, -.48, .72, .04, METAL)
        P.rect(-.32, -.94, .64, .46, col, shade=.7, r=.1)
        for y in (-.82, -.7, -.58): P.line([(-.32, y), (.32, y)], mix(col, DARK, .3), .01)
        P.ell(0, -.95, .2, .04, mix(col, (255, 255, 255), .2))

    @prop("funeral_wreath", "พวงหรีด", ["funeral", "thai", "temple", "flower"], .72)
    def _(c, P, t, k, col=(236, 236, 230), accent=(240, 200, 70), **_):
        for d in (-1, 1): P.line([(0, -.4), (d * .26, 0)], (140, 120, 100), .02)
        P.line([(0, -.4), (0, 0)], (140, 120, 100), .02)
        r = random.Random(8)
        for j in range(34):
            a = j * TAU / 34
            P.circ(.3 * math.cos(a), -.66 + .3 * math.sin(a), .07, col if j % 5 else accent)
        P.circ(0, -.66, .19, (90, 140, 90))
        P.rect(-.16, -.74, .32, .16, (250, 248, 240))
        for j in range(2): P.line([(-.11, -.7 + j * .06), (.11, -.7 + j * .06)], (60, 60, 64), .012)
        P.poly([(-.05, -.38), (.05, -.38), (.1, -.24), (-.1, -.24)], (40, 40, 44))

    @prop("funeral_portrait", "รูปผู้วายชนม์บนขาตั้ง", ["funeral", "thai", "photo", "temple"], .6)
    def _(c, P, t, k, **_):
        for x in (-.2, .2): P.line([(x * .3, -.5), (x, 0)], WOOD_D, .025)
        P.line([(0, -.5), (0, -.05)], WOOD_D, .02)
        P.rect(-.28, -1.0, .56, .62, (30, 30, 32))
        P.rect(-.22, -.94, .44, .5, (200, 196, 186), False)
        P.circ(0, -.74, .11, (236, 234, 228)); P.curve([(-.17, -.44), (-.12, -.6), (.12, -.6), (.17, -.44)], (60, 62, 70))
        for x in (-.04, .04): P.circ(x, -.75, .015, INK)
        P.poly([(-.28, -1.0), (-.12, -1.0), (-.28, -.84)], (30, 30, 32))
        for s in (-1, 1):
            P.poly([(s * .28, -1.0), (s * .1, -1.0), (s * .2, -.9)], (20, 20, 22))
        P.line([(-.28, -1.0), (.28, -1.0)], (240, 240, 236), .015)

    @prop("toilet_bowl", "โถส้วมชักโครก", ["bathroom", "house", "modern"], .62)
    def _(c, P, t, k, **_):
        # Side view: cistern against the wall on the left, bowl facing right.
        P.rect(-.3, -1.0, .2, .46, (238, 240, 238), shade=.5, r=.03)
        P.rect(-.32, -1.02, .24, .06, (226, 228, 226), r=.02)
        P.rect(-.26, -.96, .06, .03, CHROME, False)
        P.curve([(-.14, -.56), (.28, -.56), (.3, -.44), (.12, -.24), (.08, 0), (-.12, 0), (-.12, -.3)], (240, 242, 240), shade=.6)
        P.rect(-.16, -.62, .48, .06, (226, 228, 226), r=.03)
        P.line([(.02, -.5), (.2, -.5)], (200, 210, 214), .02, .6)

    @prop("wash_basin", "อ่างล้างหน้ากับกระจก", ["bathroom", "house"], .7)
    def _(c, P, t, k, **_):
        P.rect(-.26, -1.0, .52, .36, (180, 196, 204), r=.03)
        P.rect(-.23, -.97, .46, .3, (210, 226, 232), False)
        P.line([(-.15, -.9), (-.05, -.74)], (255, 255, 255), .02, .6)
        P.line([(0, -.52), (0, -.6), (.06, -.6)], CHROME, .02)
        P.poly([(-.3, -.52), (.3, -.52), (.22, -.38), (-.22, -.38)], (236, 238, 236), shade=.5)
        P.rect(-.05, -.38, .1, .38, (226, 228, 226), False)

    @prop("traffic_light", "สัญญาณไฟจราจร", ["city", "road", "modern", "light"], .3)
    def _(c, P, t, k, state="red", **_):
        P.line([(0, 0), (0, -.62)], (70, 74, 80), .045)
        P.rect(-.1, -1.0, .2, .4, (40, 42, 46), r=.03)
        for j, (nm, on, off) in enumerate((("red", (240, 60, 50), (80, 30, 28)), ("amber", (250, 190, 60), (90, 70, 30)),
                                            ("green", (80, 220, 120), (30, 70, 40)))):
            y = -.93 + j * .13
            lit_on = nm == state
            if lit_on: glow(c, 0, y, .22, on, .45)
            P.circ(0, y, .045, on if lit_on else off)

    @prop("road_barrier", "แผงกั้นถนนลายขาวแดง", ["city", "road", "construction"], 1.7)
    def _(c, P, t, k, **_):
        for x in (-.72, .72):
            P.line([(x, 0), (x, -.7)], (90, 94, 98), .03); P.line([(x - .14, 0), (x + .14, 0)], (90, 94, 98), .03)
        P.rect(-.84, -.72, 1.68, .22, (240, 240, 236))
        c.save(); c.rectangle(-.84, -.72, 1.68, .22); c.clip()
        for i in range(10):
            x = -.95 + i * .22
            P.poly([(x, -.72), (x + .1, -.72), (x + .0, -.5), (x - .1, -.5)], (214, 60, 52), False)
        c.restore()
        glow(c, -.72, -.78, .1, (255, 170, 60), .4 * (math.sin(t * 6) > 0)); P.circ(-.72, -.78, .03, (250, 170, 60))

    @prop("metal_bench", "ม้านั่งเหล็กสถานี", ["station", "city", "furniture"], 2.0)
    def _(c, P, t, k, col=(80, 120, 140), **_):
        for i in range(5):
            P.rect(-.96 + i * .392, -.48, .34, .06, col, shade=.4, r=.02)
            P.rect(-.96 + i * .392, -.86, .34, .3, mix(col, DARK, .12), r=.03)
        for x in (-.9, 0, .9):
            P.line([(x, -.44), (x, 0)], (90, 94, 98), .035)

    @prop("bed_curtain_screen", "ม่านกั้นเตียงคนไข้", ["hospital"], 1.2)
    def _(c, P, t, k, col=(150, 196, 190), **_):
        P.line([(-.62, -1.0), (.62, -1.0)], CHROME, .02)
        sw = math.sin(t * .8) * .01
        pts = [(-.6, -.98)]
        for i in range(13):
            x = -.6 + i * .1
            pts.append((x + .05, -.98 + (.0 if i % 2 else .015)))
        P.poly(pts + [(.62 + sw, -.06), (-.6 + sw, -.06)], col, shade=.5)
        for i in range(12):
            x = -.55 + i * .1
            P.line([(x, -.96), (x + sw, -.08)], mix(col, DARK, .2), .008, .6)
        for i in range(13): P.circ(-.6 + i * .1, -1.0, .012, CHROME)
        for x in (-.6, .62): P.line([(x, -.06), (x, 0)], CHROME, .02)

    @prop("gas_pump", "ตู้จ่ายน้ำมัน", ["city", "road", "gas_station", "modern"], .55)
    def _(c, P, t, k, col=(40, 120, 74), **_):
        P.rect(-.26, -.92, .52, .88, (236, 236, 232), shade=.5, r=.03)
        P.rect(-.26, -1.0, .52, .12, col, r=.03)
        P.rect(-.2, -.82, .4, .2, (30, 34, 36), r=.02)
        P.rect(-.16, -.78, .32, .05, (120, 230, 140), False); P.rect(-.16, -.7, .2, .04, (250, 190, 80), False)
        for j in range(3): P.rect(-.18 + j * .13, -.5, .1, .14, (col, (220, 70, 56), (60, 110, 190))[j], r=.02)
        P.line([(.26, -.44), (.38, -.36), (.36, -.1)], RUBBER, .03)
        P.rect(-.3, -.04, .6, .04, (100, 104, 108), False)

    @prop("plastic_crate", "ลังพลาสติกซ้อน", ["market", "shop", "street"], 1.0)
    def _(c, P, t, k, col=(60, 120, 190), n=2, **_):
        for j in range(int(n)):
            y = -.42 * j
            cl = col if j % 2 == 0 else (230, 180, 60)
            P.rect(-.46, y - .42, .92, .4, cl, shade=.5, r=.02)
            for i in range(5): P.rect(-.38 + i * .16, y - .34, .1, .22, mix(cl, DARK, .45), False, r=.01)
