# -*- coding: utf-8 -*-
"""Expansion Pack: 300 genuinely distinct story props across 4 worlds:
- 75 Modern Thai Food, Street, Cafe, Tech, Sports & Home
- 75 Horror, Mystery, Crime Scene, Occult & Medical
- 75 Historical, Cultural, Traditional Music & Ancient Weapons/Artifacts
- 75 Sci-Fi Gadgets, Weapons, Consoles & Fantasy Magic Items

Every painter operates in unit space (bottom-centre at (0,0), top around y=-1)
with opaque solid geometry so both scene placement and catalog auto-framing work cleanly.
"""
import math
from .studio_art import prop_art
from .core import glow, mix, shade, INK, TAU

WOOD = (132, 90, 56); METAL = (152, 158, 166); DARK = (42, 44, 52)
GLASS = (154, 198, 218); CREAM = (236, 228, 208); GOLD = (228, 188, 74)


def _draw_food(c, P, t, col, acc, style="bowl", steam=False, glow_c=None):
    if steam:
        for dx in (-.14, 0, .14):
            sw = math.sin(t * 2.6 + dx * 12) * .04
            P.line([(dx, -.56), (dx + sw, -.76), (dx - sw, -.94)], (242, 244, 246), .022, .45, smooth_=True)
    if style == "mookratha":
        P.poly([(-.42, -.02), (-.34, -.34), (.34, -.34), (.42, -.02)], (168, 74, 48), shade=.5)
        P.ell(0, -.36, .48, .12, (206, 210, 214), shade=.45)
        P.curve([(-.32, -.38), (-.22, -.64), (0, -.72), (.22, -.64), (.32, -.38)], GOLD, shade=.5)
        for mx, my in ((-.12, -.52), (.10, -.54), (0, -.46)):
            P.ell(mx, my, .08, .04, col)
    elif style == "mortar":
        P.curve([(-.28, -.02), (-.36, -.54), (.36, -.54), (.28, -.02)], col, shade=.55)
        P.ell(0, -.54, .36, .10, shade(col, .78))
        P.line([(.04, -.52), (.36, -.96)], acc, .09)
        for sx, sy in ((-.14, -.54), (.06, -.56), (-.04, -.50)):
            P.circ(sx, sy, .045, (214, 62, 52), False)
    elif style == "cup":
        P.poly([(-.22, -.02), (-.28, -.76), (.28, -.76), (.22, -.02)], col, shade=.4)
        P.ell(0, -.76, .30, .08, acc)
        P.line([(.04, -.74), (.12, -1.04)], (44, 44, 48), .042)
        for k in range(5):
            P.circ(-.14 + k * .07, -.10 - (k % 2) * .06, .036, (44, 34, 30), False)
    elif style == "cake":
        P.ell(0, -.06, .46, .10, CREAM)
        P.rect(-.34, -.44, .68, .38, col, r=.06, shade=.4)
        P.rect(-.36, -.48, .72, .12, acc, r=.05)
        for cx in (-.16, 0, .16):
            P.rect(cx - .02, -.72, .04, .24, (242, 118, 134))
            glow(c, cx, -.78, .12, (255, 212, 92), .5)
            P.circ(cx, -.76, .035, (255, 224, 92), False)
    elif style == "durian":
        P.ell(0, -.46, .34, .42, col, shade=.5)
        for k in range(12):
            a = k * TAU / 12
            P.poly([(math.cos(a) * .30, -.46 + math.sin(a) * .38),
                    (math.cos(a) * .42, -.46 + math.sin(a) * .48),
                    (math.cos(a + .25) * .30, -.46 + math.sin(a + .25) * .38)], acc)
        P.line([(0, -.86), (.04, -1.02)], WOOD, .05)
    elif style == "plate":
        P.ell(0, -.12, .52, .14, CREAM, shade=.4)
        P.ell(0, -.16, .38, .10, shade(CREAM, .9), False)
        P.curve([(-.30, -.18), (-.18, -.42), (.16, -.44), (.32, -.18)], col, shade=.4)
        P.ell(.12, -.28, .14, .09, acc)
    elif style == "box":
        P.poly([(-.44, -.06), (.44, -.06), (.52, -.28), (-.36, -.28)], col, shade=.45)
        P.poly([(-.36, -.28), (.52, -.28), (.34, -.76), (-.46, -.76)], shade(col, .9), shade=.4)
        P.circ(.02, -.18, .22, acc)
    elif style == "wok":
        P.curve([(-.48, -.44), (-.36, -.08), (.36, -.08), (.48, -.44)], (54, 56, 62), shade=.55)
        P.line([(.46, -.42), (.82, -.56)], WOOD, .07)
        P.ell(0, -.42, .42, .10, col)
        P.circ(.10, -.44, .08, acc, False)
    elif style == "coconut":
        P.circ(0, -.38, .34, col, shade=.45)
        P.ell(0, -.68, .22, .07, CREAM)
        P.line([(.04, -.68), (.18, -1.02)], acc, .038)
    else:
        # Bowl with chopsticks / soup / noodles
        P.curve([(-.42, -.46), (-.34, -.04), (.34, -.04), (.42, -.46)], col, shade=.5)
        P.ell(0, -.46, .42, .12, acc)
        P.line([(-.14, -.48), (.48, -.82)], WOOD, .026)
        P.line([(-.06, -.44), (.52, -.74)], WOOD, .026)


def _draw_tech(c, P, t, col, acc, style="monitor", glow_c=(72, 224, 248)):
    if style == "pc_tower":
        P.rect(-.30, -.92, .60, .90, col, r=.04, shade=.5)
        P.rect(-.22, -.84, .34, .72, (28, 32, 42), r=.03)
        for y0 in (-.70, -.48, -.26):
            glow(c, -.05, y0, .18, glow_c, .4)
            P.circ(-.05, y0, .09, None, glow_c)
    elif style == "monitor":
        P.rect(-.12, -.18, .24, .16, shade(col, .75))
        P.rect(-.34, -.06, .68, .06, shade(col, .7), r=.02)
        P.rect(-.58, -.88, 1.16, .72, col, r=.04, shade=.5)
        P.rect(-.52, -.82, 1.04, .60, (28, 36, 48), r=.02)
        glow(c, 0, -.52, .45, glow_c, .25)
        P.line([(-.42, -.42), (-.16, -.64), (.08, -.46), (.42, -.72)], glow_c, .028, smooth_=True)
    elif style == "camera":
        P.rect(-.42, -.62, .84, .56, col, r=.06, shade=.5)
        P.rect(-.18, -.74, .36, .14, col, r=.04)
        P.circ(0, -.34, .22, (48, 52, 60), shade=.5)
        P.circ(0, -.34, .14, GLASS)
        P.circ(.28, -.52, .05, acc)
    elif style == "drone":
        P.line([(-.56, -.52), (.56, -.52)], col, .05)
        P.rect(-.18, -.62, .36, .20, col, r=.06, shade=.45)
        for sx in (-.54, .54):
            P.rect(sx - .04, -.64, .08, .14, acc)
            P.ell(sx, -.66, .22, .035, (214, 224, 232), a=.75)
        P.circ(0, -.40, .07, glow_c)
    elif style == "ringlight":
        for dx in (-.32, 0, .32):
            P.line([(0, -.44), (dx, -.02)], DARK, .032)
        P.line([(0, -.44), (0, -.64)], DARK, .038)
        glow(c, 0, -.82, .38, glow_c, .45)
        P.circ(0, -.82, .22, None, (248, 248, 242))
        P.rect(-.05, -.88, .10, .14, col, r=.02)
    elif style == "turntable":
        P.rect(-.54, -.32, 1.08, .30, col, r=.04, shade=.5)
        for sx in (-.26, .26):
            P.circ(sx, -.17, .18, (32, 34, 38))
            P.circ(sx, -.17, .06, acc)
        P.rect(-.06, -.26, .12, .18, DARK)
    elif style == "arcade":
        P.poly([(-.34, -.02), (-.34, -.96), (.34, -.96), (.34, -.02)], col, shade=.5)
        P.rect(-.28, -.92, .56, .12, acc)
        P.rect(-.26, -.76, .52, .34, (32, 42, 56))
        glow(c, 0, -.58, .28, glow_c, .35)
        P.circ(-.12, -.34, .04, (226, 56, 56))
        P.circ(.12, -.34, .035, (236, 206, 62))
    elif style == "keyboard":
        P.poly([(-.56, -.08), (.56, -.08), (.48, -.38), (-.48, -.38)], col, shade=.45)
        for r in range(3):
            for k in range(8):
                P.rect(-.42 + k * .108, -.34 + r * .08, .085, .055, acc if (r + k) % 3 == 0 else CREAM, False)
    elif style == "vr":
        P.rect(-.36, -.56, .72, .36, col, r=.10, shade=.45)
        P.rect(-.28, -.48, .56, .20, DARK, r=.06)
        P.line([(-.22, -.38), (.22, -.38)], glow_c, .032)
        P.line([(-.36, -.38), (-.48, -.26), (.48, -.26), (.36, -.38)], DARK, .05)
    elif style == "radio":
        P.rect(-.22, -.66, .44, .64, col, r=.06, shade=.5)
        P.line([(.12, -.66), (.16, -1.04)], DARK, .035)
        P.rect(-.15, -.58, .30, .18, (88, 128, 96), r=.02)
        for r in range(3):
            P.line([(-.14, -.28 + r * .07), (.14, -.28 + r * .07)], DARK, .02)
    else:
        # Speaker / mic / console
        P.rect(-.30, -.86, .60, .84, col, r=.06, shade=.5)
        P.circ(0, -.62, .16, DARK)
        P.circ(0, -.26, .20, DARK)
        P.circ(0, -.26, .08, acc)


def _draw_appliance(c, P, t, col, acc, style="espresso"):
    if style == "espresso":
        P.rect(-.36, -.82, .72, .80, col, r=.06, shade=.5)
        P.rect(-.28, -.54, .56, .34, DARK, r=.03)
        P.rect(-.10, -.28, .20, .18, CREAM, r=.03)
        P.circ(.18, -.68, .07, acc)
    elif style == "washer":
        P.rect(-.36, -.86, .72, .84, col, r=.05, shade=.45)
        P.rect(-.36, -.86, .72, .18, acc, r=.03)
        P.circ(0, -.40, .24, GLASS, shade=.4)
        P.circ(0, -.40, .24, None, METAL)
    elif style == "scooter":
        P.circ(-.36, -.10, .10, DARK); P.circ(.36, -.10, .10, DARK)
        P.rect(-.36, -.16, .72, .07, col, r=.03)
        P.line([(.32, -.16), (.22, -.88)], col, .055)
        P.line([(.12, -.88), (.34, -.88)], acc, .05)
    elif style == "guitar":
        P.line([(0, -.98), (0, -.36)], WOOD, .07)
        P.rect(-.08, -1.04, .16, .12, shade(WOOD, .75), r=.02)
        P.ell(0, -.24, .28, .24, col, shade=.45)
        P.ell(0, -.44, .20, .16, col, shade=.45)
        P.circ(0, -.32, .08, DARK)
        P.rect(-.08, -.16, .16, .04, acc)
    elif style == "drumkit":
        P.circ(0, -.28, .26, col, shade=.45)
        P.circ(0, -.28, .20, CREAM, False)
        P.rect(-.44, -.54, .24, .18, acc, r=.03)
        P.rect(.20, -.54, .24, .18, acc, r=.03)
        P.line([(-.46, -.02), (-.46, -.78)], METAL, .025); P.ell(-.46, -.80, .20, .04, GOLD)
        P.line([(.46, -.02), (.46, -.78)], METAL, .025); P.ell(.46, -.80, .20, .04, GOLD)
    elif style == "suitcase":
        P.line([(-.12, -.72), (-.12, -.98), (.12, -.98), (.12, -.72)], METAL, .032)
        P.rect(-.28, -.72, .56, .64, col, r=.08, shade=.45)
        for dx in (-.12, 0, .12):
            P.line([(dx, -.66), (dx, -.14)], shade(col, .75), .024)
        P.circ(-.20, -.05, .05, DARK); P.circ(.20, -.05, .05, DARK)
    elif style == "aquarium":
        P.rect(-.48, -.74, .96, .72, GLASS, a=.82, r=.03)
        P.rect(-.48, -.74, .96, .08, col)
        P.rect(-.48, -.14, .96, .12, (206, 186, 134))
        P.ell(-.12, -.42, .10, .06, acc)
        P.ell(.18, -.34, .08, .05, (236, 198, 62))
    elif style == "treadmill":
        P.poly([(-.56, -.08), (.46, -.08), (.52, -.22), (-.50, -.22)], DARK, shade=.4)
        P.line([(.40, -.20), (.52, -.86)], col, .065)
        P.rect(.30, -.92, .32, .14, acc, r=.03)
    elif style == "cat_tree":
        P.rect(-.40, -.08, .80, .08, col, r=.03)
        P.rect(-.06, -.84, .12, .76, (196, 168, 122))
        P.rect(-.36, -.52, .34, .26, acc, r=.04, shade=.4)
        P.circ(-.19, -.39, .09, DARK)
        P.rect(-.24, -.90, .48, .08, col, r=.03)
    else:
        P.rect(-.34, -.74, .68, .72, col, r=.08, shade=.45)
        P.rect(-.24, -.64, .48, .36, acc, r=.04)
        P.circ(.20, -.18, .05, DARK)


