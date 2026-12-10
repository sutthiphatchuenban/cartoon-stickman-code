# -*- coding: utf-8 -*-
"""Stickman characters: round head, big eyes, garment body, stick arms/legs.

draw(ctx, who, x, y, h, t=0, k=(1,1,1), look=None, pose="stand", flip=False, view="front",
     held=None, attach=None, walk_phase=None)
  who   : a preset id from CHARACTERS (see catalog/characters_*.png) OR a spec dict
  (x,y) : point between the feet on the ground ; h = full height in px
  look  : core.Look (face) ; pose : name in POSES (see acting.py for face+pose presets)
  view  : "front" | "back" (back of head, no face)
  held  : [(hand "l"/"r", prop_id, size_in_head_units, angle_rad)]  props drawn in the hand
  attach: fn(ctx, info) called in head-unit space; info has hands/head/feet positions
Head-unit space: head radius = 1, head centre = (0,0), y grows downward.
"""
import math, random
import cairo
from .core import *
from . import portrait
from . import ensemble_costume, ensemble_goods, horror_face

# ================================================================ palettes
SKIN = dict(white=(255,255,255), porcelain=(236, 232, 226), pale=(226, 226, 222), light=(232, 220, 204), wheat=(222, 200, 170),
            tan=(204, 170, 134), brown=(176, 134, 100), dark=(140, 100, 74), ghost=(214, 228, 206),
            gold=(226, 190, 96), grey=(196, 200, 204))
HAIRC = dict(black=(20, 20, 24), dark=(38, 32, 30), brown=(72, 52, 40), grey=(150, 150, 152), white=(212, 212, 206),
             blonde=(212, 182, 112), red=(140, 62, 50), blue=(40, 50, 80))
COL = dict(olive=(92, 101, 58), slate=(84, 96, 120), brick=(130, 70, 56), mustard=(176, 150, 80), teal=(60, 110, 110),
           plum=(96, 70, 90), cream=(214, 198, 172), grey=(110, 110, 112), navy=(48, 58, 88), maroon=(110, 40, 50),
           khaki=(150, 140, 100), indigo=(46, 52, 92), white=(226, 226, 220), black=(40, 40, 44), saffron=(222, 132, 44),
           pink=(204, 146, 156), green=(70, 120, 80), brown=(110, 80, 60), sky=(120, 160, 190), red=(170, 46, 50),
           orange=(214, 120, 50), purple=(96, 58, 96), beige=(200, 180, 150), denim=(70, 90, 130), mint=(140, 180, 160),
           yellow=(220, 190, 80), police=(120, 92, 62), army=(86, 94, 60), lilac=(160, 140, 180), rose=(180, 90, 100))

def _c(v, table):
    return table.get(v, v) if isinstance(v, str) else v

def _skin(s):
    return _c(s.get("skin","white"),SKIN)

class CharacterPen(Pen):
    def surface(self,fill,strength):
        if fill==SKIN["white"]:
            return ((0,fill),(.63,fill),(1,(221,221,221)))
        return super().surface(fill,strength)

# ================================================================ proportions
AGE = {  # hem = bottom of top garment, leg = leg length, sh = shoulder y, sw = half shoulder width, arm = bone length
    "baby":  dict(hem=1.75, leg=.55, sh=.98, sw=.5, arm=.42, eye="kid"),
    "child": dict(hem=2.0, leg=1.05, sh=1.02, sw=.56, arm=.5, eye="kid"),
    "teen":  dict(hem=2.25, leg=1.35, sh=1.08, sw=.6, arm=.6, eye="kid"),
    "adult": dict(hem=2.45, leg=1.6, sh=1.12, sw=.64, arm=.68, eye="adult"),
    "elder": dict(hem=2.4, leg=1.45, sh=1.12, sw=.62, arm=.66, eye="elder"),
}
BUILD = {"thin": (.86, 0.0), "normal": (1.0, 0.0), "chubby": (1.12, .14), "big": (1.25, .24)}

def proportions(s):
    a = dict(AGE[s.get("age", "adult")])
    wf, belly = BUILD[s.get("build", "normal")]
    a["sw"] *= wf; a["wid"] = .68 * wf; a["belly"] = belly
    a["hem"] *= s.get("torso", 1.0); a["leg"] *= s.get("legs", 1.0)
    if s.get("station"):
        guardian_costume.fit(a, s)
    a["feet"] = a["hem"] + a["leg"]
    a["top"] = -1.18 - (.25 if s.get("hat") in ("conical", "police", "nurse", "crown", "helmet") else 0) \
        - (.3 if s.get("hair") in ("bun", "topknot", "afro") else 0)
    if s.get("milliner"):
        a["top"] = min(a["top"], min(y for _,y in ensemble_costume.HATS[s["ensemble"][1]])-.12)
    if s.get("exp_head"):
        a["top"] = min(a["top"], -1.95)
    return a

# ================================================================ face parts
def draw_eyes(c, P, s, L, A, face=None):
    style = s.get("eyes", A["eye"])
    if style == "kid":
        sx, ey, rx, ry = .36, .2, .15, .19
    elif style == "adult":
        sx, ey, rx, ry = .34, .2, .12, .15
    else:
        sx, ey, rx, ry = .33, .22, .1, .11
    tilt,upper,lower,iris=0,1.10,1.0,.62
    if face:
        sx,ey=face.spacing,face.eye_y
        wide,tall,tilt,upper,lower,iris=face.eyes
        rx*=wide;ry*=tall
    gx, gy = L.eye
    k = P.k
    for side in (-1, 1):
        ex = side * sx
        if s.get("bags", False) and not L.dead:
            g = cairo.RadialGradient(ex, ey + .04, 0, ex, ey + .04, .34)
            g.add_color_stop_rgba(0, *C(lit((58, 60, 74), k), .55)); g.add_color_stop_rgba(.55, *C(lit((70, 72, 86), k), .3))
            g.add_color_stop_rgba(1, *C(lit((90, 92, 100), k), 0))
            c.set_source(g); c.arc(ex, ey + .04, .34, 0, TAU); c.fill()
        close = clamp(max(L.blink, L.squint))
        jx = math.sin(L.t * 37 + side) * .012 * L.shake
        if close > .85:
            c.save(); c.translate(ex, ey + ry * .2); c.scale(rx * 1.1, ry * .5)
            c.arc(0, 0, 1, .15 * math.pi, .85 * math.pi); c.restore()
            src(c, lit(INK, k)); c.set_line_width(.035); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
            continue
        ryy = ry * (1 - close * .85)
        if L.dead:
            fill_ellipse(c, ex, ey, rx * 1.1, ryy * 1.05, lit((236, 240, 232), k))
            ellipse_path(c, ex, ey, rx * 1.1, ryy * 1.05); src(c, lit(INK, k)); c.set_line_width(.025); c.stroke()
            continue
        if L.pupil < .95:   # fear: white eye with small pupil
            fill_ellipse(c, ex, ey, rx * 1.15, ryy * 1.1, lit((246, 246, 240), k))
            ellipse_path(c, ex, ey, rx * 1.15, ryy * 1.1); src(c, lit(INK, k)); c.set_line_width(.028); c.stroke()
            pr = rx * .55 * L.pupil
            fill_ellipse(c, ex + gx * rx * .45 + jx, ey + gy * ryy * .4, pr, pr * min(1.2, ryy / ry + .2), lit(INK, k))
            continue
        c.save(); c.translate(ex, ey); c.scale(rx*1.6, ryy)
        inner=.04-side*tilt; outer=-.06+side*tilt
        c.move_to(-1,inner); c.curve_to(-.62,-upper,.50,-upper-.17,1,outer)
        c.curve_to(.53,.85*lower,-.55,1.05*lower,-1,inner); c.close_path()
        c.save(); c.clip(); src(c, lit((241,228,208), k)); c.paint()
        ix = gx*.27 + jx/rx
        P.ell(ix, gy*.16, iris, .93, (99,66,49), False, shade=1)
        P.ell(ix, gy*.16, .34, .64, (26,26,31), False)
        c.restore()
        c.move_to(-1,inner); c.curve_to(-.62,-upper,.50,-upper-.17,1,outer)
        src(c, lit((60,43,43),k)); c.set_line_width(.13); c.stroke(); c.restore()
        px, py = ex + ix*rx*1.6, ey + gy*ryy*.16
        hl = (248, 248, 250)
        fill_ellipse(c, px + rx * .33, py - ryy * .42, rx * .32, rx * .32 * min(1, ryy / ry + .3), hl)
        fill_ellipse(c, px - rx * .36, py + ryy * .45, rx * .15, rx * .15, hl, .85)
        if L.tear > 0:
            fill_ellipse(c, px, py + ryy * .62, rx * .8, .035, (190, 215, 235), .55 * L.tear)
    # brows
    bc = lit(_c(s.get("hair_col", "black"), HAIRC) if s.get("hair") not in ("bald", "shaved") else (60, 56, 56), k)
    bw = .045 if style != "kid" else .035
    if face:bw*=face.brow_weight
    for side in (-1, 1):
        ex = side * sx; by = ey - ry - .1
        b = L.brow
        if b == "neutral" and style == "kid" and not face:
            continue
        if b == "up":
            pts = [(ex - .12, by - .02), (ex, by - .1), (ex + .12, by - .03)]
        elif b == "angry":
            pts = [(ex - side * .14, by - .08), (ex + side * .12, by + .05)]
        elif b in ("sad", "worried"):
            pts = [(ex - side * .14, by + .03), (ex + side * .12, by - .08)]
        elif face:
            lift,peak,tail=((0,-.015,0),(.01,-.085,-.012),(-.035,-.010,.041),
                            (.032,-.041,-.052),(-.034,-.071,.015))[face.brow]
            pts=[(ex-side*.139,by+lift),(ex+side*.015,by+peak),(ex+side*.154,by+tail)]
        else:
            pts = [(ex - .13, by - .02), (ex + .13, by - .04)]
        round_line(c, pts if side < 0 or b in ("up", "neutral") else pts, bc, bw)
    if style == "elder":
        for side in (-1, 1):
            for j in (-1, 1):
                round_line(c, [(side * (sx + .14), ey + j * .03), (side * (sx + .22), ey + j * .07)], lit((120, 104, 96), k), .015)
        round_line(c, [(-.2, -.55), (.2, -.55)], lit((150, 130, 120), k), .015, .7)

def draw_mouth(c, P, s, L, y=.63, wd=.11, shape=0):
    k = P.k; m = L.mouth; col = lit(INK, k)
    inner = lit((70, 26, 30), k)
    lip = s.get("lips")
    def stroke(w=.028):
        src(c, col); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if m == "tremble":
        round_line(c, [(-wd + i * wd / 5, y + math.sin(L.t * 31 + i * 1.7) * .014) for i in range(11)], col, .028)
    elif m in ("open", "talk", "o", "wail"):
        a = L.mouth_amt
        if m == "talk":
            a *= .35 + .65 * abs(math.sin(L.t * 11.0)) ** .7
        if m == "o":
            ellipse_path(c, 0, y + .02, .06 + .03 * a, .07 + .06 * a)
        elif m == "wail":
            ellipse_path(c, 0, y + .06, wd * 1.1, .08 + .14 * a)
        else:
            if a < .1:
                round_line(c, [(-wd, y), (wd, y)], col, .028); return
            ellipse_path(c, 0, y + .01, wd * .8, .02 + .07 * a)
        src(c, inner); c.fill_preserve(); stroke(.022)
    elif m in ("smile", "grin", "smirk"):
        w2 = wd * (1.5 if m == "grin" else 1.1)
        if m == "grin":
            c.move_to(-w2, y - .03); c.curve_to(-w2 * .5, y + .14, w2 * .5, y + .14, w2, y - .03); c.close_path()
            src(c, lit((240, 236, 226), k)); c.fill_preserve(); stroke(.022)
            round_line(c, [(-w2 * .8, y + .02), (w2 * .8, y + .02)], col, .012)
        elif m == "smirk":
            c.move_to(-wd, y + .01); c.curve_to(0, y + .04, wd * .6, y + .02, wd * 1.2, y - .05); stroke()
        else:
            c.save(); c.translate(0, y - .04); c.scale(1, .5)
            c.arc(0, 0, w2, math.pi * .15, math.pi * .85); c.restore(); stroke()
    elif m == "frown":
        c.save(); c.translate(0, y + .06); c.scale(1, .5)
        c.arc(0, 0, wd * 1.1, math.pi * 1.15, math.pi * 1.85); c.restore(); stroke()
    elif m == "teeth":
        P.rect(-wd * 1.2, y - .04, wd * 2.4, .1, (236, 232, 222), True, r=.03)
        for i in range(-2, 3):
            round_line(c, [(i * wd * .45, y - .04), (i * wd * .45, y + .06)], col, .01)
    elif shape:
        corner,centre=((0,0),(-.025,.040),(.026,-.023),(-.042,.016),(.031,.050))[shape]
        c.move_to(-wd,y+corner)
        c.curve_to(-wd*.50,y+centre,-wd*.24,y+centre+.011,0,y+centre)
        c.curve_to(wd*.39,y+centre-.013,wd*.64,y+corner,wd,y+corner*.45)
        stroke(.025 if shape<3 else .039)
    else:
        round_line(c, [(-wd, y), (wd, y)], col, .028)
    if lip and m in ("line", "smile", "smirk"):
        fill_ellipse(c, 0, y + .01, wd * .8, .03, lit(lip, k), .85)

def draw_facial_hair(c, P, s):
    k = P.k
    hc = lit(_c(s.get("beard_col", s.get("hair_col", "black")), HAIRC), k)
    if s.get("stubble"):
        r = random.Random(5)
        for i in range(30):
            a = r.uniform(.15, .85) * math.pi; rr = r.uniform(.55, .9)
            fill_ellipse(c, math.cos(a) * rr * .8, .45 + math.sin(a) * rr * .45, .014, .014, hc, .8)
    if s.get("mustache"):
        for side in (-1, 1):
            taper(c, [(0, .52), (side * .12, .53), (side * .22, .6)], .07, .02, hc)
    if s.get("beard"):
        P.curve([(-.55, .45), (-.4, .85), (0, 1.12), (.4, .85), (.55, .45), (.3, .72), (0, .8), (-.3, .72)], s.get("beard_col") and _c(s["beard_col"], HAIRC) or _c(s.get("hair_col", "black"), HAIRC), True)
    if s.get("mole"):
        fill_ellipse(c, .42, .5, .035, .035, lit((60, 40, 36), k))

# ================================================================ hair
def _hair_cap(c, P, hc, fringe, outline=True):
    c.move_to(-1.05, .12)
    c.curve_to(-1.12, -.55, -.7, -1.16, 0, -1.17)
    c.curve_to(.72, -1.16, 1.12, -.55, 1.06, .12)
    for p in fringe:
        c.line_to(*p)
    c.close_path()
    shape = c.copy_path()
    P._finish(hc, outline, 1.0, 1)
    c.save(); c.append_path(shape); c.clip()
    for i in range(21):
        u = (i-10)/10
        c.move_to(-.20+u*.17, -1.19)
        c.curve_to(u*.62,-1.07, u*1.03,-.73, u*1.16-.09,.24)
        src(c, lit(mix(hc,(197,163,135),.44),P.k), .26 if i%3 else .46)
        c.set_line_width(.009 if i%3 else .017); c.stroke()
    c.restore()

