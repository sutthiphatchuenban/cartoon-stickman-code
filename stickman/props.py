# -*- coding: utf-8 -*-
"""100 individual props and 100 staged pairs. REG.draw(ctx, id, x, y_ground, h, t=t, k=k, flip=False, **options)

Unit space: (0,0) = bottom-centre, top of prop at y=-1. Many props accept options:
  lit=True   (lamps/candles/TV glow) ; open_=0..1 (doors/boxes/books) ; col=(r,g,b) recolour
Characters can hold props: characters.draw(..., held=[("r", "oil_lamp", 0.9, 0.0)])
"""
import math, random
from .core import *
from .built_scenery import box, roof, posts

from .studio_art import StudioPen

REG = Registry()

def prop(id, th, tags, aspect=1.0):
    def deco(fn):
        detailed = len(REG) >= 499
        def wrap(c, x, y, h, t=0.0, k=(1, 1, 1), flip=False, **kw):
            asset_frame(c, x, y, h, flip)
            fn(c, StudioPen(c, k, ol=.011) if detailed else ObjectPen(c, k, ol=.009), t, k, **kw)
            c.restore()
        REG.add(id, th, tags, wrap, aspect=aspect)
        return fn
    return deco

WOOD = (130, 88, 56); WOOD_D = (92, 62, 40); WOOD_L = (170, 124, 82)
METAL = (150, 154, 160); CLAY = (170, 96, 60); BAMBOO = (180, 160, 100); PAPER = (236, 228, 206)

def _blossom(P,x,y,r,col):
    for j in range(5):
        a=j*TAU/5
        P.ell(x+r*.57*math.cos(a),y+r*.57*math.sin(a),r*.49,r*.46,col,False)
    P.circ(x,y,r*.27,(224,175,78),False)

def wood_grain(c, P, x, y, w, h, n=4, col=WOOD_D, vertical=False):
    r = random.Random(int(x * 1000 + y * 100))
    c.save(); c.rectangle(x,y,w,h); c.clip()
    along,across=(h,w) if vertical else (w,h)
    knot=.32+.36*r.random()
    def grain_point(u,v):
        return (x+w*v,y+h*u) if vertical else (x+w*u,y+h*v)
    for i in range(n):
        v=(i+.5)/n
        bow=.12*math.exp(-8*abs(v-.5))*(1 if v>.5 else -1)
        pts=[grain_point(u,v+bow*math.exp(-50*(u-knot)**2)) for u in (0,knot*.5,knot,(knot+1)*.5,1)]
        P.line(pts,col,min(.006,across*.035),.62,True)
    cx,cy=grain_point(knot,.5)
    for rad in (1,.55):
        rx,ry=along*.072*rad,across*.095*rad
        ellipse_path(c,cx,cy,ry if vertical else rx,rx if vertical else ry)
        src(c,P.col(col),.7); c.set_line_width(.004); c.stroke()
    c.restore()

# ================================================================ light sources (12)
@prop("oil_lamp", "ตะเกียงน้ำมัน (ตะเกียงเจ้าพายุ)", ["light", "night", "village"], .6)
def _(c, P, t, k, lit_=True, **_):
    brass=(169,122,65); rim=(237,204,143)
    P.line([(-.17,-.79),(-.20,-.96),(0,-1.06),(.20,-.96),(.17,-.79)],brass,.019,smooth_=True)
    P.rect(-.16, -.16, .32, .14, (110, 60, 40), shade=.5, r=.03)
    P.rect(-.2, -.04, .4, .04, (80, 44, 30))
    if lit_:
        glow(c, 0, -.48, .9, (255, 190, 100), .45)
    P.curve([(-.14, -.16), (-.2, -.45), (-.12, -.78), (.12, -.78), (.2, -.45), (.14, -.16)], (240, 230, 200), True, a=.45)
    if lit_:
        P.flame(0, -.35, .09, t)
    P.ell(0,-.22,.115,.032,brass,shade=1)
    P.rect(-.032,-.35,.064,.12,(107,77,51),r=.012)
    for side in (-1,1):
        P.line([(side*.13,-.25),(side*.174,-.43),(side*.135,-.66)],(255,249,222),.012,.78,True)
    P.rect(-.13, -.86, .26, .08, (110, 60, 40), r=.02)
    for x in (-.15, .15):
        pts=[(x*.68,-.12),(x*1.53,-.20),(x*1.58,-.64),(x*1.28,-.80),(x*.77,-.83)]
        P.line(pts,(73,63,58),.050,smooth_=True)
        P.line([(xx-.007,yy) for xx,yy in pts],rim,.012,.86,True)
    P.ell(0,-.855,.15,.032,brass,shade=1)
    for i in range(-3,4):
        P.rect(i*.031-.008,-.851,.016,.033,(47,42,40),False,r=.005)
    P.ell(0,-.16,.164,.025,brass,shade=1)

@prop("candle", "เทียน", ["light", "night", "spiritual"], .4)
def _(c, P, t, k, lit_=True, **_):
    P.ell(0, -.02, .18, .04, (180, 160, 120))
    P.rect(-.08, -.68, .16, .66, (240, 236, 222), shade=.5)
    P.curve([(-.08, -.68), (-.02, -.6), (.02, -.68)], (220, 214, 196), False)
    P.ell(0,-.679,.08,.019,(235,222,191),False)
    for x,h in [(-.058,.16),(.041,.078)]:
        P.taper([(x,-.682),(x+.004,-.63),(x-.001,-.682+h)],.019,.009,(255,242,208))
    P.line([(0, -.68), (0, -.74)], INK, .01)
    if lit_:
        P.flame(0, -.73, .08, t, a=1)

@prop("candle_group", "เทียนหลายเล่ม", ["light", "spiritual", "ritual"], 1.2)
def _(c, P, t, k, lit_=True, **_):
    for i, (x, h_) in enumerate(((-.4, .5), (-.15, .75), (.12, .6), (.38, .42))):
        P.rect(x - .06, -h_, .12, h_, (240, 236, 222), shade=.5)
        P.ell(x,-h_,.06,.013,(234,214,169),False)
        P.line([(x,-h_), (x,-h_-.045)],INK,.008)
        P.taper([(x-.036,-h_+.003),(x-.032,-h_+.044),(x-.029,-h_+.091)],.016,.008,(255,241,204))
        if lit_:
            P.flame(x, -h_ - .04, .06, t + i)

@prop("flashlight", "ไฟฉาย", ["light", "modern", "night"], 1.6)
def _(c, P, t, k, lit_=False, **_):
    P.rect(-.45, -.62, .6, .22, (50, 52, 60), shade=.6, r=.05)
    P.poly([(.15, -.66), (.35, -.72), (.35, -.3), (.15, -.36)], (70, 72, 80))
    P.rect(-.1, -.58, .1, .06, (200, 60, 60), False)
    if lit_:
        c.save(); c.set_operator(cairo.OPERATOR_ADD)
        g = cairo.LinearGradient(.35, 0, 2.5, 0); g.add_color_stop_rgba(0, 1, .95, .8, .5); g.add_color_stop_rgba(1, 1, .95, .8, 0)
        c.move_to(.35, -.7); c.line_to(2.5, -1.4); c.line_to(2.5, .4); c.line_to(.35, -.32); c.close_path(); c.set_source(g); c.fill()
        c.restore()

@prop("lantern_paper", "โคมกระดาษ", ["light", "festival", "chinese"], .7)
def _(c, P, t, k, col=(200, 50, 40), lit_=True, **_):
    sw = math.sin(t * 1.3) * .04
    c.save(); c.translate(0, -1.0); c.rotate(sw); c.translate(0, 1.0)
    P.line([(0, -1.0), (0, -.88)], INK, .012)
    if lit_:
        glow(c, 0, -.5, .8, (255, 160, 90), .4)
    P.ell(0, -.5, .32, .38, col, shade=.5)
    for x in (-.2, 0, .2):
        P.line([(x * .9, -.84), (x * 1.2, -.5), (x * .9, -.16)], shade(col, .7), .008, smooth_=True)
    P.rect(-.14, -.9, .28, .06, (200, 160, 60)); P.rect(-.14, -.15, .28, .06, (200, 160, 60))
    for i in range(5):
        P.line([(-.08 + i * .04, -.09), (-.08 + i * .04, -.0)], (200, 160, 60), .008)
    c.restore()

@prop("torch_fire", "คบไฟ", ["light", "fire", "night"], .35)
def _(c, P, t, k, **_):
    P.line([(0, 0), (0, -.72)], WOOD, .07)
    P.rect(-.06, -.82, .12, .12, (90, 60, 40))
    P.flame(0, -.84, .14, t)

@prop("bulb_hanging", "หลอดไฟห้อย", ["light", "house"], .4)
def _(c, P, t, k, lit_=True, flicker=False, **_):
    on = lit_ and (not flicker or math.sin(t * 23) * math.sin(t * 7) > -.6)
    sw = math.sin(t * .9) * .03
    P.line([(0, -1.0), (sw, -.4)], INK, .012)
    P.rect(sw - .05, -.42, .1, .08, (60, 60, 64))
    if on:
        glow(c, sw, -.25, .9, (255, 220, 150), .5)
    P.circ(sw, -.25, .11, (255, 240, 190) if on else (200, 200, 190), True)

@prop("fluorescent", "หลอดนีออน", ["light", "modern", "school", "hospital"], 3.0)
def _(c, P, t, k, lit_=True, flicker=False, **_):
    on = lit_ and (not flicker or math.sin(t * 31) * math.sin(t * 5.7) > -.4)
    P.rect(-.5, -1.0, 1.0, .1, (220, 220, 216))
    if on:
        glow(c, 0, -.9, .8, (220, 240, 255), .3)
    P.rect(-.46, -.92, .92, .06, (240, 250, 255) if on else (180, 186, 190), False)
    for x in (-.473,.44):
        P.rect(x,-.944,.034,.09,(162,167,165),False,r=.007)
    P.line([(-.425,-.896),(.423,-.896)],(251,251,241) if on else METAL,.009)

@prop("incense", "ธูปปักกระถาง", ["spiritual", "temple", "ritual"], .6)
def _(c, P, t, k, **_):
    P.curve([(-.3, -.3), (-.28, -.02), (.28, -.02), (.3, -.3)], (180, 150, 80), shade=.5)
    P.ell(0, -.3, .3, .06, (200, 170, 100))
    for i, x in enumerate((-.08, 0, .08)):
        P.line([(x, -.32), (x * 1.6, -.9)], (190, 60, 50), .012)
        fill_ellipse(c, x * 1.6, -.9, .012, .012, (255, 140, 60))
        for j in range(5):
            u = ((t * .25 + j / 5 + i * .3) % 1)
            fill_ellipse(c, x * 1.6 + math.sin(u * 8 + i) * .05, -.92 - u * .4, .02 + u * .05, .02 + u * .05, (210, 210, 210), .3 * (1 - u))