def _draw_clue(c, P, t, col, acc, style="magnify"):
    if style == "magnify":
        P.line([(-.38, -.08), (-.04, -.44)], WOOD, .08)
        P.circ(.14, -.64, .26, GLASS, a=.75)
        P.circ(.14, -.64, .26, None, col)
        P.line([(.02, -.76), (.22, -.56)], (255, 255, 255), .03, .55)
    elif style == "corkboard":
        P.rect(-.58, -.88, 1.16, .82, WOOD, r=.03, shade=.4)
        P.rect(-.52, -.82, 1.04, .70, (192, 152, 102), False)
        pts = [(-.34, -.64), (.04, -.54), (.34, -.68), (-.16, -.28), (.28, -.26)]
        for x0, y0 in pts:
            P.rect(x0 - .10, y0 - .08, .20, .18, CREAM)
            P.circ(x0, y0 - .06, .026, acc, False)
        P.line(pts, acc, .018)
    elif style == "tape":
        for sx in (-.44, .44):
            P.rect(sx - .04, -.86, .08, .84, col)
            P.rect(sx - .10, -.08, .20, .08, DARK)
        P.poly([(-.44, -.72), (.44, -.66), (.44, -.56), (-.44, -.62)], acc)
    elif style == "evidence_bag":
        P.rect(-.30, -.86, .60, .84, (226, 236, 240), a=.82, r=.03)
        P.rect(-.30, -.86, .60, .12, acc)
        P.circ(0, -.42, .16, col)
    elif style == "safe":
        P.rect(-.38, -.78, .76, .76, col, r=.05, shade=.55)
        P.rect(-.30, -.70, .60, .60, shade(col, .85), r=.03)
        P.circ(.06, -.40, .14, acc)
        P.line([(.06, -.48), (.06, -.32)], DARK, .025)
    elif style == "ouija":
        P.rect(-.56, -.74, 1.12, .70, col, r=.06, shade=.45)
        P.line([(-.42, -.52), (0, -.64), (.42, -.52)], acc, .035, smooth_=True)
        P.line([(-.42, -.34), (0, -.46), (.42, -.34)], acc, .030, smooth_=True)
        P.poly([(.08, -.28), (.28, -.16), (.16, -.08)], CREAM)
        P.circ(.18, -.18, .04, DARK)
    elif style == "crystal_ball":
        P.poly([(-.26, -.02), (-.18, -.26), (.18, -.26), (.26, -.02)], col, shade=.5)
        glow(c, 0, -.56, .42, acc, .42)
        P.circ(0, -.56, .30, acc, a=.85, shade=.4)
        P.line([(-.16, -.68), (-.04, -.76), (.08, -.74)], (255, 255, 255), .035, .65, smooth_=True)
    elif style == "skull_candle":
        P.circ(0, -.26, .24, CREAM, shade=.45)
        P.rect(-.12, -.12, .24, .10, CREAM)
        P.circ(-.08, -.26, .06, DARK); P.circ(.08, -.26, .06, DARK)
        P.rect(-.06, -.72, .12, .24, col)
        glow(c, 0, -.82, .22, (255, 206, 86), .5)
        P.circ(0, -.78, .045, (255, 224, 96), False)
    elif style == "ekg":
        P.rect(-.44, -.78, .88, .74, col, r=.05, shade=.5)
        P.rect(-.36, -.70, .72, .44, (20, 34, 28))
        P.line([(-.32, -.48), (-.12, -.48), (-.04, -.66), (.04, -.30), (.12, -.48), (.32, -.48)], acc, .026)
    elif style == "iv_stand":
        P.line([(0, -.04), (0, -.98)], METAL, .036)
        P.line([(-.26, -.04), (.26, -.04)], METAL, .04)
        P.line([(-.20, -.96), (.20, -.96)], METAL, .03)
        P.rect(-.22, -.88, .14, .22, acc, r=.04)
        P.rect(.08, -.88, .14, .22, col, r=.04)
    elif style == "voodoo":
        P.ell(0, -.26, .16, .24, col, shade=.45)
        P.circ(0, -.64, .18, col, shade=.4)
        P.line([(-.32, -.38), (.32, -.38)], col, .08)
        P.circ(-.06, -.66, .04, acc); P.line([(.04, -.70), (.12, -.62)], acc, .02); P.line([(.12, -.70), (.04, -.62)], acc, .02)
        P.line([(.10, -.28), (.34, -.46)], METAL, .02); P.circ(.35, -.47, .035, (218, 48, 48))
    elif style == "krathong":
        P.curve([(-.38, -.06), (-.44, -.26), (.44, -.26), (.38, -.06)], col, shade=.45)
        for k in range(-3, 4):
            P.poly([(k * .10 - .05, -.26), (k * .10, -.42), (k * .10 + .05, -.26)], shade(col, 1.1))
        P.rect(-.03, -.64, .06, .38, acc)
        glow(c, 0, -.70, .20, (255, 206, 86), .5)
    elif style == "shackles":
        for sx in (-.30, .30):
            P.circ(sx, -.42, .20, None, col)
            P.circ(sx, -.42, .14, None, shade(col, .75))
        for dx in (-.10, 0, .10):
            P.ell(dx, -.42, .065, .035, None, acc)
    elif style == "desk_lamp":
        P.ell(0, -.06, .24, .06, acc, shade=.45)
        P.line([(0, -.08), (0, -.58)], acc, .055)
        P.curve([(-.34, -.54), (-.24, -.82), (.24, -.82), (.34, -.54)], col, shade=.45)
        glow(c, 0, -.46, .34, (255, 232, 148), .45)
    elif style == "canister":
        P.rect(-.30, -.76, .60, .74, col, r=.06, shade=.5)
        P.rect(-.18, -.90, .36, .14, None, col, r=.03)
        P.rect(.16, -.88, .10, .14, acc, r=.02)
        P.line([(-.20, -.62), (.20, -.18)], shade(col, .72), .045)
        P.line([(.20, -.62), (-.20, -.18)], shade(col, .72), .045)
    elif style == "phone_rotary":
        P.curve([(-.38, -.02), (-.30, -.48), (.30, -.48), (.38, -.02)], col, shade=.5)
        P.circ(0, -.26, .14, acc)
        P.circ(0, -.26, .06, col)
        P.curve([(-.42, -.54), (-.36, -.74), (.36, -.74), (.42, -.54), (.26, -.52), (.22, -.62), (-.22, -.62), (-.26, -.52)], col, shade=.45)
    elif style == "typewriter":
        P.rect(-.24, -.94, .48, .44, CREAM, r=.02)
        for y0 in (-.84, -.74, -.64):
            P.line([(-.16, y0), (.16, y0)], (72, 76, 82), .02)
        P.rect(-.48, -.54, .96, .18, shade(col, .8), r=.04)
        P.poly([(-.52, -.02), (-.46, -.44), (.46, -.44), (.52, -.02)], col, shade=.5)
        for r in range(2):
            for k in range(7):
                P.circ(-.34 + k * .11, -.30 + r * .11, .035, acc, False)
    elif style == "cross":
        P.rect(-.07, -.96, .14, .94, col, r=.02, shade=.45)
        P.rect(-.30, -.74, .60, .14, col, r=.02, shade=.45)
        P.circ(0, -.67, .055, acc)
    elif style == "spool":
        P.rect(-.24, -.76, .48, .70, col, r=.10, shade=.4)
        for y0 in (-.66, -.54, -.42, -.30, -.18):
            P.line([(-.22, y0), (.22, y0)], shade(col, .82), .024)
        P.rect(-.30, -.84, .60, .10, acc, r=.03)
        P.rect(-.30, -.10, .60, .10, acc, r=.03)
    elif style == "cleaver":
        P.rect(-.05, -.34, .10, .32, acc, r=.02)
        P.rect(-.12, -.92, .38, .60, col, r=.03, shade=.5)
        P.circ(.18, -.82, .04, DARK)
    elif style == "bolt_cut":
        P.line([(-.22, -.04), (-.08, -.56)], col, .065)
        P.line([(.22, -.04), (.08, -.56)], col, .065)
        P.poly([(-.12, -.56), (-.04, -.94), (.04, -.94), (.12, -.56)], acc, shade=.5)
        P.circ(0, -.58, .06, DARK)
    else:
        # Polaroid / diary / cassette / mirror
        P.rect(-.36, -.82, .72, .80, col, r=.04, shade=.45)
        P.rect(-.28, -.74, .56, .50, acc, r=.02)


