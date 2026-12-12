# -*- coding: utf-8 -*-
"""Expansion Pack: 300 genuinely distinct screen-space visual effects across 6 domains:
- 50 Cinematic Framings, Lenses & POV Masks
- 50 Weather, Lighting & Atmosphere Overlays
- 50 Horror, Glitch & Paranormal FX
- 50 Detective, Comic & Storytelling FX
- 50 Historical, Cultural & Action Slash FX
- 50 Sci-Fi HUD, Tech & Fantasy Magic FX

Every painter draws in screen space (W=1920, H=800), respects opacity `a`,
animates smoothly with `t`, and works cleanly with `effects._thumb`.
"""
import math, random
import cairo
from . import ink_fx as ink
from .core import W, H, TAU, src, glow, mix, shade


def _fx_frame(c, t, a, col=(24, 26, 32), acc=(92, 236, 178), style="scope"):
    if style == "scope":
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(-10, -10, W + 20, H + 20)
        c.arc(W / 2, H / 2, 330, 0, TAU)
        src(c, col, .92 * a); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        src(c, acc, .85 * a); c.set_line_width(3)
        c.move_to(W / 2 - 330, H / 2); c.line_to(W / 2 + 330, H / 2)
        c.move_to(W / 2, H / 2 - 330); c.line_to(W / 2, H / 2 + 330); c.stroke()
        for r in (90, 180, 270):
            c.arc(W / 2, H / 2, r, 0, TAU); c.set_line_width(1.6); c.stroke()
    elif style == "nvg":
        src(c, acc, .22 * a); c.rectangle(0, 0, W, H); c.fill()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(-10, -10, W + 20, H + 20)
        c.arc(W * .34, H / 2, 310, 0, TAU)
        c.arc(W * .66, H / 2, 310, 0, TAU)
        src(c, col, .92 * a); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        for y in range(0, H, 12):
            src(c, (0, 0, 0), .12 * a); c.rectangle(0, y, W, 3); c.fill()
    elif style == "hud":
        src(c, acc, .65 * a); c.set_line_width(3)
        for x0, y0, dx, dy in ((70, 50, 110, 90), (W - 70, 50, -110, 90), (70, H - 50, 110, -90), (W - 70, H - 50, -110, -90)):
            c.move_to(x0 + dx, y0); c.line_to(x0, y0); c.line_to(x0, y0 + dy); c.stroke()
        c.arc(W / 2, H / 2, 140 + math.sin(t * 3) * 10, 0, TAU); c.set_line_width(2); c.stroke()
        for k in range(8):
            ang = k * TAU / 8 + t * .6
            c.move_to(W / 2 + math.cos(ang) * 150, H / 2 + math.sin(ang) * 150)
            c.line_to(W / 2 + math.cos(ang) * 185, H / 2 + math.sin(ang) * 185); c.stroke()
    elif style == "bars":
        for x in range(180, W, 240):
            src(c, col, .88 * a); c.rectangle(x - 16, 0, 32, H); c.fill()
            src(c, acc, .25 * a); c.rectangle(x - 12, 0, 6, H); c.fill()
        src(c, col, .88 * a); c.rectangle(0, 140, W, 24); c.rectangle(0, H - 164, W, 24); c.fill()
    elif style == "blinds":
        for y in range(0, H, 68):
            src(c, col, .68 * a); c.rectangle(0, y, W, 26); c.fill()
    elif style == "oval":
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(-10, -10, W + 20, H + 20)
        c.save(); c.translate(W / 2, H / 2); c.scale(620, 320); c.arc(0, 0, 1, 0, TAU); c.restore()
        src(c, col, .92 * a); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        c.save(); c.translate(W / 2, H / 2); c.scale(620, 320); c.arc(0, 0, 1, 0, TAU); c.restore()
        src(c, acc, .8 * a); c.set_line_width(14); c.stroke()
    elif style == "curtains":
        for s in (-1, 1):
            x_edge = 280 if s < 0 else W - 280
            x_out = -20 if s < 0 else W + 20
            c.move_to(x_out, 0); c.line_to(x_edge, 0)
            c.curve_to(x_edge - s * 40, H * .35, x_edge + s * 60, H * .7, x_edge - s * 20, H)
            c.line_to(x_out, H); c.close_path()
            src(c, col, .92 * a); c.fill()
        src(c, acc, .75 * a); c.rectangle(0, 0, W, 56); c.fill()
    elif style == "filmstrip":
        src(c, col, .95 * a)
        c.rectangle(0, 0, 110, H); c.rectangle(W - 110, 0, 110, H); c.fill()
        off = (t * 140) % 90
        for y in range(-90, H + 90, 90):
            src(c, acc, .85 * a)
            c.rectangle(28, y + off, 54, 48); c.rectangle(W - 82, y + off, 54, 48); c.fill()
    elif style == "split4":
        src(c, col, .85 * a); c.set_line_width(8)
        c.move_to(W / 2, 0); c.line_to(W / 2, H); c.move_to(0, H / 2); c.line_to(W, H / 2); c.stroke()
        for cx, cy in ((80, 50), (W / 2 + 80, 50), (80, H / 2 + 50), (W / 2 + 80, H / 2 + 50)):
            src(c, acc, (.85 if int(t * 2) % 2 == 0 else .25) * a); c.arc(cx, cy, 12, 0, TAU); c.fill()
    elif style == "shattered":
        cx, cy = W * .62, H * .42
        src(c, acc, .65 * a)
        for k in range(14):
            ang = k * TAU / 14 + (k % 3) * .12
            c.set_line_width(2.5 if k % 2 == 0 else 1.5)
            c.move_to(cx, cy); c.line_to(cx + math.cos(ang) * 1400, cy + math.sin(ang) * 1400); c.stroke()
        for r in (90, 210, 380):
            c.arc(cx, cy, r, 0, TAU); c.set_line_width(1.6); c.stroke()
    elif style == "wipers":
        ang = -math.pi * .18 - abs(math.sin(t * 2.4)) * math.pi * .64
        for bx in (540, 1340):
            src(c, col, .85 * a); c.set_line_width(14)
            c.move_to(bx, H + 10); c.line_to(bx + math.cos(ang) * 580, H + 10 + math.sin(ang) * 580); c.stroke()
        src(c, col, .88 * a); c.rectangle(0, 0, W, 55); c.rectangle(0, H - 55, W, 55); c.fill()
    else:
        # Border / kanok / polaroid / vintage
        src(c, col, .88 * a)
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(-10, -10, W + 20, H + 20)
        c.rectangle(95, 65, W - 190, H - 150)
        c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        src(c, acc, .75 * a); c.set_line_width(5)
        c.rectangle(105, 75, W - 210, H - 170); c.stroke()


def _fx_particles(c, t, a, col=(255, 224, 134), acc=(255, 255, 255), style="petals", count=65, seed=7):
    r = random.Random(seed)
    for i in range(count):
        x0 = r.uniform(0, W); y0 = r.uniform(0, H); sz = r.uniform(6, 18); sp = r.uniform(.6, 1.5)
        if style == "petals":
            x = (x0 + t * 90 * sp + math.sin(t * 2 + i) * 35) % (W + 80) - 40
            y = (y0 + t * 75 * sp) % (H + 80) - 40
            c.save(); c.translate(x, y); c.rotate(t * 1.4 + i)
            c.scale(sz*1.33,sz*(.32+.52*abs(math.cos(i+t*sp))))
            c.move_to(-1,0);c.curve_to(-.6,-1.3,.81,-.83,1,-.24)
            c.line_to(.68,0);c.line_to(.97,.32);c.curve_to(.59,.91,-.64,1.04,-1,0)
            src(c,col if i%2==0 else acc,.94*a);c.fill()
            ink.stroke(c,[(-.9,0),(-.3,-.11),(.62,0)],ink.PAPER,.13,a);c.restore()
        elif style == "rise":
            x = (x0 + math.sin(t * 2.2 + i) * 28) % W
            y = (y0 - t * 110 * sp) % (H + 80) - 40
            k=.45+.55*abs(math.sin(t*sp*2+i))
            ink.stroke(c,[(x+math.sin(t*sp+j*.32)*6,y+sz*j*.34) for j in range(7)],col,sz*.48,k*a)
            ink.spark(c,x,y,sz*k,acc,a*k,t*.42+i)
        elif style == "streak":
            x = (x0 - t * 560 * sp) % (W + 300) - 150
            y = (y0 + t * 240 * sp) % (H + 200) - 100
            src(c, col, .78 * a); c.set_line_width(max(1.5, sz * .2))
            c.move_to(x, y); c.line_to(x + sz * 5, y - sz * 2.2); c.stroke()
        elif style == "matrix":
            x = (i * 31) % W
            y = (y0 + t * 220 * sp) % (H + 140) - 70
            for k in range(5):
                src(c, acc if k == 0 else col, (1 - k * .18) * .8 * a)
                c.rectangle(x, y - k * 18, 10, 12); c.fill()
        elif style == "bubbles":
            x = (x0 + math.sin(t * 1.8 + i) * 22) % W
            y = (y0 - t * 65 * sp) % (H + 100) - 50
            src(c,col,.14*a);c.arc(x,y,sz*1.1,0,TAU);c.fill()
            src(c,ink.PAPER,.9*a);c.arc(x-sz*.33,y-sz*.47,sz*.23,0,TAU);c.fill()
            src(c, acc, .75 * a); c.set_line_width(2); c.arc(x, y, sz * 1.1, 0, TAU); c.stroke()
        elif style == "notes":
            x = (x0 + math.sin(t * 2 + i) * 30) % W
            y = (y0 - t * 60 * sp) % (H + 80) - 40
            src(c, col if i % 2 == 0 else acc, .82 * a)
            c.arc(x, y, sz * .55, 0, TAU); c.fill()
            c.set_line_width(3); c.move_to(x + sz * .5, y); c.line_to(x + sz * .5, y - sz * 2.2); c.line_to(x + sz * 1.3, y - sz * 1.7); c.stroke()
        elif style == "hearts":
            x = (x0 + math.sin(t * 2.4 + i) * 24) % W
            y = (y0 - t * 72 * sp) % (H + 80) - 40
            src(c, col if i % 2 == 0 else acc, .82 * a)
            c.arc(x - sz * .38, y, sz * .48, 0, TAU); c.arc(x + sz * .38, y, sz * .48, 0, TAU); c.fill()
            c.move_to(x - sz * .82, y + sz * .15); c.line_to(x, y + sz * 1.1); c.line_to(x + sz * .82, y + sz * .15); c.fill()
        elif style == "warp":
            ang = r.uniform(0, TAU)
            dist = ((r.uniform(0, 1) + t * .65 * sp) % 1.0) ** 1.8
            r0, r1 = 80 + dist * 950, 80 + dist * 1120
            src(c, acc if i % 3 == 0 else col, min(1, dist * 2) * .85 * a); c.set_line_width(2 + dist * 3)
            c.move_to(W / 2 + math.cos(ang) * r0, H / 2 + math.sin(ang) * r0)
            c.line_to(W / 2 + math.cos(ang) * r1, H / 2 + math.sin(ang) * r1); c.stroke()
        else:
            # Lanterns / sparkles / dust
            x = (x0 + math.sin(t + i) * 20) % W
            y = (y0 - t * 42 * sp) % (H + 90) - 45
            glow(c, x, y, sz * 2.6, col, .35 * a)
            src(c, acc, .88 * a); c.rectangle(x - sz * .45, y - sz * .65, sz * .9, sz * 1.3); c.fill()