@prop("tv_old", "ทีวีจอตู้ (ทีวีซ่า)", ["house", "retro", "horror"], 1.2)
def _(c, P, t, k, on=True, static=True, **_):
    P.rect(-.48, -.82, .96, .7, (120, 90, 60), shade=.6, r=.06)
    r = random.Random(int(t * 30))
    P.rect(-.38, -.74, .62, .54, (40, 44, 48), r=.05)
    if on:
        glow(c, -.07, -.47, .6, (180, 200, 220), .3)
        if static:
            for i in range(140):
                x = r.uniform(-.36, .22); y = r.uniform(-.72, -.22)
                c.rectangle(x, y, .02, .01); src(c, (r.randint(120, 255),) * 3, .9); c.fill()
    for y in (-.66, -.54):
        P.circ(.36, y, .04, (60, 50, 40))
        P.line([(.36,y),(.379,y-.019)],(210,184,132),.009)
    for j in range(9):
        P.rect(.285,-.438+j*.021,.146,.008,(55,48,42),False,r=.003)
    P.curve([(-.347,-.68),(-.20,-.704),(.137,-.699),(-.18,-.645),(-.33,-.61)],
            (193,207,202),False,a=.20)
    P.line([(-.3, -.82), (-.5, -1.0)], INK, .01); P.line([(-.2, -.82), (0, -1.0)], INK, .01)
    for x in (-.4, .4):
        P.line([(x, -.12), (x * 1.05, 0)], INK, .03)

@prop("phone", "โทรศัพท์มือถือ", ["modern"], .5)
def _(c, P, t, k, on=True, **_):
    P.rect(-.24, -1.0, .48, .98, (30, 30, 34), r=.06)
    P.rect(-.2, -.92, .4, .8, (120, 170, 220) if on else (40, 44, 50), False, r=.03)
    if on:
        glow(c, 0, -.5, .5, (150, 200, 255), .3)
        P.rect(-.166,-.81,.33,.095,(212,226,229),False,r=.017)
        for i,col in enumerate(((78,133,106),(212,161,85),(78,110,149))):
            P.rect(-.157+i*.121,-.233,.065,.067,col,False,r=.014)
    P.line([(-.039,-.955),(.039,-.955)],METAL,.008)
    P.line([(-.042,-.077),(.042,-.077)],METAL,.008)

@prop("fire_pit", "กองไฟ", ["fire", "night", "camp"], 1.5)
def _(c, P, t, k, **_):
    glow(c, 0, -.4, 1.2, (255, 160, 70), .4)
    for a in (-.5, .5, -.2, .25):
        P.line([(-.5 * math.cos(a), -.03), (.5 * math.cos(a), -.12 - abs(a) * .1)], WOOD_D, .07)
    for i in range(9):
        x=-.399+i*.097; yy=-.049-.09*(i%3)/3
        P.poly([(x,yy),(x+.027,yy-.02),(x+.063,yy-.016),(x+.047,yy+.009)],
               (190,82,44) if i%2 else (91,71,57),False)
    for i, (x, s) in enumerate(((-.12, .16), (.1, .14), (0, .22))):
        P.flame(x, -.08, s, t + i)
    for i in range(6):
        u = ((t * .6 + i / 6) % 1)
        fill_ellipse(c, math.sin(u * 9 + i) * .2, -.3 - u * .8, .012, .012, (255, 200, 100), 1 - u)

# ================================================================ furniture (18)
@prop("bed_wood", "เตียงไม้", ["furniture", "house", "bedroom"], 2.0)
def _(c, P, t, k, col=(70, 90, 120), **_):
    box(P,-.90,.04,.40,1.71,.24,.044,(235,223,201))
    box(P,-.95,.03,.36,.096,.25,.381,WOOD)
    for x in (-.95, .9):
        P.rect(x, -.55, .06, .55, WOOD)
    P.rect(-.95, -.3, 1.9, .1, WOOD, shade=.4)
    P.rect(-.92, -.42, 1.84, .14, (230, 226, 214), r=.03)
    P.ell(-.7, -.46, .18, .07, (240, 238, 232))
    P.rect(-.45, -.46, 1.35, .14, col, r=.04, shade=.4)
    P.rect(-.98, -.8, .1, .8, WOOD_L, shade=.4)
    for x in (-.925,.925):
        P.ell(x,-.798 if x<0 else -.55,.055,.027,WOOD_L,False)
    for j in range(6):
        x=-.41+j*.211
        P.line([(x,-.443),(x+.022,-.397),(x+.016,-.339)],mix(col,PAPER,.35),.007,.77,True)
    wood_grain(c,P,-.83,-.287,1.58,.069,3)

@prop("mat_mattress", "ที่นอนปิกนิก/ฟูกบนพื้น", ["furniture", "house", "thai"], 2.6)
def _(c, P, t, k, col=(150, 130, 92), **_):
    P.rect(-1.0, -.32, 2.0, .3, col, shade=.4, r=.05)
    for i in range(1, 8):
        P.line([(-1.0 + i * .25, -.32), (-1.0 + i * .25, -.02)], shade(col, .8), .008)
    P.ell(-.75, -.36, .2, .08, (236, 232, 224))

@prop("mosquito_net", "มุ้ง", ["house", "bedroom", "thai"], 1.6)
def _(c, P, t, k, **_):
    sw = math.sin(t * .6) * .02
    P.poly([(-.8, -1.0), (.8, -1.0), (.85 + sw, 0), (-.85 + sw, 0)], (220, 228, 240), False, a=.18)
    for i in range(17):
        x = -.8 + i * .1
        P.line([(x, -1.0), (x * 1.06 + sw, 0)], (230, 236, 245), .004, .3)
    for j in range(10):
        y = -1.0 + j * .1
        P.line([(-.8 - j * .005, y), (.8 + j * .005, y)], (230, 236, 245), .004, .25)
    for x in (-.8, -.54, .54, .8):
        foot = x * 1.06 + sw
        P.poly([(x,-1), (foot+.045,-.012), (foot-.034,0)], (201,217,231), False, a=.25)
    P.line([(-.8,-1), (0,-.982), (.8,-1)], (223,230,238), .014, smooth_=True)
    P.line([(-.85+sw,0), (-.46+sw,-.021), (sw,0), (.46+sw,-.018), (.85+sw,0)],
           (209,222,232), .012, .78, smooth_=True)

@prop("table_wood", "โต๊ะไม้", ["furniture", "house"], 1.6)
def _(c, P, t, k, **_):
    posts(P,[(x,d) for x in (-.68,.53) for d in (0,.23)],0,.51,.064,WOOD_D)
    box(P,-.67,0,.414,1.28,.25,.103,WOOD)
    box(P,-.749,-.018,.52,1.42,.31,.053,WOOD_L)
    wood_grain(c,P,-.62,-.504,1.14,.071,3)
    for x in (-.61,.51):
        P.circ(x,-.478,.011,(198,162,101),False)

@prop("table_low", "โต๊ะญี่ปุ่น/โตก", ["furniture", "thai", "food"], 2.2)
def _(c, P, t, k, **_):
    P.poly([(-.3, -.28), (.3, -.28), (.2, 0), (-.2, 0)], WOOD_D)
    P.ell(0, -.3, .9, .1, (150, 70, 40), shade=.4)

@prop("chair_wood", "เก้าอี้ไม้", ["furniture", "house"], .7)
def _(c, P, t, k, **_):
    for x in (-.25, .2):
        P.line([(x, -.48), (x, 0)], WOOD_D, .05)
    P.rect(-.3, -.52, .6, .07, WOOD, shade=.4)
    P.line([(.26, -.52), (.3, -1.0)], WOOD_D, .05); P.line([(-.22, -.52), (-.2, -1.0)], WOOD_D, .05)
    for y in (-.95, -.8):
        P.line([(-.2, y), (.3, y)], WOOD, .04)

@prop("stool_plastic", "เก้าอี้พลาสติก", ["furniture", "street", "thai"], .8)
def _(c, P, t, k, col=(200, 60, 60), **_):
    for x,y in ((-.22,-.09),(.29,-.09),(-.32,0),(.19,0)):
        d=.042 if x<0 else -.042
        P.poly([(x+d,-.53),(x+d+.088,-.53),(x+.077,y),(x,y)],shade(col,.82 if y else .99))
    box(P,-.30,0,.44,.59,.23,.094,col)
    box(P,-.32,-.016,.53,.63,.26,.035,mix(col,PAPER,.22))
    for i in range(3):
        x=-.17+.12*i
        P.line([(x,-.577),(x+.053,-.604)],shade(col,.64),.019)

@prop("bench_bamboo", "แคร่ไม้ไผ่", ["furniture", "village", "thai"], 2.4)
def _(c, P, t, k, **_):
    posts(P,[(x,d) for x in (-.88,.72) for d in (0,.24)],0,.37,.062,WOOD)
    box(P,-.94,0,.33,1.77,.28,.067,WOOD_D)
    for j in range(26):
        x=-.94+j*.069
        P.line([(x,-.405),(x+.137,-.468)],shade(BAMBOO,.86+.15*math.sin(j*2)),.062)
        P.ell(x,-.405,.028,.021,BAMBOO,False)
        P.ell(x,-.405,.014,.009,(112,90,53),False)
    for x in (-.85,.75):
        for j in range(3):
            P.line([(x-.022,-.39+j*.014),(x+.05,-.352+j*.014)],(190,160,105),.009)

@prop("cabinet", "ตู้ไม้", ["furniture", "house"], .7)
def _(c, P, t, k, open_=0.0, **_):
    P.rect(-.35, -1.0, .7, 1.0, WOOD, shade=.5)
    P.rect(-.3, -.95, .29, .88, WOOD_L); wood_grain(c, P, -.3, -.95, .29, .88, 3, vertical=True)
    if open_ > 0:
        P.rect(.01, -.95, .29, .88, (20, 16, 14))
        P.poly([(.3, -.95), (.3 + .25 * open_, -.98), (.3 + .25 * open_, -.04), (.3, -.07)], WOOD_L)
    else:
        P.rect(.01, -.95, .29, .88, WOOD_L); wood_grain(c, P, .01, -.95, .29, .88, 3, vertical=True)
    P.circ(-.05, -.5, .02, (200, 170, 80)); P.circ(.05, -.5, .02, (200, 170, 80))

@prop("wardrobe_mirror", "ตู้เสื้อผ้ากระจก", ["furniture", "bedroom", "horror"], .7)
def _(c, P, t, k, ghost=0.0, **_):
    box(P,-.38,0,0,.68,.13,.98,WOOD)
    P.rect(-.34,-.93,.23,.80,WOOD_L);wood_grain(c,P,-.33,-.91,.21,.75,4,vertical=True)
    P.rect(-.09,-.93,.35,.80,WOOD_D)
    P.rect(-.067,-.90,.30,.74,(150,170,180),False)
    P.line([(-.042,-.85),(.16,-.64)],(230,240,245),.012,.66)
    for x in (-.14,-.067): P.line([(x,-.49),(x,-.43)],(205,170,108),.014)
    if ghost > 0:
        P.ell(.05, -.6, .1, .12, (230, 236, 230), False, a=ghost)
        P.ell(.05, -.4, .14, .2, (230, 236, 230), False, a=ghost * .8)

@prop("mirror_round", "กระจกบานกลม", ["furniture", "horror"], .7)
def _(c, P, t, k, ghost=0.0, **_):
    P.rect(-.04, -.4, .08, .4, WOOD_D)
    P.ell(0,-.021,.155,.026,WOOD)
    P.ell(0, -.68, .3, .32, WOOD, shade=.4)
    P.ell(0, -.68, .25, .27, (150, 170, 180), False)
    P.line([(-.12, -.82), (.02, -.68)], (230, 240, 245), .02, .6)
    if ghost > 0:
        P.ell(.04, -.66, .1, .12, (230, 236, 230), False, a=ghost)
        for s_ in (-1, 1):
            P.circ(.04 + s_ * .035, -.68, .015, INK, False, a=ghost)