SPIKY = [(1.0, .30), (.86, -.02), (.74, .16), (.60, -.08), (.46, .12), (.34, -.12), (.2, .06), (.08, -.14),
         (-.06, .1), (-.2, -.12), (-.34, .08), (-.46, -.1), (-.6, .14), (-.74, -.06), (-.86, .18), (-.98, .02), (-1.02, .32)]
SHORT = [(.98, -.05), (.82, -.28), (.64, -.2), (.46, -.36), (.26, -.24), (.06, -.38), (-.14, -.26), (-.34, -.38),
         (-.54, -.22), (-.74, -.32), (-.92, -.12), (-1.0, .02)]
MESSY = [(1.02, .2), (.84, -.1), (.68, .12), (.5, -.16), (.3, .06), (.1, -.2), (-.1, .04), (-.3, -.2), (-.5, .06),
         (-.7, -.14), (-.88, .12), (-1.03, .22)]

def hair_back(c, P, s, L, length=None):
    st = s.get("hair", "short"); hc = _c(s.get("hair_col", "black"), HAIRC)
    t = L.t
    if st in ("long", "long_fringe", "wavy"):
        ln = length or s.get("hair_len", 2.1)
        pts = [(-1.0, -.3), (-1.12, .5), (-1.18, 1.3)]
        n = 8
        for i in range(n + 1):
            u = i / n
            x = -1.2 + 2.4 * u + .05 * math.sin(u * 3 + t * 1.7)
            y = ln + (.14 if st != "wavy" else .22) * math.sin(u * 11 + t * 2.3) + .1 * (1 - abs(u - .5) * 2)
            pts.append((x, y))
        pts += [(1.18, 1.3), (1.12, .5), (1.0, -.3), (.78, -.9), (0, -1.13), (-.78, -.9)]
        P.curve(pts, hc)
        for x0 in (-.9, -.6, .6, .9):
            smooth_line(c, [(x0 * .9, .1), (x0 * 1.05, 1.0), (x0, ln - .3)], lit(mix(hc, (120, 120, 140), .3), P.k), .025, .8)
    elif st == "bob":
        P.curve([(-1.0, -.4), (-1.18, .3), (-1.12, .82), (-.7, .9), (.7, .9), (1.12, .82), (1.18, .3), (1.0, -.4), (0, -1.15)], hc)
    elif st == "ponytail":
        sw = math.sin(t * 2.2) * .12
        P.taper([(.6, -.75), (1.15, -.55), (1.35 + sw * .5, 0), (1.3 + sw, .7)], .45, .12, hc, outline=True)
    elif st == "pigtails":
        for side in (-1, 1):
            sw = math.sin(t * 2.0 + side) * .08
            P.taper([(side * .9, -.3), (side * 1.3, .1), (side * 1.35 + sw, .7), (side * 1.25 + sw, 1.1)], .42, .14, hc, outline=True)
            P.circ(side * .98, -.28, .12, _c("red", COL) if side < 0 else _c("red", COL))
    elif st == "afro":
        for a in range(12):
            ang = a / 12 * TAU
            P.circ(math.cos(ang) * 1.05, -.25 + math.sin(ang) * 1.0, .42, hc, True)
        P.circ(0, -.25, 1.15, hc, False)
    elif st == "bun":
        P.circ(0, -1.15, .36, hc)
    elif st == "twin_buns":
        for side in (-1, 1):
            P.circ(side * .72, -1.0, .3, hc)
            round_line(c, [(side * .5, -.86), (side * .58, -.78)], lit((200, 70, 80), P.k), .07)
    elif st == "side_ponytail":
        sw = math.sin(t * 2.1) * .1
        P.taper([(-.75, -.55), (-1.2, -.25), (-1.32 + sw * .5, .35), (-1.2 + sw, .95)], .42, .1, hc, outline=True)
        P.circ(-.86, -.5, .1, (240, 200, 70))
    elif st == "half_up":
        ln = s.get("hair_len", 1.7)
        P.curve([(-1.0, -.3), (-1.12, .5), (-1.08, ln), (-.4, ln + .1), (.4, ln + .1), (1.08, ln), (1.12, .5), (1.0, -.3), (0, -1.1)], hc)
        P.circ(0, -1.1, .22, hc)
    elif st == "braid":
        pass

def _presenter_cut(c, P, hc, rear):
    # One continuous silhouette: the wave grows out of the part, not out of a second cap.
    c.move_to(-.94,.15)
    c.curve_to(-1.07,-.10,-1.04,-.51,-.90,-.70)
    c.curve_to(-.99,-.68,-1.00,-.69,-1.04,-.73)
    c.curve_to(-.80,-.75,-.73,-1.10,-.40,-1.08)
    c.curve_to(-.30,-1.09,-.28,-1.04,-.23,-1.04)
    c.curve_to(.02,-1.32,.46,-1.29,.69,-1.05)
    c.curve_to(.82,-.94,.90,-.79,1.01,-.82)
    c.curve_to(.99,-.75,.95,-.71,.91,-.71)
    c.curve_to(1.05,-.51,1.05,-.17,.95,.14)
    if rear:
        c.curve_to(.90,.40,.82,.52,.70,.57)
        c.curve_to(.48,.70,.23,.76,.02,.74)
        c.curve_to(-.29,.79,-.56,.65,-.73,.55)
        c.curve_to(-.86,.48,-.93,.32,-.94,.15)
    else:
        c.curve_to(.89,.09,.87,-.12,.80,-.20)
        c.curve_to(.62,-.32,.53,-.54,.48,-.65)
        c.curve_to(.33,-.83,.00,-.81,-.20,-.63)
        c.curve_to(-.26,-.49,-.16,-.34,-.04,-.30)
        c.curve_to(-.25,-.29,-.36,-.45,-.36,-.58)
        c.curve_to(-.40,-.39,-.55,-.22,-.73,-.18)
        c.curve_to(-.83,-.11,-.85,.05,-.94,.15)
    c.close_path()
    silhouette=c.copy_path(); P._finish(hc,True,1,.8)
    c.save();c.append_path(silhouette);c.clip()
    for pts in (
        [(-.22,-.74),(-.08,-1.02),(.24,-1.14),(.54,-1.07),(.76,-.87)],
        [(-.19,-.79),(.08,-.99),(.39,-1.02),(.65,-.86),(.90,-.58)],
        [(-.09,-.78),(.19,-.90),(.46,-.81),(.65,-.57),(.87,-.39)],
        [(-.26,-.88),(-.41,-1.00),(-.61,-.90),(-.80,-.66),(-.96,-.54)],
        [(-.29,-.84),(-.51,-.83),(-.66,-.59),(-.89,-.38)],
        [(-.33,-.79),(-.38,-.62),(-.47,-.42),(-.66,-.26)],
    ):
        P.taper(pts,.046,.006,mix(hc,(125,120,132),.32),outline=False)
    if rear:
        for j in range(-3,4):
            x=j*.24
            P.line([(x*1.29,-.08),(x*1.19,.23),(x,.49),(x*.85,.63-abs(x)*.25)],
                   mix(hc,(111,107,120),.19),.018,smooth_=True)
    c.restore()

def hair_front(c, P, s, L, view="front"):
    st = s.get("hair", "short"); hc = _c(s.get("hair_col", "black"), HAIRC); k = P.k
    if st=="none":return
    t = L.t
    hl = lit(mix(hc, (150, 150, 170), .35), k)
    if st == "wave_part":
        _presenter_cut(c,P,hc,view=="back")
        return
    if view == "back":
        if st in ("bald", "shaved", "topknot"):
            if st == "shaved":
                P.circ(0, -.05, .97, (90, 90, 96), False, a=.08)
            return
        P.curve([(-1.04, .2), (-1.1, -.6), (0, -1.17), (1.1, -.6), (1.04, .2), (.6, .55), (0, .62), (-.6, .55)], hc)
        if st in ("long", "long_fringe", "wavy", "twin_buns", "side_ponytail", "half_up"):
            hair_back(c, P, s, L)
        return
    if st == "spiky":
        _hair_cap(c, P, hc, SPIKY)
        for x0, x1, y1 in ((-.5, -.62, -.2), (-.15, -.22, -.25), (.25, .3, -.28), (.6, .74, -.18)):
            smooth_line(c, [(x0 * .6, -1.05), (x0 * .9, -.75), (x1, y1)], hl, .028, .9)
        sw = math.sin(t * 1.3) * .03
        for a0, ln in ((-.25, .34), (.05, .42), (.32, .3)):
            smooth_line(c, [(a0, -1.12), (a0 + .05 + sw, -1.12 - ln * .55), (a0 + .14 + sw * 1.5, -1.12 - ln)], lit(hc, k), .022)
    elif st in ("short", "grey_short"):
        _hair_cap(c, P, hc, SHORT)
    elif st == "messy":
        _hair_cap(c, P, hc, MESSY)
        for x in (-.4, .1, .5):
            smooth_line(c, [(x, -1.1), (x + .1, -1.3), (x + .25, -1.32)], lit(hc, k), .03)
    elif st == "crew":
        _hair_cap(c, P, hc, [(1.0, -.4), (.5, -.62), (0, -.66), (-.5, -.62), (-1.0, -.4)])
    elif st == "side":
        _hair_cap(c, P, hc, [(1.04, -.05), (.9, -.35), (.5, -.48), (0, -.4), (-.45, -.3), (-.8, -.16), (-1.02, .0)])
        smooth_line(c, [(.55, -1.05), (.2, -.7), (-.5, -.2)], hl, .025, .8)
    elif st in ("long", "wavy"):
        cover = s.get("cover", 0.0)
        for side in (-1, 1):
            c.move_to(0, -1.08)
            c.curve_to(side * .55, -1.1, side * 1.08, -.7, side * 1.06, .05)
            c.curve_to(side * 1.04, .5, side * 1.0, .8, side * .96, 1.0)
            for p in [(side * (.84 - .8 * cover), 1.0), (side * (.72 - .7 * cover), .55), (side * (.55 - .5 * cover), -.1), (side * .05, -.98)]:
                c.line_to(*p)
            c.close_path(); P._finish(hc, True, 1, 0)
            smooth_line(c, [(side * .15, -.95), (side * .6, -.6), (side * .8, .3)], hl, .022, .8)
    elif st == "long_fringe":
        P.curve([(-1.08, .9), (-1.12, -.5), (-.6, -1.12), (.6, -1.12), (1.12, -.5), (1.08, .9), (.85, .9), (.8, -.2),
                 (.5, -.32), (0, -.3), (-.5, -.32), (-.8, -.2), (-.85, .9)], hc, tension=.6)
    elif st == "bob":
        P.curve([(-1.06, .78), (-1.1, -.5), (-.6, -1.13), (.6, -1.13), (1.1, -.5), (1.06, .78), (.86, .78), (.84, -.25),
                 (0, -.3), (-.84, -.25), (-.86, .78)], hc, tension=.6)
    elif st == "ponytail":
        _hair_cap(c, P, hc, [(1.0, -.1), (.7, -.4), (.2, -.48), (-.3, -.42), (-.8, -.25), (-1.02, 0)])
        P.circ(.62, -.78, .1, (170, 46, 50))
    elif st == "pigtails":
        _hair_cap(c, P, hc, [(1.02, -.05), (.8, -.28), (.4, -.3), (0, -.32), (-.4, -.3), (-.8, -.28), (-1.02, -.05)])
    elif st == "bun":
        _hair_cap(c, P, hc, [(1.0, -.15), (.6, -.42), (0, -.5), (-.6, -.42), (-1.0, -.15)])
        round_line(c, [(-.15, -1.32), (.25, -1.0)], lit((150, 110, 60), k), .04)
    elif st == "braid":
        _hair_cap(c, P, hc, [(1.0, -.1), (.6, -.4), (0, -.45), (-.6, -.4), (-1.0, -.1)])
        for i in range(6):
            P.ell(.95 + math.sin(t * 2 + i) * .02, .3 + i * .28, .16, .16, hc)
        P.circ(.95, 1.98, .08, (170, 46, 50))
    elif st == "curly":
        for i in range(11):
            ang = math.pi + i / 10 * math.pi
            P.circ(math.cos(ang) * .92, -.05 + math.sin(ang) * .92, .3, hc, True)
        P.curve([(-1.0, -.1), (-.8, -.8), (0, -1.15), (.8, -.8), (1.0, -.1), (.6, -.4), (0, -.5), (-.6, -.4)], hc, False)
    elif st == "afro":
        _hair_cap(c, P, hc, [(1.02, -.1), (.6, -.45), (0, -.5), (-.6, -.45), (-1.02, -.1)])
    elif st == "mohawk":
        P.curve([(-.18, -.2), (-.25, -1.0), (0, -1.55), (.25, -1.0), (.18, -.2)], hc)
    elif st == "shaved":
        P.circ(0, -.05, .97, (90, 90, 96), False, a=.08)
        for side in (-1, 1):
            P.ell(side * 1.0, .15, .14, .2, s.get("skin_col", SKIN["white"]))
    elif st == "topknot":
        P.circ(0, 0, .99, hc, False, a=.15)
        P.circ(0, -1.12, .2, hc); round_line(c, [(-.12, -1.0), (.12, -1.0)], lit((200, 150, 60), k), .05)
    elif st == "bald":
        fill_ellipse(c, .3, -.6, .25, .14, (255, 255, 255), .25)
        for side in (-1, 1):
            P.curve([(side * 1.02, -.15), (side * .92, .15), (side * .8, -.25)], hc)
    elif st == "grey_bun":
        _hair_cap(c, P, hc, [(1.0, -.15), (.6, -.42), (0, -.5), (-.6, -.42), (-1.0, -.15)])
    elif st == "twin_buns":
        _hair_cap(c, P, hc, [(1.02, -.05), (.7, -.34), (.3, -.4), (0, -.36), (-.3, -.4), (-.7, -.34), (-1.02, -.05)])
    elif st == "side_ponytail":
        _hair_cap(c, P, hc, [(1.0, -.2), (.6, -.5), (.1, -.52), (-.4, -.4), (-.85, -.18), (-1.02, .0)])
        smooth_line(c, [(.45, -1.05), (.0, -.8), (-.6, -.5)], hl, .025, .8)
    elif st == "half_up":
        _hair_cap(c, P, hc, [(1.04, .4), (.86, -.2), (.5, -.42), (0, -.36), (-.5, -.42), (-.86, -.2), (-1.04, .4)])
        round_line(c, [(-.2, -1.18), (.2, -1.2)], lit((220, 120, 140), k), .05)
    elif st == "pixie":
        # Cropped sides with a long side-swept fringe falling over one brow.
        _hair_cap(c, P, hc, [(1.02, -.2), (.82, -.46), (.55, -.5), (.25, -.34), (-.1, -.2), (-.45, -.24),
                             (-.7, -.4), (-.92, -.3), (-1.02, -.1)])
        smooth_line(c, [(.7, -1.0), (.2, -.75), (-.3, -.35)], hl, .03, .85)
    elif st == "undercut":
        P.circ(0, -.05, .98, (90, 90, 96), False, a=.1)
        P.curve([(-.92, -.42), (-1.0, -.9), (-.55, -1.26), (.15, -1.45), (.85, -1.24), (1.02, -.82), (.92, -.42),
                 (.45, -.66), (-.1, -.7), (-.55, -.62)], hc)
        smooth_line(c, [(-.5, -1.1), (.2, -1.3), (.8, -1.05)], hl, .035, .85)