def _draw_weapon(c, P, t, col, acc, style="sword", glow_c=None):
    if glow_c:
        glow(c, 0, -.58, .44, glow_c, .4)
    if style == "sword":
        P.poly([(-.05, -.24), (-.04, -.94), (0, -1.04), (.04, -.94), (.05, -.24)], col, shade=.5)
        P.rect(-.22, -.28, .44, .07, acc, r=.02)
        P.rect(-.04, -.22, .08, .18, WOOD, r=.02)
        P.circ(0, -.04, .055, acc)
    elif style == "daab":
        P.curve([(-.04, -.24), (-.02, -.68), (.16, -1.02), (.22, -.96), (.06, -.64), (.04, -.24)], col, shade=.5)
        P.rect(-.12, -.26, .24, .06, acc, r=.02)
        P.rect(-.04, -.20, .08, .18, (148, 42, 42))
    elif style == "axe":
        P.line([(0, -.02), (0, -.98)], WOOD, .065)
        P.curve([(0, -.88), (.34, -.96), (.40, -.68), (0, -.64)], col, shade=.5)
        P.curve([(0, -.84), (-.24, -.90), (-.28, -.70), (0, -.68)], acc, shade=.5)
    elif style == "bow":
        P.line([(-.16, -.98), (.22, -.50), (-.16, -.02)], col, .06, smooth_=True)
        P.line([(-.16, -.98), (-.16, -.02)], CREAM, .016)
        P.line([(-.24, -.50), (.38, -.50)], WOOD, .026)
        P.poly([(.34, -.55), (.46, -.50), (.34, -.45)], acc)
    elif style == "shield":
        P.curve([(-.34, -.92), (.34, -.92), (.32, -.42), (0, -.04), (-.32, -.42)], col, shade=.5)
        P.line([(0, -.88), (0, -.12)], acc, .055)
        P.line([(-.28, -.60), (.28, -.60)], acc, .055)
        P.circ(0, -.60, .09, acc)
    elif style == "cannon":
        P.poly([(-.42, -.42), (.48, -.58), (.52, -.42), (-.38, -.22)], col, shade=.55)
        P.circ(-.14, -.20, .20, WOOD, shade=.45)
        P.circ(-.14, -.20, .06, acc)
    elif style == "rifle":
        P.rect(-.54, -.46, 1.08, .16, col, r=.04, shade=.5)
        P.rect(-.48, -.32, .22, .22, shade(col, .8), r=.03)
        P.rect(.10, -.54, .34, .08, acc, r=.02)
        if glow_c:
            P.line([(-.14, -.38), (.46, -.38)], glow_c, .04)
    elif style == "staff":
        P.line([(0, -.02), (0, -.82)], col, .06)
        P.circ(0, -.88, .14, acc)
        if glow_c:
            P.circ(0, -.88, .08, glow_c, False)
    elif style == "chest":
        P.rect(-.44, -.48, .88, .46, col, r=.04, shade=.5)
        P.curve([(-.44, -.48), (-.40, -.76), (.40, -.76), (.44, -.48)], shade(col, .9), shade=.45)
        P.rect(-.44, -.52, .88, .08, acc)
        P.rect(-.08, -.56, .16, .18, acc, r=.02)
    elif style == "potion":
        P.circ(0, -.32, .28, col, shade=.45)
        P.rect(-.10, -.76, .20, .24, GLASS, a=.85)
        P.rect(-.13, -.84, .26, .10, WOOD, r=.02)
        P.ell(-.08, -.38, .07, .04, (255, 255, 255), False, a=.45)
    elif style == "grimoire":
        P.rect(-.36, -.84, .72, .80, col, r=.05, shade=.5)
        P.rect(-.36, -.84, .12, .80, shade(col, .7))
        P.circ(.06, -.44, .16, None, acc)
        P.poly([(.06, -.56), (.16, -.44), (.06, -.32), (-.04, -.44)], acc)
    elif style == "cryo_pod":
        P.rect(-.34, -.96, .68, .94, col, r=.12, shade=.5)
        P.rect(-.24, -.82, .48, .66, GLASS, a=.85, r=.08)
        if glow_c:
            P.ell(0, -.50, .14, .24, glow_c, a=.55)
        P.rect(-.38, -.12, .76, .12, acc, r=.03)
    elif style == "ranat":
        P.curve([(-.54, -.46), (-.34, -.12), (.34, -.12), (.54, -.46)], col, shade=.5)
        P.rect(-.24, -.14, .48, .12, shade(col, .75), r=.03)
        for k in range(9):
            P.rect(-.42 + k * .10, -.52, .07, .10, acc, r=.01)
    elif style == "mask":
        P.ell(0, -.44, .30, .36, col, shade=.45)
        P.poly([(-.22, -.72), (0, -1.04), (.22, -.72)], acc, shade=.4)
        P.circ(-.10, -.48, .06, (255, 255, 255)); P.circ(.10, -.48, .06, (255, 255, 255))
        P.rect(-.12, -.26, .24, .08, (214, 48, 48))
    elif style == "holo_proj":
        P.poly([(-.36, -.02), (-.26, -.22), (.26, -.22), (.36, -.02)], col, shade=.5)
        P.poly([(-.20, -.22), (-.42, -.88), (.42, -.88), (.20, -.22)], glow_c or acc, a=.35)
        P.circ(0, -.60, .18, None, glow_c or acc)
        P.ell(0, -.60, .24, .08, None, glow_c or acc)
    elif style == "cauldron":
        P.circ(0, -.36, .34, col, shade=.55)
        P.ell(0, -.64, .32, .09, acc)
        for bx in (-.12, .04, .16):
            P.circ(bx, -.72 - abs(math.sin(t * 3 + bx * 8)) * .12, .05, acc)
    elif style == "egg":
        P.ell(0, -.44, .30, .42, col, shade=.5)
        for sx, sy in ((-.10, -.52), (.12, -.38), (0, -.66)):
            P.circ(sx, sy, .06, acc, False)
    else:
        # Artifact / crown / scroll / lantern / relic
        P.rect(-.30, -.74, .60, .70, col, r=.08, shade=.45)
        P.circ(0, -.40, .18, acc)


def _pr(pid, th, tags, aspect, fn_name, kw):
    return (pid, th, tags, aspect, fn_name, kw)


