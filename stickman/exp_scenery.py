# -*- coding: utf-8 -*-
"""Expansion Pack: 300 genuinely distinct architectural, landmark & natural scenery pieces:
- 75 Modern Urban & Thai Landmarks
- 75 Horror, Gothic & Ruined Structures
- 75 Historical & Period Architecture
- 75 Sci-Fi & Fantasy Structures

Every painter draws grounded at (0,0) up to y=-1 in unit space with solid planes,
shading, depth details, and subtle motion where fitting (wheels, windmills, crystals, portals).
"""
import math
from .studio_art import scenery
from .core import glow, mix, shade, INK, TAU

WOOD = (130, 88, 56); STONE = (138, 140, 144); METAL = (146, 152, 162)
DARK = (42, 44, 52); CREAM = (232, 224, 204); GOLD = (228, 188, 72)


def _draw_building(c, P, t, col, acc, style="shopfront", glow_c=None, ruined=False):
    if style == "shopfront":
        P.rect(-.68, -.88, 1.36, .88, col, r=.02, shade=.45)
        P.rect(-.72, -.96, 1.44, .10, acc, r=.02)
        for k in range(5):
            P.poly([(-.66 + k * .264, -.64), (-.66 + (k + 1) * .264, -.64),
                    (-.62 + (k + 1) * .264, -.50), (-.70 + k * .264, -.50)],
                   acc if k % 2 == 0 else CREAM)
        P.rect(-.54, -.46, .58, .34, (142, 186, 208), r=.02)
        P.rect(.14, -.46, .38, .46, shade(col, .65), r=.02)
        if glow_c:
            glow(c, 0, -.76, .48, glow_c, .35)
            P.rect(-.48, -.82, .96, .12, glow_c, r=.02)
    elif style == "skyscraper":
        P.rect(-.42, -.98, .84, .98, col, shade=.5)
        P.poly([(.42, -.98), (.58, -.92), (.58, 0), (.42, 0)], shade(col, .72))
        for r in range(7):
            for k in range(3):
                lit_w = (r + k) % 3 != 0
                P.rect(-.34 + k * .24, -.90 + r * .12, .16, .07, (glow_c or (246, 224, 146)) if lit_w else DARK, False)
        if glow_c:
            glow(c, 0, -.92, .45, glow_c, .32)
            P.rect(-.38, -1.04, .76, .08, acc, r=.02)
    elif style == "tower":
        P.poly([(-.28, 0), (-.16, -.96), (.16, -.96), (.28, 0)], col, shade=.5)
        P.rect(-.22, -.98, .44, .10, acc, r=.02)
        P.circ(0, -.76, .12, glow_c or CREAM)
        if glow_c:
            glow(c, 0, -.98, .42, glow_c, .42)
    elif style == "mansion":
        P.rect(-.72, -.66, 1.44, .66, col, shade=.5)
        P.poly([(-.78, -.66), (0, -.98), (.78, -.66)], acc, shade=.5)
        P.rect(-.24, -.92, .48, .28, shade(col, .9), shade=.4)
        P.poly([(-.28, -.92), (0, -1.10), (.28, -.92)], acc)
        for wx in (-.48, .32):
            P.rect(wx, -.52, .16, .24, glow_c or DARK, r=.03)
        P.rect(-.12, -.34, .24, .34, shade(acc, .7), r=.03)
    elif style == "thai_temple":
        P.rect(-.62, -.52, 1.24, .52, CREAM, shade=.4)
        for tier, (w0, y0, h0) in enumerate(((.82, -.52, .20), (.66, -.66, .20), (.48, -.80, .24))):
            P.poly([(-w0, y0), (0, y0 - h0), (w0, y0)], col if tier % 2 == 0 else acc, shade=.45)
        P.line([(0, -1.04), (0, -1.18)], GOLD, .035)
        for dx in (-.42, -.16, .16, .42):
            P.rect(dx - .04, -.52, .08, .52, acc)
    elif style == "prang":
        P.rect(-.46, -.18, .92, .18, col, shade=.5)
        for k in range(5):
            w0 = .38 - k * .06
            y0 = -.18 - k * .15
            P.rect(-w0, y0 - .15, w0 * 2, .15, col if k % 2 == 0 else acc, shade=.45)
        P.curve([(-.12, -.92), (0, -1.14), (.12, -.92)], acc, shade=.4)
    elif style == "torii":
        for sx in (-.42, .42):
            P.rect(sx - .06, -.82, .12, .82, col, shade=.45)
            P.rect(sx - .09, -.10, .18, .10, DARK)
        P.rect(-.58, -.68, 1.16, .08, col)
        P.curve([(-.72, -.88), (0, -.82), (.72, -.88), (.66, -.78), (0, -.74), (-.66, -.78)], col, shade=.45)
        P.rect(-.10, -.80, .20, .14, acc)
    elif style == "pagoda":
        for k in range(4):
            w0 = .54 - k * .08
            y0 = -.04 - k * .22
            P.rect(-w0 * .62, y0 - .16, w0 * 1.24, .16, acc, shade=.4)
            P.poly([(-w0, y0 - .14), (-w0 * .6, y0 - .24), (w0 * .6, y0 - .24), (w0, y0 - .14)], col, shade=.45)
        P.line([(0, -.92), (0, -1.12)], GOLD, .03)
    elif style == "castle":
        P.rect(-.68, -.62, 1.36, .62, col, shade=.5)
        for sx in (-.68, .44):
            P.rect(sx, -.88, .24, .88, shade(col, .9), shade=.5)
            P.poly([(sx - .04, -.88), (sx + .12, -1.10), (sx + .28, -.88)], acc)
        for k in range(5):
            P.rect(-.42 + k * .18, -.70, .10, .10, col)
        P.curve([(-.18, 0), (-.18, -.32), (0, -.44), (.18, -.32), (.18, 0)], DARK)
    elif style == "pyramid":
        P.poly([(-.78, 0), (0, -.94), (.78, 0)], col, shade=.5)
        P.poly([(0, -.94), (.78, 0), (.24, 0)], shade(col, .74))
        for k in range(1, 5):
            u = k / 5
            P.line([(-.78 * u, -(1 - u) * .94), (.78 * u, -(1 - u) * .94)], shade(col, .65), .012)
        if acc != col:
            P.poly([(-.16, -.76), (0, -.94), (.16, -.76)], acc)
    elif style == "greek":
        P.rect(-.72, -.10, 1.44, .10, col)
        for k in range(5):
            P.rect(-.62 + k * .29, -.74, .10, .64, col, shade=.4)
        P.poly([(-.76, -.74), (0, -.98), (.76, -.74)], acc, shade=.45)
    elif style == "dome":
        P.curve([(-.72, 0), (-.68, -.58), (0, -.84), (.68, -.58), (.72, 0)], col, shade=.45)
        for k in range(-2, 3):
            P.line([(k * .24, 0), (k * .12, -.76)], acc, .018)
        P.rect(-.16, -.28, .32, .28, DARK, r=.04)
        if glow_c:
            glow(c, 0, -.42, .48, glow_c, .3)
    elif style == "gate":
        for sx in (-.58, .44):
            P.rect(sx, -.86, .14, .86, col, shade=.5)
            P.circ(sx + .07, -.92, .08, acc)
        P.line([(-.52, -.78), (0, -.98), (.52, -.78)], acc, .04, smooth_=True)
        for k in range(7):
            x0 = -.42 + k * .14
            P.line([(x0, 0), (x0, -.76 - (1 - abs(k - 3) / 3) * .12)], DARK, .022)
    else:
        # Arch / bridge / overpass
        P.rect(-.78, -.56, 1.56, .20, col, shade=.45)
        for sx in (-.62, .62):
            P.rect(sx - .10, -.56, .20, .56, shade(col, .85), shade=.45)
        P.line([(-.76, -.56), (.76, -.56)], acc, .04)


