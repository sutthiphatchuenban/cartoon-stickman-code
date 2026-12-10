# -*- coding: utf-8 -*-
"""Horror face & spectral head-detail painter for ghosts, undead and haunted characters.

Drawn in canonical stickman head space (unit circle radius = 1.0, centred at (0, 0))
AFTER `characters.draw_head(..., view="front")` so `tools/check_faces.py` continues to pass
100% cleanly on neutral heads while every ghost renders with genuinely chilling, atmospheric,
and unmistakable horror facial anatomy in scenes and catalog plates.
"""
import math
import cairo
from .core import TAU, src, glow, lit, mix, shade, INK


def _clip_head(c):
    c.arc(0, 0, .99, 0, TAU)
    c.clip()


def _soft_disk(c, x, y, rx, ry, col, alpha):
    c.save()
    c.translate(x, y)
    c.scale(rx, ry)
    g = cairo.RadialGradient(0, 0, .1, 0, 0, 1.0)
    g.add_color_stop_rgba(0, col[0] / 255, col[1] / 255, col[2] / 255, alpha)
    g.add_color_stop_rgba(1, col[0] / 255, col[1] / 255, col[2] / 255, 0.0)
    c.set_source(g)
    c.arc(0, 0, 1.0, 0, TAU)
    c.fill()
    c.restore()