def draw_hat(c, P, s, L):
    if s.get("milliner"):
        ensemble_costume.hat(P,s)
    if s.get("exp_head"):
        exp_characters.draw_exp_head(c, P, s, L)
    hat = s.get("hat"); k = P.k
    if not hat:
        return
    hcol = _c(s.get("hat_col", {"cap": "brick", "straw": (190, 164, 112), "conical": (206, 184, 132), "beanie": "teal",
                                "helmet": (226, 186, 60), "police": "police", "nurse": "white", "headband": (196, 120, 128),
                                "headlamp": (40, 40, 44), "flower": (230, 120, 140), "cloth": (200, 120, 120),
                                "crown": (210, 170, 70), "hood": "slate", "mongkol": (220, 220, 210), "bandana": "red",
                                "bucket": "khaki", "beret": "maroon", "chef": "white", "grad_cap": "black",
                                "fedora": (70, 60, 52), "hardhat_white": "white"}[hat]), COL)
    if hat == "cap":
        P.curve([(-1.06, -.3), (-1.0, -1.0), (0, -1.25), (1.0, -1.0), (1.06, -.3)], hcol, shade=.5)
        P.ell(-.25, -.3, 1.0, .13, shade(hcol, .8))
    elif hat == "straw":
        P.ell(0, -.62, 1.55, .24, hcol, shade=.4)
        P.curve([(-.82, -.62), (-.7, -1.2), (0, -1.38), (.7, -1.2), (.82, -.62)], mix(hcol, (255, 255, 255), .1))
        round_line(c, [(-.8, -.72), (.8, -.72)], lit((110, 60, 50), k), .08)
    elif hat == "conical":
        P.poly([(-1.7, -.5), (0, -1.55), (1.7, -.5), (0, -.35)], hcol, shade=.6)
        for i in range(1, 6):
            u = i / 6
            round_line(c, [(-1.7 * (1 - u), -.5 - 1.05 * u), (1.7 * (1 - u), -.5 - 1.05 * u)], lit(shade(hcol, .8), k), .02, .7)
    elif hat == "beanie":
        P.curve([(-1.05, -.25), (-1.0, -1.0), (0, -1.28), (1.0, -1.0), (1.05, -.25)], hcol, shade=.5)
        P.rect(-1.08, -.42, 2.16, .22, shade(hcol, .8), True, r=.08)
        P.circ(0, -1.32, .16, mix(hcol, (255, 255, 255), .3))
    elif hat == "helmet":
        P.curve([(-1.12, -.3), (-1.05, -1.05), (0, -1.38), (1.05, -1.05), (1.12, -.3)], hcol, shade=.6)
        P.ell(0, -.3, 1.25, .12, shade(hcol, .85))
        round_line(c, [(0, -1.35), (0, -.4)], lit(shade(hcol, .8), k), .08)
    elif hat == "police":
        P.rect(-.95, -1.05, 1.9, .55, hcol, True, shade=.4)
        P.ell(0, -1.12, 1.05, .25, hcol)
        P.ell(-.1, -.48, 1.05, .12, (30, 30, 34))
        P.circ(0, -.82, .14, (220, 190, 80))
    elif hat == "nurse":
        P.poly([(-.7, -.75), (-.6, -1.25), (.6, -1.25), (.7, -.75)], hcol, shade=.3)
        P.rect(-.06, -1.15, .12, .32, (200, 50, 60), False); P.rect(-.16, -1.05, .32, .12, (200, 50, 60), False)
    elif hat == "headband":
        c.arc(0, .75, 1.2, math.pi * 1.2, math.pi * 1.8); src(c, lit(hcol, k)); c.set_line_width(.2); c.stroke()
        for i in range(14):
            a = math.pi * (1.22 + i * .043)
            fill_ellipse(c, math.cos(a) * 1.2, .75 + math.sin(a) * 1.2, .025, .025, lit((240, 230, 225), k), .9)
    elif hat == "mongkol":
        c.arc(0, .7, 1.18, math.pi * 1.18, math.pi * 1.82); src(c, lit(hcol, k)); c.set_line_width(.16); c.stroke()
        c.arc(0, .7, 1.18, math.pi * 1.18, math.pi * 1.82); src(c, lit((200, 50, 50), k)); c.set_line_width(.04); c.stroke()
        smooth_line(c, [(.0, -.47), (.2, -1.1), (.0, -1.6), (-.15, -1.7)], lit(hcol, k), .09)
    elif hat == "headlamp":
        c.arc(0, .55, 1.14, math.pi * 1.18, math.pi * 1.82); src(c, lit((34, 34, 38), k)); c.set_line_width(.13); c.stroke()
        P.rect(-.15, -.69, .3, .2, (66, 68, 72))
        P.circ(0, -.59, .07, (240, 236, 200) if s.get("lamp_on") else (170, 174, 180))
    elif hat == "flower":
        for i in range(5):
            a = i / 5 * TAU
            P.circ(.7 + math.cos(a) * .12, -.72 + math.sin(a) * .12, .1, hcol)
        P.circ(.7, -.72, .07, (240, 210, 80))
    elif hat == "cloth":
        P.curve([(-1.08, -.15), (-1.0, -.95), (0, -1.22), (1.0, -.95), (1.08, -.15), (.6, -.4), (-.6, -.4)], hcol, shade=.5)
        for i in range(-4, 5):
            round_line(c, [(i * .22, -1.1), (i * .24, -.35)], lit((240, 230, 225), k), .02, .6)
        P.curve([(.9, -.5), (1.3, -.3), (1.25, .1), (1.0, -.2)], hcol)
    elif hat == "bandana":
        P.curve([(-1.06, -.35), (-1.0, -.95), (0, -1.2), (1.0, -.95), (1.06, -.35)], hcol, shade=.5)
        P.poly([(-1.0, -.4), (-1.45, -.15), (-1.35, -.55)], hcol)
    elif hat == "crown":
        P.poly([(-.75, -.8), (-.6, -1.7), (-.3, -1.2), (0, -1.95), (.3, -1.2), (.6, -1.7), (.75, -.8)], hcol, shade=.6)
        for x in (-.45, 0, .45):
            P.circ(x, -.95, .08, (200, 60, 70))
    elif hat == "bucket":
        P.poly([(-1.35, -.42), (-.9, -.72), (.9, -.72), (1.35, -.42), (.9, -.5), (-.9, -.5)], shade(hcol, .9), shade=.4)
        P.curve([(-.92, -.62), (-.86, -1.12), (0, -1.3), (.86, -1.12), (.92, -.62)], hcol, shade=.5)
        round_line(c, [(-.9, -.72), (.9, -.72)], lit(shade(hcol, .7), k), .05)
    elif hat == "beret":
        P.curve([(-1.05, -.6), (-1.2, -1.0), (-.3, -1.34), (.8, -1.24), (1.25, -.9), (1.0, -.62)], hcol, shade=.5)
        P.rect(-.98, -.7, 1.96, .12, shade(hcol, .75), True, r=.05)
        round_line(c, [(.05, -1.3), (.1, -1.44)], lit(shade(hcol, .7), k), .05)
    elif hat == "chef":
        P.rect(-.78, -1.2, 1.56, .6, hcol, True, shade=.3)
        for x in (-.55, 0, .55):
            P.circ(x, -1.35, .4, hcol, True, shade=.3)
        P.rect(-.8, -.74, 1.6, .16, shade(hcol, .9), True)
    elif hat == "grad_cap":
        P.curve([(-.95, -.55), (-.92, -1.0), (0, -1.15), (.92, -1.0), (.95, -.55)], hcol, shade=.4)
        P.poly([(-1.4, -1.18), (0, -1.45), (1.4, -1.18), (0, -.95)], hcol, shade=.5)
        smooth_line(c, [(0, -1.2), (.9, -1.18), (1.0, -.7)], lit((230, 190, 70), k), .04)
        P.circ(1.0, -.66, .07, (230, 190, 70))
    elif hat == "fedora":
        P.ell(0, -.62, 1.5, .2, shade(hcol, .85), shade=.4)
        P.curve([(-.85, -.66), (-.8, -1.2), (-.3, -1.32), (0, -1.2), (.3, -1.32), (.8, -1.2), (.85, -.66)], hcol, shade=.5)
        P.rect(-.85, -.86, 1.7, .16, (40, 34, 30), False)
    elif hat == "hardhat_white":
        P.curve([(-1.1, -.32), (-1.02, -1.05), (0, -1.38), (1.02, -1.05), (1.1, -.32)], hcol, shade=.6)
        P.ell(.2, -.32, 1.35, .12, shade(hcol, .85))
        P.rect(-.25, -1.05, .5, .22, (40, 110, 180), False, r=.04)
    elif hat == "hood":
        pass

# ================================================================ whole head
def draw_head(c, P, s, L, view="front", back=True):
    face=portrait.identity(s["face_id"]) if s.get("face_id") else None
    skin = _skin(s)
    s = dict(s, skin_col=skin)
    if s.get("hat") == "hood":
        P.curve([(-1.25, .8), (-1.35, -.5), (0, -1.4), (1.35, -.5), (1.25, .8), (0, 1.0)], _c(s.get("hat_col", "slate"), COL), shade=.5)
    if view == "front" and back:
        hair_back(c, P, s, L)
    for side in (-1, 1):
        P.ell(side*.91,.23,.145,.215,skin,True,shade=.8)
        P.line([(side*.99,.18),(side*.94,.21),(side*.95,.29)],mix(skin,(132,75,63),.58),.023,smooth_=True)
    c.new_path();c.arc(0,0,1,0,TAU);c.close_path()
    g = cairo.RadialGradient(-.35,-.33,.07,-.13,-.13,1.24)
    shades=(((0,skin),(.62,skin),(.85,(242,242,242)),(1,(220,220,220))) if skin==SKIN["white"] else
            ((0,mix(skin,(255,238,210),.46)),(.58,skin),(.83,mix(skin,(162,103,84),.25)),(1,mix(skin,(83,72,86),.46))))
    for pos,tone in shades:
        g.add_color_stop_rgb(pos,*C(P.col(tone))[:3])
    c.set_source(g); c.fill_preserve(); P._finish(None,True,1,0)
    if view == "back":
        hair_front(c, P, s, L, "back"); draw_hat(c, P, s, L); return
    A = AGE[s.get("age", "adult")]
    sx=face.spacing if face else (.36 if A["eye"]=="kid" else .34)
    ey=face.eye_y if face else .20
    if s.get("blush") or L.blush > 0:
        for side in (-1, 1):
            fill_ellipse(c, side * .55, .45, .15, .08, lit((230, 130, 140), P.k), .35 + .4 * L.blush)
    if s.get("redface"):
        for side in (-1, 1):
            fill_ellipse(c, side * .5, .38, .25, .14, lit((220, 90, 90), P.k), .45)
    if s.get("visor"):
        tone=s["visor"]
        P.poly([(-.96,-.13),(-.58,-.06),(0,.035),(.58,-.06),(.96,-.13),
                (.83,.28),(.44,.40),(0,.26),(-.44,.40),(-.83,.28)],tone)
        for side in (-1,1):
            P.ell(side*(sx if face else .36),ey-.04,.245,.155,mix(tone,(241,240,214),.72),False)
    draw_eyes(c,P,s,L,A,face)
    if face:
        portrait.cheeks(P,face,skin)
        portrait.nose(c,P,face,skin)
        if face.lip and L.mouth in ("line","smile","smirk"):
            P.ell(0,face.mouth_y+.038,face.mouth_width*(.55+.09*face.lip),.014*face.lip,
                  mix(skin,(154,96,88),.48),False)
        draw_mouth(c,P,s,L,y=face.mouth_y,wd=face.mouth_width,shape=face.lip)
    else:
        P.curve([(.022,.20),(.068,.34),(.11,.42),(.047,.47),(-.066,.444),(.002,.39)],
                mix(skin,(129,77,62),.34),False,shade=.65)
        P.line([(-.065,.443),(-.016,.457),(.042,.46)],mix(skin,(91,54,49),.62),.019,smooth_=True)
        draw_mouth(c,P,s,L)
    draw_facial_hair(c, P, s)
    if s.get("glasses"):
        c.save();c.translate(0,ey-.20)
        radius=.30 if s["glasses"]=="wire" else .22
        for side in (-1, 1):
            if s["glasses"]=="wire":
                P.line([(side*(sx+radius),.17),(side*.97,.02)],(69,69,74),.032)
            if s["glasses"] in ("round","wire"):
                c.arc(side * sx, .2, radius, 0, TAU)
            else:
                c.rectangle(side * sx - .22, .06, .44, .3)
            src(c, lit((40, 34, 30), P.k)); c.set_line_width(.04); c.stroke()
            fill_ellipse(c, side * sx + .08, .12, .06, .03, (255, 255, 255), .5)
        round_line(c, [(-sx + radius, .2), (sx - radius, .2)], lit((40, 34, 30), P.k), .035)
        c.restore()
    if s.get("earrings"):
        for side in (-1, 1):
            P.circ(side * .98, .45, .07, (220, 190, 80))
    hair_front(c, P, s, L)
    draw_hat(c, P, s, L)
    if s.get("tattoo_face"):
        round_line(c, [(-.1, -.75), (0, -.85), (.1, -.75)], lit((40, 50, 90), P.k), .03)
    if L.sweat > 0:
        sweat_drop(c, .74, -.02, .12, P.k, min(1, L.sweat))
    if L.tear > .3:
        sweat_drop(c, .42, .38 + (L.tear - .3) * .5, .07, P.k, min(1, (L.tear - .3) * 3))

# ================================================================ body
def torso_path(c, A, hem, wid):
    b = A["belly"]; sw = A["sw"]; sh = A["sh"]
    c.move_to(-.24, sh - .24)
    c.curve_to(-sw * .7, sh - .2, -sw * 1.02, sh - .14, -sw * 1.08, sh)
    c.curve_to(-sw * 1.2 - b, sh + .5, -wid * 1.15 - b, hem - .45, -wid, hem)
    c.line_to(wid, hem)
    c.curve_to(wid * 1.15 + b, hem - .45, sw * 1.2 + b, sh + .5, sw * 1.08, sh)
    c.curve_to(sw * 1.02, sh - .14, sw * .7, sh - .2, .24, sh - .24); c.close_path()

