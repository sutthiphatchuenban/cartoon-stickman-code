# -*- coding: utf-8 -*-
"""Multi-Angle Cinematic Location Pack: 10 dedicated perspective & camera-angle sets x 10 moods = 100 IDs.

Covers iconic cinematic angles missing from standard side-view sets:
- Reverse interior looking out (`ang_thai_house_reverse`)
- Low-angle looking up stairs (`ang_thai_house_stairs_low`)
- High-angle looking down stairs (`ang_thai_house_stairs_high`)
- Extreme deep 1-point horror/hospital corridor (`ang_corridor_deep_pov`)
- True Bird's-Eye Top-Down Thai alley (`ang_street_topdown`)
- True Bird's-Eye Top-Down Thai courtyard/temple (`ang_courtyard_topdown`)
- Car backseat POV looking through windshield (`ang_car_interior_back`)
- Angled 3/4 noir interrogation room (`ang_interrogation_ots`)
- Extreme low-angle rooftop looking up at vast sky (`ang_rooftop_low_sky`)
- Extreme worm's-eye forest canopy looking straight up (`ang_forest_canopy_low`)
"""
import math, random, zlib
import cairo
from .core import *
from . import scenery as SC, props as PR


NAMES = []


def install(L):
    X0, X1, Y0, Y1 = L.X0, L.X1, L.Y0, L.Y1
    sky, ground, put, room, treeline = L.sky, L.ground, L.put, L.room, L.treeline

    def layout(name, th, tags, **kw):
        NAMES.append(name)
        if isinstance(kw.get("amb"), str):
            kw["amb"] = dict(any=kw["amb"])
        return L.layout(name, th, tags, **kw)

    def rng(name, M, salt=0):
        return random.Random(zlib.crc32(name.encode()) + 7919 * M.get("seed", 0) + salt)

    def is_night(M):
        return bool(M["lights"]) or bool(M["win_night"])

    # 1. Thai wooden house REVERSE view (inside looking out onto dark porch & yard)
    @layout("ang_thai_house_reverse", "เรือนไม้ไทยมุมย้อนมองออกชาน", ["thai", "interior", "angle", "reverse", "horror"],
            floor=665, interior=True, amb="amb_room_night",
            spots=dict(left=(460, 725), door=(960, 680), porch=(960, 600), right=(1460, 725)))
    def _(M):
        def outside(c):
            sky(c, M, 540)
            treeline(c, M, 520, 120, 37)
            ground(c, M, 510, (56, 72, 48), 31)
            put(c, SC.REG, "banana_plant", 790, 560, 210, M)
            put(c, SC.REG, "banana_plant", 1160, 565, 220, M)
        def wall_and_floor(c):
            P = Pen(c, M["k"], ol=2.4)
            # Dark teak interior floor planks converging slightly toward open porch door
            P.poly([(X0, 620), (X1, 620), (X1, Y1), (X0, Y1)], (102, 72, 46), shade=.4)
            for k in range(-7, 8):
                P.line([(960 + k * 70, 620), (960 + k * 240, Y1)], (62, 42, 26), 2.5)
            # Left & right teak walls framing the open double wooden doorway (x=680..1240)
            P.rect(X0, Y0, 680 - X0, 620 - Y0, (86, 58, 38), shade=.45)
            P.rect(1240, Y0, X1 - 1240, 620 - Y0, (86, 58, 38), shade=.45)
            P.rect(680, Y0, 560, 165 - Y0, (74, 48, 30), shade=.45)
            for y0 in range(60, 620, 48):
                P.line([(X0, y0), (680, y0)], (54, 34, 22), 2.2)
                P.line([(1240, y0), (X1, y0)], (54, 34, 22), 2.2)
            # Wooden porch railing visible outside through doorway
            P.rect(680, 485, 560, 16, (72, 48, 30))
            for bx in range(720, 1220, 52):
                P.rect(bx, 495, 12, 125, (64, 42, 26))
            # Open double doors swung inward on left & right of frame
            P.poly([(680, 165), (560, 195), (560, 665), (680, 620)], (112, 76, 46), shade=.45)
            P.poly([(1240, 165), (1360, 195), (1360, 665), (1240, 620)], (112, 76, 46), shade=.45)
            # Side slatted window on left wall
            P.rect(160, 220, 290, 240, (24, 32, 42))
            for sy in range(250, 450, 32):
                P.line([(160, sy), (450, sy)], (74, 50, 32), 6)
            # Warm/eerie hanging porch bulb above doorway
            P.line([(960, 165), (960, 220)], (36, 34, 38), 3)
            P.circ(960, 228, 12, (255, 224, 146) if is_night(M) else (228, 226, 214))
            if is_night(M):
                glow(c, 960, 250, 360, (255, 192, 102), .34)
        return [(.52, outside), (1.0, wall_and_floor)]

    # 2. Thai wooden staircase LOW-ANGLE (looking UP from bottom of dark stairs!)
    @layout("ang_thai_house_stairs_low", "บันไดเรือนไทยมุมเงยต่ำ", ["thai", "interior", "angle", "low", "horror"],
            floor=710, interior=True, amb="amb_room_night",
            spots=dict(bottom=dict(x=960, y=755, h=380), mid=dict(x=960, y=515, h=305),
                       top=dict(x=960, y=315, h=265), left=dict(x=540, y=735, h=365), right=dict(x=1380, y=735, h=365)))
    def _(M):
        def back(c):
            P = Pen(c, M["k"], ol=2.4)
            # Converging tall walls leaning upward toward dark upper doorway
            P.rect(X0, Y0, X1 - X0, Y1 - Y0, (52, 36, 26))
            P.poly([(X0, Y0), (740, 60), (740, 310), (X0, Y1)], (82, 56, 36), shade=.45)
            P.poly([(X1, Y0), (1180, 60), (1180, 310), (X1, Y1)], (76, 52, 34), shade=.45)
            # Upper landing doorway (the ominous spot where a ghost looms!)
            P.rect(760, 60, 400, 250, (16, 18, 24))
            if is_night(M):
                glow(c, 960, 180, 290, (152, 216, 186) if M["grade"] == "cold" else (246, 192, 112), .26)
            # Rising teak stair steps widening dramatically toward camera bottom
            for k in range(8):
                u0 = k / 8.0
                u1 = (k + 1) / 8.0
                y0 = 310 + (Y1 - 310) * (u0 ** 1.25)
                y1 = 310 + (Y1 - 310) * (u1 ** 1.25)
                w0 = 220 + 640 * u0
                w1 = 220 + 640 * u1
                # Step tread (lighter) & riser (darker)
                ym = y0 + (y1 - y0) * 0.36
                P.poly([(960 - w0, y0), (960 + w0, y0), (960 + w1, ym), (960 - w1, ym)], (118, 84, 52))
                P.poly([(960 - w1, ym), (960 + w1, ym), (960 + w1, y1), (960 - w1, y1)], (72, 48, 30))
            # Tall converging wooden handrails on both sides
            P.line([(740, 180), (120, Y1)], (104, 68, 40), 16)
            P.line([(1180, 180), (1800, Y1)], (104, 68, 40), 16)
        return [(1.0, back)]

    # 3. Thai wooden staircase HIGH-ANGLE (looking DOWN from upper landing!)
    @layout("ang_thai_house_stairs_high", "บันไดเรือนไทยมุมสูงมองลง", ["thai", "interior", "angle", "high", "horror"],
            floor=650, interior=True, amb="amb_room_night",
            spots=dict(top=dict(x=960, y=695, h=340), mid=dict(x=960, y=490, h=250),
                       bottom=dict(x=960, y=275, h=165), left=dict(x=500, y=680, h=330), right=dict(x=1420, y=680, h=330)))
    def _(M):
        def back(c):
            P = Pen(c, M["k"], ol=2.4)
            # Lower foyer seen far below at top-center
            P.rect(X0, Y0, X1 - X0, Y1 - Y0, (44, 32, 24))
            P.rect(680, 40, 560, 260, (68, 48, 34))
            # Front door far down below
            P.rect(860, 70, 200, 190, (36, 26, 22))
            if is_night(M):
                glow(c, 960, 180, 260, (142, 184, 212), .22)
            # Side stairwell walls sloping steeply inward downward
            P.poly([(X0, Y0), (680, 260), (680, 40), (X0, Y0 - 80)], (76, 52, 34), shade=.45)
            P.poly([(X1, Y0), (1240, 260), (1240, 40), (X1, Y0 - 80)], (72, 48, 32), shade=.45)
            # Descending steps fanning out from distant landing (y=260) up to near camera edge (y=Y1)
            for k in range(9):
                u0 = k / 9.0
                u1 = (k + 1) / 9.0
                y0 = 260 + (Y1 - 260) * (u0 ** 1.15)
                y1 = 260 + (Y1 - 260) * (u1 ** 1.15)
                w0 = 240 + 580 * u0
                w1 = 240 + 580 * u1
                P.poly([(960 - w0, y0), (960 + w0, y0), (960 + w1, y1), (960 - w1, y1)],
                       (108, 76, 48) if k % 2 == 0 else (94, 64, 40))
            # Near upper wooden banister framing bottom-left & bottom-right
            P.line([(680, 260), (140, Y1)], (118, 82, 48), 18)
            P.line([(1240, 260), (1780, Y1)], (118, 82, 48), 18)
        return [(1.0, back)]

    # 4. Extreme deep 1-point corridor (hospital / dorm / hotel horror hallway!)
    @layout("ang_corridor_deep_pov", "ทางเดินยาวมุมลึก 1-Point", ["modern", "interior", "angle", "corridor", "horror"],
            floor=680, interior=True, amb="amb_room_night",
            spots=dict(near=dict(x=960, y=760, h=375), mid=dict(x=960, y=625, h=255),
                       far=dict(x=960, y=505, h=155), left=dict(x=580, y=715, h=335), right=dict(x=1340, y=715, h=335)))
    def _(M):
        R = rng("ang_corridor_deep_pov", M)
        def back(c):
            P = Pen(c, M["k"], ol=2.2)
            vx, vy, bw, bh = 960, 390, 210, 210
            bx0, bx1, by0, by1 = vx - bw / 2, vx + bw / 2, vy - bh / 2, vy + bh / 2
            # Ceiling, floor, side walls, ominous end wall
            P.poly([(X0, Y0), (X1, Y0), (bx1, by0), (bx0, by0)], (146, 152, 150))
            P.poly([(X0, Y1), (X1, Y1), (bx1, by1), (bx0, by1)], (134, 142, 140))
            P.poly([(X0, Y0), (bx0, by0), (bx0, by1), (X0, Y1)], (178, 186, 178), shade=.45)
            P.poly([(X1, Y0), (bx1, by0), (bx1, by1), (X1, Y1)], (166, 174, 166), shade=.45)
            P.rect(bx0, by0, bw, bh, (42, 48, 52))
            # End door at vanishing point
            P.rect(vx - 44, by1 - 132, 88, 132, (74, 82, 86))
            P.rect(vx - 26, by1 - 114, 52, 46, (28, 38, 44))
            # Rhythmic converging doors along left & right walls
            for u in (.16, .40, .68):
                dx_l = bx0 - (bx0 - X0) * u
                dx_r = bx1 + (X1 - bx1) * u
                dy_b = by1 + (Y1 - by1) * u
                dh = (by1 - by0) * (1.0 + u * 2.1) * 0.72
                dw = 42 + u * 115
                P.poly([(dx_l, dy_b), (dx_l - dw, dy_b + dw * .34), (dx_l - dw, dy_b - dh), (dx_l, dy_b - dh * .82)], (102, 82, 66))
                P.poly([(dx_r, dy_b), (dx_r + dw, dy_b + dw * .34), (dx_r + dw, dy_b - dh), (dx_r, dy_b - dh * .82)], (102, 82, 66))
            # Floor perspective tile lines
            for u in (.10, .24, .42, .64, .88):
                yy = by1 + (Y1 - by1) * (u ** 1.35)
                P.line([(X0, yy), (X1, yy)], (94, 102, 100), 1.8)
            for k in range(-5, 6):
                P.line([(vx + k * 24, by1), (vx + k * 280, Y1)], (94, 102, 100), 1.8)
            # Converging fluorescent ceiling light tubes with eerie glow pools
            for u in (.14, .36, .64, .88):
                ly = by0 - (by0 - Y0) * u
                lw = 36 + u * 145
                lit_on = (u > .25) or not is_night(M)
                col = (214, 246, 232) if lit_on else (72, 78, 76)
                P.rect(vx - lw / 2, ly - 5, lw, 10 + u * 10, col, r=3)
                if lit_on and is_night(M):
                    glow(c, vx, ly + 18, 90 + u * 220, (176, 236, 212), .26)
        return [(1.0, back)]

    # 5. Bird's-Eye Top-Down Thai Alley / Street (realistic smaller overhead human scale!)
    @layout("ang_street_topdown", "ซอยไทยมุมสูง Bird's-Eye", ["modern", "thai", "city", "angle", "top_down"],
            floor=520, adult_h=195, amb="amb_city_night",
            spots=dict(top=dict(x=960, y=240, h=180), center=dict(x=960, y=460, h=195),
                       bottom=dict(x=960, y=680, h=210), left=dict(x=580, y=460, h=195), right=dict(x=1340, y=460, h=195)))
    def _(M):
        R = rng("ang_street_topdown", M)
        def back(c):
            P = Pen(c, M["k"], ol=2.4)
            # Asphalt road surface
            P.rect(X0, Y0, X1 - X0, Y1 - Y0, (66, 68, 74))
            # Sidewalks & shophouse corrugated/tiled rooftops flanking left and right
            P.rect(X0, Y0, 460 - X0, Y1 - Y0, (132, 128, 122))
            P.rect(1460, Y0, X1 - 1460, Y1 - Y0, (132, 128, 122))
            for y0 in range(-120, 960, 220):
                rc1 = R.choice([(112, 66, 58), (82, 92, 104), (118, 92, 68)])
                rc2 = R.choice([(96, 74, 62), (76, 86, 98), (124, 68, 56)])
                P.rect(X0, y0, 310 - X0, 206, rc1, shade=.4)
                P.rect(1610, y0, X1 - 1610, 206, rc2, shade=.4)
                # Rooftop AC boxes & water tanks seen from above
                P.rect(190, y0 + 50, 74, 48, (186, 190, 194), r=4)
                P.circ(1730, y0 + 95, 36, (72, 134, 186))
            # Road markings & crosswalk
            for y0 in range(-60, 940, 120):
                P.rect(948, y0, 24, 62, (232, 198, 68), False)
            for x0 in range(520, 1400, 88):
                P.rect(x0, 320, 48, 165, (232, 230, 224), False, a=.78)
            # Overhead streetlamp pools
            if is_night(M):
                for ly in (140, 560):
                    glow(c, 480, ly, 260, (255, 208, 118), .34)
                    glow(c, 1440, ly + 120, 260, (255, 208, 118), .34)
        return [(1.0, back)]

    # 6. Bird's-Eye Top-Down Thai Courtyard / Temple Yard (realistic overhead human scale!)
    @layout("ang_courtyard_topdown", "ลานวัด/ลานบ้านมุมสูง Bird's-Eye", ["thai", "temple", "village", "angle", "top_down", "horror"],
            floor=520, adult_h=195, amb="amb_crickets_night",
            spots=dict(top=dict(x=960, y=240, h=180), center=dict(x=960, y=460, h=195),
                       bottom=dict(x=960, y=680, h=210), left=dict(x=580, y=480, h=195), right=dict(x=1340, y=480, h=195)))
    def _(M):
        def back(c):
            P = Pen(c, M["k"], ol=2.4)
            # Earth & grass courtyard from straight overhead
            P.rect(X0, Y0, X1 - X0, Y1 - Y0, (66, 84, 52))
            # Sweeping dirt temple courtyard & footpaths
            P.ell(960, 420, 620, 340, (132, 114, 86), shade=.3)
            P.rect(860, Y0, 200, Y1 - Y0, (132, 114, 86), False)
            # Red-and-gold Thai temple roof corner top-left
            P.poly([(X0, Y0), (540, Y0), (480, 240), (X0, 290)], (146, 42, 38), shade=.45)
            P.line([(X0, 286), (480, 236), (536, Y0)], (226, 186, 72), 10)
            # Spirit house roof top-right
            P.poly([(1480, 120), (1660, 120), (1690, 230), (1450, 230)], (168, 52, 46))
            P.rect(1520, 150, 100, 50, (224, 186, 72))
            # Giant overhead banyan canopy crowns on edges
            for tx, ty, tr in ((160, 620, 190), (1760, 600, 210), (1790, 210, 150)):
                P.circ(tx, ty, tr, (36, 68, 34), shade=.45)
                P.circ(tx - 24, ty - 24, tr * .68, (54, 92, 46), False, a=.65)
            if is_night(M):
                glow(c, 960, 420, 460, (176, 214, 198), .22)
        return [(1.0, back)]

    # 7. Car Interior Backseat POV (true 3-layer depth: road -> dash/wheel -> FOREGROUND seat backs!)
    @layout("ang_car_interior_back", "ในรถมุมเบาะหลังมองหน้ารถ", ["modern", "transport", "interior", "angle", "pov"],
            floor=980, adult_h=640, interior=True, amb="amb_city_night",
            spots=dict(
                driver=dict(x=1360, y=915, h=600, legs="sit", view="back"),
                passenger=dict(x=560, y=915, h=600, legs="sit", view="back"),
                road=dict(x=960, y=495, h=195),
                center=dict(x=960, y=915, h=580),
            ))
    def _(M):
        def outside_road(c):
            sky(c, M, 340)
            treeline(c, M, 330, 85, 53)
            P = Pen(c, M["k"], ol=2.2)
            # Receding perspective night highway seen through windshield
            P.rect(X0, 320, X1 - X0, 360, (52, 66, 48))
            P.poly([(860, 320), (1060, 320), (1560, 640), (360, 640)], (58, 62, 68))
            for u in (.15, .36, .62, .88):
                yy = 320 + 320 * u
                P.rect(960 - (4 + u * 10), yy, 8 + u * 20, 14 + u * 34, (236, 202, 72), False)
            if is_night(M):
                glow(c, 960, 480, 420, (255, 240, 186), .26)
        def cabin_mid(c):
            P = Pen(c, M["k"], ol=2.8)
            # Car roof liner, A-pillars & dark door frames
            P.rect(X0, Y0, X1 - X0, 118 - Y0, (34, 36, 42))
            P.poly([(X0, 100), (260, 100), (120, 560), (X0, 560)], (28, 30, 36))
            P.poly([(X1, 100), (1660, 100), (1800, 560), (X1, 560)], (28, 30, 36))
            # Dashboard & glowing instrument cluster aligned cleanly with driver seat (x=1360, right-hand drive!)
            P.poly([(X0, 505), (X1, 505), (X1, Y1), (X0, Y1)], (30, 32, 38))
            P.rect(1210, 518, 290, 74, (20, 24, 32), r=10)
            P.circ(1300, 555, 26, (54, 186, 236), False)
            P.circ(1415, 555, 26, (54, 186, 236), False)
            # Steering wheel directly in front of driver (x=1360)
            P.circ(1360, 575, 104, None, (20, 22, 26))
            P.circ(1360, 575, 86, None, (46, 48, 56))
            # Rearview mirror hanging top center
            P.line([(960, 115), (960, 168)], (24, 24, 28), 6)
            P.rect(860, 164, 200, 52, (24, 26, 30), r=8)
            P.rect(870, 172, 180, 36, (108, 128, 146), r=4)
        def seats_fg(c):
            # FOREGROUND layer (p=1.02 > 1.0): front seat backs sit IN FRONT of seated driver/passenger
            # so their legs & lower back tuck naturally inside the car seat while head & shoulders rise above!
            P = Pen(c, M["k"], ol=2.8)
            for sx in (560, 1360):
                # Seat backrest (y=635..960) cleanly covers torso/legs from backseat POV
                P.rect(sx - 185, 635, 370, 330, (42, 44, 52), r=32, shade=.45)
                P.line([(sx - 120, 650), (sx - 120, 940)], (30, 32, 38), 4)
                P.line([(sx + 120, 650), (sx + 120, 940)], (30, 32, 38), 4)
                # Metal headrest rods & low sculpted neck rest (keeps driver head cleanly visible above!)
                P.line([(sx - 44, 610), (sx - 44, 642)], (124, 128, 136), 7)
                P.line([(sx + 44, 610), (sx + 44, 642)], (124, 128, 136), 7)
                P.rect(sx - 84, 575, 168, 44, (50, 52, 60), r=18, shade=.4)
        return [(.72, outside_road), (1.0, cabin_mid), (1.02, seats_fg)]

    # 8. Angled 3/4 Noir Interrogation / Briefing Room
    @layout("ang_interrogation_ots", "ห้องสอบสวนมุมเฉียง 3/4", ["modern", "mystery", "detective", "interior", "angle"],
            floor=675, interior=True, amb="amb_room_night",
            spots=dict(left=(620, 720), center=(980, 710), right=(1340, 720), mirror=(420, 650)))
    def _(M):
        def back(c):
            P = Pen(c, M["k"], ol=2.4)
            # Off-center 3/4 corner wall at x=760
            P.poly([(X0, Y0), (760, 120), (760, 600), (X0, 740)], (96, 102, 98), shade=.45)
            P.poly([(760, 120), (X1, Y0), (X1, 660), (760, 600)], (118, 124, 118), shade=.4)
            # Ceiling & concrete floor
            P.poly([(X0, Y0), (X1, Y0), (760, 120)], (64, 68, 70))
            P.poly([(X0, 740), (760, 600), (X1, 660), (X1, Y1), (X0, Y1)], (84, 88, 90))
            for x in range(820,2010,216):
                P.line([(x,120-(x-760)*.142),(x,600+(x-760)*.0306)],(65,72,71),3,.66)
                for y in (166,482):P.circ(x+12,y,4,(59,65,67))
            P.line([(X0,725),(760,586),(X1,645)],(42,48,52),18)
            for j in range(4):
                P.rect(1440,155+j*14,181,8,(51,59,64))
            P.ell(1020,702,390,53,(33,37,46),False,.56)
            # Angled two-way mirror on left diagonal wall
            P.poly([(140, 220), (620, 260), (620, 480), (140, 520)], (36, 48, 56))
            P.line([(200, 260), (310, 460)], (118, 146, 162), 6, .25)
            # Stark hanging noir cone lamp + spotlight cone onto interrogation table
            P.line([(1020, Y0), (1020, 230)], (34, 36, 40), 4)
            P.poly([(955, 278), (1020, 225), (1085, 278)], (56, 60, 66))
            g = cairo.LinearGradient(1020, 278, 1020, 780)
            g.add_color_stop_rgba(0, 1.0, 0.94, 0.78, .38 if is_night(M) else .18)
            g.add_color_stop_rgba(1, 1.0, 0.94, 0.78, 0.0)
            c.set_source(g)
            c.move_to(965, 278); c.line_to(1075, 278); c.line_to(1380, 780); c.line_to(660, 780); c.close_path(); c.fill()
            # Metal table center
            P.rect(740, 565, 540, 22, (148, 154, 160))
            P.rect(780, 587, 22, 130, (92, 98, 104))
            P.rect(1220, 587, 22, 130, (92, 98, 104))
        return [(1.0, back)]

    # 9. Extreme Low-Angle Rooftop Looking Up at Vast Sky & Giant Moon
    @layout("ang_rooftop_low_sky", "ดาดฟ้าตึกมุมเงยฟ้ากว้าง", ["modern", "city", "angle", "low", "drama"],
            floor=730, amb="amb_wind_soft",
            spots=dict(left=(480, 755), center=(960, 755), right=(1440, 755), ledge=(960, 695)))
    def _(M):
        def far_sky(c):
            sky(c, M, 780)
            P = Pen(c, M["k"], ol=2.4)
            # Massive dramatic moon/sun high in the vast sky
            if is_night(M):
                glow(c, 960, 210, 420, (214, 228, 248), .34)
                P.circ(960, 210, 108, (236, 238, 226), False)
            # Converging distant skyscraper peaks leaning inward at bottom edges
            P.poly([(X0, 780), (X0, 320), (140, 340), (260, 780)], (48, 54, 68), shade=.45)
            P.poly([(X1, 780), (X1, 290), (1760, 320), (1640, 780)], (44, 50, 64), shade=.45)
        def ledge(c):
            P = Pen(c, M["k"], ol=2.6)
            # Rooftop parapet concrete wall low along bottom edge
            P.rect(X0, 640, X1 - X0, Y1 - 640, (124, 128, 134), shade=.45)
            P.rect(X0, 625, X1 - X0, 24, (158, 162, 168))
            # Tall water tank & antenna silhouette on far right looming high into sky
            P.rect(1520, 380, 210, 245, (76, 86, 98), r=14, shade=.45)
            P.line([(1625, 380), (1625, 130)], (58, 62, 68), 6)
            P.circ(1625, 130, 8, (236, 52, 52))
            if is_night(M):
                glow(c, 1625, 130, 68, (246, 56, 56), .48)
        return [(.45, far_sky), (1.0, ledge)]

    # 10. Extreme Worm's-Eye Deep Forest Canopy Looking Straight Up
    @layout("ang_forest_canopy_low", "ป่าลึกมุมเงยยอดไม้สูง", ["nature", "forest", "angle", "low", "horror"],
            floor=730, amb="amb_crickets_night",
            spots=dict(left=(520, 760), center=(960, 760), right=(1400, 760)))
    def _(M):
        def far_sky(c):
            sky(c, M, 760)
            if is_night(M):
                glow(c, 960, 260, 380, (176, 224, 206), .30)
        def trunks(c):
            P = Pen(c, M["k"], ol=2.6)
            # Converging towering giant banyan/jungle trunks leaning inward toward upper center sky!
            for bx, tx, w in ((-180, 380, 175), (140, 620, 125), (1780, 1300, 125), (2100, 1540, 175)):
                P.poly([(bx - w / 2, Y1), (bx + w / 2, Y1), (tx + w * .22, Y0), (tx - w * .22, Y0)], (56, 44, 34), shade=.5)
            # Dense dark overhead canopy leaves framing the glowing center sky gap
            for lx, ly, lr in ((160, 90, 260), (540, 40, 210), (1380, 40, 210), (1760, 90, 260), (960, -60, 220)):
                P.circ(lx, ly, lr, (28, 48, 30), shade=.45)
            # Eerie hanging banyan vines draping down from top canopy
            for vx in (380, 560, 740, 1220, 1420, 1600):
                P.line([(vx, Y0), (vx + math.sin(vx) * 28, 380 + (vx % 140))], (38, 52, 34), 6, smooth_=True)
            # Low dark forest floor edge at bottom
            P.rect(X0, 700, X1 - X0, Y1 - 700, (36, 48, 30))
        return [(.38, far_sky), (1.0, trunks)]