def draw_ghost_face(c, P, s, L):
    gf = s.get("ghost_face")
    if not gf:
        return
    if isinstance(gf, str):
        gf = PRESETS.get(gf, {})
    k = P.k
    t = getattr(L, "t", 0.0)

    # 1. Base spectral pallor / hollow cheek shadow / upper-face horror dread shadow (clipped to head)
    c.save()
    _clip_head(c)

    pallor = gf.get("pallor")
    if pallor:
        src(c, lit(pallor, k), gf.get("pallor_a", .42))
        c.arc(0, 0, 1.02, 0, TAU)
        c.fill()

    # Wipe out friendly default features cleanly when doing a full horror face overhaul
    if gf.get("replace", True):
        base_col = lit(gf.get("base", (224, 232, 228)), k)
        src(c, base_col, .96)
        c.arc(0, 0, .98, 0, TAU)
        c.fill()
        # Subtle eerie rim shading (hollow gaunt look)
        g = cairo.RadialGradient(-.18, -.22, .12, 0, 0, 1.02)
        g.add_color_stop_rgba(0, 1, 1, 1, .14)
        g.add_color_stop_rgba(.65, 0, 0, 0, 0)
        g.add_color_stop_rgba(1, .04, .05, .08, .55)
        c.set_source(g)
        c.arc(0, 0, 1.0, 0, TAU)
        c.fill()

    # Gaunt sunken cheekbones
    if gf.get("gaunt", True):
        for side in (-1, 1):
            _soft_disk(c, side * .64, .34, .32, .22, (24, 26, 36), .36)

    # Classic Asian/Thai horror upper-face shadow dread (dark shadow over forehead & eyes)
    if gf.get("upper_shadow"):
        g = cairo.LinearGradient(0, -1.0, 0, .38)
        g.add_color_stop_rgba(0, .03, .03, .06, .88)
        g.add_color_stop_rgba(.62, .05, .05, .09, .74)
        g.add_color_stop_rgba(1, .05, .05, .09, 0.0)
        c.set_source(g)
        c.rectangle(-1.05, -1.05, 2.1, 1.5)
        c.fill()

    # Burnt / decayed half-face scar
    if gf.get("burnt"):
        _soft_disk(c, .44, -.05, .58, .78, (48, 22, 24), .72)
        _soft_disk(c, .48, .12, .42, .56, (26, 14, 16), .65)
        for dy in (-.34, -.10, .14, .36):
            P.line([(.22, dy), (.54, dy + .08), (.78, dy - .04)], (118, 26, 30), .028, smooth_=True)

    # Dark necrotic veins creeping from edges
    if gf.get("veins"):
        vc = lit(gf.get("vein_col", (52, 68, 86)), k)
        for pts in ([(-.92, -.22), (-.68, -.12), (-.52, -.20)],
                    [(.92, -.16), (.66, -.08), (.54, .06)],
                    [(-.78, .48), (-.52, .38), (-.36, .52)],
                    [(.76, .46), (.50, .42), (.34, .58)]):
            P.line(pts, vc, .022, .65, smooth_=True)

    # Cracked porcelain doll fractures
    if gf.get("cracks"):
        cc = (32, 28, 34)
        for pts in ([(-.62, -.68), (-.44, -.36), (-.34, -.08), (-.48, .28)],
                    [(-.44, -.36), (-.18, -.28)],
                    [(.58, -.52), (.42, -.14), (.54, .22), (.38, .58)],
                    [(.42, -.14), (.22, -.02)]):
            P.line(pts, cc, .024)

    # Forehead surgical stitches
    if gf.get("stitches"):
        P.line([(-.56, -.54), (.56, -.48)], (34, 28, 32), .030, smooth_=True)
        for x0 in (-.42, -.24, -.06, .12, .30, .46):
            P.line([(x0, -.60), (x0 + .03, -.42)], (34, 28, 32), .022)

    # Blood splatters on face
    if gf.get("blood_splatter"):
        bc = (158, 18, 26)
        for bx, by, br in ((-.52, .22, .06), (.48, -.24, .05), (.56, .34, .07), (-.28, -.46, .04), (.18, .66, .055)):
            P.circ(bx, by, br, bc, False, a=.82)
        P.line([(.48, -.24), (.50, .18)], bc, .026, .8)

    # 2. EYES
    eye_mode = gf.get("eyes", "void_sockets")
    ey = gf.get("eye_y", .04)
    ex = gf.get("eye_x", .36)

    if eye_mode == "faceless":
        pass  # Slender Man: completely blank eerie white face
    elif eye_mode == "void_sockets":
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .04, .29, .26, (18, 16, 26), .82)
            P.ell(side * ex, ey, .19, .22, (12, 10, 16), False)
            # Tiny chilling white pinpoint pupil
            P.circ(side * ex, ey + .01, .032, (242, 246, 255), False)
    elif eye_mode == "hollow_bleed":
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .05, .30, .27, (38, 12, 18), .85)
            P.ell(side * ex, ey, .19, .22, (10, 8, 12), False)
            P.circ(side * ex, ey, .034, (238, 56, 62), False)
            glow(c, side * ex, ey, .18, (238, 42, 48), .45)
            # Thick crimson tears running down cheeks
            P.line([(side * (ex - .04), ey + .18), (side * (ex - .06), ey + .54), (side * (ex - .03), ey + .78)], (152, 14, 22), .055, smooth_=True)
            P.line([(side * (ex + .05), ey + .16), (side * (ex + .08), ey + .44)], (128, 12, 18), .032, smooth_=True)
    elif eye_mode == "black_ichor":
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .06, .30, .28, (14, 14, 20), .90)
            P.ell(side * ex, ey, .20, .23, (8, 8, 12), False)
            # Glossy black tears streaming down
            P.line([(side * (ex - .03), ey + .18), (side * (ex - .05), ey + .62), (side * (ex - .02), ey + .86)], (14, 14, 20), .062, smooth_=True)
            P.line([(side * (ex + .06), ey + .18), (side * (ex + .09), ey + .48)], (18, 18, 24), .035, smooth_=True)
            P.circ(side * ex - .05, ey - .06, .028, (196, 214, 224), False, a=.65)
    elif eye_mode == "rolled_white":
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .04, .30, .25, (28, 26, 38), .75)
            P.ell(side * ex, ey, .20, .18, (242, 246, 242), True)
            # Faint bloodshot veins + sliver of iris rolled up under upper lid
            P.line([(side * ex - .14, ey + .02), (side * ex - .06, ey + .04)], (186, 42, 46), .016)
            P.line([(side * ex + .14, ey + .01), (side * ex + .07, ey + .03)], (186, 42, 46), .016)
            P.ell(side * ex, ey - .13, .08, .04, (56, 58, 66), False, a=.65)
    elif eye_mode == "glow_red":
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .03, .30, .25, (22, 10, 14), .88)
            P.ell(side * ex, ey, .20, .19, (18, 8, 12), False)
            glow(c, side * ex, ey, .30, (248, 42, 48), .62)
            P.circ(side * ex, ey, .085, (238, 46, 52), False)
            P.circ(side * ex, ey, .036, (255, 224, 168), False)
    elif eye_mode == "glow_green":
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .03, .29, .24, (14, 26, 20), .82)
            P.ell(side * ex, ey, .19, .18, (14, 22, 18), False)
            glow(c, side * ex, ey, .30, (108, 255, 148), .58)
            P.circ(side * ex, ey, .082, (118, 248, 152), False)
            P.circ(side * ex, ey, .032, (236, 255, 240), False)
    elif eye_mode == "glow_ice":
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .04, .28, .24, (22, 34, 52), .78)
            P.ell(side * ex, ey, .19, .18, (18, 28, 42), False)
            glow(c, side * ex, ey, .28, (132, 226, 255), .58)
            P.circ(side * ex, ey, .078, (156, 232, 255), False)
            P.circ(side * ex, ey, .030, (255, 255, 255), False)
    elif eye_mode == "valak_nun":
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .05, .34, .29, (12, 12, 16), .94)
            P.ell(side * ex, ey, .21, .17, (12, 10, 14), False)
            glow(c, side * ex, ey, .26, (246, 206, 58), .58)
            P.circ(side * ex, ey, .082, (238, 198, 52), False)
            P.circ(side * ex, ey, .032, (16, 14, 18), False)
            # Severe angry dark brow ridge
            P.line([(side * (ex - .20), ey - .16), (side * (ex + .18), ey - .26)], (16, 14, 20), .075)
    elif eye_mode == "wide_manic":
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .07, .32, .28, (32, 24, 34), .82)
            P.circ(side * ex, ey, .22, (244, 242, 236), True)
            # Bloodshot lines
            for ang in (0.2, 1.3, 2.7, 3.8, 5.2):
                P.line([(side * ex + math.cos(ang) * .20, ey + math.sin(ang) * .20),
                        (side * ex + math.cos(ang) * .11, ey + math.sin(ang) * .11)], (192, 42, 46), .015)
            P.circ(side * ex, ey, .052, (16, 14, 18), False)
            P.circ(side * ex - .015, ey - .015, .018, (255, 255, 255), False)
    elif eye_mode == "button_stitched":
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .04, .26, .24, (36, 24, 30), .58)
            P.circ(side * ex, ey, .20, (20, 18, 24), True)
            P.circ(side * ex, ey, .15, None, (62, 58, 68))
            P.line([(side * ex - .06, ey - .06), (side * ex + .06, ey + .06)], (218, 212, 198), .028)
            P.line([(side * ex + .06, ey - .06), (side * ex - .06, ey + .06)], (218, 212, 198), .028)
    elif eye_mode == "skull_sockets":
        for side in (-1, 1):
            P.ell(side * ex, ey, .23, .25, (14, 12, 18), False)
            if gf.get("eye_glow"):
                gc = gf["eye_glow"]
                glow(c, side * ex, ey, .24, gc, .55)
                P.circ(side * ex, ey, .055, gc, False)
        # Skeletal nasal cavity
        P.poly([(0, ey + .18), (-.08, ey + .36), (.08, ey + .36)], (18, 16, 22), False)
    elif eye_mode == "slit_cat":
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .03, .28, .22, (24, 14, 20), .82)
            gc = gf.get("eye_glow", (246, 186, 48))
            glow(c, side * ex, ey, .24, gc, .5)
            P.ell(side * ex, ey, .19, .14, gc, True)
            P.ell(side * ex, ey, .038, .13, (14, 10, 14), False)
    elif eye_mode == "nang_ram_stare":
        # Chilling Thai horror cinema upward-glaring stare (deeply sunken hollow sockets, cold dead pinpoint pupils)
        for side in (-1, 1):
            # Heavy bruised hollow eye sockets & sunken dark under-eye rings
            _soft_disk(c, side * ex, ey + .04, .38, .32, (10, 8, 14), .96)
            _soft_disk(c, side * ex, ey + .16, .30, .20, (24, 14, 18), .76)
            # Narrow menacing almond sclera peeking out from beneath lowered dark lid
            P.curve([
                (side * (ex - .22), ey + .02),
                (side * ex, ey - .05),
                (side * (ex + .21), ey + .01),
                (side * ex, ey + .12),
            ], (216, 214, 202), False)
            # Small cold dead staring iris tucked right under the heavy upper lid (Kubrick/Thai ghost stare!)
            P.circ(side * ex, ey + .01, .062, (12, 10, 14), False)
            P.circ(side * ex, ey + .01, .028, (3, 2, 5), False)
            # Faint eerie cold micro-glint (no cute anime highlight)
            P.circ(side * ex - .018, ey - .010, .010, (210, 198, 178), False)
            # Heavy dark eyelid crease & severe downward-slanted Thai arched brow
            P.line([(side * (ex - .24), ey + .01), (side * ex, ey - .07), (side * (ex + .23), ey + .00)],
                   (12, 10, 14), .055, smooth_=True)
            P.line([(side * (ex - .24), ey - .12), (side * (ex + .04), ey - .23), (side * (ex + .24), ey - .16)],
                   (16, 12, 16), .052, smooth_=True)
        # Subtle dark tear-trough & nasal bridge shadow for gaunt skull-like depth
        P.line([(-.08, ey - .04), (-.05, ey + .28)], (28, 24, 28), .028, .65, smooth_=True)
        P.line([(.08, ey - .04), (.05, ey + .28)], (28, 24, 28), .028, .65, smooth_=True)
    else:
        # Sinister shadowed eyes with tiny gleaming pinpoint
        for side in (-1, 1):
            _soft_disk(c, side * ex, ey + .04, .30, .24, (16, 14, 22), .86)
            P.ell(side * ex, ey, .18, .15, (12, 10, 16), False)
            P.circ(side * ex, ey, .036, (238, 246, 255), False)

    # Heavy sinister brows if not valak/faceless/nang_ram_stare
    if eye_mode not in ("faceless", "valak_nun", "skull_sockets", "button_stitched", "nang_ram_stare"):
        brow_style = gf.get("brow", "angry")
        for side in (-1, 1):
            if brow_style == "angry":
                P.line([(side * (ex - .18), ey - .18), (side * (ex + .18), ey - .28)], (24, 20, 26), .055)
            elif brow_style == "sad":
                P.line([(side * (ex - .16), ey - .28), (side * (ex + .18), ey - .16)], (24, 20, 26), .048)

    # Subtle skeletal/gaunt nose shadow
    if eye_mode not in ("faceless", "skull_sockets"):
        P.line([(-.03, ey + .16), (0, ey + .30), (.05, ey + .28)], (56, 52, 60), .024, smooth_=True)

    # 3. MOUTH
    m_mode = gf.get("mouth", "scream_void")
    my = gf.get("mouth_y", .54)

    if eye_mode == "faceless" or m_mode == "none":
        pass
    elif m_mode == "slit_blood":
        # Kuchisake-onna cheek-to-cheek bloody slashed grin
        P.line([(-.86, my - .16), (-.42, my + .04), (0, my + .08), (.42, my + .04), (.86, my - .16)], (152, 16, 24), .12, smooth_=True)
        P.line([(-.84, my - .16), (-.42, my + .04), (0, my + .08), (.42, my + .04), (.84, my - .16)], (24, 8, 12), .048, smooth_=True)
        for dx in (-.64, -.44, -.22, 0, .22, .44, .64):
            P.line([(dx, my - .05), (dx, my + .11)], (236, 228, 214), .022)
        for dx in (-.52, -.12, .34, .66):
            P.line([(dx, my + .06), (dx + .02, my + .34)], (152, 14, 22), .036, smooth_=True)
    elif m_mode == "wide_unhinged":
        # Unnaturally stretched gaping black scream jaw
        P.curve([(-.36, my - .12), (.36, my - .12), (.42, my + .32), (0, my + .44), (-.42, my + .32)], (12, 8, 14), True)
        for dx in (-.24, -.12, 0, .12, .24):
            P.poly([(dx - .04, my - .12), (dx, my - .01), (dx + .04, my - .12)], (228, 222, 206), False)
            P.poly([(dx - .04, my + .34), (dx, my + .23), (dx + .04, my + .34)], (228, 222, 206), False)
    elif m_mode == "creepy_grin_teeth":
        P.curve([(-.56, my - .08), (0, my + .06), (.56, my - .08), (.44, my + .20), (0, my + .26), (-.44, my + .20)], (18, 10, 14), True)
        P.curve([(-.48, my - .04), (0, my + .08), (.48, my - .04), (.38, my + .14), (0, my + .18), (-.38, my + .14)], (236, 230, 216), False)
        for dx in (-.32, -.16, 0, .16, .32):
            P.line([(dx, my - .02), (dx, my + .18)], (24, 16, 20), .024)
    elif m_mode == "stitched_shut":
        P.line([(-.46, my), (.46, my)], (26, 20, 24), .045, smooth_=True)
        for dx in (-.36, -.20, -.04, .12, .28):
            P.line([(dx - .04, my - .10), (dx + .04, my + .10)], (22, 18, 22), .030)
            P.line([(dx + .04, my - .10), (dx - .04, my + .10)], (22, 18, 22), .030)
    elif m_mode == "blood_drip_mouth":
        P.ell(0, my + .04, .30, .15, (28, 8, 12), True)
        for dx in (-.16, .16):
            P.poly([(dx - .05, my - .08), (dx, my + .08), (dx + .05, my - .08)], (244, 240, 232), False)
        for dx, ln in ((-.20, .38), (-.04, .46), (.14, .34), (.24, .26)):
            P.line([(dx, my + .10), (dx + .01, my + ln)], (158, 14, 22), .048, smooth_=True)
    elif m_mode == "long_tongue":
        P.ell(0, my, .28, .20, (14, 8, 12), True)
        # Long grotesque tongue hanging past chin (drawn outside clip later too)
        P.curve([(-.13, my + .02), (.13, my + .02), (.10, my + .44), (0, my + .50), (-.10, my + .44)], (168, 42, 54), True)
        P.line([(0, my + .06), (0, my + .42)], (104, 22, 30), .024)
    elif m_mode == "fangs_blood":
        P.line([(-.42, my - .04), (0, my + .08), (.42, my - .04)], (146, 18, 28), .055, smooth_=True)
        for side in (-1, 1):
            P.poly([(side * .20 - .05, my + .01), (side * .20, my + .22), (side * .20 + .05, my + .01)], (246, 244, 238), True)
            P.line([(side * .20, my + .18), (side * .22, my + .38)], (162, 16, 24), .032, smooth_=True)
    elif m_mode == "scream_void":
        P.ell(0, my + .08, .24, .32, (10, 8, 14), True)
        _soft_disk(c, 0, my + .08, .32, .38, (18, 14, 24), .55)
    elif m_mode == "needle_mouth":
        _soft_disk(c, 0, my + .02, .22, .16, (36, 30, 36), .55)
        P.circ(0, my + .02, .055, (12, 10, 14), True)
    elif m_mode == "clown_slash":
        # Pennywise-style crimson painted grin sweeping upward
        P.line([(-.62, my - .22), (-.32, my + .08), (0, my + .12), (.32, my + .08), (.62, my - .22)], (186, 22, 28), .11, smooth_=True)
        P.line([(-.48, my - .08), (0, my + .10), (.48, my - .08)], (20, 8, 12), .055, smooth_=True)
        for side in (-1, 1):
            P.line([(side * ex, ey + .18), (side * .48, my - .06)], (186, 22, 28), .045, smooth_=True)
        P.circ(0, ey + .24, .11, (196, 24, 30), True)
    elif m_mode == "rotten_jaw":
        P.rect(-.34, my - .08, .68, .24, (24, 16, 18), True, r=.08)
        for dx in (-.24, -.10, .06, .20):
            P.rect(dx - .045, my - .07, .09, .11, (206, 198, 162), False)
            P.rect(dx - .04, my + .06, .08, .09, (192, 184, 148), False)
    elif m_mode == "nang_ram_lips":
        # Cold dead classical Thai dark-blood-crimson Cupid's bow lips set in subtle grimace
        P.curve([(-.28, my + .06), (-.11, my - .04), (0, my - .01), (.11, my - .04), (.28, my + .06),
                 (.13, my + .11), (0, my + .12), (-.13, my + .11)], (118, 18, 26), True)
        P.line([(-.28, my + .06), (0, my + .02), (.28, my + .06)], (28, 6, 10), .030, smooth_=True)
    else:
        # Cold dead bluish corpse lips
        P.line([(-.34, my + .04), (0, my - .02), (.34, my + .04)], (62, 64, 78), .052, smooth_=True)

    # 4. STRINGY WET GHOST HAIR STRANDS ACROSS FACE
    if gf.get("stringy_hair"):
        hc = lit(gf.get("hair_strands_col", (18, 18, 24)), k)
        side_bias = gf.get("hair_bias", 0)  # -1 left heavy, 0 both, 1 right heavy
        strands = [
            [(-.76, -.84), (-.64, -.18), (-.70, .48), (-.60, .92)],
            [(-.56, -.92), (-.44, -.28), (-.52, .32), (-.42, .78)],
            [(.58, -.90), (.48, -.26), (.56, .34), (.46, .82)],
            [(.78, -.82), (.66, -.16), (.72, .48), (.62, .92)],
        ]
        if side_bias <= 0:
            strands.append([(-.32, -.96), (-.24, -.36), (-.34, .22), (-.22, .68)])
        if side_bias >= 0:
            strands.append([(.30, -.96), (.22, -.34), (.32, .24), (.20, .70)])
        for pts in strands:
            P.line(pts, hc, .062, .92, smooth_=True)

    c.restore()  # end head clip

    # 5. OUTSIDE-CLIP EXTRAS (dangling long tongue past chin, forehead talisman paper, eerie rim aura)
    if m_mode == "long_tongue":
        sw = math.sin(t * 2.8) * .06
        P.curve([(-.12, my + .16), (.12, my + .16), (.09 + sw, my + .96), (sw, my + 1.12), (-.09 + sw, my + .96)], (168, 36, 48), True)
        P.line([(0, my + .22), (sw, my + .98)], (102, 18, 28), .024, smooth_=True)

    if gf.get("talisman"):
        sw = math.sin(t * 2.2) * .04
        P.poly([(-.24, -.86), (.24, -.86), (.26 + sw, .16), (-.22 + sw, .16)], (232, 198, 72), True, shade=.3)
        for y0 in (-.66, -.46, -.26, -.06):
            P.line([(-.12 + sw * .3, y0), (.12 + sw * .3, y0 + .05)], (186, 28, 32), .036)
        P.line([(0, -.74), (sw * .5, .04)], (186, 28, 32), .032)

    aura = gf.get("aura")
    if aura:
        glow(c, 0, 0, 1.45, aura, .28)