def draw_top(c, P, s, A, view="front"):
    top = s.get("top", "shirt"); col = _c(s.get("top_col", "olive"), COL); k = P.k
    if top=="bare":col=_skin(s)
    sh = A["sh"]; hem = A["hem"]; wid = A["wid"]
    if top == "dress":
        hem2 = hem + A["leg"] * .55
        c.move_to(-.24, sh - .24); c.curve_to(-A["sw"] * .9, sh - .2, -A["sw"] * 1.05, sh, -A["sw"] * 1.02, sh + .3)
        c.line_to(-wid * 1.35, hem2); c.line_to(wid * 1.35, hem2)
        c.line_to(A["sw"] * 1.02, sh + .3); c.curve_to(A["sw"] * 1.05, sh, A["sw"] * .9, sh - .2, .24, sh - .24); c.close_path()
        P._finish(col, True, 1, .8)
        if view == "front":
            round_line(c, [(-.2, sh - .2), (0, sh), (.2, sh - .2)], lit(shade(col, .7), k), .03)
            for i in range(-2, 3):
                round_line(c, [(i * .25, hem - .3), (i * .38, hem2 - .05)], lit(shade(col, .82), k), .02, .7)
        return
    if top == "robe":
        torso_path(c, A, hem + A["leg"] * .55, wid * 1.25); P._finish(col, True, 1, .7)
        if view == "front":
            P.poly([(-A["sw"] * 1.05, sh + .05), (-.24, sh - .24), (.5, hem), (-.1, hem + .3)], shade(col, .85))
            for i in range(4):
                round_line(c, [(-.4 + i * .3, sh + .4 + i * .2), (.2 + i * .25, hem + A["leg"] * .4)], lit(shade(col, .78), k), .025, .8)
            P.circ(A["sw"] * .95, sh + .02, .16, _skin(s))
        return
    torso_path(c, A, hem, wid)
    P._finish(col, True, 1, .8)
    if top != "bare":
        for side in (-1,1):
            P.curve([(side*wid*.94,hem-.31),(side*wid*.54,hem-.19),
                     (side*wid*.22,hem-.15),(side*wid*.71,hem-.18)],
                    shade(col,.61),False,a=.56)
        P.line([(-wid*.94,hem-.047),(0,hem-.035),(wid*.93,hem-.048)],
               mix(col,(240,225,202),.34),.013,smooth_=True)
    if view == "back":
        return
    lite = mix(col, (240, 236, 210), .3); dark = shade(col, .7)
    if top in ("shirt", "uniform", "police", "farmer_shirt", "army"):
        for side in (-1, 1):
            P.poly([(side * .05, sh - .17), (side * .3, sh - .26), (side * .34, sh), (0, sh - .1)], lite)
        round_line(c, [(0, sh - .12), (0, hem - .05)], lit(shade(col, .55), k), .022)
        for i in range(4):
            fill_ellipse(c, .035, sh + .05 + i * (hem - sh - .15) / 4, .035, .035, lit((215, 205, 170), k))
        P.rect(-.5, sh + .18, .3, .3, shade(col, .88))
        P.poly([(-.52, sh + .18), (-.18, sh + .18), (-.2, sh + .28), (-.5, sh + .28)], shade(col, .75), False)
        if top == "police":
            P.circ(.36, sh + .3, .1, (220, 190, 80))
            P.rect(-wid * 1.02, hem - .22, wid * 2.04, .14, (40, 36, 34), False)
        if top == "uniform":
            fill_ellipse(c, -.36, sh + .32, .07, .05, lit((50, 70, 140), k))
    elif top == "tee":
        c.arc(0, sh - .2, .24, 0, math.pi); src(c, lit(dark, k)); c.set_line_width(.04); c.stroke()
        if s.get("print"):
            P.circ(0, sh + .55, .25, _c(s["print"], COL))
    elif top == "tank":
        for side in (-1, 1):
            P.poly([(side * .22, sh - .22), (side * A["sw"] * .95, sh - .05), (side * A["sw"] * .95, sh + .25), (side * .3, sh + .15)],
                   _skin(s), False)
        c.arc(0, sh - .1, .3, 0, math.pi); src(c, lit(dark, k)); c.set_line_width(.03); c.stroke()
    elif top in ("jacket", "suit", "coat", "cardigan"):
        inner = _c(s.get("inner_col", "white"), COL)
        P.poly([(-.24, sh - .24), (.24, sh - .24), (.16, hem - .02), (-.16, hem - .02)], inner)
        for side in (-1, 1):
            P.poly([(side * .24, sh - .24), (side * .42, sh + .1), (side * .18, sh + .6), (side * .15, sh + .05)], lite)
        if top == "suit":
            P.poly([(-.06, sh - .2), (.06, sh - .2), (.09, sh + .7), (0, sh + .82), (-.09, sh + .7)], _c(s.get("tie_col", "maroon"), COL))
        if top == "coat":
            P.poly([(-wid * 1.02, hem - .05), (-.16, hem - .05), (-.2, hem + .5), (-wid * 1.12, hem + .5)], col)
            P.poly([(wid * 1.02, hem - .05), (.16, hem - .05), (.2, hem + .5), (wid * 1.12, hem + .5)], col)
            P.rect(.32, sh + .55, .25, .3, shade(col, .92))
        for i in range(3):
            fill_ellipse(c, -.2, sh + .35 + i * .35, .03, .03, lit(dark, k))
    elif top == "hoodie":
        c.arc(0, sh - .15, .3, 0, math.pi); src(c, lit(dark, k)); c.set_line_width(.06); c.stroke()
        for side in (-1, 1):
            round_line(c, [(side * .12, sh), (side * .14, sh + .45)], lit(lite, k), .025)
        P.rect(-.45, hem - .75, .9, .45, shade(col, .9), True, r=.12)
    elif top == "blouse":
        for side in (-1, 1):
            P.circ(side * A["sw"] * 1.0, sh + .08, .22, lite)
        c.arc(0, sh - .2, .26, 0, math.pi); src(c, lit(dark, k)); c.set_line_width(.03); c.stroke()
        for i in range(3):
            fill_ellipse(c, 0, sh + .15 + i * .3, .03, .03, lit(dark, k))
    elif top == "sabai":
        P.poly([(-A["sw"] * 1.05, sh + .05), (-.3, sh - .25), (A["sw"] * 1.05, hem - .45), (A["sw"] * .95, hem - .1), (-A["sw"] * 1.05, sh + .45)],
               _c(s.get("sash_col", "maroon"), COL), True)
        for i in range(5):
            u = (i + .5) / 5
            fill_ellipse(c, -A["sw"] + u * A["sw"] * 2, sh + u * (hem - sh - .5), .04, .04, lit((230, 200, 90), k))
    elif top == "farmer":
        c.move_to(-.25, sh - .22); c.line_to(0, sh + .3); c.line_to(.25, sh - .22)
        src(c, lit(dark, k)); c.set_line_width(.03); c.stroke()
    elif top == "apron":
        pass
    elif top == "singlet":
        for side in (-1, 1):
            P.poly([(side * .2, sh - .22), (side * A["sw"] * 1.05, sh - .05), (side * A["sw"] * 1.0, sh + .35), (side * .35, sh + .1)],
                   _skin(s), False)
        c.arc(0, sh - .05, .32, 0, math.pi); src(c, lit(dark, k)); c.set_line_width(.03); c.stroke()
    elif top == "bare":
        round_line(c, [(-.3, sh + .4), (-.1, sh + .45)], lit(shade(col, .8), k), .03)
        round_line(c, [(.3, sh + .4), (.1, sh + .45)], lit(shade(col, .8), k), .03)
        round_line(c, [(0, sh + .9), (0, sh + 1.0)], lit(shade(col, .8), k), .03)
    # common extras
    if s.get("apron"):
        ac = _c(s["apron"], COL)
        P.poly([(-.42, sh + .35), (.42, sh + .35), (.5, hem + .35), (-.5, hem + .35)], ac, True, shade=.3)
        round_line(c, [(-.42, sh + .35), (-.2, sh - .2)], lit(ac, k), .03); round_line(c, [(.42, sh + .35), (.2, sh - .2)], lit(ac, k), .03)
        P.rect(-.22, hem - .25, .44, .25, shade(ac, .9))
    if s.get("pakoma"):
        pc = _c(s["pakoma"], COL)
        P.rect(-wid * 1.05, hem - .3, wid * 2.1, .2, pc, True)
        for i in range(8):
            round_line(c, [(-wid + i * wid * .27, hem - .3), (-wid + i * wid * .27, hem - .1)], lit(mix(pc, (255, 255, 255), .4), k), .015)
    if s.get("belt"):
        P.rect(-wid * 1.02, hem - .24, wid * 2.04, .14, (40, 36, 34), False)
        P.rect(-.08, hem - .25, .16, .16, (190, 170, 110), True)
    if s.get("tie") and top in ("shirt", "uniform"):
        P.poly([(-.06, sh - .14), (.06, sh - .14), (.09, sh + .65), (0, sh + .76), (-.09, sh + .65)], _c(s["tie"], COL))
    if s.get("necklace"):
        c.arc(0, sh - .25, .34, .15 * math.pi, .85 * math.pi); src(c, lit((200, 180, 120), k)); c.set_line_width(.02); c.stroke()
        P.rect(-.07, sh + .08, .14, .18, (200, 170, 80), True, r=.03)
    if s.get("beads"):
        for i in range(12):
            a = .1 * math.pi + i / 11 * .8 * math.pi
            P.circ(math.cos(a) * .38, sh - .25 + math.sin(a) * .5, .045, (90, 60, 40), False)
    if s.get("strap"):
        c.save(); torso_path(c, A, hem, wid); c.clip()
        P.poly([(.42, sh - .26), (.62, sh - .17), (-.48, hem + .05), (-.7, hem - .05)], _c(s["strap"], COL), False)
        c.restore()
    if s.get("scarf"):
        scc = _c(s["scarf"], COL)
        P.ell(0, sh - .14, .42, .17, scc)
        sw = math.sin(s.get("_t", 0) * 1.6) * .04
        for dx, ln in ((.18, .75), (.34, .62)):
            P.taper([(dx, sh - .07), (dx + .04 + sw, sh - .07 + ln * .5), (dx + .02 + sw * 1.5, sh - .07 + ln)], .16, .12, scc)
    if s.get("badge"):
        P.rect(.25, sh + .2, .3, .14, _c(s["badge"], COL), True)
    if s.get("power_core"):
        c.save(); c.translate(0, sh+.86); c.scale(.69,.69)
        core_art(Pen(c,k,ol=.024),s["power_core"])
        c.restore()
    if s.get("lapel_pin"):
        P.line([(-.49,sh+.37),(-.49,sh+.24),(-.36,sh+.33)],s["lapel_pin"],.052)
        for y in (hem-.40,hem-.18): P.circ(-.24,y,.032,(47,47,54))

def draw_bottom(c, P, s, A, legs, view="front"):
    """legs: list of two leg chains [(hip, knee, foot), ...] in head units."""
    k = P.k
    bot = s.get("bottom", "pants"); bc = _c(s.get("bottom_col", "navy"), COL)
    shoe = s.get("shoes", "black")
    skin = _skin(s)
    lw = .065 if A["eye"] == "kid" else .07
    for hip, knee, foot in legs:
        if bot == "pants":
            P.taper([hip, knee, foot], .3, .22, bc, outline=True)
        elif bot == "shorts":
            mid = (hip[0] + (knee[0] - hip[0]) * .85, hip[1] + (knee[1] - hip[1]) * .85)
            round_line(c, [mid, knee, foot], lit(INK, k), lw)
            P.taper([hip, mid], .34, .3, bc, outline=True)
        else:
            round_line(c, [hip, knee, foot], lit(INK, k), lw)
        fd = 1 if foot[0] >= 0 else -1
        if shoe == "bare":
            P.ell(foot[0] + fd * .04, foot[1] - .02, .11, .055, skin)
        elif shoe == "sandal":
            P.ell(foot[0] + fd * .04, foot[1] - .02, .12, .055, skin)
            round_line(c, [(foot[0] - .08, foot[1] + .02), (foot[0] + .12 * fd, foot[1] + .02)], lit((120, 70, 40), k), .03)
        elif shoe == "blue_sole":
            c.save();c.translate(*foot);c.scale(fd,1)
            P.curve([(-.13,-.17),(.045,-.19),(.16,-.11),(.28,-.058),(.29,.025),
                     (.17,.055),(-.13,.045)],(235,236,245))
            P.line([(-.12,.035),(.09,.047),(.27,.024)],(38,106,225),.035)
            for j in range(3):
                P.line([(.03+j*.041,-.14+j*.02),(.085+j*.041,-.16+j*.02)],(119,131,160),.018)
            c.restore()
        else:
            sc = (16, 16, 19) if shoe == "black" else _c(shoe, COL)
            P.ell(foot[0] + fd * .05, foot[1] - .03, .13, .065, sc, True)
    hem = A["hem"]; wid = A["wid"]
    if bot in ("skirt", "sarong", "longskirt"):
        ln = {"skirt": .5, "sarong": .82, "longskirt": .92}[bot] * A["leg"]
        top_y = legs[0][0][1] - .1          # follows the hips when sitting/kneeling
        ln = max(.25, min(ln, A["feet"] - .04 - top_y))
        P.poly([(-wid, top_y), (wid, top_y), (wid * .95 + .05, top_y + ln), (-wid * .95 - .05, top_y + ln)], bc, True, shade=.5)
        if view == "front":
            if bot == "sarong":
                pat = _c(s.get("pattern_col", mix(bc, (230, 200, 120), .45)), COL)
                for i in range(5):
                    y = top_y + .15 + i * ln / 6
                    round_line(c, [(-wid * .95, y), (wid * .95, y)], lit(pat, k), .03, .85)
                round_line(c, [(-.1, top_y), (.05, top_y + ln)], lit(shade(bc, .7), k), .02)
            elif bot == "skirt":
                for i in (-1, 0, 1):
                    round_line(c, [(i * .3, top_y + .05), (i * .4, top_y + ln)], lit(shade(bc, .8), k), .02)

# ================================================================ poses
def _walk(t, ph, amp=1.0):
    return math.sin(ph * TAU) * amp

POSES = {}

def pose(name):
    def deco(fn):
        POSES[name] = fn
        return fn
    return deco

def _arms_down(A, swing=0.0):
    sw = A["sw"]
    return (-(sw + .16) + swing * .25, A["sh"] + A["arm"] * 1.85), ((sw + .16) - swing * .25, A["sh"] + A["arm"] * 1.85)

@pose("stand")
def _(t, A, ph): l, r = _arms_down(A); return dict(l=l, r=r)
@pose("idle")
def _(t, A, ph):
    l, r = _arms_down(A); b = math.sin(t * 1.6) * .02
    return dict(l=(l[0], l[1] + b), r=(r[0], r[1] + b), dy=b * .5)
@pose("walk")
def _(t, A, ph):
    s = _walk(t, ph); l, r = _arms_down(A, s)
    return dict(l=l, r=r, legs="walk", bob=-abs(math.sin(ph * TAU)) * .06)
@pose("walk_scared")
def _(t, A, ph):
    s = _walk(t, ph, .4)
    return dict(l=(-.3, A["sh"] + .5), r=(.3, A["sh"] + .55), legs="walk", stride=.6, bob=-abs(math.sin(ph * TAU)) * .03, lean=.0, shiver=.6)
@pose("run")
def _(t, A, ph):
    s = math.sin(ph * TAU)
    return dict(l=(-A["sw"] - .36, A["sh"] + .38 + s * .26), r=(A["sw"] + .36, A["sh"] + .38 - s * .26),
                bend=(-1, 1), legs="run", bob=-abs(math.sin(ph * TAU)) * .12, lean=.06)
@pose("run_panic")
def _(t, A, ph):
    w = math.sin(t * 13) * .12
    return dict(l=(-A["sw"] - A["arm"] * 1.05, A["sh"] - A["arm"] * 1.55 + w),
                r=(A["sw"] + A["arm"] * 1.05, A["sh"] - A["arm"] * 1.55 - w),
                bend=(-1, 1), legs="run", bob=-abs(math.sin(ph * TAU)) * .14)
@pose("tiptoe")
def _(t, A, ph):
    return dict(l=(-A["sw"] - A["arm"] * .78, A["sh"] + .28), r=(A["sw"] + A["arm"] * .78, A["sh"] + .32),
                bend=(-1, 1), legs="walk", stride=.35, bob=-.05 - abs(math.sin(ph * TAU)) * .03)
@pose("sit")
def _(t, A, ph):
    return dict(l=(-A["sw"] * .55, A["hem"] - .18), r=(A["sw"] * .55, A["hem"] - .18), bend=(1, -1), legs="sit")
@pose("sit_floor")
def _(t, A, ph):
    return dict(l=(-A["sw"] * .62, A["hem"] - .14), r=(A["sw"] * .62, A["hem"] - .14), bend=(1, -1), legs="floor")