@prop("altar_buddha", "หิ้งพระ", ["spiritual", "house", "thai"], 1.2)
def _(c, P, t, k, **_):
    P.rect(-.55, -.45, 1.1, .08, (150, 50, 40), shade=.4)
    for x in (-.5, .45):
        P.line([(x, -.37), (x + .02, -.2)], (150, 50, 40), .04)
    P.ell(0, -.55, .1, .12, (220, 180, 70)); P.circ(0, -.73, .07, (220, 180, 70))
    P.ell(0, -.5, .18, .06, (220, 180, 70))
    for x in (-.35, .35):
        P.rect(x - .03, -.62, .06, .17, (240, 236, 222)); P.flame(x, -.64, .035, t + x)
    P.rect(-.18, -.48, .08, .03, (200, 60, 60), False)

@prop("spirit_house", "ศาลพระภูมิ", ["spiritual", "thai", "outdoor"], .7)
def _(c, P, t, k, **_):
    cream=(215,195,153); gold=(217,167,71)
    box(P,-.117,0,0,.206,.082,.046,cream)
    box(P,-.055,.018,.044,.091,.06,.477,cream)
    for j in range(3):
        box(P,-.107-j*.052,-.016,.506+j*.021,.191+j*.11,.11,.023,cream)
    box(P,-.297,-.02,.562,.543,.142,.043,gold)
    box(P,-.207,.014,.605,.352,.091,.21,(169,89,52))
    P.rect(-.08,-.772,.119,.168,(79,55,42),False)
    posts(P,[(-.192,-.026),(.108,-.026)],.604,.22,.024,gold)
    roof(P,-.304,.541,-.045,.19,.829,.128,(153,56,41))
    for s in (-1,1):
        P.taper([(s*.217,-.850),(s*.275,-.853),(s*.303,-.900)],.015,.002,gold)
    P.poly([(-.14,-.841),(-.026,-1.008),(.082,-.841)],gold,False)
    P.poly([(-.106,-.855),(-.026,-.967),(.052,-.855)],(145,67,44),False)
    for x in (-.25, .25):
        P.poly([(x-.026,-.641),(x+.026,-.641),(x+.019,-.606),(x-.019,-.606)],gold,False)
        for dx in (-.016,0,.016):
            P.curve([(x,-.64),(x+dx-.012,-.668),(x+dx*1.6,-.689),(x+dx+.011,-.662)],
                    (208,110,120),False)
    P.flame(-.15, -.65, .03, t)

@prop("coffin", "โลงศพ", ["funeral", "horror"], 2.4)
def _(c, P, t, k, open_=0.0, **_):
    P.rect(-.95, -.35, 1.9, .35, (240, 236, 226), shade=.5)
    for x in (-.95, .9):
        P.rect(x, -.4, .05, .05, (200, 170, 80), False)
    lid = open_ * .25
    c.save(); c.translate(.95, -.35); c.rotate(-lid); c.translate(-.95, .35)
    P.poly([(-.98, -.35), (-.9, -.48), (.9, -.48), (.98, -.35)], (250, 246, 236), shade=.4)
    for i in range(6):
        P.circ(-.7 + i * .28, -.42, .025, (200, 170, 80))
    c.restore()

@prop("coffin_flowers", "โลงพร้อมพวงหรีด", ["funeral"], 2.4)
def _(c, P, t, k, **_):
    for x in (-.23,.23): P.line([(x,-.36),(0,-.86)],WOOD,.019)
    P.ell(0,-.74,.21,.22,(72,98,66))
    P.ell(0,-.74,.145,.16,(149,158,112),False)
    REG["coffin"].draw(c,0,0,1,t=t,k=k)
    for j in range(22):
        a=j*TAU/22; _blossom(P,.18*math.cos(a),-.74+.19*math.sin(a),.033,(233,203+j%3*15,192))
    for j in range(23):
        x=-.85+j*.077
        P.ell(x,-.49-.021*math.sin(j),.058,.025,(89,120,77),False)
        _blossom(P,x,-.51-.025*math.sin(j),.039,(242,207+j%3*12,177+j%3*17))

@prop("water_jar", "โอ่งน้ำ", ["house", "village", "thai"], .9)
def _(c, P, t, k, **_):
    P.curve([(-.2, -.02), (-.42, -.3), (-.4, -.65), (-.28, -.82), (.28, -.82), (.4, -.65), (.42, -.3), (.2, -.02)], CLAY, shade=.6)
    P.ell(0, -.83, .28, .06, shade(CLAY, .8))
    P.ell(0, -.83, .22, .04, (40, 60, 70), False)
    for y,w in [(-.692,.36),(-.648,.39),(-.457,.42),(-.423,.42),(-.114,.282)]:
        P.line([(-w,y),(0,y+.042),(w,y)],shade(CLAY,.70),.013,smooth_=True)
    for i in range(11):
        a=(i+.5)*math.pi/11; x=.381*math.cos(a);y=-.587+.032*math.sin(a)
        w=.029*math.sin(a)+.004
        P.curve([(x-w,y),(x,y-.041),(x+w,y),(x,y+.04)],(213,161,95),False)
    P.taper([(-.24,-.739),(-.315,-.664),(-.349,-.576)],.021,.005,(228,175,121),.78)

@prop("rice_pot", "หม้อข้าว (เตาถ่าน)", ["kitchen", "village"], .9)
def _(c, P, t, k, fire=True, steam=True, **_):
    P.poly([(-.35, -.42), (.35, -.42), (.3, 0), (-.3, 0)], (130, 84, 56), shade=.5)
    P.rect(-.12, -.3, .24, .18, (30, 18, 12))
    if fire:
        glow(c, 0, -.2, .3, (255, 160, 60), .5)
        P.flame(0, -.15, .05, t); P.flame(.06, -.15, .04, t + 1)
    P.ell(0, -.45, .4, .06, (60, 58, 56))
    P.curve([(-.38, -.45), (-.36, -.72), (.36, -.72), (.38, -.45)], (70, 68, 64), shade=.5)
    P.ell(0, -.74, .32, .05, (90, 88, 84))
    if steam:
        for j in range(5):
            u = (t * .25 + j / 5) % 1
            fill_ellipse(c, math.sin(u * 7 + j) * .1, -.8 - u * .5, .05 + u * .08, .04 + u * .06, (245, 240, 230), .3 * (1 - u))

@prop("kitchen_stove_gas", "เตาแก๊ส", ["kitchen", "modern"], 1.2)
def _(c, P, t, k, on=False, **_):
    P.rect(-.5, -.3, 1.0, .3, (180, 180, 186), shade=.5)
    for x in (-.25, .25):
        P.ell(x, -.32, .16, .04, (40, 40, 44))
        if on:
            for a in range(8):
                ang = a / 8 * TAU
                fill_ellipse(c, x + math.cos(ang) * .1, -.34, .02, .03, (90, 140, 255), .8)
    P.circ(-.3, -.15, .04, (40, 40, 44)); P.circ(.3, -.15, .04, (40, 40, 44))

# ================================================================ doors / windows / building parts (12)
@prop("door_wood", "ประตูไม้", ["door", "house"], .5)
def _(c, P, t, k, open_=0.0, col=WOOD, **_):
    P.rect(-.5, -1.0, 1.0, 1.0, (24, 18, 16))
    w = 1.0 * (1 - open_ * .85)
    P.rect(-.5, -1.0, w, 1.0, col, shade=.5)
    if w > .2:
        for i in range(3):
            P.rect(-.42, -.92 + i * .3, w - .16, .25, shade(col, .9))
        P.circ(-.5 + w - .1, -.5, .03, (200, 170, 80))
    P.rect(-.55, -1.03, 1.1, .05, WOOD_D)

@prop("door_slat_thai", "ประตูไม้ระแนง (บ้านไทย)", ["door", "house", "thai"], .5)
def _(c, P, t, k, open_=0.0, **_):
    P.rect(-.5, -1.0, 1.0, 1.0, (24, 18, 16))
    for side in (-1, 1):
        w = .5 * (1 - open_ * .85)
        x0 = -.5 if side < 0 else .5 - w
        P.rect(x0, -1.0, w, 1.0, WOOD, shade=.5)
        for i in range(5):
            P.line([(x0 + .03, -.92 + i * .2), (x0 + w - .03, -.92 + i * .2)], WOOD_D, .02)
        P.circ(x0+w*(.89 if side<0 else .11),-.5,.021,(190,170,120))

@prop("window_wood", "หน้าต่างไม้", ["window", "house"], 1.96)
def _(c, P, t, k, open_=1.0, night=False, **_):
    P.rect(-.5, -1.0, 1.0, 1.0, (30, 40, 60) if night else (170, 200, 220))
    if night:
        P.circ(.2, -.75, .06, (230, 230, 210), False)
    P.line([(0, -1.0), (0, 0)], WOOD_D, .05); P.line([(-.5, -.5), (.5, -.5)], WOOD_D, .05)
    for side in (-1, 1):
        x = side * .5
        w=(.96*open_-.50)*side
        tilt=.045*math.sin(math.pi*.6*open_)
        P.poly([(x,-1),(x+w,-1-tilt),(x+w,tilt),(x,0)],WOOD,shade=.4)
        for j in range(1,6):
            y=-j/6;P.line([(x+w*.08,y),(x+w*.91,y+tilt*(1+2*y))],WOOD_D,.009)
    P.rect(-.55, -1.05, 1.1, 1.1, None, WOOD_D)

@prop("window_bars", "หน้าต่างลูกกรง", ["window", "house", "horror"], 1.0)
def _(c, P, t, k, night=True, face=0.0, **_):
    P.rect(-.5, -1.0, 1.0, 1.0, (20, 26, 40) if night else (170, 200, 220))
    if face > 0:
        P.ell(.05, -.5, .2, .24, (220, 230, 220), False, a=face)
        for s_ in (-1, 1):
            P.ell(.05 + s_ * .07, -.55, .03, .04, INK, False, a=face)
    for i in range(1, 8):
        P.line([(-.5 + i * .125, -1.0), (-.5 + i * .125, 0)], (60, 60, 64), .025)
    P.rect(-.52, -1.02, 1.04, 1.04, None, (50, 50, 54))

@prop("curtain", "ผ้าม่าน", ["house", "window"], .8)
def _(c, P, t, k, col=(150, 60, 60), sway=1.0, **_):
    P.line([(-.5, -1.0), (.5, -1.0)], WOOD_D, .03)
    for side in (-1, 1):
        pts = [(side * .5, -1.0), (side * .1, -1.0)]
        for i in range(6):
            u = i / 5
            pts.append((side * (.1 + .15 * u) + math.sin(t * 1.4 + u * 3) * .03 * sway * u, -1.0 + u))
        pts.append((side * .5, 0))
        P.curve(pts, col, shade=.5, tension=.6)
        for i in range(3):
            P.line([(side * (.2 + i * .1), -.98), (side * (.22 + i * .12), -.05)], shade(col, .75), .01, .7)

@prop("stairs_wood", "บันไดไม้", ["house", "thai"], .8)
def _(c, P, t, k, **_):
    for side in (-.3, .3):
        P.line([(side - .1, 0), (side + .15, -1.0)], WOOD_D, .05)
    for i in range(8):
        u = (i + .5) / 8
        box(P,-.40+.25*u,-.012,u-.02,.62,.122,.033,WOOD)