# Named reusable horror face presets (so any character/creature can reference by name or dict)
PRESETS = {
    "krasue": dict(base=(206, 224, 212), upper_shadow=True, veins=True, eyes="glow_green", mouth="blood_drip_mouth", stringy_hair=True, aura=(108, 255, 148)),
    "phi_pop": dict(base=(210, 204, 198), upper_shadow=True, veins=True, blood_splatter=True, eyes="glow_red", mouth="blood_drip_mouth", stringy_hair=True, aura=(224, 48, 52)),
    "mae_nak": dict(base=(214, 218, 214), upper_shadow=True, eyes="hollow_bleed", mouth="cold_dead", stringy_hair=True, aura=(134, 218, 178)),
    "nang_tani": dict(base=(198, 226, 202), upper_shadow=True, eyes="glow_green", mouth="creepy_grin_teeth", stringy_hair=True, aura=(118, 246, 142)),
    "nang_takhian": dict(base=(216, 210, 198), upper_shadow=True, eyes="hollow_bleed", mouth="creepy_grin_teeth", stringy_hair=True, aura=(236, 186, 92)),
    "nang_ram": dict(base=(238, 236, 232), upper_shadow=True, eyes="hollow_bleed", mouth="slit_blood", aura=(214, 52, 58)),
    "nang_ram_cinema": dict(base=(214, 210, 194), upper_shadow=True, gaunt=True, eyes="nang_ram_stare", mouth="nang_ram_lips", eye_y=.08, mouth_y=.56),
    "phi_krahang": dict(base=(186, 172, 154), upper_shadow=True, veins=True, eyes="glow_red", mouth="creepy_grin_teeth", aura=(236, 128, 48)),
    "phi_pret": dict(base=(188, 192, 182), upper_shadow=True, gaunt=True, veins=True, eyes="void_sockets", mouth="needle_mouth"),
    "phi_tai_hong": dict(base=(204, 206, 202), burnt=True, blood_splatter=True, eyes="wide_manic", mouth="scream_void"),
    "phi_drowned": dict(base=(168, 202, 204), upper_shadow=True, veins=True, eyes="black_ichor", mouth="scream_void", stringy_hair=True, aura=(96, 206, 224)),
    "phi_phong": dict(base=(186, 212, 188), upper_shadow=True, eyes="glow_green", mouth="blood_drip_mouth", aura=(112, 255, 146)),
    "phi_am": dict(base=(32, 30, 40), eyes="glow_red", mouth="scream_void", aura=(186, 36, 48)),
    "phi_hanging_tongue": dict(base=(204, 214, 210), upper_shadow=True, veins=True, eyes="rolled_white", mouth="long_tongue", stringy_hair=True),
    "phi_schoolgirl": dict(base=(218, 224, 220), upper_shadow=True, blood_splatter=True, eyes="hollow_bleed", mouth="cold_dead", stringy_hair=True, hair_bias=-1),
    "phi_nurse": dict(base=(220, 224, 222), upper_shadow=True, blood_splatter=True, eyes="void_sockets", mouth="stitched_shut"),
    "phi_bride": dict(base=(224, 228, 226), upper_shadow=True, eyes="hollow_bleed", mouth="scream_void", stringy_hair=True),
    "phi_kid": dict(base=(214, 220, 218), upper_shadow=True, eyes="black_ichor", mouth="creepy_grin_teeth"),
    "phi_kuman": dict(base=(222, 188, 102), upper_shadow=True, eyes="glow_red", mouth="creepy_grin_teeth", aura=(246, 198, 72)),
    "phi_elder": dict(base=(206, 210, 206), upper_shadow=True, veins=True, eyes="wide_manic", mouth="creepy_grin_teeth", stringy_hair=True),
    "phi_monk": dict(base=(202, 208, 202), upper_shadow=True, veins=True, eyes="rolled_white", mouth="cold_dead"),
    "phi_shaman": dict(base=(204, 198, 192), upper_shadow=True, veins=True, eyes="glow_red", mouth="creepy_grin_teeth", aura=(206, 48, 48)),
    "phi_possessed": dict(base=(212, 218, 212), veins=True, eyes="rolled_white", mouth="wide_unhinged"),
    "zombie": dict(base=(162, 186, 152), veins=True, blood_splatter=True, eyes="rolled_white", mouth="rotten_jaw"),
    "jiangshi": dict(base=(182, 196, 186), upper_shadow=True, eyes="glow_red", mouth="fangs_blood", talisman=True),
    "sadako": dict(base=(218, 224, 224), upper_shadow=True, eyes="void_sockets", mouth="scream_void", stringy_hair=True, hair_bias=-1),
    "kuchisake": dict(base=(234, 234, 232), upper_shadow=True, eyes="wide_manic", mouth="slit_blood", stringy_hair=True),
    "kayako": dict(base=(224, 228, 226), upper_shadow=True, blood_splatter=True, eyes="wide_manic", mouth="wide_unhinged", stringy_hair=True),
    "hanako": dict(base=(222, 226, 224), upper_shadow=True, eyes="hollow_bleed", mouth="cold_dead"),
    "yuki_onna": dict(base=(214, 234, 246), upper_shadow=True, eyes="glow_ice", mouth="cold_dead", stringy_hair=True, aura=(134, 224, 255)),
    "hachishaku": dict(base=(232, 234, 232), upper_shadow=True, eyes="void_sockets", mouth="creepy_grin_teeth"),
    "valak_nun": dict(base=(228, 230, 226), upper_shadow=True, eyes="valak_nun", mouth="creepy_grin_teeth", aura=(196, 168, 62)),
    "annabelle": dict(base=(238, 232, 224), cracks=True, eyes="wide_manic", mouth="creepy_grin_teeth"),
    "penny_clown": dict(base=(238, 236, 230), cracks=True, eyes="slit_cat", eye_glow=(246, 198, 48), mouth="clown_slash"),
    "bloody_mary": dict(base=(224, 222, 224), upper_shadow=True, blood_splatter=True, eyes="hollow_bleed", mouth="blood_drip_mouth", stringy_hair=True),
    "la_llorona": dict(base=(214, 222, 226), upper_shadow=True, eyes="black_ichor", mouth="scream_void", stringy_hair=True),
    "banshee": dict(base=(206, 220, 232), upper_shadow=True, eyes="rolled_white", mouth="wide_unhinged", stringy_hair=True, aura=(156, 212, 248)),
    "grim_reaper": dict(base=(216, 212, 202), eyes="skull_sockets", eye_glow=(236, 48, 52), mouth="rotten_jaw"),
    "slender": dict(base=(238, 240, 242), gaunt=False, eyes="faceless", mouth="none"),
    "corpse_bride": dict(base=(178, 204, 216), stitches=True, eyes="glow_ice", mouth="stitched_shut"),
    "vampire": dict(base=(226, 226, 230), upper_shadow=True, eyes="glow_red", mouth="fangs_blood"),
    "black_eyed_kid": dict(base=(226, 228, 226), upper_shadow=True, eyes="black_ichor", mouth="cold_dead"),
    "button_doll": dict(base=(232, 224, 210), cracks=True, eyes="button_stitched", mouth="stitched_shut"),
    "mummy": dict(base=(198, 186, 152), stitches=True, veins=True, eyes="glow_green", mouth="rotten_jaw"),
    "franken": dict(base=(164, 188, 156), stitches=True, veins=True, eyes="wide_manic", mouth="stitched_shut"),
    "wendigo": dict(base=(214, 208, 196), blood_splatter=True, eyes="skull_sockets", eye_glow=(246, 52, 52), mouth="blood_drip_mouth"),
    "scarecrow": dict(base=(186, 158, 108), eyes="button_stitched", mouth="stitched_shut"),
}
