# -*- coding: utf-8 -*-
"""Expansion Pack: 30 genuinely distinct hand-crafted full locations (30 x 10 moods = 300 IDs).
- 10 Modern Thai & Urban sets
- 8 Horror, Mystery & Detective sets
- 6 Historical & Period sets
- 6 Sci-Fi & Fantasy sets

Every set has proper ground-contact back-to-front painting, named spots, parallax layers,
and seeded `@N` dressing variation without moving architecture or spots.
"""
import math, random, zlib
import cairo
from .core import *
from . import scenery as SC, props as PR


NAMES = []


def install(L):
    X0, X1, Y0, Y1 = L.X0, L.X1, L.Y0, L.Y1
    sky, ground, put, room, window, treeline, far_col = L.sky, L.ground, L.put, L.room, L.window, L.treeline, L.far_col
    lamp_pool = L.lamp_pool

    def layout(name, th, tags, **kw):
        NAMES.append(name)
        if isinstance(kw.get("amb"), str):
            a = kw["amb"]
            kw["amb"] = dict(any=a)
        return L.layout(name, th, tags, **kw)

    def rng(name, M, salt=0):
        return random.Random(zlib.crc32(name.encode()) + 7919 * M.get("seed", 0) + salt)

    def is_night(M):
        return bool(M["lights"]) or bool(M["win_night"])

    def persp_corridor(c, M, wall_c, floor_c, ceil_c, vx=960, vy=380, bw=340, bh=220, tile_col=None):
        """Draw a true one-point perspective interior hall / street base cleanly before props."""
        P = Pen(c, M["k"], ol=2.4)
        bx0, bx1 = vx - bw / 2, vx + bw / 2
        by0, by1 = vy - bh / 2, vy + bh / 2
        # Ceiling
        P.poly([(X0, Y0), (X1, Y0), (bx1, by0), (bx0, by0)], ceil_c)
        # Floor
        P.poly([(X0, Y1), (X1, Y1), (bx1, by1), (bx0, by1)], floor_c)
        # Left & right walls
        P.poly([(X0, Y0), (bx0, by0), (bx0, by1), (X0, Y1)], wall_c, shade=.35)
        P.poly([(X1, Y0), (bx1, by0), (bx1, by1), (X1, Y1)], shade(wall_c, .9), shade=.35)
        # Back wall
        P.rect(bx0, by0, bw, bh, shade(wall_c, .76))
        # Recessed wall panels follow the same corners as the corridor.
        for x0,xe in ((bx0,X0),(bx1,X1)):
            for j in range(8):
                u=(j/8)**1.65
                v=((j+.91)/8)**1.65
                def point(q,h):
                    return (x0+(xe-x0)*q,by0+(Y0-by0)*q+(bh+(Y1-Y0-bh)*q)*h)
                P.poly([point(u,.1),point(v,.1),point(v,.87),point(u,.87)],shade(wall_c,.79),False)
                P.poly([point(u,.14),point(v,.14),point(v,.81),point(u,.81)],shade(wall_c,.95),False)
                for k in range(4):
                    P.line([point(u,.19+k*.16),point(v,.19+k*.16)],shade(wall_c,.74),2.6)
            P.line([(x0,by1),(xe,Y1)],shade(wall_c,.43),14)
            P.line([(x0,by0),(xe,Y0)],shade(wall_c,.51),11)
        c.save()
        c.move_to(X0,Y1);c.line_to(X1,Y1);c.line_to(bx1,by1);c.line_to(bx0,by1);c.close_path();c.clip()
        # Floor perspective grid
        tc = tile_col or shade(floor_c, .78)
        for u in (.08, .20, .36, .56, .78, 1.0):
            yy = by1 + (Y1 - by1) * (u ** 1.35)
            P.line([(X0, yy), (X1, yy)], tc, 1.8)
        for k in range(-6, 7):
            P.line([(vx + k * 42, by1), (vx + k * 280, Y1)], tc, 1.8)

        c.restore()

    def neon_sign(c, M, x, y, w, h, col):
        P = Pen(c, M["k"], ol=2)
        P.rect(x, y, w, h, (26, 28, 38), r=6)
        P.rect(x + 4, y + 4, w - 8, h - 8, None, col, r=4)
        glow(c, x + w / 2, y + h / 2, max(w, h) * .9, col, .32 if is_night(M) else .12)
        for k in range(3):
            P.rect(x + 14 + k * (w - 28) / 3, y + h * .34, (w - 44) / 3, h * .28, col, False)

    def string_lights_row(c, M, y0, count=14, col=(255, 224, 134)):
        P = Pen(c, M["k"], ol=1.6)
        pts = [(X0 + i * (X1 - X0) / count, y0 + math.sin(i * 1.1) * 26) for i in range(count + 1)]
        P.line(pts, (42, 42, 46), 2.5, smooth_=True)
        for bx, by in pts[1:-1]:
            P.circ(bx, by + 6, 7, col)
            if is_night(M):
                glow(c, bx, by + 6, 48, col, .36)

    # ==================== 1. MODERN THAI & URBAN (10 layouts = 100 IDs) ====================
    @layout("exp_moo_kratha", "ร้านหมูกระทะบุฟเฟต์", ["modern", "thai", "food", "nightlife"],
            floor=660, amb="sfx_mookratha_sizzle", spots=dict(left=(480, 720), center=(960, 725), right=(1480, 720), grill=(960, 700), buffet=(340, 680)))
    def _(M):
        R = rng("exp_moo_kratha", M)
        def back(c):
            sky(c, M, 520)
            treeline(c, M, 500, 90, 21)
            ground(c, M, 500, (124, 120, 114), 18)
            P = Pen(c, M["k"], ol=2.4)
            # Open-air tin canopy roof
            P.poly([(X0, 40), (X1, 40), (X1, 175), (X0, 175)], (92, 108, 124), shade=.4)
            for px in (120, 760, 1400, 2040):
                P.rect(px - 14, 170, 28, 430, (78, 86, 96))
            # Buffet counter back-left
            P.rect(160, 480, 560, 115, (214, 72, 56), r=6, shade=.4)
            P.rect(150, 465, 580, 20, (226, 228, 232))
            for k in range(5):
                P.rect(190 + k * 102, 444, 76, 22, (196, 202, 208), r=4)
            neon_sign(c, M, 840, 200, 340, 82, R.choice([(246, 98, 62), (246, 206, 62), (72, 224, 152)]))
            string_lights_row(c, M, 182, 15, (255, 218, 126))
        def mid(c):
            for tx in (480, 960, 1480):
                put(c, PR.REG, "plastic_table_round", tx, 690, 130, M)
                put(c, PR.REG, "pr_mookratha_pot", tx, 610, 76, M)
                put(c, PR.REG, "plastic_chair", tx - 105, 695, 115, M)
                put(c, PR.REG, "plastic_chair", tx + 105, 695, 115, M)
        return [(.72, back), (1.0, mid)]

    @layout("exp_cafe_hipster", "คาเฟ่มินิมอล", ["modern", "cafe", "interior"],
            floor=665, amb="sfx_amb_cafe_cozy", spots=dict(counter=(540, 700), center=(980, 720), window=(1500, 710), seat=(1320, 725)))
    def _(M):
        R = rng("exp_cafe_hipster", M)
        def back(c):
            wall = R.choice([(236, 228, 212), (222, 228, 220), (234, 218, 208)])
            room(c, M, wall, (168, 132, 96), 620, "planks")
            P = Pen(c, M["k"], ol=2.4)
            # Big floor-to-ceiling cafe window on right
            window(c, M, 1240, 120, 560, 440)
            # Coffee bar on left
            P.rect(120, 460, 740, 175, (148, 106, 72), r=6, shade=.4)
            P.rect(110, 446, 760, 22, (238, 234, 224))
            # Chalkboard menu behind counter
            P.rect(240, 170, 480, 180, (44, 52, 48), r=6)
            for k in range(3):
                P.line([(280, 215 + k * 42), (660, 215 + k * 42)], (228, 224, 212), 4)
            for lx in (320, 560, 1020):
                P.line([(lx, 0), (lx, 145)], (42, 44, 48), 3)
                P.poly([(lx - 32, 175), (lx, 135), (lx + 32, 175)], (54, 56, 62))
                if is_night(M):
                    glow(c, lx, 185, 160, (255, 222, 152), .28)
        def mid(c):
            put(c, PR.REG, "pr_espresso_mach", 340, 448, 95, M)
            put(c, PR.REG, "pr_croissant_tray", 620, 448, 64, M)
            put(c, PR.REG, "pr_potted_monstera", 1120, 635, 135, M)
            put(c, PR.REG, "pr_iced_coffee_cup", 1420, 595, 58, M)
        return [(.86, back), (1.0, mid)]

    @layout("exp_bts_station", "สถานีรถไฟฟ้าลอยฟ้า", ["modern", "thai", "transport", "city"],
            floor=675, amb="sfx_amb_bts_platform", spots=dict(left=(460, 730), center=(960, 735), right=(1460, 730), edge=(1280, 700), far=(960, 620)))
    def _(M):
        R = rng("exp_bts_station", M)
        def back(c):
            sky(c, M, 500)
            P = Pen(c, M["k"], ol=2.4)
            # Distant city skyline
            for k in range(14):
                bx = -180 + k * 210
                bh = R.randint(150, 340)
                P.rect(bx, 500 - bh, 150, bh, mix((88, 104, 126), M["haze"], .45))
            # One-point elevated platform & canopy
            P.poly([(X0, 48), (X1, 48), (1140, 290), (780, 290)], (224, 228, 234))
            P.poly([(X0, Y1), (X1, Y1), (1180, 510), (740, 510)], (188, 192, 196))
            # Yellow tactile safety line
            P.poly([(1140, 510), (1175, 510), (1780, Y1), (1680, Y1)], (242, 202, 52))
            # Platform screen doors (right)
            P.poly([(1180, 510), (1180, 360), (2060, 260), (2060, 680)], (152, 194, 218), a=.65)
            for u in (.15, .38, .65, .92):
                xx = 1180 + (2060 - 1180) * u
                P.line([(xx, 360 - 100 * u), (xx, 510 + 170 * u)], (92, 102, 114), 5)
            # Route map sign overhead
            P.rect(680, 120, 560, 74, (44, 64, 96), r=8)
            P.line([(720, 158), (1200, 158)], (72, 206, 128), 8)
            for k in range(6):
                P.circ(760 + k * 80, 158, 9, (244, 244, 244))
        def mid(c):
            put(c, PR.REG, "pr_ticket_kiosk", 320, 675, 195, M)
            put(c, PR.REG, "metal_bench", 620, 690, 110, M)
        return [(.76, back), (1.0, mid)]

    @layout("exp_shopping_mall", "โถงห้างสรรพสินค้า", ["modern", "city", "shop", "interior"],
            floor=675, amb="sfx_amb_mall_hall", spots=dict(left=(460, 730), center=(960, 735), right=(1480, 730), escalator=(1180, 670)))
    def _(M):
        R = rng("exp_shopping_mall", M)
        def back(c):
            persp_corridor(c, M, (236, 232, 224), (218, 214, 206), (244, 244, 246), vx=960, vy=360, bw=420, bh=240, tile_col=(186, 182, 174))
            P = Pen(c, M["k"], ol=2.2)
            # Upper balcony rail
            P.rect(X0, 250, X1 - X0, 26, (186, 194, 204))
            P.rect(X0, 200, X1 - X0, 50, (156, 198, 218), a=.45)
            # Escalator diagonal
            P.poly([(1140, 480), (1460, 250), (1540, 250), (1220, 480)], (118, 126, 138))
            for k in range(4):
                neon_sign(c, M, 180 + k * 440, 105, 220, 64, R.choice([(236, 98, 142), (72, 168, 236), (244, 192, 62), (82, 198, 134)]))
        def mid(c):
            put(c, PR.REG, "pr_claw_machine", 280, 675, 195, M)
            put(c, PR.REG, "pr_atm_machine", 1620, 675, 195, M)
            put(c, PR.REG, "pr_potted_monstera", 760, 650, 115, M)
        return [(.82, back), (1.0, mid)]

    @layout("exp_temple_fair", "ลานงานวัดชิงช้าสวรรค์", ["modern", "thai", "festival"],
            floor=665, amb="sfx_amb_temple_fair", spots=dict(left=(460, 725), center=(960, 730), right=(1480, 725), booth=(540, 680)))
    def _(M):
        R = rng("exp_temple_fair", M)
        def back(c):
            sky(c, M, 560)
            treeline(c, M, 550, 100, 42)
            ground(c, M, 540, (148, 136, 112), 24)
            put(c, SC.REG, "sc_ferris_wheel", 1360, 580, 480, M)
            put(c, SC.REG, "sc_thai_sala_gold", 340, 585, 320, M)
            string_lights_row(c, M, 180, 18, (255, 212, 92))
            string_lights_row(c, M, 240, 18, (246, 118, 162))
        def mid(c):
            put(c, SC.REG, "sc_temple_fair_booth", 540, 655, 230, M)
            put(c, SC.REG, "sc_food_truck_stall", 1640, 660, 225, M)
        return [(.72, back), (1.0, mid)]

    @layout("exp_police_station", "สถานีตำรวจและห้องขัง", ["modern", "mystery", "police", "interior"],
            floor=670, amb="amb_room_day", spots=dict(counter=(540, 720), center=(980, 725), cell=(1540, 710)))
    def _(M):
        def back(c):
            room(c, M, (214, 218, 212), (146, 150, 154), 630, "tiles")
            P = Pen(c, M["k"], ol=2.4)
            # Left reception desk
            P.rect(140, 490, 680, 145, (118, 86, 62), r=5, shade=.4)
            P.rect(130, 476, 700, 20, (226, 224, 216))
            # Holding cell bars on right
            P.rect(1320, 180, 520, 450, (68, 72, 78))
            for k in range(9):
                P.line([(1350 + k * 56, 180), (1350 + k * 56, 630)], (168, 174, 182), 8)
            P.line([(1320, 340), (1840, 340)], (152, 158, 166), 8)
            # Wanted / notice board center
            put(c, PR.REG, "pr_corkboard_clues", 980, 420, 210, M)
        def mid(c):
            put(c, PR.REG, "pr_police_radio", 440, 478, 56, M)
            put(c, PR.REG, "pr_case_dossier", 620, 478, 52, M)
        return [(.85, back), (1.0, mid)]

    @layout("exp_airport_gate", "เกตสนามบินเห็นเครื่องบิน", ["modern", "travel", "interior"],
            floor=675, amb="sfx_amb_airport_lounge", spots=dict(left=(460, 730), center=(960, 735), window=(1360, 710), desk=(380, 715)))
    def _(M):
        def back(c):
            sky(c, M, 540)
            ground(c, M, 500, (154, 158, 162), 14)
            P = Pen(c, M["k"], ol=2.4)
            # Airplane silhouette on tarmac outside
            P.curve([(960, 450), (1240, 430), (1540, 442), (1580, 466), (1240, 476), (940, 468)], (242, 244, 248), shade=.35)
            P.poly([(1460, 440), (1550, 345), (1595, 345), (1540, 446)], (62, 108, 186))
            P.poly([(1140, 462), (1260, 462), (1340, 505), (1180, 505)], (196, 204, 214))
            # Terminal window mullions & floor
            P.rect(X0, 560, X1 - X0, Y1 - 560, (176, 182, 188))
            P.rect(X0, Y0, X1 - X0, 190, (76, 86, 102))
            for mx in range(-100, 2400, 320):
                P.line([(mx, 190), (mx, 560)], (82, 90, 102), 10)
            neon_sign(c, M, 240, 105, 320, 68, (246, 206, 62))
        def mid(c):
            put(c, PR.REG, "metal_bench", 780, 665, 115, M)
            put(c, PR.REG, "metal_bench", 1220, 665, 115, M)
            put(c, PR.REG, "pr_rolling_suitcase", 520, 695, 110, M)
            put(c, PR.REG, "pr_yellow_suitcase", 1460, 695, 105, M)
        return [(.80, back), (1.0, mid)]

    @layout("exp_esports_arena", "เวทีแข่งอีสปอร์ต", ["modern", "gamer", "nightlife", "interior"],
            floor=675, amb="sfx_amb_esports_hum", spots=dict(left=(480, 730), center=(960, 735), right=(1460, 730)))
    def _(M):
        def back(c):
            room(c, M, (28, 30, 46), (42, 46, 64), 630, "tiles")
            P = Pen(c, M["k"], ol=2.4)
            # Giant arena screen
            P.rect(420, 90, 1080, 340, (22, 26, 40), r=12)
            P.rect(440, 110, 1040, 300, (44, 72, 126), r=8)
            glow(c, 960, 260, 520, (72, 214, 252), .26)
            for k in range(6):
                P.line([(460 + k * 200, 120), (460 + k * 200, 400)], (72, 232, 248), 2, .35)
            # Spotlight beams
            for sx, col in ((260, (244, 78, 186)), (1660, (72, 224, 252))):
                P.poly([(sx, 0), (sx + 180, 630), (sx - 180, 630)], col, False, a=.16)
        def mid(c):
            for x0 in (460, 1460):
                put(c, PR.REG, "pr_curved_monitor", x0, 610, 105, M)
                put(c, PR.REG, "pr_gaming_pc", x0 + 135, 655, 115, M)
        return [(.84, back), (1.0, mid)]

    @layout("exp_floating_market", "ตลาดน้ำเรือพายไทย", ["modern", "thai", "river", "market"],
            floor=665, amb="sfx_amb_floating_mkt", spots=dict(left=(420, 720), bridge=(960, 690), right=(1520, 720)))
    def _(M):
        def back(c):
            sky(c, M, 480)
            treeline(c, M, 460, 110, 66)
            P = Pen(c, M["k"], ol=2.4)
            # Canal water
            vgrad(c, (X0, 460, X1, Y1), [(0, lit((62, 108, 116), M["k"])), (1, lit((38, 76, 86), M["k"]))])
            for k in range(12):
                P.line([(100 + k * 170, 520 + (k % 3) * 55), (220 + k * 170, 520 + (k % 3) * 55)], (186, 218, 226), 3, .35)
            put(c, SC.REG, "sc_thai_floating_shop", 260, 560, 260, M)
            put(c, SC.REG, "sc_thai_floating_shop", 1680, 560, 260, M)
            # Wooden boardwalk along foreground
            P.rect(X0, 635, X1 - X0, Y1 - 635, (142, 102, 68))
            for k in range(-4, 24):
                P.line([(k * 120, 635), (k * 120, Y1)], (96, 68, 44), 3)
        def mid(c):
            put(c, PR.REG, "longtail_boat", 860, 610, 115, M)
            put(c, PR.REG, "pr_durian_monthong", 440, 665, 72, M)
            put(c, PR.REG, "pr_young_coconut", 1480, 665, 68, M)
        return [(.76, back), (1.0, mid)]

    @layout("exp_rooftop_bar", "รูฟท็อปบาร์วิวตึกระฟ้า", ["modern", "city", "nightlife"],
            floor=670, amb="sfx_amb_rooftop_breeze", spots=dict(bar=(480, 720), center=(980, 730), rail=(1460, 710)))
    def _(M):
        R = rng("exp_rooftop_bar", M)
        def back(c):
            sky(c, M, 560)
            for k in range(9):
                put(c, SC.REG, "sc_glass_skyscraper" if k % 2 == 0 else "sc_hotel_luxury",
                    -80 + k * 270, 620, R.randint(360, 520), M)
            P = Pen(c, M["k"], ol=2.4)
            # Rooftop deck + glass railing
            P.rect(X0, 610, X1 - X0, Y1 - 610, (98, 86, 76))
            P.rect(X0, 515, X1 - X0, 95, (148, 192, 214), a=.32)
            P.line([(X0, 515), (X1, 515)], (218, 224, 232), 6)
            string_lights_row(c, M, 170, 14, (255, 216, 134))
        def mid(c):
            P = Pen(c, M["k"], ol=2.4)
            P.rect(180, 520, 520, 145, (64, 52, 58), r=6, shade=.45)
            P.rect(170, 506, 540, 18, (226, 198, 136))
            put(c, PR.REG, "pr_smoothie_berry", 360, 508, 60, M)
            put(c, PR.REG, "pr_potted_monstera", 1620, 660, 140, M)
        return [(.72, back), (1.0, mid)]

    # ==================== 2. HORROR, MYSTERY & DETECTIVE (8 layouts = 80 IDs) ====================
    @layout("exp_detective_office", "ออฟฟิศนักสืบนัวร์", ["mystery", "detective", "noir", "interior"],
            floor=670, amb="amb_room_night", spots=dict(desk=(560, 725), board=(1020, 720), window=(1520, 710)))
    def _(M):
        def back(c):
            room(c, M, (112, 98, 82), (96, 74, 54), 630, "planks")
            P = Pen(c, M["k"], ol=2.4)
            # Venetian blinds window on right
            window(c, M, 1320, 140, 440, 360)
            for y0 in range(156, 495, 22):
                P.line([(1324, y0), (1756, y0)], (64, 56, 48), 8)
            put(c, PR.REG, "pr_corkboard_clues", 960, 460, 260, M)
            # Heavy wooden desk left
            P.rect(220, 510, 520, 155, (92, 64, 44), r=5, shade=.5)
            P.rect(206, 496, 548, 20, (124, 86, 56))
        def mid(c):
            put(c, PR.REG, "pr_detective_lamp", 310, 498, 108, M)
            put(c, PR.REG, "pr_typewriter_noir", 510, 498, 84, M)
            put(c, PR.REG, "pr_case_dossier", 650, 498, 58, M)
            put(c, PR.REG, "pr_metal_safe", 1220, 645, 135, M)
        return [(.84, back), (1.0, mid)]

    @layout("exp_morgue_room", "ห้องดับจิตชันสูตรศพ", ["horror", "medical", "mystery", "interior"],
            floor=675, amb="sfx_hor_morgue_hum", spots=dict(left=(460, 730), table=(980, 725), right=(1520, 730)))
    def _(M):
        def back(c):
            room(c, M, (158, 174, 170), (124, 136, 134), 635, "tiles")
            P = Pen(c, M["k"], ol=2.2)
            # Cold storage stainless lockers back wall
            for r in range(3):
                for k in range(5):
                    x0, y0 = 260 + k * 280, 150 + r * 145
                    P.rect(x0, y0, 250, 128, (176, 186, 192), r=5, shade=.45)
                    P.rect(x0 + 95, y0 + 54, 60, 14, (78, 84, 92), r=3)
            # Overhead cold fluorescent bar
            P.rect(680, 52, 560, 20, (226, 248, 244))
            glow(c, 960, 72, 420, (178, 244, 232), .25)
        def mid(c):
            P = Pen(c, M["k"], ol=2.4)
            # Autopsy table center
            P.rect(740, 565, 480, 28, (188, 196, 202), r=4)
            P.rect(860, 593, 240, 78, (148, 156, 162))
            put(c, PR.REG, "pr_ekg_monitor", 540, 665, 135, M)
            put(c, PR.REG, "pr_iv_drip_stand", 1320, 675, 220, M)
        return [(.84, back), (1.0, mid)]

    @layout("exp_asylum_corridor", "ทางเดินโรงพยาบาลบ้าร้าง", ["horror", "asylum", "interior"],
            floor=680, amb="sfx_hor_asylum_amb", spots=dict(left=(540, 735), center=(960, 740), right=(1380, 735), far=(960, 560)))
    def _(M):
        def back(c):
            persp_corridor(c, M, (142, 152, 138), (96, 102, 94), (82, 88, 84), vx=960, vy=390, bw=260, bh=200, tile_col=(62, 68, 62))
            P = Pen(c, M["k"], ol=2.4)
            # Cell doors along left and right perspective walls
            for u in (.22, .56):
                lx = 830 - u * 720
                rx = 1090 + u * 720
                dh = 210 + u * 210
                dw = 86 + u * 96
                by = 490 + u * 210
                P.rect(lx - dw, by - dh, dw, dh, (82, 92, 86), r=4)
                P.rect(lx - dw * .72, by - dh * .76, dw * .44, dh * .22, (34, 38, 36))
                P.rect(rx, by - dh, dw, dh, (82, 92, 86), r=4)
                P.rect(rx + dw * .28, by - dh * .76, dw * .44, dh * .22, (34, 38, 36))
            # Flickering overhead bulb
            glow(c, 960, 220, 260, (176, 236, 192), .30)
            P.circ(960, 220, 14, (226, 255, 232))
        def mid(c):
            put(c, PR.REG, "wheelchair", 640, 665, 160, M)
        return [(.82, back), (1.0, mid)]

    @layout("exp_crime_alley", "ตรอกจุดเกิดเหตุอาชญากรรม", ["mystery", "crime", "city", "noir"],
            floor=670, amb="amb_city_night", spots=dict(left=(460, 725), scene=(980, 730), right=(1500, 725)))
    def _(M):
        def back(c):
            sky(c, M, 440)
            P = Pen(c, M["k"], ol=2.4)
            # Brick alley walls
            P.rect(X0, 80, 760, 560, (98, 62, 54), shade=.45)
            P.rect(1420, 60, 1100, 580, (86, 56, 52), shade=.45)
            ground(c, M, 560, (66, 68, 74), 16)
            # Red/blue police siren ambient bounce
            if is_night(M):
                glow(c, 320, 480, 420, (236, 52, 58), .28)
                glow(c, 1620, 480, 420, (52, 118, 246), .28)
        def mid(c):
            put(c, PR.REG, "pr_crime_tape_post", 960, 675, 155, M)
            put(c, PR.REG, "pr_body_chalk_tag", 760, 710, 55, M)
            put(c, PR.REG, "pr_body_chalk_tag", 1180, 705, 55, M)
            put(c, PR.REG, "pr_police_siren_light", 1560, 650, 72, M)
        return [(.78, back), (1.0, mid)]

    @layout("exp_haunted_mansion", "โถงคฤหาสน์ผีสิงบันไดคู่", ["horror", "gothic", "interior"],
            floor=675, amb="amb_room_night", spots=dict(left=(460, 730), center=(960, 735), right=(1480, 730), stairs=(960, 560)))
    def _(M):
        def back(c):
            room(c, M, (76, 66, 78), (82, 62, 50), 635, "planks")
            P = Pen(c, M["k"], ol=2.4)
            # Tall gothic arched window center-top
            P.curve([(840, 420), (840, 170), (960, 90), (1080, 170), (1080, 420)], M["sky"][0][1])
            P.line([(960, 90), (960, 420)], (44, 40, 48), 6)
            P.line([(840, 260), (1080, 260)], (44, 40, 48), 6)
            # Grand twin staircase
            P.poly([(780, 440), (1140, 440), (1320, 635), (600, 635)], (98, 68, 52), shade=.45)
            P.poly([(860, 440), (1060, 440), (1160, 635), (760, 635)], (136, 38, 44))
            for k in range(7):
                yy = 460 + k * 25
                P.line([(760 - k * 22, yy), (1160 + k * 22, yy)], (56, 38, 32), 3)
            # Chandelier
            P.line([(960, 0), (960, 150)], (42, 40, 46), 4)
            P.ell(960, 175, 160, 32, None, (196, 164, 86))
            for cx in (820, 890, 960, 1030, 1100):
                glow(c, cx, 155, 58, (246, 212, 128), .28)
        def mid(c):
            put(c, PR.REG, "pr_cursed_mirror", 320, 625, 195, M)
            put(c, PR.REG, "pr_grandfather_clock_mini", 1600, 635, 220, M)
        return [(.82, back), (1.0, mid)]

    @layout("exp_crematorium_yard", "ลานเมรุเผาศพวัดเก่า", ["horror", "thai", "temple"],
            floor=665, amb="amb_crickets_night", spots=dict(left=(460, 725), center=(960, 730), right=(1480, 725)))
    def _(M):
        def back(c):
            sky(c, M, 540)
            treeline(c, M, 530, 110, 88)
            ground(c, M, 535, (118, 114, 102), 20)
            put(c, SC.REG, "sc_thai_meru", 980, 600, 470, M)
            put(c, SC.REG, "sc_ghost_tree_banyan", 300, 625, 420, M)
            put(c, SC.REG, "sc_ruined_chedi", 1620, 610, 340, M)
        def mid(c):
            put(c, PR.REG, "pr_incense_urn", 980, 665, 86, M)
            put(c, PR.REG, "funeral_wreath", 680, 660, 130, M)
            put(c, PR.REG, "funeral_wreath", 1280, 660, 130, M)
        return [(.74, back), (1.0, mid)]

    @layout("exp_catacomb_tunnel", "อุโมงค์สุสานใต้ดิน", ["horror", "dungeon", "interior"],
            floor=680, amb="sfx_hor_catacomb_amb", spots=dict(left=(540, 735), center=(960, 740), right=(1380, 735)))
    def _(M):
        def back(c):
            persp_corridor(c, M, (86, 80, 74), (72, 68, 64), (54, 50, 48), vx=960, vy=390, bw=280, bh=220, tile_col=(48, 44, 42))
            P = Pen(c, M["k"], ol=2.4)
            P.rect(877,334,166,166,(36,32,36),False)
            P.circ(960,334,83,(36,32,36),False)
            for x in range(896,1030,26):
                P.line([(x,312),(x,498)],(17,18,22),6)
            for j in range(12):
                a=j*math.pi/12
                b=a+.244
                P.poly([(960+r*math.cos(v),334-r*math.sin(v)) for r,v in ((84,a),(116,a),(116,b),(84,b))],(108,96,83))
            # Stone arches receding
            for u in (.15, .45, .82):
                w0 = 280 + u * 1160
                h0 = 220 + u * 440
                P.curve([(960 - w0 / 2, 390 + h0 * .48), (960 - w0 / 2, 390 - h0 * .22),
                         (960, 390 - h0 * .52), (960 + w0 / 2, 390 - h0 * .22), (960 + w0 / 2, 390 + h0 * .48)], None, (58, 54, 50))
            # Torchlight sconces
            for tx in (440, 1480):
                glow(c, tx, 340, 180, (248, 168, 72), .36)
                P.circ(tx, 340, 16, (255, 206, 92))
        def mid(c):
            put(c, PR.REG, "pr_skull_candle", 580, 680, 88, M)
            put(c, PR.REG, "pr_iron_shackles", 1360, 685, 76, M)
        return [(.82, back), (1.0, mid)]

    @layout("exp_storm_lighthouse", "หน้าผาประภาคารกลางพายุ", ["horror", "sea", "mystery"],
            floor=670, amb="sfx_hor_storm_cliff", spots=dict(left=(460, 720), center=(960, 725), cliff=(1440, 710)))
    def _(M):
        def back(c):
            sky(c, M, 560)
            P = Pen(c, M["k"], ol=2.4)
            # Stormy sea
            vgrad(c, (X0, 500, X1, Y1), [(0, lit((38, 62, 82), M["k"])), (1, lit((22, 38, 54), M["k"]))])
            for k in range(10):
                P.line([(X0 + k * 280, 540 + (k % 2) * 30), (X0 + k * 280 + 180, 526 + (k % 2) * 30)], (186, 212, 224), 4, .45, smooth_=True)
            # Rocky cliff ledge foreground
            P.curve([(X0, 640), (420, 600), (1120, 610), (1760, 560), (X1, 610), (X1, Y1), (X0, Y1)], (72, 74, 78), shade=.5)
            put(c, SC.REG, "sc_lighthouse_red", 1480, 610, 490, M)
            # Sweeping lighthouse beam
            P.poly([(1480, 195), (260, 60), (260, 290)], (255, 240, 168), False, a=.22 if is_night(M) else .08)
        def mid(c):
            put(c, PR.REG, "pr_ship_anchor", 540, 685, 115, M)
        return [(.74, back), (1.0, mid)]

    # ==================== 3. HISTORICAL & PERIOD (6 layouts = 60 IDs) ====================
    @layout("exp_ayutthaya_market", "ตลาดโบราณสมัยอยุธยา", ["period", "thai", "market"],
            floor=665, amb="sfx_per_ayutthaya_amb", spots=dict(left=(460, 725), center=(960, 730), right=(1480, 725)))
    def _(M):
        def back(c):
            sky(c, M, 520)
            treeline(c, M, 510, 100, 31)
            put(c, SC.REG, "sc_ayutthaya_prang", 1040, 540, 380, M)
            ground(c, M, 535, (168, 146, 112), 26)
            put(c, SC.REG, "sc_thai_rice_barn", 300, 615, 290, M)
            put(c, SC.REG, "sc_grand_palace_hall", 1640, 605, 310, M)
        def mid(c):
            put(c, PR.REG, "pr_benjarong_jar", 520, 675, 90, M)
            put(c, PR.REG, "pr_silk_bolt", 1380, 675, 86, M)
            put(c, PR.REG, "pr_bamboo_fish_trap", 780, 670, 82, M)
        return [(.74, back), (1.0, mid)]

    @layout("exp_palace_throne", "ท้องพระโรงราชสำนักไทย", ["period", "thai", "royal", "interior"],
            floor=675, amb="sfx_per_palace_amb", spots=dict(throne=(960, 680), left=(480, 730), right=(1440, 730)))
    def _(M):
        def back(c):
            room(c, M, (146, 42, 42), (168, 128, 72), 625, "planks")
            P = Pen(c, M["k"], ol=2.4)
            # Red and gold columns
            for px in (180, 560, 1360, 1740):
                P.rect(px - 36, 0, 72, 625, (168, 42, 44), shade=.45)
                P.rect(px - 42, 575, 84, 50, (228, 188, 72))
                P.rect(px - 42, 40, 84, 34, (228, 188, 72))
            # Golden throne dais center
            P.rect(720, 545, 480, 80, (214, 174, 68), r=4, shade=.45)
            P.poly([(820, 545), (860, 260), (960, 130), (1060, 260), (1100, 545)], (232, 192, 74), shade=.45)
            # Carpet runner
            P.poly([(780, 625), (1140, 625), (1280, Y1), (640, Y1)], (158, 36, 46))
        def mid(c):
            put(c, PR.REG, "pr_royal_umbrella_tier", 680, 625, 280, M)
            put(c, PR.REG, "pr_royal_umbrella_tier", 1240, 625, 280, M)
        return [(.84, back), (1.0, mid)]

    @layout("exp_samurai_street", "ถนนเมืองเอโดะโบราณ", ["period", "japan", "town"],
            floor=670, amb="sfx_per_edo_amb", spots=dict(left=(480, 730), center=(960, 735), right=(1460, 730)))
    def _(M):
        def back(c):
            sky(c, M, 500)
            put(c, SC.REG, "sc_samurai_castle", 960, 535, 360, M)
            ground(c, M, 520, (146, 138, 126), 20)
            put(c, SC.REG, "sc_edo_inn", 320, 625, 310, M)
            put(c, SC.REG, "sc_edo_inn", 1600, 625, 310, M)
            put(c, SC.REG, "sc_sakura_tree_old", 640, 600, 320, M)
            put(c, SC.REG, "sc_japan_torii_red", 1280, 600, 260, M)
        def mid(c):
            put(c, SC.REG, "sc_stone_lantern_jp", 540, 665, 135, M)
            put(c, SC.REG, "sc_stone_lantern_jp", 1380, 665, 135, M)
        return [(.76, back), (1.0, mid)]

    @layout("exp_medieval_tavern", "โรงเตี๊ยมไม้ยุคกลาง", ["period", "medieval", "fantasy", "interior"],
            floor=670, amb="sfx_per_tavern_amb", spots=dict(bar=(480, 720), center=(980, 730), hearth=(1540, 710)))
    def _(M):
        def back(c):
            room(c, M, (158, 136, 108), (118, 84, 54), 630, "planks")
            P = Pen(c, M["k"], ol=2.4)
            # Timber beams
            for x0 in (240, 780, 1320, 1840):
                P.rect(x0 - 20, 0, 40, 630, (92, 62, 40))
            P.rect(X0, 120, X1 - X0, 34, (92, 62, 40))
            # Stone fireplace right
            P.rect(1420, 280, 340, 350, (124, 122, 118), shade=.5)
            P.curve([(1490, 630), (1490, 470), (1590, 420), (1690, 470), (1690, 630)], (38, 32, 30))
            glow(c, 1590, 560, 220, (255, 168, 62), .48)
            P.poly([(1540, 620), (1590, 490), (1640, 620)], (246, 146, 48))
            # Wooden bar left
            P.rect(160, 490, 560, 140, (104, 70, 44), shade=.45)
        def mid(c):
            put(c, PR.REG, "pr_oak_barrel", 260, 665, 118, M)
            put(c, PR.REG, "pr_oak_barrel", 370, 670, 112, M)
            put(c, PR.REG, "pr_medieval_lute", 1220, 650, 115, M)
        return [(.84, back), (1.0, mid)]

    @layout("exp_pirate_deck", "ดาดฟ้าเรือโจรสลัดกลางทะเล", ["period", "pirate", "sea"],
            floor=670, amb="sfx_per_ship_creak", spots=dict(left=(460, 725), mast=(960, 730), wheel=(1500, 710)))
    def _(M):
        def back(c):
            sky(c, M, 500)
            P = Pen(c, M["k"], ol=2.4)
            # Open ocean
            vgrad(c, (X0, 460, X1, 640), [(0, lit((48, 108, 148), M["k"])), (1, lit((36, 78, 112), M["k"]))])
            # Ship railing & plank deck
            P.rect(X0, 510, X1 - X0, 110, (112, 74, 46), shade=.45)
            P.rect(X0, 615, X1 - X0, Y1 - 615, (148, 104, 64))
            for k in range(-4, 24):
                P.line([(k * 120, 615), (k * 120, Y1)], (98, 66, 40), 3)
            # Main mast & billowing sail
            P.rect(920, -40, 72, 660, (104, 68, 42), shade=.5)
            P.curve([(990, 60), (1460, 160), (1420, 440), (990, 460)], (232, 224, 202), shade=.35)
        def mid(c):
            put(c, PR.REG, "pr_iron_cannon", 460, 665, 130, M)
            put(c, PR.REG, "pr_treasure_chest_gold", 1420, 670, 115, M)
            put(c, PR.REG, "pr_oak_barrel", 1620, 675, 118, M)
        return [(.76, back), (1.0, mid)]

    @layout("exp_ancient_ruins", "ปราสาทหินโบราณกลางป่า", ["period", "thai", "ancient", "adventure"],
            floor=665, amb="amb_forest_day", spots=dict(left=(460, 725), center=(960, 730), right=(1480, 725)))
    def _(M):
        def back(c):
            sky(c, M, 520)
            treeline(c, M, 510, 130, 55)
            ground(c, M, 535, (112, 126, 86), 24)
            put(c, SC.REG, "sc_khmer_sanctuary", 960, 615, 480, M)
            put(c, SC.REG, "sc_banyan_sacred", 280, 625, 410, M)
            put(c, SC.REG, "sc_mayan_pyramid", 1680, 600, 320, M)
        def mid(c):
            put(c, PR.REG, "pr_stone_tablet_egypt", 620, 665, 110, M)
            put(c, PR.REG, "pr_golden_chalice", 1320, 665, 78, M)
        return [(.74, back), (1.0, mid)]

    # ==================== 4. SCI-FI & FANTASY (6 layouts = 60 IDs) ====================
    @layout("exp_cyberpunk_street", "ถนนไซเบอร์พังก์นีออน", ["scifi", "cyberpunk", "city"],
            floor=675, amb="sfx_sf_cyber_street", spots=dict(left=(480, 730), center=(960, 735), right=(1460, 730)))
    def _(M):
        R = rng("exp_cyberpunk_street", M)
        def back(c):
            sky(c, M, 520)
            for k in range(8):
                put(c, SC.REG, "sc_cyber_skyscraper" if k % 2 == 0 else "sc_cyber_tower_gold",
                    -40 + k * 300, 595, R.randint(420, 580), M)
            # Wet reflective cyber street
            P = Pen(c, M["k"], ol=2.4)
            vgrad(c, (X0, 580, X1, Y1), [(0, (34, 38, 56)), (1, (22, 24, 38))])
            for sx, col in ((420, (244, 78, 186)), (960, (72, 232, 252)), (1520, (246, 198, 62))):
                glow(c, sx, 700, 260, col, .24)
            put(c, SC.REG, "sc_cyber_noodle_bar", 300, 635, 290, M)
            put(c, SC.REG, "sc_cyber_clinic", 1620, 635, 290, M)
        def mid(c):
            put(c, PR.REG, "pr_neon_vending", 660, 665, 185, M)
            put(c, PR.REG, "pr_hover_board", 1280, 680, 88, M)
        return [(.76, back), (1.0, mid)]

    @layout("exp_starship_bridge", "สะพานเดินเรือยานอวกาศ", ["scifi", "space", "interior"],
            floor=675, amb="sfx_sf_bridge_hum", spots=dict(captain=(960, 725), helm=(540, 730), comms=(1420, 730)))
    def _(M):
        def back(c):
            P = Pen(c, M["k"], ol=2.4)
            # Deep space viewport
            vgrad(c, (X0, Y0, X1, 560), [(0, (6, 10, 24)), (1, (18, 28, 56))])
            R = rng("exp_starship_bridge", M)
            for _ in range(180):
                P.circ(R.uniform(X0, X1), R.uniform(0, 520), R.uniform(1, 2.8), (224, 236, 255), False)
            # Planet visible outside
            P.circ(1380, 250, 128, (76, 134, 198), shade=.5)
            P.ell(1380, 250, 220, 38, None, (224, 206, 168))
            # Bridge hull framing & metal floor
            P.poly([(X0, Y0), (X1, Y0), (X1, 130), (1680, 100), (240, 100), (X0, 130)], (64, 72, 86))
            P.rect(X0, 540, X1 - X0, Y1 - 540, (54, 62, 76))
            for k in range(-4, 16):
                P.line([(960 + (k - 6) * 45, 540), (960 + (k - 6) * 190, Y1)], (72, 224, 248), 2, .32)
        def mid(c):
            put(c, PR.REG, "pr_holo_starmap", 960, 650, 165, M)
            put(c, PR.REG, "pr_cyber_terminal", 440, 640, 145, M)
            put(c, PR.REG, "pr_cyber_terminal", 1480, 640, 145, M)
        return [(.82, back), (1.0, mid)]

    @layout("exp_sci_fi_lab", "ห้องแล็บวิจัยไฮเทค", ["scifi", "lab", "interior"],
            floor=675, amb="sfx_sf_lab_amb", spots=dict(left=(460, 730), center=(960, 735), right=(1480, 730)))
    def _(M):
        def back(c):
            room(c, M, (216, 226, 236), (172, 184, 196), 630, "tiles")
            P = Pen(c, M["k"], ol=2.2)
            # Clean glowing ceiling panels
            for lx in (420, 960, 1500):
                P.rect(lx - 140, 36, 280, 24, (226, 248, 255))
                glow(c, lx, 60, 220, (142, 232, 255), .22)
            put(c, PR.REG, "pr_cryo_pod_blue", 380, 635, 300, M)
            put(c, PR.REG, "pr_bio_chamber", 960, 635, 310, M)
            put(c, PR.REG, "pr_fusion_core", 1540, 635, 300, M)
        def mid(c):
            put(c, PR.REG, "pr_holo_projector", 680, 670, 120, M)
            put(c, PR.REG, "pr_dna_tube", 1260, 665, 130, M)
        return [(.84, back), (1.0, mid)]

    @layout("exp_magic_academy", "โถงโรงเรียนเวทมนตร์", ["fantasy", "magic", "school", "interior"],
            floor=675, amb="sfx_fan_magic_school", spots=dict(left=(480, 730), center=(960, 735), right=(1460, 730)))
    def _(M):
        def back(c):
            room(c, M, (118, 96, 82), (104, 86, 72), 630, "tiles")
            P = Pen(c, M["k"], ol=2.4)
            # Tall bookshelves left & right
            for bx in (120, 1460):
                P.rect(bx, 120, 360, 510, (92, 62, 42), shade=.5)
                for r in range(5):
                    yy = 195 + r * 88
                    P.line([(bx + 10, yy), (bx + 350, yy)], (62, 42, 28), 8)
                    for k in range(8):
                        P.rect(bx + 22 + k * 40, yy - 58, 30, 54,
                               [(168, 52, 52), (52, 92, 168), (62, 138, 82), (156, 72, 168)][(r + k) % 4])
            # Stained-glass arch window center
            P.curve([(780, 520), (780, 180), (960, 80), (1140, 180), (1140, 520)], (78, 124, 198))
            glow(c, 960, 280, 320, (178, 212, 255), .25)
            # Floating candles
            for cx, cy in ((560, 160), (720, 120), (1200, 135), (1360, 175)):
                P.rect(cx - 8, cy, 16, 44, (244, 238, 218))
                glow(c, cx, cy - 12, 54, (255, 224, 112), .42)
        def mid(c):
            put(c, PR.REG, "pr_witch_cauldron", 640, 670, 118, M)
            put(c, PR.REG, "pr_portal_crystal", 1280, 670, 135, M)
        return [(.84, back), (1.0, mid)]

    @layout("exp_crystal_cavern", "ถ้ำผลึกคริสตัลเรืองแสง", ["fantasy", "cave", "magic"],
            floor=670, amb="sfx_fan_crystal_cave", spots=dict(left=(460, 725), center=(960, 730), right=(1480, 725)))
    def _(M):
        def back(c):
            P = Pen(c, M["k"], ol=2.4)
            vgrad(c, (X0, Y0, X1, Y1), [(0, (24, 28, 48)), (1, (44, 52, 78))])
            # Stalactites ceiling
            for k in range(12):
                sx = X0 + k * 250
                P.poly([(sx, Y0), (sx + 110, 140 + (k % 3) * 65), (sx + 220, Y0)], (48, 52, 72))
            # Cavern floor + glowing pool
            ground(c, M, 550, (68, 72, 92), 20)
            P.ell(960, 665, 360, 52, (72, 214, 242), a=.72)
            glow(c, 960, 665, 380, (92, 228, 255), .30)
            put(c, SC.REG, "sc_alien_crystal_cyan", 360, 625, 340, M)
            put(c, SC.REG, "sc_crystal_cluster_amy", 1560, 625, 360, M)
        def mid(c):
            put(c, SC.REG, "sc_crystal_cluster_em", 660, 650, 175, M)
            put(c, SC.REG, "sc_crystal_cluster_gold", 1320, 655, 185, M)
        return [(.78, back), (1.0, mid)]

    @layout("exp_dragon_peak", "ยอดเขาภูเขาไฟรังมังกร", ["fantasy", "dragon", "fire", "mountain"],
            floor=670, amb="sfx_fan_volcano_peak", spots=dict(left=(460, 725), center=(960, 730), right=(1480, 725)))
    def _(M):
        def back(c):
            sky(c, M, 540)
            P = Pen(c, M["k"], ol=2.4)
            # Volcano crater silhouette & magma glow
            P.poly([(460, 560), (880, 170), (1080, 170), (1540, 560)], (58, 46, 52), shade=.5)
            glow(c, 980, 180, 340, (248, 124, 42), .45)
            P.poly([(920, 175), (980, 140), (1040, 175), (1010, 420), (950, 420)], (246, 118, 42), False, a=.82)
            # Obsidian summit plateau
            ground(c, M, 550, (66, 54, 58), 22)
            put(c, SC.REG, "sc_obsidian_bridge", 960, 625, 240, M)
        def mid(c):
            put(c, SC.REG, "sc_crystal_cluster_ruby", 360, 670, 220, M)
            put(c, PR.REG, "pr_dragon_egg_red", 1460, 680, 125, M)
            put(c, PR.REG, "pr_dragon_egg_gold", 1580, 685, 112, M)
        return [(.74, back), (1.0, mid)]

    assert len(NAMES) == 30, f"Expected 30 new layouts (300 IDs), got {len(NAMES)}"