@prop("fence_bamboo", "รั้วไม้ไผ่", ["fence", "village"], 2.5)
def _(c, P, t, k, **_):
    for i in range(16):
        x = -1.0 + i * .133
        P.line([(x, 0), (x + .005, -1.0)], BAMBOO, .045)
        P.line([(x + .015, -.05), (x + .02, -.95)], mix(BAMBOO, (255, 255, 255), .2), .008, .7)
        for j in range(3):
            y=-.14-j*.30-(i%3)*.035
            P.line([(x-.019,y),(x,y+.004),(x+.024,y)],WOOD,.009)
    for y in (-.75, -.3):
        P.line([(-1.0, y), (1.0, y - .02)], (140, 120, 70), .04)

@prop("gate_iron", "ประตูรั้วเหล็ก", ["fence", "house", "city"], 2.14)
def _(c, P, t, k, open_=0.0, **_):
    for side in (-1, 1):
        P.rect(side * 1.0 - .05, -1.0, .1, 1.0, (190, 186, 176))
    w = .95 * (1 - open_ * .7)
    for side in (-1, 1):
        for i in range(7):
            x = side * (.95 - i * w / 7)
            P.line([(x, -.02), (x, -.85)], (60, 62, 66), .02)
            P.poly([(x - .03, -.85), (x, -.93), (x + .03, -.85)], (60, 62, 66), False)
        P.line([(side * .95, -.75), (side * (.95 - w), -.75)], (60, 62, 66), .025)
        P.line([(side * .95, -.15), (side * (.95 - w), -.15)], (60, 62, 66), .025)

@prop("wall_clock", "นาฬิกาแขวน", ["house", "time", "school"], 1.0)
def _(c, P, t, k, time_=None, **_):
    P.circ(0, -.5, .45, WOOD, shade=.4); P.circ(0, -.5, .38, (240, 236, 222))
    for i in range(12):
        a = i / 12 * TAU
        P.line([(math.cos(a) * .32, -.5 + math.sin(a) * .32), (math.cos(a) * .36, -.5 + math.sin(a) * .36)], INK, .015)
    m = (time_ if time_ is not None else t * 6) / 60 * TAU
    P.line([(0, -.5), (math.sin(m / 12 + 1.0) * .18, -.5 - math.cos(m / 12 + 1.0) * .18)], INK, .03)
    P.line([(0, -.5), (math.sin(m) * .3, -.5 - math.cos(m) * .3)], INK, .02)

@prop("calendar", "ปฏิทินแขวน", ["house", "time"], .7)
def _(c, P, t, k, **_):
    P.rect(-.3, -1.0, .6, .9, PAPER, shade=.3)
    P.rect(-.3, -1.0, .6, .2, (190, 60, 50))
    c.select_font_face("Tahoma");c.set_font_size(.052);src(c,P.col((86,79,68)))
    for day in range(31):
        col=day%7; row=day//7
        c.move_to(-.269+col*.078,-.69+row*.112);c.show_text(str(day+1))
    P.circ(.061,-.369,.046,None,(193,73,65))
    for x in (-.18,.18):P.ell(x,-.989,.016,.033,METAL,False)

@prop("photo_frame", "กรอบรูป", ["house", "memory"], .8)
def _(c, P, t, k, portrait=True, **_):
    P.rect(-.38, -1.0, .76, .95, (60, 40, 30), shade=.4)
    P.rect(-.3, -.92, .6, .8, (200, 196, 180), False)
    if portrait:
        P.circ(0, -.62, .13, (210, 206, 196)); P.curve([(-.22, -.12), (-.2, -.38), (0, -.46), (.2, -.38), (.22, -.12)], (90, 90, 96), False)
        P.curve([(-.14, -.66), (-.14, -.78), (0, -.8), (.14, -.78), (.14, -.66), (0, -.72)], (30, 30, 34), False)
        for side in (-1,1):P.circ(side*.049,-.639,.011,INK,False)
    P.line([(-.20,-1.0),(0,-1.12),(.20,-1.0)],INK,.01)

@prop("well", "บ่อน้ำ", ["outdoor", "village", "horror"], 1.0)
def _(c, P, t, k, **_):
    P.rect(-.45, -.5, .9, .5, (140, 136, 128), shade=.5)
    for y in (-.38, -.25, -.12):
        for i in range(5):
            P.line([(-.45 + i * .2 + (y * 3 % 1) * .1, y), (-.45 + i * .2 + .02 + (y * 3 % 1) * .1, y + .12)], (110, 106, 100), .008)
    P.ell(0, -.5, .45, .08, (120, 116, 110)); P.ell(0, -.5, .38, .06, (10, 12, 14), False)
    for x in (-.4, .4):
        P.line([(x, -.5), (x, -1.0)], WOOD_D, .05)
    P.poly([(-.5, -.95), (0, -1.1), (.5, -.95)], WOOD, False)
    P.line([(-.4, -.85), (.4, -.85)], WOOD, .03)
    P.line([(.1, -.85), (.1, -.6)], (150, 130, 90), .008)

# ================================================================ containers / daily objects (22)
@prop("bucket", "ถังน้ำ", ["house"], .8)
def _(c, P, t, k, col=(80, 130, 180), **_):
    P.poly([(-.3, -.6), (.3, -.6), (.24, 0), (-.24, 0)], col, shade=.5)
    P.ell(0, -.6, .3, .06, shade(col, .8)); P.ell(0, -.6, .25, .04, (60, 90, 110), False)
    c.arc(0, -.6, .3, math.pi, TAU); src(c, lit(METAL, k)); c.set_line_width(.015); c.stroke()

@prop("basket_bamboo", "ตะกร้าสาน", ["village", "market"], 1.2)
def _(c, P, t, k, full=True, **_):
    if full:
        for i in range(6):
            P.circ(-.25 + i * .1, -.52 - (i % 2) * .05, .1, ((230, 120, 60), (120, 170, 70), (220, 200, 80))[i % 3])
    P.poly([(-.45, -.5), (.45, -.5), (.35, 0), (-.35, 0)], (170, 136, 80), shade=.4)
    for j in range(10):
        u=(j+.5)/10;w=.444-.10*u;y=-.498+u*.49
        for i in range(13):
            x=-w+(i+.5)*2*w/13
            P.line([(x-w/15,y-.011),(x+w/15,y+.009)],(216,173,104) if (i+j)%2 else (133,92,58),.023)
    for y,w in [(-.493,.448),(-.026,.354)]:
        P.line([(-w,y),(0,y+.009),(w,y)],(143,102,62),.029,smooth_=True)

@prop("sticky_rice_basket", "กระติ๊บข้าวเหนียว", ["food", "isan", "thai"], .6)
def _(c, P, t, k, **_):
    P.rect(-.245,-.61,.49,.57,(186,144,83),r=.033)
    for row in range(14):
        for j in range(12):
            x=-.228+j*.041;y=-.576+row*.038
            P.line([(x-.013,y+.009),(x+.013,y-.009)],(223,185,117) if (j+row)%2 else (145,104,66),.011)
    P.ell(0,-.036,.235,.034,WOOD_D)
    P.rect(-.258,-.681,.516,.085,(165,120,72),r=.019)
    P.ell(0,-.678,.25,.048,(206,166,102))
    for rad in (.19,.123,.056): P.ell(0,-.679,rad,rad*.17,None,WOOD)
    P.line([(-.207,-.604),(-.08,-.88),(.052,-.903),(.207,-.60)],WOOD,.013,smooth_=True)

@prop("bowl_rice", "ชามข้าว", ["food"], 1.4)
def _(c, P, t, k, **_):
    P.curve([(-.45, -.45), (-.3, -.05), (.3, -.05), (.45, -.45)], (236, 236, 230), shade=.5)
    P.ell(0,-.45,.45,.105,(211,222,219))
    P.curve([(-.397,-.46),(-.33,-.53),(-.20,-.575),(-.04,-.61),(.15,-.592),
             (.31,-.548),(.396,-.468),(.28,-.419),(-.15,-.402)],(244,239,219),False)
    r=random.Random(48)
    for j in range(90):
        ang=r.random()*TAU;rad=math.sqrt(r.random());x=.335*rad*math.cos(ang);y=-.503+.073*rad*math.sin(ang)
        P.line([(x-.009,y+.003),(x+.009,y-.003)],r.choice(((222,214,191),(255,252,237))),.008)
    P.line([(-.4, -.3), (.4, -.3)], (100, 140, 200), .02, smooth_=True)

@prop("plate_food", "จานกับข้าว", ["food"], 2.0)
def _(c, P, t, k, **_):
    P.ell(0, -.12, .9, .12, (240, 238, 232))
    P.ell(0,-.154,.72,.075,None,(111,147,145))
    r=random.Random(32)
    for j in range(45):
        a=r.random()*TAU;q=math.sqrt(r.random());x=.53*q*math.cos(a);y=-.192+.064*q*math.sin(a)
        col=r.choice(((184,95,52),(202,137,66),(105,135,66),(215,166,94)))
        P.curve([(x-.04,y),(x-.019,y-.031),(x+.027,y-.03),(x+.053,y-.004),(x+.013,y+.014)],col,False)

@prop("cup_glass", "แก้วน้ำ", ["food", "house"], .6)
def _(c, P, t, k, **_):
    P.poly([(-.25, -.9), (.25, -.9), (.2, 0), (-.2, 0)], (200, 230, 240), True, a=.6)
    P.poly([(-.23, -.55), (.23, -.55), (.2, 0), (-.2, 0)], (150, 200, 230), False, a=.5)
    P.line([(-.15, -.8), (-.12, -.1)], (255, 255, 255), .02, .6)

@prop("bottle_liquor", "ขวดเหล้า", ["drink", "comic"], .35)
def _(c, P, t, k, **_):
    P.curve([(-.15, 0), (-.16, -.55), (-.06, -.7), (-.05, -.95), (.05, -.95), (.06, -.7), (.16, -.55), (.15, 0)], (120, 80, 40), shade=.5, tension=.5)
    P.rect(-.13, -.45, .26, .2, (240, 220, 160), False)
    P.rect(-.06, -1.0, .12, .07, (200, 50, 40))

@prop("book", "หนังสือ", ["school", "house"], 1.3)
def _(c, P, t, k, open_=0.0, col=(120, 60, 50), **_):
    if open_ > .5:
        for side in (-1, 1):
            P.poly([(0, -.1), (side * .7, -.15), (side * .7, -.65), (0, -.6)], PAPER, shade=.3)
            for i in range(5):
                P.line([(side * .1, -.55 + i * .08), (side * .6, -.58 + i * .08)], (120, 110, 100), .008)
        P.line([(0, -.1), (0, -.6)], INK, .012)
    else:
        box(P,-.49,0,.012,.88,.33,.103,PAPER)
        box(P,-.51,0,0,.92,.35,.018,col)
        box(P,-.51,0,.111,.92,.35,.026,col)
        for j in range(3): P.line([(-.46,-.039-j*.021),(.38,-.041-j*.021)],(194,181,155),.005)
        P.line([(-.46,-.141),(-.305,-.213)],shade(col,.72),.015)

@prop("notebook_old", "สมุดบันทึกเก่า", ["clue", "memory"], .8)
def _(c, P, t, k, **_):
    P.rect(-.38, -1.0, .76, 1.0, (90, 60, 40), shade=.5, r=.03)
    P.rect(-.32, -.94, .64, .88, None, (150, 120, 80))
    P.rect(.34, -.95, .06, .9, (220, 210, 180))
    P.line([(-.1, -.5), (.2, -.5)], (200, 180, 140), .012)