PROPS_300 = [
    # ==================== 1. MODERN THAI FOOD, TECH, SPORTS & HOME (75) ====================
    _pr("pr_mookratha_pot", "กระทะหมูกระทะร้อนๆ", ["modern", "thai", "food"], 1.1, "food", dict(col=(206, 86, 72), acc=GOLD, style="mookratha", steam=True)),
    _pr("pr_somtum_mortar", "ครกสากตำส้มตำ", ["modern", "thai", "food"], 1.0, "food", dict(col=(136, 134, 132), acc=WOOD, style="mortar")),
    _pr("pr_bubble_tea", "ชานมไข่มุกแก้วใหญ่", ["modern", "thai", "drink"], .75, "food", dict(col=(214, 174, 128), acc=(236, 224, 198), style="cup")),
    _pr("pr_thai_iced_tea", "ชาไทยเย็นสีส้มสด", ["modern", "thai", "drink"], .75, "food", dict(col=(228, 118, 48), acc=CREAM, style="cup")),
    _pr("pr_matcha_latte", "ชาเขียวมัทฉะเย็น", ["modern", "cafe", "drink"], .75, "food", dict(col=(118, 178, 92), acc=CREAM, style="cup")),
    _pr("pr_pad_thai_plate", "จานผัดไทยกุ้งสด", ["modern", "thai", "food"], 1.2, "food", dict(col=(214, 146, 78), acc=(234, 98, 62), style="plate", steam=True)),
    _pr("pr_mango_sticky_rice", "ข้าวเหนียวมะม่วงสุก", ["modern", "thai", "food"], 1.2, "food", dict(col=(244, 240, 228), acc=(246, 196, 52), style="plate")),
    _pr("pr_krapao_egg", "ข้าวกะเพราไข่ดาว", ["modern", "thai", "food"], 1.2, "food", dict(col=(146, 86, 56), acc=(246, 206, 62), style="plate", steam=True)),
    _pr("pr_durian_monthong", "ทุเรียนหมอนทองลูกใหญ่", ["modern", "thai", "fruit"], .95, "food", dict(col=(138, 152, 68), acc=(178, 186, 86), style="durian")),
    _pr("pr_young_coconut", "มะพร้าวน้ำหอมเสียบหลอด", ["modern", "thai", "drink"], .85, "food", dict(col=(92, 162, 74), acc=(236, 78, 86), style="coconut")),
    _pr("pr_ramen_bowl", "ชามราเมนร้อนๆ ตะเกียบ", ["modern", "food", "japan"], 1.1, "food", dict(col=(176, 48, 46), acc=(234, 196, 112), style="bowl", steam=True)),
    _pr("pr_tom_yum_bowl", "ชามต้มยำกุ้งน้ำข้น", ["modern", "thai", "food"], 1.1, "food", dict(col=(62, 112, 148), acc=(224, 92, 48), style="bowl", steam=True)),
    _pr("pr_boat_noodle", "ชามก๋วยเตี๋ยวเรือ", ["modern", "thai", "food"], 1.1, "food", dict(col=(234, 232, 224), acc=(116, 72, 48), style="bowl", steam=True)),
    _pr("pr_birthday_cake", "เค้กวันเกิดปักเทียนสามเล่ม", ["modern", "party", "food"], 1.1, "food", dict(col=(244, 226, 208), acc=(238, 134, 162), style="cake")),
    _pr("pr_choc_cake", "เค้กช็อกโกแลตครีมสด", ["modern", "cafe", "food"], 1.1, "food", dict(col=(96, 58, 42), acc=(242, 236, 224), style="cake")),
    _pr("pr_pizza_box", "กล่องพิซซ่าเปิดฝา", ["modern", "food", "party"], 1.2, "food", dict(col=(214, 182, 134), acc=(236, 186, 68), style="box")),
    _pr("pr_street_wok", "กระทะเหล็กผัดไฟลุก", ["modern", "thai", "food"], 1.35, "food", dict(col=(214, 134, 62), acc=(96, 168, 72), style="wok", steam=True)),
    _pr("pr_shabu_pot", "หม้อชาบูสุกี้เดือด", ["modern", "food"], 1.1, "food", dict(col=(218, 84, 68), acc=(236, 206, 112), style="mookratha", steam=True)),
    _pr("pr_sushi_platter", "ถาดซูชิแซลมอน", ["modern", "food", "japan"], 1.2, "food", dict(col=(236, 128, 78), acc=(48, 52, 58), style="plate")),
    _pr("pr_mango_bingsu", "บิงซูมะม่วงน้ำแข็งใส", ["modern", "cafe", "food"], 1.0, "food", dict(col=(246, 244, 236), acc=(248, 198, 56), style="bowl")),
    _pr("pr_gaming_pc", "เคสคอมเกมมิ่งไฟ RGB", ["modern", "tech", "gamer"], .85, "tech", dict(col=(42, 44, 52), acc=(236, 82, 196), style="pc_tower", glow_c=(72, 236, 248))),
    _pr("pr_server_tower", "ตู้เซิร์ฟเวอร์ไฟสถานะ", ["modern", "tech", "office"], .85, "tech", dict(col=(54, 60, 72), acc=(96, 236, 134), style="pc_tower", glow_c=(96, 236, 134))),
    _pr("pr_curved_monitor", "จอคอมโค้งอัลตร้าไวด์", ["modern", "tech", "gamer"], 1.35, "tech", dict(col=(46, 50, 58), acc=(72, 214, 248), style="monitor", glow_c=(72, 214, 248))),
    _pr("pr_stock_monitor", "จอกราฟหุ้นสีเขียวแดง", ["modern", "tech", "office"], 1.35, "tech", dict(col=(52, 56, 62), acc=(92, 232, 124), style="monitor", glow_c=(92, 232, 124))),
    _pr("pr_mech_keyboard", "คีย์บอร์ดเมคานิคอล RGB", ["modern", "tech", "gamer"], 1.3, "tech", dict(col=(48, 50, 58), acc=(238, 108, 178), style="keyboard")),
    _pr("pr_retro_keyboard", "คีย์บอร์ดคลาสสิกสีครีม", ["modern", "tech", "retro"], 1.3, "tech", dict(col=(214, 208, 192), acc=(118, 122, 128), style="keyboard")),
    _pr("pr_dslr_camera", "กล้อง DSLR เลนส์ใหญ่", ["modern", "tech", "media"], 1.1, "tech", dict(col=(46, 48, 54), acc=(206, 54, 54), style="camera")),
    _pr("pr_vintage_camera", "กล้องฟิล์มวินเทจสีเงิน", ["modern", "retro", "media"], 1.1, "tech", dict(col=(178, 182, 188), acc=(118, 76, 48), style="camera")),
    _pr("pr_quad_drone", "โดรนถ่ายภาพสี่ใบพัด", ["modern", "tech", "city"], 1.4, "tech", dict(col=(228, 232, 238), acc=(52, 56, 64), style="drone", glow_c=(72, 236, 148))),
    _pr("pr_ring_light", "ไฟริงไลท์ขาตั้งไลฟ์สด", ["modern", "media", "social"], .9, "tech", dict(col=(48, 50, 56), acc=(244, 244, 238), style="ringlight", glow_c=(255, 244, 214))),
    _pr("pr_dj_turntable", "เครื่องเล่นแผ่นเสียงดีเจ", ["modern", "music", "nightlife"], 1.35, "tech", dict(col=(52, 54, 64), acc=(236, 92, 186), style="turntable")),
    _pr("pr_arcade_cab", "ตู้เกมอาเขตหยอดเหรียญ", ["modern", "gamer", "retro"], .85, "tech", dict(col=(52, 92, 186), acc=(244, 198, 56), style="arcade", glow_c=(92, 224, 252))),
    _pr("pr_claw_machine", "ตู้คีบตุ๊กตาไฟสีชมพู", ["modern", "city", "shop"], .85, "tech", dict(col=(236, 128, 172), acc=(248, 232, 134), style="arcade", glow_c=(255, 214, 236))),
    _pr("pr_vr_goggles", "แว่นตา VR ไร้สาย", ["modern", "tech", "gamer"], 1.15, "tech", dict(col=(234, 238, 244), acc=(68, 224, 248), style="vr", glow_c=(68, 224, 248))),
    _pr("pr_karaoke_speaker", "ตู้ลำโพงคาราโอเกะล้อลาก", ["modern", "music", "thai"], .85, "tech", dict(col=(44, 46, 54), acc=(224, 62, 62), style="speaker")),
    _pr("pr_studio_monitor", "ลำโพงสตูดิโอสีเหลืองดำ", ["modern", "music", "studio"], .85, "tech", dict(col=(48, 50, 56), acc=(236, 198, 56), style="speaker")),
    _pr("pr_espresso_mach", "เครื่องชงกาแฟเอสเพรสโซ", ["modern", "cafe", "shop"], 1.0, "app", dict(col=(178, 182, 188), acc=(214, 62, 56), style="espresso")),
    _pr("pr_washing_mach", "เครื่องซักผ้าฝาหน้า", ["modern", "home"], 1.0, "app", dict(col=(238, 240, 244), acc=(118, 156, 206), style="washer")),
    _pr("pr_dryer_mach", "เครื่องอบผ้าหยอดเหรียญ", ["modern", "city", "shop"], 1.0, "app", dict(col=(224, 218, 206), acc=(232, 168, 62), style="washer")),
    _pr("pr_electric_scooter", "สกู๊ตเตอร์ไฟฟ้าพับได้", ["modern", "city", "transport"], 1.1, "app", dict(col=(52, 58, 68), acc=(236, 86, 52), style="scooter")),
    _pr("pr_acoustic_guitar", "กีตาร์โปร่งไม้", ["modern", "music"], .75, "app", dict(col=(196, 142, 82), acc=DARK, style="guitar")),
    _pr("pr_electric_guitar", "กีตาร์ไฟฟ้าสีแดงสด", ["modern", "music", "rock"], .75, "app", dict(col=(206, 48, 52), acc=CREAM, style="guitar")),
    _pr("pr_drum_kit", "กลองชุดคอนเสิร์ต", ["modern", "music", "band"], 1.35, "app", dict(col=(186, 48, 52), acc=(52, 92, 168), style="drumkit")),
    _pr("pr_rolling_suitcase", "กระเป๋าเดินทางล้อลากสีฟ้า", ["modern", "travel"], .8, "app", dict(col=(72, 146, 206), acc=DARK, style="suitcase")),
    _pr("pr_yellow_suitcase", "กระเป๋าเดินทางล้อลากสีเหลือง", ["modern", "travel"], .8, "app", dict(col=(236, 192, 58), acc=DARK, style="suitcase")),
    _pr("pr_fish_aquarium", "ตู้ปลาสวยงามในบ้าน", ["modern", "home", "animal"], 1.25, "app", dict(col=(48, 52, 60), acc=(236, 118, 48), style="aquarium")),
    _pr("pr_treadmill", "ลู่วิ่งไฟฟ้าฟิตเนส", ["modern", "sport", "gym"], 1.3, "app", dict(col=(62, 66, 74), acc=(224, 72, 58), style="treadmill")),
    _pr("pr_cat_tree", "คอนโดแมวบ้านสัตว์เลี้ยง", ["modern", "home", "pet"], 1.0, "app", dict(col=(206, 192, 172), acc=(158, 128, 98), style="cat_tree")),
    _pr("pr_air_fryer", "หม้อทอดไร้น้ำมัน", ["modern", "home", "food"], .9, "app", dict(col=(44, 46, 52), acc=(214, 178, 72), style="box")),
    _pr("pr_microwave_modern", "เตาไมโครเวฟสีขาว", ["modern", "home", "food"], 1.1, "app", dict(col=(238, 240, 242), acc=(54, 60, 68), style="box")),
    _pr("pr_toaster_pop", "เครื่องปิ้งขนมปัง", ["modern", "home", "food"], 1.0, "app", dict(col=(214, 92, 82), acc=(234, 214, 168), style="box")),
    _pr("pr_water_dispenser", "ตู้กดน้ำร้อนน้ำเย็น", ["modern", "office"], .8, "app", dict(col=(236, 240, 244), acc=(134, 196, 232), style="espresso")),
    _pr("pr_atm_machine", "ตู้เอทีเอ็มกดเงิน", ["modern", "city", "bank"], .85, "tech", dict(col=(52, 118, 186), acc=(244, 206, 62), style="arcade", glow_c=(118, 224, 252))),
    _pr("pr_ticket_kiosk", "ตู้ขายตั๋วรถไฟฟ้า BTS", ["modern", "thai", "transport"], .85, "tech", dict(col=(68, 152, 92), acc=(238, 240, 242), style="arcade", glow_c=(142, 236, 168))),
    _pr("pr_photo_booth", "ตู้ถ่ายรูปสติกเกอร์", ["modern", "city", "shop"], .9, "tech", dict(col=(218, 98, 142), acc=(246, 234, 168), style="arcade", glow_c=(255, 224, 244))),
    _pr("pr_iced_coffee_cup", "อเมริกาโน่เย็นแก้วใส", ["modern", "cafe", "drink"], .75, "food", dict(col=(96, 62, 42), acc=(214, 224, 232), style="cup")),
    _pr("pr_smoothie_berry", "สมูทตี้เบอร์รีปั่น", ["modern", "cafe", "drink"], .75, "food", dict(col=(196, 72, 128), acc=(248, 226, 236), style="cup")),
    _pr("pr_dimsum_steamer", "เข่งติ่มซำร้อนๆ", ["modern", "food", "china"], 1.1, "food", dict(col=(196, 162, 108), acc=(244, 240, 232), style="bowl", steam=True)),
    _pr("pr_bento_lunch", "กล่องข้าวเบนโตะ", ["modern", "food", "school"], 1.2, "food", dict(col=(196, 56, 52), acc=(244, 240, 224), style="box")),
    _pr("pr_croissant_tray", "ถาดครัวซองต์อบใหม่", ["modern", "cafe", "food"], 1.2, "food", dict(col=(214, 154, 72), acc=WOOD, style="plate", steam=True)),
    _pr("pr_burger_plate", "จานแฮมเบอร์เกอร์เฟรนช์ฟรายส์", ["modern", "food"], 1.2, "food", dict(col=(218, 158, 76), acc=(186, 52, 48), style="plate")),
    _pr("pr_icecream_bowl", "ถ้วยไอศกรีมซันเดย์", ["modern", "cafe", "food"], 1.0, "food", dict(col=(244, 178, 198), acc=(236, 68, 78), style="bowl")),
    _pr("pr_dumbbell_set", "แท่นวางดัมเบลยกน้ำหนัก", ["modern", "sport", "gym"], 1.1, "app", dict(col=(56, 60, 68), acc=(206, 62, 58), style="treadmill")),
    _pr("pr_skateboard", "สเกตบอร์ดลายกราฟิก", ["modern", "sport", "teen"], 1.15, "app", dict(col=(224, 102, 56), acc=(246, 212, 68), style="scooter")),
    _pr("pr_bass_guitar", "กีตาร์เบสสีน้ำเงิน", ["modern", "music", "band"], .75, "app", dict(col=(48, 96, 178), acc=CREAM, style="guitar")),
    _pr("pr_ukulele_mini", "อูคูเลเล่ไม้สีอ่อน", ["modern", "music", "beach"], .75, "app", dict(col=(222, 178, 114), acc=WOOD, style="guitar")),
    _pr("pr_polaroid_cam", "กล้องโพลารอยด์สีพาสเทล", ["modern", "media", "cute"], 1.1, "tech", dict(col=(156, 212, 226), acc=(244, 158, 182), style="camera")),
    _pr("pr_studio_mic", "ไมโครโฟนคอนเดนเซอร์พอดแคสต์", ["modern", "media", "music"], .85, "tech", dict(col=(56, 60, 68), acc=GOLD, style="ringlight", glow_c=(236, 198, 92))),
    _pr("pr_walkie_modern", "วิทยุสื่อสารวอล์กกี้ทอล์กกี้", ["modern", "rescue", "tech"], .75, "tech", dict(col=(48, 52, 60), acc=(236, 174, 52), style="radio")),
    _pr("pr_delivery_bag", "กระเป๋ากันความร้อนไรเดอร์", ["modern", "thai", "delivery"], .95, "app", dict(col=(48, 168, 92), acc=(244, 248, 244), style="suitcase")),
    _pr("pr_first_aid_kit", "กล่องปฐมพยาบาลฉุกเฉิน", ["modern", "medical", "rescue"], 1.1, "app", dict(col=(244, 244, 244), acc=(214, 48, 52), style="box")),
    _pr("pr_fire_extinguisher", "ถังดับเพลิงสีแดง", ["modern", "rescue", "city"], .7, "weapon", dict(col=(212, 46, 46), acc=DARK, style="potion")),
    _pr("pr_trophy_gold", "ถ้วยรางวัลแชมป์สีทอง", ["modern", "sport", "happy"], .8, "weapon", dict(col=GOLD, acc=(248, 228, 134), style="cauldron")),
    _pr("pr_piggy_bank", "กระปุกออมสินสีชมพู", ["modern", "home", "cute"], 1.0, "weapon", dict(col=(244, 168, 186), acc=(218, 112, 138), style="egg")),
    _pr("pr_potted_monstera", "กระถางต้นมอนสเตอร่าคาเฟ่", ["modern", "cafe", "nature"], .9, "clue", dict(col=(214, 162, 118), acc=(72, 146, 78), style="krathong")),

    # ==================== 2. HORROR, MYSTERY, CRIME SCENE & MEDICAL (75) ====================
    _pr("pr_magnifying_glass", "แว่นขยายนักสืบกรอบทองเหลือง", ["mystery", "detective"], .95, "clue", dict(col=GOLD, acc=GLASS, style="magnify")),
    _pr("pr_corkboard_clues", "บอร์ดเบาะแสโยงด้ายแดง", ["mystery", "detective"], 1.35, "clue", dict(col=WOOD, acc=(206, 48, 52), style="corkboard")),
    _pr("pr_crime_tape_post", "เสากั้นเทปเหลืองจุดเกิดเหตุ", ["mystery", "police", "crime"], 1.15, "clue", dict(col=(52, 54, 60), acc=(244, 206, 48), style="tape")),
    _pr("pr_evidence_bag_knife", "ถุงซิปหลักฐานมีด", ["mystery", "crime", "police"], .85, "clue", dict(col=(152, 158, 166), acc=(236, 198, 56), style="evidence_bag")),
    _pr("pr_evidence_bag_key", "ถุงซิปหลักฐานกุญแจปริศนา", ["mystery", "crime", "police"], .85, "clue", dict(col=GOLD, acc=(214, 62, 56), style="evidence_bag")),
    _pr("pr_metal_safe", "ตู้เซฟเหล็กรหัสหมุน", ["mystery", "crime", "bank"], 1.0, "clue", dict(col=(78, 84, 92), acc=GOLD, style="safe")),
    _pr("pr_ouija_board", "กระดานผีถ้วยแก้วอุยจา", ["horror", "occult"], 1.3, "clue", dict(col=(128, 92, 62), acc=(48, 34, 26), style="ouija")),
    _pr("pr_crystal_ball_purple", "ลูกแก้วพยากรณ์เรืองแสงม่วง", ["horror", "occult", "mystery"], .9, "clue", dict(col=(118, 86, 52), acc=(178, 108, 242), style="crystal_ball")),
    _pr("pr_crystal_ball_green", "ลูกแก้ววิญญาณสีเขียวหลอน", ["horror", "occult"], .9, "clue", dict(col=(64, 68, 72), acc=(112, 236, 152), style="crystal_ball")),
    _pr("pr_skull_candle", "หัวกะโหลกปักเทียนไข", ["horror", "occult", "gothic"], .9, "clue", dict(col=(196, 52, 56), acc=CREAM, style="skull_candle")),
    _pr("pr_ekg_monitor", "เครื่องวัดชีพจรโรงพยาบาล", ["horror", "medical"], 1.15, "clue", dict(col=(214, 220, 226), acc=(92, 246, 134), style="ekg")),
    _pr("pr_ekg_flatline", "เครื่องวัดชีพจรเส้นตรงดับ", ["horror", "medical", "drama"], 1.15, "clue", dict(col=(198, 204, 212), acc=(236, 62, 62), style="ekg")),
    _pr("pr_iv_drip_stand", "เสาน้ำเกลือโรงพยาบาล", ["horror", "medical"], .7, "clue", dict(col=(156, 212, 236), acc=(218, 62, 62), style="iv_stand")),
    _pr("pr_voodoo_doll", "ตุ๊กตาวูดูปักเข็มหมุด", ["horror", "occult"], .85, "clue", dict(col=(168, 146, 112), acc=(42, 38, 44), style="voodoo")),
    _pr("pr_thai_krathong", "กระทงใบตองจุดธูปเทียน", ["horror", "thai", "ritual"], 1.1, "clue", dict(col=(76, 136, 68), acc=(238, 196, 72), style="krathong")),
    _pr("pr_bai_sri_tray", "พานบายศรีเครื่องบูชาไทย", ["horror", "thai", "ritual"], 1.0, "clue", dict(col=(68, 128, 62), acc=GOLD, style="krathong")),
    _pr("pr_polaroid_ghost", "ภาพโพลารอยด์ติดวิญญาณ", ["horror", "mystery"], .9, "clue", dict(col=(238, 236, 228), acc=(52, 62, 68), style="polaroid")),
    _pr("pr_cursed_mirror", "กระจกโบราณแตกร้าว", ["horror", "gothic"], .9, "clue", dict(col=(118, 86, 56), acc=(138, 168, 182), style="polaroid")),
    _pr("pr_secret_diary", "สมุดบันทึกต้องสาปติดแม่กุญแจ", ["mystery", "horror"], .9, "weapon", dict(col=(112, 42, 48), acc=GOLD, style="grimoire")),
    _pr("pr_case_dossier", "แฟ้มคดีลับตราประทับแดง", ["mystery", "detective"], .9, "weapon", dict(col=(196, 168, 118), acc=(206, 48, 52), style="grimoire")),
    _pr("pr_crt_static", "ทีวีตู้โบราณจอซ่าคลื่นรบกวน", ["horror", "retro"], 1.2, "tech", dict(col=(64, 62, 66), acc=(196, 206, 214), style="monitor", glow_c=(178, 198, 208))),
    _pr("pr_vhs_tape", "ม้วนเทปวิดีโอ VHS ลึกลับ", ["horror", "retro", "mystery"], 1.25, "tech", dict(col=(42, 44, 50), acc=(224, 218, 202), style="keyboard")),
    _pr("pr_cassette_tape", "ตลับเทปคาสเซ็ตต์เสียงปริศนา", ["horror", "retro", "mystery"], 1.2, "tech", dict(col=(56, 60, 68), acc=(236, 146, 58), style="keyboard")),
    _pr("pr_tape_recorder", "เครื่องอัดเสียงรีลทูรีล", ["mystery", "retro"], 1.3, "tech", dict(col=(96, 76, 56), acc=METAL, style="turntable")),
    _pr("pr_emf_detector", "เครื่องตรวจจับคลื่นผี EMF", ["horror", "modern", "mystery"], .75, "tech", dict(col=(42, 46, 52), acc=(112, 246, 134), style="radio")),
    _pr("pr_police_radio", "วิทยุตำรวจสายตรวจ", ["mystery", "police"], .75, "tech", dict(col=(36, 42, 56), acc=(72, 168, 236), style="radio")),
    _pr("pr_burner_phone", "โทรศัพท์มือถือฝาพับปริศนา", ["mystery", "crime"], .75, "tech", dict(col=(62, 64, 72), acc=(156, 212, 178), style="radio")),
    _pr("pr_blood_vial_rack", "ชั้นวางหลอดทดลองตัวอย่างเลือด", ["horror", "medical", "lab"], 1.1, "tech", dict(col=(178, 184, 192), acc=(196, 42, 48), style="keyboard")),
    _pr("pr_defibrillator", "เครื่องกระตุกหัวใจฉุกเฉิน", ["horror", "medical"], 1.1, "clue", dict(col=(224, 62, 56), acc=(246, 206, 62), style="ekg")),
    _pr("pr_medical_fridge", "ตู้แช่ตัวอย่างห้องแล็บ", ["horror", "medical", "lab"], .9, "app", dict(col=(226, 232, 238), acc=(168, 52, 56), style="espresso")),
    _pr("pr_morgue_tray", "ถาดสแตนเลสห้องชันสูตร", ["horror", "medical"], 1.3, "food", dict(col=(168, 174, 182), acc=(124, 130, 138), style="plate")),
    _pr("pr_surgical_saw", "เลื่อยผ่าตัดขึ้นสนิม", ["horror", "medical"], .8, "weapon", dict(col=(138, 128, 122), acc=(96, 52, 44), style="daab")),
    _pr("pr_meat_cleaver", "มีดปังตอเขียงเนื้อ", ["horror", "thriller"], .8, "clue", dict(col=(168, 174, 182), acc=WOOD, style="cleaver")),
    _pr("pr_rusty_crowbar", "ชะแลงเหล็กงัดประตู", ["horror", "mystery", "action"], .75, "weapon", dict(col=(148, 62, 52), acc=DARK, style="daab")),
    _pr("pr_bolt_cutters", "คีมตัดเหล็กโซ่ตรวน", ["mystery", "crime"], .85, "clue", dict(col=(196, 68, 52), acc=METAL, style="bolt_cut")),
    _pr("pr_iron_shackles", "โซ่ตรวนเหล็กขังนักโทษ", ["horror", "prison"], 1.1, "clue", dict(col=(82, 86, 92), acc=(118, 122, 128), style="shackles")),
    _pr("pr_cursed_musicbox", "กล่องดนตรีโบราณไขลาน", ["horror", "mystery"], 1.0, "weapon", dict(col=(118, 72, 48), acc=GOLD, style="chest")),
    _pr("pr_creepy_chest", "หีบไม้เก่าล็อกโซ่", ["horror", "mystery"], 1.1, "weapon", dict(col=(86, 58, 42), acc=(96, 100, 108), style="chest")),
    _pr("pr_holy_water_bowl", "ขันน้ำมนต์เงินพร้อมหญ้าคา", ["horror", "thai", "spiritual"], 1.0, "food", dict(col=(192, 198, 206), acc=(134, 198, 214), style="bowl")),
    _pr("pr_sai_sin_spool", "ม้วนสายสิญจน์สีขาวศักดิ์สิทธิ์", ["horror", "thai", "spiritual"], .85, "clue", dict(col=(244, 242, 236), acc=GOLD, style="spool")),
    _pr("pr_spirit_offering", "ถาดเครื่องเซ่นไหว้ศาล", ["horror", "thai", "ritual"], 1.2, "food", dict(col=(196, 56, 52), acc=(236, 198, 72), style="plate", steam=True)),
    _pr("pr_thai_talisman_box", "กล่องเก็บผ้ายันต์อาคม", ["horror", "thai", "occult"], 1.0, "weapon", dict(col=(148, 48, 44), acc=GOLD, style="chest")),
    _pr("pr_incense_urn", "กระถางธูปทองเหลืองควันฟุ้ง", ["horror", "thai", "temple"], 1.0, "food", dict(col=GOLD, acc=(196, 62, 52), style="bowl", steam=True)),
    _pr("pr_tarot_deck_box", "สำรับไพ่ทาโรต์ลึกลับ", ["horror", "occult", "mystery"], .85, "weapon", dict(col=(72, 44, 104), acc=GOLD, style="grimoire")),
    _pr("pr_ritual_chalice", "จอกเงินพิธีกรรมสีแดง", ["horror", "occult"], .8, "weapon", dict(col=(186, 192, 198), acc=(186, 36, 44), style="potion")),
    _pr("pr_ritual_dagger", "กริชเงินพิธีกรรมปราบผี", ["horror", "occult"], .75, "weapon", dict(col=(204, 212, 222), acc=GOLD, style="sword")),
    _pr("pr_silver_cross", "ไม้กางเขนเงินศักดิ์สิทธิ์", ["horror", "occult"], .75, "clue", dict(col=(214, 220, 228), acc=GOLD, style="cross")),
    _pr("pr_garlic_braid", "พวงกระเทียมกันแวมไพร์", ["horror", "vampire"], .85, "weapon", dict(col=(238, 232, 214), acc=(196, 178, 146), style="egg")),
    _pr("pr_wooden_stake", "ลิ่มไม้ปราบแวมไพร์", ["horror", "vampire"], .75, "weapon", dict(col=WOOD, acc=(148, 48, 48), style="sword")),
    _pr("pr_toxic_barrel", "ถังสารเคมีอันตรายรั่วไหล", ["horror", "scifi", "postapoc"], .85, "weapon", dict(col=(224, 186, 52), acc=(134, 236, 72), style="cauldron")),
    _pr("pr_gas_canister", "ถังน้ำมันสีแดงอันตราย", ["horror", "thriller"], .9, "clue", dict(col=(196, 48, 46), acc=GOLD, style="canister")),
    _pr("pr_security_badge", "บัตรประจำตัวนักสืบ", ["mystery", "police"], .85, "clue", dict(col=(48, 62, 92), acc=GOLD, style="polaroid")),
    _pr("pr_ransom_note", "จดหมายเรียกค่าไถ่ตัดแปะ", ["mystery", "crime"], .9, "clue", dict(col=CREAM, acc=(196, 48, 52), style="polaroid")),
    _pr("pr_fingerprint_kit", "กล่องผงปัดลายนิ้วมือ", ["mystery", "detective"], 1.1, "weapon", dict(col=(54, 58, 66), acc=(236, 206, 72), style="chest")),
    _pr("pr_detective_lamp", "โคมไฟตั้งโต๊ะนักสืบสีเขียว", ["mystery", "detective", "office"], .9, "clue", dict(col=(48, 124, 82), acc=GOLD, style="desk_lamp")),
    _pr("pr_typewriter_noir", "เครื่องพิมพ์ดีดนักสืบยุคเก่า", ["mystery", "retro", "office"], 1.2, "clue", dict(col=(52, 54, 60), acc=CREAM, style="typewriter")),
    _pr("pr_rotary_phone", "โทรศัพท์หมุนโบราณสีดำ", ["horror", "retro", "mystery"], 1.1, "clue", dict(col=(42, 44, 50), acc=CREAM, style="phone_rotary")),
    _pr("pr_red_hotline", "โทรศัพท์สายด่วนสีแดง", ["mystery", "thriller"], 1.1, "clue", dict(col=(206, 48, 52), acc=CREAM, style="phone_rotary")),
    _pr("pr_grandfather_clock_mini", "นาฬิกาตั้งโต๊ะโบราณหยุดเดิน", ["horror", "mystery"], .85, "weapon", dict(col=WOOD, acc=GOLD, style="grimoire")),
    _pr("pr_brass_key_ring", "พวงกุญแจห้องขังทองเหลือง", ["mystery", "prison"], .9, "clue", dict(col=GOLD, acc=DARK, style="magnify")),
    _pr("pr_poison_bottle", "ขวดยาพิษหัวกะโหลก", ["horror", "mystery"], .8, "weapon", dict(col=(118, 56, 152), acc=(142, 236, 98), style="potion")),
    _pr("pr_syringe_kit", "ชุดเข็มฉีดยานิติเวช", ["horror", "medical"], .85, "clue", dict(col=METAL, acc=(206, 52, 56), style="evidence_bag")),
    _pr("pr_body_chalk_tag", "ป้ายเลขจุดเกิดเหตุสีเหลือง", ["mystery", "crime"], .85, "clue", dict(col=(244, 206, 52), acc=DARK, style="polaroid")),
    _pr("pr_lantern_cracked", "ตะเกียงเจ้าพายุกระจกร้าว", ["horror", "night"], .8, "weapon", dict(col=(96, 82, 68), acc=(246, 198, 86), style="potion")),
    _pr("pr_cemetery_shovel", "พลั่วขุดดินเปื้อนโคลน", ["horror", "village"], .75, "weapon", dict(col=(112, 116, 122), acc=WOOD, style="staff")),
    _pr("pr_handcuffs_steel", "กุญแจมือเหล็กตำรวจ", ["mystery", "police"], 1.0, "clue", dict(col=(168, 174, 182), acc=DARK, style="shackles")),
    _pr("pr_police_siren_light", "ไฟไซเรนรถตำรวจหมุนวาบ", ["mystery", "police"], .85, "clue", dict(col=DARK, acc=(224, 52, 58), style="crystal_ball")),
    _pr("pr_night_vision_binoc", "กล้องส่องกลางคืนอินฟราเรด", ["mystery", "action"], 1.15, "tech", dict(col=(54, 62, 54), acc=(96, 246, 128), style="vr", glow_c=(96, 246, 128))),
    _pr("pr_cursed_doll_box", "กล่องตุ๊กตาโบราณเปิดแง้ม", ["horror", "mystery"], 1.0, "clue", dict(col=(142, 92, 102), acc=CREAM, style="voodoo")),
    _pr("pr_spirit_bell", "กระดิ่งทองเหลืองเรียกวิญญาณ", ["horror", "occult"], .8, "weapon", dict(col=GOLD, acc=WOOD, style="cauldron")),
    _pr("pr_old_ledger", "สมุดบัญชีลับคราบเก่า", ["mystery", "office"], .9, "weapon", dict(col=(88, 72, 56), acc=CREAM, style="grimoire")),
    _pr("pr_black_umbrella", "ร่มดำคันยาววันฝนตก", ["horror", "mystery", "noir"], .75, "weapon", dict(col=(36, 38, 44), acc=WOOD, style="staff")),
    _pr("pr_detective_briefcase", "กระเป๋าเอกสารนักสืบหนังน้ำตาล", ["mystery", "detective"], 1.0, "app", dict(col=(116, 76, 48), acc=GOLD, style="suitcase")),
    _pr("pr_time_bomb", "ระเบิดเวลาตัวเลขดิจิทัล", ["mystery", "action", "thriller"], 1.15, "clue", dict(col=(196, 52, 48), acc=(246, 212, 62), style="ekg")),
    _pr("pr_security_cam_prop", "กล้องวงจรปิดติดผนัง", ["mystery", "city", "modern"], 1.1, "tech", dict(col=(224, 228, 232), acc=(214, 48, 52), style="camera")),

    # ==================== 3. HISTORICAL, CULTURAL & ANCIENT ARTIFACTS (75) ====================
    _pr("pr_thai_daab", "ดาบไทยโค้งอยุธยา", ["period", "thai", "weapon"], .75, "weapon", dict(col=(196, 204, 214), acc=GOLD, style="daab")),
    _pr("pr_thai_ngao", "ง้าวศึกโบราณ", ["period", "thai", "weapon"], .75, "weapon", dict(col=(186, 194, 204), acc=(186, 48, 48), style="axe")),
    _pr("pr_kris_dagger", "กริชโบราณลายคด", ["period", "thai", "south", "weapon"], .75, "weapon", dict(col=(168, 174, 182), acc=GOLD, style="daab")),
    _pr("pr_katana_blade", "ดาบคาตานะญี่ปุ่น", ["period", "japan", "weapon"], .75, "weapon", dict(col=(214, 222, 232), acc=(48, 52, 62), style="daab")),
    _pr("pr_medieval_longsword", "ดาบยาวอัศวินยุคกลาง", ["period", "medieval", "weapon"], .75, "weapon", dict(col=(198, 204, 214), acc=GOLD, style="sword")),
    _pr("pr_viking_battleaxe", "ขวานศึกไวกิ้งสองคม", ["period", "viking", "weapon"], .85, "weapon", dict(col=(162, 168, 178), acc=(196, 158, 76), style="axe")),
    _pr("pr_war_hammer", "ค้อนศึกเหล็กกล้า", ["period", "medieval", "weapon"], .85, "weapon", dict(col=(128, 134, 142), acc=GOLD, style="axe")),
    _pr("pr_longbow_wood", "คันธนูยาวพร้อมลูกศร", ["period", "medieval", "weapon"], .85, "weapon", dict(col=WOOD, acc=(206, 52, 48), style="bow")),
    _pr("pr_recurve_bow", "ธนูโค้งมองโกล", ["period", "asia", "weapon"], .85, "weapon", dict(col=(156, 114, 66), acc=GOLD, style="bow")),
    _pr("pr_kite_shield", "โล่ทรงว่าวอัศวิน", ["period", "medieval", "shield"], .85, "weapon", dict(col=(176, 48, 48), acc=GOLD, style="shield")),
    _pr("pr_roman_shield", "โล่กองทัพโรมันสีแดงทอง", ["period", "roman", "shield"], .85, "weapon", dict(col=(186, 42, 46), acc=(236, 196, 72), style="shield")),
    _pr("pr_viking_shield", "โล่ไม้ไวกิ้งคาดฟ้า", ["period", "viking", "shield"], .85, "weapon", dict(col=(56, 114, 158), acc=CREAM, style="shield")),
    _pr("pr_iron_cannon", "ปืนใหญ่โบราณบนล้อไม้", ["period", "pirate", "war"], 1.3, "weapon", dict(col=(58, 62, 68), acc=GOLD, style="cannon")),
    _pr("pr_pirate_cutlass", "ดาบโจรสลัดด้ามทอง", ["period", "pirate", "weapon"], .75, "weapon", dict(col=(196, 204, 212), acc=GOLD, style="daab")),
    _pr("pr_royal_rapier", "ดาบเรเปียร์ทหารเสือ", ["period", "europe", "weapon"], .75, "weapon", dict(col=(218, 224, 232), acc=GOLD, style="sword")),
    _pr("pr_ranat_ek", "ระนาดเอกดนตรีไทย", ["period", "thai", "music"], 1.35, "weapon", dict(col=(148, 92, 52), acc=(234, 208, 146), style="ranat")),
    _pr("pr_thai_khim", "ขิมไทยเครื่องสายโบราณ", ["period", "thai", "music"], 1.35, "weapon", dict(col=(168, 108, 58), acc=GOLD, style="ranat")),
    _pr("pr_klong_yao", "กลองยาวไทยพวงมาลัย", ["period", "thai", "music"], .85, "app", dict(col=(176, 52, 48), acc=GOLD, style="guitar")),
    _pr("pr_khon_yak_mask", "หัวโขนยักษ์ปิดทอง", ["period", "thai", "art"], .9, "weapon", dict(col=(62, 128, 76), acc=GOLD, style="mask")),
    _pr("pr_khon_hanuman_mask", "หัวโขนหนุมานสีขาว", ["period", "thai", "art"], .9, "weapon", dict(col=(242, 240, 234), acc=GOLD, style="mask")),
    _pr("pr_japanese_noh_mask", "หน้ากากละครโนห์ญี่ปุ่น", ["period", "japan", "art"], .9, "weapon", dict(col=(240, 234, 222), acc=(196, 52, 56), style="mask")),
    _pr("pr_benjarong_jar", "โถเบญจรงค์ลายไทย", ["period", "thai", "art"], .85, "weapon", dict(col=(48, 96, 168), acc=GOLD, style="potion")),
    _pr("pr_celadon_vase", "แจกันสังคโลกสุโขทัย", ["period", "thai", "art"], .85, "weapon", dict(col=(136, 178, 156), acc=(96, 134, 114), style="potion")),
    _pr("pr_ming_vase", "แจกันลายครามราชวงศ์หมิง", ["period", "china", "art"], .85, "weapon", dict(col=(242, 244, 246), acc=(52, 92, 178), style="potion")),
    _pr("pr_greek_amphora", "ไหดินเผากรีกโบราณ", ["period", "greek", "art"], .85, "weapon", dict(col=(186, 102, 62), acc=(42, 36, 34), style="potion")),
    _pr("pr_treasure_chest_gold", "หีบสมบัติโจรสลัดเต็มทอง", ["period", "pirate", "fantasy"], 1.1, "weapon", dict(col=WOOD, acc=GOLD, style="chest")),
    _pr("pr_royal_crown_pillow", "มงกุฎกษัตริย์บนหมอนกำมะหยี่", ["period", "royal"], 1.0, "weapon", dict(col=(176, 42, 48), acc=GOLD, style="mask")),
    _pr("pr_golden_chalice", "จอกทองคำประดับอัญมณี", ["period", "royal", "medieval"], .8, "weapon", dict(col=GOLD, acc=(206, 48, 56), style="cauldron")),
    _pr("pr_brass_astrolabe", "เครื่องวัดดาวแอสโทรแลบ", ["period", "science", "sea"], .9, "clue", dict(col=GOLD, acc=(148, 114, 52), style="magnify")),
    _pr("pr_brass_compass", "เข็มทิศเดินเรือโบราณ", ["period", "pirate", "sea"], .9, "clue", dict(col=GOLD, acc=(196, 52, 48), style="magnify")),
    _pr("pr_spyglass_brass", "กล้องส่องทางไกลทองเหลือง", ["period", "pirate", "sea"], .9, "weapon", dict(col=GOLD, acc=WOOD, style="staff")),
    _pr("pr_wax_scroll", "ม้วนราชโองการประทับครั่งแดง", ["period", "royal", "scholar"], .9, "weapon", dict(col=CREAM, acc=(196, 44, 48), style="grimoire")),
    _pr("pr_khoi_book", "สมุดข่อยพับโบราณไทย", ["period", "thai", "scholar"], 1.1, "weapon", dict(col=(52, 48, 46), acc=GOLD, style="grimoire")),
    _pr("pr_wooden_abacus", "ลูกคิดไม้จีนโบราณ", ["period", "china", "shop"], 1.25, "tech", dict(col=WOOD, acc=(178, 128, 72), style="keyboard")),
    _pr("pr_tea_pot_clay", "กาน้ำชาดินเผาจีน", ["period", "china", "food"], 1.0, "weapon", dict(col=(156, 86, 56), acc=(112, 62, 40), style="cauldron")),
    _pr("pr_japanese_tea_bowl", "ถ้วยชามัทฉะพิธีชงชา", ["period", "japan", "food"], 1.0, "food", dict(col=(58, 56, 60), acc=(118, 168, 86), style="bowl", steam=True)),
    _pr("pr_blacksmith_anvil", "ทั่งตีเหล็กช่างโบราณ", ["period", "medieval", "craft"], 1.25, "weapon", dict(col=(74, 78, 86), acc=(118, 124, 132), style="cannon")),
    _pr("pr_oak_barrel", "ถังไม้โอ๊คหมักไวน์", ["period", "medieval", "pirate"], .85, "weapon", dict(col=WOOD, acc=(84, 88, 96), style="cauldron")),
    _pr("pr_wooden_crate", "ลังไม้สินค้าท่าเรือโบราณ", ["period", "pirate", "shop"], 1.0, "weapon", dict(col=(156, 114, 72), acc=WOOD, style="chest")),
    _pr("pr_sand_hourglass", "นาฬิกาทรายกรอบทองเหลือง", ["period", "scholar", "magic"], .75, "weapon", dict(col=GOLD, acc=(232, 204, 146), style="potion")),
    _pr("pr_steampunk_gearbox", "กล่องเฟืองจักรกลไอน้ำ", ["period", "steampunk"], 1.0, "clue", dict(col=(156, 112, 62), acc=GOLD, style="safe")),
    _pr("pr_old_gramophone", "เครื่องเล่นแผ่นเสียงปากแตร", ["period", "retro", "music"], 1.1, "tech", dict(col=WOOD, acc=GOLD, style="turntable")),
    _pr("pr_kerosene_lamp", "ตะเกียงน้ำมันทองเหลือง", ["period", "retro", "night"], .8, "clue", dict(col=GOLD, acc=(255, 214, 112), style="crystal_ball")),
    _pr("pr_quiver_full", "แล่งลูกธนูหนังสะพาย", ["period", "medieval", "weapon"], .75, "weapon", dict(col=(118, 78, 48), acc=(206, 54, 48), style="staff")),
    _pr("pr_war_horn", "แตรเขาสัตว์เป่าศึก", ["period", "viking", "music"], .85, "weapon", dict(col=CREAM, acc=GOLD, style="daab")),
    _pr("pr_medieval_lute", "พิณลูทนักกวี", ["period", "medieval", "music"], .75, "app", dict(col=(176, 118, 66), acc=CREAM, style="guitar")),
    _pr("pr_pipa_lute", "พิณผีผาจีนโบราณ", ["period", "china", "music"], .75, "app", dict(col=(186, 98, 58), acc=GOLD, style="guitar")),
    _pr("pr_taiko_drum", "กลองไทโกะศึกญี่ปุ่น", ["period", "japan", "music"], 1.1, "app", dict(col=(148, 52, 48), acc=CREAM, style="drumkit")),
    _pr("pr_paper_fan_red", "พัดจีบโบราณสีแดงทอง", ["period", "china", "japan"], 1.1, "clue", dict(col=(206, 52, 52), acc=GOLD, style="krathong")),
    _pr("pr_silk_bolt", "ม้วนผ้าไหมไทยลายทอง", ["period", "thai", "merchant"], .85, "clue", dict(col=(156, 56, 128), acc=GOLD, style="spool")),
    _pr("pr_spice_sack", "กระสอบเครื่องเทศเส้นทางสายไหม", ["period", "merchant", "desert"], .9, "weapon", dict(col=(196, 168, 118), acc=(206, 98, 48), style="egg")),
    _pr("pr_stone_tablet_egypt", "ศิลาจารึกอักษรเฮียโรกลิฟิก", ["period", "egypt", "ancient"], .9, "weapon", dict(col=(196, 174, 134), acc=(118, 92, 62), style="grimoire")),
    _pr("pr_ankh_gold", "สัญลักษณ์อังค์ทองคำอียิปต์", ["period", "egypt", "ancient"], .75, "weapon", dict(col=GOLD, acc=(62, 178, 176), style="staff", glow_c=(255, 226, 112))),
    _pr("pr_canopic_jar", "โถคาโนปิกอียิปต์โบราณ", ["period", "egypt", "ancient"], .8, "weapon", dict(col=(224, 206, 168), acc=GOLD, style="potion")),
    _pr("pr_jade_seal", "ตราหยกจักรพรรดิ", ["period", "china", "royal"], .9, "weapon", dict(col=(78, 168, 122), acc=GOLD, style="chest")),
    _pr("pr_roman_laurel", "ช่อมะกอกทองคำโรมัน", ["period", "roman", "royal"], 1.0, "clue", dict(col=GOLD, acc=(124, 178, 86), style="krathong")),
    _pr("pr_flintlock_pistol", "ปืนคาบศิลาโจรสลัด", ["period", "pirate", "weapon"], 1.2, "weapon", dict(col=WOOD, acc=GOLD, style="rifle")),
    _pr("pr_western_revolver", "ปืนลูกโม่คาวบอย", ["period", "western", "weapon"], 1.2, "weapon", dict(col=(136, 142, 152), acc=WOOD, style="rifle")),
    _pr("pr_cowboy_saddle", "อานม้าหนังคาวบอย", ["period", "western"], 1.1, "weapon", dict(col=(128, 82, 48), acc=GOLD, style="chest")),
    _pr("pr_gold_nugget_pan", "ถาดร่อนทองคำยุคตื่นทอง", ["period", "western"], 1.2, "food", dict(col=(118, 122, 128), acc=GOLD, style="plate")),
    _pr("pr_sheriff_wanted", "ใบประกาศจับคาวบอย", ["period", "western"], .9, "clue", dict(col=(224, 204, 164), acc=(96, 62, 42), style="polaroid")),
    _pr("pr_wooden_bucket_well", "ถังไม้ตักน้ำบ่อโบราณ", ["period", "village"], .9, "weapon", dict(col=WOOD, acc=(86, 92, 98), style="cauldron")),
    _pr("pr_bamboo_fish_trap", "ไซดักปลาไม้ไผ่ไทย", ["period", "thai", "village"], .9, "weapon", dict(col=(196, 168, 108), acc=WOOD, style="egg")),
    _pr("pr_thai_betel_set", "เชี่ยนหมากทองเหลืองโบราณ", ["period", "thai", "elder"], 1.1, "food", dict(col=GOLD, acc=(78, 134, 68), style="plate")),
    _pr("pr_brass_bell_temple", "ระฆังทองเหลืองวัดเก่า", ["period", "thai", "temple"], .85, "weapon", dict(col=GOLD, acc=(138, 104, 48), style="cauldron")),
    _pr("pr_inkwell_quill", "ขวดหมึกปากกาขนนก", ["period", "scholar", "europe"], .85, "weapon", dict(col=(48, 52, 68), acc=CREAM, style="potion")),
    _pr("pr_printing_block", "แม่พิมพ์ตัวอักษรไม้โบราณ", ["period", "craft"], 1.1, "clue", dict(col=WOOD, acc=DARK, style="ouija")),
    _pr("pr_carriage_lantern", "โคมรถม้าวิกตอเรีย", ["period", "victorian", "night"], .85, "clue", dict(col=(46, 48, 54), acc=(255, 212, 112), style="crystal_ball")),
    _pr("pr_pocket_watch", "นาฬิกาพกทองคำสายโซ่", ["period", "victorian", "mystery"], .9, "clue", dict(col=GOLD, acc=CREAM, style="magnify")),
    _pr("pr_wooden_spinning", "กงปั่นด้ายโบราณ", ["period", "village", "craft"], 1.1, "weapon", dict(col=WOOD, acc=CREAM, style="cannon")),
    _pr("pr_royal_umbrella_tier", "ฉัตรทองเก้าชั้นโบราณ", ["period", "thai", "royal"], .75, "weapon", dict(col=GOLD, acc=CREAM, style="staff")),
    _pr("pr_monk_alms_bowl", "บาตรพระสีดำพร้อมฝา", ["period", "thai", "temple"], .95, "weapon", dict(col=(46, 46, 52), acc=(196, 146, 56), style="cauldron")),
    _pr("pr_japanese_sake_set", "ชุดกาสาเกญี่ปุ่น", ["period", "japan", "food"], .9, "weapon", dict(col=(236, 234, 228), acc=(52, 82, 138), style="potion")),
    _pr("pr_brass_scale", "ตาชั่งทองเหลืองสองแขน", ["period", "court", "merchant"], 1.0, "clue", dict(col=GOLD, acc=WOOD, style="iv_stand")),
    _pr("pr_ship_anchor", "สมอเรือเหล็กขนาดใหญ่", ["period", "pirate", "sea"], .85, "weapon", dict(col=(78, 84, 92), acc=(118, 124, 132), style="axe")),

    # ==================== 4. SCI-FI GADGETS & FANTASY MAGIC ITEMS (75) ====================
    _pr("pr_laser_rifle", "ปืนไรเฟิลเลเซอร์สีฟ้า", ["scifi", "weapon", "space"], 1.35, "weapon", dict(col=(224, 230, 238), acc=(52, 92, 168), style="rifle", glow_c=(72, 232, 255))),
    _pr("pr_plasma_rifle", "ปืนพลาสมาสีเขียวนีออน", ["scifi", "weapon", "cyberpunk"], 1.35, "weapon", dict(col=(52, 56, 66), acc=(96, 242, 134), style="rifle", glow_c=(96, 246, 134))),
    _pr("pr_railgun_heavy", "ปืนเรลกันพลังงานสูง", ["scifi", "weapon", "space"], 1.4, "weapon", dict(col=(74, 82, 94), acc=(236, 128, 48), style="rifle", glow_c=(248, 168, 62))),
    _pr("pr_energy_sword_blue", "ดาบแสงเลเซอร์สีฟ้า", ["scifi", "weapon", "space"], .75, "weapon", dict(col=(118, 232, 255), acc=METAL, style="sword", glow_c=(72, 214, 255))),
    _pr("pr_energy_sword_red", "ดาบแสงเลเซอร์สีแดง", ["scifi", "weapon", "villain"], .75, "weapon", dict(col=(246, 72, 78), acc=DARK, style="sword", glow_c=(246, 62, 68))),
    _pr("pr_energy_sword_green", "ดาบแสงเลเซอร์สีเขียว", ["scifi", "weapon"], .75, "weapon", dict(col=(112, 246, 146), acc=GOLD, style="sword", glow_c=(96, 242, 134))),
    _pr("pr_gravity_hammer", "ค้อนแรงโน้มถ่วงไซไฟ", ["scifi", "weapon"], .85, "weapon", dict(col=(68, 76, 92), acc=(168, 92, 246), style="axe", glow_c=(186, 108, 255))),
    _pr("pr_energy_shield", "โล่พลังงานพลาสมา", ["scifi", "shield", "space"], .85, "weapon", dict(col=(72, 198, 242), acc=(196, 246, 255), style="shield", glow_c=(92, 232, 255))),
    _pr("pr_holo_projector", "เครื่องฉายโฮโลแกรม 3 มิติ", ["scifi", "tech", "space"], 1.0, "weapon", dict(col=(72, 78, 88), acc=(92, 232, 252), style="holo_proj", glow_c=(72, 224, 252))),
    _pr("pr_holo_starmap", "แผนที่ดาวโฮโลแกรมสีทอง", ["scifi", "space"], 1.0, "weapon", dict(col=(58, 62, 74), acc=(246, 206, 86), style="holo_proj", glow_c=(248, 212, 92))),
    _pr("pr_cryo_pod_blue", "แคปซูลแช่แข็งอวกาศ", ["scifi", "space", "lab"], .85, "weapon", dict(col=(196, 204, 214), acc=(62, 118, 176), style="cryo_pod", glow_c=(118, 228, 252))),
    _pr("pr_bio_chamber", "หลอดเพาะเลี้ยงชีวภาพสีเขียว", ["scifi", "lab", "horror"], .85, "weapon", dict(col=(84, 92, 102), acc=(52, 62, 72), style="cryo_pod", glow_c=(118, 244, 134))),
    _pr("pr_fusion_core", "แกนเตาปฏิกรณ์ฟิวชัน", ["scifi", "space", "tech"], .85, "weapon", dict(col=(78, 86, 98), acc=(236, 174, 58), style="cryo_pod", glow_c=(248, 206, 72))),
    _pr("pr_cyberdeck", "ไซเบอร์เด็คเครื่องเจาะระบบ", ["scifi", "cyberpunk", "tech"], 1.25, "tech", dict(col=(42, 46, 56), acc=(244, 88, 196), style="keyboard")),
    _pr("pr_antimatter_cell", "หลอดบรรจุปฏิสสารสีม่วง", ["scifi", "space", "lab"], .8, "weapon", dict(col=(156, 78, 236), acc=METAL, style="potion", glow_c=(186, 102, 255))),
    _pr("pr_warp_coil", "ขดลวดเครื่องวาร์ปอวกาศ", ["scifi", "space", "tech"], .85, "clue", dict(col=(82, 92, 108), acc=(92, 232, 248), style="crystal_ball")),
    _pr("pr_nano_medkit", "กล่องยานาโนรักษาทันที", ["scifi", "medical"], 1.0, "app", dict(col=(236, 242, 248), acc=(72, 228, 168), style="suitcase")),
    _pr("pr_alien_cube", "ลูกบาศก์อารยธรรมต่างดาว", ["scifi", "alien", "mystery"], .95, "clue", dict(col=(56, 62, 76), acc=(112, 246, 212), style="safe")),
    _pr("pr_data_crystal", "ผลึกบันทึกข้อมูลควอนตัม", ["scifi", "space", "tech"], .8, "weapon", dict(col=(82, 214, 246), acc=(196, 248, 255), style="egg", glow_c=(92, 232, 255))),
    _pr("pr_jetpack_unit", "เครื่องไอพ่นเจ็ตแพ็กตั้งพื้น", ["scifi", "space", "action"], .95, "app", dict(col=(206, 72, 58), acc=(236, 206, 86), style="suitcase")),
    _pr("pr_space_helmet_prop", "หมวกนักบินอวกาศวางตั้ง", ["scifi", "space"], .9, "clue", dict(col=(232, 236, 242), acc=(236, 162, 58), style="crystal_ball")),
    _pr("pr_cyber_terminal", "จอควบคุมสถานีอวกาศ", ["scifi", "space", "lab"], 1.3, "tech", dict(col=(56, 64, 78), acc=(72, 224, 246), style="monitor", glow_c=(72, 224, 246))),
    _pr("pr_dna_tube", "หลอดเกลียวดีเอ็นเอเรืองแสง", ["scifi", "lab"], .8, "weapon", dict(col=(186, 206, 222), acc=(72, 228, 178), style="cryo_pod", glow_c=(92, 246, 186))),
    _pr("pr_teleport_pad", "แท่นวาร์ปเทเลพอร์ต", ["scifi", "space", "tech"], 1.2, "weapon", dict(col=(82, 92, 106), acc=(92, 224, 252), style="holo_proj", glow_c=(92, 224, 252))),
    _pr("pr_emp_grenade", "ระเบิดแม่เหล็กไฟฟ้า EMP", ["scifi", "weapon", "cyberpunk"], .85, "weapon", dict(col=(56, 64, 78), acc=(72, 224, 248), style="egg", glow_c=(72, 224, 248))),
    _pr("pr_cyber_visor_prop", "แว่นไวเซอร์ไซเบอร์พังก์", ["scifi", "cyberpunk"], 1.15, "tech", dict(col=(42, 44, 54), acc=(244, 78, 186), style="vr", glow_c=(244, 78, 186))),
    _pr("pr_neon_vending", "ตู้กดเครื่องดื่มไซเบอร์พังก์", ["scifi", "cyberpunk", "city"], .85, "tech", dict(col=(46, 38, 68), acc=(244, 88, 196), style="arcade", glow_c=(72, 236, 248))),
    _pr("pr_solar_cell_pack", "แบตเตอรี่พลังงานสุริยะ", ["scifi", "tech"], 1.0, "clue", dict(col=(48, 86, 152), acc=(246, 206, 62), style="safe")),
    _pr("pr_bot_charging_dock", "แท่นชาร์จหุ่นยนต์", ["scifi", "robot", "tech"], 1.0, "app", dict(col=(72, 82, 96), acc=(92, 236, 168), style="espresso")),
    _pr("pr_hover_board", "โฮเวอร์บอร์ดลอยตัวนีออน", ["scifi", "cyberpunk", "sport"], 1.2, "app", dict(col=(236, 78, 168), acc=(72, 236, 248), style="scooter")),
    _pr("pr_fire_staff", "คทาเวทมนตร์อัคคี", ["fantasy", "magic", "weapon"], .75, "weapon", dict(col=WOOD, acc=(246, 128, 42), style="staff", glow_c=(255, 168, 52))),
    _pr("pr_ice_staff", "คทาผลึกน้ำแข็งนิรันดร์", ["fantasy", "magic", "weapon"], .75, "weapon", dict(col=(156, 196, 224), acc=(196, 244, 255), style="staff", glow_c=(134, 228, 255))),
    _pr("pr_nature_staff", "คทาไม้ดรูอิดมรกต", ["fantasy", "magic", "nature"], .75, "weapon", dict(col=(118, 82, 52), acc=(96, 224, 118), style="staff", glow_c=(118, 244, 134))),
    _pr("pr_dark_staff", "คทาเนโครแมนเซอร์สีม่วง", ["fantasy", "magic", "villain"], .75, "weapon", dict(col=(48, 42, 56), acc=(178, 72, 236), style="staff", glow_c=(196, 92, 255))),
    _pr("pr_holy_staff", "คทานักบวชแสงศักดิ์สิทธิ์", ["fantasy", "magic", "healer"], .75, "weapon", dict(col=GOLD, acc=(255, 246, 186), style="staff", glow_c=(255, 236, 142))),
    _pr("pr_fairy_wand", "ไม้กายสิทธิ์นางฟ้าดาวทอง", ["fantasy", "magic", "cute"], .75, "weapon", dict(col=(244, 178, 206), acc=GOLD, style="staff", glow_c=(255, 224, 128))),
    _pr("pr_grimoire_fire", "คัมภีร์เวทมนตร์อัคคี", ["fantasy", "magic", "book"], .9, "weapon", dict(col=(168, 42, 42), acc=GOLD, style="grimoire", glow_c=(248, 142, 52))),
    _pr("pr_grimoire_ice", "คัมภีร์เวทมนตร์เหมันต์", ["fantasy", "magic", "book"], .9, "weapon", dict(col=(52, 108, 178), acc=(196, 242, 255), style="grimoire", glow_c=(134, 224, 255))),
    _pr("pr_grimoire_arcane", "คัมภีร์อักขระโบราณสีม่วง", ["fantasy", "magic", "book"], .9, "weapon", dict(col=(86, 46, 128), acc=GOLD, style="grimoire", glow_c=(196, 128, 255))),
    _pr("pr_grimoire_nature", "คัมภีร์สมุนไพรวิเศษ", ["fantasy", "magic", "nature"], .9, "weapon", dict(col=(58, 122, 68), acc=GOLD, style="grimoire")),
    _pr("pr_health_potion", "ขวดยาฟื้นพลังชีวิตสีแดง", ["fantasy", "magic", "potion"], .8, "weapon", dict(col=(218, 48, 56), acc=GLASS, style="potion", glow_c=(246, 92, 96))),
    _pr("pr_mana_potion", "ขวดยาฟื้นมานาสีฟ้า", ["fantasy", "magic", "potion"], .8, "weapon", dict(col=(52, 136, 232), acc=GLASS, style="potion", glow_c=(92, 186, 255))),
    _pr("pr_stamina_potion", "ขวดยาเพิ่มความเร็วสีเขียว", ["fantasy", "magic", "potion"], .8, "weapon", dict(col=(62, 192, 98), acc=GLASS, style="potion", glow_c=(112, 244, 142))),
    _pr("pr_gold_elixir", "น้ำอมฤตสีทองหายาก", ["fantasy", "magic", "potion"], .8, "weapon", dict(col=(244, 198, 56), acc=GLASS, style="potion", glow_c=(255, 224, 112))),
    _pr("pr_love_potion", "ยาเสน่ห์สีชมพูระยิบ", ["fantasy", "magic", "potion"], .8, "weapon", dict(col=(238, 108, 176), acc=GLASS, style="potion", glow_c=(255, 156, 212))),
    _pr("pr_witch_cauldron", "หม้อต้มยาแม่มดเดือดปุดๆ", ["fantasy", "magic", "horror"], .95, "weapon", dict(col=(46, 48, 54), acc=(118, 236, 102), style="cauldron", glow_c=(118, 236, 102))),
    _pr("pr_alchemy_pot_purple", "หม้อปรุงยาเวทมนตร์สีม่วง", ["fantasy", "magic"], .95, "weapon", dict(col=(58, 54, 68), acc=(186, 102, 246), style="cauldron", glow_c=(186, 102, 246))),
    _pr("pr_dragon_egg_red", "ไข่มังกรไฟเกล็ดแดง", ["fantasy", "dragon"], .85, "weapon", dict(col=(178, 48, 46), acc=(246, 178, 56), style="egg", glow_c=(248, 128, 52))),
    _pr("pr_dragon_egg_blue", "ไข่มังกรน้ำแข็งเกล็ดฟ้า", ["fantasy", "dragon", "ice"], .85, "weapon", dict(col=(68, 148, 214), acc=(206, 244, 255), style="egg", glow_c=(134, 224, 255))),
    _pr("pr_dragon_egg_gold", "ไข่มังกรทองคำในตำนาน", ["fantasy", "dragon"], .85, "weapon", dict(col=GOLD, acc=(255, 244, 176), style="egg", glow_c=(255, 226, 112))),
    _pr("pr_excalibur_sword", "ดาบศักดิ์สิทธิ์เอ็กซ์คาลิเบอร์", ["fantasy", "weapon", "hero"], .75, "weapon", dict(col=(228, 238, 248), acc=GOLD, style="sword", glow_c=(255, 232, 134))),
    _pr("pr_demon_greatsword", "ดาบใหญ่ปีศาจเปลวแดง", ["fantasy", "weapon", "villain"], .75, "weapon", dict(col=(56, 48, 56), acc=(226, 52, 58), style="sword", glow_c=(236, 62, 62))),
    _pr("pr_frost_blade", "ดาบเหมันต์น้ำแข็ง", ["fantasy", "weapon", "ice"], .75, "weapon", dict(col=(142, 218, 248), acc=(224, 246, 255), style="sword", glow_c=(142, 228, 255))),
    _pr("pr_elven_bow", "คันธนูเอลฟ์สีทอง", ["fantasy", "weapon", "elf"], .85, "weapon", dict(col=GOLD, acc=(112, 236, 168), style="bow", glow_c=(142, 246, 186))),
    _pr("pr_paladin_shield", "โล่พาลาดินแสงสวรรค์", ["fantasy", "shield", "hero"], .85, "weapon", dict(col=(236, 240, 246), acc=GOLD, style="shield", glow_c=(255, 234, 146))),
    _pr("pr_dragon_shield", "โล่เกล็ดมังกรแดง", ["fantasy", "shield", "dragon"], .85, "weapon", dict(col=(176, 46, 44), acc=(246, 186, 62), style="shield")),
    _pr("pr_magic_lantern", "ตะเกียงภูตแสงวิเศษ", ["fantasy", "magic", "night"], .85, "clue", dict(col=GOLD, acc=(128, 246, 212), style="crystal_ball")),
    _pr("pr_rune_tablet", "แผ่นศิลาอักขระเวทมนตร์", ["fantasy", "magic", "ancient"], .9, "weapon", dict(col=(104, 110, 118), acc=(92, 224, 252), style="grimoire", glow_c=(92, 224, 252))),
    _pr("pr_genie_lamp", "ตะเกียงวิเศษจินนี่สีทอง", ["fantasy", "magic", "desert"], 1.25, "food", dict(col=GOLD, acc=(248, 224, 128), style="wok", steam=True)),
    _pr("pr_elven_harp", "พิณทองคำเอลฟ์", ["fantasy", "music", "elf"], .8, "app", dict(col=GOLD, acc=(244, 240, 224), style="guitar")),
    _pr("pr_crystal_crown", "มงกุฎคริสตัลราชินี", ["fantasy", "royal", "magic"], 1.0, "weapon", dict(col=(142, 214, 246), acc=(236, 248, 255), style="mask", glow_c=(156, 228, 255))),
    _pr("pr_cursed_ring_pedestal", "แหวนต้องคำสาปบนแท่น", ["fantasy", "magic", "villain"], .9, "clue", dict(col=GOLD, acc=(236, 78, 48), style="crystal_ball")),
    _pr("pr_phoenix_feather_jar", "โหลเก็บขนนกฟีนิกซ์", ["fantasy", "magic", "fire"], .8, "weapon", dict(col=(246, 134, 48), acc=(255, 218, 72), style="potion", glow_c=(255, 168, 62))),
    _pr("pr_magic_carpet_roll", "พรมวิเศษม้วนลายทอง", ["fantasy", "magic", "desert"], 1.15, "weapon", dict(col=(168, 44, 82), acc=GOLD, style="cannon")),
    _pr("pr_dwarven_axe", "ขวานคนแคระสลักรูน", ["fantasy", "weapon", "dwarf"], .85, "weapon", dict(col=(168, 176, 188), acc=GOLD, style="axe", glow_c=(248, 206, 86))),
    _pr("pr_mana_crystal_orb", "ลูกแก้วมานาบริสุทธิ์", ["fantasy", "magic"], .9, "clue", dict(col=GOLD, acc=(86, 218, 252), style="crystal_ball")),
    _pr("pr_mystic_compass", "เข็มทิศชี้ทางเวทมนตร์", ["fantasy", "adventure"], .9, "clue", dict(col=GOLD, acc=(128, 236, 214), style="magnify")),
    _pr("pr_golden_key_big", "กุญแจทองคำเปิดประตูดันเจี้ยน", ["fantasy", "adventure"], .75, "weapon", dict(col=GOLD, acc=(255, 234, 134), style="staff")),
    _pr("pr_portal_crystal", "แท่นคริสตัลเปิดประตูมิติ", ["fantasy", "scifi", "magic"], 1.0, "weapon", dict(col=(92, 68, 148), acc=(178, 128, 252), style="holo_proj", glow_c=(186, 128, 255))),
    _pr("pr_magic_chest_blue", "หีบสมบัติเวทมนตร์สีคราม", ["fantasy", "magic"], 1.1, "weapon", dict(col=(52, 86, 152), acc=(142, 232, 255), style="chest", glow_c=(118, 224, 255))),
    _pr("pr_star_globe", "ลูกโลกแผนที่กาแล็กซี", ["fantasy", "scifi", "space"], .9, "clue", dict(col=GOLD, acc=(62, 92, 186), style="crystal_ball")),
    _pr("pr_thunder_hammer", "ค้อนสายฟ้าเทพเจ้า", ["fantasy", "weapon", "lightning"], .85, "weapon", dict(col=(152, 162, 178), acc=(96, 218, 252), style="axe", glow_c=(118, 228, 255))),
    _pr("pr_enchanted_flute", "ขลุ่ยวิเศษสะกดสัตว์", ["fantasy", "music", "magic"], .75, "weapon", dict(col=(196, 168, 108), acc=GOLD, style="staff")),
    _pr("pr_spell_scroll_glow", "ม้วนคาถาเวทมนตร์เรืองแสง", ["fantasy", "magic"], .9, "weapon", dict(col=(238, 226, 196), acc=(96, 206, 248), style="grimoire", glow_c=(96, 206, 248))),
    _pr("pr_soul_lantern", "ตะเกียงดักวิญญาณสีเขียว", ["fantasy", "horror", "magic"], .85, "clue", dict(col=(52, 56, 64), acc=(118, 248, 168), style="crystal_ball")),
]

assert len(PROPS_300) == 300, f"Expected 300 props, got {len(PROPS_300)}"

_DISPATCH = {
    "food": _draw_food,
    "tech": _draw_tech,
    "app": _draw_appliance,
    "clue": _draw_clue,
    "weapon": _draw_weapon,
}


def install(prop):
    for pid, th, tags, aspect, fn_name, kw in PROPS_300:
        fn = _DISPATCH[fn_name]
        @prop(pid, th, tags, aspect)
        def _paint(c, P, t, k, _fn=fn, _kw=kw, _id=pid, **_):
            if prop_art(P, _id, t, **_kw):
                return
            _fn(c, P, t, **_kw)