def _draw_dynamic(c, P, t, col, acc, style="ferris", glow_c=None):
    if style == "ferris":
        P.line([(-.34, 0), (0, -.54), (.34, 0)], METAL, .05)
        r = .42
        P.circ(0, -.54, r, None, col)
        P.circ(0, -.54, r * .72, None, acc)
        for k in range(8):
            a = k * TAU / 8 + t * .35
            gx, gy = math.cos(a) * r, -.54 + math.sin(a) * r
            P.line([(0, -.54), (gx, gy)], METAL, .016)
            P.rect(gx - .05, gy, .10, .10, acc if k % 2 == 0 else col, r=.02)
        if glow_c:
            glow(c, 0, -.54, .52, glow_c, .28)
    elif style == "windmill":
        P.poly([(-.28, 0), (-.16, -.74), (.16, -.74), (.28, 0)], col, shade=.5)
        P.curve([(-.18, -.74), (0, -.92), (.18, -.74)], acc)
        for k in range(4):
            a = k * TAU / 4 + t * .6
            P.line([(0, -.76), (math.cos(a) * .48, -.76 + math.sin(a) * .48)], WOOD, .035)
            P.poly([(math.cos(a) * .12, -.76 + math.sin(a) * .12),
                    (math.cos(a) * .46, -.76 + math.sin(a) * .46),
                    (math.cos(a + .22) * .44, -.76 + math.sin(a + .22) * .44),
                    (math.cos(a + .22) * .12, -.76 + math.sin(a + .22) * .12)], CREAM, a=.85)
    elif style == "turbine":
        P.poly([(-.05, 0), (-.02, -.72), (.02, -.72), (.05, 0)], col, shade=.4)
        for k in range(3):
            a = k * TAU / 3 + t * 1.4
            P.line([(0, -.72), (math.cos(a) * .42, -.72 + math.sin(a) * .42)], acc, .032)
        P.circ(0, -.72, .045, DARK)
    elif style == "portal":
        if glow_c:
            glow(c, 0, -.52, .56, glow_c, .45)
        P.ell(0, -.52, .44, .48, col, shade=.5)
        P.ell(0, -.52, .32, .38, glow_c or acc, a=.82)
        for k in range(3):
            r0 = .10 + ((k / 3 + t * .3) % 1.0) * .24
            P.ell(0, -.52, r0, r0 * 1.15, None, (255, 255, 255), a=.55)
    elif style == "crystal":
        if glow_c:
            glow(c, 0, -.48, .54, glow_c, .42)
        for dx, w0, h0 in ((-.28, .12, .52), (0, .18, .92), (.26, .14, .64), (-.14, .10, .38)):
            P.poly([(dx - w0, 0), (dx - w0 * .7, -h0 * .78), (dx, -h0), (dx + w0 * .7, -h0 * .78), (dx + w0, 0)], col, shade=.4)
            P.line([(dx - w0 * .2, -h0 * .85), (dx - w0 * .3, -.12)], acc, .022, .65)
    elif style == "ship":
        P.curve([(-.74, -.26), (-.52, 0), (.52, 0), (.78, -.32), (.36, -.26), (-.36, -.26)], col, shade=.5)
        P.line([(0, -.26), (0, -.98)], WOOD, .045)
        P.curve([(0, -.92), (.42, -.72), (.38, -.38), (0, -.36)], acc, shade=.35)
        P.curve([(0, -.86), (-.32, -.68), (-.28, -.42), (0, -.40)], shade(acc, .92), shade=.35)
    elif style == "rocket":
        P.poly([(-.26, 0), (-.14, -.28), (.14, -.28), (.26, 0)], acc)
        P.curve([(-.18, -.16), (-.18, -.74), (0, -1.04), (.18, -.74), (.18, -.16)], col, shade=.45)
        P.circ(0, -.64, .08, (134, 212, 242))
        if glow_c:
            glow(c, 0, -.04, .34, glow_c, .48)
    elif style == "tree_magic":
        P.poly([(-.16, 0), (-.10, -.52), (.10, -.52), (.16, 0)], col, shade=.5)
        P.curve([(-.48, -.48), (-.42, -.86), (0, -1.02), (.42, -.86), (.48, -.48)], acc, shade=.4)
        if glow_c:
            glow(c, 0, -.72, .52, glow_c, .35)
            for sx, sy in ((-.22, -.68), (.16, -.78), (0, -.58)):
                P.circ(sx, sy, .045, glow_c, False)
    elif style == "dead_tree":
        P.poly([(-.14, 0), (-.08, -.54), (.08, -.54), (.14, 0)], col, shade=.55)
        for pts in ([(0, -.52), (-.34, -.76), (-.52, -.88)], [(0, -.52), (.28, -.74), (.48, -.94)],
                    [(-.22, -.68), (-.18, -.92)], [(.18, -.68), (.12, -.94)]):
            P.line(pts, col, .05, smooth_=True)
    elif style == "fountain":
        P.ell(0, -.08, .58, .12, col, shade=.45)
        P.rect(-.10, -.66, .20, .58, shade(col, .9), shade=.45)
        P.ell(0, -.42, .36, .08, col)
        P.ell(0, -.66, .22, .06, col)
        for s in (-1, 1):
            P.line([(0, -.72), (s * .24, -.86 + math.sin(t * 6) * .03), (s * .44, -.12)], acc, .026, smooth_=True)
    elif style == "crane":
        P.rect(-.12, -.94, .24, .94, col, shade=.4)
        for k in range(5):
            P.line([(-.12, -.16 * k), (.12, -.16 * (k + 1))], DARK, .016)
        P.rect(-.44, -.96, 1.18, .10, col)
        P.line([(.56, -.86), (.56, -.46 + math.sin(t * 1.6) * .06)], DARK, .018)
        P.rect(.48, -.46 + math.sin(t * 1.6) * .06, .16, .12, acc)
    elif style == "spirit_house":
        P.rect(-.08, -.48, .16, .48, col, shade=.45)
        P.rect(-.32, -.54, .64, .08, acc)
        P.rect(-.24, -.78, .48, .24, col, shade=.4)
        P.poly([(-.36, -.78), (0, -1.04), (.36, -.78)], acc, shade=.45)
        P.line([(0, -1.04), (0, -1.16)], GOLD, .03)
    elif style == "floating_island":
        bob = math.sin(t * 1.6) * .04
        P.poly([(-.56, -.54 + bob), (.56, -.54 + bob), (.24, -.16 + bob), (0, -.04 + bob), (-.28, -.18 + bob)], col, shade=.5)
        P.ell(0, -.56 + bob, .58, .14, acc, shade=.4)
        if glow_c:
            glow(c, 0, -.32 + bob, .45, glow_c, .32)
    else:
        # Stand / altar / monolith / well
        P.rect(-.36, -.86, .72, .86, col, r=.04, shade=.5)
        P.rect(-.42, -.14, .84, .14, shade(col, .8))
        P.circ(0, -.52, .16, acc)
        if glow_c:
            glow(c, 0, -.52, .38, glow_c, .38)


def _sc(sid, th, tags, aspect, fn_name, kw):
    return (sid, th, tags, aspect, fn_name, kw)