@prop("letter", "จดหมาย", ["clue", "memory"], 1.4)
def _(c, P, t, k, **_):
    P.rect(-.6, -.8, 1.2, .78, PAPER, shade=.2)
    P.poly([(-.6, -.8), (0, -.35), (.6, -.8)], shade(PAPER, .9))
    P.circ(0, -.42, .08, (180, 40, 40))

@prop("old_photo", "รูปถ่ายเก่า", ["clue", "memory", "horror"], 1.2)
def _(c, P, t, k, faces=3, extra_ghost=False, **_):
    P.rect(-.55, -.9, 1.1, .88, (230, 220, 196), shade=.2)
    P.rect(-.47, -.82, .94, .66, (150, 136, 110), False)
    for i in range(faces):
        x = -.3 + i * (.6 / max(1, faces - 1))
        P.curve([(x-.116,-.18),(x-.103,-.38),(x-.054,-.46),(x,-.474),(x+.075,-.44),
                 (x+.113,-.37),(x+.12,-.18)],shade((113,96,80),.81+i%3*.1),False)
        P.rect(x-.028,-.52,.056,.067,(188,169,141),False)
        P.ell(x,-.562,.065,.086,(213,194,164),False)
        P.curve([(x-.066,-.546),(x-.066,-.61),(x-.035,-.65),(x+.033,-.647),
                 (x+.065,-.602),(x+.061,-.566),(x+.026,-.61),(x-.038,-.592)],(81,70,62),False)
        for side in (-1,1):P.circ(x+side*.026,-.56,.006,(77,64,54),False)
    if extra_ghost:
        P.circ(.38, -.66, .06, (240, 240, 236), False, a=.7)
        P.circ(.36, -.67, .01, INK, False); P.circ(.4, -.67, .01, INK, False)

@prop("key_old", "กุญแจเก่า", ["clue"], 1.8)
def _(c, P, t, k, **_):
    c.arc(-.55, -.5, .2, 0, TAU); src(c, lit((190, 160, 80), k)); c.set_line_width(.06); c.stroke()
    for x in (-.25,-.19,.31):
        P.rect(x,-.55,.025,.10,(148,115,56),False,r=.007)
    c.arc(-.55,-.5,.211,3.48,4.86);src(c,P.col((237,202,127)));c.set_line_width(.013);c.stroke()
    P.line([(-.35, -.5), (.55, -.5)], (190, 160, 80), .06)
    P.line([(.4, -.5), (.4, -.35)], (190, 160, 80), .05); P.line([(.52, -.5), (.52, -.32)], (190, 160, 80), .05)

@prop("padlock", "แม่กุญแจ", ["clue", "door"], .7)
def _(c, P, t, k, **_):
    c.arc(0, -.62, .2, math.pi, TAU); src(c, lit(METAL, k)); c.set_line_width(.07); c.stroke()
    P.line([(-.2, -.62), (-.2, -.5)], METAL, .07); P.line([(.2, -.62), (.2, -.5)], METAL, .07)
    P.rect(-.32, -.55, .64, .52, (190, 160, 80), shade=.5, r=.06)
    P.circ(0, -.32, .05, (60, 50, 30))

@prop("box_wood", "หีบไม้", ["clue", "treasure"], 1.4)
def _(c, P, t, k, open_=0.0, glow_in=False, **_):
    P.rect(-.6, -.55, 1.2, .55, WOOD, shade=.5); wood_grain(c, P, -.6, -.55, 1.2, .55, 3)
    P.rect(-.62, -.3, 1.24, .06, (170, 140, 70))
    if glow_in and open_ > 0:
        glow(c, 0, -.6, .8, (255, 220, 120), .5 * open_)
    c.save(); c.translate(-.6, -.55); c.rotate(-open_ * 1.6)
    P.rect(0, -.25, 1.2, .25, WOOD_L, shade=.4, r=.05)
    c.restore()
    P.rect(-.07, -.58, .14, .12, (190, 160, 80))

@prop("cardboard_box", "กล่องกระดาษ", ["house", "moving"], 1.2)
def _(c, P, t, k, **_):
    box(P,-.50,0,0,.84,.30,.64,(184,145,99))
    P.rect(-.15,-.638,.12,.22,(215,187,143),False)
    P.poly([(-.15,-.64),(-.03,-.64),(.11,-.707),(-.01,-.707)],(226,203,163),False)
    P.line([(-.43,-.604),(.28,-.604)],(149,114,78),.007)

@prop("suitcase", "กระเป๋าเดินทาง", ["travel"], .8)
def _(c, P, t, k, col=(60, 80, 120), **_):
    P.rect(-.32, -.85, .64, .8, col, shade=.5, r=.06)
    P.rect(-.1, -.95, .2, .1, None, (40, 40, 44))
    for x in (-.18, .18):
        P.circ(x, -.03, .04, (30, 30, 34))
    for x in (-.15, .15):
        P.line([(x, -.8), (x, -.1)], shade(col, .8), .012)

@prop("umbrella", "ร่ม", ["rain"], .9)
def _(c, P, t, k, col=(170, 50, 50), **_):
    P.line([(0, -.92), (0, -.05)], INK, .02)
    c.arc(.06, -.05, .06, 0, math.pi); src(c, lit(INK, k)); c.set_line_width(.02); c.stroke()
    pts = [(-.5, -.6)]
    for i in range(5):
        pts += [(-.5 + (i + .5) * .2, -.66), (-.5 + (i + 1) * .2, -.6)]
    pts += [(.5, -.62), (0, -.98)]
    P.curve(pts, col, shade=.5, tension=.6)

@prop("broom", "ไม้กวาด", ["house", "chore"], .4)
def _(c, P, t, k, **_):
    P.line([(0, -1.0), (0, -.35)], BAMBOO, .04)
    P.poly([(-.03, -.38), (.03, -.38), (.18, 0), (-.18, 0)], (190, 170, 110), shade=.3)
    for i in range(7):
        P.line([(-.02 + i * .007, -.35), (-.16 + i * .05, -.01)], (150, 130, 80), .006)

@prop("knife_kitchen", "มีด", ["kitchen", "danger"], 2.2)
def _(c, P, t, k, **_):
    P.rect(-.7, -.55, .45, .12, (60, 40, 30), r=.04)
    P.poly([(-.25, -.58), (.65, -.56), (.7, -.48), (-.25, -.43)], (200, 206, 214), shade=.3)
    P.line([(-.2, -.55), (.6, -.54)], (240, 244, 250), .01, .7)

@prop("machete", "มีดพร้า", ["village", "weapon"], 2.4)
def _(c, P, t, k, **_):
    P.rect(-.75, -.52, .4, .1, WOOD_D, r=.04)
    P.curve([(-.35, -.55), (.4, -.6), (.72, -.52), (.6, -.4), (-.35, -.42)], (170, 176, 184), shade=.4)

@prop("shovel", "พลั่ว/จอบ", ["farm", "tool"], .4)
def _(c, P, t, k, **_):
    P.line([(0, -1.0), (0, -.3)], WOOD, .05)
    P.poly([(-.15, -.32), (.15, -.32), (.12, 0), (0, .04), (-.12, 0)], METAL, shade=.4)

@prop("rope_coil", "ขดเชือก", ["tool"], 1.48)
def _(c, P, t, k, **_):
    pts=[]
    for i in range(241):
        u=i/240;a=u*TAU*5.1;r=.09+.37*u
        pts.append((r*math.cos(a),-.142+r*.29*math.sin(a)))
    pts += [(.48,-.038),(.59,-.072),(.68,-.022)]
    P.line(pts,(127,92,59),.039);P.line(pts,(201,166,111),.024)
    for x,y in pts[::3]:P.line([(x-.006,y+.008),(x+.006,y-.006)],(149,115,77),.006)

@prop("lottery_ticket", "ลอตเตอรี่", ["thai", "comic"], 1.8)
def _(c, P, t, k, **_):
    P.rect(-.9, -.55, 1.8, .55, (200, 220, 200), shade=.2)
    P.rect(-.85, -.5, .3, .35, (220, 180, 80), False)
    for i in range(6):
        P.rect(-.4 + i * .2, -.42, .14, .2, (240, 240, 236))

# ================================================================ spiritual / horror items (14)
@prop("amulet", "พระเครื่อง/ตะกรุด", ["spiritual", "thai"], .6)
def _(c, P, t, k, **_):
    P.line([(-.2, -1.0), (0, -.65), (.2, -1.0)], (60, 50, 40), .015)
    P.rect(-.18, -.66, .36, .5, (200, 170, 80), shade=.5, r=.12)
    P.ell(0, -.42, .1, .15, (150, 120, 60), False)
    glow(c, 0, -.4, .4, (255, 230, 150), .2 + .1 * math.sin(t * 2))

@prop("sacred_thread", "สายสิญจน์ (วง)", ["spiritual", "ritual", "thai"], 3.0)
def _(c, P, t, k, **_):
    for w, a in ((.03, .1), (.015, .3), (.006, 1)):
        c.save(); c.translate(0, -.2); c.scale(.95, .18)
        c.arc(0, 0, 1, .12 * math.pi + math.pi * .5, .08 * math.pi + math.pi * 2.5); c.restore()
        src(c, (240, 240, 236), a); c.set_line_width(w); c.stroke()
    P.line([(-.34,-.032),(-.31,-.057),(-.29,-.025),(-.22,-.012)],(228,219,193),.012,smooth_=True)

@prop("talisman_paper", "ผ้ายันต์/กระดาษยันต์", ["spiritual", "ritual"], .5)
def _(c, P, t, k, col=(230, 200, 80), **_):
    sw = math.sin(t * 2) * .03
    P.poly([(-.25, -1.0), (.25, -1.0), (.25 + sw, 0), (-.25 + sw, 0)], col, shade=.3)
    for i in range(6):
        P.line([(-.15, -.85 + i * .13), (.15, -.82 + i * .13)], (170, 40, 40), .015, smooth_=True)
    P.circ(0, -.55, .1, None, (170, 40, 40))

@prop("offering_tray", "พานดอกไม้ธูปเทียน", ["spiritual", "temple", "thai"], 1.0)
def _(c, P, t, k, **_):
    P.poly([(-.12, 0), (.12, 0), (.06, -.2), (-.06, -.2)], (210, 170, 70))
    P.ell(0, -.22, .4, .07, (220, 180, 80), shade=.3)
    for i in range(3):
        x=-.05+i*.045;P.line([(x,-.22),(x*1.5,-.72+i*.018)],(159,98,66),.009)
    for j in range(11):
        x=-.28+j*.056;y=-.245-.09*math.sin(j*math.pi/10)
        P.taper([(x*.72,-.23),(x,y-.015),(x*1.17,y-.11)],.061,.002,(85,124,73))
        _blossom(P,x,y,.042,((240,221,172),(222,153,153),(241,237,217))[j%3])

@prop("garland", "พวงมาลัย", ["spiritual", "thai"], .5)
def _(c, P, t, k, **_):
    for i in range(14):
        a = i / 14 * TAU
        x=math.sin(a)*.233;y=-.65-math.cos(a)*.30
        _blossom(P,x,y,.058,(238,231,203))
        _blossom(P,x*.89,y+.014,.036,(247,244,220))
    for d in (-1,1):
        P.line([(0,-.35),(d*.052,-.235),(d*.077,-.073)],(175,151,101),.012)
        for j in range(5):_blossom(P,d*(.03+j*.009),-.28+j*.04,.03,(237,229,196))
        _blossom(P,d*.077,-.071,.053,(207,90,106))