@pose("squat")
def _(t, A, ph):
    return dict(l=(-A["sw"] * .78, A["hem"] - .10), r=(A["sw"] * .78, A["hem"] - .10), bend=(1, -1), legs="squat")
@pose("kneel")
def _(t, A, ph):
    return dict(l=(-A["sw"] * .58, A["hem"] - .15), r=(A["sw"] * .58, A["hem"] - .15), bend=(1, -1), legs="kneel")
@pose("kneel_pray")
def _(t, A, ph):
    return dict(l=(-.07, A["sh"] + .35), r=(.07, A["sh"] + .35), legs="kneel", bend=(1, -1))
@pose("wai")
def _(t, A, ph):
    return dict(l=(-.07, A["sh"] + .32), r=(.07, A["sh"] + .32), bend=(1, -1))
@pose("bow")
def _(t, A, ph):
    return dict(l=(-.07, A["sh"] + .42), r=(.07, A["sh"] + .42), bend=(1, -1), head_dy=.22, lean=0)
@pose("point_left")
def _(t, A, ph):
    l, r = _arms_down(A); return dict(l=(-A["sw"] - A["arm"] * 1.82, A["sh"] - .05), r=r, point="l", bend=(-1, -1))
@pose("point_right")
def _(t, A, ph):
    l, r = _arms_down(A); return dict(l=l, r=(A["sw"] + A["arm"] * 1.82, A["sh"] - .05), point="r", bend=(1, 1))
@pose("point_up")
def _(t, A, ph):
    l, r = _arms_down(A); return dict(l=l, r=(A["sw"] + A["arm"] * .92, A["sh"] - A["arm"] * 1.65), point="r", bend=(1, 1))
@pose("point_forward")
def _(t, A, ph):
    l, r = _arms_down(A); return dict(l=l, r=(A["sw"] + A["arm"] * 1.28, A["sh"] + .04), point="r", bend=(1, 1))
@pose("hands_hips")
def _(t, A, ph):
    return dict(l=(-A["wid"] - .1, A["hem"] - .35), r=(A["wid"] + .1, A["hem"] - .35), bend=(1, -1))
@pose("arms_crossed")
def _(t, A, ph):
    return dict(l=(A["arm"] * .54, A["sh"] + A["arm"] * .78), r=(-A["arm"] * .54, A["sh"] + A["arm"] * .90), bend=(1, -1))
@pose("hands_up")
def _(t, A, ph):
    return dict(l=(-A["sw"] - A["arm"] * .98, A["sh"] - A["arm"] * 1.55),
                r=(A["sw"] + A["arm"] * .98, A["sh"] - A["arm"] * 1.55), bend=(-1, 1))
@pose("shock")
def _(t, A, ph):
    return dict(el_l=(-A["sw"] - .24, A["sh"] + .12), el_r=(A["sw"] + .24, A["sh"] + .12),
                l=(-A["sw"] - A["arm"] * .95, A["sh"] - A["arm"] * .85),
                r=(A["sw"] + A["arm"] * .95, A["sh"] - A["arm"] * .85), dy=-.04)
@pose("cover_mouth")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, el_r=(max(.78, A["sw"] + .22), .86), r=(.14, .58), front_hands=True)
@pose("cover_mouth2")
def _(t, A, ph):
    ex = max(.76, A["sw"] + .20)
    return dict(el_l=(-ex, .86), el_r=(ex, .86), l=(-.09, .59), r=(.09, .59), front_hands=True)
@pose("cover_face")
def _(t, A, ph):
    return dict(el_l=(-A["sw"] - .24, A["sh"] - .06), el_r=(A["sw"] + .24, A["sh"] - .06),
                l=(-.30, .30), r=(.30, .30), head_dy=.08, front_hands=True)
@pose("cover_eyes")
def _(t, A, ph):
    return dict(el_l=(-A["sw"] - .26, A["sh"] - .08), el_r=(A["sw"] + .26, A["sh"] - .08),
                l=(-.33, .22), r=(.33, .22), front_hands=True)
@pose("cover_ears")
def _(t, A, ph):
    return dict(el_l=(-A["sw"] - .42, .64), el_r=(A["sw"] + .42, .64),
                l=(-1.02, .20), r=(1.02, .20), front_hands=True)
@pose("hug_self")
def _(t, A, ph):
    sv = math.sin(t * 40) * .015
    return dict(l=(A["arm"] * .62 + sv, A["sh"] + A["arm"] * .70), r=(-A["arm"] * .62 - sv, A["sh"] + A["arm"] * .82), bend=(1, -1), shiver=1)
@pose("cower")
def _(t, A, ph):
    return dict(el_l=(-A["sw"] - .38, .54), el_r=(A["sw"] + .38, .54),
                l=(-.78, -.06), r=(.78, -.06), legs="squat", head_dy=.15, shiver=1, front_hands=True)
@pose("chin_think")
def _(t, A, ph):
    return dict(l=(A["sw"] * .40, A["sh"] + .50), el_r=(A["sw"] * .52, A["sh"] + .42), r=(.10, .82),
                bend=(1, -1), front_hands=True)
@pose("scratch_head")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, el_r=(A["sw"] + .48, .38), r=(.92 + math.sin(t * 12) * .04, -.16), front_hands=True)
@pose("facepalm")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, el_r=(max(.98, A["sw"] + .42), .56), r=(.04, .18), front_hands=True, head_dy=.08)
@pose("shrug")
def _(t, A, ph):
    return dict(l=(-A["sw"] - A["arm"] * .88, A["sh"] + .18), r=(A["sw"] + A["arm"] * .88, A["sh"] + .18), bend=(-1, 1), dy=-.03)
@pose("wave")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, r=(A["sw"] + A["arm"] * 1.15 + math.sin(t * 9) * .18, A["sh"] - A["arm"] * 1.45), bend=(1, 1))
@pose("beckon")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, r=(A["sw"] + A["arm"] * .55 + math.sin(t * 5) * .10, A["sh"] + .26), bend=(1, 1))
@pose("fist_shake")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, r=(A["sw"] + A["arm"] * .92, A["sh"] - A["arm"] * .75 + math.sin(t * 15) * .08), bend=(1, 1))
@pose("fists")
def _(t, A, ph):
    return dict(l=(-A["sw"] - .12, A["hem"] - .22), r=(A["sw"] + .12, A["hem"] - .22), bend=(1, -1), shiver=.4)
@pose("talk_gesture")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, r=(A["sw"] + A["arm"] * .62 + math.sin(t * 2.6) * .10, A["sh"] + .46 + math.sin(t * 3.3) * .08), bend=(1, 1))
@pose("explain")
def _(t, A, ph):
    return dict(l=(-A["sw"] - A["arm"] * .88 - math.sin(t * 2.2) * .07, A["sh"] + .30),
                r=(A["sw"] + A["arm"] * .88 + math.sin(t * 2.6) * .07, A["sh"] + .28), bend=(-1, 1))
@pose("whisper")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, el_r=(max(.82, A["sw"] + .26), .84), r=(.32, .56), lean=-.04, front_hands=True)
@pose("listen")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, el_r=(A["sw"] + .44, .64), r=(1.05, .18), lean=.05, front_hands=True)
@pose("peek")
def _(t, A, ph):
    return dict(l=(-A["sw"] - A["arm"] * .55, A["sh"] + .36), r=(A["sw"] + A["arm"] * .65, A["sh"] + .26),
                bend=(-1, 1), lean=.14, legs="stand")
@pose("look_around")
def _(t, A, ph):
    l, r = _arms_down(A); return dict(l=l, r=r, head_rot=math.sin(t * 1.4) * .12)
@pose("reach_forward")
def _(t, A, ph):
    return dict(l=(-.30, A["sh"] + .45), r=(.30, A["sh"] + .45), bend=(1, -1))
@pose("reach_up")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, r=(max(1.04, A["sw"] + A["arm"] * .88), A["sh"] - A["arm"] * 1.68), dy=-.06, bend=(1, 1), front_hands=True)
@pose("zombie")
def _(t, A, ph):
    return dict(l=(-A["sw"] * .95 + A["arm"] * 1.50, A["sh"] + .08),
                r=(A["sw"] * .95 + A["arm"] * 1.38, A["sh"] + .20),
                bend=(1, 1), head_rot=.18, legs="walk", stride=.4, bob=-abs(math.sin(ph * TAU)) * .03)
@pose("ghost_float")
def _(t, A, ph):
    return dict(l=(-A["sw"] - .15, A["sh"] + A["arm"] * 1.75), r=(A["sw"] + .15, A["sh"] + A["arm"] * 1.75),
                dy=math.sin(t * 1.6) * .1, legs="together")
@pose("possessed")
def _(t, A, ph):
    l, r = _arms_down(A); return dict(l=(l[0] - .1, l[1]), r=(r[0] + .1, r[1]), head_rot=.35 + math.sin(t * .8) * .05)
@pose("hold_front")
def _(t, A, ph):
    return dict(l=(-.28, A["sh"] + .62), r=(.28, A["sh"] + .62), bend=(1, -1))
@pose("hold_lamp_up")
def _(t, A, ph):
    l, _ = _arms_down(A); return dict(l=l, r=(A["sw"] + A["arm"] * .85, A["sh"] - .22), bend=(1, 1))
@pose("hold_side")
def _(t, A, ph):
    l, _ = _arms_down(A); return dict(l=l, r=(A["sw"] + A["arm"] * .48, A["sh"] + A["arm"] * 1.35))
@pose("carry_box")
def _(t, A, ph):
    return dict(l=(-.36, A["sh"] + .64), r=(.36, A["sh"] + .64), bend=(1, -1), carry=True)
@pose("phone")
def _(t, A, ph):
    l, _ = _arms_down(A); return dict(l=l, el_r=(A["sw"] + .42, .68), r=(.96, .28), front_hands=True)
@pose("read")
def _(t, A, ph):
    return dict(l=(-.28, A["sh"] + .46), r=(.28, A["sh"] + .46), bend=(1, -1))
@pose("eat")
def _(t, A, ph):
    u = (t * .55) % 1.0; sp = smooth(min(1, u * 3)) * (1 - smooth(max(0, u * 3 - 1.5)))
    return dict(l=(-.30, A["sh"] + .62), r=(.24 - .16 * sp, A["sh"] + .58 - (A["sh"] - .02) * sp), bend=(1, -1))
@pose("stir")
def _(t, A, ph):
    st = t * 2.2
    return dict(l=(-.20, A["sh"] + .60), r=(.38 + math.cos(st) * .10, A["sh"] + .54 + math.sin(st) * .05), bend=(1, -1))
@pose("sweep")
def _(t, A, ph):
    s = math.sin(t * 3)
    return dict(l=(-.10 + s * .18, A["sh"] + .44), r=(.22 + s * .22, A["sh"] + .78), bend=(1, -1))
@pose("comb_hair")
def _(t, A, ph):
    cs = (t * .45) % 1
    l, _ = _arms_down(A); return dict(l=l, el_r=(A["sw"] + .48, .38), r=(.94, -.32 + .64 * smooth(cs)), front_hands=True)
@pose("knock")
def _(t, A, ph):
    l, _ = _arms_down(A); kk = max(0, math.sin(t * 9)) ** 4
    return dict(l=l, r=(A["sw"] + A["arm"] * .82 + kk * .20, A["sh"] + .08), bend=(1, 1))
@pose("push")
def _(t, A, ph):
    return dict(l=(-A["sw"] * .95 + A["arm"] * 1.55, A["sh"] + .16),
                r=(A["sw"] * .95 + A["arm"] * 1.45, A["sh"] + .36), lean=.12, bend=(1, 1))
@pose("pick_up")
def _(t, A, ph):
    return dict(l=(-.16, A["sh"] + A["arm"] * 1.88), r=(.18, A["sh"] + A["arm"] * 1.84),
                legs="squat", dy=.30, head_dy=.16, bend=(1, -1))
@pose("stretch")
def _(t, A, ph):
    return dict(l=(-A["sw"] - A["arm"] * 1.0, A["sh"] - A["arm"] * 1.62),
                r=(A["sw"] + A["arm"] * 1.0, A["sh"] - A["arm"] * 1.62), bend=(-1, 1), dy=-.03)
@pose("yawn")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, el_r=(max(.78, A["sw"] + .22), .86), r=(.04, .58), front_hands=True)
@pose("slump")
def _(t, A, ph):
    l, r = _arms_down(A); return dict(l=(l[0] + .14, l[1] + .06), r=(r[0] - .14, r[1] + .06), head_dy=.12, lean=.0)
@pose("dance")
def _(t, A, ph):
    s = math.sin(t * 5)
    return dict(l=(-A["sw"] - A["arm"] * 1.05, A["sh"] + .05 + s * .28),
                r=(A["sw"] + A["arm"] * 1.05, A["sh"] + .05 - s * .28),
                bend=(-1, 1), dy=-abs(s) * .05, lean=s * .05)
@pose("jump_joy")
def _(t, A, ph):
    j = abs(math.sin(t * 4)) ** 2
    return dict(l=(-A["sw"] - A["arm"] * 1.05, A["sh"] - A["arm"] * 1.60),
                r=(A["sw"] + A["arm"] * 1.05, A["sh"] - A["arm"] * 1.60),
                bend=(-1, 1), dy=-j * .6, legs="together", airborne=True)
@pose("salute")
def _(t, A, ph):
    l, _ = _arms_down(A)
    return dict(l=l, el_r=(max(1.26, A["sw"] + .68), .34), r=(.74, -.14), front_hands=True)
@pose("clap")
def _(t, A, ph):
    c_ = abs(math.sin(t * 7))
    return dict(l=(-.08 - c_ * .24, A["sh"] + .48), r=(.08 + c_ * .24, A["sh"] + .48), bend=(1, -1))
@pose("check_watch")
def _(t, A, ph):
    return dict(l=(-.02, A["sh"] + .48), r=(A["sw"] + .14, A["hem"] - .08), bend=(1, -1))
@pose("stagger")
def _(t, A, ph):
    l, r = _arms_down(A)
    return dict(l=(l[0] - .32, A["sh"] + .35), r=(r[0] + .32, A["sh"] + .45), lean=math.sin(t * 2.2) * .1, legs="apart", bend=(-1, 1))
@pose("lie_down")
def _(t, A, ph):
    l, r = _arms_down(A); return dict(l=l, r=r, lie=True)
@pose("scream")
def _(t, A, ph):
    return dict(el_l=(-A["sw"] - .36, .76), el_r=(A["sw"] + .36, .76),
                l=(-.86, .42), r=(.86, .42), shiver=.8, front_hands=True)
@pose("hands_behind")
def _(t, A, ph):
    return dict(l=(-A["sw"] * .36, A["hem"] - .22), r=(A["sw"] * .36, A["hem"] - .22), bend=(1, -1), arms_back=True)
@pose("offer")
def _(t, A, ph):
    return dict(l=(-.25, A["sh"] + .58), r=(.25, A["sh"] + .58), bend=(1, -1), lean=.04, head_dy=.05)
@pose("guard")
def _(t, A, ph):
    return dict(l=(-A["sw"] - A["arm"] * .60, A["sh"] + .14), r=(A["sw"] + A["arm"] * .60, A["sh"] + .14), legs="apart", bend=(-1, 1))