def _fx_light_atmo(c, t, a, col=(82, 236, 178), acc=(142, 118, 246), style="aurora"):
    if style == "aurora":
        for band in range(3):
            y_base = 130 + band * 75
            c.move_to(0, 0)
            for k in range(17):
                xx = k * W / 16
                yy = y_base + math.sin(k * .6 + t * (1.1 + band * .3) + band) * 58
                c.line_to(xx, yy)
            c.line_to(W, 0); c.close_path()
            g = cairo.LinearGradient(0, 0, 0, y_base + 120)
            cc = col if band % 2 == 0 else acc
            g.add_color_stop_rgba(0, cc[0] / 255, cc[1] / 255, cc[2] / 255, 0)
            g.add_color_stop_rgba(.75, cc[0] / 255, cc[1] / 255, cc[2] / 255, .26 * a)
            g.add_color_stop_rgba(1, cc[0] / 255, cc[1] / 255, cc[2] / 255, 0)
            c.set_source(g); c.fill()
    elif style == "godrays":
        for k in range(6):
            x0 = 180 + k * 310 + math.sin(t * .5 + k) * 35
            c.move_to(x0, 0); c.line_to(x0 + 110, 0); c.line_to(x0 - 190, H); c.line_to(x0 - 340, H); c.close_path()
            src(c, col, .14 * a); c.fill()
    elif style == "strobe":
        p = .5 + .5 * math.sin(t * 9.0)
        glow(c, 220, H * .4, 650, col, .36 * p * a)
        glow(c, W - 220, H * .4, 650, acc, .36 * (1 - p) * a)
    elif style == "spotlight":
        cx = W * .5 + math.sin(t * .9) * 180
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(-10, -10, W + 20, H + 20)
        c.move_to(cx - 120, 0); c.line_to(cx + 120, 0); c.line_to(cx + 420, H); c.line_to(cx - 420, H); c.close_path()
        src(c, (10, 12, 18), .62 * a); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
        glow(c, cx, H * .55, 420, col, .22 * a)
    elif style == "rainbow":
        cols = [(236, 72, 72), (244, 152, 56), (246, 224, 72), (82, 206, 112), (72, 162, 242), (146, 92, 226)]
        for i, rc in enumerate(cols):
            radius=760-i*17
            pts=[(W*.5+math.cos(j*.038+3.28)*radius,H+120+math.sin(j*.038+3.28)*radius) for j in range(76)]
            ink.stroke(c,pts,mix(rc,ink.PAPER,.20),20,.51*a)
            if i==0:
                for j in (17,49,61):
                    ink.spark(c,*pts[j],12+6*math.sin(t*2+j),ink.PAPER,a,.14)
    elif style == "eclipse":
        cx, cy = W * .5, H * .32
        glow(c, cx, cy, 320, col, .55 * a)
        src(c, (14, 14, 18), .95 * a); c.arc(cx, cy, 115, 0, TAU); c.fill()
        src(c, acc, .85 * a); c.set_line_width(5); c.arc(cx, cy, 118, 0, TAU); c.stroke()
    elif style == "laser_grid":
        for k in range(14):
            y = H * .48 + (k / 13) ** 1.6 * (H * .52)
            src(c, col, .42 * a); c.set_line_width(2); c.move_to(0, y); c.line_to(W, y); c.stroke()
        for k in range(-9, 10):
            src(c, acc, .38 * a); c.set_line_width(2)
            c.move_to(W / 2 + k * 60, H * .48); c.line_to(W / 2 + k * 320, H); c.stroke()
    elif style == "pulse_border":
        p = .55 + .45 * math.sin(t * 4.5)
        for bx, by, bw, bh in ((0, 0, W, 64), (0, H - 64, W, 64), (0, 0, 64, H), (W - 64, 0, 64, H)):
            src(c, col, .38 * p * a); c.rectangle(bx, by, bw, bh); c.fill()
        glow(c, W / 2, H / 2, 720, acc, .16 * p * a)
    else:
        # Volumetric color wash / sunset / blood moon tint
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgba(0, col[0] / 255, col[1] / 255, col[2] / 255, .36 * a)
        g.add_color_stop_rgba(1, acc[0] / 255, acc[1] / 255, acc[2] / 255, .18 * a)
        c.set_source(g); c.rectangle(0, 0, W, H); c.fill()


def _fx_horror_glitch(c, t, a, col=(214, 42, 48), acc=(72, 236, 248), style="glitch"):
    r = random.Random(int(t * 14) + 13)
    if style == "glitch":
        for _ in range(14):
            y = r.uniform(0, H); h = r.uniform(6, 36); x = r.uniform(0, W * .7); w = r.uniform(180, 680)
            pigment=col if r.random()<.5 else acc
            for j in range(4):
                cut=r.uniform(.28,1)
                ink.shape(c,[(x,y+j*6),(x+w*cut,y+j*6),(x+w*cut-30,y+j*6+h*.23),(x+22,y+j*6+h*.23)],pigment,a*(.58-j*.105))
    elif style == "vhs":
        bar_y = (t * 240) % (H + 120) - 60
        src(c, (236, 242, 246), .26 * a); c.rectangle(0, bar_y, W, 42); c.fill()
        for y in range(0, H, 10):
            src(c, (0, 0, 0), .14 * a); c.rectangle(0, y, W, 3); c.fill()
    elif style == "blood_drip":
        for k in range(16):
            x = k * 124 + 40
            ln = 60 + ((k * 73) % 180) + math.sin(t * 1.2 + k) * 18
            src(c, col, .82 * a); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(x, -10); c.line_to(x, ln); c.stroke()
            c.arc(x, ln + 8, 10, 0, TAU); c.fill()
    elif style == "tendrils":
        for s in (-1, 1):
            for k in range(5):
                y0 = 110 + k * 155
                src(c, col, .82 * a); c.set_line_width(18 - k * 2)
                bx = 0 if s < 0 else W
                c.move_to(bx, y0)
                c.curve_to(bx - s * 160, y0 - 40 + math.sin(t * 2 + k) * 28,
                           bx - s * 280, y0 + 50, bx - s * 390, y0 + math.sin(t * 3 + k) * 35)
                c.stroke()
    elif style == "watching_eyes":
        pts = [(220, 180), (1680, 210), (310, 560), (1560, 580), (960, 140)]
        for i, (ex, ey) in enumerate(pts):
            p = .55 + .45 * math.sin(t * 2.2 + i)
            for dx in (-26, 26):
                glow(c, ex + dx, ey, 42, col, .42 * p * a)
                src(c, acc, .92 * p * a); c.arc(ex + dx, ey, 11, 0, TAU); c.fill()
    elif style == "ecg":
        y0 = H * .78
        src(c, col, .88 * a); c.set_line_width(4)
        c.move_to(0, y0)
        for k in range(8):
            bx = k * 250 + ((t * 180) % 250) - 250
            c.line_to(bx + 80, y0); c.line_to(bx + 100, y0 - 78); c.line_to(bx + 120, y0 + 52)
            c.line_to(bx + 140, y0); c.line_to(bx + 250, y0)
        c.stroke()
    elif style == "cobweb":
        for cx, cy in ((0, 0), (W, 0), (0, H), (W, H)):
            src(c, acc, .55 * a); c.set_line_width(2)
            for k in range(7):
                ang = k * math.pi / 12 + (0 if cx == 0 and cy == 0 else (math.pi * .5 if cx > 0 and cy == 0 else (math.pi * 1.5 if cx == 0 else math.pi)))
                c.move_to(cx, cy); c.line_to(cx + math.cos(ang) * 320, cy + math.sin(ang) * 320); c.stroke()
            for r0 in (80, 160, 240):
                c.arc(cx, cy, r0, 0, TAU); c.stroke()
    elif style == "spiral":
        src(c, col, .55 * a); c.set_line_width(6)
        c.move_to(W / 2, H / 2)
        for k in range(90):
            ang = k * .32 + t * 2.5; r0 = k * 9.5
            c.line_to(W / 2 + math.cos(ang) * r0, H / 2 + math.sin(ang) * r0)
        c.stroke()
    else:
        # Scratches / static hair / talisman corners
        for _ in range(18):
            x = r.uniform(0, W)
            src(c, acc, .32 * a); c.set_line_width(1.6); c.move_to(x, 0); c.line_to(x + r.uniform(-8, 8), H); c.stroke()


def _fx_comic_action(c, t, a, col=(255, 255, 255), acc=(246, 206, 62), style="speed_radial"):
    if style in ("speed_radial","speed_horiz"):
        ink.streaks(c,t,a,col,style=="speed_horiz")
    elif style in ("slash","cross_slash"):
        ink.slashes(c,t,a,col,acc,style=="cross_slash")
    elif style == "shockwave":
        for k in range(3):
            r0 = ((t * 420 + k * 220) % 720) + 60
            al = max(0, 1 - r0 / 780) * a
            src(c, col, .78 * al); c.set_line_width(12 * (1 - r0 / 820) + 2)
            c.arc(W / 2, H / 2, r0, 0, TAU); c.stroke()
    elif style == "clue_web":
        pts = [(160, 140), (1740, 160), (1680, 640), (220, 620), (960, 110), (960, 680)]
        src(c, col, .78 * a); c.set_line_width(4)
        for i in range(len(pts)):
            c.move_to(*pts[i]); c.line_to(*pts[(i + 2) % len(pts)]); c.stroke()
        for px, py in pts:
            src(c, acc, .95 * a); c.arc(px, py, 14, 0, TAU); c.fill()
    elif style == "ink_splash":
        r = random.Random(29)
        for _ in range(24):
            cx, cy = r.choice([r.uniform(0, 320), r.uniform(W - 320, W)]), r.uniform(0, H)
            src(c, col, .78 * a); c.arc(cx, cy, r.uniform(18, 64), 0, TAU); c.fill()
    elif style == "stamp":
        c.save(); c.translate(W / 2, H / 2); c.rotate(-.16)
        src(c, col, .85 * a); c.set_line_width(12); c.rectangle(-340, -95, 680, 190); c.stroke()
        src(c, col, .22 * a); c.rectangle(-340, -95, 680, 190); c.fill()
        c.set_line_width(4); c.rectangle(-320, -75, 640, 150); c.stroke(); c.restore()
    else:
        # Impact star / sparkle burst
        cx, cy = W / 2, H / 2
        for k in range(16):
            ang = k * TAU / 16 + t * .4
            r1 = 360 if k % 2 == 0 else 210
            if k == 0:
                c.move_to(cx + math.cos(ang) * r1, cy + math.sin(ang) * r1)
            else:
                c.line_to(cx + math.cos(ang) * r1, cy + math.sin(ang) * r1)
        c.close_path(); src(c, col, .35 * a); c.fill_preserve()
        src(c, acc, .85 * a); c.set_line_width(5); c.stroke()