@prop("doll_creepy", "ตุ๊กตาหลอน", ["horror", "toy"], .6)
def _(c, P, t, k, **_):
    P.poly([(-.25, -.05), (.25, -.05), (.18, -.55), (-.18, -.55)], (200, 180, 200), shade=.4)
    for x in (-.12, .12):
        P.line([(x, -.05), (x, .0)], (230, 220, 210), .06)
        P.ell(x+.012,.002,.052,.022,(101,72,65),False)
    for d in (-1,1):
        P.taper([(d*.144,-.506),(d*.231,-.405),(d*.249,-.301)],.064,.039,(218,187,175))
        P.ell(d*.249,-.292,.025,.034,(226,204,188),False)
    P.poly([(-.079,-.53),(0,-.485),(.079,-.53)],(235,222,215),False)
    P.circ(0, -.72, .2, (236, 226, 216))
    P.curve([(-.22, -.65), (-.24, -.85), (0, -.95), (.24, -.85), (.22, -.65), (.16, -.82), (-.16, -.82)], (60, 40, 30))
    for s_ in (-1, 1):
        P.circ(s_ * .07, -.72, .045, INK, False); P.circ(s_ * .07 + .015, -.73, .012, (255, 255, 255), False)
    P.line([(-.04, -.6), (.04, -.6)], (180, 40, 50), .015)

@prop("doll_kuman", "ตุ๊กตากุมารทอง (บนหิ้ง)", ["spiritual", "thai", "horror"], .6)
def _(c, P, t, k, **_):
    glow(c, 0, -.5, .5, (255, 210, 120), .25)
    P.poly([(-.2, -.05), (.2, -.05), (.16, -.5), (-.16, -.5)], (200, 50, 50), shade=.4)
    P.ell(0,-.057,.226,.05,(154,115,54))
    for d in (-1,1):
        P.taper([(d*.14,-.456),(d*.19,-.32),(d*.048,-.277)],.071,.045,(212,165,80))
    P.line([(-.139,-.48),(.156,-.19)],(226,179,78),.047)
    P.circ(0, -.7, .2, (220, 180, 90), shade=.4)
    P.circ(0, -.92, .07, (30, 30, 30))
    for s_ in (-1, 1):
        P.circ(s_ * .07, -.72, .03, INK, False)
    P.line([(-.04, -.62), (.04, -.62)], INK, .01)

@prop("ouija_coin", "กระดานผีถ้วยแก้ว", ["horror", "ritual"], 1.8)
def _(c, P, t, k, **_):
    P.rect(-.9, -.4, 1.8, .38, (200, 180, 140), shade=.3)
    for i in range(10):
        P.circ(-.75 + i * .17, -.3, .04, None, (80, 50, 30))
    P.ell(.1 + math.sin(t * .7) * .2, -.2, .08, .04, (220, 230, 240), True, a=.8)

@prop("bloody_handprint", "รอยมือเลือด", ["horror", "gore"], .8)
def _(c, P, t, k, **_):
    col = (140, 20, 26)
    P.ell(0, -.35, .2, .22, col, False)
    for i, a in enumerate((-.7, -.35, 0, .3)):
        P.line([(math.sin(a) * .12, -.5), (math.sin(a) * .3, -.85 + abs(a) * .1)], col, .07)
    P.line([(.18, -.35), (.4, -.5)], col, .06)
    for i in range(3):
        P.line([(-.1 + i * .1, -.15), (-.1 + i * .1, -.02 - i * .03)], col, .02)

@prop("grave_stone", "หลุมศพ/ป้ายหลุม", ["horror", "cemetery"], .7)
def _(c, P, t, k, **_):
    P.curve([(-.32, 0), (-.32, -.65), (0, -.85), (.32, -.65), (.32, 0)], (150, 150, 148), shade=.6, tension=.6)
    P.line([(-.15, -.55), (.15, -.55)], (100, 100, 100), .02); P.line([(0, -.7), (0, -.35)], (100, 100, 100), .02)
    for i in range(3):
        P.line([(-.2, -.25 + i * .07), (.2, -.25 + i * .07)], (110, 110, 110), .01)

@prop("chedi_small", "เจดีย์บรรจุอัฐิ", ["temple", "cemetery", "thai"], .5)
def _(c, P, t, k, **_):
    P.rect(-.25, -.2, .5, .2, (226, 222, 210), shade=.4)
    P.rect(-.18, -.3, .36, .1, (226, 222, 210))
    P.curve([(-.17, -.3), (-.2, -.5), (0, -.62), (.2, -.5), (.17, -.3)], (230, 226, 214), shade=.4)
    P.taper([(0,-.58),(0,-.74),(0,-.956)],.103,.015,(203,195,169))
    for i in range(5):
        P.ell(0, -.65 - i * .06, .07 - i * .012, .025, (226, 222, 210))
    P.line([(0, -.95), (0, -1.0)], (200, 170, 70), .02)
    P.rect(-.06, -.16, .12, .12, (60, 50, 40))

@prop("bone_pile", "กองกระดูก", ["horror", "gore"], 2.0)
def _(c, P, t, k, **_):
    r = random.Random(3)
    for i in range(8):
        x = r.uniform(-.7, .7); a = r.uniform(-.8, .8)
        c.save(); c.translate(x, -.06 - r.uniform(0, .12)); c.rotate(a)
        P.line([(-.18, 0), (.18, 0)], (230, 222, 200), .04)
        for e in (-.18, .18):
            P.circ(e, -.015, .03, (230, 222, 200), False); P.circ(e, .015, .03, (230, 222, 200), False)
        c.restore()
    P.circ(.1, -.18, .12, (230, 222, 200))
    for s_ in (-1, 1):
        P.circ(.1 + s_ * .04, -.2, .025, INK, False)

@prop("chain_hanging", "โซ่ห้อย", ["horror"], .3)
def _(c, P, t, k, **_):
    sw = math.sin(t * 1.2) * .03
    for i in range(10):
        y = -1.0 + i * .1
        c.save(); c.translate(sw * i / 10, y); c.scale(.54 if i%2 else 1,1)
        ellipse_path(c, 0, 0, .04, .063); src(c, lit((85,88,96), k)); c.set_line_width(.023); c.stroke()
        P.line([(-.037,-.015),(-.026,-.046),(-.006,-.062)],(194,195,186),.009,smooth_=True); c.restore()

@prop("sarong_hanging", "ผ้าถุงตากราว", ["village", "horror", "krasue"], 1.4)
def _(c, P, t, k, col=(96, 58, 96), **_):
    P.line([(-.7, -1.0), (0, -.93), (.7, -1.0)], (40, 40, 36), .012, smooth_=True)
    sw = math.sin(t * .9) * .03
    P.poly([(-.32, -.97), (.32, -.95), (.3 + sw, -.05), (-.3 + sw, -.08)], col, shade=.4)
    for i in range(6):
        P.line([(-.3, -.85 + i * .13), (.3, -.83 + i * .13)], mix(col, (230, 200, 120), .45), .012)
    P.rect(.42, -.96, .12, .45, (170, 40, 40), shade=.3)

# ================================================================ transport / outdoor (10)
@prop("bicycle", "จักรยาน", ["transport", "village"], 1.6)
def _(c, P, t, k, spin=0.0, **_):
    for x in (-.55, .55):
        c.arc(x, -.32, .3, 0, TAU); src(c, lit(INK, k)); c.set_line_width(.035); c.stroke()
        P.circ(x,-.32,.28,None,(150,155,147))
        for i in range(6):
            a = i / 6 * math.pi + spin * t
            P.line([(x - math.cos(a) * .28, -.32 - math.sin(a) * .28), (x + math.cos(a) * .28, -.32 + math.sin(a) * .28)], (120, 120, 120), .006)
    P.line([(-.55, -.32), (-.05, -.32), (.3, -.75), (-.25, -.75), (-.55, -.32)], (180, 50, 50), .035)
    P.line([(-.05, -.32), (-.25, -.75)], (180, 50, 50), .035)
    P.line([(.3, -.75), (.55, -.32)], (180, 50, 50), .035); P.line([(.3, -.75), (.35, -.92), (.5, -.92)], INK, .03)
    P.ell(-.28, -.82, .12, .04, INK)
    P.line([(-.24,-.751),(-.259,-.799)],METAL,.022)
    P.circ(-.05,-.32,.071,None,(105,109,102))
    P.line([(-.55,-.35),(-.05,-.39),(.009,-.326),(-.05,-.254),(-.55,-.289)],(91,94,85),.011)
    phase=spin*t+.4
    for s in (-1,1):
        xx=-.05+s*.086*math.cos(phase);yy=-.32+s*.086*math.sin(phase)
        P.line([(-.05,-.32),(xx,yy)],METAL,.014)
        P.line([(xx-.025,yy),(xx+.025,yy)],INK,.018)

@prop("motorbike", "มอเตอร์ไซค์", ["transport", "thai"], 1.7)
def _(c, P, t, k, col=(180, 40, 40), **_):
    for x in (-.55, .55):
        P.circ(x, -.22, .22, (30, 30, 34)); P.circ(x, -.22, .09, (170, 170, 176))
    P.curve([(-.6, -.5), (-.2, -.62), (.25, -.55), (.6, -.6), (.55, -.4), (-.5, -.35)], col, shade=.5)
    P.rect(-.25, -.42, .45, .2, (90, 90, 96))
    for j in range(5):
        P.line([(-.17,-.391+j*.026),(.093,-.391+j*.026)],(168,167,155),.009)
    P.line([(.46,-.587),(.55,-.224)],METAL,.029)
    P.taper([(.105,-.272),(-.10,-.172),(-.51,-.208)],.034,.049,METAL)
    P.ell(-.2, -.66, .3, .06, (30, 30, 34))
    P.line([(.45, -.6), (.5, -.85), (.38, -.92)], INK, .03); P.circ(.62, -.62, .06, (240, 230, 180))

@prop("tuk_tuk", "รถตุ๊กตุ๊ก", ["transport", "thai", "city"], 1.5)
def _(c, P, t, k, **_):
    for x in (-.49,.55):
        P.circ(x,-.164,.162,(39,40,45));P.circ(x,-.164,.098,METAL)
        P.circ(x,-.164,.054,(69,76,78))
    P.line([(-.65,-.24),(.37,-.24),(.47,-.42)],WOOD_D,.04)
    P.poly([(-.69,-.55),(-.53,-.57),(-.46,-.36),(-.03,-.35),(.06,-.25),
            (.30,-.25),(.28,-.18),(-.70,-.21)],(50,108,148))
    P.rect(-.61,-.43,.46,.075,(104,65,47),r=.02)
    P.line([(-.60,-.43),(-.65,-.62)],(104,65,47),.067)
    P.line([(.24,-.25),(.23,-.48),(.13,-.51)],METAL,.039)
    P.line([(.17,-.49),(.30,-.49)],(59,52,50),.048)
    P.poly([(.32,-.68),(.43,-.68),(.54,-.38),(.39,-.29)],(226,169,52))
    P.line([(.45,-.47),(.55,-.166)],METAL,.029)
    P.circ(.49,-.54,.041,(248,219,163))
    for x in (-.65,-.10,.40):
        P.line([(x,-.844),(x+(.034 if x<0 else -.034),-.38)],METAL,.021)
    P.curve([(-.75,-.84),(-.66,-.92),(.36,-.925),(.49,-.87),(.47,-.828),(-.67,-.817)],(213,161,59))
    for j in range(3):P.line([(-.62,-.31+.029*j),(-.20,-.306+.029*j)],(208,174,90),.012)