def leg_chains(A, p, ph):
    """Final leg chains (hip, knee, foot) in head units. Feet ALWAYS end on the ground line (A['feet']),
    except 'lie'. Hips are already lowered for sit/floor/squat/kneel (the body is dropped by the same amount)."""
    hem = A["hem"]; feet = A["feet"]; leg = A["leg"]
    mode = p.get("legs", "stand"); hx = .22
    drop = LEG_DROP.get(mode, 0) * leg
    hy = hem - .1 + drop
    if mode == "walk" or mode == "run":
        out = []
        st = p.get("stride", 1.0) * (1.5 if mode == "run" else 1)
        for s in (-1, 1):
            phs = ph * TAU + (0 if s < 0 else math.pi)
            fx = s * .27 + math.sin(phs) * .12 * st
            lift = max(0, math.cos(phs)) * .16 * st
            hip = (s * hx, hy); foot = (fx, feet - lift)
            knee = ((hip[0] + foot[0]) / 2 + s * .04, (hip[1] + foot[1]) / 2 - lift * .3)
            out.append((hip, knee, foot))
        return out
    if mode == "sit":          # on a chair/bench seen from the front: thighs come toward camera, shins down
        return [((s * hx, hy), (s * .34, hy + .1), (s * .32, feet)) for s in (-1, 1)]
    if mode == "floor":        # cross-legged on the floor
        return [((s * hx, hy), (s * .8, feet - .1), (-s * .2, feet - .02)) for s in (-1, 1)]
    if mode == "squat":
        return [((s * hx, hy), (s * .62, hy - .12), (s * .32, feet)) for s in (-1, 1)]
    if mode == "kneel":        # knees on the ground, shins folded back and splayed so the fold reads from the front
        return [((s * hx, hy), (s * .34, feet - .06), (s * .62, feet - .02)) for s in (-1, 1)]
    spread = {"stand": .27, "apart": .45, "together": .1}.get(mode, .27)
    out = []
    for s in (-1, 1):
        hip = (s * hx, hy); foot = (s * spread, feet)
        knee_shift = 0.
        if "vignette_feet" in p:
            left,right,flex = p["vignette_feet"]
            width,lift = left if s < 0 else right
            foot = (s*width,feet-lift)
            knee_shift = s*flex
        if "blocking" in p:
            lane, w = p["blocking"]
            left, right, flex = {"wide": (.66,.60,.09), "near": (.14,.21,.03),
                                 "brace": (.72,.48,.23), "trail": (.43,.74,.15)}[lane]
            step = min(1.,max(0., w*1.65-(.65 if s < 0 else 0.)))
            target = left if s < 0 else right
            foot = (s * (spread + (target-spread)*step),
                    feet - abs(target-spread)*.43*math.sin(math.pi*step))
            knee_shift = s*flex*w
        out.append((hip, ((hip[0] + foot[0]) / 2 + knee_shift, (hip[1] + foot[1]) / 2), foot))
    return out

LEG_DROP = {"sit": .5, "floor": .9, "squat": .45, "kneel": .5}

# ================================================================ main draw
def resolve(who):
    if isinstance(who, dict):
        return who
    if who not in CHARACTERS:
        raise KeyError(f"unknown character '{who}'. See catalog/index.md (characters)")
    return CHARACTERS[who].params["spec"]

def height_units(spec):
    A = proportions(spec)
    return A["feet"] + .07 - A["top"]

def _performance(s, A, pose, t, ph):
    if pose == "stand" and "ensemble" in s:
        return ensemble_costume.ready(A,s,t,ph)
    if pose == "stand" and s.get("station"):
        return guardian_costume.ready(A,s,t,ph)
    if isinstance(pose, dict):
        return pose
    fn = POSES.get(pose) if isinstance(pose,str) else None
    return (fn or POSES["stand"])(t,A,ph)

def head_y(who, y, h, pose="stand", t=0.0, legs=None):
    """World y of the head centre for a character standing at ground y with height h in this pose (camera focus)."""
    s = resolve(who); A = proportions(s)
    p = _performance(s,A,pose,t,t*1.1)
    if legs:
        p = dict(p, legs=legs)
    R = h / height_units(s)
    if p.get("lie"):
        return y - .95 * R
    drop = LEG_DROP.get(p.get("legs", "stand"), 0) * A["leg"] + p.get("bob", 0.0) + p.get("dy", 0.0) + p.get("head_dy", 0.0)
    if "hip_roll" in p:
        drop += (A["hem"]-.1-p.get("head_dy",0))*(1-math.cos(p["hip_roll"]))
    return y + (-(A["feet"] + .07) + drop) * R

def seat_y(who, y, h):
    """World y of the seat surface for legs='sit' (put a bench/chair top here, or pick y = seat_top + this gap)."""
    s = resolve(who); A = proportions(s)
    return y + (-(A["feet"] + .07) + A["hem"] - .1 + LEG_DROP["sit"] * A["leg"]) * h / height_units(s)

def head_pos(who, x, y, h, pose="stand", t=0.0, flip=False, legs=None):
    """World (x, y) of the head centre (also correct for lying poses, where the head is beside x)."""
    s = resolve(who); A = proportions(s)
    p = _performance(s,A,pose,t,t*1.1)
    hx = x
    if "hip_roll" in p:
        off=(A["hem"]-.1-p.get("head_dy",0))*math.sin(p["hip_roll"])*h/height_units(s)
        hx = x-off if flip else x+off
    if p.get("lie"):
        off = (A["feet"] + .07 - (A["feet"] + 1.25) / 2) * h / height_units(s)
        hx = x + off if flip else x - off
    return hx, head_y(who, y, h, pose, t, legs)

def draw(ctx, who, x, y, h, t=0.0, k=(1, 1, 1), look=None, pose="stand", flip=False, view="front",
         held=None, attach=None, walk_phase=None, legs=None, **_):
    s = dict(resolve(who)); s["_t"] = t
    A = proportions(s)
    L = look or Look(t=t)
    if L.t == 0 and t:
        L = L.copy(t=t)
    ph = walk_phase if walk_phase is not None else t * 1.1
    p = _performance(s,A,pose,t,ph)
    presenting=s.get("presenter") and pose=="stand"
    if presenting:
        p=dict(p,l=(-.54,A["hem"]-.17),r=(1.37,A["sh"]+.14),bend=(1,1))
        if look is None: L=L.copy(mouth="smile")
    if legs:                   # any upper-body act while seated / kneeling: legs="sit" | "floor" | "kneel" | "squat" | "stand"
        p = dict(p, legs=legs)
        p.pop("blocking",None)
        p.pop("vignette_feet",None)
    units = height_units(s)
    R = h / units
    feet = A["feet"]
    ctx.save(); ctx.translate(x, y); ctx.scale(-R if flip else R, R)
    if p.get("lie"):           # x = centre of the lying body, head on the left, head rests on the ground line
        ctx.rotate(-math.pi / 2); ctx.translate(.95, (feet + 1.25) / 2)
    ctx.translate(0, -feet - .07)
    lean = p.get("lean", 0.0) + math.sin(t * 1.1 + s.get("phase", 0)) * .006
    if "hip_roll" in p:
        lean = 0
    ctx.translate(0, feet); ctx.rotate(lean); ctx.translate(0, -feet)
    drop = LEG_DROP.get(p.get("legs", "stand"), 0) * A["leg"]
    bob = p.get("bob", 0.0) + p.get("dy", 0.0)
    sh = p.get("shiver", 0) * math.sin(t * 41) * .012
    P = CharacterPen(ctx, k, ol=.03)
    # legs are drawn in "feet anchored" space; the upper body is dropped by `drop` + bob
    legs = leg_chains(A, p, ph)
    fb = bob if p.get("airborne") else 0.0          # jumping: the feet leave the ground too
    legs = [((hp[0], hp[1] + bob), (kn[0], kn[1] + (bob if fb else bob * .5)), (ft[0], ft[1] + fb)) for hp, kn, ft in legs]
    def body_frame():
        ctx.translate(sh,drop+bob)
        if "hip_roll" in p:
            pivot=A["hem"]-.1
            ctx.translate(0,pivot);ctx.rotate(p["hip_roll"]);ctx.translate(0,-pivot)
    ctx.save()
    if s.get("station"):
        ctx.save(); body_frame()
        guardian_costume.rig(ctx,P,A,s,t)
        ctx.restore()
    if "ensemble" in s:
        ctx.save(); body_frame()
        ensemble_costume.luggage(P,A,s)
        ctx.restore()
    if s.get("exp_back"):
        ctx.save(); body_frame()
        exp_characters.draw_exp_back(ctx, P, A, s, t)
        ctx.restore()
    if s.get("mantle"):
        ctx.save();body_frame()
        shoulder=A["sh"];tail=A["hem"]+A["leg"]*.52
        drift=.16*math.sin(2*t);tone=s["mantle"]
        for side in (-1,1):
            hem=side*1.03+drift
            P.poly([(side*.29,shoulder-.19),(side*A["sw"],shoulder),
                    (hem,tail-.19),(hem-side*.21,tail-.03),(hem-side*.38,tail-.22),
                    (side*.12,tail-.09)],shade(tone,.76),shade=.4)
            P.line([(side*A["sw"]*.78,shoulder+.18),(hem-side*.19,tail-.27)],tone,.047)
        ctx.restore()
    draw_bottom(ctx, P, s, A, legs, view)
    ctx.restore()
    ctx.save(); body_frame()
    bend = p.get("bend", (1, -1))
    arm_l, arm_r = A["arm"], A["arm"]
    sw, shy = A["sw"], A["sh"]
    skin = _skin(s)
    hands = {"l": p.get("l"), "r": p.get("r")}
    shoulders = {}
    elbows = {}
    for side in ("l", "r"):
        sx = -sw if side == "l" else sw
        sh_pt = (sx * .95, shy + .02)
        shoulders[side] = sh_pt
        h_pt = hands[side]
        el_ov = p.get("el_" + side)
        bnd = bend[0 if side == "l" else 1]
        if el_ov is not None:
            elbows[side] = el_ov
            hands[side] = h_pt
        else:
            if not (presenting and side == "r"):
                dx, dy = h_pt[0] - sh_pt[0], h_pt[1] - sh_pt[1]
                d = math.hypot(dx, dy)
                max_d = arm_l + arm_r - 1e-3
                if d > max_d:
                    h_pt = (sh_pt[0] + dx * max_d / d, sh_pt[1] + dy * max_d / d)
                    hands[side] = h_pt
            elbows[side] = ik2(sh_pt, h_pt, arm_l, arm_r, bnd)

    lw_arm = .065 if A["eye"] == "kid" else .07
    has_short_sleeve = s.get("sleeve", True) and not s.get("long_sleeves") and s.get("top") not in ("tank", "singlet", "bare", "sabai", "robe")
    sl_col = _c(s.get("top_col", "olive"), COL) if s.get("top") != "dress" else _c(s.get("top_col"), COL)

    def draw_arm_full(side):
        sh_pt, el, hand = shoulders[side], elbows[side], hands[side]
        round_line(ctx, [sh_pt, el, hand], lit(INK, k), lw_arm)
        if s.get("long_sleeves"):
            cuff = (hand[0] + (el[0] - hand[0]) * .13, hand[1] + (el[1] - hand[1]) * .13)
            P.taper([sh_pt, el, cuff], .28, .18, _c(s["top_col"], COL))
            P.taper([cuff, hand], .18, .14, (185, 206, 245), outline=False)
        elif has_short_sleeve:
            mid = (sh_pt[0] + (el[0] - sh_pt[0]) * .55, sh_pt[1] + (el[1] - sh_pt[1]) * .55)
            P.taper([sh_pt, mid], .2, .16, sl_col, outline=False)

    def draw_arm_upper(side):
        sh_pt, el = shoulders[side], elbows[side]
        round_line(ctx, [sh_pt, el], lit(INK, k), lw_arm)
        if s.get("long_sleeves"):
            P.taper([sh_pt, el], .28, .22, _c(s["top_col"], COL))
        elif has_short_sleeve:
            mid = (sh_pt[0] + (el[0] - sh_pt[0]) * .55, sh_pt[1] + (el[1] - sh_pt[1]) * .55)
            P.taper([sh_pt, mid], .2, .16, sl_col, outline=False)

    def draw_arm_fore(side):
        el, hand = elbows[side], hands[side]
        round_line(ctx, [el, hand], lit(INK, k), lw_arm)
        if s.get("long_sleeves"):
            cuff = (hand[0] + (el[0] - hand[0]) * .13, hand[1] + (el[1] - hand[1]) * .13)
            P.taper([el, cuff], .22, .18, _c(s["top_col"], COL))
            P.taper([cuff, hand], .18, .14, (185, 206, 245), outline=False)

    def hand_dot(side):
        hand = hands[side]
        if presenting and side == "r":
            xh, yh = hand
            P.curve([(xh - .06, yh - .04), (xh + .005, yh - .13), (xh + .06, yh - .12),
                     (xh + .05, yh - .05), (xh + .22, yh - .10), (xh + .25, yh - .06),
                     (xh + .12, yh + .05), (xh - .045, yh + .065)], skin)
            return
        hr = .075 if A["eye"] != "kid" else .07
        if p.get("point") == side:
            el = elbows[side]
            ang = math.atan2(hand[1] - el[1], hand[0] - el[0])
            fx = hand[0] + math.cos(ang) * .125
            fy = hand[1] + math.sin(ang) * .125
            ctx.new_path()
            ctx.arc(hand[0], hand[1], hr, ang + .46, ang + TAU - .46)
            ctx.arc(fx, fy, .032, ang - 1.45, ang + 1.45)
            ctx.close_path()
            src(ctx, lit(skin, k)); ctx.fill_preserve()
            src(ctx, lit(INK, k)); ctx.set_line_width(.03); ctx.stroke()
            return
        P.circ(hand[0], hand[1], hr, skin)

    def draw_held_for(side):
        if "ensemble" in s and side=="r" and not any(item[0]==side for item in (held or ())):
            other=hands["l"] if p.get("dual_grip") and not held else None
            ensemble_goods.draw(ctx,P,s["ensemble"][0],s,t,hands[side],p.get("wrist_roll",0),other)
        if s.get("station") and side == "r" and not any(item[0] == side for item in (held or ())):
            guardian_costume.implement(ctx,P,s["station"],s["power_core"],t,hands[side])
        if not held:
            return
        from . import props as _props
        for hnd, pid, size, ang in held:
            if hnd != side:
                continue
            hx, hy = hands[hnd]
            ctx.save(); ctx.translate(hx, hy + size * .35); ctx.rotate(ang)
            _props.REG.draw(ctx, pid, 0, 0, size, t=t, k=k)
            ctx.restore()

    info = dict(R=R, hands={"l": hands["l"], "r": hands["r"]}, head=(0, 0), feet=(0, A["feet"]), drop=drop + bob)

    if p.get("arms_back"):
        for side in ("l", "r"):
            draw_arm_full(side)
            draw_held_for(side)
            hand_dot(side)
    if s.get("backpack"):
        P.rect(-sw * .9, shy - .05, sw * 1.8, A["hem"] - shy - .2, _c(s["backpack"], COL), True, r=.15)
    if view == "front" and not s.get("headless"):
        ctx.save(); ctx.translate(0, p.get("head_dy", 0.0)); ctx.rotate(p.get("head_rot", 0.0))
        hair_back(ctx, P, s, L); ctx.restore()
    draw_top(ctx, P, s, A, view)
    if "ensemble" in s:
        ensemble_costume.garment(P,A,s,view)
    if s.get("exp_front"):
        exp_characters.draw_exp_front(ctx, P, A, s, view)

    front = []
    if not p.get("arms_back"):
        for side in ("l", "r"):
            hx_, hy_ = hands[side]
            near_face = math.hypot(hx_, hy_ - p.get("head_dy", 0.0)) < 1.15
            if view == "front" and (p.get("front_hands") or near_face):
                front.append(side)
                draw_arm_upper(side)
            else:
                draw_arm_full(side)
                draw_held_for(side)
                hand_dot(side)

    hd = p.get("head_dy", 0.0)
    ctx.save(); ctx.translate(0, hd); ctx.rotate(p.get("head_rot", 0.0))
    if not s.get("headless"):
        draw_head(ctx, P, s, L, view, back=False)
        if view == "front" and s.get("ghost_face"):
            horror_face.draw_ghost_face(ctx, P, s, L)
            if s.get("exp_head"):
                exp_characters.draw_exp_head(ctx, P, s, L)
    else:
        P.ell(0, shy - .2, .25, .09, (60, 10, 16))
    ctx.restore()

    for side in front:
        draw_arm_fore(side)
        draw_held_for(side)
        hand_dot(side)
    if attach:
        attach(ctx, info)
    ctx.restore()
    ctx.restore()
    return info

