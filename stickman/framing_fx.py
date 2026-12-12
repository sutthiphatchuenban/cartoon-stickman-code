# -*- coding: utf-8 -*-
"""Shot framings, POV masks, extra transitions and comic markers (installed by effects.py).

Framings are screen-space foreground silhouettes: they turn an ordinary wide set into a
"peeking through a doorway", "seen through binoculars" or "over the shoulder" shot without
building a new location. Most accept side=-1|1 to mirror and a=0..1 for strength.
"""
import math, random
import cairo
from .core import *

DARKC = (14, 14, 18)


def _rim(c, col=(255, 236, 200), a=.18, w=3):
    src(c, col, a); c.set_line_width(w); c.stroke()


def _soft_edge(c, x0, y0, x1, y1, a):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, 0, 0, 0, .55 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.paint()


def install(effect):
    # ------------------------------------------------------------ framings
    @effect("frame_doorway", "มองผ่านช่องประตู (กรอบประตูมืดด้านหน้า)", ["frame", "framing", "pov", "interior"])
    def _(c, t, a, side=0, col=(40, 30, 24), **_):
        k = 1 if side >= 0 else -1
        x0, x1 = (330, 1590) if side == 0 else ((520, 1840) if k > 0 else (80, 1400))
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(-10, -10, W + 20, H + 20); c.rectangle(x0, 70, x1 - x0, H)
        src(c, col, a); c.fill()
        c.set_fill_rule(cairo.FILL_RULE_WINDING)
        for x in (x0, x1):
            c.rectangle(x - 24 if x == x0 else x, 70, 24, H); src(c, mix(col, (120, 90, 60), .35), a); c.fill()
        c.rectangle(x0 - 24, 46, x1 - x0 + 48, 24); src(c, mix(col, (120, 90, 60), .35), a); c.fill()
        c.move_to(x0, 70); c.line_to(x0, H); c.move_to(x1, 70); c.line_to(x1, H); _rim(c, a=.22 * a)
        c.rectangle(x0, 70, 200, H); _soft_edge(c, x0, 0, x0 + 200, 0, a)
        c.rectangle(x1 - 200, 70, 200, H); _soft_edge(c, x1, 0, x1 - 200, 0, a)

    @effect("frame_window", "มองผ่านหน้าต่าง (กรอบไม้ + ผ้าม่าน)", ["frame", "framing", "pov", "interior"])
    def _(c, t, a, curtain=(150, 60, 56), **_):
        x0, y0, x1, y1 = 260, 60, 1660, 720
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(-10, -10, W + 20, H + 20); c.rectangle(x0, y0, x1 - x0, y1 - y0)
        src(c, (34, 28, 24), a); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        fr = (86, 62, 44)
        for r_ in ((x0 - 30, y0 - 30, x1 - x0 + 60, 30), (x0 - 30, y1, x1 - x0 + 60, 46),
                   (x0 - 30, y0, 30, y1 - y0), (x1, y0, 30, y1 - y0), ((x0 + x1) / 2 - 12, y0, 24, y1 - y0)):
            c.rectangle(*r_); src(c, fr, a); c.fill_preserve(); src(c, DARKC, .5 * a); c.set_line_width(2); c.stroke()
        c.rectangle(x0, (y0 + y1) / 2 - 10, x1 - x0, 20); src(c, fr, a); c.fill()
        c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
        for i in range(3):
            xx = x0 + 180 + i * 420
            c.move_to(xx, y0); c.line_to(xx + 120, y0); c.line_to(xx - 160, y1); c.line_to(xx - 280, y1); c.close_path()
            src(c, (255, 255, 255), .05 * a); c.fill()
        c.restore()
        sw = math.sin(t * .9) * 10
        for s in (-1, 1):
            xe = x0 + 40 if s < 0 else x1 - 40
            xo = -20 if s < 0 else W + 20
            c.move_to(xo, -10); c.line_to(xe + sw * s, -10)
            c.curve_to(xe + 40 * s + sw, 300, xe - 30 * s, 520, xe + 30 * s + sw, H + 10); c.line_to(xo, H + 10); c.close_path()
            src(c, shade(curtain, .7), a); c.fill()
            for j in range(5):
                xx = xo + (xe - xo) * (j + .5) / 5
                c.move_to(xx, -10); c.curve_to(xx + 10, 300, xx - 10, 500, xx + sw * .5, H + 10)
                src(c, shade(curtain, .45), .5 * a); c.set_line_width(5); c.stroke()

    @effect("frame_foliage", "แอบมองผ่านพุ่มไม้ใบไม้ (ขอบจอ)", ["frame", "framing", "pov", "nature", "forest"])
    def _(c, t, a, col=(18, 30, 20), **_):
        r = random.Random(17)
        for i in range(70):
            edge = r.random()
            if edge < .35:
                x, y = r.uniform(-60, 380), r.uniform(-40, H + 40)
            elif edge < .7:
                x, y = r.uniform(W - 380, W + 60), r.uniform(-40, H + 40)
            elif edge < .85:
                x, y = r.uniform(0, W), r.uniform(-60, 90)
            else:
                x, y = r.uniform(0, W), r.uniform(H - 90, H + 60)
            L = r.uniform(110, 260); ang = r.uniform(0, TAU) + math.sin(t * .8 + i) * .05
            c.save(); c.translate(x, y); c.rotate(ang)
            c.move_to(0, 0); c.curve_to(L * .3, -L * .22, L * .75, -L * .16, L, 0)
            c.curve_to(L * .75, L * .16, L * .3, L * .22, 0, 0)
            src(c, mix(col, (40, 70, 40), r.uniform(0, .5)), a); c.fill_preserve()
            src(c, (90, 130, 80), .18 * a); c.set_line_width(2); c.stroke()
            c.move_to(0, 0); c.line_to(L * .92, 0); src(c, (70, 110, 70), .25 * a); c.set_line_width(2); c.stroke()
            c.restore()

    @effect("frame_keyhole", "มองผ่านรูกุญแจ", ["frame", "framing", "pov", "mystery", "horror"])
    def _(c, t, a, x=None, y=None, s=1.0, **_):
        if s<=0:return
        c.translate(W/2 if x is None else x,H*.46 if y is None else y)
        c.scale(s,s)
        def aperture(radius,neck,base):
            yy=-58+math.sqrt(radius*radius-neck*neck)
            angle=math.acos(neck/radius)
            c.new_sub_path()
            c.arc(0,-58,radius,math.pi-angle,math.tau+angle)
            c.line_to(base,308);c.line_to(-base,308)
            c.line_to(-neck,yy);c.close_path()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(-4000/s,-2400/s,8000/s,4800/s)
        aperture(183,62,128)
        src(c,(13,13,22),a);c.fill()
        aperture(188,66,134)
        src(c,(129,86,54),a);c.set_line_width(10);c.stroke()
        for radius,start,end in ((189,3.44,4.96),(195,5.32,6.12),(180,2.37,3.08)):
            c.arc(0,-58,radius,start,end)
            src(c,(248,191,103),.82*a);c.set_line_width(3.6);c.stroke()
        for side in (-1,1):
            c.move_to(side*74,128);c.line_to(side*124,290)
            src(c,(236,175,107),.56*a);c.set_line_width(4);c.stroke()
        g=cairo.RadialGradient(0,-44,97,0,-44,410)
        g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,.52*a)
        c.set_source(g);c.paint()

    @effect("frame_binoculars", "มองผ่านกล้องส่องทางไกล", ["frame", "framing", "pov", "mystery"])
    def _(c, t, a, **_):
        surf_ = cairo.ImageSurface(cairo.FORMAT_A8, W, H); m = cairo.Context(surf_)
        m.set_source_rgba(0, 0, 0, 1); m.paint()
        m.set_operator(cairo.OPERATOR_CLEAR)
        for dx in (-290, 290):
            m.arc(W / 2 + dx, H / 2, 380, 0, TAU); m.fill()
        src(c, (4, 4, 6), a); c.mask_surface(surf_, 0, 0)
        for dx in (-290, 290):
            g = cairo.RadialGradient(W / 2 + dx, H / 2, 250, W / 2 + dx, H / 2, 382)
            g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .7 * a)
            c.arc(W / 2 + dx, H / 2, 382, 0, TAU); c.set_source(g); c.fill()
        src(c, (255, 255, 255), .35 * a); c.set_line_width(2)
        c.move_to(W / 2 - 30, H / 2); c.line_to(W / 2 + 30, H / 2); c.move_to(W / 2, H / 2 - 30); c.line_to(W / 2, H / 2 + 30); c.stroke()

    @effect("frame_car_window", "มองจากในรถ (เสา A คอนโซล กระจกมองหลัง)", ["frame", "framing", "pov", "city", "road"])
    def _(c, t, a, col=(26, 26, 30), **_):
        bump = math.sin(t * 9) * 1.5
        c.save(); c.translate(0, bump)
        c.move_to(-10, H + 10); c.line_to(-10, 560); c.curve_to(500, 600, 1400, 600, W + 10, 540); c.line_to(W + 10, H + 10); c.close_path()
        src(c, col, a); c.fill()
        c.move_to(-10, 560); c.curve_to(500, 600, 1400, 600, W + 10, 540); _rim(c, (200, 210, 220), .2 * a, 3)
        c.move_to(-10, -10); c.line_to(170, -10); c.line_to(40, 590); c.line_to(-10, 590); c.close_path(); src(c, col, a); c.fill()
        c.move_to(W + 10, -10); c.line_to(W - 170, -10); c.line_to(W - 40, 590); c.line_to(W + 10, 590); c.close_path(); src(c, col, a); c.fill()
        c.rectangle(-10, -10, W + 20, 46); src(c, col, a); c.fill()
        c.rectangle(W / 2 - 8, 30, 16, 46); src(c, col, a); c.fill()
        c.new_sub_path(); Pen(c).rect(W / 2 - 150, 70, 300, 70, (40, 42, 48), True, a, r=22)
        c.rectangle(W / 2 - 136, 82, 272, 46); src(c, (120, 140, 160), .35 * a); c.fill()
        sw = math.sin(t * 2.2) * .14
        c.save(); c.translate(W / 2 + 40, 140); c.rotate(sw)
        c.move_to(0, 0); c.line_to(0, 70); src(c, (40, 40, 44), a); c.set_line_width(3); c.stroke()
        fill_ellipse(c, 0, 92, 16, 24, (230, 180, 60), a); c.restore()
        c.restore()

    @effect("frame_fence_slats", "แอบมองผ่านร่องรั้วไม้", ["frame", "framing", "pov", "village", "mystery"])
    def _(c, t, a, gap=420, **_):
        r = random.Random(5)
        x = -40
        while x < W + 40:
            w = r.uniform(90, 140); g = r.uniform(26, 52)
            if x + w < W / 2 - gap / 2 or x > W / 2 + gap / 2:
                c.rectangle(x, -10, w, H + 20); src(c, (34, 26, 20), a); c.fill()
                c.move_to(x + w, -10); c.line_to(x + w, H + 10); _rim(c, (180, 140, 100), .25 * a, 2)
            x += w + g
        for y in (150, 620):
            for x0, x1 in ((-10, W / 2 - gap / 2), (W / 2 + gap / 2, W + 10)):
                c.rectangle(x0, y, x1 - x0, 40); src(c, (44, 34, 26), a); c.fill()

    @effect("frame_curtain_peek", "แอบมองจากหลังผ้าม่าน", ["frame", "framing", "pov", "interior", "horror"])
    def _(c, t, a, col=(120, 40, 44), open_=.5, **_):
        gap = 200 + 900 * clamp(open_)
        for s in (-1, 1):
            xe = W / 2 + s * gap / 2 + math.sin(t * 1.1 + s) * 12
            xo = -20 if s < 0 else W + 20
            c.move_to(xo, -10); c.line_to(xe, -10); c.curve_to(xe - 30 * s, 300, xe + 20 * s, 560, xe - 10 * s, H + 10)
            c.line_to(xo, H + 10); c.close_path(); src(c, shade(col, .55), a); c.fill()
            for j in range(7):
                xx = xo + (xe - xo) * (j + .5) / 7
                c.move_to(xx, -10); c.curve_to(xx - 12, 300, xx + 10, 560, xx, H + 10)
                src(c, shade(col, .8 if j % 2 else .35), .6 * a); c.set_line_width(14); c.stroke()

    @effect("frame_over_shoulder", "มุมข้ามไหล่ (หัว-ไหล่เบลอด้านหน้า)", ["frame", "framing", "dialogue"])
    def _(c, t, a, side=-1, col=(30, 30, 36), hair=(18, 18, 22), **_):
        s = -1 if side < 0 else 1
        cx = W / 2 + s * 760
        c.save(); c.translate(cx, H + 40)
        c.move_to(-420, 40); c.curve_to(-380, -230, -200, -300, 0, -300); c.curve_to(200, -300, 380, -230, 420, 40); c.close_path()
        src(c, col, .96 * a); c.fill()
        # Back of the listener's head: hair mass, one ear and a thin rim of light.
        fill_ellipse(c, -s * 196, -440, 26, 40, (200, 196, 188), a)
        fill_ellipse(c, 0, -470, 210, 220, hair, a)
        c.arc(0, -470, 210, math.pi * (1.2 if s > 0 else 1.55), math.pi * (1.45 if s > 0 else 1.8))
        src(c, (255, 236, 200), .25 * a); c.set_line_width(5); c.stroke()
        c.restore()
        g = cairo.LinearGradient(cx - s * 520, 0, cx + s * 260, 0)
        g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, .35 * a)
        c.rectangle(0, 0, W, H); c.set_source(g); c.fill()

    @effect("frame_mirror", "ภาพสะท้อนในกระจกเงาวงรี (ขอบไม้แกะ)", ["frame", "framing", "horror", "interior"])
    def _(c, t, a, **_):
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(-10, -10, W + 20, H + 20)
        c.save(); c.translate(W / 2, H / 2); c.scale(560, 370); c.arc(0, 0, 1, 0, TAU); c.restore()
        src(c, (40, 34, 30), a); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        for rr, col, w in ((1.0, (150, 112, 60), 38), (1.07, (110, 80, 44), 14)):
            c.save(); c.translate(W / 2, H / 2); c.scale(560 * rr, 370 * rr); c.arc(0, 0, 1, 0, TAU); c.restore()
            src(c, col, a); c.set_line_width(w); c.stroke()
        for i in range(18):
            ang = i * TAU / 18
            fill_ellipse(c, W / 2 + math.cos(ang) * 600, H / 2 + math.sin(ang) * 400, 16, 16, (176, 136, 76), a)
        c.save(); c.translate(W / 2, H / 2); c.scale(560, 370); c.arc(0, 0, 1, 0, TAU); c.restore(); c.clip()
        src(c, (200, 220, 230), .08 * a); c.paint()
        c.move_to(W / 2 - 400, 160); c.line_to(W / 2 - 300, 160); c.line_to(W / 2 - 560, 640); c.line_to(W / 2 - 640, 640); c.close_path()
        src(c, (255, 255, 255), .1 * a); c.fill()

    @effect("frame_phone_screen", "มองผ่านจอมือถือกำลังถ่าย", ["frame", "framing", "pov", "modern", "ui"])
    def _(c, t, a, **_):
        x0, y0, x1, y1 = 140, 40, W - 140, H - 40
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(-10, -10, W + 20, H + 20)
        c.new_sub_path(); r_ = 60
        c.arc(x1 - r_, y0 + r_, r_, -math.pi / 2, 0); c.arc(x1 - r_, y1 - r_, r_, 0, math.pi / 2)
        c.arc(x0 + r_, y1 - r_, r_, math.pi / 2, math.pi); c.arc(x0 + r_, y0 + r_, r_, math.pi, 1.5 * math.pi); c.close_path()
        src(c, (12, 12, 14), a); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        c.arc(x1 + 70, H / 2, 46, 0, TAU); src(c, (240, 240, 240), .9 * a); c.fill()
        c.arc(x1 + 70, H / 2, 56, 0, TAU); src(c, (240, 240, 240), .9 * a); c.set_line_width(5); c.stroke()
        if (t % 1.2) < .7:
            fill_ellipse(c, x0 + 60, y0 + 50, 11, 11, (240, 50, 50), a)
        src(c, (255, 255, 255), .55 * a); c.set_line_width(3)
        for (xa, ya, dx, dy) in ((x0 + 30, y0 + 30, 1, 1), (x1 - 30, y0 + 30, -1, 1), (x0 + 30, y1 - 30, 1, -1), (x1 - 30, y1 - 30, -1, -1)):
            c.move_to(xa + dx * 60, ya); c.line_to(xa, ya); c.line_to(xa, ya + dy * 60); c.stroke()
        c.rectangle(W / 2 - 60, H / 2 - 60, 120, 120); src(c, (250, 220, 90), .6 * a); c.set_line_width(2); c.stroke()

    @effect("frame_grass_hide", "ซุ่มดูจากในพงหญ้า (หญ้าสูงขอบล่าง)", ["frame", "framing", "pov", "nature", "field"])
    def _(c, t, a, **_):
        r = random.Random(23)
        for i in range(160):
            x = r.uniform(-40, W + 40); hgt = r.uniform(160, 420)
            lean = r.uniform(-60, 60) + math.sin(t * 1.3 + x * .01) * 14
            col = mix((16, 26, 16), (50, 76, 40), r.random() * .6)
            c.move_to(x - 12, H + 10); c.curve_to(x - 8, H - hgt * .5, x + lean * .6, H - hgt * .8, x + lean, H - hgt)
            c.curve_to(x + lean * .5, H - hgt * .7, x + 4, H - hgt * .4, x + 12, H + 10); c.close_path()
            src(c, col, a); c.fill()

    # ------------------------------------------------------------ light & atmosphere
    @effect("window_light", "แสงลอดหน้าต่างเป็นช่องตกบนพื้น/ผนัง", ["light", "interior", "mood", "positional"])
    def _(c, t, a, x=None, y=None, s=1.0, col=(255, 230, 180), **_):
        x = x if x is not None else 1100; y = y if y is not None else 600
        drift = math.sin(t * .15) * 10
        c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(2):
            for j in range(2):
                px = x + drift + (i * 150 + j * -70) * s; py = y + j * 90 * s
                c.move_to(px, py); c.line_to(px + 130 * s, py); c.line_to(px + 60 * s, py + 80 * s); c.line_to(px - 70 * s, py + 80 * s); c.close_path()
                src(c, col, .16 * a); c.fill()
        c.move_to(x - 80 * s + drift, y); c.line_to(x + 600 * s, -40); c.line_to(x + 900 * s, -40); c.line_to(x + 230 * s + drift, y + 180 * s); c.close_path()
        src(c, col, .05 * a); c.fill()
        c.restore()

    @effect("leaf_shadow_dapple", "เงาใบไม้ไหวบนฉาก (แดดลอดต้นไม้)", ["light", "nature", "mood", "day"])
    def _(c, t, a, **_):
        r = random.Random(31)
        for i in range(48):
            x = r.uniform(-100, W + 100) + math.sin(t * .7 + i) * 18
            y = r.uniform(-50, H + 50) + math.cos(t * .5 + i * 1.7) * 10
            fill_ellipse(c, x, y, r.uniform(60, 160), r.uniform(30, 80), (10, 24, 10), .12 * a)
        c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for i in range(22):
            x = r.uniform(0, W) + math.sin(t * .9 + i) * 12; y = r.uniform(0, H)
            fill_ellipse(c, x, y, r.uniform(10, 26), r.uniform(6, 14), (255, 236, 180), .1 * a)
        c.restore()

    @effect("rain_on_glass", "หยดฝนไหลบนกระจก (หน้าเลนส์)", ["weather", "rain", "mood", "window"])
    def _(c, t, a, **_):
        r = random.Random(9)
        src(c, (120, 140, 160), .08 * a); c.paint()
        for i in range(90):
            x = r.uniform(0, W); y0 = r.uniform(-H, H); sp = r.uniform(10, 60); sz = r.uniform(4, 13)
            y = (y0 + t * sp) % (H + 100) - 50
            c.move_to(x, y - sp * 1.5); c.line_to(x + math.sin(y * .02) * 3, y); src(c, (220, 236, 250), .12 * a); c.set_line_width(sz * .5); c.stroke()
            fill_ellipse(c, x, y, sz * .7, sz, (210, 226, 240), .28 * a)
            fill_ellipse(c, x - sz * .2, y - sz * .3, sz * .2, sz * .3, (255, 255, 255), .55 * a)

    @effect("flashback_frame", "โหมดย้อนอดีต (ซีเปีย ขอบนวล รอยฟิล์ม)", ["memory", "frame", "flashback", "retro"])
    def _(c, t, a, **_):
        src(c, (112, 84, 40), .28 * a); c.paint()
        g = cairo.RadialGradient(W / 2, H / 2, H * .35, W / 2, H / 2, W * .58)
        g.add_color_stop_rgba(0, 1, .95, .85, 0); g.add_color_stop_rgba(1, 1, .93, .8, .8 * a)
        c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
        r = random.Random(int(t * 12))
        for _i in range(3):
            x = r.uniform(0, W)
            c.move_to(x, 0); c.line_to(x + r.uniform(-6, 6), H); src(c, (60, 44, 24), .25 * a); c.set_line_width(r.uniform(1, 2.5)); c.stroke()
        for _i in range(10):
            fill_ellipse(c, r.uniform(0, W), r.uniform(0, H), r.uniform(1, 3), r.uniform(1, 3), (50, 36, 20), .4 * a)

    @effect("whip_pan", "แพนกล้องเร็ว (เส้นเบลอปาดจอ - เปลี่ยนฉาก)", ["transition", "camera", "comic"], dur=.45)
    def _(c, t, u, a, side=1, **_):
        p = math.sin(math.pi * clamp(u))
        if p <= 0: return
        src(c, (230, 226, 214), .55 * p * a); c.paint()
        r = random.Random(3)
        off = u * W * 1.5 * (1 if side >= 0 else -1)
        for i in range(90):
            y = r.uniform(0, H); L = r.uniform(300, 1200); x = (r.uniform(-W, W * 2) + off) % (W + L) - L
            c.move_to(x, y); c.line_to(x + L, y)
            src(c, r.choice([(40, 40, 46), (180, 170, 150), (255, 255, 255)]), .35 * p * a); c.set_line_width(r.uniform(4, 30)); c.stroke()

    @effect("split_divider", "เส้นแบ่งจอสองฝั่ง (คุยโทรศัพท์/ต่างสถานที่)", ["ui", "frame", "comic", "dialogue"])
    def _(c, t, a, tilt=80, **_):
        c.move_to(W / 2 + tilt - 14, -10); c.line_to(W / 2 + tilt + 14, -10); c.line_to(W / 2 - tilt + 14, H + 10); c.line_to(W / 2 - tilt - 14, H + 10); c.close_path()
        src(c, (240, 236, 224), a); c.fill_preserve(); src(c, (20, 20, 24), a); c.set_line_width(4); c.stroke()

    # ------------------------------------------------------------ comic markers (positional)
    @effect("idea_bulb", "หลอดไฟความคิด (นึกออก!)", ["comic", "positional", "emotion"], dur=1.6)
    def _(c, t, u, a, x=None, y=None, **_):
        x = x or 960; y = y or 260
        pop = ease_out(clamp(u * 4)); s = .6 + .4 * pop + .05 * math.sin(t * 8)
        c.save(); c.translate(x, y); c.scale(s, s)
        glow(c, 0, 0, 170, (255, 230, 120), .55 * a)
        for i in range(10):
            ang = i * TAU / 10 + t
            c.move_to(math.cos(ang) * 80, math.sin(ang) * 80); c.line_to(math.cos(ang) * 120, math.sin(ang) * 120)
            src(c, (255, 220, 90), a); c.set_line_width(6); c.stroke()
        P = Pen(c, ol=3)
        P.circ(0, -8, 52, (255, 236, 140), a=a)
        P.rect(-24, 40, 48, 34, (170, 170, 176), a=a, r=6)
        c.restore()

    @effect("dizzy_stars", "ดาวหมุนรอบหัว (มึน)", ["comic", "positional", "emotion"])
    def _(c, t, a, x=None, y=None, **_):
        x = x or 960; y = y or 260
        for i in range(5):
            ang = t * 3 + i * TAU / 5
            sx, sy = x + math.cos(ang) * 110, y + math.sin(ang) * 30
            c.save(); c.translate(sx, sy); c.rotate(t * 4)
            pts = [(math.cos(j * TAU / 10 - math.pi / 2) * (22 if j % 2 == 0 else 10), math.sin(j * TAU / 10 - math.pi / 2) * (22 if j % 2 == 0 else 10)) for j in range(10)]
            Pen(c, ol=2.5).poly(pts, (255, 220, 80), a=a * (.6 + .4 * (math.sin(ang) > 0)))
            c.restore()

    @effect("gloom_cloud", "เมฆฝนเศร้าเหนือหัว", ["comic", "positional", "emotion", "sad"])
    def _(c, t, a, x=None, y=None, **_):
        x = x or 960; y = y or 220
        bob = math.sin(t * 1.5) * 6
        for i in range(14):
            rx = x - 90 + (i * 37) % 180; ry = (y + 60 + ((t * 260 + i * 53) % 220))
            c.move_to(rx, ry); c.line_to(rx - 4, ry + 22); src(c, (140, 170, 210), .7 * a); c.set_line_width(3); c.stroke()
        P = Pen(c, ol=3)
        P.curve([(x - 130, y + 50 + bob), (x - 140, y + 4 + bob), (x - 70, y - 30 + bob), (x, y - 50 + bob), (x + 80, y - 26 + bob), (x + 140, y + 10 + bob), (x + 120, y + 52 + bob)], (110, 116, 130), a=a, shade=.4)

    @effect("shock_lines", "เส้นช็อกพุ่งรอบตัว (ตกใจ)", ["comic", "positional", "emotion", "surprise"], dur=1.0)
    def _(c, t, u, a, x=None, y=None, **_):
        x = x or 960; y = y or 320
        p = 1 - clamp(u)
        r = random.Random(int(t * 20))
        for i in range(24):
            ang = i * TAU / 24 + r.uniform(-.06, .06)
            r0 = 180 + r.uniform(0, 40); r1 = r0 + 90 + 120 * p
            c.move_to(x + math.cos(ang) * r0, y + math.sin(ang) * r0); c.line_to(x + math.cos(ang) * r1, y + math.sin(ang) * r1)
            src(c, (20, 20, 24), .8 * a * p); c.set_line_width(5); c.stroke()

    @effect("focus_lines", "เส้นโฟกัสแบบมังงะ (รวมสายตาเข้ากลาง)", ["comic", "positional", "emphasis"])
    def _(c, t, a, x=None, y=None, **_):
        x = x or 960; y = y or 360
        r = random.Random(int(t * 12))
        for i in range(120):
            ang = r.uniform(0, TAU); r0 = r.uniform(380, 520)
            c.move_to(x + math.cos(ang) * r0, y + math.sin(ang) * r0)
            c.line_to(x + math.cos(ang + .01) * 1500, y + math.sin(ang + .01) * 1500)
            c.line_to(x + math.cos(ang - .01) * 1500, y + math.sin(ang - .01) * 1500); c.close_path()
            src(c, (16, 16, 20), .5 * a); c.fill()