@prop("pickup_truck", "รถกระบะ", ["transport", "village"], 2.2)
def _(c, P, t, k, col=(200, 200, 196), lights=False, **_):
    for x in (-.6, .6):
        P.circ(x, -.15, .15, (30, 30, 34)); P.circ(x, -.15, .06, (170, 170, 176))
    P.rect(-.95, -.48, 1.9, .3, col, shade=.5, r=.04)
    P.poly([(.05, -.48), (.2, -.78), (.65, -.78), (.8, -.48)], col, shade=.4)
    P.poly([(.25, -.5), (.32, -.72), (.6, -.72), (.7, -.5)], (120, 160, 190))
    P.poly([(-.93,-.48),(-.86,-.54),(.04,-.54),(.04,-.48)],(78,84,85))
    for i in range(5):
        x=-.83+i*.15; P.line([(x,-.49),(x+.077,-.528)],(143,147,145),.008)
    P.line([(-.91,-.46),(.045,-.46)],shade(col,.72),.019)
    P.line([(.067,-.47),(.075,-.232),(.667,-.232),(.697,-.465)],shade(col,.68),.009)
    P.rect(.12,-.443,.087,.021,(66,70,73),False)
    P.rect(-.948,-.405,.054,.069,(160,68,53),False)
    if lights:
        glow(c, .97, -.38, .5, (255, 240, 180), .5)
    P.rect(.9, -.42, .06, .08, (255, 240, 200) if lights else (220, 220, 200))

@prop("boat_wood", "เรือไม้", ["transport", "river", "thai"], 2.6)
def _(c, P, t, k, **_):
    bob = math.sin(t * 1.2) * .02
    c.save(); c.translate(0, bob)
    P.curve([(-1,-.38),(-.71,-.12),(-.34,-.052),(.45,-.056),(.81,-.14),(1,-.38),
             (.57,-.29),(-.52,-.28)],WOOD,shade=.5)
    P.curve([(-.96,-.36),(-.60,-.327),(.44,-.327),(.97,-.365),(.69,-.277),
             (.09,-.237),(-.60,-.264)],WOOD_D,False)
    for x in (-.50,0,.49):
        P.poly([(x-.067,-.316),(x+.039,-.317),(x+.104,-.257),(x-.013,-.25)],WOOD_L)
    P.line([(-.93,-.31),(-.65,-.194),(-.17,-.151),(.52,-.158),(.89,-.276)],WOOD_L,.012,smooth_=True)
    c.restore()

@prop("oxcart", "เกวียน", ["transport", "village", "thai"], 1.8)
def _(c, P, t, k, **_):
    P.circ(0, -.3, .3, None, WOOD_D)
    for i in range(8):
        a = i / 8 * TAU
        P.line([(0, -.3), (math.cos(a) * .3, -.3 + math.sin(a) * .3)], WOOD_D, .02)
    P.rect(-.7, -.6, 1.2, .12, WOOD, shade=.4)
    for x in (-.61,-.39,-.14,.13,.38): P.line([(x,-.59),(x-.05,-.874)],WOOD,.037)
    for y in (-.84,-.70):
        P.line([(-.68,y),(-.11,y+.016),(.41,y+.004)],WOOD_L,.03)
    P.line([(-.65,-.84),(.38,-.60)],WOOD,.022)
    P.circ(0,-.30,.058,WOOD_L)
    P.line([(.5, -.55), (1.0, -.45)], WOOD_D, .04)

@prop("sign_wood", "ป้ายไม้", ["outdoor", "village"], .9)
def _(c, P, t, k, **_):
    P.line([(0, 0), (0, -.6)], WOOD_D, .06)
    P.rect(-.42, -.98, .84, .4, WOOD_L, shade=.4, r=.03)
    for i in range(3):
        P.line([(-.3, -.88 + i * .1), (.3, -.88 + i * .1)], WOOD_D, .02)

@prop("signpost_warning", "ป้ายเตือน", ["outdoor", "danger"], .6)
def _(c, P, t, k, **_):
    P.line([(0, 0), (0, -.55)], (120, 120, 120), .04)
    P.poly([(0, -1.0), (.3, -.5), (-.3, -.5)], (230, 190, 50))
    P.line([(0, -.85), (0, -.65)], INK, .04); P.circ(0, -.58, .025, INK, False)

@prop("trash_bin", "ถังขยะ", ["city", "house"], .7)
def _(c, P, t, k, col=(60, 120, 80), **_):
    P.poly([(-.3, -.8), (.3, -.8), (.26, 0), (-.26, 0)], col, shade=.5)
    P.rect(-.34, -.88, .68, .1, shade(col, .8), r=.03)
    for x in (-.12, 0, .12):
        P.line([(x, -.7), (x, -.1)], shade(col, .75), .015)

@prop("street_lamp", "เสาไฟถนน", ["city", "light", "night"], .4)
def _(c, P, t, k, lit_=True, flicker=False, **_):
    on = lit_ and (not flicker or math.sin(t * 19) * math.sin(t * 4.3) > -.5)
    P.line([(0, 0), (0, -.95), (.25, -1.0)], (70, 72, 78), .03)
    P.poly([(.15, -1.0), (.35, -1.0), (.32, -.95), (.18, -.95)], (70, 72, 78))
    if on:
        glow(c, .25, -.95, .5, (255, 220, 150), .45)
        c.save(); c.set_operator(cairo.OPERATOR_ADD)
        g = cairo.LinearGradient(0, -.95, 0, 0); g.add_color_stop_rgba(0, 1, .86, .6, .25); g.add_color_stop_rgba(1, 1, .86, .6, 0)
        c.move_to(.2, -.95); c.line_to(.3, -.95); c.line_to(.7, 0); c.line_to(-.2, 0); c.close_path(); c.set_source(g); c.fill(); c.restore()



# ================================================================ extra (11)
@prop("school_desk", "โต๊ะนักเรียน", ["school", "furniture"], 1.2)
def _(c, P, t, k, **_):
    posts(P,[(x,d) for x in (-.45,.34) for d in (0,.23)],0,.55,.032,(89,97,99))
    box(P,-.46,0,.37,.84,.22,.18,WOOD)
    P.rect(-.40,-.526,.73,.098,WOOD_D,False)
    box(P,-.51,-.012,.55,.95,.26,.041,WOOD_L)

@prop("blackboard", "กระดานดำ", ["school"], 1.8)
def _(c, P, t, k, text_lines=3, **_):
    P.rect(-.9, -1.0, 1.8, .9, WOOD, shade=.3)
    P.rect(-.84, -.94, 1.68, .78, (40, 64, 52), False)
    for i in range(text_lines):
        P.line([(-.7, -.8 + i * .18), (.3 - i * .15, -.79 + i * .18)], (220, 220, 210), .015, .8, True)
    P.rect(-.88, -.12, 1.76, .04, WOOD_D)

@prop("hospital_bed", "เตียงคนไข้", ["hospital"], 2.0)
def _(c, P, t, k, **_):
    for x in (-.8, .75):
        P.line([(x, -.35), (x, -.05)], METAL, .03); P.circ(x, -.04, .04, (40, 40, 44))
    P.rect(-.9, -.42, 1.8, .08, METAL, shade=.4)
    P.rect(-.88, -.52, 1.76, .12, (236, 240, 244), r=.03)
    P.ell(-.65, -.56, .16, .06, (250, 250, 250))
    P.line([(-.92, -.42), (-.92, -.8), (-.82, -.8)], METAL, .03)
    for x in (-.46,.38):P.line([(x,-.40),(x,-.62)],METAL,.021)
    for y in (-.615,-.56):P.line([(-.52,y),(.45,y)],(143,155,158),.021)
    P.rect(.53,-.523,.32,.115,(158,185,186),False,r=.018)

@prop("iv_stand", "เสาน้ำเกลือ", ["hospital"], .4)
def _(c, P, t, k, **_):
    P.line([(0, -.02), (0, -.95)], METAL, .025)
    for a in (-1, 1):
        P.line([(0, -.02), (a * .2, 0)], METAL, .02)
    P.line([(-.15, -.95), (.15, -.95)], METAL, .02)
    P.line([(.128,-.948),(.137,-.926),(.131,-.911)],(111,122,126),.009)
    P.rect(.06, -.92, .14, .22, (220, 236, 246), True, a=.8, r=.03)
    P.rect(.073,-.817,.113,.099,(158,202,206),False,r=.012)
    P.line([(.13, -.7), (.13, -.4), (.05, -.2)], (200, 220, 230), .008, smooth_=True)

@prop("money_stack", "ปึกเงิน", ["money", "rich"], 1.6)
def _(c, P, t, k, **_):
    for i in range(5):
        P.rect(-.6 + (i % 2) * .05, -.15 - i * .1, 1.2, .1, (130, 170, 120), shade=.2)
    P.rect(-.1, -.65, .2, .55, (230, 220, 180), False)

@prop("gold_coins", "เหรียญทอง/สมบัติ", ["money", "treasure"], 1.4)
def _(c, P, t, k, **_):
    glow(c, 0, -.3, .8, (255, 220, 120), .3)
    r = random.Random(5)
    for x,y,n in ((-.34,-.065,2),(-.04,-.105,6),(.28,-.066,4),(-.18,-.026,3),(.13,-.026,2)):
        for j in range(n):
            px=x+r.uniform(-.006,.006);py=y-.025*j
            P.ell(px,py,.123,.035,(168,124,48))
            P.ell(px,py-.011,.122,.030,(227,186,83),False)
        P.ell(px,py-.012,.092,.019,None,(183,141,64))

@prop("rice_sack", "กระสอบข้าว", ["farm", "village"], .8)
def _(c, P, t, k, **_):
    P.curve([(-.25,-.015),(-.34,-.14),(-.31,-.51),(-.20,-.70),(-.075,-.79),
             (.072,-.79),(.234,-.68),(.32,-.47),(.34,-.13),(.25,-.02),(0,-.003)],(197,172,123),shade=.5)
    P.poly([(-.075,-.785),(-.145,-.935),(-.049,-.909),(.016,-.953),(.14,-.918),(.07,-.785)],(180,153,104))
    P.line([(-.082,-.788),(.085,-.80)],WOOD_D,.021)
    for i in range(7):
        x=(i-3)*.019;P.line([(x,-.779),(x*1.6,-.717),(x*2.7,-.673)],(145,120,82),.006)
    P.ell(.022,-.405,.124,.135,None,(152,90,61))
    for j in range(5):
        y=-.476+j*.027;P.line([(-.032,y),(.019,y+.024),(.076,y-.008)],(148,93,64),.008)

@prop("fishing_net", "แห/ตาข่ายจับปลา", ["river", "village"], 1.2)
def _(c, P, t, k, **_):
    P.poly([(-.55, 0), (0, -1.0), (.55, 0)], (180, 170, 140), False, a=.2)
    for i in range(10):
        P.line([(0, -1.0), (-.55 + i * .122, 0)], (170, 160, 130), .006)
    for j in range(1, 8):
        u = j / 8
        P.line([(-.55 * u, -1.0 + u), (.55 * u, -1.0 + u)], (170, 160, 130), .006)
    for i in range(10):
        P.ell(-.55+i*.122,-.014,.016,.023,(102,100,91),False,shade=.8)