def draw_asset(ctx, x, y, h, t=0.0, k=(1, 1, 1), flip=False, spec=None, **kw):
    return draw(ctx, spec, x, y, h, t=t, k=k, flip=flip, **kw)

# ================================================================ 100 presets
CHARACTERS = Registry()

def _p(id, th, tags, **spec):
    spec.setdefault("face_id",id)
    spec.setdefault("skin","white")
    CHARACTERS.add(id, th, tags, draw_asset, dict(spec=spec), aspect=.55)

# ---- children (20)
_p("kid_boy_spiky", "เด็กชายผมชี้ (ตัวเอกเด็ก)", ["child", "boy", "hero"], age="child", hair="spiky", top="shirt", top_col="khaki", bottom="shorts", bottom_col="brown", shoes="sandal", bags=True)
_p("kid_girl_pigtails", "เด็กหญิงผมแกละ", ["child", "girl"], age="child", hair="pigtails", top="dress", top_col="pink", bottom="none", shoes="sandal")
_p("kid_girl_bob_school", "เด็กหญิงชุดนักเรียน ผมบ๊อบ", ["child", "girl", "school"], age="child", hair="bob", top="uniform", top_col="white", bottom="skirt", bottom_col="navy", shoes="black")
_p("kid_boy_school", "เด็กชายชุดนักเรียน", ["child", "boy", "school"], age="child", hair="short", top="uniform", top_col="white", bottom="shorts", bottom_col="navy")
_p("kid_toddler", "เด็กเล็ก", ["baby", "toddler"], age="baby", hair="topknot", top="tee", top_col="sky", bottom="shorts", bottom_col="cream", shoes="bare")
_p("kid_boy_cap", "เด็กชายใส่หมวกแก๊ป", ["child", "boy"], age="child", hair="short", hat="cap", hat_col="red", top="tee", top_col="mustard", bottom="shorts", bottom_col="denim", shoes="sandal")
_p("kid_girl_ponytail", "เด็กหญิงหางม้า", ["child", "girl"], age="child", hair="ponytail", top="tee", top_col="mint", bottom="skirt", bottom_col="plum", shoes="sandal")
_p("kid_boy_messy", "เด็กชายผมยุ่ง เสื้อยืด", ["child", "boy"], age="child", hair="messy", top="tee", top_col="brick", bottom="shorts", bottom_col="khaki", shoes="bare")
_p("kid_girl_flower", "เด็กหญิงทัดดอกไม้", ["child", "girl"], age="child", hair="long_fringe", hair_len=1.6, hat="flower", top="dress", top_col="cream", bottom="none", shoes="sandal")
_p("kid_novice_monk", "สามเณร", ["child", "monk", "temple"], age="child", hair="shaved", top="robe", top_col="saffron", bottom="none", shoes="bare")
_p("kid_glasses", "เด็กแว่น", ["child", "boy", "nerd"], age="child", hair="side", glasses="round", top="shirt", top_col="sky", bottom="shorts", bottom_col="navy")
_p("kid_barefoot_village", "เด็กบ้านนอกเท้าเปล่า", ["child", "boy", "village"], age="child", hair="crew", top="singlet", top_col="white", bottom="shorts", bottom_col="olive", shoes="bare")
_p("kid_girl_braid", "เด็กหญิงผมเปีย", ["child", "girl"], age="child", hair="braid", top="blouse", top_col="lilac", bottom="skirt", bottom_col="navy", shoes="black")
_p("kid_hoodie", "เด็กใส่ฮู้ด", ["child"], age="child", hair="short", top="hoodie", top_col="teal", bottom="pants", bottom_col="grey", shoes="black")
_p("kid_boy_tan", "เด็กชายเสื้อยืดเขียว", ["child", "boy"], age="child", hair="spiky", top="tee", top_col="green", bottom="shorts", bottom_col="brown", shoes="sandal")
_p("kid_girl_dark", "เด็กหญิงผมหยิก ชุดสีมัสตาร์ด", ["child", "girl"], age="child", hair="curly", top="dress", top_col="mustard", bottom="none", shoes="sandal")
_p("kid_scout", "เด็กชุดสเก๊าต์ ผูกผ้าพันคอ", ["child", "boy", "school"], age="child", hair="short", top="shirt", top_col="khaki", bottom="shorts", bottom_col="khaki", scarf="red", shoes="black")
_p("kid_girl_scout", "เด็กเนตรนารี", ["child", "girl", "school"], age="child", hair="bob", top="shirt", top_col="navy", bottom="skirt", bottom_col="navy", scarf="yellow", shoes="black")
_p("kid_temple_boy", "เด็กวัด", ["child", "boy", "temple"], age="child", hair="crew", top="tee", top_col="white", bottom="shorts", bottom_col="black", shoes="bare")
_p("kid_baby_girl", "เด็กหญิงตัวเล็ก ผมจุก", ["baby", "girl"], age="baby", hair="topknot", top="dress", top_col="rose", bottom="none", shoes="bare")
# ---- teens (15)
_p("teen_boy_spiky", "วัยรุ่นชายผมชี้ (ตัวเอก)", ["teen", "boy", "hero"], age="teen", hair="spiky", top="shirt", top_col="slate", bottom="pants", bottom_col="navy", bags=True)
_p("teen_boy_school", "นักเรียนชาย ม.ปลาย", ["teen", "boy", "school"], age="teen", hair="short", top="uniform", top_col="white", bottom="pants", bottom_col="black", belt=True)
_p("teen_girl_school", "นักเรียนหญิง ม.ปลาย", ["teen", "girl", "school"], age="teen", hair="long_fringe", hair_len=1.9, top="uniform", top_col="white", bottom="skirt", bottom_col="navy", tie="navy")
_p("teen_girl_long", "วัยรุ่นหญิงผมยาว", ["teen", "girl"], age="teen", hair="long", top="tee", top_col="lilac", bottom="pants", bottom_col="denim")
_p("teen_hoodie", "วัยรุ่นใส่ฮู้ด", ["teen"], age="teen", hair="messy", top="hoodie", top_col="grey", bottom="pants", bottom_col="black")
_p("teen_cap_backwards", "วัยรุ่นหมวกแก๊ป", ["teen", "boy"], age="teen", hair="short", hat="cap", hat_col="navy", top="tee", top_col="red", bottom="shorts", bottom_col="khaki", shoes="white")
_p("teen_glasses_girl", "วัยรุ่นหญิงใส่แว่น", ["teen", "girl", "nerd"], age="teen", hair="bob", glasses="round", top="cardigan", top_col="mustard", inner_col="white", bottom="skirt", bottom_col="brown")
_p("teen_girl_sport", "วัยรุ่นหญิงชุดกีฬา", ["teen", "girl", "sport"], age="teen", hair="ponytail", top="tee", top_col="sky", bottom="shorts", bottom_col="navy", shoes="white")
_p("teen_boy_jacket", "วัยรุ่นชายแจ็กเก็ต", ["teen", "boy"], age="teen", hair="side", top="jacket", top_col="army", inner_col="black", bottom="pants", bottom_col="denim")
_p("teen_explorer", "วัยรุ่นสายผจญภัย ไฟฉายคาดหัว", ["teen", "boy", "explorer"], age="teen", hair="spiky", hat="headlamp", top="shirt", top_col="olive", bottom="pants", bottom_col="brown", backpack="brick", strap="brown", bags=True)
_p("teen_backpacker", "วัยรุ่นสะพายเป้", ["teen", "girl"], age="teen", hair="ponytail", top="tee", top_col="teal", bottom="pants", bottom_col="khaki", backpack="mustard")
_p("teen_boy_tank", "วัยรุ่นชายเสื้อกล้าม", ["teen", "boy"], age="teen", hair="crew", top="tank", top_col="white", bottom="shorts", bottom_col="red", shoes="sandal")
_p("teen_girl_cute", "วัยรุ่นหญิงหน้าม้า", ["teen", "girl"], age="teen", hair="long_fringe", top="blouse", top_col="pink", bottom="skirt", bottom_col="cream", blush=True)
_p("teen_uni_girl", "นักศึกษาหญิง", ["teen", "girl", "university"], age="teen", hair="long", top="shirt", top_col="white", bottom="longskirt", bottom_col="black", shoes="black")
_p("teen_uni_boy", "นักศึกษาชาย", ["teen", "boy", "university"], age="teen", hair="side", top="shirt", top_col="white", bottom="pants", bottom_col="black", tie="navy", belt=True)
# ---- adult women (22)
_p("woman_aunt_kaew", "น้าแก้ว (ผมยาว ผ้าพันคอแดง)", ["adult", "woman", "village", "mystery"], hair="long", hair_len=2.0, top="blouse", top_col="cream", bottom="sarong", bottom_col="purple", scarf="red", shoes="sandal", lips=(176, 34, 46))
_p("woman_mother_bun", "แม่บ้านมวยผม", ["adult", "woman", "mother"], hair="bun", top="blouse", top_col="sky", bottom="sarong", bottom_col="brown", shoes="sandal")
_p("woman_office", "พนักงานออฟฟิศหญิง", ["adult", "woman", "office"], hair="bob", top="jacket", top_col="navy", inner_col="white", bottom="skirt", bottom_col="navy", shoes="black")
_p("woman_nurse", "พยาบาล", ["adult", "woman", "hospital"], hair="bun", hat="nurse", top="dress", top_col="white", bottom="none", shoes="white")
_p("woman_doctor", "หมอหญิง", ["adult", "woman", "hospital"], hair="ponytail", glasses="square", top="coat", top_col="white", inner_col="sky", bottom="pants", bottom_col="grey")
_p("woman_vendor", "แม่ค้าตลาด ผ้ากันเปื้อน", ["adult", "woman", "market"], hair="bun", top="tee", top_col="rose", apron="mustard", bottom="sarong", bottom_col="plum", shoes="sandal", build="chubby")
_p("woman_farmer_conical", "ชาวนาหญิง งอบ", ["adult", "woman", "farmer"], hair="long", hat="conical", top="farmer", top_col="indigo", bottom="pants", bottom_col="indigo", pakoma="red", shoes="bare")
_p("woman_teacher", "ครูผู้หญิงใส่แว่น", ["adult", "woman", "school"], hair="bun", glasses="square", top="blouse", top_col="white", bottom="longskirt", bottom_col="navy", shoes="black")
_p("woman_traditional", "หญิงชุดไทยสไบ", ["adult", "woman", "traditional"], hair="bun", top="sabai", top_col="mustard", sash_col="maroon", bottom="sarong", bottom_col="maroon", shoes="bare", necklace=True)
_p("woman_white_dress", "หญิงชุดขาวผมยาว", ["adult", "woman", "ghost-ready"], hair="long", hair_len=2.3, top="dress", top_col="white", bottom="none", shoes="bare")
_p("woman_jacket_jeans", "สาวแจ็กเก็ตยีนส์", ["adult", "woman"], hair="ponytail", top="jacket", top_col="denim", inner_col="white", bottom="pants", bottom_col="black", shoes="white")
_p("woman_village_wife", "เมียชาวบ้าน ผ้าถุง", ["adult", "woman", "village"], hair="long_fringe", top="blouse", top_col="green", bottom="sarong", bottom_col="navy", shoes="sandal")
_p("woman_rich", "คุณนายสร้อยมุก", ["adult", "woman", "rich"], hair="bob", top="dress", top_col="maroon", bottom="none", earrings=True, necklace=True, lips=(170, 40, 60), shoes="black", build="chubby")
_p("woman_police", "ตำรวจหญิง", ["adult", "woman", "police"], hair="bun", hat="police", top="police", top_col="police", bottom="skirt", bottom_col="police", shoes="black")
_p("woman_shaman", "แม่หมอ ชุดขาว ลูกประคำ", ["adult", "woman", "shaman", "spiritual"], hair="bun", hair_col="dark", top="blouse", top_col="white", bottom="sarong", bottom_col="white", beads=True, shoes="bare")
_p("woman_cook", "แม่ครัว", ["adult", "woman", "cook"], hair="bun", hat="bandana", hat_col="red", top="tee", top_col="white", apron="slate", bottom="pants", bottom_col="black", build="chubby")
_p("woman_headscarf", "หญิงคลุมผม (ภาคใต้)", ["adult", "woman", "south"], hair="bald", hat="hood", hat_col="teal", top="blouse", top_col="teal", bottom="longskirt", bottom_col="plum", shoes="sandal")
_p("woman_young_wife", "สาวผมยาวกระโปรงยาว", ["adult", "woman"], hair="wavy", top="blouse", top_col="rose", bottom="longskirt", bottom_col="cream", shoes="sandal")
_p("woman_bride", "เจ้าสาว", ["adult", "woman", "wedding"], hair="bun", hat="crown", top="sabai", top_col="cream", sash_col="yellow", bottom="sarong", bottom_col="yellow", necklace=True, shoes="bare")
_p("woman_mourner", "หญิงชุดดำงานศพ", ["adult", "woman", "funeral"], hair="bun", top="blouse", top_col="black", bottom="longskirt", bottom_col="black", shoes="black")
_p("woman_dark_skin", "หญิงผมหยิก เสื้อสีส้ม", ["adult", "woman"], hair="curly", top="tee", top_col="orange", bottom="pants", bottom_col="denim")
_p("woman_tourist", "นักท่องเที่ยวหญิงผมบลอนด์", ["adult", "woman", "foreigner"], hair="long", hair_col="blonde", top="tank", top_col="sky", bottom="shorts", bottom_col="khaki", hat="straw", shoes="sandal")
# ---- adult men (28)
_p("man_farmer", "ชาวนาชาย ม่อฮ่อม ผ้าขาวม้า", ["adult", "man", "farmer", "village"], hair="short", hat="straw", top="farmer", top_col="indigo", bottom="pants", bottom_col="indigo", pakoma="red", shoes="bare")
_p("man_office", "พนักงานออฟฟิศชาย", ["adult", "man", "office"], hair="side", top="shirt", top_col="white", tie="maroon", bottom="pants", bottom_col="grey", belt=True)
_p("man_police", "ตำรวจ", ["adult", "man", "police"], hair="crew", hat="police", top="police", top_col="police", bottom="pants", bottom_col="police", shoes="black")
_p("man_soldier", "ทหาร", ["adult", "man", "army"], hair="crew", hat="cap", hat_col="army", top="shirt", top_col="army", bottom="pants", bottom_col="army", belt=True, shoes="black")
_p("man_doctor", "หมอชาย", ["adult", "man", "hospital"], hair="side", glasses="square", top="coat", top_col="white", inner_col="sky", tie="navy", bottom="pants", bottom_col="navy")
_p("man_monk", "พระสงฆ์", ["adult", "man", "monk", "temple"], hair="shaved", top="robe", top_col="saffron", bottom="none", shoes="bare")
_p("man_shaman", "หมอผี ชุดขาว ลูกประคำ", ["adult", "man", "shaman", "spiritual"], hair="crew", hair_col="dark", top="singlet", top_col="white", bottom="pants", bottom_col="white", beads=True, tattoo_face=True, shoes="bare", stubble=True)
_p("man_headman", "ผู้ใหญ่บ้าน", ["adult", "man", "village", "leader"], hair="short", top="shirt", top_col="khaki", pakoma="red", bottom="pants", bottom_col="black", build="chubby", mustache=True)
_p("man_moto_taxi", "วินมอเตอร์ไซค์ เสื้อกั๊กส้ม", ["adult", "man", "city"], hair="short", hat="helmet", hat_col="orange", top="jacket", top_col="orange", inner_col="black", bottom="pants", bottom_col="denim")
_p("man_fisherman", "ชาวประมง", ["adult", "man", "river", "sea"], hair="messy", hat="conical", top="singlet", top_col="white", bottom="shorts", bottom_col="maroon", shoes="bare")
_p("man_builder", "คนงานก่อสร้าง", ["adult", "man", "worker"], hair="short", hat="helmet", top="tee", top_col="grey", bottom="pants", bottom_col="brown", shoes="black", stubble=True)
_p("man_shopkeeper", "เถ้าแก่ร้านโชห่วย เสื้อกล้าม", ["adult", "man", "shop"], hair="bald", hair_col="dark", top="singlet", top_col="white", bottom="shorts", bottom_col="navy", build="big", shoes="sandal")
_p("man_teacher", "ครูผู้ชายใส่แว่น", ["adult", "man", "school"], hair="side", glasses="square", top="shirt", top_col="sky", bottom="pants", bottom_col="navy", belt=True)
_p("man_young_cap", "หนุ่มหมวกแก๊ป", ["adult", "man"], hair="short", hat="cap", hat_col="black", top="tee", top_col="olive", bottom="pants", bottom_col="denim", shoes="white")
_p("man_hoodie", "หนุ่มฮู้ดดำ", ["adult", "man"], hair="messy", top="hoodie", top_col="black", bottom="pants", bottom_col="grey")
_p("man_detective", "นักสืบ แจ็กเก็ต", ["adult", "man", "detective"], hair="side", top="coat", top_col="khaki", inner_col="white", tie="black", bottom="pants", bottom_col="brown", stubble=True)
_p("man_tattoo", "หนุ่มเสื้อกล้าม รอยสัก", ["adult", "man"], hair="mohawk", top="tank", top_col="black", bottom="pants", bottom_col="denim", tattoo_face=True)
_p("man_drunk_uncle", "ลุงขี้เมา หน้าแดง", ["adult", "man", "village", "comic"], hair="messy", top="shirt", top_col="brick", bottom="shorts", bottom_col="khaki", redface=True, stubble=True, build="chubby", shoes="sandal")
_p("man_guard", "ยามรักษาความปลอดภัย", ["adult", "man", "guard"], hair="crew", hat="police", hat_col="navy", top="police", top_col="navy", bottom="pants", bottom_col="navy", mustache=True)
_p("man_chef", "พ่อครัว", ["adult", "man", "cook"], hair="short", hat="bandana", hat_col="white", top="shirt", top_col="white", apron="black", bottom="pants", bottom_col="black")
_p("man_driver", "คนขับรถ", ["adult", "man"], hair="short", top="shirt", top_col="sky", bottom="pants", bottom_col="navy", mustache=True, build="chubby")
_p("man_rich", "เศรษฐี สูทหรู", ["adult", "man", "rich"], hair="side", top="suit", top_col="black", inner_col="white", tie_col="maroon", bottom="pants", bottom_col="black", build="big", necklace=True)
_p("man_mechanic", "ช่างซ่อมรถ", ["adult", "man", "worker"], hair="messy", hat="cap", hat_col="navy", top="shirt", top_col="navy", bottom="pants", bottom_col="navy", stubble=True)
_p("man_father", "พ่อชาวบ้าน", ["adult", "man", "father", "village"], hair="short", top="shirt", top_col="grey", bottom="pants", bottom_col="black", mustache=True)
_p("man_muay_thai", "นักมวยไทย มงคล", ["adult", "man", "sport"], hair="crew", hat="mongkol", top="bare", bottom="shorts", bottom_col="red", shoes="bare", sleeve=False)
_p("man_groom", "เจ้าบ่าว", ["adult", "man", "wedding"], hair="side", top="suit", top_col="white", inner_col="white", tie_col="yellow", bottom="pants", bottom_col="white")
_p("man_tourist", "นักท่องเที่ยวชายผมบลอนด์", ["adult", "man", "foreigner"], hair="short", hair_col="blonde", top="tee", top_col="red", bottom="shorts", bottom_col="khaki", backpack="green", shoes="sandal", beard=True, beard_col="blonde")
_p("man_delivery", "ไรเดอร์ส่งอาหาร", ["adult", "man", "city"], hair="short", hat="helmet", hat_col="green", top="jacket", top_col="green", inner_col="black", bottom="pants", bottom_col="black", backpack="green")
# ---- elders (15)
_p("elder_grandma_bun", "ยายผมหงอกมวย ใส่แว่น", ["elder", "woman", "grandma"], age="elder", hair="grey_bun", hair_col="grey", glasses="round", top="blouse", top_col="plum", bottom="sarong", bottom_col="brown", shoes="sandal")
_p("elder_grandpa", "ตาผมขาว หนวด", ["elder", "man", "grandpa"], age="elder", hair="short", hair_col="white", mustache=True, beard_col="white", top="shirt", top_col="cream", bottom="pants", bottom_col="brown", shoes="sandal")
_p("elder_betel_grandma", "ยายเคี้ยวหมาก ปากแดง", ["elder", "woman", "grandma"], age="elder", hair="crew", hair_col="grey", top="blouse", top_col="white", bottom="sarong", bottom_col="indigo", lips=(150, 30, 40), shoes="bare")
_p("elder_grandpa_singlet", "ตาเสื้อกล้าม ผ้าขาวม้า", ["elder", "man", "grandpa", "village"], age="elder", hair="bald", hair_col="grey", top="singlet", top_col="white", bottom="sarong", bottom_col="green", pakoma="red", shoes="bare")
_p("elder_grandma_sarong", "ยายผ้าถุง", ["elder", "woman", "grandma", "village"], age="elder", hair="grey_bun", hair_col="white", top="blouse", top_col="sky", bottom="sarong", bottom_col="plum", shoes="sandal")
_p("elder_grandpa_glasses", "ตาใส่แว่นเสื้อเชิ้ต", ["elder", "man", "grandpa"], age="elder", hair="side", hair_col="grey", glasses="square", top="shirt", top_col="khaki", bottom="pants", bottom_col="grey")
_p("elder_monk", "หลวงพ่อ (พระชรา)", ["elder", "man", "monk", "temple"], age="elder", hair="shaved", hair_col="grey", top="robe", top_col=(190, 110, 50), bottom="none", shoes="bare", glasses="round")
_p("elder_shaman", "ตาหมอผี", ["elder", "man", "shaman", "spiritual"], age="elder", hair="long", hair_col="grey", hair_len=1.4, beard=True, beard_col="white", top="singlet", top_col="white", bottom="pants", bottom_col="white", beads=True, shoes="bare")
_p("elder_fisherman", "ตาชาวประมง", ["elder", "man", "river"], age="elder", hair="crew", hair_col="grey", hat="conical", top="singlet", top_col="cream", bottom="shorts", bottom_col="brown", shoes="bare")
_p("elder_grandma_conical", "ยายงอบ", ["elder", "woman", "farmer"], age="elder", hair="grey_bun", hair_col="grey", hat="conical", top="farmer", top_col="indigo", bottom="sarong", bottom_col="indigo", shoes="bare")
_p("elder_grandma_white", "ยายชุดขาว (นุ่งขาวห่มขาว)", ["elder", "woman", "temple", "spiritual"], age="elder", hair="crew", hair_col="white", top="sabai", top_col="white", sash_col="white", bottom="sarong", bottom_col="white", shoes="bare")
_p("elder_village_chief", "กำนันชรา", ["elder", "man", "village", "leader"], age="elder", hair="short", hair_col="grey", top="shirt", top_col="khaki", bottom="pants", bottom_col="black", build="chubby", mustache=True, beard_col="grey", badge="red")
_p("elder_grandpa_bald", "ตาหัวล้าน", ["elder", "man", "grandpa"], age="elder", hair="bald", hair_col="white", top="shirt", top_col="brick", bottom="pants", bottom_col="khaki", build="thin")
_p("elder_grandma_scarf", "ยายโพกผ้า", ["elder", "woman", "grandma"], age="elder", hair="crew", hair_col="grey", hat="cloth", hat_col="teal", top="blouse", top_col="brown", bottom="sarong", bottom_col="olive", shoes="sandal")
_p("elder_grandma_thin", "ยายผอมผมยาวสีขาว", ["elder", "woman", "mystery"], age="elder", hair="long", hair_col="white", hair_len=1.8, top="blouse", top_col="grey", bottom="sarong", bottom_col="black", build="thin", shoes="bare")