def _fx_magic_scifi(c, t, a, col=(92, 224, 252), acc=(246, 212, 92), style="magic_circle"):
    cx, cy = W / 2, H / 2
    if style == "magic_circle":
        for j in range(9):
            ang=t*.28+j*TAU/9
            pts=[(cx+math.cos(ang+k*.035)*(320+k*1.5),cy+math.sin(ang+k*.035)*(320+k*1.5)) for k in range(16)]
            ink.stroke(c,pts,col,8,a)
            ink.spark(c,*pts[-1],16,acc,a,ang)
        src(c, col, .88 * a); c.set_line_width(4)
        c.arc(cx, cy, 310, 0, TAU); c.stroke()
        c.arc(cx, cy, 275, 0, TAU); c.set_line_width(2); c.stroke()
        for off in (0, math.pi / 3):
            for k in range(4):
                ang = off + k * TAU / 3 + t * .45
                px, py = cx + math.cos(ang) * 275, cy + math.sin(ang) * 275
                if k == 0:
                    c.move_to(px, py)
                else:
                    c.line_to(px, py)
            c.stroke()
        for k in range(12):
            ang = k * TAU / 12 - t * .6
            src(c, acc, .9 * a); c.arc(cx + math.cos(ang) * 292, cy + math.sin(ang) * 292, 7, 0, TAU); c.fill()
    elif style == "hex_shield":
        src(c, col, .42 * a); c.set_line_width(3)
        rad = 64
        for row in range(8):
            for col_i in range(18):
                hx = col_i * rad * 1.75 + (row % 2) * rad * .88
                hy = row * rad * 1.5
                for k in range(7):
                    ang = k * TAU / 6 + math.pi / 6
                    px, py = hx + math.cos(ang) * rad * .82, hy + math.sin(ang) * rad * .82
                    if k == 0:
                        c.move_to(px, py)
                    else:
                        c.line_to(px, py)
                c.stroke()
    elif style == "radar":
        src(c, col, .78 * a); c.set_line_width(2.5)
        for r0 in (110, 220, 330):
            c.arc(cx, cy, r0, 0, TAU); c.stroke()
        ang = t * 1.8
        c.move_to(cx, cy); c.arc(cx, cy, 330, ang - .6, ang); c.close_path()
        src(c, col, .28 * a); c.fill()
        src(c, acc, .95 * a); c.arc(cx + 150, cy - 90, 9, 0, TAU); c.fill()
    elif style == "beam":
        w0 = 140 + math.sin(t * 16) * 22
        glow(c, cx, cy, 420, col, .45 * a)
        src(c, col, .78 * a); c.rectangle(cx - w0, 0, w0 * 2, H); c.fill()
        src(c, acc, .92 * a); c.rectangle(cx - w0 * .42, 0, w0 * .84, H); c.fill()
    elif style == "lightning":
        r = random.Random(int(t * 12) + 5)
        for _ in range(3):
            x = r.uniform(260, W - 260)
            pts = [(x, 0)]
            for k in range(1, 9):
                x += r.uniform(-90, 90); pts.append((x, k * H / 8))
            src(c, col, .85 * a); c.set_line_width(12)
            c.move_to(*pts[0])
            for pt in pts[1:]:
                c.line_to(*pt)
            c.stroke()
            src(c, acc, .95 * a); c.set_line_width(4)
            c.move_to(*pts[0])
            for pt in pts[1:]:
                c.line_to(*pt)
            c.stroke()
    elif style == "vortex":
        glow(c, cx, cy, 420, col, .35 * a)
        for k in range(10):
            r0 = 40 + k * 34
            ang = t * (2.2 - k * .15) + k * .6
            src(c, col if k % 2 == 0 else acc, .72 * a); c.set_line_width(8 - k * .5)
            c.arc(cx, cy, r0, ang, ang + 2.4); c.stroke()
    elif style == "gears":
        for gx, gy, gr, spd in ((260, 200, 140, .8), (1660, 620, 160, -.7), (1540, 210, 100, 1.1)):
            src(c, col, .68 * a); c.set_line_width(8)
            c.arc(gx, gy, gr, 0, TAU); c.stroke()
            c.arc(gx, gy, gr * .45, 0, TAU); c.stroke()
            for k in range(10):
                ang = k * TAU / 10 + t * spd
                c.move_to(gx + math.cos(ang) * gr * .85, gy + math.sin(ang) * gr * .85)
                c.line_to(gx + math.cos(ang) * (gr + 24), gy + math.sin(ang) * (gr + 24)); c.stroke()
    elif style == "rift":
        pts = [(cx - 320, cy - 240), (cx - 120, cy - 80), (cx + 60, cy - 110), (cx + 280, cy + 210)]
        glow(c, cx, cy, 380, col, .42 * a)
        src(c, col, .92 * a); c.set_line_width(26); c.move_to(*pts[0])
        for pt in pts[1:]:
            c.line_to(*pt)
        c.stroke()
        src(c, acc, .95 * a); c.set_line_width(8); c.move_to(*pts[0])
        for pt in pts[1:]:
            c.line_to(*pt)
        c.stroke()
    else:
        # Frost / flame border
        for k in range(18):
            bx = k * (W / 17)
            h0 = 70 + math.sin(t * 4 + k) * 24
            src(c, col, .68 * a)
            c.move_to(bx - 65, H); c.line_to(bx, H - h0); c.line_to(bx + 65, H); c.close_path(); c.fill()
            src(c, acc, .55 * a)
            c.move_to(bx - 40, 0); c.line_to(bx, h0 * .7); c.line_to(bx + 40, 0); c.close_path(); c.fill()


def _fx(fid, th, tags, fn_name, kw):
    return (fid, th, tags, fn_name, kw)


