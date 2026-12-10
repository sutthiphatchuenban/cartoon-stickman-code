# -*- coding: utf-8 -*-
"""Expansion Pack: 300 genuinely distinct characters across 4 worlds:
- 75 Modern Thai & Urban Life
- 75 Horror, Mystery & Detective
- 75 Historical & Period (Thai, Asian, Global)
- 75 Sci-Fi & Fantasy

Includes bespoke custom headgear (`exp_head`), back gear (`exp_back`), and
front costume details (`exp_front`) so characters have unmistakable silhouettes
while preserving the canonical white round stickman head and unique facial identity.
"""
import math
from .core import mix, shade, glow, TAU

# ---------------------------------------------------------------- bespoke headgear (drawn in head space)
def draw_exp_head(c, P, s, L):
    kind = s.get("exp_head")
    if not kind:
        return
    col = s.get("exp_head_col", (72, 78, 92))
    acc = s.get("exp_acc_col", (226, 186, 78))
    if isinstance(col, str):
        col = (72, 78, 92)
    if isinstance(acc, str):
        acc = (226, 186, 78)

    if kind == "wizard_hat":
        P.ell(0, -.76, 1.48, .22, col, shade=.45)
        P.curve([(-.86, -.78), (-.46, -1.65), (.18, -2.08), (.42, -1.55), (.86, -.78)], col, shade=.5)
        P.poly([(-.84, -.78), (.84, -.78), (.74, -.96), (-.74, -.96)], acc)
        P.circ(.08, -1.36, .09, acc)
    elif kind == "witch_hat":
        P.ell(0, -.74, 1.54, .20, col, shade=.5)
        P.curve([(-.84, -.76), (-.32, -1.52), (-.62, -2.04), (.16, -1.64), (.82, -.76)], col, shade=.5)
        P.rect(-.82, -.92, 1.64, .16, acc, r=.04)
        P.rect(-.16, -.96, .32, .24, (236, 206, 110), r=.03)
    elif kind == "chada_crown":
        P.poly([(-.88, -.68), (-.78, -1.16), (-.42, -1.52), (0, -2.18), (.42, -1.52), (.78, -1.16), (.88, -.68)], acc, shade=.5)
        for y0, w0 in ((-.84, .76), (-1.12, .56), (-1.40, .36)):
            P.line([(-w0, y0), (w0, y0)], shade(acc, .58), .04)
        P.circ(0, -1.18, .09, (206, 52, 58))
        for side in (-1, 1):
            P.poly([(side * .86, -.72), (side * 1.10, -.36), (side * .94, -.12), (side * .82, -.44)], acc)
    elif kind == "samurai_kabuto":
        P.curve([(-1.02, -.54), (-1.12, -.96), (-.72, -1.32), (0, -1.40), (.72, -1.32), (1.12, -.96), (1.02, -.54)], col, shade=.55)
        P.poly([(-1.12, -.52), (-1.26, -.08), (-.92, -.02), (-.88, -.46)], shade(col, .78))
        P.poly([(1.12, -.52), (1.26, -.08), (.92, -.02), (.88, -.46)], shade(col, .78))
        P.curve([(-.12, -1.04), (-.84, -1.58), (-.54, -1.24), (0, -1.10), (.54, -1.24), (.84, -1.58), (.12, -1.04)], acc)
        P.circ(0, -1.06, .12, acc)
    elif kind == "viking_horn":
        P.curve([(-.96, -.64), (-.84, -1.24), (0, -1.42), (.84, -1.24), (.96, -.64)], col, shade=.5)
        P.rect(-.98, -.78, 1.96, .18, acc, r=.04)
        for side in (-1, 1):
            P.curve([(side * .84, -.94), (side * 1.38, -1.16), (side * 1.44, -1.62), (side * 1.16, -1.32), (side * .78, -1.12)], (236, 226, 204), shade=.4)
    elif kind == "space_helmet":
        P.circ(0, -.04, 1.24, (196, 224, 240), a=.36)
        P.circ(0, -.04, 1.24, None, col)
        P.rect(-1.08, .82, 2.16, .26, col, r=.1)
        P.line([(-.76, -.74), (-.34, -1.04), (.12, -1.08)], (245, 252, 255), .07, .65, smooth_=True)
        P.line([(1.12, -.56), (1.28, -1.18)], col, .05)
        P.circ(1.28, -1.22, .08, acc)
    elif kind == "cyber_visor":
        P.rect(-.98, -.74, 1.96, .18, col, r=.05)
        P.rect(-.92, -.16, 1.84, .34, acc, a=.72, r=.1)
        P.line([(-.86, -.02), (.86, -.02)], (255, 255, 255), .04, .75)
        for side in (-1, 1):
            P.rect(side * .92 - .10, -.26, .20, .44, col, r=.04)
    elif kind == "cowboy_hat":
        P.curve([(-1.54, -.72), (-.98, -.58), (0, -.64), (.98, -.58), (1.54, -.72), (1.16, -.86), (-1.16, -.86)], col, shade=.45)
        P.curve([(-.82, -.74), (-.68, -1.42), (-.22, -1.26), (.22, -1.26), (.68, -1.42), (.82, -.74)], col, shade=.5)
        P.rect(-.82, -.88, 1.64, .14, acc, r=.03)
    elif kind == "pirate_bicorne":
        P.curve([(-1.46, -.64), (-1.16, -1.32), (-.42, -1.56), (0, -1.46), (.42, -1.56), (1.16, -1.32), (1.46, -.64), (.82, -.78), (-.82, -.78)], col, shade=.55)
        P.line([(-1.38, -.68), (-.42, -1.48), (.42, -1.48), (1.38, -.68)], acc, .06, smooth_=True)
        P.circ(0, -1.08, .16, (242, 238, 226))
        P.line([(-.22, -.92), (.22, -1.22)], (242, 238, 226), .05)
        P.line([(.22, -.92), (-.22, -1.22)], (242, 238, 226), .05)
    elif kind == "plague_hat":
        P.ell(0, -.76, 1.42, .18, col, shade=.5)
        P.rect(-.76, -1.36, 1.52, .62, col, r=.08, shade=.45)
        P.rect(-.76, -.92, 1.52, .16, acc)
        P.poly([(0, .14), (1.06, .42), (0, .50)], (224, 218, 202))
    elif kind == "detective_trilby":
        P.ell(0, -.74, 1.38, .18, col, shade=.5)
        P.curve([(-.84, -.76), (-.74, -1.34), (-.18, -1.24), (.18, -1.24), (.74, -1.34), (.84, -.76)], col, shade=.45)
        P.rect(-.82, -.92, 1.64, .16, acc)
    elif kind == "pharaoh_nemes":
        P.curve([(-1.04, -.64), (-.84, -1.32), (0, -1.42), (.84, -1.32), (1.04, -.64), (1.34, .62), (.88, .72), (.82, -.48), (-.82, -.48), (-.88, .72), (-1.34, .62)], acc, shade=.4)
        for y0 in (-1.12, -.88, -.64, -.26, .08, .40):
            P.line([(-1.02 if y0 > -.5 else -.82, y0), (-0.84 if y0 > -.5 else .82, y0)], col, .07)
            if y0 > -.5:
                P.line([(.84, y0), (1.02, y0)], col, .07)
        P.circ(0, -.96, .12, (206, 62, 54))
    elif kind == "roman_galea":
        P.curve([(-.96, -.58), (-.92, -1.22), (0, -1.38), (.92, -1.22), (.96, -.58)], col, shade=.55)
        P.curve([(-.16, -1.32), (-.32, -1.94), (.22, -2.02), (.68, -1.78), (.86, -1.26), (.22, -1.34)], acc, shade=.45)
        P.rect(-1.02, -.72, 2.04, .14, shade(col, .75), r=.03)
    elif kind == "elf_circlet":
        for side in (-1, 1):
            P.poly([(side * .92, -.04), (side * 1.48, -.28), (side * .96, .22)], (255, 255, 255))
        P.line([(-.94, -.58), (0, -.76), (.94, -.58)], acc, .07, smooth_=True)
        P.poly([(0, -.88), (.12, -.68), (0, -.52), (-.12, -.68)], (92, 212, 186))
    elif kind == "demon_horns":
        for side in (-1, 1):
            P.curve([(side * .48, -.78), (side * .98, -1.16), (side * .88, -1.78), (side * .64, -1.32), (side * .28, -.88)], col, shade=.5)
    elif kind == "angel_halo":
        glow(c, 0, -1.34, .82, acc, .35)
        P.ell(0, -1.34, .74, .16, None, acc)
        P.ell(0, -1.34, .68, .12, None, (255, 250, 210))
    elif kind == "cat_headphones":
        P.line([(-1.06, -.10), (-.96, -.88), (0, -1.18), (.96, -.88), (1.06, -.10)], col, .11, smooth_=True)
        for side in (-1, 1):
            P.ell(side * 1.06, .02, .18, .32, col)
            P.ell(side * 1.08, .02, .10, .20, acc)
            P.poly([(side * .44, -1.04), (side * .74, -1.56), (side * .86, -.96)], col)
            P.poly([(side * .54, -1.08), (side * .72, -1.40), (side * .78, -1.02)], acc)
    elif kind == "vr_headset":
        P.line([(-1.04, -.04), (1.04, -.04)], (44, 46, 52), .14)
        P.rect(-.94, -.26, 1.88, .52, col, r=.14, shade=.45)
        P.rect(-.78, -.16, 1.56, .30, (36, 40, 48), r=.08)
        P.line([(-.62, -.02), (.62, -.02)], acc, .05)
    elif kind == "top_hat":
        P.ell(0, -.76, 1.38, .16, col, shade=.5)
        P.poly([(-.78, -.78), (-.86, -1.86), (.86, -1.86), (.78, -.78)], col, shade=.5)
        P.rect(-.79, -.98, 1.58, .20, acc)
    elif kind == "bowler_hat":
        P.ell(0, -.74, 1.32, .16, col, shade=.5)
        P.curve([(-.88, -.76), (-.82, -1.36), (0, -1.54), (.82, -1.36), (.88, -.76)], col, shade=.5)
        P.rect(-.86, -.88, 1.72, .12, acc)
    elif kind == "jester_hat":
        for side in (-1, 1):
            P.curve([(0, -.82), (side * .64, -1.52), (side * 1.46, -1.14), (side * .92, -.74)], col if side < 0 else acc, shade=.4)
            P.circ(side * 1.48, -1.12, .11, (242, 206, 84))
        P.curve([(-.42, -.82), (0, -1.68), (.42, -.82)], acc)
        P.circ(0, -1.70, .11, (242, 206, 84))
    elif kind == "ninja_hood":
        P.curve([(-1.02, -.54), (-.94, -1.14), (0, -1.24), (.94, -1.14), (1.02, -.54)], col, shade=.45)
        P.rect(-1.02, -.76, 2.04, .20, acc, r=.04)
        P.rect(-.34, -.74, .68, .16, (186, 194, 204), r=.03)
        P.poly([(1.0, -.68), (1.58, -.42), (1.46, -.20), (.96, -.54)], acc)
    elif kind == "diving_helmet":
        P.circ(0, -.04, 1.24, col, shade=.5)
        P.circ(0, .02, .68, (148, 206, 224), shade=.3)
        P.line([(-.66, .02), (.66, .02)], acc, .05)
        P.line([(0, -.64), (0, .68)], acc, .05)
        P.rect(-1.06, .88, 2.12, .24, shade(col, .78), r=.08)
    elif kind == "tiara_royal":
        P.poly([(-.72, -.76), (-.54, -1.18), (-.26, -.96), (0, -1.38), (.26, -.96), (.54, -1.18), (.72, -.76)], acc, shade=.45)
        P.circ(0, -1.06, .09, (218, 66, 98))
        P.circ(-.44, -.94, .06, (94, 186, 232))
        P.circ(.44, -.94, .06, (94, 186, 232))
    elif kind == "feather_headdress":
        P.rect(-.96, -.82, 1.92, .18, acc, r=.04)
        for k in range(-4, 5):
            ang = k * .22
            P.poly([(k * .18, -.82), (k * .28 + math.sin(ang) * .4, -1.68 + abs(k) * .08), (k * .18 + .14, -.82)],
                   col if k % 2 == 0 else acc, shade=.35)
    elif kind == "gas_mask_hood":
        P.curve([(-1.04, -.52), (-.98, -1.16), (0, -1.26), (.98, -1.16), (1.04, -.52)], col, shade=.5)
        P.circ(0, .54, .32, (64, 68, 74))
        P.circ(-.42, .62, .18, acc)
        P.circ(.42, .62, .18, acc)
    elif kind == "wide_straw_samurai":
        P.curve([(-1.68, -.58), (0, -1.44), (1.68, -.58), (.92, -.46), (-.92, -.46)], col, shade=.5)
        for y0, w0 in ((-.84, 1.18), (-1.08, .72)):
            P.line([(-w0, y0), (w0, y0)], shade(col, .65), .035)
    elif kind == "military_beret":
        P.curve([(-1.06, -.66), (-1.18, -1.08), (-.26, -1.32), (.92, -1.14), (1.02, -.74)], col, shade=.45)
        P.rect(-.98, -.78, 1.94, .12, shade(col, .65), r=.03)
        P.circ(-.36, -.96, .11, acc)
    elif kind == "nurse_cross_cap":
        P.poly([(-.76, -.76), (-.92, -1.30), (0, -1.42), (.92, -1.30), (.76, -.76)], (246, 248, 250), shade=.3)
        P.rect(-.08, -1.24, .16, .34, (206, 48, 52), False)
        P.rect(-.18, -1.14, .36, .14, (206, 48, 52), False)
    elif kind == "clown_pom":
        P.poly([(-.66, -.76), (0, -1.86), (.66, -.76)], col, shade=.4)
        P.circ(0, -1.92, .18, acc)
        P.circ(0, .28, .20, (226, 48, 52))
    elif kind == "nun_veil":
        # Valak dark nun habit & white wimple band framing the face
        P.curve([(-1.26, 1.05), (-1.18, -.55), (-.92, -1.18), (0, -1.32), (.92, -1.18), (1.18, -.55), (1.26, 1.05),
                 (.96, .88), (.94, -.52), (.72, -.92), (-.72, -.92), (-.94, -.52), (-.96, .88)], col, shade=.5)
        P.line([(-.94, -.56), (0, -.84), (.94, -.56)], (242, 244, 242), .16, smooth_=True)
        P.line([(-.96, -.52), (-.94, .48)], (242, 244, 242), .11)
        P.line([(.96, -.52), (.94, .48)], (242, 244, 242), .11)
    elif kind == "wide_white_hat":
        # Hachishakusama wide eerie white sunhat with dark ribbon
        P.ell(0, -.76, 1.88, .24, col, shade=.35)
        P.curve([(-.88, -.78), (-.78, -1.42), (0, -1.52), (.78, -1.42), (.88, -.78)], col, shade=.35)
        P.rect(-.86, -.92, 1.72, .15, acc, r=.03)
    elif kind == "bride_veil":
        # Sheer ghostly bridal veil & wilted crown
        P.curve([(-1.28, .98), (-1.14, -.64), (-.68, -1.24), (0, -1.34), (.68, -1.24), (1.14, -.64), (1.28, .98),
                 (.98, .82), (.94, -.56), (0, -1.04), (-.94, -.56), (-.98, .82)], col, a=.74, shade=.3)
        P.line([(-.76, -.82), (0, -.98), (.76, -.82)], acc, .09, smooth_=True)
        for dx in (-.48, 0, .48):
            P.circ(dx, -.90 if dx else -.98, .12, (168, 42, 52) if dx == 0 else acc)
    elif kind == "chinese_phoenix_crown":
        # Ornate crimson & gold Chinese ghost bride crown with hanging red beads
        P.curve([(-.96, -.66), (-.82, -1.28), (0, -1.52), (.82, -1.28), (.96, -.66)], col, shade=.45)
        for dx, dy in ((-.62, -1.12), (0, -1.42), (.62, -1.12)):
            P.circ(dx, dy, .16, acc)
            P.circ(dx, dy, .08, (206, 36, 46))
        for side in (-1, 1):
            for k in range(3):
                P.line([(side * (.76 + k * .14), -.64), (side * (.82 + k * .16), .36 + k * .10)], (204, 38, 46), .045)
                P.circ(side * (.82 + k * .16), .38 + k * .10, .06, acc)
    elif kind == "antler_skull":
        # Sinister twisted bone antlers for Wendigo
        for side in (-1, 1):
            P.line([(side * .48, -.78), (side * 1.12, -1.38), (side * 1.48, -1.96)], col, .11, smooth_=True)
            P.line([(side * .92, -1.20), (side * .82, -1.82)], col, .08)
            P.line([(side * 1.18, -1.46), (side * 1.68, -1.52)], col, .07)
    elif kind == "jiangshi_hat":
        # Qing mandarin black cap with red silk top bead
        P.ell(0, -.76, 1.24, .18, col, shade=.5)
        P.curve([(-.92, -.78), (-.76, -1.38), (0, -1.52), (.76, -1.38), (.92, -.78)], col, shade=.5)
        P.circ(0, -1.56, .16, (206, 38, 46))
        P.rect(-.92, -.90, 1.84, .12, acc, r=.03)
    elif kind == "phi_takhon_mask":
        # Painted conical Thai Phi Ta Khon mask headdress
        P.poly([(-.96, -.66), (0, -2.26), (.96, -.66)], acc, shade=.45)
        P.line([(-.68, -1.12), (.68, -1.12)], col, .12)
        P.line([(-.42, -1.56), (.42, -1.56)], col, .10)
        P.poly([(-.08, -.02), (1.18, .22), (-.08, .38)], (206, 42, 42), shade=.35)
    elif kind == "pumpkin_head":
        # Flaming carved sinister jack-o'-lantern head (Headless Horseman)
        glow(c, 0, -.04, 1.52, (255, 138, 32), .45)
        P.ell(0, 0, 1.12, 1.02, col, shade=.5)
        for dx in (-.52, 0, .52):
            P.line([(dx, -.96), (dx * 1.1, .96)], shade(col, .65), .05, smooth_=True)
        P.poly([(-.12, -.98), (.06, -1.38), (.22, -1.26), (.12, -.96)], (72, 108, 48))
        # Glowing jagged eyes & grin
        for s in (-1, 1):
            P.poly([(s * .18, -.16), (s * .56, -.36), (s * .58, -.02)], (255, 224, 72))
        P.poly([(-.58, .34), (-.32, .56), (-.10, .38), (.10, .58), (.34, .38), (.58, .54), (.46, .74), (0, .82), (-.46, .72)], (255, 212, 58))
    elif kind == "mummy_wrap_head":
        # Criss-cross linen bandages over head with dangling strip
        for y0 in (-.82, -.56, .62, .84):
            P.line([(-.94, y0), (.94, y0 + .08)], col, .14)
        P.line([(-.86, -.74), (.82, -.46)], shade(col, .82), .10)
        P.curve([(1.02, -.52), (1.36, -.02), (1.24, .68), (1.06, .58), (1.14, -.02), (.96, -.44)], col, shade=.3)
    elif kind == "chada_antique":
        # Tall slender multi-tiered tarnished antique bronze-gold Thai Chada + crimson rosette flower & hanging tassel
        bronze = col   # tarnished dark bronze-gold (112, 80, 32)
        gold = acc     # antique gold filigree (178, 138, 56)
        dark_b = shade(bronze, .54)
        # Wispy loose dark hair strands framing cheekbones under the Chada
        for side in (-1, 1):
            P.line([(side * .92, -.52), (side * .96, .18), (side * .84, .68)], (22, 18, 22), .07, smooth_=True)
        # Beaded brow diadem band (กระบังหน้า) hugging forehead tightly
        P.curve([(-.96, -.50), (-.64, -.76), (0, -.84), (.64, -.76), (.96, -.50),
                 (.86, -.74), (0, -.98), (-.86, -.74)], bronze, shade=.55)
        for dx in (-.74, -.50, -.25, 0, .25, .50, .74):
            P.circ(dx, -.66 - (1 - abs(dx)) * .12, .052, gold, False)
        # Tall slender 4-tier tapering tarnished antique spire
        P.poly([(-.78, -.84), (-.66, -1.24), (.66, -1.24), (.78, -.84)], bronze, shade=.58)
        P.poly([(-.54, -1.24), (-.42, -1.66), (.42, -1.66), (.54, -1.24)], dark_b, shade=.55)
        P.poly([(-.36, -1.66), (-.22, -2.10), (.22, -2.10), (.36, -1.66)], bronze, shade=.58)
        P.poly([(-.16, -2.10), (0, -2.68), (.16, -2.10)], gold, shade=.55)
        # Engraved filigree rings & antique ruby jewel
        for y0, w0 in ((-1.04, .72), (-1.24, .64), (-1.46, .48), (-1.66, .40), (-1.88, .28), (-2.10, .18)):
            P.line([(-w0, y0), (w0, y0)], gold, .044)
        P.circ(0, -1.04, .085, (142, 24, 28))
        # Iconic crimson Thai flower rosette + hanging golden-red beaded tassel (อุบะ) on viewer's right ear
        P.ell(1.00, -.58, .22, .32, (148, 20, 26), shade=.45)
        P.ell(.96, -.60, .12, .20, (192, 38, 44), False)
        for k, dx in enumerate((.86, .97, 1.08)):
            ln = .66 + (k == 1) * .16
            P.line([(dx, -.28), (dx + .04, -.28 + ln)], gold, .044)
            P.circ(dx + .04, -.28 + ln, .052, (162, 26, 32))
        # Dark antique ear-scrolls (กรรเจียกจร)
        for side in (-1, 1):
            P.poly([(side * .88, -.58), (side * 1.04, -.24), (side * .90, .06), (side * .82, -.34)], dark_b)