REG = CHARACTERS

for role, label, outfit in [
    ("potter","ช่างปั้น",dict(top="shirt",apron="brown")),
    ("botanist","นักพฤกษศาสตร์",dict(top="jacket",backpack="olive",hat="straw")),
    ("guide","มัคคุเทศก์",dict(top="shirt",hat="cap",badge="red")),
    ("weaver","ช่างทอผ้า",dict(top="blouse",bottom="sarong")),
    ("courier","คนส่งจดหมาย",dict(top="jacket",hat="cap",backpack="brown")),
    ("baker","คนทำขนม",dict(top="tee",apron="cream",hat="cloth")),
    ("musician","นักดนตรี",dict(top="jacket",inner_col="cream")),
    ("librarian","บรรณารักษ์",dict(top="shirt",glasses="square")),
    ("gardener","คนสวน",dict(top="farmer",hat="conical",shoes="sandal")),
    ("hiker","นักเดินป่า",dict(top="tee",hat="beanie",backpack="khaki")),
]:
    for name, thai, hair, color, build in [
        ("mai","ไหม","braid","indigo","thin"),("lek","เล็ก","crew","brick","thin"),
        ("ploy","พลอย","bob","teal","chubby"),("ton","ต้น","spiky","olive","chubby"),
        ("fon","ฝน","ponytail","plum","thin"),("kla","กล้า","messy","cream","thin"),
        ("dao","ดาว","long","sky","chubby"),("phu","ภู","side","mustard","chubby"),
        ("wan","วรรณ","grey_bun","lilac","thin"),("chai","ชัย","bald","mint","chubby"),
    ]:
        spec=dict(hair=hair,top_col=color,hat_col=color,build=build,bottom="pants",bottom_col="brown")
        age="elder" if name in ("wan","chai") else "adult"
        spec.update(outfit,age=age)
        _p(f"{role}_{name}",f"{thai} — {label}",[age,role,"ensemble"],**spec)

from .story_worlds import WORLDS

for wi,(world,(_,accent,_,_,roles,names)) in enumerate(WORLDS.items()):
    for j,(role,name) in enumerate(zip(roles.split(),names.split())):
        for n,(variant,thai) in enumerate((("junior","รุ่นใหม่"),("senior","รุ่นใหญ่"))):
            hair=("bob","side","braid","crew","ponytail","messy","long","short")[(wi+j*3+n)%8]
            top=("jacket","uniform","tee","shirt","farmer")[(wi+j)%5]
            spec=dict(age="adult" if not n else "elder",hair=hair,hair_col="grey" if n else "black",
                      top=top,top_col=mix(accent,(227,215,179),.10+j*.085),inner_col="cream",
                      bottom="pants" if j%3 else "shorts",bottom_col=("navy","brown","olive","black","grey")[j],
                      build=("thin","chubby")[(wi+j+n)%2])
            if world in ("bakery","print","museum") and j%2==0:spec["apron"]="cream" if j==0 else "brown"
            if world in ("rail","arena","rescue","weather") and j%2==0:spec.update(hat="cap",hat_col=accent)
            if world in ("orbital","reef") and j in (0,2):spec.update(hat="helmet",hat_col=accent)
            if j in (1,3):spec["glasses"]="round" if n else "square"
            if j in (0,4):spec["badge"]="red" if n else "mustard"
            _p(f"{world}_{role}_{variant}",f"{name}{thai}",[world,role,variant],**spec)

_p("chibi_blazer_host","nisio — มาสคอตพิธีกรแว่นกลม เสื้อเบลเซอร์ดำ",["mascot","host","presenter"],
   age="teen",eyes="adult",hair="wave_part",hair_col=(28,25,30),
   glasses="wire",top="jacket",top_col=(42,41,48),inner_col=(245,244,250),long_sleeves=True,
   bottom="pants",bottom_col=(46,45,53),shoes="blue_sole",lapel_pin=(37,144,251),presenter=True)

from .hero_pack import TEAMS, core_art
from . import guardian_costume

for team,(title,col,i,j) in TEAMS.items():
    for rank,(role,label,hair,top,gear) in enumerate((
        ("warden","ผู้พิทักษ์","braid","coat",dict(belt=True)),
        ("runner","นักวิ่งผลัดพลัง","spiky","tank",dict(hat="headband")),
        ("seer","ผู้มองอนาคต","long","sabai",dict(earrings=True)),
        ("pilot","นักร่อนเวหา","crew","jacket",dict(hat="helmet")),
        ("mender","ผู้ประสานรอยร้าว","bob","cardigan",dict(glasses="round")),
        ("scout","ผู้เปิดทาง","ponytail","hoodie",dict(backpack="olive")),
        ("keeper","ผู้รักษาประตู","topknot","robe",dict(beads=True)),
        ("diver","นักสำรวจใต้น้ำ","short","uniform",dict(glasses="square")),
        ("caller","ผู้ส่งเสียง","curly","tee",dict(scarf="cream")),
        ("weaver","ผู้ถักสนามพลัง","bun","blouse",dict(hat="flower")),
    )):
        _p(f"{team}_{role}",f"{label}แห่ง{title}",["superhero",team,role],
           power_core=team,station=role,
           hair=hair,top=top,top_col=mix(col,(44,47,63),.28+rank*.032),
           hat_col=col,inner_col="cream",sash_col=col,
           build=("normal","thin","big","chubby")[(rank+i)%4],age="elder" if role=="keeper" else "adult",
           bottom="longskirt" if role in ("seer","weaver") else "pants",bottom_col=shade(col,.53),**gear)
_p("lantern_stitch","ผู้เย็บแสงโคม",["superhero","host"],power_core="ember_loom",
   station="stitch",hair="wave_part",top="sabai",top_col="indigo",sash_col="saffron",bottom="sarong",
   bottom_col="plum",hat="headlamp",glasses="wire",age="teen")

ensemble_costume.install(_p,CHARACTERS)
from .cast_thai import install as _install_cast_thai, random_cast
_install_cast_thai(_p)
from . import exp_characters
exp_characters.install(_p)
from . import exp_ghosts
exp_ghosts.install(_p)


