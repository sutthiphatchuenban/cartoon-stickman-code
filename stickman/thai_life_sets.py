# -*- coding: utf-8 -*-
"""Thai everyday-life locations (installed by locations.py).

Seventeen hand-painted layouts with different camera geometry: one-point alleys and halls,
open rooftops, waterways, shop and vehicle interiors. Each gets all lighting moods.

Seeded dressing: append "@N" to any location id from this module, e.g. "soi_alley_night@3".
The architecture stays put (spots remain valid) but parked vehicles, signs, plants, laundry,
lit windows and clutter are re-chosen, so a film can revisit a place without a copied frame.
"""
import math, random, zlib
import cairo
from .core import *
from . import scenery as SC, props as PR
from . import set_paint as art

NAMES = []


def install(L):
    X0, X1, Y0, Y1 = L.X0, L.X1, L.Y0, L.Y1
    sky, ground, put, room, window, treeline, far_col = L.sky, L.ground, L.put, L.room, L.window, L.treeline, L.far_col
    light_shafts, lamp_pool = L.light_shafts, L.lamp_pool

    def layout(name, th, tags, **kw):
        NAMES.append(name)
        return L.layout(name, th, tags, **kw)

    def rng(name, M, salt=0):
        return random.Random(zlib.crc32(name.encode()) + 7919 * M.get("seed", 0) + salt)

    def ink(M, w=2.2):
        return lambda c: Pen(c, M["k"], ol=w)

    def night(M):
        return bool(M["lights"]) or bool(M["win_night"])

    def glass_pane(c, M, x, y, w, h, lit_=False, warm=(255, 214, 150), r=None):
        P = Pen(c, M["k"], ol=2)
        if lit_:
            P.rect(x, y, w, h, warm, a=.95)
            glow(c, x + w / 2, y + h / 2, max(w, h) * 1.1, warm, .18)
        else:
            P.rect(x, y, w, h, mix(M["sky"][-1][1], (60, 80, 96), .45))
            c.move_to(x + w * .15, y + h); c.line_to(x + w * .55, y); c.line_to(x + w * .7, y); c.line_to(x + w * .3, y + h); c.close_path()
            src(c, (255, 255, 255), .12); c.fill()

    def wires(c, M, pts_list, col=(30, 30, 34), w=2.5):
        for pts in pts_list:
            smooth_line(c, pts, lit(col, M["k"]), w)

    def shophouse_front(c, M, x, y, w, h, R, floors=3, palette=None, lights=False, sign=True):
        """Flat front of a Thai shophouse unit, bottom-centre (x, y). Used for street walls."""
        P = Pen(c, M["k"], ol=max(1.2, w * .006))
        palette = palette or [(214, 200, 170), (190, 196, 186), (222, 186, 150), (170, 186, 196), (206, 170, 160), (226, 214, 180)]
        col = R.choice(palette)
        x0 = x - w / 2
        P.rect(x0, y - h, w, h, col, shade=.35)
        fh = h / (floors + .25)
        P.rect(x0 - w * .02, y - h - fh * .12, w * 1.04, fh * .14, shade(col, .75))
        for f in range(1, floors):
            fy = y - fh * (f + .1)
            P.rect(x0, fy, w, fh * .07, shade(col, .82), False)
            for j in range(2):
                wx = x0 + w * (.12 + j * .46)
                on = lights and R.random() < .55
                glass_pane(c, M, wx, fy - fh * .72, w * .32, fh * .58, on)
                P.rect(wx - 2, fy - fh * .72 - 4, w * .32 + 4, 5, shade(col, .6), False)
                if R.random() < .3:
                    PR.REG.draw(c, "ac_outdoor", wx + w * .16, fy + fh * .02, fh * .3, k=M["k"], t=0)
                elif R.random() < .35:
                    for q in range(6):
                        P.line([(wx + q * w * .055, fy - fh * .05), (wx + q * w * .055, fy - fh * .32)], (70, 72, 76), max(1, w * .006))
                    P.line([(wx - 4, fy - fh * .32), (wx + w * .32 + 4, fy - fh * .32)], (70, 72, 76), max(1, w * .008))
        gy = y - fh * .1
        P.rect(x0, gy - fh * .9, w, fh * .9, shade(col, .55))
        PR.REG.draw(c, "shop_shutter", x, y, fh * 1.0, k=M["k"], open_=R.choice([0, .25, .6, 1.0, 1.0]))
        if sign:
            sc = R.choice([(196, 56, 48), (40, 96, 150), (236, 190, 60), (60, 130, 90), (230, 230, 220)])
            P.rect(x0 + w * .06, gy - fh * 1.08, w * .88, fh * .2, sc)
            for j in range(3):
                P.rect(x0 + w * (.14 + j * .24), gy - fh * 1.03, w * .16, fh * .09, mix(sc, (255, 255, 255), .7), False)
            if lights:
                glow(c, x, gy - fh * .98, w * .5, mix(sc, (255, 255, 255), .5), .18)
        P.rect(x0, gy - fh * .9, w * .04, fh * .9 + fh * .1, shade(col, .7), False)
        P.rect(x0 + w * .96, gy - fh * .9, w * .04, fh * .9 + fh * .1, shade(col, .7), False)

    def tile_floor(c, M, fy, col, vx=1130, step=110, rows=(.06, .16, .3, .5, .76, 1.0), y1=None):
        y1 = y1 or Y1
        fc = lit(col, M["k"])
        c.rectangle(X0, fy, X1 - X0, y1 - fy); src(c, fc); c.fill()
        for i, x in enumerate(range(X0 - 600, X1 + 600, step)):
            round_line(c, [(vx + (x - vx) * .55, fy), (vx + (x - vx) * 2.2, y1)], shade(fc, .78), 2, .8)
        for d in rows:
            yy = fy + (y1 - fy) * d * d
            round_line(c, [(X0, yy), (X1, yy)], shade(fc, .78), 2, .8)
        vgrad(c, (X0, fy, X1, y1), [(0, (0, 0, 0), .25), (.4, (0, 0, 0), 0), (1, (0, 0, 0), .3)])

    def ceiling_lights(c, M, xs, y=60, on=True):
        for x in xs:
            PR.REG.draw(c, "fluorescent", x, y, 70, k=M["k"], lit_=on, t=0)

    def crowd(c, M, y, n, h, R, x0=X0, x1=X1, amt=.5):
        """Far background silhouettes of people (no faces; reads as life, not as cast)."""
        col = far_col(M, (60, 56, 60), amt)
        for i in range(n):
            x = R.uniform(x0, x1); s = h * R.uniform(.85, 1.1)
            fill_ellipse(c, x, y - s * .86, s * .1, s * .11, col)
            P = Pen(c, M["k"], ol=0)
            c.move_to(x - s * .12, y - s * .7); c.line_to(x + s * .12, y - s * .7); c.line_to(x + s * .09, y - s * .3)
            c.line_to(x + s * .06, y); c.line_to(x - s * .06, y); c.line_to(x - s * .09, y - s * .3); c.close_path()
            src(c, col); c.fill()

    AMB_CITY = {"day": "amb_city_day", "dusk": "amb_city_day", "night": "amb_city_night", "horror": "amb_night_dead_silence",
                "memory": "amb_city_day"}
    AMB_ROOM = L.AMB_INT

    class Persp:
        """One-point camera. Units: 1 = 4 m. Y points down; the ground is at Y=hc, the eye at Y=0.
        The default f/hc put a 330 px adult on the floor line y=720 like every other location."""
        def __init__(self, vx, vy, f=1530, hc=.32):
            self.vx, self.vy, self.f, self.hc = vx, vy, f, hc
        def p(self, X, Y, z):
            return (self.vx + self.f * X / z, self.vy + self.f * Y / z)
        def size(self, s, z):
            return self.f * s / z
        def wall(self, X, z0, z1, ya, yb):
            return [self.p(X, ya, z0), self.p(X, ya, z1), self.p(X, yb, z1), self.p(X, yb, z0)]
        def floor(self, xa, xb, z0, z1, Y=None):
            Y = self.hc if Y is None else Y
            return [self.p(xa, Y, z0), self.p(xb, Y, z0), self.p(xb, Y, z1), self.p(xa, Y, z1)]
        def front(self, xa, xb, ya, yb, z):
            return [self.p(xa, ya, z), self.p(xb, ya, z), self.p(xb, yb, z), self.p(xa, yb, z)]
        def path(self, c, pts):
            c.move_to(*pts[0])
            for q in pts[1:]:
                c.line_to(*q)
            c.close_path()

    # ================================================================ 1. soi alley (true one-point street)
    SOI_SPOTS = dict(left=(660, 720), center=(1000, 730), right=(1330, 720),
                     deep=(1000, 600), shop_l=(640, 700), shop_r=(1360, 700))

    @layout("soi_alley", "ซอยตึกแถว (มุมมองลึกเข้าซอย)", ["exterior", "city", "street", "thai", "one-point"], floor=660,
            spots=SOI_SPOTS, amb=AMB_CITY)
    def _(M):
        V = Persp(1000, 470)
        HW = .536                       # half-width of the soi (about 2 m)
        def far(c):
            sky(c, M, 640, seed=12)
            for i, x in enumerate(range(600, 1500, 70)):
                SC.REG.draw(c, "condo_tower", x, 440, 160 + (i * 53) % 150, k=M["k"], silhouette=far_col(M, (80, 90, 110), .6))
        def street(c):
            R = rng("soi_alley", M)
            P = Pen(c, M["k"], ol=1.6)
            lights = night(M)
            zf = 16.0
            # road surface, gutters and patches
            P.poly(V.floor(-HW, HW, .55, zf), (150, 146, 138), False)
            c.save(); c.new_path(); V.path(c, V.floor(-HW, HW, .55, zf)); c.clip()
            paint_noise(c, (X0, V.vy, X1, Y1), lit((112, 110, 104), M["k"]), 150, .3, 61, gamma=1.4, ss=.3)
            for X in (-HW + .05, HW - .05):
                P.line([V.p(X, V.hc, .6), V.p(X, V.hc, zf)], (90, 90, 88), 5)
            for i in range(5):
                z = R.uniform(1.2, 8); X = R.uniform(-.3, .2)
                P.poly(V.floor(X, X + R.uniform(.1, .25), z, z + R.uniform(.3, 1.2)), (132, 128, 120), False, a=.7)
            c.restore()
            # the cross street at the end of the soi
            P.poly(V.front(-1.6, 1.6, V.hc, -1.3, zf), (190, 176, 150))
            for i in range(6):
                X = -1.4 + i * .48
                q = V.front(X + .06, X + .36, -.1, -.5, zf)
                P.poly(q, (255, 214, 150) if lights and R.random() < .6 else (90, 110, 126))
            P.poly(V.front(-1.6, 1.6, V.hc, .12, zf), (110, 100, 90))
            # shophouse walls on both sides, far to near
            pal = [(214, 200, 170), (190, 196, 186), (222, 186, 150), (170, 186, 196), (206, 170, 160), (226, 214, 180), (200, 210, 196)]
            for side in (-1, 1):
                X = side * HW
                units, z = [], .7
                while z < zf:
                    dz = R.uniform(.9, 1.15); units.append((z, min(zf, z + dz))); z += dz
                for ui, (z0, z1) in reversed(list(enumerate(units))):
                    col = R.choice(pal); top = -2.18 + R.uniform(-.25, .35)
                    P.poly(V.wall(X, z0, z1, V.hc, top), col, False, shade=.2)
                    P.poly(V.wall(X, z0, z1, top, top - .07), shade(col, .7), False)
                    for fl in (1, 2):
                        y = V.hc - .82 * fl
                        P.poly(V.wall(X, z0, z1, y + .03, y - .03), shade(col, .8), False)
                        for k_ in range(2):
                            u0 = z0 + (z1 - z0) * (.12 + k_ * .46); u1 = u0 + (z1 - z0) * .32
                            on = lights and R.random() < .55
                            P.poly(V.wall(X, u0, u1, y - .14, y - .58), (255, 214, 150) if on else mix(M["sky"][-1][1], (60, 80, 96), .45))
                            if on:
                                a_ = V.p(X, y - .36, (u0 + u1) / 2)
                                glow(c, a_[0], a_[1], V.size(.35, u0), (255, 210, 140), .15)
                            if R.random() < .45:
                                for g in range(5):
                                    zz = u0 + (u1 - u0) * g / 4
                                    P.line([V.p(X, y - .14, zz), V.p(X, y - .58, zz)], (60, 62, 66), max(1, V.size(.012, zz)))
                            elif R.random() < .3:
                                P.poly(V.wall(X - side * .06, u0 + (u1 - u0) * .2, u0 + (u1 - u0) * .8, y - .02, y - .14), (220, 222, 218))
                    # ground floor: shutter or open shop
                    s0, s1 = z0 + (z1 - z0) * .06, z1 - (z1 - z0) * .06
                    openness = 1 if ui < 2 else R.choice([0, .3, 1, 1])
                    P.poly(V.wall(X, s0, s1, V.hc, -.5), (52, 46, 42))
                    if openness:
                        P.poly(V.wall(X, s0, s1, V.hc, -.5), (255, 220, 160) if lights else (180, 170, 150), False, a=.25)
                        for g in range(3):
                            y = V.hc - .2 - g * .14
                            P.line([V.p(X, y, s0 + .05), V.p(X, y, s1 - .05)], (120, 100, 80), max(1, V.size(.02, s0)))
                            zz = max(s0 + .04, 1.3)
                            while zz < s1 - .08:
                                dz_ = R.uniform(.03, .07); hh_ = R.uniform(.05, .11)
                                P.poly(V.wall(X, zz, zz + dz_, y - .005, y - hh_), R.choice([(196, 72, 60), (232, 180, 72), (74, 134, 176), (98, 160, 96), (230, 226, 210), (214, 120, 150)]))
                                zz += dz_ + .012
                        for g in range(5 if s0 > 1.2 else 0):
                            zz = s0 + (s1 - s0) * (.1 + g * .2)
                            P.line([V.p(X, -.48, zz), V.p(X, -.3, zz)], (60, 50, 40), max(1, V.size(.008, zz)))
                            P.poly(V.wall(X, zz - .025, zz + .025, -.3, -.2), R.choice([(236, 190, 60), (220, 80, 60), (90, 160, 210)]))
                    if openness < 1:
                        bottom = -.5 + (V.hc + .5) * (1 - openness)
                        P.poly(V.wall(X, s0, s1, bottom, -.5), (150, 156, 160))
                        for g in range(10):
                            y = -.5 + (bottom + .5) * g / 10
                            P.line([V.p(X, y, s0), V.p(X, y, s1)], (110, 114, 118), max(1, V.size(.008, s0)))
                    sc = R.choice([(196, 56, 48), (40, 96, 150), (236, 190, 60), (60, 130, 90), (230, 230, 220)])
                    P.poly(V.wall(X, s0, s1, -.52, -.68), sc)
                    for g in range(3):
                        u0 = s0 + (s1 - s0) * (.1 + g * .3)
                        P.poly(V.wall(X, u0, u0 + (s1 - s0) * .2, -.56, -.64), mix(sc, (255, 255, 255), .7), False)
                    P.line([V.p(X, V.hc, z0), V.p(X, top, z0)], shade(col, .6), max(1, V.size(.02, z0)))
                    # a projecting sign on some units
                    if R.random() < .4:
                        zz = z0 + .15
                        q = V.front(X, X - side * .22, -.8, -1.3, zz)
                        P.poly(q, R.choice([(214, 64, 58), (240, 200, 70), (60, 110, 170), (236, 236, 226)]))
            # poles and wires
            tops = []
            for side, z in ((-1, 1.7), (1, 3.1), (-1, 5.4), (1, 8.5), (-1, 12)):
                X = side * (HW - .08)
                a_, b_ = V.p(X, V.hc, z), V.p(X, -1.9, z)
                P.line([a_, b_], (120, 120, 116), max(2, V.size(.05, z)))
                P.line([V.p(X - .12, -1.75, z), V.p(X + .12, -1.75, z)], (100, 100, 98), max(1, V.size(.03, z)))
                tops.append(b_)
                if lights:
                    lp = V.p(X - side * .12, -1.5, z)
                    glow(c, lp[0], lp[1], V.size(.9, z), (255, 210, 140), .22)
                    fill_ellipse(c, lp[0], lp[1], V.size(.05, z), V.size(.03, z), (255, 240, 200))
            for i in range(len(tops) - 1):
                (x0_, y0_), (x1_, y1_) = tops[i], tops[i + 1]
                for k_ in range(3):
                    smooth_line(c, [(x0_, y0_ + k_ * 6), ((x0_ + x1_) / 2, max(y0_, y1_) + 40 + k_ * 14), (x1_, y1_ + k_ * 6)], lit((26, 26, 30), M["k"]), 2.4)
            for k_ in range(4):
                smooth_line(c, [(X0, 40 + k_ * 30), tops[0], (tops[0][0] + 260, tops[0][1] + 60 + k_ * 20)], lit((26, 26, 30), M["k"]), 2.6)
            # NOTE: no parked vehicles/props are baked into this set.  The alley is
            # only ~2 m wide, so any ground prop wide enough to read as a bike
            # projects across the left/right/center actor spots; painted into the
            # mid layer it showed wheels/fenders through characters' bodies.
            # A story that needs a parked bike/cart adds it as a `things` entry,
            # where the engine resolves its spot and checks clearance/overlap.
            # (Narrow clutter was also tried at the wall gaps -- every candidate
            # box still intersected a spot silhouette, so nothing is baked here.)
        def fg(c):
            PR.REG.draw(c, "potted_plants_row", 60, Y1 - 60, 220, k=M["k"], seed=M.get("seed", 0) + 4)
        return [(.3, far), (1.0, street), (1.25, fg)]

    # ================================================================ 2. night market
    @layout("night_market", "ตลาดนัดกลางคืน (เต็นท์ ไฟระย้า โต๊ะพลาสติก)", ["exterior", "market", "food", "thai", "city", "festival"],
            floor=680, spots=dict(left=(450, 730), center=(960, 740), right=(1460, 730), stall=(760, 690), table=(1500, 760), far=(1000, 640)),
            amb={"day": "amb_market", "dusk": "amb_market", "night": "amb_market", "horror": "amb_night_dead_silence", "memory": "amb_market"})
    def _(M):
        def far(c):
            sky(c, M, 600, seed=21)
            for i, x in enumerate(range(-200, 2700, 280)):
                SC.REG.draw(c, "shophouse" if i % 3 else "condo_tower", x, 560, 300 + (i * 61) % 200, k=M["k"], silhouette=far_col(M, (70, 70, 84), .6))
        def mid(c):
            R = rng("night_market", M)
            ground(c, M, 560, (120, 118, 112), 71, speck=True)
            lights = night(M) or M["lights"]
            cols = [(214, 64, 58), (236, 190, 60), (60, 120, 180), (240, 240, 232), (70, 150, 100), (226, 120, 160)]
            crowd(c, M, 600, 40, 120, R, amt=.45)
            for row, (y, h, n) in enumerate(((600, 210, 11), (660, 300, 7))):
                for i in range(n):
                    x = X0 + 80 + i * (X1 - X0) / n + R.uniform(-30, 30)
                    col = R.choice(cols)
                    P = Pen(c, M["k"], ol=2)
                    w = h * 1.15
                    for px in (x - w / 2 + 8, x + w / 2 - 8):
                        P.line([(px, y), (px, y - h * .78)], (150, 154, 160), 4)
                    c.move_to(x - w / 2 - 14, y - h * .74); c.line_to(x - w * .1, y - h); c.line_to(x + w * .1, y - h); c.line_to(x + w / 2 + 14, y - h * .74); c.close_path()
                    P._finish(col, True, 1, .4)
                    for j in range(5):
                        P.poly([(x - w / 2 - 14 + j * (w + 28) / 5, y - h * .74), (x - w / 2 - 14 + (j + 1) * (w + 28) / 5, y - h * .74),
                                (x - w / 2 - 14 + (j + .5) * (w + 28) / 5, y - h * .66)], mix(col, (255, 255, 255), .2 if j % 2 else 0))
                    P.rect(x - w * .42, y - h * .32, w * .84, h * .32, mix(col, (230, 222, 206), .6), shade=.3)
                    from_ = R.choice(["food", "goods", "drink"])
                    for q in range(5):
                        cx = x - w * .36 + q * w * .18
                        if from_ == "food":
                            fill_ellipse(c, cx, y - h * .34, w * .06, h * .03, lit(R.choice([(220, 140, 60), (200, 70, 50), (240, 210, 120)]), M["k"]))
                        else:
                            P.rect(cx - w * .04, y - h * .44, w * .07, h * .11, R.choice(cols))
                    if lights:
                        glow(c, x, y - h * .6, h * .9, (255, 210, 140), .22)
                        PR.REG.draw(c, "bulb_hanging", x, y - h * .74 + h * .25, h * .25, k=M["k"], lit_=True, t=0)
            for i in range(3):
                x = 300 + i * 800 + R.uniform(-80, 80)
                PR.REG.draw(c, "string_lights", x, 140 + 60 * i % 2, 200, k=M["k"], lit_=lights, t=0)
            for x in (1250, 1700, 2150):
                x += R.uniform(-60, 60)
                PR.REG.draw(c, "plastic_table_round", x, 780, 150, k=M["k"], col=R.choice([(232, 230, 222), (214, 64, 58), (70, 130, 190)]))
                for d in (-1, 1):
                    PR.REG.draw(c, "plastic_chair", x + d * 120, 790, 135, k=M["k"], flip=d > 0, col=R.choice([(214, 64, 58), (60, 120, 190), (236, 190, 60)]))
            SC.REG.draw(c, "noodle_cart", 260, 740, 230, k=M["k"], t=0)
            PR.REG.draw(c, "ice_chest", 470, 760, 80, k=M["k"])
        return [(.35, far), (1.0, mid)]

    # ================================================================ 3. convenience store
    @layout("convenience_store", "ร้านสะดวกซื้อ 24 ชม. (ภายใน)", ["interior", "shop", "store", "city", "modern"], floor=660, interior=True,
            spots=dict(counter=(1500, 700), aisle=(760, 730), fridge=(480, 690), door=(2200, 690), center=(1000, 730)),
            amb={"any": "amb_room_day", "night": "amb_room_night", "horror": "amb_night_dead_silence"})
    def _(M):
        def back(c):
            R = rng("convenience_store", M)
            room(c, M, (236, 236, 230), (224, 224, 218), 660, "plaster")
            P = Pen(c, M["k"], ol=2)
            P.rect(170, 92, 1660, 46, (40, 120, 80), False); P.rect(170, 138, 1660, 12, (236, 120, 40), False)
            P.rect(170, 150, 1660, 10, (214, 50, 44), False)
            for i in range(5):
                PR.REG.draw(c, "drink_fridge", 300 + i * 190, 650, 470, k=M["k"], lit_=True)
            tile_floor(c, M, 660, (226, 226, 220))
            ceiling_lights(c, M, (300, 800, 1300, 1800, 2300), 60, on=M.get("mood") != "horror" or R.random() < .5)
            P.rect(1960, 160, 520, 500, (60, 70, 80))
            glass_pane(c, M, 1980, 180, 230, 470, False); glass_pane(c, M, 2230, 180, 230, 470, False)
            P.rect(1960, 160, 520, 500, None, (120, 124, 128))
            PR.REG.draw(c, "cash_counter", 1550, 700, 190, k=M["k"])
            PR.REG.draw(c, "store_shelf", 1550, 440, 150, k=M["k"], seed=R.randint(1, 50))
        def aisles(c):
            R = rng("convenience_store", M, 3)
            # foreground aisle ends sit at the frame edges so every spot stays clear
            for x in (-60, 2260):
                PR.REG.draw(c, "store_shelf", x, 820, 300, k=M["k"], seed=R.randint(1, 99))
        return [(1.0, back), (1.12, aisles)]

    # ================================================================ 4. old grocery shop (โชห่วย)
    @layout("grocery_shop", "ร้านโชห่วยห้องแถวไม้", ["interior", "shop", "thai", "village", "retro"], floor=660, interior=True,
            spots=dict(counter=(1200, 700), owner=(1350, 690), door=(2150, 700), center=(700, 740), chest=(620, 720)),
            amb={"day": "amb_room_day", "dusk": "amb_room_day", "night": "amb_room_night", "horror": "amb_night_dead_silence", "memory": "amb_room_day"})
    def _(M):
        def back(c):
            R = rng("grocery_shop", M)
            room(c, M, (156, 120, 86), (110, 84, 62), 660, "planks")
            P = Pen(c, M["k"], ol=2)
            for i in range(3):
                x = 220 + i * 520
                for j in range(4):
                    y = 220 + j * 110
                    P.rect(x, y, 470, 10, (96, 66, 44), False)
                    xx = x + 10
                    while xx < x + 450:
                        w_ = R.uniform(22, 50); h_ = R.uniform(40, 90)
                        col = R.choice([(196, 72, 60), (232, 180, 72), (74, 134, 176), (98, 160, 96), (230, 226, 210), (214, 120, 150), (120, 90, 60)])
                        if R.random() < .3:
                            P.rect(xx, y - h_ * .9, w_, h_ * .9, (220, 220, 210), a=.7); P.rect(xx + 3, y - h_ * .5, w_ - 6, h_ * .4, col, False)
                        else:
                            P.rect(xx, y - h_, w_, h_, col, shade=.3)
                        xx += w_ + 4
            for x in range(240, 1700, 120):
                P.line([(x, 120), (x, 120 + R.uniform(110, 190))], (200, 160, 70), 3)
                for q in range(4):
                    P.rect(x - 14, 135 + q * 38, 28, 32, R.choice([(236, 190, 60), (220, 80, 60), (90, 160, 210), (240, 240, 230)]))
            PR.REG.draw(c, "calendar", 1820, 330, 140, k=M["k"])
            PR.REG.draw(c, "ceiling_fan", 900, 160, 160, k=M["k"], on=True, t=0)
            P.rect(1960, 150, 560, 520, (60, 50, 40))
            c.save(); c.rectangle(1960, 150, 560, 520); c.clip()
            vgrad(c, (1960, 150, 2520, 670), [(0, M["sky"][0][1]), (1, M["sky"][-1][1])])
            SC.REG.draw(c, "shophouse", 2240, 640, 400, k=M["k"], silhouette=far_col(M, (100, 96, 90), .4))
            c.restore()
            PR.REG.draw(c, "shop_shutter", 2240, 670, 540, k=M["k"], open_=1.0)
            P.rect(1960, 150, 560, 520, None, (90, 70, 50))
            tile_floor(c, M, 660, (150, 140, 124), step=140)
        def front(c):
            R = rng("grocery_shop", M, 5)
            P = Pen(c, M["k"], ol=2)
            P.rect(900, 600, 640, 210, (130, 92, 60), shade=.4)
            P.rect(880, 590, 680, 20, (160, 120, 80))
            glass_pane(c, M, 940, 640, 560, 120, False)
            for q in range(10):
                fill_ellipse(c, 980 + q * 52, 720, 18, 22, lit(R.choice([(236, 190, 60), (220, 80, 60), (240, 236, 220)]), M["k"]))
            PR.REG.draw(c, "ice_chest", 500, 780, 110, k=M["k"], col=R.choice([(214, 64, 58), (60, 120, 190)]))
            PR.REG.draw(c, "gas_cylinder", 330, 780, 120, k=M["k"]); PR.REG.draw(c, "gas_cylinder", 250, 790, 120, k=M["k"], col=(214, 64, 58))
            PR.REG.draw(c, "plastic_crate", 1700, 800, 90, k=M["k"], n=2)
        return [(1.0, back), (1.1, front)]

    # ================================================================ 5. overpass (สะพานลอย)
    @layout("overpass", "บนสะพานลอยข้ามถนน (เมือง)", ["exterior", "city", "road", "bridge", "modern"], floor=660,
            spots=dict(left=(450, 720), center=(960, 730), right=(1450, 720), stairs=(2150, 700), rail=(960, 660)),
            amb=AMB_CITY)
    def _(M):
        def far(c):
            sky(c, M, 640, seed=31)
            for i, x in enumerate(range(-250, 2750, 170)):
                hh = 260 + (i * 131) % 380
                SC.REG.draw(c, "condo_tower", x, 600, hh, k=M["k"], silhouette=far_col(M, (80, 90, 112), .58))
                if night(M):
                    r = random.Random(i)
                    for _ in range(14):
                        fill_ellipse(c, x + r.uniform(-50, 50), 600 - r.uniform(30, hh * .9), 4, 5, (255, 220, 150), r.uniform(.2, .7))
            SC.REG.draw(c, "billboard", 1700, 560, 300, k=M["k"])
        def mid(c):
            R = rng("overpass", M)
            P = Pen(c, M["k"], ol=2)
            P.rect(X0, 560, X1 - X0, 70, (90, 92, 98), False)
            for i in range(26):
                x = X0 + i * 120 + R.uniform(-30, 30)
                if night(M):
                    fill_ellipse(c, x, 590 + R.uniform(-8, 8), 8, 4, (255, 236, 180) if i % 2 else (255, 80, 60), .9)
                    glow(c, x, 590, 40, (255, 210, 150), .15)
                else:
                    P.rect(x - 26, 575 + R.uniform(-6, 6), 52, 16, R.choice([(200, 60, 50), (230, 230, 226), (60, 100, 160), (40, 40, 44)]), r=5)
            P.rect(X0, 630, X1 - X0, 340, (140, 138, 132), False)
            c.save(); c.rectangle(X0, 630, X1 - X0, 340); c.clip()
            paint_noise(c, (X0, 630, X1, Y1), lit((110, 108, 104), M["k"]), 140, .3, 33, gamma=1.4, ss=.3)
            for d in (.1, .3, .6):
                round_line(c, [(X0, 630 + 340 * d * d), (X1, 630 + 340 * d * d)], lit((120, 118, 112), M["k"]), 2, .6)
            c.restore()
            P.rect(X0, 596, X1 - X0, 12, (176, 180, 184))
            for x in range(X0, X1, 46):
                P.line([(x, 608), (x, 650)], (160, 164, 170), 4)
            P.rect(X0, 646, X1 - X0, 8, (120, 124, 130), False)
            for x in (100, 1100, 2100):
                PR.REG.draw(c, "street_lamp", x, 650, 470, k=M["k"], lit_=M["lights"], t=0)
            P.poly([(2000, 650), (2400, 650), (2700, 960), (2200, 960)], (150, 148, 140))
            for j in range(9):
                yy = 660 + j * 34
                P.line([(2005 + j * 28, yy), (2405 + j * 33, yy)], (110, 108, 102), 3)
            if R.random() < .6:
                PR.REG.draw(c, "trash_bin", 1650, 700, 80, k=M["k"])
            # covered walkway: green metal roof on square columns, like Bangkok footbridges
            rc = R.choice([(60, 120, 90), (60, 96, 140), (150, 60, 50)])
            for x in range(X0 + 100, X1, 620):
                P.rect(x - 14, 120, 28, 540, (176, 180, 184), shade=.4)
            P.poly([(X0, 60), (X1, 60), (X1, 120), (X0, 120)], rc, shade=.4)
            for x in range(X0, X1, 40):
                P.line([(x, 62), (x, 118)], shade(rc, .75), 2)
            P.rect(X0, 118, X1 - X0, 10, shade(rc, .6), False)
            if night(M):
                for x in range(X0 + 400, X1, 620):
                    fill_ellipse(c, x, 132, 60, 6, (250, 250, 236)); glow(c, x, 200, 280, (230, 240, 255), .14)
            crowd(c, M, 650, R.randint(0, 3), 300, R, 1300, 1900, .0)
        def fg(c):
            P = Pen(c, M["k"], ol=2)
            P.rect(X0, 880, X1 - X0, 14, (176, 180, 184))
            for x in range(X0, X1, 52):
                P.line([(x, 894), (x, Y1)], (150, 154, 160), 5)
        return [(.3, far), (1.0, mid), (1.2, fg)]

    # ================================================================ 6. train platform (one-point)
    @layout("train_platform", "ชานชาลาสถานีรถไฟ (มุมลึก)", ["exterior", "station", "train", "travel", "one-point", "thai"], floor=660,
            spots=dict(left=(560, 720), center=(880, 730), edge=(1180, 720), bench=(300, 705), far=(1200, 600)),
            amb={"day": "amb_city_day", "dusk": "amb_evening_insects", "night": "amb_crickets_night", "horror": "amb_night_dead_silence", "memory": "amb_city_day"})
    def _(M):
        V = Persp(1350, 470)
        EDGE = .06
        def far(c):
            sky(c, M, 620, seed=41)
            art.ridge(c, M, 500, 140, 41)
            treeline(c, M, 500, 90, 43, .66)
        def mid(c):
            R = rng("train_platform", M)
            P = Pen(c, M["k"], ol=1.6)
            lights = night(M)
            zf = 30
            ground(c, M, 480, (110, 104, 92), 75)
            # track bed, sleepers and rails
            P.poly(V.floor(EDGE, 2.4, .6, zf, V.hc + .3), (96, 86, 76), False)
            z = .8
            while z < zf:
                P.poly(V.floor(.2, .9, z, z + .06, V.hc + .3), (84, 62, 46), False); z *= 1.12
            for X in (.32, .78, 1.4, 1.86):
                P.line([V.p(X, V.hc + .28, .6), V.p(X, V.hc + .28, zf)], (176, 180, 186), 4)
            # train waiting on the far track, side plane facing the platform
            col = R.choice([(60, 90, 150), (200, 70, 56), (220, 214, 200)])
            z0, z1 = R.uniform(2.6, 4.5), zf
            P.poly(V.wall(1.25, z0, z1, V.hc + .2, -.75), col, False, shade=.3)
            P.poly(V.wall(1.25, z0, z1, -.05, -.18), (236, 232, 220), False)
            P.poly(V.front(1.25, 2.0, V.hc + .2, -.75, z0), shade(col, .8))
            zz = z0 + .2
            while zz < z1 - .3:
                P.poly(V.wall(1.25, zz, zz + .32, -.24, -.6), (255, 220, 160) if lights else (130, 160, 180)); zz += .45
            # platform surface, tactile strip and yellow line
            P.poly(V.floor(-2.6, EDGE, .55, zf), (180, 172, 156), False)
            c.save(); c.new_path(); V.path(c, V.floor(-2.6, EDGE, .55, zf)); c.clip()
            paint_noise(c, (X0, V.vy, X1, Y1), lit((150, 142, 126), M["k"]), 150, .25, 45, gamma=1.4, ss=.3)
            c.restore()
            P.poly(V.floor(EDGE - .1, EDGE - .06, .6, zf), (236, 200, 60), False)
            P.poly(V.wall(EDGE, .6, zf, V.hc, V.hc + .3), (150, 146, 136), False)
            # roof and pillars
            P.poly(V.floor(-2.6, .3, .5, zf, -.98), (150, 60, 48), False)
            z = 1.0
            while z < zf:
                P.line([V.p(-2.6, -.98, z), V.p(.3, -.98, z)], (120, 46, 38), max(1, V.size(.012, z))); z *= 1.25
            P.poly(V.wall(.3, .5, zf, -.98, -.86), (110, 40, 34), False)
            for z in (1.3, 2.6, 4.2, 6.4, 9.5, 14, 21):
                for X in (-1.1, EDGE - .22):
                    a_, b_ = V.p(X, V.hc, z), V.p(X, -.98, z)
                    w_ = max(2, V.size(.07, z))
                    P.rect(a_[0] - w_ / 2, b_[1], w_, a_[1] - b_[1], (120, 70, 50), shade=.4)
                if lights:
                    lp = V.p(-.5, -.9, z)
                    fill_ellipse(c, lp[0], lp[1], V.size(.12, z), V.size(.015, z), (255, 250, 230))
                    glow(c, lp[0], lp[1] + V.size(.4, z), V.size(.9, z), (255, 226, 170), .16)
            sg = V.front(-.65, -.05, -.86, -.68, 3.2)
            P.poly(sg, (240, 236, 224)); P.poly(V.front(-.62, -.08, -.84, -.70, 3.2), (40, 90, 140), False)
            for q in range(3):
                P.poly(V.front(-.58 + q * .17, -.47 + q * .17, -.79, -.75, 3.2), (240, 236, 224), False)
            cx, cy = V.p(-.35, -.55, 3.2)
            PR.REG.draw(c, "wall_clock", cx, cy, V.size(.18, 3.2), k=M["k"], time_=R.choice([420, 610, 1050]))
            bx, by = V.p(-1.4, V.hc, 2.05)
            PR.REG.draw(c, "metal_bench", bx, by, V.size(.24, 2.05), k=M["k"])
            if R.random() < .6:
                vx_, vy_ = V.p(-1.55, V.hc, 2.6)
                PR.REG.draw(c, "vending_machine", vx_, vy_, V.size(.48, 2.6), k=M["k"], lit_=lights or M["lights"])
            crowd(c, M, V.p(0, V.hc, 9)[1], R.randint(2, 6), V.size(.42, 9), R, V.p(-1.0, 0, 9)[0], V.p(-.1, 0, 9)[0], .35)
        return [(.3, far), (1.0, mid)]

    # ================================================================ 7. canal with houses (one-point waterway)
    @layout("canal_houses", "คลองบ้านริมน้ำ (เรือหางยาว ท่าน้ำ)", ["exterior", "river", "canal", "water", "thai", "village", "one-point"], floor=660,
            spots=dict(pier_left=(360, 715), pier_right=(1640, 715), boat=(1000, 790), far=(1000, 600), center=(560, 730)),
            amb={"any": "amb_waves", "day": "amb_birds_day", "night": "amb_crickets_night"})
    def _(M):
        V = Persp(1000, 470)
        WL = V.hc + .14
        def far(c):
            sky(c, M, 620, seed=51)
            treeline(c, M, 500, 130, 53, .6, kinds=("tree_coconut", "tree_round", "tree_mango"))
        def mid(c):
            R = rng("canal_houses", M)
            P = Pen(c, M["k"], ol=1.6)
            lights = night(M)
            zf = 28
            g = cairo.LinearGradient(0, V.vy, 0, Y1)
            g.add_color_stop_rgba(0, *C(mix(lit((70, 110, 100), M["k"]), M["sky"][-1][1], .55)))
            g.add_color_stop_rgba(1, *C(lit((40, 74, 70), M["k"])))
            c.rectangle(X0, V.vy, X1 - X0, Y1 - V.vy); c.set_source(g); c.fill()
            art.waterlight(c, M, V.vy + 6, Y1, V.vx, 52)
            for side in (-1, 1):
                P.poly(V.wall(side * 1.0, .6, zf, WL, V.hc - .02), (110, 96, 70), False)
            # stilt houses along both banks, far to near (stage flats placed in perspective)
            for side in (-1, 1):
                zs, z = [], 2.2
                while z < zf:
                    zs.append(z); z *= R.uniform(1.3, 1.45)
                for z in reversed(zs):
                    X = side * R.uniform(1.25, 1.45)
                    x_, y_ = V.p(X, V.hc, z)
                    art.stilt_home(c, M, x_, y_, V.size(1.05, z), lights and R.random() < .6)
                    for q in range(5):
                        px = V.p(X + side * (-.4 + q * .2), WL, z)
                        P.line([(px[0], y_), px], (78, 60, 44), max(1.5, V.size(.03, z)))
                    if R.random() < .5:
                        PR.REG.draw(c, "potted_plants_row", x_ - side * V.size(.35, z), y_, V.size(.12, z), k=M["k"], seed=R.randint(1, 50))
            # near piers (ท่าน้ำ) where actors stand
            for side in (-1, 1):
                q = V.floor(side * .62, side * 1.4, 1.5, 2.8)
                P.poly(q, (150, 112, 74))
                for k_ in range(6):
                    X = side * (.66 + k_ * .13)
                    P.line([V.p(X, V.hc, 1.5), V.p(X, V.hc, 2.8)], (120, 88, 58), 2)
                for z in (1.55, 2.75):
                    for X in (side * .64, side * 1.38):
                        a_ = V.p(X, V.hc, z); b_ = V.p(X, WL + .05, z)
                        P.line([a_, b_], (88, 66, 46), max(2, V.size(.04, z)))
                P.poly(V.wall(side * .62, 1.5, 2.8, V.hc, V.hc + .04), (110, 80, 54), False)
            for i in range(16):
                z = R.uniform(1.8, 14); X = R.uniform(-.7, .7)
                if abs(X) > .25:
                    x_, y_ = V.p(X, WL, z)
                    SC.REG.draw(c, "water_hyacinth", x_, y_, V.size(.08, z), k=M["k"])
            bx, by = V.p(R.uniform(-.15, .15), WL + .02, 2.3)
            PR.REG.draw(c, "longtail_boat", bx, by, V.size(.4, 2.3), k=M["k"], t=0, bob=False, flip=R.random() < .5,
                        col=R.choice([(122, 84, 56), (60, 110, 140), (150, 60, 50)]))
            if lights:
                for side in (-1, 1):
                    lx, ly = V.p(side * .9, -.4, 2.6)
                    PR.REG.draw(c, "bulb_hanging", lx, ly, V.size(.3, 2.6), k=M["k"], lit_=True, t=0)
        return [(.3, far), (1.0, mid)]

    # ================================================================ 8. rooftop
    @layout("rooftop", "ดาดฟ้าตึกกลางเมือง", ["exterior", "city", "rooftop", "modern", "sky"], floor=660,
            spots=dict(left=(450, 720), center=(960, 730), right=(1450, 720), edge=(1200, 650), tank=(1900, 700)),
            amb={"any": "amb_wind_soft", "night": "amb_city_night"})
    def _(M):
        def far(c):
            sky(c, M, 700, seed=61)
            for layer, (base, amt, hh, step) in enumerate(((560, .72, 300, 120), (590, .55, 420, 190))):
                r = random.Random(61 + layer)
                for x in range(-300, 2800, step):
                    h_ = hh * r.uniform(.5, 1.2)
                    SC.REG.draw(c, "condo_tower", x + r.uniform(-30, 30), base, h_, k=M["k"], silhouette=far_col(M, (80, 90, 112), amt))
                    if night(M):
                        for _ in range(10):
                            fill_ellipse(c, x + r.uniform(-40, 40), base - r.uniform(20, h_ * .9), 3, 4, (255, 220, 150), r.uniform(.2, .8))
        def mid(c):
            R = rng("rooftop", M)
            P = Pen(c, M["k"], ol=2)
            P.rect(X0, 600, X1 - X0, Y1 - 600, (168, 164, 156), False)
            c.save(); c.rectangle(X0, 600, X1 - X0, Y1 - 600); c.clip()
            paint_noise(c, (X0, 600, X1, Y1), lit((130, 126, 118), M["k"]), 140, .35, 63, gamma=1.3, ss=.3)
            for i in range(3):
                fill_ellipse(c, R.uniform(200, 2200), R.uniform(720, 900), R.uniform(80, 160), R.uniform(10, 20), lit(M["sky"][-1][1], (1, 1, 1)), .35)
            c.restore()
            P.rect(X0, 560, X1 - X0, 60, (190, 186, 176))
            P.rect(X0, 552, X1 - X0, 12, (210, 206, 196))
            for x in range(X0, X1, 160):
                P.line([(x, 564), (x, 618)], (160, 156, 148), 2)
            PR.REG.draw(c, "water_tank_roof", 1560, 690, 330, k=M["k"], col=R.choice([(70, 120, 170), (220, 220, 214)]))
            PR.REG.draw(c, "water_tank_roof", 1800, 680, 290, k=M["k"])
            for x in (90, 260):
                PR.REG.draw(c, "ac_outdoor", x, 700, 110, k=M["k"], t=0)
            PR.REG.draw(c, "laundry_rack", 640 + R.uniform(-120, 120), 690, 200, k=M["k"], seed=R.randint(1, 50))
            if M.get("seed", 0) % 3 != 2:
                PR.REG.draw(c, "plastic_table_round", 1150, 740, 130, k=M["k"])
                for d in (-1, 1):
                    PR.REG.draw(c, "plastic_chair", 1150 + d * 110, 748, 120, k=M["k"], flip=d > 0)
            PR.REG.draw(c, "potted_plants_row", 380, 620, 90, k=M["k"], seed=R.randint(1, 40))
            P.line([(1320, 560), (1320, 300)], (120, 124, 130), 5)
            for y in (320, 360, 400):
                P.line([(1280, y), (1360, y)], (120, 124, 130), 3)
            if night(M):
                glow(c, 1320, 300, 30, (255, 60, 50), .6); fill_ellipse(c, 1320, 300, 5, 5, (255, 80, 70))
                PR.REG.draw(c, "string_lights", 900, 260, 180, k=M["k"], lit_=True, t=0)
            P.rect(2000, 360, 300, 320, (170, 166, 156)); P.rect(2080, 440, 120, 240, (90, 80, 70))
            P.poly([(1980, 360), (2320, 360), (2300, 330), (2000, 330)], (140, 136, 128))
        return [(.25, far), (1.0, mid)]

    # ================================================================ 9. temple interior
    @layout("temple_hall_inside", "ภายในวิหาร (เสาแดง พระประธาน มุมลึก)", ["interior", "temple", "thai", "spiritual", "one-point"], floor=660,
            interior=True, spots=dict(aisle=(960, 740), left=(560, 720), right=(1380, 720), altar=(960, 600), kneel=(960, 700)),
            amb={"any": "amb_room_day", "night": "amb_room_night", "horror": "amb_night_dead_silence"})
    def _(M):
        vx, vy = 960, 380
        def back(c):
            R = rng("temple_hall_inside", M)
            P = Pen(c, M["k"], ol=2)
            vgrad(c, (X0, Y0, X1, Y1), [(0, lit((120, 40, 34), M["k"])), (.6, lit((150, 60, 44), M["k"])), (1, lit((90, 30, 26), M["k"]))])
            P.rect(700, 200, 520, 380, (90, 30, 28), False)
            P.rect(720, 220, 480, 340, (160, 110, 50), False)
            for i in range(9):
                for j in range(6):
                    fill_ellipse(c, 750 + i * 55, 250 + j * 55, 6, 6, lit((240, 200, 110), M["k"]), .6)
            SC.REG.draw(c, "buddha_statue", 960, 600, 360, k=M["k"])
            glow(c, 960, 420, 360, (255, 210, 120), .3)
            P.rect(760, 600, 400, 60, (150, 40, 36)); P.rect(740, 590, 440, 14, (220, 170, 70))
            for x in (800, 1120):
                PR.REG.draw(c, "candle_group", x, 600, 60, k=M["k"], t=0)
            PR.REG.draw(c, "garland", 960, 600, 60, k=M["k"])
            tile_floor(c, M, 600, (160, 120, 80), vx=vx, step=150)
            P.poly([(vx - 120, 600), (vx + 120, 600), (vx + 520, Y1), (vx - 520, Y1)], (170, 40, 40), False)
            P.poly([(vx - 120, 600), (vx - 112, 600), (vx - 500, Y1), (vx - 520, Y1)], (230, 180, 70), False)
            P.poly([(vx + 120, 600), (vx + 112, 600), (vx + 500, Y1), (vx + 520, Y1)], (230, 180, 70), False)
            for side in (-1, 1):
                for d in range(5, -1, -1):
                    s = 1 / (1 + d * .5)
                    x = vx + side * (300 + 900 * s); top = vy - 40 - (vy + 160) * s; yb = 600 + (760 - 600) * s
                    if d % 2 == 1:
                        glass_pane(c, M, x + side * 120 * s - 60 * s, top + 160 * s, 120 * s, 260 * s, False)
                        light_shafts(c, M, x + side * 120 * s - 60 * s, top + 160 * s, 120 * s, 600 * s, 2, .05)
                    P.rect(x - 30 * s, top, 60 * s, yb - top, (180, 50, 40), shade=.5)
                    P.rect(x - 34 * s, top + 30 * s, 68 * s, 22 * s, (230, 180, 70), False)
                    P.rect(x - 38 * s, yb - 30 * s, 76 * s, 30 * s, (210, 160, 70))
                    for q in range(4):
                        P.line([(x - 26 * s, top + (80 + q * 40) * s), (x + 26 * s, top + (100 + q * 40) * s)], (230, 180, 70), 3 * s)
            P.poly([(X0, Y0), (X1, Y0), (vx + 600, vy - 220), (vx - 600, vy - 220)], (100, 30, 28), False)
            for j in range(6):
                d = j / 5
                P.line([(X0 + (vx - 600 - X0) * d, Y0 + (vy - 220 - Y0) * d), (X1 + (vx + 600 - X1) * d, Y0 + (vy - 220 - Y0) * d)], (200, 150, 70), 3)
        return [(1.0, back)]

    # ================================================================ 10. funeral sala
    @layout("funeral_sala", "ศาลาสวดอภิธรรม (งานศพ)", ["exterior", "temple", "funeral", "thai", "spiritual", "horror"], floor=660,
            spots=dict(coffin=(960, 620), left=(450, 740), right=(1470, 740), chairs=(960, 780), monks=(1600, 660)),
            amb={"any": "amb_room_night", "day": "amb_room_day", "horror": "amb_night_dead_silence"})
    def _(M):
        def back(c):
            R = rng("funeral_sala", M)
            sky(c, M, 520, seed=71)
            treeline(c, M, 480, 120, 73, .6, kinds=("tree_round", "tree_frangipani", "tree_dark"))
            P = Pen(c, M["k"], ol=2)
            P.rect(X0, 500, X1 - X0, Y1 - 500, (190, 180, 160), False)
            tile_floor(c, M, 560, (200, 194, 180), step=130)
            P.rect(200, 180, 1520, 400, (236, 234, 226))
            for i in range(14):
                x = 200 + i * 109
                P.poly([(x, 180), (x + 109, 180), (x + 54, 260)], (30, 30, 34) if i % 2 else (240, 240, 236))
            for i in range(20):
                P.line([(200 + i * 76, 260), (200 + i * 76, 580)], (220, 218, 210), 2)
            P.rect(680, 520, 560, 70, (230, 220, 200))
            PR.REG.draw(c, "coffin_flowers", 960, 610, 240, k=M["k"])
            PR.REG.draw(c, "funeral_portrait", 960, 430, 230, k=M["k"])
            for x in (790, 1130):
                PR.REG.draw(c, "candle_group", x, 520, 60, k=M["k"], t=0)
            for side in (-1, 1):
                for i in range(R.randint(3, 4)):
                    x = 960 + side * (440 + i * 135)
                    PR.REG.draw(c, "funeral_wreath", x, 610, 250, k=M["k"], col=R.choice([(236, 236, 230), (240, 220, 120), (230, 200, 220)]),
                                accent=R.choice([(240, 200, 70), (200, 60, 70), (120, 160, 210)]))
            P.poly([(X0, 120), (X1, 120), (X1, 60), (1200, -100), (X0, 60)], (130, 50, 40))
            for x in (60, 1860):
                P.rect(x - 30, 120, 60, 560, (230, 224, 210), shade=.4)
            ceiling_lights(c, M, (400, 960, 1520), 150, on=M["lights"] or M.get("mood") == "horror")
        def chairs(c):
            R = rng("funeral_sala", M, 9)
            for row in range(2):
                for i in range(6):
                    x = 260 + i * 290 + row * 140
                    PR.REG.draw(c, "plastic_chair", x, 890 + row * 80, 125 + row * 20, k=M["k"], col=(236, 236, 230))
        return [(1.0, back), (1.15, chairs)]

    # ================================================================ 11. hospital ward
    @layout("hospital_ward", "หอผู้ป่วยรวม (เตียงเรียง ม่านกั้น)", ["interior", "hospital", "modern"], floor=660, interior=True,
            spots=dict(bed1=(500, 720), bed2=(1150, 720), bed3=(1800, 720), aisle=(820, 780), door=(2300, 690)),
            amb={"any": "amb_hospital", "horror": "amb_night_dead_silence"})
    def _(M):
        def back(c):
            R = rng("hospital_ward", M)
            room(c, M, (210, 222, 218), (196, 204, 202), 660, "plaster")
            P = Pen(c, M["k"], ol=2)
            P.rect(X0, 430, X1 - X0, 16, (110, 170, 160), False)
            for x in (260, 900, 1540):
                window(c, M, x, 170, 300, 220, shutters=False)
            tile_floor(c, M, 660, (204, 210, 206), step=150)
            ceiling_lights(c, M, (300, 900, 1500, 2100), 60, on=M.get("mood") != "horror")
            for i, x in enumerate((500, 1150, 1800)):
                if R.random() < .7:
                    PR.REG.draw(c, "bed_curtain_screen", x - 300, 700, 300, k=M["k"], t=0, col=R.choice([(150, 196, 190), (190, 200, 220), (220, 200, 200)]))
            for i, x in enumerate((500, 1150, 1800)):
                PR.REG.draw(c, "hospital_bed", x, 730, 200, k=M["k"])
                PR.REG.draw(c, "iv_stand", x + 190, 730, 290, k=M["k"])
            PR.REG.draw(c, "wheelchair", 2150, 740, 160, k=M["k"])
            PR.REG.draw(c, "door_wood", 2400, 660, 430, k=M["k"], col=(190, 196, 200))
        return [(1.0, back)]

    # ================================================================ 12. attic
    @layout("attic", "ห้องใต้หลังคา (คานเอียง หน้าต่างกลม)", ["interior", "house", "horror", "mystery", "abandoned"], floor=660, interior=True,
            spots=dict(center=(960, 730), window=(960, 660), boxes=(1600, 720), trunk=(450, 720)),
            amb={"any": "amb_room_night", "day": "amb_room_day", "horror": "amb_night_dead_silence"})
    def _(M):
        def back(c):
            R = rng("attic", M)
            P = Pen(c, M["k"], ol=2)
            src(c, lit((60, 44, 34), M["k"])); c.paint()
            P.poly([(X0, 760), (960, -120), (X1, 760)], (120, 90, 64), False)
            for i in range(-12, 13):
                x = 960 + i * 150
                P.line([(960, -120), (960 + i * 260, 760)], (84, 60, 42), 14)
            for j in range(1, 7):
                d = j / 7
                P.line([(960 - 1300 * d, -120 + 880 * d), (960 + 1300 * d, -120 + 880 * d)], (100, 72, 50), 6)
            c.save(); c.translate(960, 330)
            vgrad(c, (-130, -130, 130, 130), [(0, M["sky"][0][1]), (1, M["sky"][-1][1])])
            c.restore()
            c.save(); c.arc(960, 330, 130, 0, TAU); c.clip()
            vgrad(c, (830, 200, 1090, 460), [(0, M["sky"][0][1]), (1, M["sky"][-1][1])])
            if M["celestial"] in ("moon", "moon_dim"):
                fill_ellipse(c, 1010, 290, 26, 26, (236, 238, 228))
            c.restore()
            c.arc(960, 330, 130, 0, TAU); src(c, lit((70, 50, 36), M["k"])); c.set_line_width(22); c.stroke()
            P.line([(830, 330), (1090, 330)], (70, 50, 36), 10); P.line([(960, 200), (960, 460)], (70, 50, 36), 10)
            c.move_to(900, 300); c.line_to(1020, 300); c.line_to(1400, 960); c.line_to(600, 960); c.close_path()
            src(c, mix(M["sky"][-1][1], (255, 255, 255), .4), .08); c.fill()
            c.rectangle(X0, 660, X1 - X0, Y1 - 660); src(c, lit((96, 70, 50), M["k"])); c.fill()
            for x in range(X0, X1, 70):
                round_line(c, [(x, 660), (960 + (x - 960) * 1.8, Y1)], lit((70, 50, 36), M["k"]), 2, .7)
            for (x, y, w, h) in ((1500, 720, 220, 150), (1680, 720, 180, 220), (1580, 580, 160, 130), (2000, 700, 260, 180)):
                x += R.uniform(-30, 30)
                PR.REG.draw(c, "cardboard_box", x, y, h, k=M["k"])
            P.rect(300, 600, 300, 130, (90, 60, 40), shade=.5, r=10)
            P.rect(300, 600, 300, 20, (70, 46, 30), False)
            for x in (330, 570): P.rect(x - 6, 600, 12, 130, (170, 140, 70), False)
            SC.REG.draw(c, "cobweb", 300, 300, 260, k=M["k"]); SC.REG.draw(c, "cobweb", 1640, 280, 240, k=M["k"], flip=True)
            if R.random() < .6:
                PR.REG.draw(c, "doll_creepy", 700, 720, 80, k=M["k"])
            PR.REG.draw(c, "mirror_round", 2300, 700, 300, k=M["k"])
            vgrad(c, (X0, Y0, X1, Y1), [(0, (0, 0, 0), .35), (.5, (0, 0, 0), 0), (1, (0, 0, 0), .3)])
        return [(1.0, back)]

    # ================================================================ 13. thai bathroom
    @layout("thai_bathroom", "ห้องน้ำบ้าน (โอ่ง ขัน กระเบื้อง)", ["interior", "house", "bathroom", "thai", "horror"], floor=660, interior=True,
            spots=dict(mirror=(1300, 690), jar=(600, 700), center=(960, 730), door=(1950, 690)),
            amb={"any": "amb_room_night", "day": "amb_room_day", "horror": "amb_night_dead_silence"})
    def _(M):
        def back(c):
            R = rng("thai_bathroom", M)
            room(c, M, (210, 220, 214), (150, 170, 176), 660, "tiles")
            P = Pen(c, M["k"], ol=2)
            tc = R.choice([(80, 140, 170), (90, 150, 120), (190, 120, 120)])
            for x in range(X0, X1, 60):
                for y in range(420, 660, 60):
                    P.rect(x, y, 58, 58, mix(tc, (255, 255, 255), .1 * ((x // 60 + y // 60) % 2)), False)
            P.rect(X0, 410, X1 - X0, 12, shade(tc, .7), False)
            tile_floor(c, M, 660, (120, 140, 150), step=90)
            P.rect(880, 140, 200, 120, (60, 70, 80)); glass_pane(c, M, 890, 150, 180, 100, False)
            for x in range(900, 1070, 30): P.line([(x, 150), (x + 20, 250)], (200, 210, 214), 3)
            PR.REG.draw(c, "water_jar", 560, 700, 230, k=M["k"])
            P.ell(700, 690, 40, 12, (230, 90, 80)); P.rect(735, 680, 50, 8, (230, 90, 80), False)
            PR.REG.draw(c, "wash_basin", 1300, 690, 330, k=M["k"])
            PR.REG.draw(c, "toilet_bowl", 1640, 700, 200, k=M["k"])
            PR.REG.draw(c, "bucket", 900, 720, 80, k=M["k"])
            P.line([(1780, 330), (2020, 330)], (190, 196, 200), 6)
            P.poly([(1820, 330), (1940, 330), (1930, 520), (1830, 520)], R.choice([(230, 120, 120), (120, 170, 210), (240, 220, 140)]))
            PR.REG.draw(c, "bulb_hanging", 1200, 120, 150, k=M["k"], lit_=night(M), t=0)
            PR.REG.draw(c, "door_wood", 2150, 660, 430, k=M["k"], col=(130, 150, 160))
        return [(1.0, back)]

    # ================================================================ 14. gas station
    @layout("roadside_gas_station", "ปั๊มน้ำมันริมทาง (หลังคาไฟสว่าง)", ["exterior", "road", "gas_station", "travel", "modern"], floor=670,
            spots=dict(pump1=(520, 720), pump2=(1000, 720), shop=(1700, 700), road=(960, 860), center=(760, 740)),
            amb={"any": "amb_city_night", "day": "amb_city_day", "horror": "amb_night_dead_silence"})
    def _(M):
        def far(c):
            sky(c, M, 640, seed=81)
            art.ridge(c, M, 560, 160, 81)
            treeline(c, M, 560, 120, 83, .7)
        def mid(c):
            R = rng("roadside_gas_station", M)
            P = Pen(c, M["k"], ol=2)
            lights = night(M) or M["lights"]
            ground(c, M, 560, (130, 130, 128), 85)
            P.rect(X0, 800, X1 - X0, 170, (60, 62, 66), False)
            for x in range(X0, X1, 220): P.rect(x, 880, 110, 10, (230, 220, 160), False)
            col = R.choice([(40, 120, 80), (214, 60, 52), (40, 90, 160)])
            P.rect(1450, 400, 620, 290, (236, 236, 230), shade=.2)
            P.rect(1450, 380, 620, 44, col)
            glass_pane(c, M, 1480, 450, 360, 220, lights, warm=(240, 250, 255))
            for q in range(4):
                PR.REG.draw(c, "store_shelf", 1530 + q * 85, 668, 120, k=M["k"], seed=q + R.randint(1, 9))
            P.rect(1870, 460, 160, 230, (90, 100, 110)); P.rect(1880, 470, 140, 210, mix(M["sky"][-1][1], (60, 80, 96), .5), False)
            PR.REG.draw(c, "ice_chest", 1950, 700, 70, k=M["k"])
            for x in (220, 1300):
                P.rect(x - 20, 250, 40, 440, (220, 220, 216), shade=.3)
            P.rect(60, 200, 1380, 60, col, shade=.4)
            P.rect(60, 256, 1380, 14, (236, 236, 230), False)
            if lights:
                for x in range(160, 1400, 180):
                    fill_ellipse(c, x, 272, 46, 6, (250, 250, 240))
                c.move_to(60, 270); c.line_to(1440, 270); c.line_to(1640, 800); c.line_to(-140, 800); c.close_path()
                src(c, (255, 250, 230), .1); c.fill()
                glow(c, 1660, 560, 400, (230, 245, 255), .18)
            P.rect(340, 690, 860, 26, (180, 180, 176))
            for x in (520, 1000):
                PR.REG.draw(c, "gas_pump", x, 700, 220, k=M["k"], col=col)
            P.line([(2250, 680), (2250, 200)], (170, 170, 176), 10)
            P.rect(2170, 120, 160, 200, col); P.rect(2190, 140, 120, 60, (240, 240, 230), False)
            for q in range(3): P.rect(2190, 210 + q * 34, 120, 24, (30, 30, 34), False)
            if R.random() < .75:
                # Parked between the pump islands and the shop, not on the center/
                # pump/road marks (x=760/520/1000/960).
                PR.REG.draw(c, R.choice(["pickup_truck", "car_sedan", "van_passenger", "taxi_car"]), 1250, 760, 160, k=M["k"], lights=lights,
                            flip=R.random() < .5)
        return [(.3, far), (1.0, mid)]

    # ================================================================ 15. bus interior
    @layout("bus_interior", "ในรถเมล์ (ที่นั่ง ราวจับ หน้าต่าง)", ["interior", "bus", "travel", "city", "transport"], floor=680, interior=True,
            spots=dict(seat1=(430, 690), seat2=(1270, 690), stand=(960, 740), aisle=(700, 760), driver=(2200, 690)),
            amb={"any": "amb_city_day", "night": "amb_city_night", "horror": "amb_night_dead_silence"})
    def _(M):
        def outside(c):
            sky(c, M, 520, seed=91)
            for i, x in enumerate(range(-300, 2800, 210)):
                SC.REG.draw(c, "shophouse" if i % 2 else "condo_tower", x, 500, 260 + (i * 71) % 180, k=M["k"],
                            silhouette=far_col(M, (90, 96, 110), .4))
        def body(c):
            R = rng("bus_interior", M)
            P = Pen(c, M["k"], ol=2)
            bc = R.choice([(214, 70, 56), (60, 110, 170), (236, 190, 60)])
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            c.rectangle(X0, Y0, X1 - X0, Y1 - Y0)
            for x in range(X0 + 60, X1 - 200, 420):
                c.rectangle(x, 170, 360, 260)
            src(c, lit((220, 216, 204), M["k"])); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
            for x in range(X0 + 60, X1 - 200, 420):
                P.rect(x, 170, 360, 260, None, (120, 124, 130))
                P.line([(x, 290), (x + 360, 290)], (150, 154, 160), 6)
                c.move_to(x + 40, 430); c.line_to(x + 150, 170); c.line_to(x + 190, 170); c.line_to(x + 80, 430); c.close_path()
                src(c, (255, 255, 255), .08); c.fill()
            P.rect(X0, 430, X1 - X0, 70, bc, False)
            P.rect(X0, 30, X1 - X0, 40, (200, 196, 186), False)
            P.line([(X0, 100), (X1, 100)], (180, 184, 190), 8)
            for x in range(X0 + 80, X1, 160):
                sw = R.uniform(-.06, .06)
                P.line([(x, 100), (x + sw * 100, 160)], (60, 60, 64), 3)
                c.arc(x + sw * 100, 178, 18, 0, TAU); src(c, lit((236, 236, 230), M["k"])); c.set_line_width(6); c.stroke()
            c.rectangle(X0, 680, X1 - X0, Y1 - 680); src(c, lit((90, 92, 96), M["k"])); c.fill()
            for x in range(X0, X1, 60):
                round_line(c, [(x, 680), (x + (x - 1000) * .3, Y1)], lit((70, 72, 76), M["k"]), 3, .6)
            ceiling_lights(c, M, (300, 1000, 1700), 40, on=night(M))
        def seats(c):
            R = rng("bus_interior", M, 2)
            P = Pen(c, M["k"], ol=2)
            sc = R.choice([(70, 100, 150), (150, 60, 56), (90, 120, 90), (200, 120, 60)])
            # forward-facing seats in profile: cushion, tall back, grab handle, metal frame
            for x in range(X0 + 40, X1 - 200, 280):
                P.line([(x + 30, 620), (x + 30, 690)], (120, 124, 130), 7); P.line([(x + 150, 620), (x + 150, 690)], (120, 124, 130), 7)
                P.line([(x + 10, 690), (x + 170, 690)], (120, 124, 130), 6)
                P.poly([(x + 150, 610), (x + 176, 380), (x + 214, 384), (x + 196, 620)], sc, shade=.5)
                P.rect(x, 586, 200, 40, sc, shade=.5, r=14)
                P.rect(x + 170, 360, 50, 22, (210, 212, 214), r=10)
            for x in (180, 1360, 2350):
                P.line([(x, 100), (x, 690)], (190, 194, 200), 10)
        return [(.2, outside), (1.0, body), (1.0, seats)]
    # ================================================================ 16. office
    @layout("office_floor", "ออฟฟิศชั้นสูง (โต๊ะทำงาน วิวเมือง)", ["interior", "office", "city", "modern", "work"], floor=660, interior=True,
            spots=dict(desk1=(520, 720), desk2=(1200, 720), window=(960, 660), door=(2200, 690), center=(900, 740)),
            amb={"any": "amb_room_day", "night": "amb_room_night", "horror": "amb_night_dead_silence"})
    def _(M):
        def back(c):
            R = rng("office_floor", M)
            P = Pen(c, M["k"], ol=2)
            src(c, lit((200, 204, 206), M["k"])); c.paint()
            c.save(); c.rectangle(170, 90, 1660, 520); c.clip()
            sky(c, M, 620, seed=93)
            for x in range(-200, 2600, 140):
                r = random.Random(x)
                h_ = r.uniform(200, 500)
                SC.REG.draw(c, "condo_tower", x, 640, h_, k=M["k"], silhouette=far_col(M, (80, 90, 112), .5))
                if night(M):
                    for _ in range(8):
                        fill_ellipse(c, x + r.uniform(-40, 40), 640 - r.uniform(20, h_ * .9), 3, 4, (255, 220, 150), r.uniform(.2, .8))
            c.restore()
            for x in range(170, 1840, 332):
                P.rect(x - 6, 90, 12, 520, (150, 154, 160), False)
            P.rect(170, 84, 1660, 12, (150, 154, 160), False); P.rect(170, 604, 1660, 12, (150, 154, 160), False)
            for edge, corner in ((X0, 170), (X1, 1830)):
                P.poly([(edge, Y0), (corner, 84), (corner, 660), (edge, 820)], (196, 200, 202), False)
            P.poly([(X0, Y0), (X1, Y0), (1830, 84), (170, 84)], (214, 216, 216), False)
            tile_floor(c, M, 660, (110, 116, 126), step=160)
            ceiling_lights(c, M, (300, 960, 1620, 2300), 30, on=M.get("mood") != "horror")
            SC.REG.draw(c, "flower_pot", 2050, 690, 200, k=M["k"])
            PR.REG.draw(c, "door_wood", 2350, 660, 430, k=M["k"], col=(160, 160, 166))
        def desks(c):
            R = rng("office_floor", M, 4)
            for i, x in enumerate((520, 1200, 1880)):
                PR.REG.draw(c, "office_desk", x, 790, 180, k=M["k"])
                PR.REG.draw(c, R.choice(["desktop_computer", "laptop"]), x - 40, 680, 110, k=M["k"], on=R.random() < .8 or night(M))
                PR.REG.draw(c, "office_chair", x - 120, 800, 170, k=M["k"])
        return [(1.0, back), (1.1, desks)]

    # ================================================================ 17. dorm room
    @layout("dorm_room", "ห้องหอพักนักศึกษา (เตียง โต๊ะ โน้ตบุ๊ก)", ["interior", "house", "city", "modern", "teen", "university"], floor=660,
            interior=True, spots=dict(bed=(500, 720), desk=(1300, 700), window=(960, 660), door=(2000, 690), center=(900, 730)),
            amb={"day": "amb_room_day", "dusk": "amb_room_day", "night": "amb_room_night", "horror": "amb_night_dead_silence", "memory": "amb_room_day"})
    def _(M):
        def back(c):
            R = rng("dorm_room", M)
            wall = R.choice([(214, 206, 186), (190, 206, 210), (220, 200, 200), (200, 214, 190)])
            room(c, M, wall, (170, 140, 110), 660, "plaster")
            P = Pen(c, M["k"], ol=2)
            window(c, M, 820, 170, 300, 260, shutters=False, curtain=R.choice([(120, 150, 190), (220, 140, 120), (240, 220, 160)]))
            PR.REG.draw(c, "ac_unit", 520, 190, 80, k=M["k"], on=night(M))
            for i in range(R.randint(2, 4)):
                x = 300 + i * 170 + R.uniform(-20, 20)
                P.rect(x, 300 + R.uniform(-20, 20), 120, 160, R.choice([(220, 90, 80), (60, 100, 160), (240, 200, 80), (40, 40, 44), (120, 170, 140)]))
                P.rect(x + 14, 330, 92, 50, (240, 236, 226), False)
            PR.REG.draw(c, "bed_wood", 480, 740, 240, k=M["k"])
            PR.REG.draw(c, "office_desk", 1380, 730, 220, k=M["k"], col=(220, 214, 200))
            PR.REG.draw(c, "laptop", 1320, 594, 80, k=M["k"], on=True)
            PR.REG.draw(c, "office_chair", 1250, 740, 190, k=M["k"])
            PR.REG.draw(c, "fan_stand", 1720, 730, 220, k=M["k"], t=0)
            PR.REG.draw(c, "laundry_rack", 2000, 730, 190, k=M["k"], seed=R.randint(1, 40))
            PR.REG.draw(c, "door_wood", 2300, 660, 430, k=M["k"], col=(170, 140, 110))
            if night(M):
                lamp_pool(c, M, 1330, 600, 360, (210, 230, 255), .25)
        return [(1.0, back)]