@prop("radio_old", "วิทยุเก่า", ["house", "retro"], 1.3)
def _(c, P, t, k, on=True, **_):
    P.rect(-.55, -.65, 1.1, .6, (140, 90, 60), shade=.5, r=.08)
    P.rect(-.45, -.55, .5, .4, (90, 70, 50), False, r=.04)
    for i in range(5):
        P.line([(-.42, -.5 + i * .08), (-.08, -.5 + i * .08)], (60, 46, 34), .012)
    P.rect(.12, -.55, .32, .12, (220, 210, 170) if on else (160, 150, 130), False)
    P.circ(.2, -.25, .06, (60, 50, 40)); P.circ(.38, -.25, .06, (60, 50, 40))
    P.line([(.3, -.65), (.5, -.98)], METAL, .012)
    for x in (-.38,.38): P.rect(x-.049,-.061,.098,.061,(65,54,46),False,r=.012)

@prop("fan_stand", "พัดลมตั้งพื้น", ["house"], .6)
def _(c, P, t, k, on=True, **_):
    P.ell(0, -.03, .22, .04, (200, 200, 204))
    P.line([(0, -.03), (0, -.6)], (200, 200, 204), .04)
    P.circ(0, -.78, .26, (220, 224, 230), True, a=.6)
    a0 = t * 20 if on else 0
    for i in range(3):
        c.save();c.translate(0,-.78);c.rotate(a0+i*TAU/3)
        P.curve([(.018,-.018),(.096,-.104),(.185,-.095),(.213,-.028),(.173,.014),
                 (.09,.025),(.022,.019)],(119,166,181),False)
        c.restore()
    for r in (.121,.202,.247): P.ell(0,-.78,r,r,None,(117,131,132))
    for i in range(12):
        a=i*TAU/12; P.line([(.038*math.cos(a),-.78+.038*math.sin(a)),
                             (.251*math.cos(a),-.78+.251*math.sin(a))],(154,167,165),.005)
    P.circ(0, -.78, .04, (90, 90, 96))

@prop("scarecrow", "หุ่นไล่กา", ["farm", "field", "creepy"], .8)
def _(c, P, t, k, **_):
    sw = math.sin(t * 1.1) * .02
    P.line([(0, 0), (0, -.85)], WOOD_D, .04); P.line([(-.4, -.62 + sw), (.4, -.62 - sw)], WOOD_D, .035)
    P.poly([(-.3, -.68), (.3, -.68), (.26, -.3), (-.26, -.3)], (150, 110, 70), shade=.4)
    for i in range(5):
        P.line([(-.42 + i * .02, -.62), (-.48 + i * .02, -.5)], (200, 180, 100), .01)
    P.circ(0, -.85, .13, (220, 200, 150))
    P.ell(0, -.97, .24, .05, (190, 164, 112)); P.curve([(-.14, -.97), (-.1, -1.08), (.1, -1.08), (.14, -.97)], (190, 164, 112))
    for s_ in (-1, 1):
        P.line([(s_ * .06 - .02, -.88), (s_ * .06 + .02, -.84)], INK, .012); P.line([(s_ * .06 + .02, -.88), (s_ * .06 - .02, -.84)], INK, .012)
from .set_dressings import dress

# Solid extents, not the catalog's framing ratios (which include air and light).
_EDGES = {
    "table_wood":(-.76,.81),"table_low":(-.91,.91),"chair_wood":(-.31,.33),
    "stool_plastic":(-.35,.46),"bench_bamboo":(-.98,.97),"cabinet":(-.36,.36),
    "wardrobe_mirror":(-.39,.39),"bed_wood":(-.99,.99),"mirror_round":(-.31,.31),
    "fan_stand":(-.27,.27),"altar_buddha":(-.56,.56),"spirit_house":(-.34,.32),
    "chedi_small":(-.26,.26),"grave_stone":(-.37,.37),"coffin_flowers":(-.99,.99),
    "well":(-.51,.51),"bucket":(-.31,.31),"rice_sack":(-.39,.39),"oxcart":(-.77,1.03),
    "scarecrow":(-.49,.43),"school_desk":(-.53,.59),"blackboard":(-.91,.91),
    "cardboard_box":(-.51,.51),"box_wood":(-.63,.63),"suitcase":(-.33,.33),
    "kitchen_stove_gas":(-.51,.51),"fire_pit":(-.54,.54),"rice_pot":(-.48,.48),
    "sticky_rice_basket":(-.27,.27),"water_jar":(-.45,.45),"bicycle":(-.88,.88),
    "motorbike":(-.78,.78),"tuk_tuk":(-.76,.73),"pickup_truck":(-.96,.97),
    "boat_wood":(-1.05,1.05),"door_wood":(-.56,.56),"door_slat_thai":(-.51,.51),
    "gate_iron":(-1.06,1.06),"fence_bamboo":(-1.03,1.03),"stairs_wood":(-.44,.52),
    "hospital_bed":(-.95,.91),"iv_stand":(-.22,.22),"mat_mattress":(-1.01,1.01),
    "mosquito_net":(-.89,.89),"tv_old":(-.51,.50),"radio_old":(-.56,.56),
    "lantern_paper":(-.36,.36),"oil_lamp":(-.28,.28),"candle_group":(-.47,.45),
    "basket_bamboo":(-.47,.47),"offering_tray":(-.41,.41),"rope_coil":(-.47,.71),
    "book":(-.71,.71),"broom":(-.19,.19),"bowl_rice":(-.51,.51),"trash_bin":(-.35,.35),
    "cup_glass":(-.26,.26),"notebook_old":(-.39,.41),"old_photo":(-.56,.56),
}
_REST = {
    ("school_desk","book"):(.12,-.618,.42),("cardboard_box","book"):(-.08,-.669,.40),
    ("bench_bamboo","cup_glass"):(-.56,-.43,.24),("bench_bamboo","radio_old"):(.46,-.43,.39),
    ("pickup_truck","rice_sack"):(-.47,-.49,.51),("pickup_truck","cardboard_box"):(-.47,-.49,.48),
    ("oxcart","basket_bamboo"):(-.09,-.60,.49),
}

def _prop_placement(base,accent,size,side):
    left,right=_EDGES[base.id]; al,ar=_EDGES[accent.id]
    ay=-.18 if base.id=="lantern_paper" else 0
    if (base.id,accent.id) in _REST:
        x,y,size=_REST[base.id,accent.id]
    else:
        gap=.046
        x=left-gap-ar*size if side<0 else right+gap-al*size
        y=0
    l=min(left,x+al*size);r=max(right,x+ar*size)
    center=(l+r)*.5
    return -center,ay,x-center,y,size,r-l+.04

dress(REG, [
    ("table_wood table_low chair_wood stool_plastic bench_bamboo", [("basket_bamboo",.47,-1),("water_jar",.69,1)]),
    ("cabinet wardrobe_mirror bed_wood mirror_round fan_stand", [("suitcase",.38,-1),("stool_plastic",.28,1)]),
    ("altar_buddha spirit_house chedi_small grave_stone coffin_flowers", [("offering_tray",.34,-1),("candle_group",.27,1)]),
    ("well bucket rice_sack oxcart scarecrow", [("rope_coil",.26,1),("basket_bamboo",.36,-1)]),
    ("school_desk blackboard cardboard_box box_wood suitcase", [("book",.36,1),("broom",.94,-1)]),
    ("kitchen_stove_gas fire_pit rice_pot sticky_rice_basket water_jar", [("bowl_rice",.29,-1),("bucket",.59,1)]),
    ("bicycle motorbike tuk_tuk pickup_truck boat_wood", [("rice_sack",.51,-1),("cardboard_box",.45,1)]),
    ("door_wood door_slat_thai gate_iron fence_bamboo stairs_wood", [("oil_lamp",.27,1),("trash_bin",.42,-1)]),
    ("hospital_bed iv_stand mat_mattress mosquito_net bench_bamboo", [("cup_glass",.23,-1),("radio_old",.40,1)]),
    ("tv_old radio_old lantern_paper oil_lamp candle_group", [("notebook_old",.36,-1),("old_photo",.31,1)]),
], placement=_prop_placement)
from .story_worlds import WORLDS
from .world_art import object_art

def _world_prop(world,key,label,col,version,thai):
    stem = key if key.startswith(world+"_") else f"{world}_{key}"
    @prop(f"{stem}_{version}",f"{label} — {thai}",[world,key,version],1.4)
    def paint(c,P,t,k,**kw):
        if version=="field":object_art(P,key,col,t);return
        if version=="exhibit":
            box(P,-.46,0,0,.84,.22,.15,(100,85,69));base=-.16
        elif version=="packed":
            box(P,-.53,0,0,.97,.19,.10,(125,95,69))
            P.rect(-.49,-.71,.93,.61,(151,130,98));P.rect(-.44,-.65,.83,.49,(202,191,157));base=-.115
        elif version=="logged":
            P.poly([(-.53,0),(.49,0),(.45,-.80),(-.49,-.80)],(218,207,175))
            P.rect(-.13,-.85,.25,.085,(97,97,90));base=-.15
            for j in range(2):P.line([(-.36,-.09+j*.034),(.32,-.09+j*.034)],col,.009)
        else:
            P.line([(-.43,0),(-.35,-.64),(.36,-.64),(.43,0)],(106,85,66),.033)
            P.rect(-.45,-.74,.90,.66,(223,215,191));P.rect(-.45,-.74,.90,.074,col);base=-.13
        c.save();c.translate(0,base);sc=.84 if version=="exhibit" else .62
        c.scale(sc,sc);object_art(P,key,col,t);c.restore()

for world,(theme,col,keys,labels,*_) in WORLDS.items():
    for key,label in zip(keys.split(),labels.split()):
        themed = key.startswith(world+"_")
        for version,thai in (("field","ชิ้นเดี่ยว"),("exhibit","บนแท่นจัดแสดง"),("packed","กล่องบุรอง"),
                             ("logged","บัตรบันทึกหลักฐาน"),("diagram","ป้ายสาธิต")):
            _world_prop(world,key,label+theme if themed else label,col,version,thai)
from . import field_instruments as instruments
from .hero_pack import TEAMS

def _instrument(team,kind,part,label,version,thai):
    @prop(f"{team}_{kind}_{version}",f"{label} — {thai}",[team,kind,version,"instrument"],1.45)
    def paint(c,p,t,k,**kw):
        instruments.display(c,p,team,part,version,t)

for team,(_,_,i,j) in TEAMS.items():
    key,main,accessory=instruments.TOOLS[i*5+j]
    for kind,part,label in (("core",False,main),("relay",True,accessory)):
        for version,thai in (("field","พร้อมใช้"),("exhibit","บนขาตั้ง"),("packed","เก็บเดินทาง"),
                             ("logged","ติดป้ายทะเบียน"),("diagram","เทียบชิ้นส่วน")):
            _instrument(team,kind,part,label,version,thai)
from .folio_objects import install as _install_folio
_install_folio(prop)
from .city_life_props import install as _install_city_life
_install_city_life(prop)
from .exp_props import install as _install_exp
_install_exp(prop)
REG_COUNT = len(REG)