EFFECTS_300 = [
    # ==================== 1. CINEMATIC FRAMINGS & POV (50) ====================
    _fx("fx_sniper_scope", "กล้องสไนเปอร์เล็งเป้า", ["framing", "action", "pov"], "frame", dict(col=(16, 18, 22), acc=(236, 72, 68), style="scope")),
    _fx("fx_telescope_scope", "กล้องโทรทรรศน์ดูดาว", ["framing", "space", "pov"], "frame", dict(col=(14, 18, 28), acc=(156, 212, 252), style="scope")),
    _fx("fx_microscope_view", "มุมมองกล้องจุลทรรศน์", ["framing", "science", "pov"], "frame", dict(col=(20, 24, 28), acc=(214, 228, 236), style="scope")),
    _fx("fx_periscope_sub", "กล้องปริทรรศน์เรือดำน้ำ", ["framing", "sea", "pov"], "frame", dict(col=(16, 28, 26), acc=(96, 236, 178), style="scope")),
    _fx("fx_night_vision", "แว่นมองกลางคืนสีเขียว NVG", ["framing", "night", "action"], "frame", dict(col=(10, 18, 12), acc=(72, 236, 108), style="nvg")),
    _fx("fx_thermal_vision", "กล้องตรวจจับความร้อนอินฟราเรด", ["framing", "scifi", "action"], "frame", dict(col=(24, 14, 42), acc=(246, 128, 48), style="nvg")),
    _fx("fx_gasmask_pov", "มองผ่านหน้ากากกันแก๊ส", ["framing", "horror", "postapoc"], "frame", dict(col=(28, 30, 26), acc=(142, 138, 98), style="nvg")),
    _fx("fx_diving_mask_pov", "มองผ่านหน้ากากดำน้ำ", ["framing", "sea", "pov"], "frame", dict(col=(18, 32, 46), acc=(92, 196, 232), style="oval")),
    _fx("fx_airplane_window", "มองผ่านหน้าต่างเครื่องบิน", ["framing", "travel", "pov"], "frame", dict(col=(218, 222, 228), acc=(168, 176, 186), style="oval")),
    _fx("fx_locket_oval", "กรอบล็อกเก็ตความทรงจำรูปไข่", ["framing", "drama", "memory"], "frame", dict(col=(42, 32, 26), acc=(228, 188, 78), style="oval")),
    _fx("fx_peephole_door", "ตาแมวหน้าประตูห้อง", ["framing", "horror", "mystery"], "frame", dict(col=(18, 16, 20), acc=(156, 126, 74), style="scope")),
    _fx("fx_prison_bars", "มองผ่านลูกกรงห้องขัง", ["framing", "prison", "mystery"], "frame", dict(col=(34, 38, 44), acc=(142, 150, 162), style="bars")),
    _fx("fx_bamboo_bars", "มองผ่านซี่ไม้ไผ่บ้านชนบท", ["framing", "thai", "village"], "frame", dict(col=(96, 76, 48), acc=(178, 148, 92), style="bars")),
    _fx("fx_forest_trunks", "แอบมองหลังแนวลำต้นไม้", ["framing", "forest", "horror"], "frame", dict(col=(36, 30, 26), acc=(72, 62, 52), style="bars")),
    _fx("fx_venetian_blinds", "เงาช่องมู่ลี่ออฟฟิศนัวร์", ["framing", "noir", "mystery"], "frame", dict(col=(20, 18, 22), acc=(124, 118, 108), style="blinds")),
    _fx("fx_shutter_slats", "มองลอดบานเกล็ดหน้าต่าง", ["framing", "thai", "interior"], "frame", dict(col=(44, 38, 34), acc=(118, 108, 96), style="blinds")),
    _fx("fx_stage_curtains", "ม่านกำมะหยี่แดงหน้าเวที", ["framing", "theatre", "drama"], "frame", dict(col=(146, 28, 36), acc=(232, 188, 74), style="curtains")),
    _fx("fx_blue_drapes", "ผ้าม่านหน้าต่างสีกรมท่า", ["framing", "interior"], "frame", dict(col=(38, 52, 86), acc=(178, 192, 214), style="curtains")),
    _fx("fx_ghost_drapes", "ผ้าม่านขาวปลิวในห้องร้าง", ["framing", "horror"], "frame", dict(col=(192, 204, 202), acc=(128, 142, 138), style="curtains")),
    _fx("fx_filmstrip_35mm", "กรอบฟิล์มหนัง 35 มม. วิ่ง", ["framing", "retro", "memory"], "frame", dict(col=(22, 22, 26), acc=(224, 214, 186), style="filmstrip")),
    _fx("fx_cinema_gold", "กรอบฟิล์มทองย้อนยุค", ["framing", "retro"], "frame", dict(col=(34, 26, 20), acc=(236, 198, 86), style="filmstrip")),
    _fx("fx_cctv_4split", "จอวงจรปิด 4 ช่องพร้อมไฟบันทึก", ["framing", "mystery", "modern"], "frame", dict(col=(24, 28, 32), acc=(236, 52, 52), style="split4")),
    _fx("fx_manga_4panel", "กรอบแบ่งช่องมังงะ 4 ช่อง", ["framing", "comic"], "frame", dict(col=(244, 244, 242), acc=(34, 36, 42), style="split4")),
    _fx("fx_cyber_split", "จอมอนิเตอร์ไซเบอร์แบ่ง 4 ช่อง", ["framing", "scifi", "cyberpunk"], "frame", dict(col=(26, 38, 56), acc=(72, 232, 248), style="split4")),
    _fx("fx_shattered_glass", "กระจกแตกร้าวทั้งหน้าจอ", ["framing", "action", "horror"], "frame", dict(col=(24, 28, 34), acc=(218, 236, 248), style="shattered")),
    _fx("fx_blood_crack", "เลนส์แตกร้าวสีแดงสยอง", ["framing", "horror"], "frame", dict(col=(34, 14, 18), acc=(218, 62, 62), style="shattered")),
    _fx("fx_ice_crack_pov", "น้ำแข็งร้าวบนหน้ากาก", ["framing", "ice", "action"], "frame", dict(col=(28, 48, 68), acc=(196, 242, 255), style="shattered")),
    _fx("fx_car_wipers", "กระจกหน้ารถปัดน้ำฝนทำงาน", ["framing", "modern", "rain"], "frame", dict(col=(24, 26, 30), acc=(96, 104, 114), style="wipers")),
    _fx("fx_drone_hud", "หน้าจอควบคุมกล้องโดรนบิน", ["framing", "modern", "tech"], "frame", dict(col=(20, 24, 30), acc=(96, 236, 152), style="hud")),
    _fx("fx_mech_cockpit_hud", "หน้าจอ HUD ในห้องคนขับหุ่นยนต์", ["framing", "scifi", "mecha"], "frame", dict(col=(22, 30, 44), acc=(72, 224, 252), style="hud")),
    _fx("fx_cyber_visor_hud", "มุมมองผ่านไวเซอร์ไซเบอร์ชมพู", ["framing", "scifi", "cyberpunk"], "frame", dict(col=(36, 22, 48), acc=(244, 86, 196), style="hud")),
    _fx("fx_combat_target_hud", "กรอบเล็งเป้าหมายสีแดง", ["framing", "scifi", "action"], "frame", dict(col=(32, 16, 18), acc=(246, 68, 68), style="hud")),
    _fx("fx_camcorder_90s", "กรอบกล้องวิดีโอยุค 90s", ["framing", "retro", "horror"], "frame", dict(col=(20, 22, 26), acc=(246, 244, 236), style="hud")),
    _fx("fx_polaroid_frame", "กรอบภาพถ่ายโพลารอยด์ขาว", ["framing", "memory", "modern"], "frame", dict(col=(242, 238, 228), acc=(196, 190, 178), style="border")),
    _fx("fx_kanok_gold_frame", "กรอบลายไทยสีทองอร่าม", ["framing", "thai", "period"], "frame", dict(col=(42, 24, 24), acc=(236, 198, 76), style="border")),
    _fx("fx_parchment_frame", "กรอบกระดาษโบราณขอบไหม้", ["framing", "period", "fantasy"], "frame", dict(col=(92, 66, 44), acc=(224, 202, 156), style="border")),
    _fx("fx_storybook_frame", "กรอบหนังสือนิทานสีครีม", ["framing", "fairy", "story"], "frame", dict(col=(118, 86, 56), acc=(244, 228, 186), style="border")),
    _fx("fx_neon_frame_cyan", "กรอบไฟนีออนสีฟ้าไซเบอร์", ["framing", "cyberpunk", "nightlife"], "frame", dict(col=(16, 20, 32), acc=(72, 232, 252), style="border")),
    _fx("fx_neon_frame_pink", "กรอบไฟนีออนสีชมพูคลับ", ["framing", "cyberpunk", "nightlife"], "frame", dict(col=(24, 14, 30), acc=(244, 88, 196), style="border")),
    _fx("fx_horror_black_frame", "กรอบมืดบีบอัดความอึดอัด", ["framing", "horror"], "frame", dict(col=(10, 10, 14), acc=(168, 38, 42), style="border")),
    _fx("fx_brass_steampunk", "กรอบทองเหลืองสตีมพังก์", ["framing", "steampunk", "period"], "frame", dict(col=(64, 46, 32), acc=(224, 178, 76), style="border")),
    _fx("fx_gothic_arch_frame", "กรอบหน้าต่างโค้งโกธิก", ["framing", "gothic", "horror"], "frame", dict(col=(24, 22, 30), acc=(128, 118, 142), style="oval")),
    _fx("fx_space_helmet_rim", "ขอบหมวกนักบินอวกาศมองออก", ["framing", "scifi", "space"], "frame", dict(col=(36, 42, 54), acc=(214, 226, 238), style="oval")),
    _fx("fx_shoji_peek", "แอบมองผ่านประตูบานเลื่อนญี่ปุ่น", ["framing", "japan", "period"], "frame", dict(col=(128, 92, 58), acc=(238, 232, 214), style="bars")),
    _fx("fx_elevator_close", "ประตูลิฟต์กำลังเลื่อนปิด", ["framing", "modern", "city"], "frame", dict(col=(136, 142, 152), acc=(72, 78, 88), style="curtains")),
    _fx("fx_temple_pillars", "มองผ่านแนวเสาวิหารสีแดงทอง", ["framing", "thai", "temple"], "frame", dict(col=(148, 38, 42), acc=(236, 196, 72), style="curtains")),
    _fx("fx_cave_mouth_frame", "มองออกจากปากถ้ำมืด", ["framing", "cave", "adventure"], "frame", dict(col=(28, 26, 32), acc=(78, 74, 82), style="oval")),
    _fx("fx_sniper_green", "กล้องเล็งไนท์วิชันสไนเปอร์", ["framing", "action"], "frame", dict(col=(12, 22, 16), acc=(96, 246, 128), style="scope")),
    _fx("fx_wizard_crystal_pov", "มองเหตุการณ์ผ่านลูกแก้วพยากรณ์", ["framing", "fantasy", "magic"], "frame", dict(col=(28, 18, 46), acc=(186, 128, 255), style="scope")),
    _fx("fx_train_window_frame", "มองวิวผ่านหน้าต่างรถไฟ", ["framing", "travel", "thai"], "frame", dict(col=(64, 72, 82), acc=(186, 194, 202), style="border")),

    # ==================== 2. WEATHER, LIGHTING & ATMOSPHERE (50) ====================
    _fx("fx_aurora_green", "แสงเหนือออโรราสีเขียวมรกต", ["weather", "night", "sky"], "atmo", dict(col=(72, 244, 168), acc=(118, 156, 248), style="aurora")),
    _fx("fx_aurora_purple", "แสงเหนือออโรราสีม่วงชมพู", ["weather", "night", "fantasy"], "atmo", dict(col=(186, 98, 246), acc=(244, 118, 198), style="aurora")),
    _fx("fx_aurora_gold", "แสงออโรราสีทองเหนือฟ้า", ["weather", "sky", "magic"], "atmo", dict(col=(246, 206, 78), acc=(248, 142, 72), style="aurora")),
    _fx("fx_meteor_shower", "ฝนดาวตกพาดผ่านท้องฟ้า", ["weather", "night", "sky"], "part", dict(col=(246, 236, 186), acc=(255, 255, 255), style="streak", count=35)),
    _fx("fx_shooting_cyan", "ดาวตกสีฟ้าคราม", ["weather", "space", "fantasy"], "part", dict(col=(118, 228, 255), acc=(255, 255, 255), style="streak", count=30)),
    _fx("fx_solar_eclipse", "สุริยุปราคาเต็มดวงวงแหวนไฟ", ["weather", "sky", "horror"], "atmo", dict(col=(248, 146, 48), acc=(255, 224, 126), style="eclipse")),
    _fx("fx_blood_eclipse", "จันทรุปราคาสีเลือด", ["weather", "horror", "night"], "atmo", dict(col=(224, 48, 48), acc=(255, 134, 112), style="eclipse")),
    _fx("fx_void_eclipse", "สุริยุปราคาสีม่วงต่างมิติ", ["weather", "fantasy", "scifi"], "atmo", dict(col=(168, 72, 246), acc=(224, 178, 255), style="eclipse")),
    _fx("fx_sakura_petals", "กลีบดอกซากุระปลิวตามลม", ["weather", "japan", "nature"], "part", dict(col=(246, 178, 202), acc=(255, 226, 236), style="petals", count=65)),
    _fx("fx_autumn_leaves", "ใบเมเปิลแดงส้มร่วงหล่น", ["weather", "nature", "autumn"], "part", dict(col=(224, 82, 46), acc=(244, 168, 52), style="petals", count=55)),
    _fx("fx_gold_leaves", "ใบไม้ทองคำปลิวอ่อนโยน", ["weather", "thai", "nature"], "part", dict(col=(244, 206, 72), acc=(255, 236, 146), style="petals", count=55)),
    _fx("fx_green_leaves", "ใบไม้เขียวปลิวกลางลมพัด", ["weather", "forest", "nature"], "part", dict(col=(92, 178, 86), acc=(148, 214, 112), style="petals", count=55)),
    _fx("fx_snow_blizzard", "พายุหิมะพัดเฉียงรุนแรง", ["weather", "ice", "winter"], "part", dict(col=(236, 244, 255), acc=(255, 255, 255), style="streak", count=95)),
    _fx("fx_sandstorm_gust", "พายุทรายทะเลทรายพัดกระหน่ำ", ["weather", "desert"], "part", dict(col=(214, 174, 112), acc=(236, 206, 152), style="streak", count=90)),
    _fx("fx_volcanic_ash", "เถ้าถ่านภูเขาไฟลอยคลุ้ง", ["weather", "fire", "horror"], "part", dict(col=(118, 114, 112), acc=(246, 134, 52), style="petals", count=70)),
    _fx("fx_fireflies_gold", "ฝูงหิ่งห้อยสีทองยามค่ำคืน", ["weather", "thai", "night"], "part", dict(col=(248, 224, 86), acc=(255, 250, 192), style="rise", count=55)),
    _fx("fx_spores_cyan", "ละอองสปอร์เรืองแสงสีฟ้า", ["weather", "fantasy", "cave"], "part", dict(col=(82, 232, 248), acc=(214, 252, 255), style="rise", count=60)),
    _fx("fx_spores_emerald", "ละอองสปอร์ป่าเวทมนตร์สีเขียว", ["weather", "fantasy", "forest"], "part", dict(col=(96, 242, 146), acc=(212, 255, 224), style="rise", count=60)),
    _fx("fx_embers_fire", "สะเก็ดไฟลอยขึ้นจากกองเพลิง", ["weather", "fire", "action"], "part", dict(col=(246, 112, 42), acc=(255, 224, 92), style="rise", count=70)),
    _fx("fx_embers_blue", "สะเก็ดไฟวิญญาณสีฟ้า", ["weather", "magic", "ghost"], "part", dict(col=(72, 186, 252), acc=(214, 246, 255), style="rise", count=65)),
    _fx("fx_embers_purple", "สะเก็ดพลังงานมืดสีม่วง", ["weather", "magic", "villain"], "part", dict(col=(186, 82, 246), acc=(244, 198, 255), style="rise", count=65)),
    _fx("fx_bubbles_sea", "ฟองอากาศใต้น้ำลอยขึ้น", ["weather", "sea", "water"], "part", dict(col=(156, 224, 248), acc=(236, 250, 255), style="bubbles", count=45)),
    _fx("fx_soap_bubbles", "ฟองสบู่สีรุ้งลอยฟุ้ง", ["weather", "happy", "cute"], "part", dict(col=(244, 186, 236), acc=(186, 238, 255), style="bubbles", count=40)),
    _fx("fx_rainbow_arc", "สายรุ้งโค้งหลังฝนตก", ["weather", "sky", "happy"], "atmo", dict(col=(236, 186, 92), acc=(118, 206, 248), style="rainbow")),
    _fx("fx_godrays_warm", "ลำแสงอาทิตย์สาดส่องอุ่น", ["lighting", "day", "nature"], "atmo", dict(col=(255, 236, 168), acc=(255, 250, 212), style="godrays")),
    _fx("fx_godrays_underwater", "ลำแสงแดดลอดผิวน้ำทะเล", ["lighting", "sea", "water"], "atmo", dict(col=(128, 226, 242), acc=(196, 248, 255), style="godrays")),
    _fx("fx_godrays_moon", "ลำแสงจันทร์สีเงินลอดป่า", ["lighting", "night", "horror"], "atmo", dict(col=(186, 212, 242), acc=(224, 238, 255), style="godrays")),
    _fx("fx_godrays_magic", "ลำแสงเวทมนตร์สีม่วงทอง", ["lighting", "fantasy", "magic"], "atmo", dict(col=(214, 146, 248), acc=(255, 236, 178), style="godrays")),
    _fx("fx_police_strobe", "แสงไฟไซเรนตำรวจแดง-น้ำเงินวาบ", ["lighting", "police", "mystery"], "atmo", dict(col=(244, 48, 52), acc=(48, 128, 248), style="strobe")),
    _fx("fx_club_strobe", "แสงไฟไนต์คลับชมพู-ฟ้า", ["lighting", "nightlife", "music"], "atmo", dict(col=(244, 72, 192), acc=(62, 224, 252), style="strobe")),
    _fx("fx_alarm_strobe", "แสงไฟสัญญาณเตือนภัยสีแดงส้ม", ["lighting", "scifi", "action"], "atmo", dict(col=(246, 52, 48), acc=(246, 162, 48), style="strobe")),
    _fx("fx_spotlight_stage", "ไฟสปอตไลต์ส่องกลางเวที", ["lighting", "drama", "theatre"], "atmo", dict(col=(255, 240, 186), acc=(255, 255, 255), style="spotlight")),
    _fx("fx_spotlight_interrog", "ไฟสปอตไลต์ห้องสอบสวน", ["lighting", "mystery", "noir"], "atmo", dict(col=(224, 238, 242), acc=(186, 206, 214), style="spotlight")),
    _fx("fx_spotlight_ghost", "แสงส่องสีเขียวหลอนกลางมืด", ["lighting", "horror"], "atmo", dict(col=(118, 246, 168), acc=(178, 255, 206), style="spotlight")),
    _fx("fx_neon_rain_cyan", "ฝนตกสะท้อนแสงนีออนสีฟ้า", ["weather", "cyberpunk", "rain"], "part", dict(col=(82, 224, 252), acc=(214, 248, 255), style="streak", count=90)),
    _fx("fx_neon_rain_pink", "ฝนตกสะท้อนแสงนีออนสีชมพู", ["weather", "cyberpunk", "rain"], "part", dict(col=(244, 92, 198), acc=(255, 206, 242), style="streak", count=90)),
    _fx("fx_acid_rain", "ฝนกรดสีเขียวพิษ", ["weather", "postapoc", "horror"], "part", dict(col=(134, 236, 78), acc=(212, 255, 146), style="streak", count=85)),
    _fx("fx_blood_rain", "ฝนสีเลือดสยองขวัญ", ["weather", "horror"], "part", dict(col=(196, 36, 42), acc=(236, 82, 82), style="streak", count=85)),
    _fx("fx_warm_sunset_wash", "ย้อมแสงทองยามพระอาทิตย์ตก", ["lighting", "dusk", "romance"], "atmo", dict(col=(246, 138, 68), acc=(248, 206, 118), style="wash")),
    _fx("fx_cold_winter_wash", "ย้อมแสงหนาวเยือกเย็นสีฟ้า", ["lighting", "ice", "sad"], "atmo", dict(col=(78, 136, 198), acc=(168, 214, 242), style="wash")),
    _fx("fx_toxic_fog_wash", "หมอกพิษสีเขียวคลุ้งทั้งฉาก", ["weather", "horror", "postapoc"], "atmo", dict(col=(92, 168, 72), acc=(156, 214, 96), style="wash")),
    _fx("fx_dream_pink_wash", "แสงฟุ้งชวนฝันสีชมพูม่วง", ["lighting", "dream", "romance"], "atmo", dict(col=(236, 142, 198), acc=(168, 128, 236), style="wash")),
    _fx("fx_noir_cold_wash", "แสงนัวร์สีครามมืด", ["lighting", "noir", "mystery"], "atmo", dict(col=(28, 38, 62), acc=(58, 72, 96), style="wash")),
    _fx("fx_campfire_pulse", "แสงกองไฟวูบวาบอบอุ่น", ["lighting", "night", "camp"], "atmo", dict(col=(246, 146, 52), acc=(255, 206, 98), style="pulse_border")),
    _fx("fx_dandelion_seeds", "ปุยดอกแดนดิไลออนลอยตามลม", ["weather", "nature", "calm"], "part", dict(col=(248, 246, 238), acc=(255, 255, 255), style="rise", count=45)),
    _fx("fx_confetti_party", "กระดาษสีฉลองโปรยปราย", ["weather", "party", "happy"], "part", dict(col=(246, 92, 142), acc=(248, 206, 58), style="petals", count=75)),
    _fx("fx_confetti_gold", "ริบบิ้นทองคำโปรยฉลอง", ["weather", "party", "royal"], "part", dict(col=(244, 198, 62), acc=(255, 236, 148), style="petals", count=70)),
    _fx("fx_synth_grid_floor", "เส้นกริดเลเซอร์ซินธ์เวฟ", ["lighting", "cyberpunk", "retro"], "atmo", dict(col=(244, 78, 196), acc=(72, 232, 252), style="laser_grid")),
    _fx("fx_cyber_grid_green", "เส้นกริดเลเซอร์สีเขียวดิจิทัล", ["lighting", "scifi", "tech"], "atmo", dict(col=(72, 236, 134), acc=(142, 252, 178), style="laser_grid")),
    _fx("fx_heat_haze_wash", "ไอร้อนทะเลทรายแผดเผา", ["weather", "desert", "day"], "atmo", dict(col=(246, 186, 86), acc=(236, 128, 52), style="wash")),

    # ==================== 3. HORROR, GLITCH & PARANORMAL (50) ====================
    _fx("fx_glitch_rgb", "ภาพกระตุก Glitch แดง-ฟ้า", ["horror", "scifi", "glitch"], "hor", dict(col=(244, 58, 72), acc=(72, 236, 252), style="glitch")),
    _fx("fx_glitch_green", "ภาพรวนดิจิทัลสีเขียว", ["scifi", "glitch", "horror"], "hor", dict(col=(72, 242, 128), acc=(236, 255, 240), style="glitch")),
    _fx("fx_glitch_purple", "ภาพฉีกขาดต่างมิติสีม่วง", ["horror", "fantasy", "glitch"], "hor", dict(col=(186, 68, 246), acc=(244, 102, 198), style="glitch")),
    _fx("fx_glitch_bw", "สัญญาณภาพรบกวนขาวดำ", ["horror", "retro", "glitch"], "hor", dict(col=(236, 238, 242), acc=(48, 52, 58), style="glitch")),
    _fx("fx_vhs_tracking", "แถบเทป VHS เลื่อนรบกวน", ["horror", "retro", "mystery"], "hor", dict(col=(224, 232, 238), acc=(148, 162, 172), style="vhs")),
    _fx("fx_blood_drips_top", "เลือดหยดไหลจากขอบจอด้านบน", ["horror", "gore", "scare"], "hor", dict(col=(176, 24, 30), acc=(118, 16, 20), style="blood_drip")),
    _fx("fx_black_ichor_drip", "น้ำหมึกดำอาถรรพ์ไหลย้อย", ["horror", "occult"], "hor", dict(col=(22, 20, 26), acc=(46, 38, 52), style="blood_drip")),
    _fx("fx_slime_drip_green", "เมือกพิษสีเขียวหยดจากขอบจอ", ["horror", "monster"], "hor", dict(col=(104, 214, 72), acc=(168, 246, 118), style="blood_drip")),
    _fx("fx_shadow_tendrils", "รยางค์เงาดำคืบคลานจากขอบจอ", ["horror", "scare", "monster"], "hor", dict(col=(18, 16, 24), acc=(42, 36, 52), style="tendrils")),
    _fx("fx_vine_tendrils", "เถาวัลย์หนามเลื้อยพันขอบจอ", ["horror", "forest", "fantasy"], "hor", dict(col=(42, 74, 46), acc=(84, 134, 68), style="tendrils")),
    _fx("fx_blood_tendrils", "เส้นเลือดมืดแผ่ซ่านขอบจอ", ["horror", "scare"], "hor", dict(col=(136, 26, 34), acc=(206, 48, 52), style="tendrils")),
    _fx("fx_watching_eyes_red", "ดวงตาสีแดงหลายคู่จ้องจากความมืด", ["horror", "night", "scare"], "hor", dict(col=(236, 48, 48), acc=(255, 134, 118), style="watching_eyes")),
    _fx("fx_watching_eyes_grn", "ดวงตาสีเขียวผีปอบในความมืด", ["horror", "thai", "night"], "hor", dict(col=(104, 246, 136), acc=(212, 255, 224), style="watching_eyes")),
    _fx("fx_watching_eyes_yel", "ดวงตาสีเหลืองสัตว์ป่ากลางคืน", ["horror", "forest", "night"], "hor", dict(col=(246, 206, 56), acc=(255, 246, 168), style="watching_eyes")),
    _fx("fx_watching_eyes_wht", "ดวงตาสีขาวว่างเปล่าในเงา", ["horror", "ghost"], "hor", dict(col=(214, 232, 248), acc=(255, 255, 255), style="watching_eyes")),
    _fx("fx_ecg_heartbeat", "เส้นกราฟหัวใจเต้นสีเขียว", ["horror", "medical", "suspense"], "hor", dict(col=(82, 246, 136), acc=(196, 255, 214), style="ecg")),
    _fx("fx_ecg_critical", "เส้นกราฟหัวใจวิกฤตสีแดง", ["horror", "medical", "drama"], "hor", dict(col=(244, 58, 62), acc=(255, 168, 168), style="ecg")),
    _fx("fx_cobwebs_corners", "ใยแมงมุมเกาะครบสี่มุมจอ", ["horror", "gothic", "ruins"], "hor", dict(col=(186, 192, 198), acc=(224, 228, 234), style="cobweb")),
    _fx("fx_nightmare_spiral", "วังวนฝันร้ายหมุนเวียนหัว", ["horror", "dream", "psycho"], "hor", dict(col=(156, 58, 198), acc=(224, 134, 252), style="spiral")),
    _fx("fx_hypnosis_spiral", "วงก้นหอยสะกดจิตขาวดำ", ["horror", "mystery", "comic"], "hor", dict(col=(236, 236, 236), acc=(34, 34, 38), style="spiral")),
    _fx("fx_red_spiral_mad", "วังวนความคลุ้มคลั่งสีแดง", ["horror", "psycho"], "hor", dict(col=(214, 42, 48), acc=(255, 128, 118), style="spiral")),
    _fx("fx_film_scratches", "รอยขีดข่วนฟิล์มหนังเก่า", ["horror", "retro", "memory"], "hor", dict(col=(232, 226, 206), acc=(236, 232, 218), style="scratches")),
    _fx("fx_dark_scratches", "รอยขีดข่วนสีดำสยอง", ["horror", "retro"], "hor", dict(col=(24, 24, 28), acc=(36, 34, 38), style="scratches")),
    _fx("fx_dread_red_pulse", "ขอบจอสีแดงเต้นตามความหวาดกลัว", ["horror", "panic", "scare"], "atmo", dict(col=(196, 24, 32), acc=(128, 18, 24), style="pulse_border")),
    _fx("fx_ghost_green_pulse", "ไอวิญญาณสีเขียวล้อมขอบจอ", ["horror", "thai", "ghost"], "atmo", dict(col=(78, 214, 128), acc=(52, 146, 92), style="pulse_border")),
    _fx("fx_curse_violet_pulse", "พลังคำสาปสีม่วงแผ่ซ่าน", ["horror", "occult"], "atmo", dict(col=(142, 52, 198), acc=(96, 36, 138), style="pulse_border")),
    _fx("fx_blackout_pulse", "ความมืดบีบเข้าหาใจกลางจอ", ["horror", "panic"], "atmo", dict(col=(10, 10, 14), acc=(24, 22, 32), style="pulse_border")),
    _fx("fx_ghost_wisps_rise", "ดวงวิญญาณสีเขียวลอยทั่วฉาก", ["horror", "thai", "ghost"], "part", dict(col=(112, 246, 168), acc=(224, 255, 234), style="rise", count=35)),
    _fx("fx_soul_orbs_blue", "ดวงวิญญาณสีฟ้าลอยอ้อยอิ่ง", ["horror", "ghost"], "part", dict(col=(96, 196, 248), acc=(224, 246, 255), style="rise", count=35)),
    _fx("fx_cursed_talisman_fly", "แผ่นยันต์อาคมปลิวว่อน", ["horror", "thai", "occult"], "part", dict(col=(236, 206, 96), acc=(206, 48, 48), style="petals", count=40)),
    _fx("fx_black_feathers", "ขนอีกาสีดำปลิวร่วงหล่น", ["horror", "gothic"], "part", dict(col=(32, 32, 38), acc=(58, 56, 68), style="petals", count=50)),
    _fx("fx_white_feathers", "ขนนกสีขาวบริสุทธิ์ร่วงหล่น", ["fantasy", "angel", "drama"], "part", dict(col=(244, 246, 250), acc=(218, 226, 236), style="petals", count=50)),
    _fx("fx_curse_seal_ring", "วงยันต์อาคมสีแดงกลางจอ", ["horror", "occult"], "magic", dict(col=(218, 48, 52), acc=(246, 198, 72), style="magic_circle")),
    _fx("fx_spirit_rift", "รอยแยกมิติวิญญาณสีเขียว", ["horror", "ghost"], "magic", dict(col=(96, 242, 152), acc=(224, 255, 234), style="rift")),
    _fx("fx_blood_rift", "รอยแยกมิติสีเลือด", ["horror", "occult"], "magic", dict(col=(214, 42, 48), acc=(255, 168, 158), style="rift")),
    _fx("fx_glitch_gold", "ภาพรวนสีทองย้อนเวลา", ["mystery", "scifi", "glitch"], "hor", dict(col=(246, 206, 72), acc=(255, 246, 198), style="glitch")),
    _fx("fx_horror_ink_splash", "หมึกดำสาดกระเซ็นขอบจอ", ["horror", "art"], "comic", dict(col=(16, 16, 22), acc=(48, 44, 54), style="ink_splash")),
    _fx("fx_blood_splash_edge", "เลือดสาดกระเซ็นขอบจอ", ["horror", "action"], "comic", dict(col=(168, 24, 30), acc=(214, 48, 52), style="ink_splash")),
    _fx("fx_panic_shockwave", "คลื่นช็อกสีแดงแผ่จากกลางจอ", ["horror", "scare"], "comic", dict(col=(224, 48, 52), acc=(255, 168, 156), style="shockwave")),
    _fx("fx_whisper_waves", "คลื่นเสียงกระซิบหลอนรอบจอ", ["horror", "ghost"], "comic", dict(col=(156, 224, 198), acc=(214, 246, 234), style="shockwave")),
    _fx("fx_frost_dread", "ความหนาวเย็นยะเยือกจับขอบจอ", ["horror", "ghost", "ice"], "magic", dict(col=(156, 214, 242), acc=(224, 246, 255), style="border_elem")),
    _fx("fx_hellfire_border", "เปลวไฟนรกลุกโชนขอบจอ", ["horror", "demon", "fire"], "magic", dict(col=(224, 62, 38), acc=(248, 186, 52), style="border_elem")),
    _fx("fx_shadow_fire_border", "เพลิงทมิฬสีม่วงลุกขอบจอ", ["horror", "villain"], "magic", dict(col=(96, 36, 148), acc=(196, 86, 246), style="border_elem")),
    _fx("fx_static_lightning", "สายฟ้าผ่าสว่างวาบกลางคืน", ["horror", "weather", "scare"], "magic", dict(col=(178, 218, 255), acc=(255, 255, 255), style="lightning")),
    _fx("fx_crimson_lightning", "สายฟ้าสีเลือดผ่าลงมา", ["horror", "boss", "scare"], "magic", dict(col=(236, 52, 62), acc=(255, 206, 206), style="lightning")),
    _fx("fx_green_lightning", "สายฟ้าอาคมสีเขียวผ่า", ["horror", "occult"], "magic", dict(col=(96, 246, 142), acc=(224, 255, 232), style="lightning")),
    _fx("fx_vhs_horror_red", "เทปสยองขวัญสัญญาณแดง", ["horror", "retro"], "hor", dict(col=(214, 52, 58), acc=(142, 42, 46), style="vhs")),
    _fx("fx_ecg_blue", "เส้นคลื่นชีพจรห้องแล็บสีฟ้า", ["scifi", "medical"], "hor", dict(col=(72, 218, 252), acc=(206, 246, 255), style="ecg")),
    _fx("fx_spider_webs_gold", "ใยแมงมุมสีทองในสุสานโบราณ", ["mystery", "ancient"], "hor", dict(col=(214, 184, 108), acc=(244, 224, 156), style="cobweb")),
    _fx("fx_void_vortex", "หลุมดำดูดกลืนกลางหน้าจอ", ["horror", "scifi", "boss"], "magic", dict(col=(42, 26, 68), acc=(186, 82, 248), style="vortex")),

    # ==================== 4. DETECTIVE, COMIC & STORYTELLING (50) ====================
    _fx("fx_red_string_web", "ใยด้ายแดงโยงเบาะแสคดี", ["mystery", "detective"], "comic", dict(col=(214, 44, 48), acc=(246, 206, 62), style="clue_web")),
    _fx("fx_cyan_data_web", "โครงข่ายเชื่อมโยงข้อมูลสีฟ้า", ["mystery", "scifi", "tech"], "comic", dict(col=(72, 218, 252), acc=(244, 248, 255), style="clue_web")),
    _fx("fx_gold_fate_web", "เส้นด้ายโชคชะตาสีทอง", ["fantasy", "drama"], "comic", dict(col=(244, 198, 68), acc=(255, 244, 186), style="clue_web")),
    _fx("fx_speed_white", "เส้นความเร็วอนิเมะสีขาว", ["comic", "action"], "comic", dict(col=(255, 255, 255), acc=(214, 224, 236), style="speed_radial")),
    _fx("fx_speed_black", "เส้นความเร็วเข้มสีดำตกใจ", ["comic", "shock"], "comic", dict(col=(24, 24, 30), acc=(62, 64, 72), style="speed_radial")),
    _fx("fx_speed_red", "เส้นความเร็วเดือดสีแดง", ["comic", "angry", "action"], "comic", dict(col=(236, 58, 52), acc=(255, 186, 92), style="speed_radial")),
    _fx("fx_speed_gold", "เส้นความเร็วประกายทอง", ["comic", "happy", "hero"], "comic", dict(col=(248, 212, 72), acc=(255, 248, 196), style="speed_radial")),
    _fx("fx_speed_cyan", "เส้นความเร็วสายฟ้าสีฟ้า", ["comic", "scifi", "action"], "comic", dict(col=(78, 224, 255), acc=(214, 248, 255), style="speed_radial")),
    _fx("fx_dash_white", "เส้นพุ่งแนวนอนความเร็วสูง", ["comic", "action", "run"], "comic", dict(col=(248, 250, 255), acc=(196, 214, 232), style="speed_horiz")),
    _fx("fx_dash_gold", "เส้นพุ่งแนวนอนสีทอง", ["comic", "action", "hero"], "comic", dict(col=(248, 212, 76), acc=(255, 244, 186), style="speed_horiz")),
    _fx("fx_dash_pink", "เส้นพุ่งคอมเมดี้สีชมพู", ["comic", "happy"], "comic", dict(col=(244, 128, 188), acc=(255, 214, 236), style="speed_horiz")),
    _fx("fx_dash_red", "เส้นพุ่งโกรธจัดสีแดง", ["comic", "angry"], "comic", dict(col=(236, 62, 58), acc=(255, 156, 134), style="speed_horiz")),
    _fx("fx_impact_star_gold", "แฉกดาวกระแทกสีทอง", ["comic", "action"], "comic", dict(col=(248, 206, 56), acc=(255, 248, 212), style="star")),
    _fx("fx_impact_star_red", "แฉกระเบิดตกใจสีแดง", ["comic", "shock"], "comic", dict(col=(236, 56, 52), acc=(255, 224, 96), style="star")),
    _fx("fx_impact_star_cyan", "แฉกประกายปิ๊งไอเดียสีฟ้า", ["comic", "happy"], "comic", dict(col=(78, 224, 252), acc=(236, 252, 255), style="star")),
    _fx("fx_impact_star_pink", "แฉกฟรุ้งฟริ้งสีชมพู", ["comic", "love"], "comic", dict(col=(246, 118, 186), acc=(255, 228, 244), style="star")),
    _fx("fx_stamp_classified", "กรอบตราประทับลับสีแดง", ["mystery", "detective"], "comic", dict(col=(206, 42, 46), acc=(206, 42, 46), style="stamp")),
    _fx("fx_stamp_solved", "กรอบตราประทับปิดคดีสีเขียว", ["mystery", "detective"], "comic", dict(col=(52, 168, 92), acc=(52, 168, 92), style="stamp")),
    _fx("fx_stamp_warning", "กรอบตราประทับเตือนสีเหลือง", ["scifi", "action"], "comic", dict(col=(236, 182, 42), acc=(236, 182, 42), style="stamp")),
    _fx("fx_stamp_blue", "กรอบตราประทับอนุมัติสีน้ำเงิน", ["modern", "office"], "comic", dict(col=(52, 118, 214), acc=(52, 118, 214), style="stamp")),
    _fx("fx_music_notes_gold", "ตัวโน้ตดนตรีสีทองลอยฟุ้ง", ["comic", "music", "happy"], "part", dict(col=(246, 198, 62), acc=(255, 236, 146), style="notes", count=35)),
    _fx("fx_music_notes_pink", "ตัวโน้ตเพลงป๊อปสีชมพูฟ้า", ["comic", "music", "modern"], "part", dict(col=(244, 102, 186), acc=(78, 214, 248), style="notes", count=35)),
    _fx("fx_music_notes_dark", "ตัวโน้ตหลอนสีดำม่วง", ["horror", "music"], "part", dict(col=(54, 42, 74), acc=(168, 92, 218), style="notes", count=30)),
    _fx("fx_hearts_pink", "หัวใจสีชมพูลอยฟุ้งอินเลิฟ", ["comic", "love", "happy"], "part", dict(col=(244, 96, 148), acc=(255, 178, 206), style="hearts", count=40)),
    _fx("fx_hearts_red", "หัวใจสีแดงสดลอยขึ้น", ["comic", "love"], "part", dict(col=(224, 48, 62), acc=(246, 134, 148), style="hearts", count=40)),
    _fx("fx_hearts_gold", "หัวใจสีทองอบอุ่น", ["comic", "happy", "family"], "part", dict(col=(246, 198, 72), acc=(255, 236, 168), style="hearts", count=35)),
    _fx("fx_money_bills", "ธนบัตรปลิวว่อนเต็มจอ", ["comic", "modern", "rich"], "part", dict(col=(82, 168, 96), acc=(156, 214, 142), style="petals", count=55)),
    _fx("fx_gold_coins_rain", "เหรียญทองคำโปรยปราย", ["comic", "fantasy", "rich"], "part", dict(col=(244, 198, 56), acc=(255, 236, 134), style="bubbles", count=45)),
    _fx("fx_sparkle_shimmer", "ประกายวิบวับทั่วจอ", ["comic", "happy", "cute"], "part", dict(col=(255, 236, 134), acc=(255, 255, 255), style="rise", count=50)),
    _fx("fx_sparkle_pink", "ประกายฟรุ้งฟริ้งสีชมพู", ["comic", "cute", "love"], "part", dict(col=(248, 152, 212), acc=(255, 236, 248), style="rise", count=50)),
    _fx("fx_gloom_rain_blue", "ฝนซึมเศร้าสีหม่น", ["comic", "sad", "drama"], "part", dict(col=(118, 146, 178), acc=(168, 192, 214), style="streak", count=65)),
    _fx("fx_sweat_drops_fx", "หยดเหงื่อตกทั่วหน้าจอ", ["comic", "panic"], "part", dict(col=(142, 214, 248), acc=(224, 248, 255), style="bubbles", count=35)),
    _fx("fx_shockwave_white", "คลื่นกระแทกสีขาวคอมเมดี้", ["comic", "action"], "comic", dict(col=(248, 250, 255), acc=(214, 226, 238), style="shockwave")),
    _fx("fx_shockwave_gold", "คลื่นพลังสีทองกระจาย", ["comic", "hero"], "comic", dict(col=(248, 206, 62), acc=(255, 244, 176), style="shockwave")),
    _fx("fx_shockwave_cyan", "คลื่นโซนิคสีฟ้า", ["comic", "scifi"], "comic", dict(col=(78, 224, 252), acc=(206, 248, 255), style="shockwave")),
    _fx("fx_comic_halftone_red", "ขอบการ์ตูนเดือดสีแดง", ["comic", "angry"], "atmo", dict(col=(224, 58, 52), acc=(246, 146, 62), style="pulse_border")),
    _fx("fx_comic_happy_sun", "รัศมีอารมณ์ดีสีเหลืองส้ม", ["comic", "happy"], "atmo", dict(col=(248, 206, 68), acc=(255, 236, 146), style="godrays")),
    _fx("fx_memory_gold_wash", "ย้อมสีความทรงจำสีทองอุ่น", ["drama", "memory"], "atmo", dict(col=(226, 188, 118), acc=(186, 146, 88), style="wash")),
    _fx("fx_drama_blue_wash", "ย้อมสีดราม่าเศร้าสีน้ำเงิน", ["drama", "sad"], "atmo", dict(col=(52, 82, 134), acc=(96, 128, 176), style="wash")),
    _fx("fx_flashback_vignette", "ขอบฟุ้งย้อนอดีตสีซีเปีย", ["drama", "memory"], "atmo", dict(col=(156, 122, 82), acc=(214, 186, 136), style="pulse_border")),
    _fx("fx_spotlight_comedy", "สปอตไลต์ส่องมุกตลก", ["comic", "theatre"], "atmo", dict(col=(255, 236, 142), acc=(255, 255, 255), style="spotlight")),
    _fx("fx_ink_pop_yellow", "หมึกสีเหลืองสาดสไตล์ป๊อปอาร์ต", ["comic", "art"], "comic", dict(col=(246, 206, 52), acc=(255, 236, 134), style="ink_splash")),
    _fx("fx_ink_pop_cyan", "หมึกสีฟ้าสาดสไตล์ป๊อปอาร์ต", ["comic", "art"], "comic", dict(col=(68, 206, 244), acc=(186, 244, 255), style="ink_splash")),
    _fx("fx_ink_pop_pink", "หมึกสีชมพูสาดสไตล์ป๊อปอาร์ต", ["comic", "art"], "comic", dict(col=(242, 92, 172), acc=(255, 192, 224), style="ink_splash")),
    _fx("fx_star_notes_mix", "โน้ตเพลงเรืองแสงสีฟ้า", ["music", "modern"], "part", dict(col=(82, 214, 252), acc=(224, 248, 255), style="notes", count=35)),
    _fx("fx_paper_fly_office", "เอกสารปลิวว่อนในออฟฟิศ", ["comic", "office"], "part", dict(col=(244, 242, 236), acc=(214, 218, 224), style="petals", count=45)),
    _fx("fx_detective_radar", "เรดาร์ตามสัญญาณ GPS", ["mystery", "modern", "detective"], "magic", dict(col=(72, 228, 152), acc=(246, 72, 68), style="radar")),
    _fx("fx_crime_spotlight", "ไฟฉายเฮลิคอปเตอร์ตำรวจส่อง", ["mystery", "police", "night"], "atmo", dict(col=(236, 244, 255), acc=(142, 186, 242), style="spotlight")),
    _fx("fx_comic_dizzy_spiral", "วงหมุนมึนงงสีเหลืองฟ้า", ["comic", "dizzy"], "hor", dict(col=(246, 206, 62), acc=(78, 196, 242), style="spiral")),
    _fx("fx_dramatic_freeze", "แสงขาวกระแทกหยุดภาพ", ["comic", "drama", "action"], "comic", dict(col=(255, 255, 255), acc=(248, 224, 128), style="star")),

    # ==================== 5. HISTORICAL, CULTURAL & ACTION SLASH (50) ====================
    _fx("fx_slash_silver", "รอยฟันดาบสีเงินเฉียง", ["period", "action", "fight"], "comic", dict(col=(206, 224, 242), acc=(255, 255, 255), style="slash")),
    _fx("fx_slash_crimson", "รอยฟันดาบสีแดงเพลิง", ["period", "action", "fight"], "comic", dict(col=(236, 52, 52), acc=(255, 224, 134), style="slash")),
    _fx("fx_slash_gold", "รอยฟันดาบศักดิ์สิทธิ์สีทอง", ["period", "thai", "hero"], "comic", dict(col=(246, 198, 56), acc=(255, 248, 206), style="slash")),
    _fx("fx_slash_ice", "รอยฟันดาบเหมันต์สีฟ้า", ["fantasy", "action", "ice"], "comic", dict(col=(96, 214, 252), acc=(236, 252, 255), style="slash")),
    _fx("fx_slash_emerald", "รอยฟันดาบวายุสีเขียว", ["fantasy", "action", "wind"], "comic", dict(col=(78, 232, 136), acc=(224, 255, 236), style="slash")),
    _fx("fx_slash_violet", "รอยฟันดาบเงามืดสีม่วง", ["fantasy", "action", "villain"], "comic", dict(col=(168, 62, 236), acc=(244, 198, 255), style="slash")),
    _fx("fx_cross_slash_wht", "รอยฟันกากบาทดาบคู่สีขาว", ["period", "action", "fight"], "comic", dict(col=(214, 232, 248), acc=(255, 255, 255), style="cross_slash")),
    _fx("fx_cross_slash_red", "รอยฟันกากบาทดาบคู่สีแดง", ["period", "action", "fight"], "comic", dict(col=(236, 52, 56), acc=(255, 214, 146), style="cross_slash")),
    _fx("fx_cross_slash_gold", "รอยฟันกากบาทสีทองอยุธยา", ["period", "thai", "action"], "comic", dict(col=(246, 198, 58), acc=(255, 248, 206), style="cross_slash")),
    _fx("fx_cross_slash_cyan", "รอยฟันเลเซอร์กากบาทสีฟ้า", ["scifi", "action", "fight"], "comic", dict(col=(72, 224, 252), acc=(236, 252, 255), style="cross_slash")),
    _fx("fx_yi_peng_lanterns", "โคมลอยยี่เป็งลอยเต็มท้องฟ้า", ["period", "thai", "lanna", "festival"], "part", dict(col=(248, 174, 62), acc=(255, 234, 152), style="lanterns", count=38)),
    _fx("fx_red_lanterns_sky", "โคมแดงจีนลอยสว่างยามค่ำ", ["period", "china", "festival"], "part", dict(col=(224, 56, 48), acc=(248, 206, 92), style="lanterns", count=35)),
    _fx("fx_gold_leaf_drift", "ทองคำเปลวปลิวระยิบระยับ", ["period", "thai", "temple"], "part", dict(col=(244, 202, 62), acc=(255, 242, 168), style="petals", count=55)),
    _fx("fx_lotus_petals", "กลีบดอกบัวสีชมพูโปรยปราย", ["period", "thai", "temple"], "part", dict(col=(242, 156, 186), acc=(255, 226, 236), style="petals", count=55)),
    _fx("fx_jasmine_petals", "กลีบดอกมะลิสีขาวหอมละมุน", ["period", "thai", "festival"], "part", dict(col=(246, 246, 240), acc=(224, 236, 214), style="petals", count=55)),
    _fx("fx_incense_ribbons", "ควันธูปลอยเอื่อยขึ้นสู่ฟ้า", ["period", "thai", "temple"], "part", dict(col=(214, 218, 222), acc=(236, 238, 242), style="rise", count=40)),
    _fx("fx_sumie_ink_splash", "หมึกพู่กันจีนสาดทรงพลัง", ["period", "china", "japan"], "comic", dict(col=(26, 28, 34), acc=(72, 76, 84), style="ink_splash")),
    _fx("fx_gold_ink_splash", "หมึกทองพู่กันโบราณสาด", ["period", "thai", "royal"], "comic", dict(col=(236, 192, 62), acc=(255, 234, 134), style="ink_splash")),
    _fx("fx_arrow_volley", "ห่าลูกธนูพุ่งเต็มท้องฟ้า", ["period", "war", "action"], "part", dict(col=(142, 98, 62), acc=(214, 58, 48), style="streak", count=65)),
    _fx("fx_fire_arrows", "ห่าธนูไฟพุ่งกลางคืน", ["period", "war", "fire"], "part", dict(col=(246, 118, 42), acc=(255, 224, 92), style="streak", count=60)),
    _fx("fx_battle_embers", "สะเก็ดไฟสมรภูมิสงคราม", ["period", "war", "fire"], "part", dict(col=(236, 98, 42), acc=(255, 198, 72), style="rise", count=75)),
    _fx("fx_drum_shockwave", "คลื่นเสียงกลองศึกสะเทือน", ["period", "war", "thai"], "comic", dict(col=(236, 168, 58), acc=(255, 228, 146), style="shockwave")),
    _fx("fx_gong_ripple", "คลื่นเสียงฆ้องวัดกังวาน", ["period", "thai", "temple"], "comic", dict(col=(244, 206, 86), acc=(255, 242, 176), style="shockwave")),
    _fx("fx_shadow_puppet_glow", "แสงจอผ้าหนังตะลุงอบอุ่น", ["period", "thai", "south"], "atmo", dict(col=(246, 186, 86), acc=(196, 118, 48), style="spotlight")),
    _fx("fx_temple_gold_rays", "ลำแสงทองสาดส่องในโบสถ์", ["period", "thai", "temple"], "atmo", dict(col=(255, 224, 128), acc=(255, 246, 196), style="godrays")),
    _fx("fx_bamboo_leaves_wind", "ใบไผ่เขียวพัดปลิวฉากยุทธภพ", ["period", "china", "wuxia"], "part", dict(col=(78, 152, 72), acc=(134, 196, 98), style="petals", count=60)),
    _fx("fx_sakura_storm", "พายุกลีบซากุระพัดแรง", ["period", "japan", "action"], "part", dict(col=(246, 162, 196), acc=(255, 226, 238), style="streak", count=80)),
    _fx("fx_desert_gold_wind", "ลมทรายสีทองทะเลทราย", ["period", "desert"], "part", dict(col=(232, 192, 118), acc=(248, 224, 168), style="petals", count=65)),
    _fx("fx_sea_spray_pirate", "ละอองคลื่นทะเลสาดดาดฟ้าเรือ", ["period", "pirate", "sea"], "part", dict(col=(196, 232, 246), acc=(255, 255, 255), style="bubbles", count=50)),
    _fx("fx_steampunk_gears", "เฟืองทองเหลืองสตีมพังก์หมุน", ["period", "steampunk"], "magic", dict(col=(214, 172, 72), acc=(156, 112, 52), style="gears")),
    _fx("fx_steampunk_steam", "ไอน้ำจักรกลพวยพุ่ง", ["period", "steampunk"], "part", dict(col=(228, 232, 236), acc=(248, 248, 248), style="rise", count=55)),
    _fx("fx_vintage_sepia_wash", "ย้อมสีฟิล์มซีเปียโบราณ", ["period", "retro", "memory"], "atmo", dict(col=(176, 138, 92), acc=(124, 92, 58), style="wash")),
    _fx("fx_royal_curtain_gold", "ม่านทองราชสำนักเปิดฉาก", ["period", "royal"], "frame", dict(col=(168, 42, 48), acc=(242, 202, 76), style="curtains")),
    _fx("fx_castle_torch_pulse", "แสงคบเพลิงปราสาทวูบวาบ", ["period", "medieval", "night"], "atmo", dict(col=(246, 148, 52), acc=(196, 86, 36), style="pulse_border")),
    _fx("fx_egypt_sun_rays", "ลำแสงสุริยะอียิปต์โบราณ", ["period", "egypt", "desert"], "atmo", dict(col=(252, 206, 86), acc=(246, 152, 56), style="godrays")),
    _fx("fx_viking_snow_wind", "ลมหิมะถิ่นไวกิ้ง", ["period", "viking", "ice"], "part", dict(col=(218, 232, 246), acc=(248, 252, 255), style="petals", count=75)),
    _fx("fx_roman_dust_arena", "ฝุ่นทรายลอยในสนามประลอง", ["period", "roman", "action"], "part", dict(col=(214, 188, 142), acc=(236, 218, 178), style="rise", count=55)),
    _fx("fx_wuxia_qi_gold", "ปราณยุทธภพสีทองหมุนวน", ["period", "china", "wuxia"], "magic", dict(col=(246, 206, 72), acc=(255, 244, 176), style="vortex")),
    _fx("fx_wuxia_qi_jade", "ปราณกระบี่สีหยกหมุนวน", ["period", "china", "wuxia"], "magic", dict(col=(78, 214, 156), acc=(196, 255, 224), style="vortex")),
    _fx("fx_ninja_smoke_burst", "ควันระเบิดนินจากระจาย", ["period", "japan", "ninja"], "comic", dict(col=(156, 162, 172), acc=(224, 228, 234), style="shockwave")),
    _fx("fx_muaythai_impact", "แรงกระแทกมวยไทยสีแดงทอง", ["period", "thai", "sport"], "comic", dict(col=(236, 72, 48), acc=(248, 212, 72), style="star")),
    _fx("fx_thai_fire_dance", "ประกายควงไฟริมชายหาด", ["modern", "thai", "beach"], "magic", dict(col=(248, 134, 42), acc=(255, 224, 92), style="vortex")),
    _fx("fx_songkran_splash", "ละอองน้ำสาดเทศกาลสงกรานต์", ["modern", "thai", "festival"], "part", dict(col=(118, 214, 248), acc=(236, 252, 255), style="bubbles", count=65)),
    _fx("fx_loy_krathong_glow", "แสงกระทงลอยระยิบริมน้ำ", ["modern", "thai", "festival"], "part", dict(col=(248, 198, 72), acc=(255, 242, 168), style="lanterns", count=30)),
    _fx("fx_fireworks_gold", "พลุไฟสีทองแตกกระจาย", ["modern", "festival", "happy"], "comic", dict(col=(248, 206, 62), acc=(255, 248, 196), style="star")),
    _fx("fx_fireworks_pink", "พลุไฟสีชมพูม่วงเฉลิมฉลอง", ["modern", "festival", "happy"], "comic", dict(col=(244, 88, 186), acc=(156, 224, 255), style="star")),
    _fx("fx_candle_glow_warm", "แสงเทียนสว่างละมุนรอบจอ", ["period", "thai", "calm"], "atmo", dict(col=(248, 196, 86), acc=(255, 232, 152), style="pulse_border")),
    _fx("fx_pirate_cannon_flash", "แสงวาบยิงปืนใหญ่เรือรบ", ["period", "pirate", "action"], "comic", dict(col=(248, 142, 48), acc=(255, 236, 146), style="star")),
    _fx("fx_western_dust_red", "ฝุ่นแดงตะวันตกยามเย็น", ["period", "western"], "atmo", dict(col=(214, 118, 62), acc=(236, 172, 92), style="wash")),
    _fx("fx_chronicle_gold_ring", "วงแหวนตำนานโบราณสีทอง", ["period", "myth"], "magic", dict(col=(236, 194, 68), acc=(255, 242, 178), style="magic_circle")),

    # ==================== 6. SCI-FI HUD & FANTASY MAGIC (50) ====================
    _fx("fx_warp_stars_blue", "ดาวพุ่งความเร็วแสงไฮเปอร์ไดรฟ์", ["scifi", "space", "action"], "part", dict(col=(118, 214, 255), acc=(255, 255, 255), style="warp", count=85)),
    _fx("fx_warp_stars_gold", "ทะลุมิติความเร็วแสงสีทอง", ["scifi", "fantasy", "space"], "part", dict(col=(248, 206, 82), acc=(255, 248, 206), style="warp", count=80)),
    _fx("fx_warp_stars_pink", "วาร์ปเนบิวลาสีชมพูม่วง", ["scifi", "space"], "part", dict(col=(242, 102, 206), acc=(178, 128, 255), style="warp", count=80)),
    _fx("fx_matrix_green", "สายฝนโค้ดดิจิทัลเมทริกซ์สีเขียว", ["scifi", "cyberpunk", "tech"], "part", dict(col=(52, 214, 96), acc=(196, 255, 206), style="matrix", count=55)),
    _fx("fx_matrix_cyan", "สายฝนข้อมูลไซเบอร์สีฟ้า", ["scifi", "cyberpunk", "tech"], "part", dict(col=(62, 198, 246), acc=(214, 248, 255), style="matrix", count=55)),
    _fx("fx_matrix_red", "สายฝนไวรัสระบบสีแดง", ["scifi", "cyberpunk", "villain"], "part", dict(col=(224, 48, 56), acc=(255, 186, 186), style="matrix", count=55)),
    _fx("fx_hex_shield_cyan", "บาเรียรังผึ้งพลังงานสีฟ้า", ["scifi", "defense"], "magic", dict(col=(72, 224, 252), acc=(206, 248, 255), style="hex_shield")),
    _fx("fx_hex_shield_gold", "บาเรียพลังงานสีทอง", ["scifi", "fantasy", "defense"], "magic", dict(col=(246, 202, 68), acc=(255, 244, 186), style="hex_shield")),
    _fx("fx_hex_shield_red", "สนามพลังกักกันสีแดง", ["scifi", "villain"], "magic", dict(col=(236, 58, 68), acc=(255, 168, 168), style="hex_shield")),
    _fx("fx_hex_shield_green", "สนามพลังชีวภาพสีเขียว", ["scifi", "defense"], "magic", dict(col=(78, 236, 134), acc=(206, 255, 218), style="hex_shield")),
    _fx("fx_radar_sweep_cyan", "เรดาร์ยานอวกาศกวาดสัญญาณ", ["scifi", "space", "hud"], "magic", dict(col=(72, 224, 252), acc=(246, 198, 62), style="radar")),
    _fx("fx_radar_sweep_red", "เรดาร์เตือนภัยศัตรูสีแดง", ["scifi", "action", "hud"], "magic", dict(col=(236, 62, 62), acc=(255, 224, 86), style="radar")),
    _fx("fx_orbital_beam_cyan", "ลำแสงพลาสมาจากวงโคจรสีฟ้า", ["scifi", "action", "space"], "magic", dict(col=(72, 214, 252), acc=(236, 252, 255), style="beam")),
    _fx("fx_orbital_beam_red", "ลำแสงทำลายล้างสีแดง", ["scifi", "villain", "action"], "magic", dict(col=(236, 48, 56), acc=(255, 218, 168), style="beam")),
    _fx("fx_holy_pillar_beam", "เสาแสงสวรรค์ส่องลงมา", ["fantasy", "angel", "magic"], "magic", dict(col=(248, 214, 92), acc=(255, 252, 224), style="beam")),
    _fx("fx_dark_pillar_beam", "เสาพลังงานมืดพุ่งขึ้นฟ้า", ["fantasy", "villain", "magic"], "magic", dict(col=(156, 52, 226), acc=(236, 186, 255), style="beam")),
    _fx("fx_heal_pillar_beam", "เสาแสงฟื้นฟูสีเขียวมรกต", ["fantasy", "healer", "magic"], "magic", dict(col=(78, 236, 146), acc=(224, 255, 236), style="beam")),
    _fx("fx_magic_circle_fire", "วงเวทอัคคีสีส้มแดง", ["fantasy", "magic", "fire"], "magic", dict(col=(246, 108, 42), acc=(255, 224, 86), style="magic_circle")),
    _fx("fx_magic_circle_ice", "วงเวทน้ำแข็งสีฟ้าคริสตัล", ["fantasy", "magic", "ice"], "magic", dict(col=(82, 214, 252), acc=(224, 250, 255), style="magic_circle")),
    _fx("fx_magic_circle_void", "วงเวทมิติมืดสีม่วง", ["fantasy", "magic", "villain"], "magic", dict(col=(168, 68, 246), acc=(242, 186, 255), style="magic_circle")),
    _fx("fx_magic_circle_nat", "วงเวทพฤกษาสีเขียว", ["fantasy", "magic", "nature"], "magic", dict(col=(78, 224, 118), acc=(212, 255, 168), style="magic_circle")),
    _fx("fx_magic_circle_holy", "วงเวทแสงศักดิ์สิทธิ์สีทอง", ["fantasy", "magic", "angel"], "magic", dict(col=(248, 206, 72), acc=(255, 250, 206), style="magic_circle")),
    _fx("fx_magic_circle_elec", "วงเวทสายฟ้าสีเหลืองฟ้า", ["fantasy", "magic", "lightning"], "magic", dict(col=(96, 218, 255), acc=(248, 232, 72), style="magic_circle")),
    _fx("fx_magic_circle_pink", "วงเวทแฟรี่สีชมพู", ["fantasy", "magic", "fairy"], "magic", dict(col=(244, 118, 198), acc=(255, 226, 244), style="magic_circle")),
    _fx("fx_portal_vortex_cyan", "วังวนประตูมิติสีฟ้า", ["scifi", "fantasy", "portal"], "magic", dict(col=(68, 208, 252), acc=(206, 246, 255), style="vortex")),
    _fx("fx_portal_vortex_fire", "วังวนเปลวเพลิงมังกร", ["fantasy", "fire", "portal"], "magic", dict(col=(246, 98, 42), acc=(255, 218, 78), style="vortex")),
    _fx("fx_portal_vortex_em", "วังวนมิติป่าเวทมนตร์", ["fantasy", "nature", "portal"], "magic", dict(col=(68, 218, 128), acc=(196, 255, 214), style="vortex")),
    _fx("fx_chain_lightning_b", "สายฟ้าเวทมนตร์สีฟ้าฟาด", ["fantasy", "scifi", "lightning"], "magic", dict(col=(78, 206, 255), acc=(244, 252, 255), style="lightning")),
    _fx("fx_chain_lightning_y", "สายฟ้าเทพเจ้าสีทองฟาด", ["fantasy", "lightning"], "magic", dict(col=(248, 206, 56), acc=(255, 252, 214), style="lightning")),
    _fx("fx_chain_lightning_p", "สายฟ้าพลาสมาสีม่วงฟาด", ["scifi", "fantasy", "lightning"], "magic", dict(col=(192, 82, 252), acc=(246, 214, 255), style="lightning")),
    _fx("fx_time_gears_gold", "เฟืองนาฬิกาหยุดเวลาสีทอง", ["fantasy", "scifi", "time"], "magic", dict(col=(246, 202, 72), acc=(255, 238, 168), style="gears")),
    _fx("fx_time_gears_cyan", "เฟืองมิติเวลาสีฟ้าควอนตัม", ["scifi", "time"], "magic", dict(col=(78, 218, 252), acc=(196, 246, 255), style="gears")),
    _fx("fx_dim_rift_purple", "รอยแยกมิติอวกาศสีม่วง", ["scifi", "fantasy", "portal"], "magic", dict(col=(168, 68, 248), acc=(236, 198, 255), style="rift")),
    _fx("fx_dim_rift_cyan", "รอยแยกมิติควอนตัมสีฟ้า", ["scifi", "portal"], "magic", dict(col=(68, 218, 252), acc=(224, 252, 255), style="rift")),
    _fx("fx_dim_rift_gold", "รอยแยกสวรรค์สีทอง", ["fantasy", "angel"], "magic", dict(col=(248, 206, 68), acc=(255, 250, 212), style="rift")),
    _fx("fx_flame_border_magic", "ขอบเปลวไฟเวทมนตร์ลุกโชน", ["fantasy", "fire", "action"], "magic", dict(col=(246, 112, 42), acc=(255, 218, 68), style="border_elem")),
    _fx("fx_ice_border_magic", "ขอบผลึกน้ำแข็งเกาะแน่น", ["fantasy", "ice"], "magic", dict(col=(118, 208, 248), acc=(226, 248, 255), style="border_elem")),
    _fx("fx_poison_border", "ขอบพิษสีเขียวเดือดพล่าน", ["fantasy", "poison"], "magic", dict(col=(96, 214, 72), acc=(186, 252, 118), style="border_elem")),
    _fx("fx_elec_border", "ขอบกระแสไฟฟ้าช็อตสีฟ้า", ["scifi", "lightning"], "magic", dict(col=(72, 214, 255), acc=(246, 232, 86), style="border_elem")),
    _fx("fx_emp_shockwave", "คลื่นระเบิด EMP สีฟ้าม่วง", ["scifi", "cyberpunk", "action"], "comic", dict(col=(78, 218, 252), acc=(186, 92, 248), style="shockwave")),
    _fx("fx_mana_surge_rise", "ละอองมานาสีฟ้าพุ่งขึ้น", ["fantasy", "magic"], "part", dict(col=(78, 206, 252), acc=(214, 248, 255), style="rise", count=65)),
    _fx("fx_heal_sparkles", "ละอองเวทรักษาสีเขียวทอง", ["fantasy", "healer"], "part", dict(col=(92, 242, 146), acc=(255, 242, 156), style="rise", count=60)),
    _fx("fx_fairy_dust_pink", "ผงละอองนางฟ้าสีชมพูทอง", ["fantasy", "fairy"], "part", dict(col=(246, 134, 206), acc=(255, 234, 134), style="rise", count=65)),
    _fx("fx_cyber_holo_scan", "เส้นสแกนโฮโลแกรมไซเบอร์", ["scifi", "cyberpunk"], "hor", dict(col=(72, 232, 252), acc=(186, 248, 255), style="vhs")),
    _fx("fx_cyber_pink_scan", "เส้นสแกนโฮโลแกรมสีชมพู", ["scifi", "cyberpunk"], "hor", dict(col=(244, 88, 198), acc=(255, 196, 236), style="vhs")),
    _fx("fx_space_nebula_wash", "ย้อมแสงเนบิวลาอวกาศม่วงฟ้า", ["scifi", "space"], "atmo", dict(col=(96, 52, 178), acc=(58, 152, 224), style="wash")),
    _fx("fx_cyber_neon_pulse", "แสงนีออนไซเบอร์พังก์กะพริบ", ["scifi", "cyberpunk"], "atmo", dict(col=(244, 72, 188), acc=(68, 228, 252), style="pulse_border")),
    _fx("fx_crystal_prism_rays", "ลำแสงหักเหคริสตัลสีรุ้ง", ["fantasy", "magic"], "atmo", dict(col=(156, 228, 255), acc=(246, 178, 236), style="godrays")),
    _fx("fx_teleport_streaks", "เส้นแสงเทเลพอร์ตพุ่งขึ้น", ["scifi", "magic"], "part", dict(col=(96, 232, 255), acc=(236, 252, 255), style="rise", count=75)),
    _fx("fx_star_constellation", "โครงข่ายกลุ่มดาวเรืองแสง", ["fantasy", "space"], "comic", dict(col=(246, 224, 128), acc=(255, 255, 255), style="clue_web")),
]