# ---------------------------------------------------------------- bespoke back gear (drawn behind torso)
def draw_exp_back(c, P, A, s, t):
    kind = s.get("exp_back")
    if not kind:
        return
    col = s.get("exp_back_col", (92, 46, 54))
    acc = s.get("exp_acc_col", (226, 186, 78))
    if isinstance(col, str):
        col = (92, 46, 54)
    if isinstance(acc, str):
        acc = (226, 186, 78)
    sh, hem, leg, sw = A["sh"], A["hem"], A["leg"], A["sw"]
    tail = hem + leg * .62
    sway = math.sin(t * 2.2) * .12

    if kind == "cape_royal":
        P.poly([(-sw * .9, sh), (sw * .9, sh), (1.18 + sway, tail), (-1.18 + sway, tail)], col, shade=.5)
        P.line([(-1.14 + sway, tail - .08), (1.14 + sway, tail - .08)], acc, .09)
    elif kind == "cape_tattered":
        P.poly([(-sw * .85, sh), (sw * .85, sh), (1.12 + sway, tail - .12), (.64 + sway, tail + .14),
                (.18 + sway, tail - .18), (-.28 + sway, tail + .16), (-.74 + sway, tail - .14), (-1.12 + sway, tail + .08)], col, shade=.5)
    elif kind == "angel_wings":
        fl = math.sin(t * 3.0) * .12
        for side in (-1, 1):
            P.curve([(side * .28, sh + .18), (side * 1.48, sh - .68 + fl), (side * 1.98, sh + .18 + fl),
                     (side * 1.62, hem + .26 + fl), (side * .92, hem - .10), (side * .28, sh + .62)], col, shade=.35)
            for k in range(3):
                P.line([(side * (.68 + k * .28), sh + .04 + k * .14), (side * (1.36 + k * .14), sh + .42 + k * .18 + fl)], shade(col, .78), .04)
    elif kind == "demon_wings":
        fl = math.sin(t * 2.8) * .10
        for side in (-1, 1):
            P.poly([(side * .24, sh + .24), (side * 1.42, sh - .74 + fl), (side * 1.88, sh - .12 + fl),
                    (side * 1.38, sh + .48 + fl), (side * .98, hem + .14), (side * .56, sh + .68)], col, shade=.5)
            P.line([(side * .24, sh + .24), (side * 1.42, sh - .74 + fl), (side * 1.88, sh - .12 + fl)], shade(col, .5), .07)
    elif kind == "fairy_wings":
        fl = math.sin(t * 8.0) * .14
        for side in (-1, 1):
            P.ell(side * 1.12, sh - .08 + fl, .84, .44, col, a=.62)
            P.ell(side * .88, sh + .56 - fl * .5, .58, .32, acc, a=.58)
    elif kind == "jetpack_twin":
        for side in (-1, 1):
            P.rect(side * .64 - .24, sh - .14, .48, 1.38, col, r=.14, shade=.5)
            P.rect(side * .64 - .18, sh + 1.18, .36, .20, (66, 70, 78), r=.04)
            glow(c, side * .64, sh + 1.56, .42, acc, .42)
            P.poly([(side * .64 - .12, sh + 1.38), (side * .64, sh + 1.84 + math.sin(t * 18) * .14), (side * .64 + .12, sh + 1.38)], acc)
    elif kind == "sword_sheath_back":
        P.line([(-.96, sh - .48), (.86, hem + .44)], col, .15)
        P.line([(-.96, sh - .48), (-1.22, sh - .74)], acc, .11)
        P.line([(-1.08, sh - .30), (-.74, sh - .64)], acc, .09)
    elif kind == "twin_katana_back":
        for side in (-1, 1):
            P.line([(side * 1.06, sh - .52), (-side * .82, hem + .36)], col, .12)
            P.line([(side * 1.06, sh - .52), (side * 1.32, sh - .78)], acc, .09)
    elif kind == "quiver_arrows":
        P.poly([(.32, sh - .24), (.94, sh - .34), (.62, hem + .18), (.22, hem + .12)], col, shade=.45)
        for dx in (.44, .60, .76):
            P.line([(dx, sh - .30), (dx + .14, sh - .74)], (196, 168, 126), .05)
            P.poly([(dx + .08, sh - .68), (dx + .24, sh - .82), (dx + .18, sh - .58)], acc)
    elif kind == "guitar_back":
        P.line([(-.92, sh - .66), (.66, hem + .32)], (146, 98, 60), .12)
        P.ell(.66, hem + .18, .44, .54, col, shade=.45)
        P.circ(.66, hem + .16, .16, (44, 34, 28))
    elif kind == "delivery_box_pack":
        P.rect(-sw - .48, sh - .36, (sw + .48) * 2, 1.48, col, r=.12, shade=.45)
        P.rect(-sw - .32, sh - .12, (sw + .32) * 2, .32, acc, r=.04)
    elif kind == "oxygen_tank":
        for side in (-1, 1):
            P.rect(side * .56 - .22, sh - .24, .44, 1.42, col, r=.18, shade=.45)
            P.rect(side * .56 - .10, sh - .40, .20, .18, acc, r=.04)
    elif kind == "samurai_flag":
        P.line([(.76, hem + .20), (.76, sh - 1.56)], (98, 72, 48), .07)
        P.line([(.76, sh - 1.52), (1.76, sh - 1.52)], (98, 72, 48), .06)
        P.poly([(.78, sh - 1.50), (1.72 + sway, sh - 1.50), (1.70 + sway, sh - .18), (.78, sh - .18)], col, shade=.35)
        P.circ(1.24 + sway * .5, sh - .86, .24, acc)
    elif kind == "ghost_wisps":
        for k in range(4):
            ang = t * 1.8 + k * 1.57
            gx = math.cos(ang) * 1.15
            gy = sh + .45 + math.sin(ang * 1.3) * .55
            glow(c, gx, gy, .48, acc, .42)
            P.circ(gx, gy, .14, acc)
    elif kind == "shield_round_back":
        P.circ(0, sh + .62, .94, col, shade=.5)
        P.circ(0, sh + .62, .74, None, acc)
        P.circ(0, sh + .62, .22, acc)
    elif kind == "wizard_staff_back":
        P.line([(-.86, sh - .86), (.84, hem + .72)], (118, 78, 48), .11)
        glow(c, -.88, sh - .92, .46, acc, .45)
        P.circ(-.88, sh - .92, .20, acc)
    elif kind == "mechanical_arms":
        for side in (-1, 1):
            dy = math.sin(t * 2.4 + side) * .12
            P.line([(side * .52, sh + .28), (side * 1.38, sh - .26 + dy), (side * 1.72, sh + .18 + dy)], col, .12)
            P.circ(side * 1.38, sh - .26 + dy, .14, acc)
            P.circ(side * 1.72, sh + .18 + dy, .12, acc)
    elif kind == "paper_umbrella":
        P.circ(.68, sh - .32, 1.06, col, shade=.4)
        for k in range(8):
            a = k * TAU / 8
            P.line([(.68, sh - .32), (.68 + math.cos(a) * 1.02, sh - .32 + math.sin(a) * 1.02)], acc, .03)
        P.circ(.68, sh - .32, .14, acc)
    elif kind == "hiking_pack":
        P.rect(-sw - .42, sh - .54, (sw + .42) * 2, 1.72, col, r=.18, shade=.45)
        P.rect(-sw - .36, sh - .68, (sw + .36) * 2, .28, acc, r=.12)
    elif kind == "broom_back":
        P.line([(-.94, sh - .68), (.88, hem + .52)], (134, 92, 56), .09)
        P.poly([(.66, hem + .34), (1.28, hem + .84), (.82, hem + 1.06), (.48, hem + .58)], (210, 182, 108), shade=.4)
    elif kind == "cape_vampire":
        P.poly([(-sw * .9, sh), (-1.18, sh - .66), (1.18, sh - .66), (sw * .9, sh)], col, shade=.5)
        P.poly([(-sw * .85, sh), (sw * .85, sh), (1.26 + sway, tail), (-1.26 + sway, tail)], col, shade=.5)
        P.poly([(-sw * .75, sh + .04), (sw * .75, sh + .04), (.96 + sway, tail - .08), (-.96 + sway, tail - .08)], acc, shade=.35)
    elif kind == "halo_wheel":
        P.circ(0, sh - .12, 1.24, None, acc)
        for k in range(8):
            a = k * TAU / 8 + t * .4
            P.circ(math.cos(a) * 1.24, sh - .12 + math.sin(a) * 1.24, .10, acc)
    elif kind == "surfboard_back":
        P.ell(.72, sh + .28, .44, 1.52, col, shade=.4)
        P.line([(.72, sh - 1.18), (.72, sh + 1.72)], acc, .08)
    elif kind == "rifle_sling":
        P.line([(-1.02, sh - .52), (.92, hem + .48)], (62, 66, 72), .14)
        P.rect(-1.12, sh - .64, .32, .12, acc, r=.03)
    elif kind == "banana_leaves":
        # Lush eerie banana leaves fanning behind Nang Tani
        for side in (-1, 1):
            P.curve([(0, sh + .35), (side * 1.56, sh - .78 + sway), (side * 1.92, sh + .18 + sway),
                     (side * 1.24, hem + .22), (0, hem - .10)], col, shade=.45)
            P.line([(0, sh + .32), (side * 1.66, sh - .18 + sway)], acc, .06)
    elif kind == "krahang_baskets":
        # Twin bamboo winnowing baskets (กระด้ง) + wooden pestle behind Phi Krahang
        for side in (-1, 1):
            fl = math.sin(t * 3.8) * .12
            P.ell(side * 1.48, sh + .14 + fl, .86, .52, col, shade=.45)
            P.ell(side * 1.48, sh + .14 + fl, .66, .36, None, acc)
            for k in (-1, 0, 1):
                P.line([(side * 1.48 - .52, sh + .14 + fl + k * .14), (side * 1.48 + .52, sh + .14 + fl + k * .14)], acc, .04)
        P.line([(-.42, hem + 1.10), (.46, sh - .74)], (126, 86, 48), .14)
    elif kind == "slender_tentacles":
        # Six writhing pitch-black shadow tentacles sprouting from Slender Man
        for side in (-1, 1):
            for k in range(3):
                dy = math.sin(t * 2.6 + k * 1.4 + side) * .22
                y0 = sh + .16 + k * .32
                P.line([(side * .28, y0), (side * (1.28 + k * .18), y0 - .48 + dy), (side * (1.88 + k * .14), y0 - .12 - dy)],
                       (20, 20, 26), .11 - k * .018, smooth_=True)
    elif kind == "krasue_entrails":
        # Eerie glowing green spectral aura + floating phantom organs silhouette behind Krasue
        glow(c, 0, sh + .62, 1.52, (96, 255, 138), .36)
        for side in (-1, 1):
            P.ell(side * .78, sh + .42, .38, .54, (148, 34, 48), a=.72, shade=.4)
        for k in range(-2, 3):
            P.line([(k * .24, sh + .78), (k * .34 + sway, hem + .96)], (178, 46, 58), .07, .75, smooth_=True)
    elif kind == "reaper_scythe":
        # Giant Death Scythe slung across back
        P.line([(-1.12, sh - 1.18), (1.06, hem + 1.04)], (68, 52, 42), .11)
        P.curve([(-1.12, sh - 1.18), (.28, sh - 1.58), (1.42, sh - 1.02), (.68, sh - 1.12), (-.66, sh - .88)], (188, 196, 206), shade=.5)
    elif kind == "ghost_veil_long":
        # Billowing sheer translucent bridal / spectral veil
        P.curve([(-sw * .95, sh - .14), (sw * .95, sh - .14), (1.36 + sway, tail + .12),
                 (.42 + sway, tail - .12), (-.42 + sway, tail + .16), (-1.36 + sway, tail - .08)], col, a=.62, shade=.3)
    elif kind == "nang_ram_drape":
        # Wide stark vivid crimson-red straight vertical back cloth framing shoulders, arms & skirt (reference photo!)
        floor_y = hem + leg * .96
        P.poly([(-sw * 1.72, sh - .04), (sw * 1.72, sh - .04),
                (sw * 1.54 + sway * .25, floor_y), (-sw * 1.54 + sway * .25, floor_y)], col, shade=.45)
        # Deep crimson shadow folds along vertical flanks
        for side in (-1, 1):
            P.line([(side * sw * 1.48, sh), (side * sw * 1.36 + sway * .2, floor_y - .04)], shade(col, .52), .10)