SCENERY_300 = [
    # ==================== 1. MODERN URBAN & THAI LANDMARKS (75) ====================
    _sc("sc_bts_viaduct", "ตอม่อและรางรถไฟฟ้า BTS", ["modern", "thai", "city"], 1.5, "bldg", dict(col=(168, 174, 180), acc=(72, 162, 108), style="arch")),
    _sc("sc_spirit_house_grand", "ศาลพระภูมิทรงไทยใหญ่", ["modern", "thai", "spiritual"], .9, "dyn", dict(col=CREAM, acc=GOLD, style="spirit_house")),
    _sc("sc_spirit_house_red", "ศาลเจ้าที่ตี่จู่เอี๊ยะแดงทอง", ["modern", "thai", "chinese"], .9, "dyn", dict(col=(178, 44, 46), acc=GOLD, style="spirit_house")),
    _sc("sc_ferris_wheel", "ชิงช้าสวรรค์งานวัดหมุนได้", ["modern", "thai", "festival"], 1.1, "dyn", dict(col=(218, 72, 82), acc=(246, 206, 62), style="ferris", glow_c=(255, 224, 128))),
    _sc("sc_ferris_neon", "ชิงช้าสวรรค์นีออนริมแม่น้ำ", ["modern", "city", "night"], 1.1, "dyn", dict(col=(72, 186, 236), acc=(244, 102, 198), style="ferris", glow_c=(92, 224, 255))),
    _sc("sc_cafe_storefront", "หน้าร้านคาเฟ่มินิมอลกันสาด", ["modern", "cafe", "city"], 1.4, "bldg", dict(col=(236, 226, 210), acc=(142, 98, 66), style="shopfront")),
    _sc("sc_conv_storefront", "หน้าร้านสะดวกซื้อ 24 ชม.", ["modern", "thai", "city"], 1.4, "bldg", dict(col=(240, 242, 244), acc=(54, 152, 92), style="shopfront", glow_c=(236, 134, 52))),
    _sc("sc_ramen_shopfront", "หน้าร้านราเมนญี่ปุ่นโคมแดง", ["modern", "japan", "food"], 1.4, "bldg", dict(col=(112, 82, 58), acc=(196, 52, 48), style="shopfront", glow_c=(246, 198, 92))),
    _sc("sc_arcade_storefront", "หน้าร้านเกมอาเขตไฟนีออน", ["modern", "city", "gamer"], 1.4, "bldg", dict(col=(52, 46, 74), acc=(236, 86, 178), style="shopfront", glow_c=(72, 232, 248))),
    _sc("sc_bakery_facade", "หน้าร้านเบเกอรี่กันสาดชมพู", ["modern", "cafe", "shop"], 1.4, "bldg", dict(col=(244, 236, 226), acc=(228, 128, 152), style="shopfront")),
    _sc("sc_laundromat_front", "หน้าร้านซักผ้าหยอดเหรียญ", ["modern", "city", "shop"], 1.4, "bldg", dict(col=(226, 236, 244), acc=(62, 138, 206), style="shopfront", glow_c=(156, 224, 255))),
    _sc("sc_pharmacy_front", "หน้าร้านขายยาป้ายไฟเขียว", ["modern", "city", "medical"], 1.4, "bldg", dict(col=(242, 246, 244), acc=(58, 168, 108), style="shopfront", glow_c=(112, 244, 156))),
    _sc("sc_glass_skyscraper", "ตึกระฟ้ากระจกใจกลางเมือง", ["modern", "city"], .85, "bldg", dict(col=(78, 106, 136), acc=(156, 196, 224), style="skyscraper", glow_c=(246, 228, 152))),
    _sc("sc_office_tower_grey", "อาคารสำนักงานสูงสีเทา", ["modern", "city", "office"], .85, "bldg", dict(col=(118, 126, 136), acc=(72, 82, 96), style="skyscraper")),
    _sc("sc_condo_highrise", "คอนโดมิเนียมสูงสีครีม", ["modern", "city", "home"], .85, "bldg", dict(col=(214, 204, 188), acc=(142, 118, 92), style="skyscraper")),
    _sc("sc_tower_crane", "เครนก่อสร้างตึกสูงสีเหลือง", ["modern", "city", "work"], 1.2, "dyn", dict(col=(236, 188, 52), acc=(196, 62, 52), style="crane")),
    _sc("sc_harbor_crane", "เครนยกตู้คอนเทนเนอร์ท่าเรือ", ["modern", "port", "work"], 1.2, "dyn", dict(col=(206, 72, 56), acc=(52, 118, 186), style="crane")),
    _sc("sc_wind_turbine", "กังหันลมผลิตไฟฟ้าสีขาว", ["modern", "nature", "energy"], 1.0, "dyn", dict(col=(238, 242, 246), acc=(214, 222, 230), style="turbine")),
    _sc("sc_lighthouse_red", "ประภาคารริมทะเลแถบแดงขาว", ["modern", "sea"], .8, "bldg", dict(col=(236, 234, 228), acc=(206, 52, 52), style="tower", glow_c=(255, 236, 146))),
    _sc("sc_clock_tower_city", "หอนาฬิกากลางเมือง", ["modern", "thai", "city"], .8, "bldg", dict(col=(196, 178, 148), acc=(134, 88, 56), style="tower")),
    _sc("sc_radio_tower", "เสาสัญญาณวิทยุและโทรทัศน์", ["modern", "city", "tech"], .8, "bldg", dict(col=(186, 62, 56), acc=(238, 238, 236), style="tower", glow_c=(246, 58, 58))),
    _sc("sc_airport_control", "หอบังคับการบินสนามบิน", ["modern", "travel", "city"], .85, "bldg", dict(col=(218, 224, 230), acc=(62, 128, 176), style="tower", glow_c=(142, 224, 255))),
    _sc("sc_plaza_fountain", "น้ำพุกลางลานสาธารณะ", ["modern", "city", "park"], 1.2, "dyn", dict(col=(186, 188, 192), acc=(134, 206, 238), style="fountain")),
    _sc("sc_overpass_arch", "สะพานลอยคนข้ามเมือง", ["modern", "thai", "city"], 1.5, "bldg", dict(col=(156, 162, 168), acc=(236, 186, 52), style="arch")),
    _sc("sc_highway_gantry", "ป้ายโครงเหล็กทางด่วนสีเขียว", ["modern", "city", "road"], 1.5, "bldg", dict(col=(52, 128, 86), acc=CREAM, style="arch")),
    _sc("sc_park_gate", "ซุ้มประตูสวนสาธารณะ", ["modern", "park"], 1.25, "bldg", dict(col=(68, 124, 78), acc=GOLD, style="gate")),
    _sc("sc_school_gate_modern", "ประตูรั้วโรงเรียนมัธยม", ["modern", "thai", "school"], 1.25, "bldg", dict(col=(186, 146, 108), acc=(62, 106, 168), style="gate")),
    _sc("sc_stadium_dome", "โดมสนามกีฬาขนาดใหญ่", ["modern", "sport", "city"], 1.45, "bldg", dict(col=(224, 228, 234), acc=(62, 118, 196), style="dome", glow_c=(246, 240, 196))),
    _sc("sc_planetarium_dome", "ท้องฟ้าจำลองโดมขาว", ["modern", "science", "city"], 1.45, "bldg", dict(col=(236, 238, 242), acc=(82, 126, 178), style="dome")),
    _sc("sc_greenhouse_glass", "เรือนกระจกสวนพฤกษศาสตร์", ["modern", "nature", "park"], 1.45, "bldg", dict(col=(168, 212, 218), acc=(78, 142, 86), style="dome")),
    _sc("sc_temple_fair_booth", "ซุ้มปาโป่งงานวัดสีสด", ["modern", "thai", "festival"], 1.4, "bldg", dict(col=(236, 192, 62), acc=(206, 52, 58), style="shopfront", glow_c=(255, 224, 112))),
    _sc("sc_food_truck_stall", "ซุ้มฟู้ดทรักตลาดนัด", ["modern", "food", "market"], 1.4, "bldg", dict(col=(68, 156, 186), acc=(244, 186, 62), style="shopfront")),
    _sc("sc_coffee_kiosk", "ซุ้มกาแฟริมทางไม้", ["modern", "cafe", "street"], 1.4, "bldg", dict(col=(156, 112, 74), acc=(72, 124, 82), style="shopfront")),
    _sc("sc_barber_shopfront", "หน้าร้านตัดผมบาร์เบอร์", ["modern", "city", "shop"], 1.4, "bldg", dict(col=(186, 172, 152), acc=(52, 92, 176), style="shopfront")),
    _sc("sc_pet_shop_front", "หน้าร้านขายอุปกรณ์สัตว์เลี้ยง", ["modern", "city", "animal"], 1.4, "bldg", dict(col=(236, 206, 142), acc=(218, 112, 72), style="shopfront")),
    _sc("sc_bookstore_front", "หน้าร้านหนังสืออิสระ", ["modern", "city", "book"], 1.4, "bldg", dict(col=(118, 142, 124), acc=(196, 142, 78), style="shopfront")),
    _sc("sc_police_box", "ป้อมตำรวจจราจรสี่แยก", ["modern", "thai", "police"], 1.0, "dyn", dict(col=(236, 236, 234), acc=(168, 52, 52), style="spirit_house")),
    _sc("sc_guard_booth", "ป้อมยามหมู่บ้านจัดสรร", ["modern", "city", "home"], 1.0, "dyn", dict(col=(218, 224, 230), acc=(62, 108, 168), style="spirit_house")),
    _sc("sc_bus_shelter_mod", "ป้ายรถเมล์หลังคาโค้ง", ["modern", "city", "transport"], 1.5, "bldg", dict(col=(82, 134, 178), acc=(236, 196, 62), style="arch")),
    _sc("sc_gas_canopy", "หลังคาปั๊มน้ำมันทันสมัย", ["modern", "road", "city"], 1.5, "bldg", dict(col=(52, 108, 186), acc=(224, 62, 52), style="arch")),
    _sc("sc_billboard_frame", "ป้ายบิลบอร์ดขนาดใหญ่ริมทางด่วน", ["modern", "city", "road"], 1.45, "bldg", dict(col=(238, 236, 226), acc=(214, 62, 58), style="arch")),
    _sc("sc_container_stack", "กองตู้คอนเทนเนอร์สีฟ้าแดง", ["modern", "port", "city"], 1.4, "bldg", dict(col=(58, 118, 168), acc=(196, 62, 54), style="shopfront")),
    _sc("sc_factory_modern", "อาคารโรงงานอุตสาหกรรมหลังคาฟันเลื่อย", ["modern", "work", "city"], 1.4, "bldg", dict(col=(142, 148, 156), acc=(84, 92, 102), style="mansion")),
    _sc("sc_hospital_modern", "อาคารโรงพยาบาลทันสมัยกากบาทแดง", ["modern", "medical", "city"], 1.0, "bldg", dict(col=(236, 240, 244), acc=(214, 48, 52), style="skyscraper")),
    _sc("sc_hotel_luxury", "โรงแรมหรูริมแม่น้ำเจ้าพระยา", ["modern", "travel", "city"], .9, "bldg", dict(col=(226, 214, 192), acc=GOLD, style="skyscraper", glow_c=(255, 228, 152))),
    _sc("sc_mall_entrance", "ทางเข้าห้างสรรพสินค้ากระจกใหญ่", ["modern", "city", "shop"], 1.4, "bldg", dict(col=(156, 196, 224), acc=(236, 186, 68), style="mansion", glow_c=(246, 234, 186))),
    _sc("sc_cinema_marquee", "หน้าโรงภาพยนตร์ป้ายไฟนีออน", ["modern", "city", "media"], 1.4, "bldg", dict(col=(148, 42, 52), acc=(246, 206, 72), style="shopfront", glow_c=(255, 224, 118))),
    _sc("sc_concert_stage", "เวทีคอนเสิร์ตกลางแจ้งโครงเหล็ก", ["modern", "music", "festival"], 1.5, "bldg", dict(col=(46, 48, 58), acc=(236, 78, 178), style="arch")),
    _sc("sc_basketball_court", "แป้นบาสเกตบอลลานกีฬา", ["modern", "sport", "park"], .95, "dyn", dict(col=(186, 192, 198), acc=(224, 96, 48), style="crane")),
    _sc("sc_beach_lifeguard_t", "หอไลฟ์การ์ดไม้ริมชายหาด", ["modern", "beach", "sea"], .9, "dyn", dict(col=(236, 234, 226), acc=(214, 62, 52), style="spirit_house")),
    _sc("sc_cruise_ship", "เรือสำราญขนาดใหญ่สีขาว", ["modern", "sea", "travel"], 1.4, "dyn", dict(col=(238, 240, 244), acc=(52, 108, 186), style="ship")),
    _sc("sc_cargo_ship", "เรือบรรทุกสินค้าเดินสมุทร", ["modern", "sea", "port"], 1.4, "dyn", dict(col=(168, 54, 48), acc=(68, 134, 178), style="ship")),
    _sc("sc_yacht_white", "เรือยอชต์หรูใบขาว", ["modern", "sea", "rich"], 1.35, "dyn", dict(col=(244, 244, 244), acc=(48, 92, 168), style="ship")),
    _sc("sc_camping_cabin", "บ้านพักรีสอร์ตไม้สามเหลี่ยม", ["modern", "nature", "travel"], 1.35, "bldg", dict(col=(168, 124, 78), acc=(72, 118, 68), style="mansion")),
    _sc("sc_pool_villa", "พูลวิลล่าโมเดิร์นสีขาว", ["modern", "rich", "travel"], 1.4, "bldg", dict(col=(242, 244, 246), acc=(72, 186, 218), style="shopfront")),
    _sc("sc_train_station_mod", "อาคารสถานีรถไฟชานเมือง", ["modern", "thai", "transport"], 1.4, "bldg", dict(col=(234, 214, 168), acc=(178, 56, 52), style="mansion")),
    _sc("sc_solar_station", "สถานีชาร์จรถไฟฟ้า EV", ["modern", "city", "tech"], 1.45, "bldg", dict(col=(72, 168, 122), acc=(236, 242, 244), style="arch")),
    _sc("sc_water_tower_mod", "หอถังน้ำประปาทรงแชมเปญ", ["modern", "thai", "village"], .8, "bldg", dict(col=(142, 186, 214), acc=(236, 238, 240), style="tower")),
    _sc("sc_suspension_bridge", "เสาสะพานแขวนพระรามแปด", ["modern", "thai", "city"], 1.0, "dyn", dict(col=(236, 196, 72), acc=(224, 228, 234), style="crane")),
    _sc("sc_park_gazebo", "ศาลาหกเหลี่ยมกลางสวน", ["modern", "park"], 1.0, "dyn", dict(col=CREAM, acc=(78, 128, 86), style="spirit_house")),
    _sc("sc_suburban_house", "บ้านเดี่ยวสองชั้นชานเมือง", ["modern", "home"], 1.35, "bldg", dict(col=(232, 224, 206), acc=(148, 72, 58), style="mansion")),
    _sc("sc_townhouse_row", "ทาวน์เฮาส์สีพาสเทล", ["modern", "thai", "home"], 1.35, "bldg", dict(col=(196, 216, 224), acc=(118, 134, 152), style="mansion")),
    _sc("sc_dorm_building", "ตึกหอพักนักศึกษา", ["modern", "school", "home"], .9, "bldg", dict(col=(214, 198, 174), acc=(176, 108, 72), style="skyscraper")),
    _sc("sc_university_hall", "หอประชุมมหาวิทยาลัย", ["modern", "school", "thai"], 1.4, "bldg", dict(col=(236, 230, 216), acc=(168, 54, 52), style="greek")),
    _sc("sc_fire_station", "สถานีดับเพลิงประตูแดง", ["modern", "rescue", "city"], 1.4, "bldg", dict(col=(196, 68, 56), acc=CREAM, style="shopfront")),
    _sc("sc_post_office_thai", "ที่ทำการไปรษณีย์ไทย", ["modern", "thai", "city"], 1.4, "bldg", dict(col=(236, 236, 234), acc=(206, 48, 48), style="shopfront")),
    _sc("sc_bank_branch", "อาคารธนาคารเสาใหญ่", ["modern", "city", "bank"], 1.4, "bldg", dict(col=(218, 222, 228), acc=(52, 86, 152), style="greek")),
    _sc("sc_court_house", "อาคารศาลยุติธรรม", ["modern", "court", "city"], 1.4, "bldg", dict(col=(228, 224, 214), acc=(134, 128, 118), style="greek")),
    _sc("sc_zoo_entrance", "ซุ้มประตูสวนสัตว์", ["modern", "park", "animal"], 1.25, "bldg", dict(col=(142, 104, 66), acc=(78, 156, 78), style="gate")),
    _sc("sc_pier_pavilion", "ศาลาท่าน้ำเรือด่วนเจ้าพระยา", ["modern", "thai", "river"], 1.4, "bldg", dict(col=(224, 214, 192), acc=(52, 104, 162), style="thai_temple")),
    _sc("sc_temple_bell_stand", "หอระฆังวัดสมัยใหม่", ["modern", "thai", "temple"], .85, "dyn", dict(col=CREAM, acc=(196, 56, 48), style="spirit_house")),
    _sc("sc_monument_arch", "ซุ้มประตูชัยกลางวงเวียน", ["modern", "city"], 1.25, "bldg", dict(col=(216, 208, 192), acc=GOLD, style="gate")),
    _sc("sc_skywalk_glass", "ทางเชื่อมสกายวอล์กกระจก", ["modern", "thai", "city"], 1.5, "bldg", dict(col=(156, 198, 218), acc=(78, 92, 108), style="arch")),
    _sc("sc_skateboard_park", "แรมป์สเกตบอร์ดคอนกรีต", ["modern", "sport", "city"], 1.4, "bldg", dict(col=(156, 160, 166), acc=(224, 112, 58), style="arch")),
    _sc("sc_rooftop_helipad", "ลานจอดเฮลิคอปเตอร์ดาดฟ้า", ["modern", "city", "rescue"], 1.4, "bldg", dict(col=(104, 110, 118), acc=(244, 206, 52), style="arch")),

    # ==================== 2. HORROR, GOTHIC & RUINED STRUCTURES (75) ====================
    _sc("sc_haunted_mansion", "คฤหาสน์ผีสิงวิกตอเรียร้าง", ["horror", "gothic"], 1.4, "bldg", dict(col=(72, 68, 78), acc=(44, 40, 48), style="mansion", glow_c=(134, 236, 156))),
    _sc("sc_gothic_belltower", "หอระฆังโกธิกเก่าคร่ำคร่า", ["horror", "gothic"], .85, "bldg", dict(col=(84, 82, 92), acc=(52, 50, 58), style="tower", glow_c=(186, 224, 196))),
    _sc("sc_cemetery_iron_gate", "ประตูเหล็กดัดสุสานร้าง", ["horror", "cemetery"], 1.25, "bldg", dict(col=(88, 90, 96), acc=(44, 46, 52), style="gate")),
    _sc("sc_stone_mausoleum", "สุสานหินอ่อนตระกูลเก่า", ["horror", "cemetery"], 1.35, "bldg", dict(col=(128, 130, 134), acc=(88, 90, 96), style="greek")),
    _sc("sc_thai_meru", "เมรุเผาศพปล่องสูงวัดเก่า", ["horror", "thai", "temple"], .95, "bldg", dict(col=(186, 182, 174), acc=(124, 62, 56), style="prang")),
    _sc("sc_abandoned_hospital", "ตึกโรงพยาบาลร้างหน้าต่างแตก", ["horror", "medical"], .9, "bldg", dict(col=(118, 126, 122), acc=(72, 82, 78), style="skyscraper")),
    _sc("sc_asylum_gate", "ประตูรั้วโรงพยาบาลบ้าร้าง", ["horror", "asylum"], 1.25, "bldg", dict(col=(96, 102, 98), acc=(142, 62, 54), style="gate")),
    _sc("sc_dead_gnarled_oak", "ต้นไม้ตายซากกิ่งหงิกงอ", ["horror", "forest", "night"], 1.1, "dyn", dict(col=(62, 52, 46), acc=(44, 38, 34), style="dead_tree")),
    _sc("sc_dead_willow", "ต้นหลิวตายซากริมบึง", ["horror", "forest", "night"], 1.1, "dyn", dict(col=(56, 62, 58), acc=(38, 42, 40), style="dead_tree")),
    _sc("sc_cursed_well_roof", "บ่อน้ำร้างต้องสาปมีหลังคา", ["horror", "village", "japan"], .9, "dyn", dict(col=(104, 106, 110), acc=(72, 54, 44), style="spirit_house")),
    _sc("sc_ruined_shrine", "ศาลเจ้าร้างปกคลุมเถาวัลย์", ["horror", "thai", "ruins"], .95, "dyn", dict(col=(112, 108, 98), acc=(68, 92, 62), style="spirit_house")),
    _sc("sc_shipwreck_hull", "ซากเรืออับปางผุพัง", ["horror", "sea", "ruins"], 1.4, "dyn", dict(col=(84, 62, 48), acc=(118, 112, 98), style="ship")),
    _sc("sc_ghost_galleon", "เรือผีสิงใบเรือขาดวิ่น", ["horror", "sea", "ghost"], 1.4, "dyn", dict(col=(52, 56, 64), acc=(134, 214, 186), style="ship")),
    _sc("sc_creepy_ferris", "ชิงช้าสวรรค์สวนสนุกร้างขึ้นสนิม", ["horror", "ruins"], 1.1, "dyn", dict(col=(118, 72, 62), acc=(84, 86, 92), style="ferris")),
    _sc("sc_abandoned_school", "อาคารเรียนร้างกลางดึก", ["horror", "school"], 1.4, "bldg", dict(col=(124, 118, 108), acc=(78, 62, 54), style="mansion")),
    _sc("sc_burned_house", "โครงบ้านถูกไฟไหม้ดำเป็นตอตะโก", ["horror", "ruins"], 1.35, "bldg", dict(col=(48, 44, 44), acc=(78, 66, 58), style="mansion")),
    _sc("sc_boarded_cabin", "กระท่อมกลางป่าตอกไม้ปิดหน้าต่าง", ["horror", "forest"], 1.35, "bldg", dict(col=(96, 72, 54), acc=(68, 50, 38), style="mansion")),
    _sc("sc_catacomb_arch", "ซุ้มอุโมงค์สุสานใต้ดิน", ["horror", "dungeon"], 1.45, "bldg", dict(col=(88, 84, 80), acc=(196, 186, 166), style="arch")),
    _sc("sc_skull_altar", "แท่นบูชาหัวกะโหลกกลางป่า", ["horror", "occult"], 1.0, "dyn", dict(col=(78, 74, 82), acc=(214, 54, 58), style="altar", glow_c=(214, 54, 58))),
    _sc("sc_cursed_monolith", "แท่งหินอาคมเรืองแสงเขียว", ["horror", "occult"], .95, "dyn", dict(col=(52, 56, 62), acc=(112, 236, 146), style="altar", glow_c=(112, 236, 146))),
    _sc("sc_broken_lighthouse", "ประภาคารร้างมืดมิด", ["horror", "sea", "ruins"], .8, "bldg", dict(col=(96, 98, 102), acc=(64, 56, 54), style="tower")),
    _sc("sc_prison_tower", "หอคอยผู้คุมเรือนจำเก่า", ["horror", "prison"], .85, "bldg", dict(col=(92, 96, 100), acc=(52, 54, 60), style="tower", glow_c=(246, 224, 146))),
    _sc("sc_creepy_circus", "เต็นท์ละครสัตว์ร้างสยอง", ["horror", "circus"], 1.4, "bldg", dict(col=(136, 48, 52), acc=(196, 186, 156), style="dome")),
    _sc("sc_blood_fountain", "น้ำพุหินเก่าในคฤหาสน์ร้าง", ["horror", "gothic"], 1.2, "dyn", dict(col=(92, 94, 98), acc=(168, 42, 48), style="fountain")),
    _sc("sc_gothic_castle", "ปราสาทแวมไพร์ยอดแหลม", ["horror", "vampire", "gothic"], 1.4, "bldg", dict(col=(62, 60, 72), acc=(112, 34, 42), style="castle")),
    _sc("sc_ruined_abbey", "โบสถ์ร้างกลางหมอก", ["horror", "gothic", "ruins"], 1.4, "bldg", dict(col=(104, 102, 106), acc=(68, 66, 72), style="castle")),
    _sc("sc_dark_torii", "เสาโทริอิผุพังกลางป่ามืด", ["horror", "japan"], 1.3, "bldg", dict(col=(118, 46, 46), acc=(52, 54, 58), style="torii")),
    _sc("sc_haunted_pagoda", "เจดีย์ร้างกลางคืนหมอกลง", ["horror", "asia", "ruins"], .95, "bldg", dict(col=(78, 76, 84), acc=(118, 114, 106), style="pagoda")),
    _sc("sc_rusty_factory", "โรงงานร้างปล่องควันผุ", ["horror", "city", "ruins"], .9, "bldg", dict(col=(112, 74, 62), acc=(68, 62, 60), style="skyscraper")),
    _sc("sc_abandoned_hotel", "โรงแรมร้างไฟติดห้องเดียว", ["horror", "city", "mystery"], .9, "bldg", dict(col=(86, 84, 92), acc=(54, 52, 60), style="skyscraper", glow_c=(236, 78, 72))),
    _sc("sc_old_mortuary", "อาคารเก็บศพโรงพยาบาลเก่า", ["horror", "medical"], 1.4, "bldg", dict(col=(112, 118, 116), acc=(68, 74, 72), style="shopfront")),
    _sc("sc_crime_motel", "โมเต็ลริมทางป้ายไฟกะพริบ", ["horror", "mystery", "road"], 1.4, "bldg", dict(col=(128, 116, 104), acc=(186, 52, 58), style="shopfront", glow_c=(236, 78, 92))),
    _sc("sc_noir_diner", "ร้านอาหารกลางคืนยุค 50", ["mystery", "retro", "noir"], 1.4, "bldg", dict(col=(96, 108, 118), acc=(214, 72, 62), style="shopfront", glow_c=(246, 206, 112))),
    _sc("sc_pawn_shop_dark", "โรงรับจำนำเก่าในตรอกมืด", ["mystery", "city"], 1.4, "bldg", dict(col=(104, 88, 74), acc=(186, 152, 68), style="shopfront")),
    _sc("sc_antique_facade", "หน้าร้านขายของเก่าต้องสาป", ["horror", "mystery", "shop"], 1.4, "bldg", dict(col=(84, 62, 54), acc=(156, 128, 76), style="shopfront")),
    _sc("sc_broken_windmill", "กังหันลมร้างใบพัดหัก", ["horror", "village", "ruins"], 1.1, "dyn", dict(col=(92, 86, 78), acc=(64, 54, 48), style="windmill")),
    _sc("sc_swamp_shack", "กระท่อมแม่มดกลางบึงมืด", ["horror", "forest", "occult"], 1.35, "bldg", dict(col=(74, 62, 52), acc=(68, 86, 56), style="mansion")),
    _sc("sc_bunker_entrance", "ประตูหลุมหลบภัยใต้ดินสนิมเขรอะ", ["horror", "postapoc"], 1.35, "bldg", dict(col=(96, 102, 96), acc=(148, 82, 52), style="dome")),
    _sc("sc_quarantine_gate", "ด่านกักกันเขตกักโรค", ["horror", "postapoc"], 1.3, "bldg", dict(col=(82, 86, 78), acc=(224, 186, 48), style="gate")),
    _sc("sc_foggy_bridge", "สะพานหินเก่ากลางหมอก", ["horror", "village"], 1.5, "bldg", dict(col=(108, 112, 116), acc=(74, 82, 74), style="arch")),
    _sc("sc_cursed_portal", "ประตูมิติต้องคำสาปสีแดง", ["horror", "occult"], 1.0, "dyn", dict(col=(52, 46, 56), acc=(214, 48, 56), style="portal", glow_c=(224, 52, 62))),
    _sc("sc_ghost_tree_banyan", "ต้นไทรใหญ่ผูกผ้าเจ็ดสีกลางคืน", ["horror", "thai", "forest"], 1.15, "dyn", dict(col=(62, 54, 48), acc=(46, 74, 52), style="tree_magic", glow_c=(134, 246, 158))),
    _sc("sc_takhian_tree", "ต้นตะเคียนยักษ์เรืองแสงทอง", ["horror", "thai", "forest"], 1.15, "dyn", dict(col=(78, 58, 44), acc=(58, 88, 52), style="tree_magic", glow_c=(246, 212, 112))),
    _sc("sc_dead_pine_cluster", "ดงสนตายซากกลางหิมะ", ["horror", "forest", "ice"], 1.1, "dyn", dict(col=(68, 72, 78), acc=(186, 198, 208), style="dead_tree")),
    _sc("sc_blood_moon_pillar", "เสาหินพิธีกรรมคืนจันทร์สีเลือด", ["horror", "occult"], .9, "dyn", dict(col=(68, 64, 72), acc=(206, 48, 52), style="altar", glow_c=(236, 62, 62))),
    _sc("sc_gallows_frame", "โครงไม้แขวนโบราณร้าง", ["horror", "historical"], 1.15, "dyn", dict(col=(88, 64, 48), acc=(142, 128, 98), style="crane")),
    _sc("sc_broken_statue_ped", "แท่นรูปปั้นหินแตกร้าว", ["horror", "ruins"], .9, "dyn", dict(col=(118, 120, 124), acc=(78, 82, 86), style="altar")),
    _sc("sc_cursed_clocktower", "หอนาฬิกาตายเที่ยงคืน", ["horror", "gothic"], .8, "bldg", dict(col=(64, 62, 72), acc=(186, 168, 112), style="tower", glow_c=(196, 232, 206))),
    _sc("sc_crypt_entrance", "ทางลงห้องเก็บโลงใต้ดิน", ["horror", "cemetery"], 1.35, "bldg", dict(col=(96, 98, 102), acc=(58, 60, 66), style="greek")),
    _sc("sc_witch_hut_legs", "กระท่อมแม่มดในตำนาน", ["horror", "fantasy"], 1.0, "dyn", dict(col=(104, 76, 52), acc=(78, 56, 42), style="spirit_house")),
    _sc("sc_dark_well_portal", "บ่อน้ำมืดมีแสงวิญญาณพุ่งขึ้น", ["horror", "ghost"], 1.0, "dyn", dict(col=(78, 82, 86), acc=(118, 246, 178), style="portal", glow_c=(118, 246, 178))),
    _sc("sc_abandoned_gas_st", "ปั๊มน้ำมันร้างกลางทางเปลี่ยว", ["horror", "road"], 1.5, "bldg", dict(col=(118, 96, 86), acc=(148, 62, 52), style="arch")),
    _sc("sc_rusty_train_bridge", "สะพานรถไฟเหล็กขึ้นสนิม", ["horror", "ruins"], 1.5, "bldg", dict(col=(112, 76, 58), acc=(68, 56, 50), style="arch")),
    _sc("sc_derelict_cinema", "โรงหนังร้างป้ายพัง", ["horror", "city", "ruins"], 1.4, "bldg", dict(col=(88, 72, 76), acc=(134, 118, 88), style="shopfront")),
    _sc("sc_cursed_thai_house", "เรือนไทยร้างมืดทะมึน", ["horror", "thai"], 1.4, "bldg", dict(col=(72, 54, 44), acc=(52, 42, 36), style="thai_temple")),
    _sc("sc_ruined_chedi", "เจดีย์เก่าปรักหักพัง", ["horror", "thai", "ruins"], .95, "bldg", dict(col=(136, 98, 78), acc=(88, 98, 72), style="prang")),
    _sc("sc_shadow_obelisk", "เสาโอเบลิสก์แห่งเงามืด", ["horror", "occult"], .9, "dyn", dict(col=(36, 34, 44), acc=(156, 62, 214), style="crystal", glow_c=(178, 78, 236))),
    _sc("sc_mine_entrance", "ปากอุโมงค์เหมืองร้างค้ำไม้", ["horror", "mystery"], 1.4, "bldg", dict(col=(96, 82, 68), acc=(64, 52, 42), style="arch")),
    _sc("sc_fog_pier_ruin", "ซุ้มท่าเรือร้างกลางหมอก", ["horror", "sea"], 1.25, "bldg", dict(col=(88, 76, 64), acc=(58, 64, 68), style="gate")),
    _sc("sc_black_forest_arch", "ซุ้มกิ่งไม้ดำทางเข้าป่าต้องห้าม", ["horror", "forest"], 1.25, "bldg", dict(col=(46, 42, 44), acc=(68, 56, 58), style="gate")),
    _sc("sc_asylum_ward_wall", "ผนังห้องขังบุนวมเก่า", ["horror", "asylum"], 1.4, "bldg", dict(col=(178, 174, 158), acc=(124, 118, 104), style="shopfront")),
    _sc("sc_detective_apt", "ตึกอพาร์ตเมนต์นัวร์บันไดหนีไฟ", ["mystery", "noir", "city"], .9, "bldg", dict(col=(118, 78, 66), acc=(52, 54, 60), style="skyscraper", glow_c=(236, 198, 112))),
    _sc("sc_police_hq_old", "อาคารสถานีตำรวจเก่า", ["mystery", "police"], 1.4, "bldg", dict(col=(142, 134, 122), acc=(52, 72, 118), style="mansion")),
    _sc("sc_prison_block", "เรือนจำกำแพงสูงลวดหนาม", ["mystery", "prison"], 1.4, "bldg", dict(col=(118, 122, 126), acc=(68, 72, 78), style="castle")),
    _sc("sc_clock_gears_giant", "เฟืองนาฬิกายักษ์ในหอคอย", ["horror", "mystery", "steampunk"], 1.1, "dyn", dict(col=(168, 134, 68), acc=(96, 76, 48), style="ferris")),
    _sc("sc_sunken_submarine", "ซากเรือดำน้ำเก่าเกยตื้น", ["horror", "sea", "mystery"], 1.45, "dyn", dict(col=(72, 82, 86), acc=(128, 74, 54), style="ship")),
    _sc("sc_bone_rib_arch", "ซุ้มซี่โครงยักษ์กลางทะเลทราย", ["horror", "fantasy"], 1.45, "bldg", dict(col=(224, 218, 198), acc=(178, 168, 146), style="arch")),
    _sc("sc_spider_nest_tree", "ต้นไม้ปกคลุมใยแมงมุมยักษ์", ["horror", "forest"], 1.1, "dyn", dict(col=(62, 56, 54), acc=(218, 222, 226), style="dead_tree")),
    _sc("sc_cursed_dollhouse", "บ้านตุ๊กตาโบราณขนาดยักษ์", ["horror", "mystery"], 1.35, "bldg", dict(col=(186, 142, 152), acc=(92, 52, 66), style="mansion", glow_c=(246, 214, 134))),
    _sc("sc_fog_monolith", "แท่งหินปริศนากลางหมอก", ["horror", "mystery"], .9, "dyn", dict(col=(84, 88, 94), acc=(168, 198, 214), style="altar")),
    _sc("sc_ghost_carousel", "ม้าหมุนสวนสนุกร้าง", ["horror", "ruins"], 1.4, "bldg", dict(col=(156, 124, 128), acc=(186, 168, 112), style="dome")),
    _sc("sc_haunted_well_thai", "บ่อน้ำบาดาลร้างหลังบ้าน", ["horror", "thai", "village"], 1.0, "dyn", dict(col=(118, 120, 116), acc=(72, 84, 68), style="altar")),
    _sc("sc_cursed_mirror_gate", "ซุ้มกระจกมิติสยองขวัญ", ["horror", "mystery"], 1.0, "dyn", dict(col=(112, 86, 58), acc=(142, 186, 204), style="portal", glow_c=(178, 224, 244))),
    _sc("sc_abandoned_church", "โบสถ์ไม้ร้างหอคอยเอียง", ["horror", "village"], 1.35, "bldg", dict(col=(156, 148, 134), acc=(88, 72, 62), style="mansion")),
    _sc("sc_nightmare_spire", "หอคอยฝันร้ายสีดำม่วง", ["horror", "fantasy"], .8, "bldg", dict(col=(42, 34, 52), acc=(168, 52, 186), style="tower", glow_c=(196, 72, 224))),

    # ==================== 3. HISTORICAL & PERIOD ARCHITECTURE (75) ====================
    _sc("sc_ayutthaya_prang", "พระปรางค์วัดชัยวัฒนารามอยุธยา", ["period", "thai", "temple"], .95, "bldg", dict(col=(168, 108, 78), acc=(134, 82, 58), style="prang")),
    _sc("sc_sukhothai_stupa", "เจดีย์ทรงพุ่มข้าวบิณฑ์สุโขทัย", ["period", "thai", "temple"], .95, "bldg", dict(col=(196, 168, 128), acc=GOLD, style="prang")),
    _sc("sc_lanna_viharn", "วิหารไม้ล้านนาช่อฟ้าทอง", ["period", "thai", "lanna"], 1.4, "bldg", dict(col=(136, 76, 48), acc=GOLD, style="thai_temple")),
    _sc("sc_grand_palace_hall", "พระที่นั่งไทยหลังคาสีส้มเขียว", ["period", "thai", "royal"], 1.4, "bldg", dict(col=(214, 96, 48), acc=(52, 134, 86), style="thai_temple")),
    _sc("sc_thai_city_gate", "กำแพงเมืองและประตูชัยอยุธยา", ["period", "thai", "war"], 1.4, "bldg", dict(col=(232, 224, 206), acc=(178, 62, 52), style="castle")),
    _sc("sc_royal_barge", "เรือพระที่นั่งสุพรรณหงส์", ["period", "thai", "royal"], 1.45, "dyn", dict(col=GOLD, acc=(186, 48, 48), style="ship")),
    _sc("sc_thai_junk_ship", "เรือสำเภาค้าขายอยุธยา", ["period", "thai", "china"], 1.4, "dyn", dict(col=WOOD, acc=(218, 198, 152), style="ship")),
    _sc("sc_japan_torii_red", "เสาโทริอิศาลเจ้าสีแดงสด", ["period", "japan", "temple"], 1.3, "bldg", dict(col=(206, 52, 46), acc=DARK, style="torii")),
    _sc("sc_japan_pagoda_5", "เจดีย์ห้าชั้นญี่ปุ่น", ["period", "japan", "temple"], .95, "bldg", dict(col=(62, 66, 76), acc=(196, 62, 54), style="pagoda")),
    _sc("sc_samurai_castle", "ปราสาทซามูไรฮิเมจิสีขาว", ["period", "japan", "castle"], 1.0, "bldg", dict(col=(68, 76, 86), acc=CREAM, style="pagoda")),
    _sc("sc_edo_inn", "โรงเตี๊ยมไม้ยุคเอโดะ", ["period", "japan", "town"], 1.4, "bldg", dict(col=(128, 92, 62), acc=(56, 74, 112), style="shopfront", glow_c=(246, 206, 126))),
    _sc("sc_china_paifang", "ซุ้มประตูจีนไป๋ฟางแดงทอง", ["period", "china"], 1.35, "bldg", dict(col=(196, 48, 48), acc=GOLD, style="torii")),
    _sc("sc_china_pavilion", "ศาลาเก๋งจีนหลังคาโค้ง", ["period", "china", "royal"], 1.0, "bldg", dict(col=(214, 168, 56), acc=(186, 48, 48), style="pagoda")),
    _sc("sc_great_wall_tower", "ป้อมกำแพงเมืองจีน", ["period", "china", "war"], 1.4, "bldg", dict(col=(168, 162, 148), acc=(118, 112, 102), style="castle")),
    _sc("sc_medieval_castle", "ปราสาทหินยุคกลางหอคอยคู่", ["period", "medieval", "royal"], 1.4, "bldg", dict(col=(156, 158, 162), acc=(58, 92, 158), style="castle")),
    _sc("sc_fortress_red", "ป้อมปราการอัศวินหลังคาแดง", ["period", "medieval", "war"], 1.4, "bldg", dict(col=(148, 142, 134), acc=(176, 52, 48), style="castle")),
    _sc("sc_dutch_windmill", "กังหันลมไม้ยุโรปหมุนได้", ["period", "europe", "village"], 1.1, "dyn", dict(col=(156, 112, 74), acc=(196, 62, 52), style="windmill")),
    _sc("sc_stone_windmill", "โรงสีลมหินชนบท", ["period", "medieval", "village"], 1.1, "dyn", dict(col=(168, 164, 154), acc=(96, 118, 134), style="windmill")),
    _sc("sc_medieval_tavern", "โรงเตี๊ยมไม้ยุคกลาง", ["period", "medieval", "town"], 1.4, "bldg", dict(col=(224, 212, 186), acc=(118, 76, 48), style="mansion", glow_c=(255, 206, 112))),
    _sc("sc_blacksmith_smithy", "โรงตีเหล็กช่างดาบ", ["period", "medieval", "craft"], 1.4, "bldg", dict(col=(136, 128, 118), acc=(236, 112, 42), style="shopfront", glow_c=(246, 136, 48))),
    _sc("sc_viking_longhouse", "บ้านยาวไม้ไวกิ้ง", ["period", "viking"], 1.4, "bldg", dict(col=(124, 86, 54), acc=(78, 96, 68), style="mansion")),
    _sc("sc_viking_longship", "เรือรบหัวมังกรไวกิ้ง", ["period", "viking", "sea"], 1.4, "dyn", dict(col=(128, 84, 52), acc=(196, 52, 48), style="ship")),
    _sc("sc_greek_parthenon", "วิหารพาร์เธนอนหินอ่อนกรีก", ["period", "greek", "ancient"], 1.45, "bldg", dict(col=(236, 232, 222), acc=(206, 198, 182), style="greek")),
    _sc("sc_roman_colosseum", "โคลอสเซียมสนามประลองโรมัน", ["period", "roman", "ancient"], 1.45, "bldg", dict(col=(214, 194, 158), acc=(168, 146, 112), style="castle")),
    _sc("sc_roman_aqueduct", "สะพานส่งน้ำหินโรมัน", ["period", "roman", "ancient"], 1.5, "bldg", dict(col=(208, 192, 162), acc=(158, 142, 116), style="arch")),
    _sc("sc_egypt_pyramid", "มหาพีระมิดกีซาอียิปต์", ["period", "egypt", "desert"], 1.45, "bldg", dict(col=(218, 186, 128), acc=GOLD, style="pyramid")),
    _sc("sc_mayan_pyramid", "พีระมิดขั้นบันไดมายา", ["period", "ancient", "forest"], 1.45, "bldg", dict(col=(148, 144, 128), acc=(88, 128, 72), style="pyramid")),
    _sc("sc_egypt_obelisk", "เสาโอเบลิสก์จารึกฟาโรห์", ["period", "egypt", "ancient"], .8, "bldg", dict(col=(206, 178, 132), acc=GOLD, style="tower")),
    _sc("sc_stonehenge", "สโตนเฮนจ์แท่งหินโบราณ", ["period", "ancient", "mystery"], 1.5, "bldg", dict(col=(136, 138, 134), acc=(96, 102, 92), style="arch")),
    _sc("sc_pirate_galleon", "เรือใบโจรสลัดสามเสากระโดง", ["period", "pirate", "sea"], 1.45, "dyn", dict(col=(118, 76, 48), acc=(48, 46, 52), style="ship")),
    _sc("sc_navy_frigate", "เรือรบราชนาวีใบขาว", ["period", "pirate", "sea"], 1.45, "dyn", dict(col=(136, 94, 58), acc=CREAM, style="ship")),
    _sc("sc_western_saloon", "ซาลูนคาวบอยตะวันตก", ["period", "western", "town"], 1.4, "bldg", dict(col=(176, 128, 82), acc=(118, 72, 46), style="shopfront")),
    _sc("sc_sheriff_office", "สำนักงานนายอำเภอตะวันตก", ["period", "western", "town"], 1.4, "bldg", dict(col=(162, 132, 96), acc=GOLD, style="shopfront")),
    _sc("sc_western_watertower", "หอถังน้ำไม้เมืองคาวบอย", ["period", "western"], .9, "dyn", dict(col=(146, 104, 68), acc=(96, 68, 46), style="spirit_house")),
    _sc("sc_victorian_clock", "หอนาฬิกาบิ๊กเบนวิกตอเรีย", ["period", "victorian", "europe"], .8, "bldg", dict(col=(196, 174, 134), acc=GOLD, style="tower", glow_c=(255, 232, 146))),
    _sc("sc_victorian_station", "สถานีรถไฟไอน้ำหลังคาโค้ง", ["period", "victorian", "retro"], 1.45, "bldg", dict(col=(168, 92, 74), acc=(156, 186, 198), style="dome")),
    _sc("sc_steampunk_tower", "หอคอยไอน้ำสตีมพังก์", ["period", "steampunk"], .85, "bldg", dict(col=(142, 96, 58), acc=GOLD, style="tower", glow_c=(248, 196, 82))),
    _sc("sc_steampunk_mill", "โรงงานเฟืองจักรกลไอน้ำ", ["period", "steampunk"], 1.1, "dyn", dict(col=(136, 92, 56), acc=GOLD, style="windmill")),
    _sc("sc_arabian_palace", "พระราชวังอาหรับโดมทอง", ["period", "desert", "royal"], 1.45, "bldg", dict(col=(236, 218, 182), acc=GOLD, style="dome")),
    _sc("sc_taj_dome", "อาคารหินอ่อนโดมขาวอินเดีย", ["period", "royal", "asia"], 1.45, "bldg", dict(col=(244, 240, 234), acc=GOLD, style="dome")),
    _sc("sc_desert_tent", "กระโจมผ้าคาราวานทะเลทราย", ["period", "desert"], 1.4, "bldg", dict(col=(196, 68, 58), acc=(236, 214, 162), style="pyramid")),
    _sc("sc_watchtower_wood", "หอคอยไม้เฝ้าระวังข้าศึก", ["period", "thai", "war"], .85, "bldg", dict(col=WOOD, acc=(168, 134, 86), style="tower")),
    _sc("sc_stone_watchtower", "หอคอยหินสังเกตการณ์", ["period", "medieval", "war"], .85, "bldg", dict(col=STONE, acc=(176, 52, 48), style="tower")),
    _sc("sc_covered_bridge", "สะพานไม้มีหลังคายุคเก่า", ["period", "village"], 1.45, "bldg", dict(col=(156, 68, 56), acc=WOOD, style="mansion")),
    _sc("sc_stone_well_pub", "บ่อน้ำหินกลางหมู่บ้านยุคกลาง", ["period", "medieval", "village"], .95, "dyn", dict(col=STONE, acc=WOOD, style="spirit_house")),
    _sc("sc_royal_fountain", "น้ำพุสวนพระราชวังยุโรป", ["period", "royal", "europe"], 1.2, "dyn", dict(col=(234, 230, 222), acc=(134, 204, 236), style="fountain")),
    _sc("sc_bamboo_teahouse", "เรือนน้ำชาไม้ไผ่ริมสระ", ["period", "china", "japan"], 1.4, "bldg", dict(col=(186, 162, 108), acc=(78, 128, 72), style="thai_temple")),
    _sc("sc_korean_hanok", "เรือนฮันอกเกาหลีโบราณ", ["period", "korea"], 1.4, "bldg", dict(col=(84, 92, 102), acc=(186, 146, 104), style="thai_temple")),
    _sc("sc_khmer_sanctuary", "ปราสาทหินขอมโบราณ", ["period", "thai", "ancient"], .95, "bldg", dict(col=(138, 124, 108), acc=(96, 114, 82), style="prang")),
    _sc("sc_thai_floating_shop", "เรือนแพค้าขายตลาดน้ำโบราณ", ["period", "thai", "river"], 1.4, "bldg", dict(col=(148, 102, 64), acc=(196, 152, 86), style="shopfront")),
    _sc("sc_wooden_dock_arch", "ซุ้มท่าเรือค้าขายโบราณ", ["period", "pirate", "sea"], 1.25, "bldg", dict(col=WOOD, acc=GOLD, style="gate")),
    _sc("sc_roman_arch", "ประตูชัยโรมันหินอ่อน", ["period", "roman"], 1.45, "bldg", dict(col=(224, 214, 196), acc=(186, 168, 138), style="arch")),
    _sc("sc_medieval_market", "ซุ้มแผงผ้าตลาดยุคกลาง", ["period", "medieval", "market"], 1.4, "bldg", dict(col=(224, 212, 186), acc=(52, 108, 176), style="shopfront")),
    _sc("sc_old_apothecary", "ร้านปรุงยาสมุนไพรโบราณ", ["period", "medieval", "shop"], 1.4, "bldg", dict(col=(128, 104, 82), acc=(72, 134, 86), style="shopfront")),
    _sc("sc_sakura_tree_old", "ต้นซากุระบานสะพรั่ง", ["period", "japan", "nature"], 1.15, "dyn", dict(col=(96, 68, 52), acc=(244, 178, 198), style="tree_magic")),
    _sc("sc_maple_tree_red", "ต้นเมเปิลใบแดงฤดูใบไม้ร่วง", ["period", "japan", "nature"], 1.15, "dyn", dict(col=(92, 64, 48), acc=(218, 72, 48), style="tree_magic")),
    _sc("sc_ginkgo_tree_gold", "ต้นแปะก๊วยสีทองอร่าม", ["period", "asia", "nature"], 1.15, "dyn", dict(col=(104, 78, 54), acc=(242, 202, 58), style="tree_magic")),
    _sc("sc_banyan_sacred", "ต้นโพธิ์ทองวัดโบราณ", ["period", "thai", "temple"], 1.15, "dyn", dict(col=(112, 82, 56), acc=(88, 152, 74), style="tree_magic")),
    _sc("sc_stone_lantern_jp", "โคมหินโทโรศาลเจ้าญี่ปุ่น", ["period", "japan"], .9, "dyn", dict(col=(152, 154, 150), acc=(248, 212, 112), style="spirit_house")),
    _sc("sc_bell_tower_cn", "หอกลองและหอระฆังจีน", ["period", "china"], 1.0, "bldg", dict(col=(176, 52, 48), acc=GOLD, style="pagoda")),
    _sc("sc_thai_sala_gold", "ศาลาการเปรียญหลังคาทอง", ["period", "thai", "temple"], 1.4, "bldg", dict(col=(196, 56, 48), acc=GOLD, style="thai_temple")),
    _sc("sc_cathedral_gothic", "มหาวิหารโกธิกหน้าต่างกุหลาบ", ["period", "europe"], 1.4, "bldg", dict(col=(178, 174, 166), acc=(92, 118, 168), style="castle")),
    _sc("sc_renaissance_villa", "คฤหาสน์ยุคเรอเนซองส์", ["period", "europe", "noble"], 1.4, "bldg", dict(col=(232, 214, 182), acc=(186, 92, 62), style="mansion")),
    _sc("sc_old_observatory", "หอดูดาวทองเหลืองโบราณ", ["period", "science"], 1.4, "bldg", dict(col=(196, 178, 146), acc=GOLD, style="dome")),
    _sc("sc_library_alexandria", "หอสมุดโบราณเสาหิน", ["period", "ancient", "scholar"], 1.45, "bldg", dict(col=(228, 214, 186), acc=(176, 128, 72), style="greek")),
    _sc("sc_shipyard_crane", "ปั้นจั่นไม้ต่อเรือโบราณ", ["period", "sea", "craft"], 1.15, "dyn", dict(col=WOOD, acc=(168, 142, 98), style="crane")),
    _sc("sc_trebuchet_frame", "เครื่องยิงหินเทรบูเชต์", ["period", "medieval", "war"], 1.2, "dyn", dict(col=WOOD, acc=STONE, style="crane")),
    _sc("sc_mayan_altar", "แท่นบูชาสุริยะมายา", ["period", "ancient"], 1.0, "dyn", dict(col=(156, 148, 126), acc=GOLD, style="altar")),
    _sc("sc_viking_runestone", "ศิลาจารึกรูนไวกิ้ง", ["period", "viking"], .9, "dyn", dict(col=(128, 134, 142), acc=(72, 156, 206), style="altar")),
    _sc("sc_thai_boundary_sema", "ใบเสมาหินแกะสลักวัดเก่า", ["period", "thai", "temple"], .9, "dyn", dict(col=(196, 188, 168), acc=GOLD, style="altar")),
    _sc("sc_silk_bazaar_gate", "ซุ้มประตูตลาดเส้นทางสายไหม", ["period", "desert", "market"], 1.25, "bldg", dict(col=(214, 182, 134), acc=(52, 142, 152), style="gate")),
    _sc("sc_retro_train_depot", "โรงจอดหัวรถจักรไอน้ำ", ["period", "retro", "transport"], 1.4, "bldg", dict(col=(156, 76, 62), acc=(72, 76, 82), style="mansion")),
    _sc("sc_old_watermill", "กังหันน้ำไม้โรงสีข้าว", ["period", "village"], 1.1, "dyn", dict(col=WOOD, acc=(118, 186, 214), style="ferris")),
    _sc("sc_palace_garden_gate", "ประตูสวนหลวงเหล็กดัดทอง", ["period", "royal"], 1.25, "bldg", dict(col=CREAM, acc=GOLD, style="gate")),
    _sc("sc_thai_rice_barn", "ยุ้งฉางข้าวไม้สักโบราณ", ["period", "thai", "village"], 1.35, "bldg", dict(col=(136, 94, 58), acc=(186, 148, 92), style="mansion")),

    # ==================== 4. SCI-FI & FANTASY STRUCTURES (75) ====================
    _sc("sc_cyber_skyscraper", "ตึกระฟ้าไซเบอร์พังก์นีออนฟ้าชมพู", ["scifi", "cyberpunk", "city"], .9, "bldg", dict(col=(36, 42, 62), acc=(244, 78, 186), style="skyscraper", glow_c=(72, 232, 252))),
    _sc("sc_cyber_tower_gold", "หอคอยองค์กรไซเบอร์สีดำทอง", ["scifi", "cyberpunk"], .9, "bldg", dict(col=(32, 34, 42), acc=(244, 198, 62), style="skyscraper", glow_c=(248, 206, 72))),
    _sc("sc_cyber_noodle_bar", "ร้านบะหมี่นีออนไซเบอร์พังก์", ["scifi", "cyberpunk", "food"], 1.4, "bldg", dict(col=(44, 46, 62), acc=(244, 78, 142), style="shopfront", glow_c=(72, 236, 248))),
    _sc("sc_cyber_clinic", "คลินิกดัดแปลงไซเบอร์แวร์", ["scifi", "cyberpunk", "medical"], 1.4, "bldg", dict(col=(48, 56, 72), acc=(72, 236, 186), style="shopfront", glow_c=(72, 236, 186))),
    _sc("sc_rocket_launchpad", "จรวดอวกาศพร้อมปล่อยบนฐาน", ["scifi", "space"], 1.0, "dyn", dict(col=(236, 240, 246), acc=(224, 72, 52), style="rocket", glow_c=(255, 186, 62))),
    _sc("sc_starship_sleek", "ยานอวกาศสีเงินบนลานจอด", ["scifi", "space"], 1.0, "dyn", dict(col=(178, 188, 202), acc=(62, 138, 224), style="rocket", glow_c=(92, 224, 255))),
    _sc("sc_colony_dome", "โดมอาณานิคมดาวอังคาร", ["scifi", "space"], 1.45, "bldg", dict(col=(142, 204, 226), acc=(224, 228, 234), style="dome", glow_c=(92, 236, 214))),
    _sc("sc_bio_dome_forest", "โดมชีวภาพป่าไม้ในอวกาศ", ["scifi", "space", "nature"], 1.45, "bldg", dict(col=(92, 178, 134), acc=(214, 228, 238), style="dome", glow_c=(134, 246, 152))),
    _sc("sc_warp_gate_blue", "ประตูวาร์ปอวกาศวงแหวนฟ้า", ["scifi", "space", "portal"], 1.05, "dyn", dict(col=(78, 88, 108), acc=(72, 224, 252), style="portal", glow_c=(72, 224, 252))),
    _sc("sc_warp_gate_violet", "ประตูมิติควอนตัมสีม่วง", ["scifi", "space", "portal"], 1.05, "dyn", dict(col=(62, 52, 86), acc=(186, 102, 252), style="portal", glow_c=(196, 112, 255))),
    _sc("sc_monorail_cyber", "รางรถไฟลอยฟ้าแม่เหล็กอนาคต", ["scifi", "cyberpunk", "city"], 1.5, "bldg", dict(col=(68, 78, 96), acc=(72, 232, 248), style="arch")),
    _sc("sc_terraform_spire", "หอคอยปรับสภาพบรรยากาศดาว", ["scifi", "space"], .85, "bldg", dict(col=(118, 132, 148), acc=(72, 224, 248), style="tower", glow_c=(92, 236, 255))),
    _sc("sc_alien_monolith", "แท่งศิลาดำเอเลี่ยนเรืองแสง", ["scifi", "alien", "mystery"], .9, "dyn", dict(col=(34, 36, 44), acc=(96, 246, 206), style="altar", glow_c=(96, 246, 206))),
    _sc("sc_forcefield_pylon", "เสาสร้างสนามพลังป้องกันฐาน", ["scifi", "space", "defense"], .85, "bldg", dict(col=(74, 84, 98), acc=(92, 228, 252), style="tower", glow_c=(92, 236, 255))),
    _sc("sc_orbital_airlock", "ประตูแอร์ล็อกสถานีอวกาศ", ["scifi", "space"], 1.25, "bldg", dict(col=(156, 166, 178), acc=(236, 168, 52), style="gate")),
    _sc("sc_crashed_starship", "ซากยานอวกาศตกบนดาวร้าง", ["scifi", "postapoc", "space"], 1.4, "dyn", dict(col=(128, 134, 142), acc=(196, 92, 56), style="ship")),
    _sc("sc_space_elevator", "ฐานลิฟต์อวกาศเสียดฟ้า", ["scifi", "space"], .85, "bldg", dict(col=(168, 178, 192), acc=(72, 198, 246), style="skyscraper", glow_c=(92, 228, 255))),
    _sc("sc_holo_tower_pink", "หอส่งสัญญาณโฮโลแกรมชมพู", ["scifi", "cyberpunk"], .85, "bldg", dict(col=(52, 46, 72), acc=(244, 88, 196), style="tower", glow_c=(244, 88, 196))),
    _sc("sc_fusion_plant", "โรงไฟฟ้าฟิวชันทรงกลม", ["scifi", "tech"], 1.45, "bldg", dict(col=(84, 96, 112), acc=(246, 196, 68), style="dome", glow_c=(255, 212, 82))),
    _sc("sc_mech_hangar_crane", "เครนประกอบหุ่นยนต์ยักษ์", ["scifi", "mecha"], 1.2, "dyn", dict(col=(82, 92, 108), acc=(236, 178, 56), style="crane")),
    _sc("sc_alien_crystal_cyan", "กลุ่มผลึกเอเลี่ยนสีฟ้าเรืองแสง", ["scifi", "alien", "cave"], 1.0, "dyn", dict(col=(72, 206, 242), acc=(206, 248, 255), style="crystal", glow_c=(72, 224, 255))),
    _sc("sc_alien_crystal_pink", "กลุ่มผลึกเอเลี่ยนสีชมพูนีออน", ["scifi", "alien"], 1.0, "dyn", dict(col=(224, 78, 186), acc=(255, 196, 242), style="crystal", glow_c=(244, 92, 206))),
    _sc("sc_alien_mushroom_tree", "ต้นเห็ดยักษ์เรืองแสงต่างดาว", ["scifi", "alien", "forest"], 1.15, "dyn", dict(col=(118, 92, 152), acc=(92, 236, 214), style="tree_magic", glow_c=(92, 236, 214))),
    _sc("sc_cyber_fountain", "น้ำพุพลังงานพลาสมา", ["scifi", "cyberpunk"], 1.2, "dyn", dict(col=(62, 68, 82), acc=(72, 236, 252), style="fountain")),
    _sc("sc_cyber_gate_neon", "ซุ้มประตูย่านไซเบอร์พังก์", ["scifi", "cyberpunk"], 1.3, "bldg", dict(col=(46, 50, 68), acc=(244, 88, 196), style="torii")),
    _sc("sc_radar_tower", "หอเรดาร์ตรวจจับอวกาศ", ["scifi", "space"], 1.0, "dyn", dict(col=(178, 186, 196), acc=(72, 178, 236), style="turbine")),
    _sc("sc_solar_windmill", "กังหันพลังงานแสงอาทิตย์อนาคต", ["scifi", "tech"], 1.0, "dyn", dict(col=(62, 108, 176), acc=(92, 236, 248), style="turbine")),
    _sc("sc_hover_island_tech", "เกาะลอยฟ้าเทคโนโลยีอนาคต", ["scifi", "space"], 1.15, "dyn", dict(col=(96, 106, 122), acc=(72, 214, 246), style="floating_island", glow_c=(72, 228, 255))),
    _sc("sc_sci_fi_lab_wall", "ผนังห้องแล็บไฮเทค", ["scifi", "lab"], 1.4, "bldg", dict(col=(218, 226, 234), acc=(62, 168, 224), style="shopfront", glow_c=(118, 232, 255))),
    _sc("sc_alien_pyramid", "พีระมิดโลหะต่างดาว", ["scifi", "alien"], 1.45, "bldg", dict(col=(56, 62, 78), acc=(92, 246, 198), style="pyramid")),
    _sc("sc_crystal_cluster_gold", "ผลึกคริสตัลทองคำในถ้ำ", ["fantasy", "cave", "magic"], 1.0, "dyn", dict(col=(236, 192, 62), acc=(255, 244, 176), style="crystal", glow_c=(255, 218, 86))),
    _sc("sc_crystal_cluster_em", "ผลึกมรกตเวทมนตร์", ["fantasy", "cave", "magic"], 1.0, "dyn", dict(col=(62, 196, 118), acc=(178, 252, 206), style="crystal", glow_c=(92, 246, 152))),
    _sc("sc_crystal_cluster_ruby", "ผลึกทับทิมภูเขาไฟ", ["fantasy", "cave", "fire"], 1.0, "dyn", dict(col=(214, 48, 62), acc=(255, 178, 162), style="crystal", glow_c=(246, 78, 72))),
    _sc("sc_crystal_cluster_amy", "ผลึกอเมทิสต์เรืองแสงม่วง", ["fantasy", "cave", "magic"], 1.0, "dyn", dict(col=(156, 76, 218), acc=(228, 186, 255), style="crystal", glow_c=(186, 108, 255))),
    _sc("sc_floating_island_gr", "เกาะลอยฟ้าป่าเขียว", ["fantasy", "sky", "nature"], 1.15, "dyn", dict(col=(128, 108, 88), acc=(78, 162, 76), style="floating_island", glow_c=(142, 236, 214))),
    _sc("sc_floating_island_ice", "เกาะลอยฟ้าน้ำแข็ง", ["fantasy", "sky", "ice"], 1.15, "dyn", dict(col=(142, 192, 224), acc=(228, 244, 255), style="floating_island", glow_c=(168, 232, 255))),
    _sc("sc_floating_island_lava", "เกาะหินภูเขาไฟลอยเหนือลาวา", ["fantasy", "fire"], 1.15, "dyn", dict(col=(64, 52, 54), acc=(246, 112, 42), style="floating_island", glow_c=(246, 118, 42))),
    _sc("sc_wizard_spire", "หอคอยพ่อมดยอดแหลมสีคราม", ["fantasy", "magic"], .8, "bldg", dict(col=(186, 182, 196), acc=(68, 62, 148), style="tower", glow_c=(168, 134, 255))),
    _sc("sc_ice_palace_spire", "ปราสาทน้ำแข็งคริสตัล", ["fantasy", "ice", "royal"], 1.4, "bldg", dict(col=(156, 214, 242), acc=(224, 246, 255), style="castle")),
    _sc("sc_dark_lord_citadel", "ป้อมปราการจอมมารสีดำแดง", ["fantasy", "villain"], 1.4, "bldg", dict(col=(42, 38, 48), acc=(206, 46, 48), style="castle")),
    _sc("sc_fairy_castle", "ปราสาทเทพนิยายยอดสีชมพูทอง", ["fantasy", "royal", "cute"], 1.4, "bldg", dict(col=(244, 236, 242), acc=(236, 128, 178), style="castle")),
    _sc("sc_elven_treehouse", "บ้านต้นไม้เอลฟ์เรืองแสง", ["fantasy", "elf", "forest"], 1.15, "dyn", dict(col=(136, 98, 64), acc=(86, 172, 92), style="tree_magic", glow_c=(248, 228, 124))),
    _sc("sc_world_tree_trunk", "ต้นไม้โลกยักษ์เรืองแสงทอง", ["fantasy", "nature", "magic"], 1.2, "dyn", dict(col=(118, 86, 56), acc=(108, 186, 86), style="tree_magic", glow_c=(255, 236, 134))),
    _sc("sc_crystal_tree", "ต้นไม้ผลึกแก้วในแดนเวทมนตร์", ["fantasy", "magic"], 1.15, "dyn", dict(col=(128, 168, 198), acc=(168, 232, 252), style="tree_magic", glow_c=(168, 236, 255))),
    _sc("sc_autumn_magic_tree", "ต้นไม้เวทมนตร์ใบสีม่วงทอง", ["fantasy", "magic"], 1.15, "dyn", dict(col=(92, 68, 84), acc=(178, 96, 212), style="tree_magic", glow_c=(244, 186, 255))),
    _sc("sc_ancient_portal_gr", "ประตูหินเวทมนตร์สีมรกต", ["fantasy", "portal", "forest"], 1.05, "dyn", dict(col=(118, 124, 114), acc=(92, 236, 146), style="portal", glow_c=(92, 244, 152))),
    _sc("sc_fire_portal", "ประตูมิติเปลวเพลิง", ["fantasy", "portal", "fire"], 1.05, "dyn", dict(col=(68, 52, 48), acc=(246, 128, 42), style="portal", glow_c=(255, 162, 52))),
    _sc("sc_heaven_portal", "ประตูสวรรค์แสงสีทอง", ["fantasy", "portal", "angel"], 1.05, "dyn", dict(col=(238, 234, 222), acc=(248, 218, 96), style="portal", glow_c=(255, 236, 146))),
    _sc("sc_dwarven_gate", "ประตูเมืองคนแคระกลางภูเขา", ["fantasy", "dwarf"], 1.25, "bldg", dict(col=(118, 122, 128), acc=GOLD, style="gate")),
    _sc("sc_elven_arch", "ซุ้มประตูโค้งเอลฟ์สีขาวทอง", ["fantasy", "elf"], 1.25, "bldg", dict(col=(240, 238, 232), acc=(96, 196, 146), style="gate")),
    _sc("sc_magic_fountain", "น้ำพุแห่งความเยาว์วัยเรืองแสง", ["fantasy", "magic"], 1.2, "dyn", dict(col=(228, 224, 216), acc=(118, 246, 224), style="fountain")),
    _sc("sc_lava_fountain", "น้ำพุลาวาภูเขาไฟ", ["fantasy", "fire"], 1.2, "dyn", dict(col=(68, 62, 64), acc=(246, 112, 42), style="fountain")),
    _sc("sc_cloud_temple", "วิหารเมฆาบนสวรรค์", ["fantasy", "angel", "sky"], 1.45, "bldg", dict(col=(244, 246, 250), acc=GOLD, style="greek")),
    _sc("sc_underwater_temple", "วิหารแอตแลนติสใต้น้ำ", ["fantasy", "sea", "ancient"], 1.45, "bldg", dict(col=(96, 168, 178), acc=(142, 236, 224), style="greek")),
    _sc("sc_guild_hall_fan", "อาคารกิลด์นักผจญภัย", ["fantasy", "town"], 1.4, "bldg", dict(col=(228, 214, 184), acc=(168, 62, 52), style="mansion", glow_c=(255, 218, 126))),
    _sc("sc_potion_shop", "ร้านขายยาเวทมนตร์หลังคาม่วง", ["fantasy", "magic", "shop"], 1.4, "bldg", dict(col=(214, 204, 224), acc=(118, 62, 168), style="shopfront", glow_c=(178, 126, 248))),
    _sc("sc_magic_academy_hall", "หอคอยโรงเรียนเวทมนตร์", ["fantasy", "magic", "school"], 1.4, "bldg", dict(col=(178, 172, 162), acc=(62, 86, 152), style="castle")),
    _sc("sc_airship_fantasy", "เรือเหาะแฟนตาซีใบสีทอง", ["fantasy", "steampunk", "sky"], 1.45, "dyn", dict(col=(148, 98, 58), acc=(236, 198, 86), style="ship")),
    _sc("sc_dragon_shrine", "ศาลมังกรทองบนยอดเขา", ["fantasy", "dragon", "asia"], 1.35, "bldg", dict(col=(196, 52, 48), acc=GOLD, style="torii")),
    _sc("sc_rune_altar_blue", "แท่นบูชาอักขระเวทมนตร์สีฟ้า", ["fantasy", "magic"], 1.0, "dyn", dict(col=(128, 134, 146), acc=(92, 224, 252), style="altar", glow_c=(92, 224, 252))),
    _sc("sc_sun_altar_gold", "แท่นบูชาสุริยะสีทอง", ["fantasy", "magic", "desert"], 1.0, "dyn", dict(col=(214, 186, 128), acc=(248, 212, 72), style="altar", glow_c=(255, 224, 96))),
    _sc("sc_fairy_mushroom_hut", "บ้านเห็ดยักษ์ของภูตน้อย", ["fantasy", "fairy", "cute"], 1.4, "bldg", dict(col=(218, 68, 64), acc=CREAM, style="dome")),
    _sc("sc_hobbit_hill_door", "บ้านเนินเขาประตูกลม", ["fantasy", "village", "cute"], 1.4, "bldg", dict(col=(92, 156, 78), acc=(214, 172, 62), style="dome")),
    _sc("sc_rainbow_bridge", "สะพานสายรุ้งสู่แดนเทพ", ["fantasy", "sky", "magic"], 1.5, "bldg", dict(col=(118, 206, 246), acc=(246, 196, 78), style="arch")),
    _sc("sc_obsidian_bridge", "สะพานออบซิเดียนข้ามบ่อลาวา", ["fantasy", "fire"], 1.5, "bldg", dict(col=(46, 42, 52), acc=(246, 112, 42), style="arch")),
    _sc("sc_magic_windmill", "กังหันเวทมนตร์พลังลม", ["fantasy", "magic"], 1.1, "dyn", dict(col=(224, 218, 232), acc=(118, 186, 242), style="windmill")),
    _sc("sc_star_observatory", "หอคอยดูดาวจอมเวท", ["fantasy", "magic", "space"], 1.4, "bldg", dict(col=(62, 72, 124), acc=GOLD, style="dome", glow_c=(246, 224, 126))),
    _sc("sc_himmapan_pavilion", "ศาลาหิมพานต์ยอดแหลมทอง", ["fantasy", "thai"], 1.4, "bldg", dict(col=(156, 56, 128), acc=GOLD, style="thai_temple")),
    _sc("sc_himmapan_tree", "ต้นนารีผลเรืองแสงในป่าหิมพานต์", ["fantasy", "thai", "magic"], 1.15, "dyn", dict(col=(128, 92, 62), acc=(112, 186, 118), style="tree_magic", glow_c=(246, 206, 142))),
    _sc("sc_crystal_spire_t", "หอคอยคริสตัลสูงเสียดฟ้า", ["fantasy", "magic"], .85, "bldg", dict(col=(128, 198, 236), acc=(224, 248, 255), style="tower", glow_c=(142, 232, 255))),
    _sc("sc_sky_lighthouse", "ประภาคารลอยฟ้าส่องทางเรือเหาะ", ["fantasy", "steampunk", "sky"], .85, "bldg", dict(col=(224, 206, 172), acc=(68, 134, 178), style="tower", glow_c=(255, 228, 128))),
    _sc("sc_demon_gate", "ประตูมิติแดนปีศาจ", ["fantasy", "demon", "villain"], 1.3, "bldg", dict(col=(48, 34, 42), acc=(224, 52, 58), style="torii")),
    _sc("sc_dragon_tower", "หอคอยรังมังกรบนยอดผา", ["fantasy", "dragon"], .85, "bldg", dict(col=(92, 82, 86), acc=(236, 112, 48), style="tower", glow_c=(246, 134, 52))),
    _sc("sc_mana_pylon", "เสาหินมานาสีฟ้าสว่าง", ["fantasy", "magic"], .9, "dyn", dict(col=(96, 118, 146), acc=(96, 232, 255), style="crystal", glow_c=(96, 232, 255))),
    _sc("sc_celestial_clock", "หอนาฬิกาจักรราศีหมุนได้", ["fantasy", "magic", "time"], 1.1, "dyn", dict(col=GOLD, acc=(72, 118, 196), style="ferris", glow_c=(255, 226, 128))),
]

assert len(SCENERY_300) == 300, f"Expected 300 scenery items, got {len(SCENERY_300)}"

_DISPATCH = {
    "bldg": _draw_building,
    "dyn": _draw_dynamic,
}


def install(scene):
    for sid, th, tags, aspect, fn_name, kw in SCENERY_300:
        fn = _DISPATCH[fn_name]
        @scene(sid, th, tags, aspect)
        def _paint(c, P, t, k, _fn=fn, _kw=kw, _id=sid, **_):
            if scenery(P, _id, t, **_kw):
                return
            _fn(c, P, t, **_kw)