assert len(EFFECTS_300) == 300, f"Expected 300 effects, got {len(EFFECTS_300)}"

_DISPATCH = {
    "frame": _fx_frame,
    "part": _fx_particles,
    "atmo": _fx_light_atmo,
    "hor": _fx_horror_glitch,
    "comic": _fx_comic_action,
    "magic": _fx_magic_scifi,
}


def install(effect):
    for fid, th, tags, fn_name, kw in EFFECTS_300:
        fn = _DISPATCH[fn_name]
        @effect(fid, th, tags)
        def _draw(c,t,a,_fn=fn,_kw=kw,_id=fid,_family=fn_name,**_):
            if _id=="fx_star_constellation":
                return ink.constellation(c,t,a,_kw["col"],_kw["acc"])
            phase=sum((j+1)*ord(v) for j,v in enumerate(_id))%53/53
            t=t*(.72+.32*phase)+.074*math.sin(2.6*t+phase*TAU)
            palette=dict(_kw)
            palette["col"]=mix(palette.get("col",(235,219,181)),ink.INK,.095)
            palette["acc"]=mix(palette.get("acc",(255,240,210)),ink.PAPER,.26)
            if _family=="part":
                palette["count"]=max(6,int(palette.get("count",65)*.71))
            if _family=="frame":
                ink.framing(c,_fn,dict(t=t,a=a,**palette))
            else:
                _fn(c,t,a,**palette)