# ---------------------------------------------------------------- bespoke front garment details
def draw_exp_front(c, P, A, s, view):
    kind = s.get("exp_front")
    if not kind or view != "front":
        return
    acc = s.get("exp_acc_col", (226, 186, 78))
    if isinstance(acc, str):
        acc = (226, 186, 78)
    sh, hem, sw = A["sh"], A["hem"], A["sw"]
    mid = (sh + hem) * .5

    if kind == "stethoscope":
        P.line([(-sw * .58, sh + .02), (-sw * .46, mid), (0, mid + .28), (sw * .46, mid), (sw * .58, sh + .02)], (48, 52, 58), .07, smooth_=True)
        P.circ(0, mid + .32, .14, (192, 198, 206))
    elif kind == "plate_armor":
        P.poly([(-sw * .92, sh), (sw * .92, sh), (sw * .72, hem - .10), (0, hem + .08), (-sw * .72, hem - .10)], (178, 186, 196), shade=.55)
        P.line([(0, sh + .08), (0, hem)], (92, 98, 108), .05)
        P.circ(0, sh + .44, .14, acc)
    elif kind == "kimono_obi":
        P.line([(-sw * .62, sh), (.12, mid)], acc, .09)
        P.line([(sw * .62, sh), (-sw * .42, hem - .12)], acc, .09)
        P.rect(-sw * .82, mid + .04, sw * 1.64, .42, acc, r=.04, shade=.4)
        P.line([(-sw * .82, mid + .25), (sw * .82, mid + .25)], (246, 240, 224), .06)
    elif kind == "thai_sabai_gold":
        P.poly([(-sw * .88, sh - .04), (-sw * .18, sh - .04), (sw * .92, hem + .08), (sw * .32, hem + .08)], acc, shade=.45)
        for k in range(3):
            u = .22 + k * .26
            P.circ(-sw * .52 + sw * 1.12 * u, sh + (hem - sh) * u, .07, (255, 244, 196))
    elif kind == "trench_lapels":
        P.poly([(-sw * .68, sh), (-sw * .16, sh + .56), (-sw * .56, sh + .62)], shade(acc, .7))
        P.poly([(sw * .68, sh), (sw * .16, sh + .56), (sw * .56, sh + .62)], shade(acc, .7))
        P.rect(-sw * .84, mid + .16, sw * 1.68, .18, acc, r=.03)
        P.rect(-.12, mid + .14, .24, .22, (216, 186, 98), r=.03)
    elif kind == "sheriff_badge":
        P.circ(sw * .42, sh + .38, .14, acc)
        P.rect(-sw * .84, hem - .24, sw * 1.68, .20, (108, 72, 46), r=.03)
        P.rect(-.14, hem - .26, .28, .24, acc, r=.03)
    elif kind == "priest_stole":
        for side in (-1, 1):
            P.rect(side * .38 - .12, sh, .24, hem - sh + .18, acc, r=.03)
            P.line([(side * .38 - .08, mid), (side * .38 + .08, mid)], (250, 236, 168), .05)
            P.line([(side * .38, mid - .10), (side * .38, mid + .12)], (250, 236, 168), .05)
    elif kind == "cyber_core":
        glow(c, 0, sh + .48, .44, acc, .42)
        P.poly([(0, sh + .24), (.24, sh + .48), (0, sh + .72), (-.24, sh + .48)], acc)
        P.line([(-sw * .74, sh + .28), (-.24, sh + .48)], acc, .05)
        P.line([(sw * .74, sh + .28), (.24, sh + .48)], acc, .05)
    elif kind == "pirate_sash":
        P.line([(-sw * .82, sh), (sw * .82, hem - .14)], (84, 56, 38), .14)
        P.rect(-sw * .84, hem - .34, sw * 1.68, .26, acc, r=.04)
    elif kind == "wizard_runes":
        P.line([(0, sh + .10), (0, hem + .08)], acc, .08)
        for y0 in (sh + .34, mid + .08, hem - .22):
            P.circ(0, y0, .09, acc)
    elif kind == "shaman_beads":
        for k in range(7):
            u = k / 6
            bx = -sw * .62 + sw * 1.24 * u
            by = sh + .10 + math.sin(u * math.pi) * .48
            P.circ(bx, by, .09, acc if k % 2 == 0 else (186, 62, 54))
    elif kind == "forensic_vest":
        P.rect(-sw * .82, sh + .12, sw * 1.64, .18, acc)
        P.rect(-sw * .82, mid + .18, sw * 1.64, .18, acc)
        P.rect(-sw * .56, sh + .42, .38, .26, (242, 244, 246), r=.03)
    elif kind == "camera_neck":
        P.line([(-sw * .46, sh), (0, mid), (sw * .46, sh)], (44, 46, 52), .05)
        P.rect(-.30, mid - .08, .60, .38, (54, 58, 66), r=.06)
        P.circ(0, mid + .12, .14, (142, 186, 212))
    elif kind == "whistle_lanyard":
        P.line([(-sw * .38, sh), (0, mid + .08), (sw * .38, sh)], acc, .05)
        P.ell(.06, mid + .14, .14, .09, (198, 204, 212))
    elif kind == "medal_ribbons":
        for k in range(3):
            P.rect(sw * .18 + k * .18, sh + .26, .14, .22, (206, 54, 54) if k == 0 else (acc if k == 1 else (58, 122, 196)))
        P.line([(-sw * .78, sh), (sw * .76, hem - .10)], acc, .11)
    elif kind == "chef_buttons":
        for side in (-1, 1):
            for y0 in (sh + .24, mid, hem - .24):
                P.circ(side * .24, y0, .06, (52, 54, 60))
        P.poly([(-sw * .44, sh), (0, sh + .24), (sw * .44, sh)], acc)
    elif kind == "ninja_scarf":
        P.rect(-sw * .86, sh - .08, sw * 1.72, .32, acc, r=.08)
        P.poly([(sw * .42, sh + .18), (sw * .98, mid + .32), (sw * .58, mid + .42)], acc)
    elif kind == "tool_belt":
        P.rect(-sw * .86, hem - .28, sw * 1.72, .22, (112, 74, 44), r=.04)
        for dx in (-.52, 0, .52):
            P.rect(dx - .14, hem - .14, .28, .28, acc, r=.04)
    elif kind == "crystal_pendant":
        P.line([(-sw * .42, sh), (0, sh + .42), (sw * .42, sh)], (218, 192, 118), .04)
        glow(c, 0, sh + .48, .34, acc, .42)
        P.poly([(0, sh + .28), (.16, sh + .48), (0, sh + .68), (-.16, sh + .48)], acc)
    elif kind == "royal_chain":
        P.line([(-sw * .68, sh + .04), (0, mid + .14), (sw * .68, sh + .04)], acc, .09, smooth_=True)
        P.circ(0, mid + .22, .16, acc)
    elif kind == "life_vest":
        for side in (-1, 1):
            P.rect(side * .44 - .34, sh + .04, .68, hem - sh - .12, acc, r=.10, shade=.4)
        P.rect(-sw * .84, mid + .04, sw * 1.68, .12, (42, 44, 50))
        P.rect(-sw * .84, mid + .28, sw * 1.68, .12, (42, 44, 50))
    elif kind == "guitar_strap":
        P.line([(-sw * .78, sh - .02), (sw * .78, hem - .04)], acc, .14)
    elif kind == "bandit_bandana":
        P.poly([(-sw * .76, sh - .06), (sw * .76, sh - .06), (0, sh + .56)], acc, shade=.4)
    elif kind == "gloves_neck":
        P.line([(-sw * .42, sh), (-sw * .42, mid)], (236, 232, 224), .05)
        P.line([(sw * .42, sh), (sw * .42, mid)], (236, 232, 224), .05)
        P.circ(-sw * .42, mid + .12, .22, acc)
        P.circ(sw * .42, mid + .12, .22, acc)
    elif kind == "blood_stain_dress":
        # Creepy dark crimson blood splatter & vertical streaks on chest/gown
        P.ell(-.14, sh + .42, .42, .32, (132, 16, 22), False, a=.82)
        P.ell(.22, mid + .18, .30, .24, (118, 14, 20), False, a=.78)
        for dx, ln in ((-.32, .72), (-.08, .92), (.18, .66), (.34, .48)):
            P.line([(dx, sh + .40), (dx + .02, sh + .40 + ln)], (146, 18, 24), .065, .82)
    elif kind == "cursed_talisman_chest":
        # Sacred yellow/red yantra cloth pinned over chest
        P.rect(-.32, sh + .18, .64, .88, (232, 198, 76), r=.03, shade=.3)
        for y0 in (sh + .34, sh + .56, sh + .78):
            P.line([(-.18, y0), (.18, y0)], (188, 28, 32), .05)
        P.line([(0, sh + .28), (0, sh + .92)], (188, 28, 32), .045)
    elif kind == "exposed_ribs":
        # Gaping dark bloody chest cavity showing white ribs
        P.ell(0, mid, .46, .58, (48, 12, 16))
        for k in range(4):
            y0 = sh + .26 + k * .22
            P.line([(-.34, y0), (.34, y0)], (228, 222, 206), .065, smooth_=True)
        P.line([(0, sh + .22), (0, hem - .10)], (142, 18, 24), .07)
    elif kind == "mummy_bandages":
        # Dusty crossed ancient mummy wrappings
        for k in range(5):
            y0 = sh + .14 + k * .26
            P.line([(-sw * .82, y0), (sw * .82, y0 + (.10 if k % 2 == 0 else -.10))], (184, 170, 136), .08)
    elif kind == "clown_ruff":
        # Scary ruffled Victorian clown collar + red pom-poms
        P.ell(0, sh + .12, sw * 1.15, .26, (218, 214, 204), shade=.4)
        for y0 in (sh + .48, mid + .14, hem - .22):
            P.circ(0, y0, .13, (186, 26, 32))
    elif kind == "nun_bib":
        # Stark white nun bib + dark metallic cross
        P.poly([(-sw * .78, sh), (sw * .78, sh), (sw * .56, mid + .18), (-sw * .56, mid + .18)], (236, 238, 236), shade=.3)
        P.line([(0, sh + .14), (0, mid + .42)], (186, 172, 108), .07)
        P.line([(-.20, mid + .14), (.20, mid + .14)], (186, 172, 108), .065)
    elif kind == "nang_ram_brocade":
        # Ornate Thai classical dancer costume matching reference photo:
        # 1) Broad flared scalloped shoulder capelet (กรองคอ) edged in dark emerald green + cream silk brocade bodice
        P.poly([(-sw * 1.44, sh + .02), (-sw * .78, sh - .10), (sw * .78, sh - .10), (sw * 1.44, sh + .02),
                (sw * .88, sh + .52), (sw * .72, hem + .02), (-sw * .72, hem + .02), (-sw * .88, sh + .52)],
               (216, 202, 170), shade=.44)
        # Dark emerald ruffled border tracing the flared top & wing shoulders
        P.line([(-sw * 1.44, sh + .02), (-sw * .78, sh - .10), (0, sh - .04), (sw * .78, sh - .10), (sw * 1.44, sh + .02)],
               (48, 88, 62), .13, smooth_=True)
        for side in (-1, 1):
            P.line([(side * sw * 1.42, sh + .04), (side * sw * .92, sh + .46)], (48, 88, 62), .09)
        # Rich crimson-red & antique-gold Thai diamond floral brocade across shoulders and torso
        for row, y0 in enumerate((sh + .16, sh + .42, sh + .68, sh + .94, sh + 1.18)):
            xs = (-.96, -.58, -.20, .20, .58, .96) if row == 0 else ((-.62, -.22, .22, .62) if row % 2 == 1 else (-.42, 0, .42))
            lim = sw * (1.26 if row == 0 else (1.0 - row * .06))
            for dx in xs:
                if abs(dx) < lim:
                    P.poly([(dx, y0 - .085), (dx + .075, y0), (dx, y0 + .085), (dx - .075, y0)], (176, 38, 32), False)
                    P.circ(dx, y0, .030, (212, 168, 62), False)
        # 2) Beaded emerald-and-gold antique neck collar (สร้อยคอ/กรองคอชั้นใน)
        P.line([(-sw * .62, sh - .06), (0, sh + .22), (sw * .62, sh - .06)], (52, 92, 66), .08, smooth_=True)
        for dx in (-.44, -.22, 0, .22, .44):
            P.circ(dx, sh + .08 + (1 - abs(dx)) * .10, .042, (198, 158, 64), False)
        # 3) Heavy antique dark-bronze diamond chest medallion (ทับทรวง) + dangling crimson/gold beads
        P.poly([(0, sh + .22), (.44, sh + .52), (0, sh + .84), (-.44, sh + .52)], (72, 46, 22), shade=.52)
        P.poly([(0, sh + .32), (.30, sh + .52), (0, sh + .74), (-.30, sh + .52)], (142, 102, 40), False)
        P.circ(0, sh + .52, .085, (124, 20, 26), False)
        for dx, ln in ((-.32, .32), (-.14, .42), (0, .48), (.14, .42), (.32, .32)):
            P.line([(dx, sh + .68), (dx, sh + .68 + ln)], (126, 90, 36), .030)
            P.circ(dx, sh + .68 + ln, .042, (158, 26, 32), False)
        # 4) Ornate antique dark-gold Thai waist belt + oval buckle (เข็มขัดหัวปั้นเหน่ง) + folded olive ชายพก pleat
        P.rect(-sw * .82, hem - .18, sw * 1.64, .22, (98, 70, 28), r=.03, shade=.48)
        P.ell(0, hem - .06, .30, .18, (146, 106, 42), shade=.45)
        P.ell(0, hem - .06, .15, .09, (68, 44, 18), False)
        P.poly([(-sw * .76, hem + .02), (-sw * .24, hem + .02), (-sw * .28, hem + .96), (-sw * .72, hem + .92)], (68, 70, 38), shade=.48)
        P.line([(-sw * .50, hem + .04), (-sw * .50, hem + .92)], (44, 46, 24), .04)
        # 5) Antique bronze wrist/arm cuffs (กำไล/พาหุรัด)
        for side in (-1, 1):
            P.rect(side * sw * 1.12 - .12, mid + .10, .24, .18, (108, 76, 30), r=.03)


# ---------------------------------------------------------------- 300 genuinely distinct characters
# Format: (id, thai_name, tags, spec_dict)
def _c(cid, th, tags, **spec):
    return (cid, th, tags, spec)


CHARACTERS_300 = [
    # ==================== 1. MODERN THAI & URBAN LIFE (75) ====================
    _c("mod_mookratha_chef", "พ่อครัวร้านหมูกระทะ", ["modern", "thai", "food"],
       build="chubby", hair="crew", hat="bandana", hat_col="red", top="tee", top_col="black", apron="maroon", bottom="shorts", bottom_col="navy", shoes="sandal", exp_front="chef_buttons", exp_acc_col=(226, 72, 62)),
    _c("mod_somtum_vendor", "แม่ค้าส้มตำครกหิน", ["modern", "thai", "food", "market"],
       hair="bun", top="blouse", top_col="pink", apron="teal", bottom="sarong", bottom_col="indigo", shoes="sandal", earrings=True, blush=True),
    _c("mod_roti_vendor", "อาบังขายโรตีรถเข็น", ["modern", "thai", "food", "street"],
       build="thin", hair="short", mustache=True, top="shirt", top_col="cream", apron="mustard", bottom="pants", bottom_col="brown", shoes="sandal"),
    _c("mod_delivery_rider", "ไรเดอร์ส่งอาหาร กล่องหลัง", ["modern", "thai", "city", "delivery"],
       hair="short", hat="helmet", hat_col="green", top="jacket", top_col="green", inner_col="white", bottom="pants", bottom_col="black", shoes="black", exp_back="delivery_box_pack", exp_back_col=(48, 166, 92), exp_acc_col=(244, 248, 244)),
    _c("mod_bts_guard", "รปภ.สถานีรถไฟฟ้า", ["modern", "thai", "city", "transport"],
       hair="crew", hat="police", hat_col="navy", top="uniform", top_col="sky", bottom="pants", bottom_col="navy", belt=True, shoes="black", exp_front="whistle_lanyard", exp_acc_col=(236, 198, 72)),
    _c("mod_veterinarian", "สัตวแพทย์ชุดสครับเขียว", ["modern", "medical", "animal"],
       hair="ponytail", glasses="round", top="tee", top_col="mint", bottom="pants", bottom_col="teal", shoes="white", exp_front="stethoscope"),
    _c("mod_dentist", "ทันตแพทย์หญิงหน้ากากอนามัย", ["modern", "medical"],
       hair="bob", glasses="square", top="coat", top_col="white", inner_col="sky", bottom="pants", bottom_col="navy", shoes="white", exp_front="bandit_bandana", exp_acc_col=(186, 224, 238)),
    _c("mod_pharmacist", "เภสัชกรเสื้อกาวน์", ["modern", "medical", "shop"],
       build="thin", hair="side", glasses="square", top="coat", top_col="white", inner_col="teal", bottom="pants", bottom_col="black", badge="green", shoes="black"),
    _c("mod_club_dj", "ดีเจเปิดแผ่น หูฟังแมว", ["modern", "music", "nightlife"],
       age="teen", hair="undercut", hair_col="blue", top="hoodie", top_col="black", bottom="pants", bottom_col="denim", shoes="white", exp_head="cat_headphones", exp_head_col=(52, 54, 66), exp_acc_col=(236, 92, 186)),
    _c("mod_tattoo_artist", "ช่างสักลาย เสื้อกล้ามดำ", ["modern", "art", "city"],
       build="big", hair="mohawk", beard=True, top="tank", top_col="black", bottom="pants", bottom_col="grey", belt=True, shoes="black", exp_front="tool_belt", exp_acc_col=(168, 66, 66)),
    _c("mod_muaythai_coach", "ครูมวยไทย นวมคล้องคอ", ["modern", "thai", "sport"],
       build="big", hair="crew", stubble=True, top="tank", top_col="maroon", bottom="shorts", bottom_col="gold" if False else "yellow", shoes="bare", exp_front="gloves_neck", exp_acc_col=(206, 48, 48)),
    _c("mod_muaythai_fighter", "นักมวยไทยสวมมงคล", ["modern", "thai", "sport"],
       build="thin", hair="short", hat="mongkol", top="bare", bottom="shorts", bottom_col="red", shoes="bare", exp_front="gloves_neck", exp_acc_col=(48, 92, 196)),
    _c("mod_skater_kid", "วัยรุ่นสเกตบอร์ด หมวกบีนนี่", ["modern", "teen", "sport"],
       age="teen", hair="messy", hat="beanie", hat_col="orange", top="tee", top_col="cream", bottom="shorts", bottom_col="denim", shoes="white", exp_back="surfboard_back", exp_back_col=(224, 108, 62), exp_acc_col=(244, 224, 92)),
    _c("mod_cosplayer_girl", "สาวคอสเพลย์ ผมชมพู", ["modern", "teen", "comic"],
       age="teen", hair="pigtails", hair_col=(234, 134, 178), top="dress", top_col="lilac", bottom="none", shoes="white", blush=True, exp_head="tiara_royal", exp_acc_col=(246, 206, 98)),
    _c("mod_lawyer_man", "ทนายความสูทเทาเนกไทแดง", ["modern", "work", "office"],
       hair="side", glasses="square", top="suit", top_col="slate", inner_col="white", tie_col="red", bottom="pants", bottom_col="slate", shoes="black"),
    _c("mod_judge_elder", "ผู้พิพากษาเสื้อครุยดำ", ["modern", "work", "court"],
       age="elder", hair="side", hair_col="white", glasses="round", top="robe", top_col="black", bottom="pants", bottom_col="black", shoes="black", exp_front="royal_chain", exp_acc_col=(228, 194, 92)),
    _c("mod_news_anchor", "ผู้ประกาศข่าวสูทน้ำเงิน", ["modern", "news", "media"],
       hair="bob", top="suit", top_col="navy", inner_col="cream", bottom="skirt", bottom_col="navy", earrings=True, necklace=True, lips=(192, 58, 72)),
    _c("mod_airline_pilot", "กัปตันเครื่องบิน", ["modern", "travel", "work"],
       hair="side", hat="police", hat_col="black", top="suit", top_col="navy", inner_col="white", tie_col="black", bottom="pants", bottom_col="navy", shoes="black", exp_front="medal_ribbons", exp_acc_col=(236, 198, 86)),
    _c("mod_air_controller", "เจ้าหน้าที่หอบังคับการบิน", ["modern", "travel", "work"],
       hair="short", top="shirt", top_col="sky", bottom="pants", bottom_col="navy", shoes="black", exp_head="cat_headphones", exp_head_col=(58, 64, 74), exp_acc_col=(226, 186, 62)),
    _c("mod_subway_commuter", "พนักงานออฟฟิศขึ้นรถไฟฟ้า", ["modern", "city", "office"],
       build="thin", hair="messy", top="shirt", top_col="white", tie_col="navy", bottom="pants", bottom_col="grey", backpack="black", shoes="black"),
    _c("mod_kpop_fan", "แฟนคลับคอนเสิร์ต แท่งไฟ", ["modern", "teen", "music"],
       age="teen", hair="half_up", hair_col="brown", top="hoodie", top_col="pink", bottom="skirt", bottom_col="white", shoes="white", blush=True, exp_front="whistle_lanyard", exp_acc_col=(236, 114, 196)),
    _c("mod_pastry_chef", "เชฟเบเกอรี่หมวกสูง", ["modern", "food", "cafe"],
       hair="bun", hat="chef", top="shirt", top_col="white", apron="pink", bottom="pants", bottom_col="grey", shoes="white", exp_front="chef_buttons", exp_acc_col=(232, 134, 152)),
    _c("mod_sushi_chef", "เชฟซูชิผ้าคาดหัวขาว", ["modern", "food", "japan"],
       build="big", hair="crew", hat="headband", hat_col="white", top="shirt", top_col="navy", bottom="pants", bottom_col="black", shoes="black", exp_front="kimono_obi", exp_acc_col=(186, 56, 52)),
    _c("mod_florist_girl", "เจ้าของร้านดอกไม้", ["modern", "shop", "nature"],
       hair="wavy", hat="flower", hat_col="yellow", top="blouse", top_col="cream", apron="green", bottom="longskirt", bottom_col="khaki", shoes="sandal"),
    _c("mod_auto_mechanic", "ช่างซ่อมรถชุดหมีน้ำเงิน", ["modern", "worker", "garage"],
       build="big", hair="short", hat="cap", hat_col="red", stubble=True, top="uniform", top_col="denim", bottom="pants", bottom_col="denim", shoes="black", exp_front="tool_belt", exp_acc_col=(186, 142, 72)),
    _c("mod_plumber", "ช่างประปาประแจข้างเอว", ["modern", "worker", "home"],
       build="chubby", hair="short", mustache=True, hat="cap", hat_col="sky", top="shirt", top_col="teal", bottom="pants", bottom_col="navy", shoes="black", exp_front="tool_belt", exp_acc_col=(214, 178, 72)),
    _c("mod_architect", "สถาปนิกหมวกนิรภัยขาว", ["modern", "work", "city"],
       hair="side", glasses="square", hat="hardhat_white", top="shirt", top_col="cream", bottom="pants", bottom_col="khaki", shoes="brown", exp_front="forensic_vest", exp_acc_col=(236, 174, 54)),
    _c("mod_photographer", "ช่างภาพคล้องกล้อง", ["modern", "art", "travel"],
       hair="messy", hat="bucket", hat_col="olive", top="jacket", top_col="khaki", inner_col="black", bottom="pants", bottom_col="olive", shoes="brown", exp_front="camera_neck"),
    _c("mod_film_director", "ผู้กำกับหนังหมวกเบเรต์", ["modern", "media", "art"],
       hair="curly", beard=True, glasses="round", hat="beret", hat_col="black", top="coat", top_col="brown", inner_col="cream", bottom="pants", bottom_col="black", shoes="black"),
    _c("mod_vr_streamer", "สตรีมเมอร์แว่น VR", ["modern", "tech", "gamer"],
       age="teen", hair="spiky", top="hoodie", top_col="indigo", bottom="shorts", bottom_col="black", shoes="white", exp_head="vr_headset", exp_head_col=(232, 236, 244), exp_acc_col=(68, 224, 246)),
    _c("mod_esports_pro", "นักกีฬาอีสปอร์ตเสื้อทีม", ["modern", "gamer", "sport"],
       age="teen", hair="undercut", top="tee", top_col="navy", bottom="pants", bottom_col="black", shoes="white", exp_head="cat_headphones", exp_head_col=(36, 40, 52), exp_acc_col=(66, 206, 242)),
    _c("mod_fitness_trainer", "เทรนเนอร์ฟิตเนสกล้ามโต", ["modern", "sport", "health"],
       build="big", hair="crew", top="tank", top_col="orange", bottom="shorts", bottom_col="black", shoes="white", exp_front="whistle_lanyard", exp_acc_col=(244, 244, 244)),
    _c("mod_yoga_instructor", "ครูสอนโยคะมัดจุก", ["modern", "sport", "health"],
       build="thin", hair="bun", top="tank", top_col="lilac", bottom="pants", bottom_col="plum", shoes="bare", blush=True),
    _c("mod_lifeguard", "ไลฟ์การ์ดชายหาดเสื้อชูชีพ", ["modern", "beach", "rescue"],
       hair="wavy", hat="cap", hat_col="red", top="tank", top_col="yellow", bottom="shorts", bottom_col="red", shoes="bare", exp_front="life_vest", exp_acc_col=(234, 98, 44)),
    _c("mod_scuba_diver", "นักดำน้ำถังออกซิเจน", ["modern", "sea", "sport"],
       hair="short", top="tee", top_col="black", bottom="pants", bottom_col="navy", shoes="black", exp_back="oxygen_tank", exp_back_col=(232, 188, 52), exp_acc_col=(82, 92, 102)),
    _c("mod_tour_guide", "ไกด์นำเที่ยวธงกลุ่ม", ["modern", "travel", "thai"],
       hair="ponytail", hat="bucket", hat_col="sky", top="shirt", top_col="yellow", bottom="pants", bottom_col="khaki", shoes="white", exp_front="whistle_lanyard", exp_acc_col=(218, 66, 66)),
    _c("mod_wedding_bride", "เจ้าสาวชุดแต่งงานขาว", ["modern", "wedding", "romance"],
       hair="bun", top="dress", top_col="white", bottom="none", shoes="white", necklace=True, earrings=True, blush=True, exp_head="tiara_royal", exp_acc_col=(246, 224, 146)),
    _c("mod_wedding_groom", "เจ้าบ่าวทักซิโดหูกระต่าย", ["modern", "wedding", "romance"],
       hair="side", top="suit", top_col="black", inner_col="white", tie_col="black", bottom="pants", bottom_col="black", shoes="black", exp_front="trench_lapels", exp_acc_col=(246, 246, 246)),
    _c("mod_temple_boy", "เด็กวัดเสื้อยืดกางเกงขาสั้น", ["modern", "thai", "temple", "child"],
       age="child", hair="shaved", top="tee", top_col="cream", bottom="shorts", bottom_col="brown", shoes="sandal"),
    _c("mod_fishmonger", "พ่อค้าปลาตลาดสด", ["modern", "market", "thai"],
       build="big", hair="short", top="singlet", top_col="white", apron="navy", bottom="shorts", bottom_col="black", shoes="black", stubble=True),
    _c("mod_tourist_backpacker", "นักท่องเที่ยวฝรั่งแบกเป้ใหญ่", ["modern", "travel", "city"],
       hair="messy", hair_col="blonde", hat="bucket", hat_col="khaki", top="tank", top_col="sky", bottom="shorts", bottom_col="beige", shoes="sandal", exp_back="hiking_pack", exp_back_col=(54, 118, 168), exp_acc_col=(232, 146, 56)),
    _c("mod_uni_freshman_m", "นักศึกษาชายชุดนิสิต", ["modern", "thai", "school"],
       age="teen", hair="side", top="shirt", top_col="white", tie_col="navy", bottom="pants", bottom_col="black", belt=True, shoes="black"),
    _c("mod_uni_freshman_f", "นักศึกษาหญิงกระโปรงพลีท", ["modern", "thai", "school"],
       age="teen", hair="long", top="blouse", top_col="white", bottom="skirt", bottom_col="black", belt=True, shoes="white"),
    _c("mod_professor", "ศาสตราจารย์มหาลัยสูททวีด", ["modern", "school", "elder"],
       age="elder", hair="messy", hair_col="grey", glasses="round", beard=True, beard_col="grey", top="coat", top_col="brown", inner_col="cream", tie_col="maroon", bottom="pants", bottom_col="khaki", shoes="brown"),
    _c("mod_librarian", "บรรณารักษ์ห้องสมุด", ["modern", "school", "book"],
       hair="bun", glasses="round", top="cardigan", top_col="olive", inner_col="cream", bottom="longskirt", bottom_col="brown", shoes="brown"),
    _c("mod_school_principal", "ผอ.โรงเรียนชุดข้าราชการกากี", ["modern", "thai", "school"],
       age="elder", build="chubby", hair="side", hair_col="grey", mustache=True, top="uniform", top_col="khaki", bottom="pants", bottom_col="khaki", belt=True, badge="yellow", shoes="black"),
    _c("mod_rock_guitarist", "มือกีตาร์วงร็อกสะพายกีตาร์", ["modern", "music", "band"],
       hair="long", hair_col="black", top="jacket", top_col="black", inner_col="red", bottom="pants", bottom_col="denim", shoes="black", exp_back="guitar_back", exp_back_col=(196, 56, 48), exp_front="guitar_strap", exp_acc_col=(234, 198, 78)),
    _c("mod_jazz_saxist", "นักดนตรีแจ๊สหมวกโบว์เลอร์", ["modern", "music", "nightlife"],
       hair="short", beard=True, top="suit", top_col="maroon", inner_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="bowler_hat", exp_head_col=(42, 38, 44), exp_acc_col=(218, 174, 72)),
    _c("mod_street_magician", "นักมายากลข้างถนนหมวกทรงสูง", ["modern", "comic", "performer"],
       hair="side", mustache=True, top="suit", top_col="black", inner_col="white", tie_col="red", bottom="pants", bottom_col="black", shoes="black", exp_head="top_hat", exp_head_col=(36, 36, 44), exp_acc_col=(206, 48, 56), exp_back="cape_royal", exp_back_col=(146, 34, 48)),
    _c("mod_clown_party", "ตัวตลกงานวันเกิด", ["modern", "comic", "party"],
       build="chubby", hair="curly", hair_col="red", top="shirt", top_col="yellow", bottom="pants", bottom_col="sky", shoes="red", exp_head="clown_pom", exp_head_col=(62, 134, 212), exp_acc_col=(236, 198, 56)),
    _c("mod_bus_conductor", "กระเป๋ารถเมล์กระบอกตั๋ว", ["modern", "thai", "transport"],
       hair="ponytail", top="shirt", top_col="cream", bottom="pants", bottom_col="navy", strap="black", shoes="black", badge="sky"),
    _c("mod_win_moto_lady", "พี่วินมอเตอร์ไซค์หญิงเสื้อกั๊กส้ม", ["modern", "thai", "transport"],
       hair="short", hat="cap", hat_col="black", top="jacket", top_col="orange", inner_col="white", bottom="pants", bottom_col="denim", shoes="sandal"),
    _c("mod_paramedic_f", "พยาบาลกู้ชีพฉุกเฉิน", ["modern", "medical", "rescue"],
       hair="bun", top="jacket", top_col="navy", inner_col="white", bottom="pants", bottom_col="navy", shoes="black", exp_front="forensic_vest", exp_acc_col=(232, 74, 62)),
    _c("mod_nurse_clinic", "พยาบาลคลินิกหมวกกากบาท", ["modern", "medical"],
       hair="bob", top="dress", top_col="white", bottom="none", shoes="white", exp_head="nurse_cross_cap"),
    _c("mod_surgeon", "ศัลยแพทย์ชุดผ่าตัดฟ้า", ["modern", "medical"],
       hair="short", hat="beanie", hat_col="sky", glasses="square", top="tee", top_col="sky", bottom="pants", bottom_col="sky", shoes="white", exp_front="stethoscope"),
    _c("mod_bank_teller", "พนักงานธนาคารชุดสูทเหลือง", ["modern", "office", "city"],
       hair="bun", top="suit", top_col="navy", inner_col="yellow", bottom="skirt", bottom_col="navy", scarf="yellow", shoes="black"),
    _c("mod_real_estate_agent", "นายหน้าอสังหาสูทครีม", ["modern", "office", "city"],
       hair="wavy", top="suit", top_col="cream", inner_col="brown", bottom="pants", bottom_col="brown", earrings=True, shoes="brown"),
    _c("mod_startup_ceo", "ซีอีโอสตาร์ทอัพเสื้อคอเต่าดำ", ["modern", "tech", "office"],
       build="thin", hair="short", glasses="round", top="tee", top_col="black", bottom="pants", bottom_col="denim", shoes="white"),
    _c("mod_barber_hipster", "ช่างตัดผมวินเทจผ้ากันเปื้อนหนัง", ["modern", "shop", "city"],
       hair="undercut", mustache=True, top="shirt", top_col="white", apron="brown", bottom="pants", bottom_col="black", shoes="brown"),
    _c("mod_bakery_owner", "เจ้าของร้านขนมปัง", ["modern", "food", "shop"],
       build="chubby", hair="curly", hat="beret", hat_col="beige", top="blouse", top_col="cream", apron="mustard", bottom="longskirt", bottom_col="brown", shoes="brown"),
    _c("mod_cat_cafe_staff", "พนักงานคาเฟ่แมว", ["modern", "cafe", "animal"],
       age="teen", hair="bob", top="tee", top_col="beige", apron="brown", bottom="shorts", bottom_col="denim", shoes="white", exp_head="cat_headphones", exp_head_col=(186, 134, 92), exp_acc_col=(244, 178, 192)),
    _c("mod_pet_groomer", "ช่างอาบน้ำตัดขนสุนัข", ["modern", "animal", "shop"],
       hair="ponytail", top="tee", top_col="sky", apron="pink", bottom="pants", bottom_col="navy", shoes="white"),
    _c("mod_gardener_park", "คนสวนประจำสวนสาธารณะ", ["modern", "nature", "worker"],
       age="elder", hair="short", hair_col="grey", hat="straw", top="shirt", top_col="olive", bottom="pants", bottom_col="brown", shoes="black", exp_front="tool_belt", exp_acc_col=(118, 154, 78)),
    _c("mod_janitor_mall", "แม่บ้านห้างชุดฟ้า", ["modern", "worker", "city"],
       hair="bun", top="shirt", top_col="sky", apron="navy", bottom="pants", bottom_col="navy", shoes="black"),
    _c("mod_hotel_bellboy", "เบลบอยโรงแรมหรู", ["modern", "travel", "work"],
       age="teen", hair="side", hat="cap", hat_col="maroon", top="jacket", top_col="maroon", inner_col="yellow", bottom="pants", bottom_col="black", shoes="black", exp_front="chef_buttons", exp_acc_col=(234, 196, 86)),
    _c("mod_hotel_concierge", "ผู้จัดการโรงแรมสูทหางยาว", ["modern", "travel", "work"],
       hair="side", mustache=True, top="coat", top_col="black", inner_col="white", tie_col="maroon", bottom="pants", bottom_col="black", shoes="black"),
    _c("mod_waitress_diner", "พนักงานเสิร์ฟร้านอาหาร", ["modern", "food", "shop"],
       hair="side_ponytail", top="dress", top_col="red", apron="white", bottom="none", shoes="white", blush=True),
    _c("mod_bartender_roof", "บาร์เทนเดอร์รูฟท็อป", ["modern", "nightlife", "food"],
       hair="undercut", top="shirt", top_col="white", tie_col="black", apron="black", bottom="pants", bottom_col="black", shoes="black"),
    _c("mod_surfer_beach", "หนุ่มนักโต้คลื่นแบกบอร์ด", ["modern", "beach", "sport"],
       hair="messy", hair_col="brown", top="tank", top_col="teal", bottom="shorts", bottom_col="orange", shoes="bare", exp_back="surfboard_back", exp_back_col=(66, 186, 206), exp_acc_col=(246, 214, 72)),
    _c("mod_mountaineer", "นักปีนเขาแบกเป้เดินป่า", ["modern", "nature", "adventure"],
       hair="short", hat="beanie", hat_col="red", top="jacket", top_col="yellow", inner_col="black", bottom="pants", bottom_col="grey", shoes="brown", exp_back="hiking_pack", exp_back_col=(186, 62, 54), exp_acc_col=(236, 202, 84)),
    _c("mod_traffic_cop", "ตำรวจจราจรหมวกขาว", ["modern", "thai", "city", "police"],
       hair="crew", hat="helmet", hat_col="white", top="police", top_col="police", bottom="pants", bottom_col="police", belt=True, shoes="black", exp_front="forensic_vest", exp_acc_col=(236, 212, 62)),
    _c("mod_soldier_thai", "ทหารลายพรางหมวกเบเรต์", ["modern", "army", "thai"],
       build="big", hair="crew", top="uniform", top_col="army", bottom="pants", bottom_col="army", belt=True, shoes="black", exp_head="military_beret", exp_head_col=(168, 42, 46), exp_acc_col=(236, 198, 78)),
    _c("mod_kindergarten_kid", "เด็กอนุบาลเป้เหลือง", ["modern", "child", "school"],
       age="child", hair="pigtails", top="uniform", top_col="white", bottom="skirt", bottom_col="red", backpack="yellow", shoes="white", blush=True),
    _c("mod_boy_scout", "ลูกเสือสามัญผ้าพันคอแดง", ["modern", "thai", "child", "school"],
       age="child", hair="short", hat="bucket", hat_col="khaki", top="shirt", top_col="khaki", bottom="shorts", bottom_col="khaki", scarf="red", shoes="brown"),
    _c("mod_grandpa_chess", "อากงเล่นหมากรุกสวนลุม", ["modern", "elder", "park"],
       age="elder", build="thin", hair="bald", hair_col="white", glasses="round", top="shirt", top_col="beige", bottom="pants", bottom_col="grey", shoes="sandal"),

    # ==================== 2. HORROR, MYSTERY & DETECTIVE (75) ====================
    _c("hor_noir_detective", "นักสืบนัวร์เสื้อโค้ตหมวกเฟโดรา", ["horror", "mystery", "detective"],
       hair="short", stubble=True, top="coat", top_col="khaki", inner_col="white", tie_col="brown", bottom="pants", bottom_col="brown", shoes="brown", exp_head="detective_trilby", exp_head_col=(118, 98, 76), exp_front="trench_lapels", exp_acc_col=(84, 68, 52)),
    _c("hor_detective_woman", "สารวัตรสืบสวนหญิงโค้ตกรมท่า", ["mystery", "detective", "police"],
       hair="ponytail", top="coat", top_col="navy", inner_col="cream", bottom="pants", bottom_col="black", badge="yellow", shoes="black", exp_front="trench_lapels", exp_acc_col=(48, 60, 84)),
    _c("hor_forensic_csi", "เจ้าหน้าที่พิสูจน์หลักฐานชุดขาว", ["mystery", "detective", "medical"],
       hair="short", glasses="square", hat="hood", hat_col="white", top="coat", top_col="white", inner_col="sky", bottom="pants", bottom_col="white", shoes="white", exp_front="forensic_vest", exp_acc_col=(236, 206, 62)),
    _c("hor_coroner_doc", "แพทย์นิติเวชห้องดับจิต", ["horror", "mystery", "medical"],
       build="thin", hair="side", hair_col="grey", glasses="round", top="coat", top_col="white", inner_col="slate", apron="slate", bottom="pants", bottom_col="black", shoes="black", exp_front="stethoscope"),
    _c("hor_crime_photog", "ช่างภาพกองพิสูจน์หลักฐาน", ["mystery", "detective"],
       hair="messy", top="jacket", top_col="slate", inner_col="grey", bottom="pants", bottom_col="black", shoes="black", exp_front="camera_neck"),
    _c("hor_undercover_cop", "ตำรวจนอกเครื่องแบบแจ็กเก็ตหนัง", ["mystery", "detective", "city"],
       hair="undercut", stubble=True, top="jacket", top_col="black", inner_col="grey", bottom="pants", bottom_col="denim", shoes="black", exp_front="sheriff_badge", exp_acc_col=(224, 192, 84)),
    _c("hor_prison_guard", "ผู้คุมเรือนจำ", ["mystery", "prison"],
       build="big", hair="crew", hat="police", hat_col="slate", top="uniform", top_col="slate", bottom="pants", bottom_col="black", belt=True, shoes="black"),
    _c("hor_prison_inmate", "นักโทษชุดส้มเรือนจำ", ["mystery", "prison"],
       build="thin", hair="shaved", stubble=True, top="tee", top_col="orange", bottom="pants", bottom_col="orange", shoes="sandal"),
    _c("hor_cult_leader", "ผู้นำลัทธิชุดคลุมแดง", ["horror", "cult", "occult"],
       age="elder", hair="long", hair_col="white", beard=True, beard_col="white", top="robe", top_col="maroon", bottom="none", shoes="bare", exp_back="cape_royal", exp_back_col=(118, 26, 36), exp_front="crystal_pendant", exp_acc_col=(236, 72, 82), ghost_face="phi_shaman"),
    _c("hor_cult_acolyte", "สาวกลัทธิสวมฮู้ดดำ", ["horror", "cult", "occult"],
       hair="short", hat="hood", hat_col="black", top="robe", top_col="black", bottom="none", shoes="bare", exp_front="wizard_runes", exp_acc_col=(186, 52, 58), ghost_face="phi_am"),
    _c("hor_exorcist_priest", "บาทหลวงหมอผีผ้าสโตลม่วง", ["horror", "occult", "spiritual"],
       hair="side", hair_col="grey", top="robe", top_col="black", bottom="pants", bottom_col="black", shoes="black", exp_front="priest_stole", exp_acc_col=(136, 62, 148)),
    _c("hor_thai_morphi", "หมอผีไทยประคำคอ", ["horror", "thai", "occult"],
       age="elder", build="thin", hair="messy", hair_col="grey", beard=True, beard_col="grey", top="shirt", top_col="black", bottom="sarong", bottom_col="maroon", shoes="bare", exp_front="shaman_beads", exp_acc_col=(214, 168, 92), ghost_face="phi_shaman"),
    _c("hor_spirit_medium", "ร่างทรงชุดขาวผ้าสไบแดง", ["horror", "thai", "spiritual"],
       hair="long", top="sabai", top_col="white", sash_col="red", bottom="sarong", bottom_col="white", shoes="bare", exp_front="shaman_beads", exp_acc_col=(236, 198, 72)),
    _c("hor_haunted_bride", "เจ้าสาวผีชุดขาดวิ่น", ["horror", "ghost"],
       build="thin", hair="long", hair_len=2.2, cover=.35, top="dress", top_col="grey", bottom="none", shoes="bare", exp_back="cape_tattered", exp_back_col=(198, 204, 206), exp_head="bride_veil", exp_head_col=(214, 220, 224), exp_acc_col=(142, 148, 152), exp_front="blood_stain_dress", ghost_face="phi_bride"),
    _c("hor_cursed_doll", "เด็กหญิงตุ๊กตาต้องสาป", ["horror", "ghost", "child"],
       age="child", hair="pigtails", hair_col="black", top="dress", top_col="maroon", bottom="none", shoes="black", blush=True, exp_back="ghost_wisps", exp_acc_col=(146, 236, 178), ghost_face="annabelle"),
    _c("hor_asylum_doctor", "หมอโรงพยาบาลบ้าร้าง", ["horror", "medical"],
       build="thin", hair="side", glasses="round", top="coat", top_col="grey", inner_col="black", bottom="pants", bottom_col="black", shoes="black", exp_front="stethoscope"),
    _c("hor_asylum_patient", "คนไข้โรงพยาบาลบ้าชุดเปื้อน", ["horror", "asylum"],
       build="thin", hair="messy", top="shirt", top_col="beige", bottom="pants", bottom_col="beige", shoes="bare", exp_front="blood_stain_dress", ghost_face="phi_possessed"),
    _c("hor_gravedigger", "สัปเหร่อสุสานกลางคืน", ["horror", "thai", "village"],
       age="elder", build="thin", hair="crew", hair_col="grey", hat="fedora", top="shirt", top_col="slate", bottom="pants", bottom_col="black", shoes="black", stubble=True),
    _c("hor_mortician", "พนักงานแต่งศพสูทดำ", ["horror", "mystery"],
       build="thin", hair="side", glasses="square", top="suit", top_col="black", inner_col="grey", tie_col="black", bottom="pants", bottom_col="black", shoes="black"),
    _c("hor_lighthouse_keeper", "คนเฝ้าประภาคารเสื้อกันฝนเหลือง", ["horror", "mystery", "sea"],
       age="elder", beard=True, beard_col="white", hat="bucket", hat_col="yellow", top="coat", top_col="yellow", inner_col="navy", bottom="pants", bottom_col="navy", shoes="black"),
    _c("hor_night_watchman", "ยามกะดึกไฟฉายคาดหัว", ["horror", "mystery", "city"],
       build="chubby", hair="short", hat="headlamp", top="uniform", top_col="navy", bottom="pants", bottom_col="black", belt=True, shoes="black"),
    _c("hor_ghost_hunter", "นักล่าท้าผีอุปกรณ์ตรวจจับ", ["horror", "modern", "mystery"],
       hair="spiky", top="jacket", top_col="black", inner_col="olive", bottom="pants", bottom_col="army", backpack="black", shoes="black", exp_head="cyber_visor", exp_head_col=(48, 54, 62), exp_acc_col=(92, 242, 134)),
    _c("hor_antique_dealer", "เจ้าของร้านของเก่าลึกลับ", ["horror", "mystery", "shop"],
       age="elder", hair="bald", glasses="round", mustache=True, top="cardigan", top_col="plum", inner_col="cream", bottom="pants", bottom_col="brown", shoes="brown"),
    _c("hor_cursed_violinist", "นักไวโอลินต้องสาป", ["horror", "music", "ghost"],
       build="thin", hair="long_fringe", top="suit", top_col="black", inner_col="maroon", bottom="pants", bottom_col="black", shoes="black", exp_back="ghost_wisps", exp_acc_col=(168, 128, 242), ghost_face="la_llorona"),
    _c("hor_sleepwalker", "คนละเมอเดินชุดนอน", ["horror", "mystery"],
       hair="messy", top="shirt", top_col="sky", bottom="pants", bottom_col="sky", shoes="bare"),
    _c("hor_plague_doctor", "หมอกาฬโรคหน้ากากจงอยนก", ["horror", "historical", "occult"],
       hair="short", top="coat", top_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="plague_hat", exp_head_col=(36, 36, 40), exp_acc_col=(138, 108, 62), exp_back="cape_tattered", exp_back_col=(44, 42, 48)),
    _c("hor_swamp_witch", "แม่มดบึงมืดหมวกแหลม", ["horror", "occult", "fantasy"],
       age="elder", build="thin", hair="long", hair_col="grey", top="dress", top_col="plum", bottom="none", shoes="black", exp_head="witch_hat", exp_head_col=(52, 42, 62), exp_acc_col=(142, 186, 82), exp_back="broom_back", ghost_face="phi_elder"),
    _c("hor_shadow_stalker", "เงาลึกลับชุดดำหมวกคลุม", ["horror", "mystery", "villain"],
       build="thin", hair="short", hat="hood", hat_col="black", top="coat", top_col="black", bottom="pants", bottom_col="black", shoes="black", exp_back="cape_tattered", exp_back_col=(28, 28, 34), ghost_face="phi_am"),
    _c("hor_blind_oracle", "หญิงชราตาบอดผู้หยั่งรู้", ["horror", "mystery", "spiritual"],
       age="elder", hair="long", hair_col="white", top="robe", top_col="indigo", bottom="none", shoes="bare", exp_front="crystal_pendant", exp_acc_col=(168, 212, 246)),
    _c("hor_victorian_widow", "หญิงม่ายวิกตอเรียชุดไว้ทุกข์", ["horror", "historical", "mystery"],
       hair="bun", top="dress", top_col="black", bottom="none", necklace=True, shoes="black", exp_back="cape_royal", exp_back_col=(38, 36, 44), exp_acc_col=(128, 124, 134)),
    _c("hor_butler_creepy", "พ่อบ้านคฤหาสน์ผีสิง", ["horror", "mystery"],
       age="elder", build="thin", hair="bald", hair_col="grey", top="suit", top_col="black", inner_col="white", tie_col="black", bottom="pants", bottom_col="black", shoes="black"),
    _c("hor_maid_haunted", "สาวใช้คฤหาสน์โบราณ", ["horror", "mystery"],
       hair="bun", top="dress", top_col="black", apron="white", bottom="none", shoes="black"),
    _c("hor_drowned_sailor", "กะลาสีจมน้ำวิญญาณเปียก", ["horror", "ghost", "sea"],
       hair="messy", hat="beanie", hat_col="slate", top="shirt", top_col="teal", bottom="pants", bottom_col="navy", shoes="bare", exp_back="ghost_wisps", exp_acc_col=(104, 214, 212), ghost_face="phi_drowned"),
    _c("hor_headless_spirit", "วิญญาณนักรบผ้าคลุมขาด", ["horror", "ghost", "thai"],
       build="big", hair="messy", top="armor" if False else "shirt", top_col="maroon", bottom="pants", bottom_col="black", shoes="bare", exp_back="cape_tattered", exp_back_col=(96, 36, 38), exp_front="plate_armor", exp_acc_col=(196, 66, 58), ghost_face="phi_tai_hong"),
    _c("hor_gas_mask_stalker", "คนใส่หน้ากากกันแก๊ส", ["horror", "thriller", "postapoc"],
       build="big", hair="short", top="coat", top_col="olive", bottom="pants", bottom_col="black", shoes="black", exp_head="gas_mask_hood", exp_head_col=(68, 76, 64), exp_acc_col=(186, 178, 118)),
    _c("hor_serial_suspect", "ผู้ต้องสงสัยเสื้อกันฝนใส", ["horror", "mystery", "thriller"],
       hair="side", glasses="square", top="coat", top_col="grey", inner_col="black", bottom="pants", bottom_col="black", shoes="black"),
    _c("hor_missing_student", "นักเรียนที่หายสาบสูญ", ["horror", "mystery", "school"],
       age="teen", hair="bob", top="uniform", top_col="white", bottom="skirt", bottom_col="navy", shoes="black", exp_back="ghost_wisps", exp_acc_col=(178, 224, 255), ghost_face="phi_schoolgirl"),
    _c("hor_cemetery_monk", "พระธุดงค์ปักกลดป่าช้า", ["horror", "thai", "spiritual"],
       age="elder", hair="shaved", top="robe", top_col="brown", bottom="none", shoes="bare", exp_back="paper_umbrella", exp_back_col=(186, 152, 98), exp_acc_col=(118, 86, 52)),
    _c("hor_tarot_reader", "หมอดูไพ่ทาโรต์ผ้าคลุมม่วง", ["horror", "mystery", "occult"],
       hair="wavy", hat="bandana", hat_col="purple", top="blouse", top_col="plum", bottom="longskirt", bottom_col="indigo", earrings=True, exp_front="crystal_pendant", exp_acc_col=(214, 134, 246)),
    _c("hor_conspiracy_nerd", "นักทฤษฎีสมคบคิดหมวกฟอยล์", ["mystery", "comic", "modern"],
       build="thin", hair="messy", glasses="round", top="hoodie", top_col="grey", bottom="pants", bottom_col="khaki", shoes="white", exp_head="clown_pom", exp_head_col=(196, 204, 212), exp_acc_col=(224, 232, 238)),
    _c("hor_private_eye_f", "นักสืบเอกชนหญิงแว่นดำ", ["mystery", "detective"],
       hair="pixie", top="jacket", top_col="brown", inner_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="detective_trilby", exp_head_col=(72, 54, 46), exp_acc_col=(186, 132, 74)),
    _c("hor_crime_boss", "เจ้าพ่อมาเฟียสูทขาวหมวกเฟโดรา", ["mystery", "villain", "city"],
       build="big", hair="side", mustache=True, top="suit", top_col="cream", inner_col="black", tie_col="red", bottom="pants", bottom_col="cream", shoes="black", exp_head="detective_trilby", exp_head_col=(226, 220, 204), exp_acc_col=(44, 44, 48)),
    _c("hor_mafia_bodyguard", "บอดี้การ์ดมาเฟียสูทดำ", ["mystery", "villain", "city"],
       build="big", hair="crew", top="suit", top_col="black", inner_col="white", tie_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="cyber_visor", exp_head_col=(28, 28, 32), exp_acc_col=(42, 46, 54)),
    _c("hor_cat_burglar", "จอมโจรย่องเบาชุดรัดรูปดำ", ["mystery", "thriller", "city"],
       build="thin", hair="ponytail", top="tee", top_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="ninja_hood", exp_head_col=(34, 36, 42), exp_acc_col=(118, 126, 138)),
    _c("hor_bank_robber", "โจรปล้นธนาคารหน้ากากสกี", ["mystery", "thriller", "city"],
       hair="short", hat="beanie", hat_col="black", top="hoodie", top_col="black", bottom="pants", bottom_col="denim", backpack="black", shoes="black", exp_front="bandit_bandana", exp_acc_col=(196, 48, 48)),
    _c("hor_secret_agent", "สายลับชุดสูทปลอกแขน", ["mystery", "action", "modern"],
       hair="side", top="suit", top_col="slate", inner_col="white", tie_col="navy", bottom="pants", bottom_col="slate", shoes="black", exp_back="rifle_sling"),
    _c("hor_hacker_hoodie", "แฮกเกอร์ลึกลับฮู้ดดำ", ["mystery", "modern", "tech"],
       age="teen", build="thin", hair="messy", hat="hood", hat_col="black", top="hoodie", top_col="black", bottom="pants", bottom_col="black", shoes="black", exp_front="cyber_core", exp_acc_col=(72, 236, 132)),
    _c("hor_witness_scared", "พยานปากเอกหวาดกลัว", ["mystery", "thriller"],
       build="thin", hair="short", top="cardigan", top_col="beige", inner_col="white", bottom="pants", bottom_col="grey", shoes="brown"),
    _c("hor_journalist_noir", "นักข่าวสืบสวนยุคเก่า", ["mystery", "detective"],
       hair="bob", top="coat", top_col="olive", inner_col="cream", bottom="skirt", bottom_col="brown", shoes="brown", exp_front="camera_neck"),
    _c("hor_museum_guard", "ยามพิพิธภัณฑ์กลางคืน", ["mystery", "museum"],
       age="elder", hair="bald", hair_col="grey", hat="police", hat_col="navy", top="uniform", top_col="navy", bottom="pants", bottom_col="navy", shoes="black"),
    _c("hor_creepy_clown", "ตัวตลกสยองขวัญ", ["horror", "villain"],
       hair="curly", hair_col="red", top="shirt", top_col="grey", bottom="pants", bottom_col="maroon", shoes="black", exp_head="clown_pom", exp_head_col=(82, 34, 42), exp_acc_col=(214, 196, 162), exp_front="clown_ruff", ghost_face="penny_clown"),
    _c("hor_scarecrow_man", "หุ่นไล่กาต้องคำสาป", ["horror", "village"],
       build="thin", hair="messy", hair_col="brown", hat="straw", top="shirt", top_col="brown", bottom="pants", bottom_col="khaki", shoes="bare", exp_back="cape_tattered", exp_back_col=(142, 114, 72), ghost_face="scarecrow"),
    _c("hor_butcher_apron", "คนแล่เนื้อผ้ากันเปื้อนเปื้อน", ["horror", "thriller"],
       build="big", hair="bald", stubble=True, top="singlet", top_col="cream", apron="maroon", bottom="pants", bottom_col="black", shoes="black"),
    _c("hor_orphan_ghost", "เด็กกำพร้าวิญญาณเร่ร่อน", ["horror", "ghost", "child"],
       age="child", build="thin", hair="messy", top="shirt", top_col="grey", bottom="shorts", bottom_col="slate", shoes="bare", exp_back="ghost_wisps", exp_acc_col=(168, 232, 206), ghost_face="phi_kid"),
    _c("hor_nang_ram_ghost", "ผีนางรำชฎาทอง", ["horror", "thai", "ghost"],
       hair="bun", top="blouse", top_col="cream", bottom="sarong", bottom_col="olive", shoes="bare",
       exp_head="chada_antique", exp_head_col=(118, 84, 34), exp_acc_col=(186, 144, 58),
       exp_back="nang_ram_drape", exp_back_col=(172, 22, 26),
       exp_front="nang_ram_brocade", ghost_face="nang_ram"),
    _c("hor_khun_ying_ghost", "คุณหญิงผีเรือนไทย", ["horror", "thai", "ghost"],
       hair="bun", top="blouse", top_col="cream", bottom="sarong", bottom_col="plum", necklace=True, shoes="bare", exp_back="ghost_wisps", exp_acc_col=(214, 246, 224), ghost_face="nang_takhian"),
    _c("hor_old_janitor", "ภารโรงแก่โรงเรียนร้าง", ["horror", "school", "elder"],
       age="elder", build="thin", hair="short", hair_col="grey", top="uniform", top_col="olive", bottom="pants", bottom_col="grey", shoes="black", exp_front="tool_belt", exp_acc_col=(134, 126, 98)),
    _c("hor_train_conductor_g", "นายตรวจรถไฟผีสิง", ["horror", "ghost", "transport"],
       age="elder", hair="side", hair_col="grey", hat="police", hat_col="slate", top="coat", top_col="slate", bottom="pants", bottom_col="black", shoes="black", exp_back="ghost_wisps", exp_acc_col=(146, 206, 236), ghost_face="phi_elder"),
    _c("hor_miner_ghost", "คนงานเหมืองร้างไฟคาดหัว", ["horror", "ghost", "worker"],
       build="big", hair="short", hat="headlamp", top="shirt", top_col="grey", bottom="pants", bottom_col="slate", shoes="black", exp_front="tool_belt", exp_acc_col=(168, 148, 92), ghost_face="phi_tai_hong"),
    _c("hor_dollmaker", "ช่างทำตุ๊กตาแว่นขยาย", ["horror", "mystery", "craft"],
       age="elder", hair="messy", hair_col="white", glasses="round", top="shirt", top_col="beige", apron="brown", bottom="pants", bottom_col="brown", shoes="brown"),
    _c("hor_mirror_twin", "เงาสะท้อนในกระจก", ["horror", "ghost"],
       hair="bob", top="dress", top_col="slate", bottom="none", shoes="bare", exp_back="ghost_wisps", exp_acc_col=(196, 224, 244), ghost_face="sadako"),
    _c("hor_vampire_count", "ท่านเคานต์แวมไพร์ปกตั้ง", ["horror", "vampire", "gothic"],
       hair="side", hair_col="black", top="suit", top_col="black", inner_col="white", tie_col="red", bottom="pants", bottom_col="black", shoes="black", exp_back="cape_vampire", exp_back_col=(34, 30, 38), exp_acc_col=(176, 36, 46), ghost_face="vampire"),
    _c("hor_vampire_lady", "สตรีแวมไพร์ชุดราตรีแดงเข้ม", ["horror", "vampire", "gothic"],
       hair="wavy", hair_col="black", top="dress", top_col="maroon", bottom="none", necklace=True, lips=(168, 28, 42), shoes="black", exp_back="cape_vampire", exp_back_col=(48, 24, 34), exp_acc_col=(196, 48, 62), ghost_face="vampire"),
    _c("hor_monster_hunter", "นักล่าอสูรโค้ตยาวหน้าไม้", ["horror", "action", "gothic"],
       hair="long", top="coat", top_col="brown", inner_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="cowboy_hat", exp_head_col=(58, 44, 38), exp_acc_col=(186, 152, 82), exp_back="quiver_arrows", exp_back_col=(96, 64, 42)),
    _c("hor_crypt_keeper", "คนเฝ้าสุสานใต้ดิน", ["horror", "gothic", "elder"],
       age="elder", build="thin", hair="bald", beard=True, beard_col="grey", top="robe", top_col="slate", bottom="none", shoes="bare", exp_back="cape_tattered", exp_back_col=(64, 68, 74), ghost_face="grim_reaper"),
    _c("hor_black_widow", "ฆาตกรหญิงชุดราตรีดำ", ["mystery", "villain"],
       hair="bob", top="dress", top_col="black", bottom="none", earrings=True, lips=(184, 38, 52), shoes="black", exp_head="bowler_hat", exp_head_col=(32, 32, 36), exp_acc_col=(196, 44, 58)),
    _c("hor_mad_scientist", "นักวิทยาศาสตร์สติเฟื่อง", ["horror", "scifi", "villain"],
       age="elder", hair="afro", hair_col="white", glasses="round", top="coat", top_col="white", inner_col="purple", bottom="pants", bottom_col="black", shoes="black"),
    _c("hor_forest_hermit", "ชายลึกลับกลางป่าลึก", ["horror", "forest", "mystery"],
       age="elder", hair="messy", hair_col="grey", beard=True, beard_col="grey", top="coat", top_col="olive", bottom="pants", bottom_col="brown", shoes="bare"),
    _c("hor_fog_ferryman", "คนพายเรือข้ามฟากในหมอก", ["horror", "ghost", "river"],
       hair="short", hat="conical", top="coat", top_col="slate", bottom="pants", bottom_col="black", shoes="bare", exp_back="cape_tattered", exp_back_col=(56, 66, 74), ghost_face="grim_reaper"),
    _c("hor_hotel_bell_ghost", "พนักงานโรงแรมร้างยุคเก่า", ["horror", "ghost"],
       hair="side", hat="cap", hat_col="slate", top="jacket", top_col="plum", bottom="pants", bottom_col="black", shoes="black", exp_front="chef_buttons", exp_acc_col=(186, 174, 126), ghost_face="black_eyed_kid"),
    _c("hor_swat_officer", "ตำรวจหน่วยสวาทชุดเกราะ", ["mystery", "action", "police"],
       build="big", hair="crew", hat="helmet", hat_col="black", top="jacket", top_col="black", bottom="pants", bottom_col="black", belt=True, shoes="black", exp_front="plate_armor", exp_acc_col=(72, 134, 214), exp_back="rifle_sling"),
    _c("hor_bomb_squad", "หน่วยกู้ระเบิดชุดป้องกัน", ["mystery", "action", "rescue"],
       build="big", hair="short", hat="helmet", hat_col="olive", top="coat", top_col="olive", bottom="pants", bottom_col="army", shoes="black", exp_front="plate_armor", exp_acc_col=(226, 186, 62)),
    _c("hor_interrogator", "เจ้าพนักงานสอบสวน", ["mystery", "detective"],
       hair="side", glasses="square", top="shirt", top_col="white", tie_col="slate", bottom="pants", bottom_col="black", belt=True, shoes="black"),
    _c("hor_archive_clerk", "เจ้าหน้าที่เก็บแฟ้มคดีลับ", ["mystery", "office"],
       age="elder", build="thin", hair="bald", glasses="round", top="cardigan", top_col="grey", inner_col="white", bottom="pants", bottom_col="slate", shoes="black"),
    _c("hor_midnight_driver", "คนขับแท็กซี่กะดึกเงียบขรึม", ["horror", "mystery", "city"],
       hair="short", stubble=True, top="shirt", top_col="slate", bottom="pants", bottom_col="black", shoes="black"),

    # ==================== 3. HISTORICAL & PERIOD (75) ====================
    _c("per_ayutthaya_warrior", "นักรบอยุธยา ดาบไขว้หลัง", ["period", "thai", "warrior"],
       build="big", hair="crew", mustache=True, hat="bandana", hat_col="red", top="shirt", top_col="maroon", bottom="sarong", bottom_col="indigo", shoes="bare", exp_back="twin_katana_back", exp_back_col=(96, 62, 42), exp_acc_col=(224, 184, 82)),
    _c("per_thai_noblewoman", "แม่หญิงอยุธยาห่มสไบทอง", ["period", "thai", "royal"],
       hair="long", top="sabai", top_col="plum", sash_col="yellow", bottom="sarong", bottom_col="maroon", earrings=True, necklace=True, shoes="bare", exp_front="thai_sabai_gold", exp_acc_col=(236, 198, 92)),
    _c("per_thai_king_guard", "ทหารรักษาพระองค์โบราณ", ["period", "thai", "royal", "warrior"],
       hair="crew", top="jacket", top_col="red", inner_col="yellow", bottom="sarong", bottom_col="maroon", shoes="bare", exp_head="chada_crown", exp_acc_col=(226, 186, 72), exp_front="royal_chain"),
    _c("per_thai_scribe", "อาลักษณ์หลวงถือสมุดข่อย", ["period", "thai", "scholar"],
       age="elder", build="thin", hair="crew", hair_col="grey", top="shirt", top_col="cream", bottom="sarong", bottom_col="indigo", shoes="bare"),
    _c("per_palace_cook", "แม่ครัวชาววังโบราณ", ["period", "thai", "food"],
       build="chubby", hair="bun", top="sabai", top_col="olive", bottom="sarong", bottom_col="brown", shoes="bare"),
    _c("per_mahout_war", "ควาญช้างศึกโบราณ", ["period", "thai", "warrior"],
       build="big", hair="crew", hat="bandana", hat_col="maroon", top="bare", bottom="sarong", bottom_col="brown", pakoma="red", shoes="bare"),
    _c("per_river_merchant", "พ่อค้าเรือสำเภาอยุธยา", ["period", "thai", "merchant"],
       build="chubby", hair="topknot", top="shirt", top_col="teal", bottom="sarong", bottom_col="khaki", shoes="bare"),
    _c("per_lanna_princess", "เจ้านางล้านนาปิ่นทอง", ["period", "thai", "lanna", "royal"],
       hair="bun", hat="flower", hat_col="yellow", top="blouse", top_col="cream", bottom="sarong", bottom_col="maroon", earrings=True, necklace=True, shoes="bare", exp_front="thai_sabai_gold", exp_acc_col=(234, 194, 88)),
    _c("per_lanna_warrior", "ขุนศึกเมืองเหนือ", ["period", "thai", "lanna", "warrior"],
       hair="topknot", mustache=True, top="shirt", top_col="indigo", bottom="pants", bottom_col="indigo", shoes="bare", exp_back="sword_sheath_back", exp_back_col=(104, 72, 46), exp_acc_col=(214, 178, 86)),
    _c("per_rattanakosin_lord", "ขุนนางรัตนโกสินทร์เสื้อราชปะแตน", ["period", "thai", "royal"],
       hair="side", mustache=True, top="jacket", top_col="white", bottom="sarong", bottom_col="navy", shoes="black", exp_front="medal_ribbons", exp_acc_col=(234, 196, 78)),
    _c("per_samurai_lord", "ขุนพลซามูไรหมวกคาบูโตะ", ["period", "japan", "warrior"],
       build="big", hair="topknot", mustache=True, top="coat", top_col="maroon", bottom="pants", bottom_col="black", shoes="sandal", exp_head="samurai_kabuto", exp_head_col=(52, 46, 54), exp_acc_col=(234, 192, 76), exp_back="samurai_flag", exp_back_col=(186, 48, 48), exp_front="plate_armor"),
    _c("per_ronin_wanderer", "โรนินพเนจรหมวกสานกว้าง", ["period", "japan", "warrior"],
       build="thin", hair="ponytail", stubble=True, top="robe", top_col="slate", bottom="pants", bottom_col="black", shoes="sandal", exp_head="wide_straw_samurai", exp_head_col=(204, 178, 122), exp_back="sword_sheath_back", exp_back_col=(62, 54, 48), exp_front="kimono_obi", exp_acc_col=(128, 72, 56)),
    _c("per_geisha_lady", "เกอิชากิโมโนถือร่มกระดาษ", ["period", "japan", "performer"],
       hair="bun", hat="flower", hat_col="red", top="robe", top_col="pink", bottom="none", lips=(206, 42, 56), shoes="sandal", exp_back="paper_umbrella", exp_back_col=(214, 72, 78), exp_acc_col=(244, 214, 126), exp_front="kimono_obi"),
    _c("per_shinobi_ninja", "นินจาเงาดำผ้าพันคอแดง", ["period", "japan", "ninja"],
       build="thin", hair="short", top="shirt", top_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="ninja_hood", exp_head_col=(36, 38, 44), exp_acc_col=(196, 48, 52), exp_back="twin_katana_back", exp_back_col=(48, 50, 56), exp_front="ninja_scarf"),
    _c("per_kunoichi", "คุโนะอิจินินจาหญิง", ["period", "japan", "ninja"],
       build="thin", hair="ponytail", top="shirt", top_col="indigo", bottom="pants", bottom_col="black", shoes="black", exp_front="ninja_scarf", exp_acc_col=(214, 78, 126), exp_back="sword_sheath_back", exp_back_col=(54, 48, 66)),
    _c("per_shinto_miko", "มิโกะศาลเจ้าญี่ปุ่น", ["period", "japan", "spiritual"],
       hair="long", top="blouse", top_col="white", bottom="longskirt", bottom_col="red", shoes="sandal", exp_front="kimono_obi", exp_acc_col=(206, 48, 48)),
    _c("per_tang_scholar", "บัณฑิตจีนโบราณ", ["period", "china", "scholar"],
       build="thin", hair="topknot", beard=True, top="robe", top_col="sky", bottom="none", shoes="black", exp_front="kimono_obi", exp_acc_col=(72, 112, 168)),
    _c("per_kungfu_master", "ปรมาจารย์กังฟูเคราขาว", ["period", "china", "martial"],
       age="elder", build="thin", hair="bald", hair_col="white", beard=True, beard_col="white", top="shirt", top_col="cream", bottom="pants", bottom_col="black", shoes="black", exp_front="kimono_obi", exp_acc_col=(186, 62, 52)),
    _c("per_chinese_opera", "นักแสดงงิ้วชุดปักทอง", ["period", "china", "performer"],
       hair="bun", top="robe", top_col="red", bottom="none", shoes="black", exp_head="feather_headdress", exp_head_col=(214, 54, 54), exp_acc_col=(236, 198, 76), exp_back="samurai_flag", exp_back_col=(236, 198, 76)),
    _c("per_wuxia_swordswoman", "จอมยุทธ์หญิงชุดขาวกระบี่หลัง", ["period", "china", "warrior"],
       build="thin", hair="half_up", top="robe", top_col="white", bottom="none", shoes="black", exp_back="sword_sheath_back", exp_back_col=(82, 128, 174), exp_acc_col=(218, 194, 116), exp_front="kimono_obi"),
    _c("per_medieval_knight", "อัศวินเกราะเหล็กโล่หลัง", ["period", "medieval", "warrior"],
       build="big", hair="short", top="coat", top_col="slate", bottom="pants", bottom_col="grey", shoes="black", exp_front="plate_armor", exp_acc_col=(218, 182, 72), exp_back="shield_round_back", exp_back_col=(168, 48, 48)),
    _c("per_paladin_gold", "พาลาดินผ้าคลุมทอง", ["period", "medieval", "warrior"],
       build="big", hair="side", hair_col="blonde", top="coat", top_col="cream", bottom="pants", bottom_col="grey", shoes="brown", exp_back="cape_royal", exp_back_col=(48, 92, 168), exp_acc_col=(236, 198, 76), exp_front="plate_armor"),
    _c("per_longbow_archer", "พลธนูยุคกลางสะพายแล่งลูกศร", ["period", "medieval", "warrior"],
       build="thin", hair="short", hat="hood", hat_col="green", top="shirt", top_col="olive", bottom="pants", bottom_col="brown", shoes="brown", exp_back="quiver_arrows", exp_back_col=(118, 82, 52), exp_acc_col=(214, 66, 58)),
    _c("per_blacksmith", "ช่างตีเหล็กผ้ากันเปื้อนหนัง", ["period", "medieval", "craft"],
       build="big", hair="messy", beard=True, top="tank", top_col="grey", apron="brown", bottom="pants", bottom_col="black", shoes="brown", exp_front="tool_belt", exp_acc_col=(142, 146, 152)),
    _c("per_tavern_keeper", "เจ้าของโรงเตี๊ยมยุคกลาง", ["period", "medieval", "shop"],
       build="chubby", hair="bald", mustache=True, top="shirt", top_col="cream", apron="maroon", bottom="pants", bottom_col="brown", shoes="brown"),
    _c("per_royal_king", "พระราชาสวมมงกุฎผ้าคลุมแดง", ["period", "medieval", "royal"],
       age="elder", build="chubby", hair="curly", hair_col="white", beard=True, beard_col="white", hat="crown", top="robe", top_col="maroon", bottom="none", shoes="brown", exp_back="cape_royal", exp_back_col=(168, 38, 48), exp_acc_col=(236, 198, 76), exp_front="royal_chain"),
    _c("per_royal_queen", "พระราชินีรัดเกล้าเพชร", ["period", "medieval", "royal"],
       hair="wavy", top="dress", top_col="purple", bottom="none", necklace=True, earrings=True, shoes="brown", exp_head="tiara_royal", exp_acc_col=(244, 212, 92), exp_back="cape_royal", exp_back_col=(116, 48, 134)),
    _c("per_court_jester", "ตัวตลกประจำราชสำนัก", ["period", "medieval", "comic"],
       build="thin", hair="short", top="shirt", top_col="red", bottom="pants", bottom_col="purple", shoes="brown", exp_head="jester_hat", exp_head_col=(198, 52, 58), exp_acc_col=(236, 192, 62)),
    _c("per_medieval_bard", "นักกวีพเนจรสะพายพิณ", ["period", "medieval", "music"],
       hair="wavy", hair_col="brown", hat="beret", hat_col="green", top="shirt", top_col="teal", bottom="pants", bottom_col="brown", shoes="brown", exp_back="guitar_back", exp_back_col=(168, 114, 66), exp_front="guitar_strap", exp_acc_col=(226, 186, 82)),
    _c("per_pirate_captain", "กัปตันโจรสลัดหมวกไบคอร์น", ["period", "pirate", "sea"],
       build="big", hair="long", beard=True, top="coat", top_col="maroon", inner_col="cream", bottom="pants", bottom_col="black", shoes="black", exp_head="pirate_bicorne", exp_head_col=(44, 38, 42), exp_acc_col=(232, 192, 76), exp_front="pirate_sash"),
    _c("per_pirate_mate", "ต้นหนโจรสลัดผ้าโพกหัว", ["period", "pirate", "sea"],
       hair="messy", hat="bandana", hat_col="red", earrings=True, top="shirt", top_col="cream", bottom="pants", bottom_col="navy", shoes="bare", exp_front="pirate_sash", exp_acc_col=(196, 52, 52)),
    _c("per_pirate_queen", "ราชินีโจรสลัดแห่งท้องทะเล", ["period", "pirate", "sea"],
       hair="wavy", hair_col="red", top="coat", top_col="navy", inner_col="cream", bottom="pants", bottom_col="brown", shoes="black", exp_head="pirate_bicorne", exp_head_col=(46, 56, 82), exp_acc_col=(236, 198, 86), exp_back="sword_sheath_back", exp_back_col=(96, 62, 42)),
    _c("per_viking_raider", "นักรบไวกิ้งหมวกเขาโค้ง", ["period", "viking", "warrior"],
       build="big", hair="braid", hair_col="blonde", beard=True, beard_col="blonde", top="coat", top_col="brown", bottom="pants", bottom_col="slate", shoes="brown", exp_head="viking_horn", exp_head_col=(118, 122, 128), exp_acc_col=(196, 158, 76), exp_back="shield_round_back", exp_back_col=(142, 92, 54)),
    _c("per_viking_shieldmaiden", "นักรบหญิงไวกิ้ง", ["period", "viking", "warrior"],
       hair="braid", hair_col="blonde", top="coat", top_col="teal", bottom="pants", bottom_col="brown", shoes="brown", exp_front="plate_armor", exp_acc_col=(214, 178, 82), exp_back="shield_round_back", exp_back_col=(62, 124, 134)),
    _c("per_roman_centurion", "นายร้อยโรมันหมวกหงอนแดง", ["period", "roman", "warrior"],
       build="big", hair="short", top="shirt", top_col="maroon", bottom="skirt", bottom_col="brown", shoes="sandal", exp_head="roman_galea", exp_head_col=(178, 184, 192), exp_acc_col=(206, 48, 48), exp_front="plate_armor", exp_back="cape_royal", exp_back_col=(176, 44, 48)),
    _c("per_roman_senator", "วุฒิสมาชิกโรมันผ้าโทก้า", ["period", "roman", "noble"],
       age="elder", hair="curly", hair_col="grey", top="robe", top_col="white", bottom="none", shoes="sandal", exp_front="thai_sabai_gold", exp_acc_col=(168, 52, 128)),
    _c("per_gladiator", "นักสู้แกลดิเอเตอร์", ["period", "roman", "warrior"],
       build="big", hair="crew", top="bare", bottom="shorts", bottom_col="brown", shoes="sandal", exp_back="shield_round_back", exp_back_col=(168, 138, 76), exp_acc_col=(218, 186, 98)),
    _c("per_egypt_pharaoh", "ฟาโรห์อียิปต์โบราณ", ["period", "egypt", "royal"],
       hair="short", top="bare", bottom="skirt", bottom_col="white", shoes="sandal", exp_head="pharaoh_nemes", exp_head_col=(48, 86, 168), exp_acc_col=(236, 196, 72), exp_front="royal_chain"),
    _c("per_egypt_priestess", "นักบวชหญิงอียิปต์", ["period", "egypt", "spiritual"],
       hair="bob", top="dress", top_col="cream", bottom="none", necklace=True, earrings=True, shoes="sandal", exp_front="royal_chain", exp_acc_col=(62, 176, 174)),
    _c("per_aztec_chief", "หัวหน้าเผ่าแอซเท็กขนนก", ["period", "ancient", "warrior"],
       build="big", hair="long", top="bare", bottom="skirt", bottom_col="teal", shoes="bare", exp_head="feather_headdress", exp_head_col=(52, 168, 124), exp_acc_col=(236, 196, 72), exp_front="royal_chain"),
    _c("per_greek_hoplite", "ทหารกรีกสปาร์ตัน", ["period", "greek", "warrior"],
       build="big", hair="short", beard=True, top="bare", bottom="skirt", bottom_col="maroon", shoes="sandal", exp_head="roman_galea", exp_head_col=(206, 168, 78), exp_acc_col=(186, 42, 42), exp_back="cape_royal", exp_back_col=(176, 38, 42)),
    _c("per_greek_philosopher", "นักปรัชญากรีกโบราณ", ["period", "greek", "scholar"],
       age="elder", hair="bald", hair_col="white", beard=True, beard_col="white", top="robe", top_col="cream", bottom="none", shoes="sandal"),
    _c("per_cowboy_sheriff", "นายอำเภอคาวบอยดาวทอง", ["period", "western", "law"],
       hair="short", mustache=True, top="shirt", top_col="beige", bottom="pants", bottom_col="denim", shoes="brown", exp_head="cowboy_hat", exp_head_col=(146, 102, 66), exp_acc_col=(232, 194, 78), exp_front="sheriff_badge"),
    _c("per_western_outlaw", "จอมโจรคาวบอยผ้าปิดปาก", ["period", "western", "villain"],
       build="thin", hair="messy", top="coat", top_col="brown", inner_col="black", bottom="pants", bottom_col="black", shoes="brown", exp_head="cowboy_hat", exp_head_col=(52, 46, 42), exp_acc_col=(196, 52, 48), exp_front="bandit_bandana"),
    _c("per_cowgirl_rancher", "คาวเกิร์ลฟาร์มม้า", ["period", "western"],
       hair="braid", hair_col="red", top="shirt", top_col="red", bottom="pants", bottom_col="denim", shoes="brown", exp_head="cowboy_hat", exp_head_col=(176, 134, 86), exp_acc_col=(82, 56, 38)),
    _c("per_victorian_gent", "สุภาพบุรุษวิกตอเรียหมวกทรงสูง", ["period", "victorian", "noble"],
       hair="side", mustache=True, top="coat", top_col="black", inner_col="cream", tie_col="maroon", bottom="pants", bottom_col="grey", shoes="black", exp_head="top_hat", exp_head_col=(36, 36, 42), exp_acc_col=(176, 54, 62)),
    _c("per_victorian_lady", "สุภาพสตรีวิกตอเรียชุดกระโปรงสุ่ม", ["period", "victorian", "noble"],
       hair="bun", top="dress", top_col="sky", bottom="none", necklace=True, earrings=True, shoes="black", exp_back="paper_umbrella", exp_back_col=(236, 224, 214), exp_acc_col=(196, 152, 168)),
    _c("per_steampunk_inventor", "นักประดิษฐ์สตีมพังก์แว่นก๊อกเกิล", ["period", "steampunk", "craft"],
       hair="messy", hair_col="brown", top="coat", top_col="brown", inner_col="cream", bottom="pants", bottom_col="khaki", shoes="brown", exp_head="top_hat", exp_head_col=(118, 76, 48), exp_acc_col=(214, 172, 76), exp_front="tool_belt", exp_back="jetpack_twin", exp_back_col=(154, 114, 66)),
    _c("per_steampunk_aviator", "นักบินเรือเหาะสตีมพังก์", ["period", "steampunk", "travel"],
       hair="pixie", top="jacket", top_col="brown", inner_col="beige", bottom="pants", bottom_col="khaki", scarf="cream", shoes="brown", exp_head="cyber_visor", exp_head_col=(112, 74, 46), exp_acc_col=(226, 184, 82)),
    _c("per_flapper_1920", "สาวแฟลปเปอร์ยุค 1920", ["period", "retro", "party"],
       hair="bob", hat="headband", hat_col="yellow", top="dress", top_col="maroon", bottom="none", necklace=True, lips=(196, 42, 56), shoes="black"),
    _c("per_old_diver", "นักประดาน้ำหมวกทองเหลืองยุคเก่า", ["period", "sea", "retro"],
       build="big", hair="short", top="coat", top_col="khaki", bottom="pants", bottom_col="khaki", shoes="brown", exp_head="diving_helmet", exp_head_col=(186, 146, 72), exp_acc_col=(118, 86, 44)),
    _c("per_musketeer", "ทหารเสือมัสเกตเทียร์ผ้าคลุมฟ้า", ["period", "europe", "warrior"],
       hair="wavy", mustache=True, top="coat", top_col="sky", inner_col="white", bottom="pants", bottom_col="navy", shoes="brown", exp_head="cowboy_hat", exp_head_col=(52, 62, 86), exp_acc_col=(244, 244, 244), exp_back="cape_royal", exp_back_col=(48, 108, 176)),
    _c("per_silk_road_trader", "พ่อค้าเส้นทางสายไหม", ["period", "merchant", "desert"],
       hair="short", beard=True, hat="cloth", hat_col="cream", top="robe", top_col="teal", bottom="pants", bottom_col="beige", shoes="sandal", exp_front="pirate_sash", exp_acc_col=(218, 168, 66)),
    _c("per_desert_nomad", "ชนเผ่าทะเลทรายผ้าโพกหัว", ["period", "desert", "travel"],
       build="thin", hair="short", hat="cloth", hat_col="beige", top="robe", top_col="indigo", bottom="none", shoes="sandal", exp_front="bandit_bandana", exp_acc_col=(196, 174, 134)),
    _c("per_royal_astronomer", "นักดาราศาสตร์หลวงยุคเก่า", ["period", "scholar", "science"],
       age="elder", hair="long", hair_col="white", beard=True, beard_col="white", top="robe", top_col="navy", bottom="none", shoes="black", exp_front="wizard_runes", exp_acc_col=(234, 206, 98)),
    _c("per_medieval_nun", "แม่ชียุคกลางผ้าคลุมขาวดำ", ["period", "medieval", "spiritual"],
       hair="shaved", hat="hood", hat_col="black", top="robe", top_col="black", bottom="none", shoes="black", exp_front="priest_stole", exp_acc_col=(236, 236, 232)),
    _c("per_medieval_monk", "นักบวชยุคกลางเสื้อคลุมน้ำตาล", ["period", "medieval", "spiritual"],
       build="chubby", hair="bald", top="robe", top_col="brown", bottom="none", shoes="sandal"),
    _c("per_peasant_farmer", "ชาวนายุคกลาง", ["period", "medieval", "village"],
       hair="messy", top="shirt", top_col="beige", bottom="pants", bottom_col="brown", shoes="bare"),
    _c("per_peasant_milkmaid", "หญิงสาวรีดนมวัวยุคเก่า", ["period", "medieval", "village"],
       hair="braid", top="dress", top_col="sky", apron="white", bottom="none", shoes="brown", blush=True),
    _c("per_mongol_rider", "นักรบมองโกลหมวกขนสัตว์", ["period", "asia", "warrior"],
       build="big", hair="braid", mustache=True, hat="beanie", hat_col="brown", top="coat", top_col="maroon", bottom="pants", bottom_col="brown", shoes="brown", exp_back="quiver_arrows", exp_back_col=(112, 74, 46), exp_acc_col=(226, 186, 72)),
    _c("per_joseon_scholar", "บัณฑิตโชซอนหมวกกัต", ["period", "korea", "scholar"],
       build="thin", hair="topknot", top="robe", top_col="cream", bottom="none", shoes="black", exp_head="bowler_hat", exp_head_col=(36, 36, 40), exp_acc_col=(62, 62, 68), exp_front="kimono_obi", exp_acc_col_2=(72, 118, 168)),
    _c("per_hanbok_lady", "สตรีชุดฮันบกโบราณ", ["period", "korea", "noble"],
       hair="bun", top="blouse", top_col="pink", bottom="longskirt", bottom_col="sky", shoes="white", blush=True),
    _c("per_thai_goldsmith", "ช่างทองอยุธยา", ["period", "thai", "craft"],
       hair="crew", top="shirt", top_col="beige", bottom="sarong", bottom_col="brown", shoes="bare"),
    _c("per_thai_drum_player", "คนตีกลองยาวงานบุญ", ["period", "thai", "music"],
       hair="short", hat="bandana", hat_col="yellow", top="shirt", top_col="red", pakoma="yellow", bottom="sarong", bottom_col="navy", shoes="bare"),
    _c("per_thai_puppeteer", "นายหนังตะลุงโบราณ", ["period", "thai", "south", "performer"],
       age="elder", hair="short", hair_col="grey", top="shirt", top_col="white", pakoma="maroon", bottom="sarong", bottom_col="indigo", shoes="bare"),
    _c("per_old_train_driver", "คนขับรถไฟหัวรถจักรไอน้ำ", ["period", "retro", "transport"],
       build="chubby", hair="short", mustache=True, hat="cap", hat_col="denim", top="uniform", top_col="denim", scarf="red", bottom="pants", bottom_col="denim", shoes="black"),
    _c("per_ww_aviator", "นักบินเครื่องบินใบพัดยุคเก่า", ["period", "retro", "travel"],
       hair="short", hat="helmet", hat_col="brown", top="jacket", top_col="brown", scarf="cream", bottom="pants", bottom_col="khaki", shoes="brown"),
    _c("per_newsboy_retro", "เด็กขายหนังสือพิมพ์ยุคเก่า", ["period", "retro", "child"],
       age="child", hair="messy", hat="beret", hat_col="grey", top="shirt", top_col="cream", bottom="shorts", bottom_col="brown", strap="brown", shoes="brown"),
    _c("per_renaissance_painter", "จิตรกรยุคเรอเนซองส์", ["period", "europe", "art"],
       hair="wavy", beard=True, hat="beret", hat_col="maroon", top="shirt", top_col="cream", bottom="pants", bottom_col="plum", shoes="brown"),
    _c("per_alchemist_old", "นักเล่นแร่แปรธาตุยุคเก่า", ["period", "medieval", "science"],
       age="elder", hair="messy", hair_col="white", glasses="round", top="robe", top_col="olive", apron="brown", bottom="none", shoes="brown", exp_front="crystal_pendant", exp_acc_col=(96, 214, 152)),
    _c("per_executioner", "เพชฌฆาตหมวกคลุมดำ", ["period", "medieval", "villain"],
       build="big", hair="short", hat="hood", hat_col="black", top="bare", bottom="pants", bottom_col="black", belt=True, shoes="black"),
    _c("per_herald_trumpeter", "ผู้ประกาศข่าวราชสำนัก", ["period", "medieval", "royal"],
       hair="short", top="shirt", top_col="yellow", bottom="pants", bottom_col="red", shoes="brown", exp_back="cape_royal", exp_back_col=(186, 48, 48), exp_acc_col=(236, 202, 78)),
    _c("per_ship_navigator", "ต้นหนเดินเรือแผนที่โบราณ", ["period", "sea", "travel"],
       hair="side", beard=True, top="coat", top_col="navy", inner_col="cream", bottom="pants", bottom_col="beige", shoes="brown", exp_front="trench_lapels", exp_acc_col=(224, 186, 86)),
    _c("per_innkeeper_f", "เถ้าแก่เนี้ยโรงเตี๊ยมจีน", ["period", "china", "shop"],
       hair="bun", top="blouse", top_col="maroon", bottom="pants", bottom_col="black", earrings=True, shoes="black", exp_front="kimono_obi", exp_acc_col=(226, 182, 76)),
    _c("per_monk_shaolin", "หลวงจีนวัดเส้าหลิน", ["period", "china", "martial"],
       hair="shaved", top="robe", top_col="orange", bottom="pants", bottom_col="orange", shoes="black", exp_front="shaman_beads", exp_acc_col=(128, 76, 44)),

    # ==================== 4. SCI-FI & FANTASY (75) ====================
    _c("sf_starship_captain", "กัปตันยานอวกาศ", ["scifi", "space", "leader"],
       hair="side", top="uniform", top_col="navy", bottom="pants", bottom_col="black", belt=True, shoes="black", exp_front="medal_ribbons", exp_acc_col=(236, 198, 76)),
    _c("sf_space_marine", "นาวิกโยธินอวกาศเกราะหนัก", ["scifi", "space", "warrior"],
       build="big", hair="crew", top="coat", top_col="slate", bottom="pants", bottom_col="slate", shoes="black", exp_head="space_helmet", exp_head_col=(82, 96, 118), exp_acc_col=(66, 214, 246), exp_front="plate_armor", exp_back="rifle_sling"),
    _c("sf_cyborg_hacker", "ไซบอร์กแฮกเกอร์ไวเซอร์นีออน", ["scifi", "cyberpunk", "tech"],
       build="thin", hair="undercut", hair_col="blue", top="jacket", top_col="black", inner_col="teal", bottom="pants", bottom_col="black", shoes="black", exp_head="cyber_visor", exp_head_col=(46, 50, 62), exp_acc_col=(62, 244, 224), exp_front="cyber_core"),
    _c("sf_neon_courier", "นักส่งของไซเบอร์พังก์เจ็ตแพ็ก", ["scifi", "cyberpunk", "city"],
       age="teen", hair="spiky", hair_col="red", top="jacket", top_col="yellow", inner_col="black", bottom="pants", bottom_col="black", shoes="white", exp_head="cyber_visor", exp_head_col=(42, 44, 52), exp_acc_col=(244, 88, 178), exp_back="jetpack_twin", exp_back_col=(62, 68, 82)),
    _c("sf_android_butler", "แอนดรอยด์พ่อบ้านแกนพลังงาน", ["scifi", "robot", "futuristic"],
       hair="side", hair_col="grey", top="suit", top_col="white", inner_col="slate", tie_col="sky", bottom="pants", bottom_col="white", shoes="black", exp_front="cyber_core", exp_acc_col=(72, 206, 248)),
    _c("sf_alien_diplomat", "ทูตต่างดาววงแหวนแสง", ["scifi", "alien", "space"],
       build="thin", hair="bald", top="robe", top_col="indigo", bottom="none", shoes="bare", exp_back="halo_wheel", exp_acc_col=(118, 244, 206), exp_front="crystal_pendant"),
    _c("sf_zerog_engineer", "วิศวกรยานอวกาศแขนกล", ["scifi", "space", "worker"],
       hair="ponytail", top="uniform", top_col="orange", bottom="pants", bottom_col="grey", shoes="black", exp_back="mechanical_arms", exp_back_col=(136, 146, 158), exp_acc_col=(244, 186, 62), exp_front="tool_belt"),
    _c("sf_astronaut_eva", "นักบินอวกาศชุดเดินอวกาศ", ["scifi", "space"],
       build="big", hair="short", top="coat", top_col="white", bottom="pants", bottom_col="white", shoes="grey", exp_head="space_helmet", exp_head_col=(218, 224, 232), exp_acc_col=(236, 128, 48), exp_back="oxygen_tank", exp_back_col=(204, 210, 218)),
    _c("sf_mech_pilot", "นักขับหุ่นยนต์ปลั๊กสูท", ["scifi", "mecha", "action"],
       age="teen", build="thin", hair="spiky", top="tee", top_col="red", bottom="pants", bottom_col="white", shoes="red", exp_head="cyber_visor", exp_head_col=(224, 62, 58), exp_acc_col=(246, 224, 86), exp_front="cyber_core"),
    _c("sf_bounty_hunter", "นักล่าค่าหัวกาแล็กซี", ["scifi", "space", "action"],
       hair="short", top="coat", top_col="olive", inner_col="brown", bottom="pants", bottom_col="brown", shoes="black", exp_head="cyber_visor", exp_head_col=(82, 92, 78), exp_acc_col=(236, 142, 52), exp_back="jetpack_twin", exp_back_col=(96, 104, 92)),
    _c("sf_synth_medic", "แพทย์ไซเบอร์ชุดนาโน", ["scifi", "medical", "cyberpunk"],
       hair="bob", hair_col="white", top="coat", top_col="white", inner_col="teal", bottom="pants", bottom_col="slate", shoes="white", exp_front="cyber_core", exp_acc_col=(82, 238, 178)),
    _c("sf_holo_idol", "ไอดอลโฮโลแกรมอนาคต", ["scifi", "music", "cyberpunk"],
       age="teen", hair="pigtails", hair_col=(82, 216, 232), top="dress", top_col="sky", bottom="none", shoes="white", exp_head="cat_headphones", exp_head_col=(236, 240, 248), exp_acc_col=(244, 102, 206), exp_back="halo_wheel"),
    _c("sf_time_traveler", "นักเดินทางข้ามเวลา", ["scifi", "mystery", "adventure"],
       hair="messy", glasses="round", top="coat", top_col="indigo", inner_col="cream", bottom="pants", bottom_col="brown", shoes="brown", exp_back="halo_wheel", exp_acc_col=(236, 198, 86), exp_front="crystal_pendant"),
    _c("sf_hazmat_bio", "นักวิทยาศาสตร์ชุดกันสารเคมี", ["scifi", "horror", "lab"],
       hair="short", top="coat", top_col="yellow", bottom="pants", bottom_col="yellow", shoes="black", exp_head="gas_mask_hood", exp_head_col=(224, 196, 62), exp_acc_col=(62, 66, 72)),
    _c("sf_drone_operator", "ผู้ควบคุมโดรนสอดแนม", ["scifi", "tech", "cyberpunk"],
       hair="undercut", top="hoodie", top_col="slate", bottom="pants", bottom_col="black", shoes="black", exp_head="vr_headset", exp_head_col=(54, 62, 74), exp_acc_col=(92, 234, 152)),
    _c("sf_orbital_sniper", "พลซุ่มยิงอวกาศผ้าคลุมพราง", ["scifi", "space", "action"],
       build="thin", hair="short", hat="hood", hat_col="slate", top="jacket", top_col="slate", bottom="pants", bottom_col="black", shoes="black", exp_back="rifle_sling", exp_acc_col=(96, 218, 246)),
    _c("sf_cyber_samurai", "ซามูไรไซเบอร์ดาบพลาสมา", ["scifi", "cyberpunk", "warrior"],
       hair="ponytail", top="coat", top_col="black", inner_col="red", bottom="pants", bottom_col="black", shoes="black", exp_head="cyber_visor", exp_head_col=(42, 42, 48), exp_acc_col=(244, 68, 88), exp_back="twin_katana_back", exp_back_col=(52, 54, 64)),
    _c("sf_postapoc_scav", "นักคุ้ยซากโลกหลังหายนะ", ["scifi", "postapoc", "survival"],
       hair="messy", top="jacket", top_col="brown", inner_col="olive", bottom="pants", bottom_col="khaki", shoes="brown", exp_head="gas_mask_hood", exp_head_col=(118, 92, 68), exp_acc_col=(196, 158, 92), exp_back="hiking_pack", exp_back_col=(98, 86, 64)),
    _c("sf_lab_ai_director", "ผู้อำนวยการศูนย์วิจัย AI", ["scifi", "lab", "office"],
       age="elder", hair="side", hair_col="white", glasses="square", top="coat", top_col="white", inner_col="navy", bottom="pants", bottom_col="slate", shoes="black", exp_front="cyber_core", exp_acc_col=(92, 186, 246)),
    _c("sf_mars_colonist", "ชาวอาณานิคมดาวอังคาร", ["scifi", "space"],
       hair="bob", top="jacket", top_col="brick", inner_col="cream", bottom="pants", bottom_col="grey", shoes="black", exp_head="space_helmet", exp_head_col=(176, 84, 62), exp_acc_col=(244, 212, 112)),
    _c("sf_cyber_ninja", "นินจาไซเบอร์แขนจักรกล", ["scifi", "cyberpunk", "ninja"],
       build="thin", hair="short", top="tee", top_col="navy", bottom="pants", bottom_col="black", shoes="black", exp_head="ninja_hood", exp_head_col=(36, 46, 68), exp_acc_col=(62, 232, 246), exp_back="mechanical_arms", exp_back_col=(68, 78, 96)),
    _c("sf_quantum_monk", "นักบวชควอนตัมวงแหวนพลังงาน", ["scifi", "spiritual", "futuristic"],
       hair="shaved", top="robe", top_col="cream", bottom="none", shoes="bare", exp_back="halo_wheel", exp_acc_col=(82, 212, 246), exp_front="cyber_core"),
    _c("sf_space_pirate", "สลัดอวกาศหมวกโค้ตอวกาศ", ["scifi", "space", "pirate"],
       hair="wavy", beard=True, top="coat", top_col="purple", inner_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="pirate_bicorne", exp_head_col=(68, 42, 92), exp_acc_col=(72, 236, 214), exp_front="pirate_sash"),
    _c("sf_cryo_survivor", "ผู้ตื่นจากแคปซูลแช่แข็ง", ["scifi", "space"],
       build="thin", hair="messy", top="tee", top_col="sky", bottom="pants", bottom_col="white", shoes="bare"),
    _c("sf_mutant_esper", "ผู้มีพลังจิตไซคิก", ["scifi", "fantasy", "psychic"],
       age="teen", hair="short", hair_col="white", top="coat", top_col="slate", inner_col="purple", bottom="pants", bottom_col="black", shoes="black", exp_back="ghost_wisps", exp_acc_col=(206, 112, 248)),
    _c("fan_elf_ranger", "เอลฟ์นักธนูแห่งป่าลึก", ["fantasy", "elf", "ranger"],
       build="thin", hair="long", hair_col="blonde", top="shirt", top_col="green", bottom="pants", bottom_col="brown", shoes="brown", exp_head="elf_circlet", exp_acc_col=(236, 202, 98), exp_back="quiver_arrows", exp_back_col=(104, 72, 46)),
    _c("fan_elf_queen", "ราชินีเอลฟ์ชุดขาวทอง", ["fantasy", "elf", "royal"],
       build="thin", hair="wavy", hair_col="white", top="dress", top_col="cream", bottom="none", shoes="bare", exp_head="elf_circlet", exp_acc_col=(244, 218, 126), exp_back="cape_royal", exp_back_col=(214, 232, 224)),
    _c("fan_dwarf_smith", "คนแคระช่างตีดาบเครายาว", ["fantasy", "dwarf", "craft"],
       age="child", build="chubby", hair="messy", hair_col="red", beard=True, beard_col="red", top="shirt", top_col="brown", apron="slate", bottom="pants", bottom_col="brown", shoes="brown", exp_head="viking_horn", exp_head_col=(134, 138, 146), exp_acc_col=(224, 178, 72), exp_front="tool_belt"),
    _c("fan_orc_berserker", "ออร์คนักรบคลั่งเกราะไหล่", ["fantasy", "orc", "warrior"],
       build="big", hair="mohawk", top="bare", bottom="pants", bottom_col="brown", shoes="bare", exp_front="plate_armor", exp_acc_col=(186, 62, 48), exp_back="sword_sheath_back", exp_back_col=(92, 76, 64)),
    _c("fan_fire_wizard", "พ่อมดอัคคีหมวกแหลมคทาไฟ", ["fantasy", "magic", "wizard"],
       age="elder", hair="long", hair_col="white", beard=True, beard_col="white", top="robe", top_col="maroon", bottom="none", shoes="brown", exp_head="wizard_hat", exp_head_col=(142, 38, 42), exp_acc_col=(246, 172, 54), exp_back="wizard_staff_back", exp_front="wizard_runes"),
    _c("fan_ice_sorceress", "จอมเวทน้ำแข็งชุดฟ้าคริสตัล", ["fantasy", "magic", "wizard"],
       hair="wavy", hair_col="white", top="dress", top_col="sky", bottom="none", shoes="white", exp_head="tiara_royal", exp_acc_col=(146, 226, 252), exp_back="cape_royal", exp_back_col=(118, 186, 224), exp_front="crystal_pendant"),
    _c("fan_dark_necromancer", "เนโครแมนเซอร์ผู้ปลุกวิญญาณ", ["fantasy", "magic", "villain"],
       build="thin", hair="long", hair_col="black", top="robe", top_col="black", bottom="none", shoes="black", exp_head="wizard_hat", exp_head_col=(36, 32, 46), exp_acc_col=(136, 236, 128), exp_back="ghost_wisps", exp_front="wizard_runes"),
    _c("fan_forest_druid", "ดรูอิดผู้พิทักษ์พงไพร", ["fantasy", "magic", "nature"],
       hair="curly", hair_col="brown", hat="flower", hat_col="green", top="robe", top_col="olive", bottom="none", shoes="bare", exp_back="wizard_staff_back", exp_acc_col=(112, 218, 108)),
    _c("fan_alchemist_girl", "นักปรุงยาแฟนตาซี", ["fantasy", "magic", "craft"],
       age="teen", hair="twin_buns", hair_col="red", glasses="round", top="blouse", top_col="cream", apron="teal", bottom="skirt", bottom_col="brown", shoes="brown", exp_front="crystal_pendant", exp_acc_col=(92, 232, 168)),
    _c("fan_guild_reception", "พนักงานกิลด์นักผจญภัย", ["fantasy", "town", "npc"],
       hair="ponytail", top="blouse", top_col="white", bottom="skirt", bottom_col="green", scarf="yellow", shoes="brown", blush=True),
    _c("fan_dragon_rider", "อัศวินขี่มังกรผ้าคลุมแดง", ["fantasy", "warrior", "dragon"],
       hair="spiky", top="coat", top_col="maroon", bottom="pants", bottom_col="black", shoes="black", exp_front="plate_armor", exp_acc_col=(236, 186, 62), exp_back="cape_royal", exp_back_col=(186, 46, 42)),
    _c("fan_fairy_queen", "ราชินีภูตน้อยปีกผีเสื้อ", ["fantasy", "fairy", "magic"],
       age="child", hair="wavy", hair_col="blonde", top="dress", top_col="mint", bottom="none", shoes="bare", exp_back="fairy_wings", exp_back_col=(156, 238, 206), exp_acc_col=(244, 212, 118), exp_head="tiara_royal"),
    _c("fan_angel_guardian", "เทวดาผู้พิทักษ์ปีกขาว", ["fantasy", "angel", "spiritual"],
       hair="long", hair_col="blonde", top="robe", top_col="white", bottom="none", shoes="bare", exp_head="angel_halo", exp_acc_col=(248, 218, 104), exp_back="angel_wings", exp_back_col=(244, 246, 250)),
    _c("fan_archangel_war", "อัครทูตสวรรค์เกราะทอง", ["fantasy", "angel", "warrior"],
       build="big", hair="wavy", hair_col="blonde", top="coat", top_col="cream", bottom="pants", bottom_col="white", shoes="brown", exp_head="angel_halo", exp_acc_col=(248, 208, 86), exp_back="angel_wings", exp_back_col=(248, 242, 224), exp_front="plate_armor"),
    _c("fan_demon_prince", "เจ้าชายปีศาจเขาดำปีกค้างคาว", ["fantasy", "demon", "villain"],
       hair="spiky", hair_col="black", top="coat", top_col="maroon", inner_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="demon_horns", exp_head_col=(56, 36, 44), exp_back="demon_wings", exp_back_col=(72, 32, 42), exp_acc_col=(224, 62, 72)),
    _c("fan_demon_lady", "ราชินีปีศาจเขาโค้ง", ["fantasy", "demon", "villain"],
       hair="long", hair_col="red", top="dress", top_col="black", bottom="none", lips=(186, 36, 56), shoes="black", exp_head="demon_horns", exp_head_col=(168, 42, 48), exp_back="demon_wings", exp_back_col=(58, 28, 38), exp_acc_col=(224, 178, 72)),
    _c("fan_hero_swordsman", "ผู้กล้าต่างโลกดาบศักดิ์สิทธิ์", ["fantasy", "hero", "warrior"],
       age="teen", hair="spiky", top="jacket", top_col="sky", inner_col="white", bottom="pants", bottom_col="navy", shoes="brown", exp_back="sword_sheath_back", exp_back_col=(58, 118, 196), exp_acc_col=(236, 202, 86), exp_front="plate_armor"),
    _c("fan_cleric_healer", "นักบวชหญิงสายฮีล", ["fantasy", "magic", "healer"],
       age="teen", hair="bob", hair_col="blonde", top="dress", top_col="white", bottom="none", shoes="brown", exp_front="priest_stole", exp_acc_col=(236, 198, 86), exp_back="wizard_staff_back"),
    _c("fan_thief_rogue", "จอมโจรโร้กผ้าคลุมเขียว", ["fantasy", "rogue", "adventure"],
       build="thin", hair="messy", hat="hood", hat_col="olive", top="shirt", top_col="slate", bottom="pants", bottom_col="black", shoes="brown", exp_front="ninja_scarf", exp_acc_col=(104, 152, 82)),
    _c("fan_witch_apprentice", "แม่มดฝึกหัดขี่ไม้กวาด", ["fantasy", "magic", "teen"],
       age="teen", hair="bob", hair_col="brown", top="dress", top_col="indigo", bottom="none", shoes="black", exp_head="witch_hat", exp_head_col=(54, 48, 92), exp_acc_col=(236, 186, 72), exp_back="broom_back"),
    _c("fan_rune_artificer", "ช่างอักขระเวทมนตร์", ["fantasy", "magic", "craft"],
       hair="side", glasses="round", top="coat", top_col="teal", inner_col="cream", bottom="pants", bottom_col="brown", shoes="brown", exp_front="wizard_runes", exp_acc_col=(112, 236, 218), exp_back="halo_wheel"),
    _c("fan_beast_tamer", "ผู้ฝึกสัตว์อสูร", ["fantasy", "ranger", "adventure"],
       hair="wild" if False else "messy", hat="bandana", hat_col="orange", top="tank", top_col="brown", bottom="shorts", bottom_col="khaki", shoes="brown", exp_front="shaman_beads", exp_acc_col=(224, 146, 62)),
    _c("fan_time_mage", "จอมเวทแห่งกาลเวลา", ["fantasy", "magic"],
       hair="long", hair_col="grey", top="robe", top_col="plum", bottom="none", shoes="black", exp_back="halo_wheel", exp_acc_col=(236, 206, 98), exp_head="wizard_hat", exp_head_col=(92, 52, 114)),
    _c("fan_shadow_assassin", "นักฆ่าแห่งเงา", ["fantasy", "assassin", "villain"],
       build="thin", hair="short", top="coat", top_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="ninja_hood", exp_head_col=(28, 28, 36), exp_acc_col=(156, 62, 214), exp_back="twin_katana_back", exp_back_col=(46, 36, 62)),
    _c("fan_celestial_dancer", "นางฟ้ากินรีร่ายรำ", ["fantasy", "thai", "angel"],
       hair="bun", top="sabai", top_col="yellow", bottom="sarong", bottom_col="pink", shoes="bare", exp_head="chada_crown", exp_acc_col=(244, 208, 86), exp_back="angel_wings", exp_back_col=(246, 224, 178)),
    _c("fan_sky_pirate_kid", "เด็กโจรสลัดลอยฟ้า", ["fantasy", "steampunk", "child"],
       age="child", hair="spiky", top="jacket", top_col="teal", inner_col="cream", bottom="shorts", bottom_col="brown", scarf="red", shoes="brown", exp_head="cyber_visor", exp_head_col=(128, 86, 52), exp_acc_col=(236, 198, 84)),
    _c("fan_crystal_sage", "ปราชญ์ผลึกคริสตัล", ["fantasy", "magic", "elder"],
       age="elder", hair="long", hair_col="white", beard=True, beard_col="white", top="robe", top_col="teal", bottom="none", shoes="bare", exp_front="crystal_pendant", exp_acc_col=(96, 236, 242), exp_back="wizard_staff_back"),
    _c("fan_goblin_merchant", "พ่อค้าก็อบลินแบกเป้สมบัติ", ["fantasy", "merchant", "comic"],
       age="child", build="thin", hair="bald", top="shirt", top_col="olive", bottom="shorts", bottom_col="brown", shoes="bare", exp_head="elf_circlet", exp_acc_col=(224, 186, 72), exp_back="hiking_pack", exp_back_col=(128, 92, 54)),
    _c("fan_werewolf_hunter", "นักล่ามนุษย์หมาป่า", ["fantasy", "horror", "action"],
       hair="messy", stubble=True, top="coat", top_col="slate", inner_col="maroon", bottom="pants", bottom_col="black", shoes="black", exp_head="cowboy_hat", exp_head_col=(52, 56, 66), exp_acc_col=(196, 206, 218), exp_back="sword_sheath_back", exp_back_col=(82, 86, 96)),
    _c("fan_mermaid_princess", "เงือกสาวแปลงร่างขึ้นบก", ["fantasy", "sea", "royal"],
       hair="wavy", hair_col="red", top="dress", top_col="teal", bottom="none", shoes="bare", exp_head="tiara_royal", exp_acc_col=(118, 234, 218), exp_front="crystal_pendant"),
    _c("fan_valkyrie_knight", "วัลคีรีนักรบสวรรค์", ["fantasy", "warrior", "angel"],
       hair="braid", hair_col="blonde", top="dress", top_col="sky", bottom="none", shoes="brown", exp_back="angel_wings", exp_back_col=(238, 244, 250), exp_front="plate_armor", exp_acc_col=(236, 198, 78)),
    _c("fan_star_oracle", "นักพยากรณ์หมู่ดาว", ["fantasy", "magic", "space"],
       hair="long", hair_col="blue", top="robe", top_col="navy", bottom="none", shoes="bare", exp_head="tiara_royal", exp_acc_col=(244, 224, 118), exp_back="halo_wheel"),
    _c("fan_thunder_monk", "นักสู้สายฟ้า", ["fantasy", "martial", "magic"],
       hair="spiky", top="tank", top_col="yellow", bottom="pants", bottom_col="navy", shoes="black", exp_back="halo_wheel", exp_acc_col=(248, 228, 86), exp_front="shaman_beads"),
    _c("fan_desert_genie", "จินนี่แห่งตะเกียงวิเศษ", ["fantasy", "magic", "desert"],
       build="big", hair="topknot", beard=True, top="bare", bottom="pants", bottom_col="sky", shoes="bare", exp_front="pirate_sash", exp_acc_col=(236, 196, 72), exp_back="ghost_wisps"),
    _c("fan_forest_sprite", "ภูตต้นไม้ตัวจิ๋ว", ["fantasy", "fairy", "nature"],
       age="child", hair="curly", hair_col="brown", hat="flower", hat_col="pink", top="dress", top_col="green", bottom="none", shoes="bare", exp_back="fairy_wings", exp_back_col=(186, 236, 134), exp_acc_col=(244, 206, 98)),
    _c("fan_black_knight", "อัศวินดำเกราะทมิฬ", ["fantasy", "warrior", "villain"],
       build="big", hair="short", top="coat", top_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="demon_horns", exp_head_col=(52, 54, 62), exp_back="cape_tattered", exp_back_col=(42, 34, 46), exp_front="plate_armor", exp_acc_col=(196, 52, 62)),
    _c("fan_royal_alchemist", "นักแปรธาตุราชสำนัก", ["fantasy", "magic", "royal"],
       hair="side", glasses="square", top="coat", top_col="purple", inner_col="white", bottom="pants", bottom_col="black", shoes="black", exp_front="crystal_pendant", exp_acc_col=(236, 178, 72)),
    _c("fan_portal_keeper", "ผู้เฝ้าประตูมิติ", ["fantasy", "scifi", "magic"],
       hair="short", hat="hood", hat_col="indigo", top="robe", top_col="indigo", bottom="none", shoes="black", exp_back="halo_wheel", exp_acc_col=(142, 126, 248), exp_front="wizard_runes"),
    _c("fan_phoenix_mage", "จอมเวทฟีนิกซ์ปีกเพลิง", ["fantasy", "magic", "fire"],
       hair="wavy", hair_col="red", top="robe", top_col="orange", bottom="none", shoes="brown", exp_back="angel_wings", exp_back_col=(236, 102, 48), exp_acc_col=(248, 212, 76), exp_front="crystal_pendant"),
    _c("fan_wind_dancer", "นักร่ายรำสายลม", ["fantasy", "magic", "air"],
       build="thin", hair="ponytail", top="sabai", top_col="mint", bottom="longskirt", bottom_col="sky", shoes="bare", exp_back="fairy_wings", exp_back_col=(198, 244, 248), exp_acc_col=(128, 216, 236)),
    _c("fan_stone_guardian", "ผู้พิทักษ์ศิลาโบราณ", ["fantasy", "warrior", "earth"],
       build="big", hair="bald", beard=True, beard_col="grey", top="coat", top_col="grey", bottom="pants", bottom_col="brown", shoes="brown", exp_front="plate_armor", exp_acc_col=(136, 196, 112), exp_back="shield_round_back", exp_back_col=(118, 122, 116)),
    _c("fan_dream_weaver", "ผู้ถักทอความฝัน", ["fantasy", "magic", "dream"],
       hair="long", hair_col="white", top="dress", top_col="lilac", bottom="none", shoes="bare", exp_back="ghost_wisps", exp_acc_col=(234, 178, 246), exp_head="angel_halo"),
    _c("sf_robot_explorer", "หุ่นสำรวจดาวเคราะห์", ["scifi", "robot", "space"],
       hair="short", top="jacket", top_col="yellow", inner_col="grey", bottom="pants", bottom_col="slate", shoes="black", exp_head="diving_helmet", exp_head_col=(214, 186, 68), exp_acc_col=(72, 214, 244), exp_back="mechanical_arms", exp_back_col=(128, 136, 146)),
    _c("sf_cyber_detective", "นักสืบไซเบอร์พังก์", ["scifi", "cyberpunk", "detective"],
       hair="side", top="coat", top_col="slate", inner_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="detective_trilby", exp_head_col=(52, 58, 72), exp_acc_col=(62, 224, 244), exp_front="cyber_core"),
    _c("sf_star_mechanic", "ช่างซ่อมยานอวกาศหญิง", ["scifi", "space", "worker"],
       hair="twin_buns", top="tank", top_col="orange", bottom="pants", bottom_col="denim", shoes="black", exp_front="tool_belt", exp_acc_col=(232, 186, 66), exp_head="cyber_visor", exp_head_col=(72, 78, 86)),
    _c("sf_gravity_skater", "นักสเกตแรงโน้มถ่วงศูนย์", ["scifi", "cyberpunk", "sport"],
       age="teen", hair="spiky", top="hoodie", top_col="teal", bottom="shorts", bottom_col="black", shoes="white", exp_back="jetpack_twin", exp_back_col=(56, 152, 168), exp_acc_col=(96, 246, 232)),
    _c("sf_alien_botanist", "นักพฤกษศาสตร์ต่างดาว", ["scifi", "space", "nature"],
       hair="curly", top="coat", top_col="mint", inner_col="white", bottom="pants", bottom_col="olive", shoes="white", exp_head="space_helmet", exp_head_col=(96, 174, 134), exp_acc_col=(186, 244, 118)),
    _c("sf_data_broker", "พ่อค้าข้อมูลใต้ดินไซเบอร์", ["scifi", "cyberpunk", "villain"],
       hair="undercut", top="suit", top_col="plum", inner_col="black", bottom="pants", bottom_col="black", shoes="black", exp_head="cyber_visor", exp_head_col=(48, 36, 62), exp_acc_col=(244, 96, 196)),
    _c("sf_clone_trooper", "ทหารโคลนชุดเกราะขาว", ["scifi", "space", "warrior"],
       build="big", hair="crew", top="coat", top_col="white", bottom="pants", bottom_col="white", shoes="black", exp_front="plate_armor", exp_acc_col=(52, 134, 218), exp_head="space_helmet", exp_head_col=(236, 238, 242), exp_back="rifle_sling"),
    _c("sf_solar_nomad", "คนเร่ร่อนแห่งทะเลทรายสุริยะ", ["scifi", "postapoc", "desert"],
       hair="short", hat="cloth", hat_col="orange", top="coat", top_col="beige", bottom="pants", bottom_col="brown", shoes="brown", exp_head="cyber_visor", exp_head_col=(136, 98, 62), exp_acc_col=(244, 192, 68), exp_back="cape_tattered", exp_back_col=(178, 128, 78)),
]

assert len(CHARACTERS_300) == 300, f"Expected 300 characters, got {len(CHARACTERS_300)}"


def install(_p):
    for cid, th, tags, spec in CHARACTERS_300:
        _p(cid, th, tags, **spec)
