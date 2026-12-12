# -*- coding: utf-8 -*-
"""100 scenery pieces: trees, plants, buildings, terrain, sky objects, water, urban parts.

REG.draw(ctx, id, x, y_ground, h, t=t, k=k, flip=False, **options)
Same unit space as props: bottom-centre at (0,0), top at y=-1.
`silhouette=(r,g,b)` turns any piece into a flat silhouette (good for far layers / night).
`seed=n` varies random details. Most plants sway with t.
"""
import math, random
import cairo
from . import built_scenery
from .core import *

from .studio_art import StudioPen

REG = Registry()

class SilPen(Pen):
    """Pen that paints everything in one colour (for distant / backlit layers)."""
    def __init__(self, ctx, k, col, ol=.0):
        super().__init__(ctx, k, ol)
        self.sil = col
    def col(self, c):
        return lit(self.sil, self.k)
    def _finish(self, fill, outline, a, shade_amt):
        c = self.c
        if fill is not None:
            src(c, lit(self.sil, self.k), a); c.fill()
        else:
            c.new_path()
    def line(self, pts, colr, w, a=1.0, smooth_=False):
        (smooth_line if smooth_ else round_line)(self.c, pts, lit(self.sil, self.k), w, a)
    def taper(self, pts, w0, w1, fill, a=1.0, outline=False):
        taper(self.c, pts, w0, w1, lit(self.sil, self.k), a)

def scene(id, th, tags, aspect=1.0):
    def deco(fn):
        detailed = len(REG) >= 499
        def wrap(c, x, y, h, t=0.0, k=(1, 1, 1), flip=False, silhouette=None, seed=0, **kw):
            asset_frame(c, x, y, h, flip)
            P = SilPen(c, k, silhouette) if silhouette else StudioPen(c, k, ol=.009) if detailed else ObjectPen(c, k, ol=.005)
            fn(c, P, t, k, seed=seed, **kw)
            c.restore()
        REG.add(id, th, tags, wrap, aspect=aspect)
        return fn
    return deco

LEAF = (60, 110, 60); LEAF_D = (36, 74, 44); LEAF_L = (110, 160, 80)
BARK = (96, 70, 52); BARK_D = (60, 44, 34)

def speckle_blob(c, P, cx, cy, rx, ry, col, seed, n=40, spec=None):
    r = random.Random(seed)
    edge=[]
    for i in range(48):
        a=i*TAU/48
        radius=.98+.065*math.sin(7*a+seed)+.045*math.sin(13*a)+r.uniform(-.037,.037)
        edge.append((cx+math.cos(a)*rx*radius,cy+math.sin(a)*ry*radius))
    P.curve(edge,col,False,shade=.95)
    if isinstance(P, SilPen):
        return
    hl = spec or mix(col, (230, 240, 180), .3)
    for j in range(14):
        a=r.uniform(0,TAU); d=r.uniform(.2,.76)
        x=cx+math.cos(a)*rx*d; y=cy+math.sin(a)*ry*d
        tint=mix(col,(183,195,112),.43) if x < cx and y < cy else shade(col,.61)
        for q in range(3):
            fill_ellipse(c,x+rx*q*.084,y+ry*math.sin(q*2+j)*.06,
                         rx*r.uniform(.09,.16),ry*r.uniform(.055,.11),P.col(tint),.48)
    for i in range(n):
        a = r.uniform(0, TAU); d = r.uniform(0, .85)
        x = cx + math.cos(a) * rx * d; y = cy + math.sin(a) * ry * d
        size = rx*r.uniform(.055,.14)
        for side in (-1,1):
            rise = ry*r.uniform(.04,.12)
            c.move_to(x,y); c.rel_curve_to(side*size*.15,-rise,side*size*.7,-rise,side*size,-rise*.80)
            c.curve_to(x+side*size*.75,y,x+side*size*.33,y+rise*.15,x,y)
            src(c,lit(hl if x-cx + y-cy < 0 else shade(col,.58),P.k),r.uniform(.48,.78)); c.fill()

def trunk(c, P, x, top, w, col=BARK, flare=1.6, lean=0.0, outline=True):
    c.move_to(x - w / 2 + lean, top)
    c.curve_to(x - w / 2, top * .4, x - w * .5, -w * .8, x - w * flare, 0)
    c.line_to(x + w * flare, 0)
    c.curve_to(x + w * .5, -w * .8, x + w / 2, top * .4, x + w / 2 + lean, top)
    c.close_path(); P._finish(col, outline, 1, .3)
    if not isinstance(P,SilPen):
        for i in range(-3,4):
            u=i/8
            P.line([(x+lean+w*u,top* .96),(x+w*u*.72,top*.52),
                    (x+w*u,top*.17),(x+w*u*flare*1.8,-.01)],
                   mix(col,(225,181,122),.37) if i%2 else shade(col,.52),w*.036,.82,True)

# ================================================================ trees (22)
def round_tree(c, P, t, seed, col, crowns=5, tw=.1, ch=(.25, .22)):
    r = random.Random(seed)
    sw = math.sin(t * .8 + seed) * .01
    trunk(c, P, 0, -.55, tw, BARK)
    for side in (-1,1):
        P.taper([(0,-.26),(side*.046,-.40),(side*.16,-.52),(side*.22,-.65)],
                tw*.71,tw*.13,BARK)
    for i in range(crowns):
        a = i / crowns * TAU
        speckle_blob(c, P, math.cos(a) * .2 + sw, -.68 + math.sin(a) * .14, ch[0], ch[1], shade(col, r.uniform(.85, 1.05)), seed + i)
    speckle_blob(c, P, sw, -.75, ch[0] * 1.1, ch[1] * 1.1, col, seed + 99)

@scene("tree_round", "ต้นไม้พุ่มกลม", ["tree", "outdoor"], .8)
def _(c, P, t, k, seed=0, **_): round_tree(c, P, t, seed, LEAF)
@scene("tree_round_light", "ต้นไม้พุ่มเขียวอ่อน", ["tree", "outdoor"], .8)
def _(c, P, t, k, seed=0, **_): round_tree(c, P, t, seed + 3, LEAF_L)
@scene("tree_dark", "ต้นไม้ทึบมืด", ["tree", "night", "forest"], .8)
def _(c, P, t, k, seed=0, **_): round_tree(c, P, t, seed + 5, (30, 50, 40))
@scene("tree_mango", "ต้นมะม่วง", ["tree", "village", "thai"], .9)
def _(c, P, t, k, seed=0, fruit=True, **_):
    round_tree(c, P, t, seed + 7, (50, 96, 50), 7, .12, (.3, .24))
    if fruit and not isinstance(P, SilPen):
        r = random.Random(seed)
        for i in range(8):
            P.ell(r.uniform(-.35, .35), r.uniform(-.8, -.55), .03, .04, (200, 190, 60))

@scene("tree_banyan", "ต้นไทร/ต้นโพธิ์ใหญ่ (ผูกผ้า)", ["tree", "spiritual", "thai", "big"], 1.3)
def _(c, P, t, k, seed=0, cloth=True, **_):
    r = random.Random(seed + 11)
    trunk(c, P, 0, -.76, .21, BARK_D, 1.5)
    for x,y in ((-.55,-.72),(.48,-.74),(-.23,-.89),(.17,-.88)):
        P.taper([(0,-.39),(x*.28,-.58),(x*.73,y+.043),(x,y)],.13,.024,BARK_D)
        for j in range(3):
            u=.66+j*.13; xx=x*u
            top=y+.072*(1-u); end=r.uniform(-.34,-.032)
            P.taper([(xx,top),(xx+.011,top*.67+end*.33),(xx-.014,end)],.014,.003,BARK)
    for i in range(9):
        a = i / 9 * math.pi
        speckle_blob(c, P, -math.cos(a) * .48, -.72 - math.sin(a) * .16, .24, .17, shade(LEAF_D, r.uniform(.85, 1.1)), seed + i)
    if cloth and not isinstance(P, SilPen):
        for i, colr in enumerate(((200, 50, 60), (230, 200, 70), (70, 120, 180), (220, 120, 160))):
            y = -.32 + i * .035
            P.line([(-.10,y),(-.022,y+.012),(.10,y-.006)],colr,.026,smooth_=True)

@scene("tree_coconut", "ต้นมะพร้าว", ["tree", "beach", "tropical"], .6)
def _(c, P, t, k, seed=0, lean=.15, **_):
    sw = math.sin(t * .9 + seed) * .02
    top = (lean + sw, -.85)
    P.line([(0, 0), (lean * .5, -.45), top], BARK, .045, smooth_=True)
    for i in range(7):
        a = -math.pi / 2 + (i - 3) * .55
        ln = .35
        pts = [top, (top[0] + math.cos(a) * ln * .5, top[1] + math.sin(a) * ln * .3 - .02), (top[0] + math.cos(a) * ln, top[1] + math.sin(a) * ln * .2 + .12 + sw)]
        P.line(pts,LEAF,.011,smooth_=True)
        for j in range(1,14):
            u=j/14;v=1-u
            xx=v*v*top[0]+2*v*u*pts[1][0]+u*u*pts[2][0]
            yy=v*v*top[1]+2*v*u*pts[1][1]+u*u*pts[2][1]
            drop=.024+.063*math.sin(u*math.pi)
            for side in (-1,1):
                P.taper([(xx,yy),(xx+side*.018,yy+drop*.39),(xx+side*.031+.019*math.cos(a),yy+drop)],
                        .013,.001,shade(LEAF,.88+.18*(side+1)))
    for i in range(3):
        P.circ(top[0] - .03 + i * .03, top[1] + .04, .03, (110, 90, 40))

@scene("tree_sugar_palm", "ต้นตาล", ["tree", "field", "thai"], .5)
def _(c, P, t, k, seed=0, **_):
    sw = math.sin(t * .7 + seed) * .01
    top = (sw, -.82)
    P.line([(0, 0), (sw * .5, -.4), top], BARK_D, .03, smooth_=True)
    for i in range(15):
        a = -math.pi / 2 + (i - 7) * .2
        ex, ey = top[0] + math.cos(a) * .2, top[1] + math.sin(a) * .15 + .04
        P.poly([top, (ex + math.cos(a + 1.57) * .06, ey + math.sin(a + 1.57) * .04), (ex + math.cos(a - 1.57) * .06, ey + math.sin(a - 1.57) * .04)], LEAF_D, False)
    for i in range(6):
        a = math.pi / 2 + (i - 2.5) * .35
        P.poly([top, (top[0] + math.cos(a) * .16, top[1] + math.sin(a) * .12), (top[0] + math.cos(a + .3) * .13, top[1] + math.sin(a + .3) * .1)], (110, 96, 60), False)

@scene("tree_bamboo", "กอไผ่", ["tree", "forest", "thai"], .8)
def _(c, P, t, k, seed=0, **_):
    r = random.Random(seed + 13)
    for i in range(7):
        x = r.uniform(-.3, .3); lean = r.uniform(-.25, .25); sw = math.sin(t * 1.1 + i) * .02
        pts = [(x, 0), (x + lean * .4, -.5), (x + lean + sw, -1.0)]
        P.line(pts, (120, 150, 70), .03, smooth_=True)
        for j in range(1, 6):
            u = j / 6
            px, py = x + (lean + sw) * u ** 1.4, -u
            P.line([(px - .02, py), (px + .02, py)], (90, 110, 50), .008)
            if j > 2:
                for d in (-1, 1):
                    P.taper([(px, py), (px + d * .09, py - .02), (px + d * .15, py + .03)], .025, .005, (100, 150, 70))
                    for n in range(3):
                        xx=px+d*(.044+n*.04)
                        P.poly([(xx,py-.007),(xx+d*.016,py-.029),(xx+d*.061,py-.046),
                                (xx+d*.029,py-.013)],(80,127,66),False)

@scene("banana_plant", "ต้นกล้วย", ["tree", "village", "thai", "horror"], .9)
def _(c, P, t, k, seed=0, dry=True, **_):
    rng=random.Random(seed+17)
    # Nested sheaths, not a woody trunk. Leave gaps between the leaf stalks.
    P.curve([(-.081,0),(-.063,-.20),(-.079,-.42),(-.114,-.64),(-.030,-.58),
             (.006,-.43),(.020,-.23),(.039,-.009)],(126,140,83),False)
    for i in range(5):
        x=-.067+i*.019
        P.taper([(x,-.008),(x+.002,-.19),(x-.019,-.38),(x-.056+i*.017,-.57-i*.017)],
                .016,.004,[(157,155,94),(99,118,71),(180,164,101)][i%3])
    if dry:
        P.curve([(-.065,-.41),(-.108,-.32),(-.132,-.19),(-.114,-.14),(-.12,-.08),
                 (-.086,-.163),(-.082,-.25)],(161,125,76),False)
    for i,(dx,dy,arch,width) in enumerate([
            (-.20,-.24,.17,.049),(.16,-.33,.12,.044),(-.45,-.11,.24,.081),
            (.51,.045,.21,.093),(-.37,.19,.12,.058),(.31,.15,.145,.082)]):
        sx=-.069+i*.011; sy=-.635+i*.031
        sway=.021*math.sin(t*.91+seed*.3+i)
        def point(u,side=0):
            v=max(0,(u-.20)/.80)
            breadth=width*math.sin(math.pi*min(v,1))**.67
            return (sx+dx*u+side*breadth*.27,
                    sy+dy*u-arch*math.sin(math.pi*u)+sway*u*u+side*breadth)
        base=shade((78,133,77),rng.uniform(.81,1.17))
        P.taper([(sx+.015,sy+.135)]+[point(u) for u in (0,.12,.23,.34)],.019,.008,(135,152,86))
        for side in (-1,1):
            rim=[point(.20)]
            breaks=rng.sample(range(7,19),3)
            for j in range(5,21):
                u=j/20;rim.append(point(u,side))
                if j in breaks:
                    rim.extend([point(u-.044,side*.13),point(u+.016,side*.91)])
            P.poly(rim+[point(j/20) for j in range(20,3,-1)],shade(base,1.14 if side<0 else .84),False)
            for j in range(5,18,2):
                u=j/20
                P.line([point(u),point(u+.035,side*.50),point(u+.069,side*.89)],
                       mix(base,(175,182,108),.44),.0023,.76,True)
        P.taper([point(j/14) for j in range(15)],.010,.001,(164,171,100))
    # A rolled spear and a hanging inflorescence give distinct vertical landmarks.
    P.curve([(-.05,-.60),(-.072,-.78),(-.061,-.978),(-.042,-.905),(-.029,-.77)],(140,164,87),False)
    P.line([(-.025,-.54),(.10,-.60),(.181,-.53),(.19,-.412)],(111,132,72),.013,smooth_=True)
    for row in range(3):
        for j in range(4):
            x=.164+j*.013;y=-.526+row*.032
            P.curve([(x,y),(x-.009,y+.032),(x+.013,y+.039),(x+.028,y+.014),
                     (x+.012,y+.021)],shade((142,157,70),.9+.07*j),False)
    P.curve([(.186,-.421),(.163,-.392),(.171,-.354),(.198,-.32),(.214,-.377),(.206,-.413)],
            (138,67,78),False)
    P.taper([(.176,-.40),(.178,-.375),(.196,-.342)],.008,.001,(194,116,107))

@scene("tree_dead", "ต้นไม้ตาย กิ่งแห้ง", ["tree", "horror", "night"], .8)
def _(c, P, t, k, seed=0, **_):
    r = random.Random(seed + 19)
    trunk(c, P, 0, -.5, .1, (70, 60, 56), 1.4)
    def branch(x, y, a, ln, w, d):
        if d == 0 or ln < .04:
            return
        ex, ey = x + math.cos(a) * ln, y + math.sin(a) * ln
        P.line([(x, y), (ex, ey)], (70, 60, 56), w)
        for s_ in (-1, 1):
            branch(ex, ey, a + s_ * r.uniform(.3, .7), ln * r.uniform(.55, .75), w * .65, d - 1)
    branch(0, -.48, -math.pi / 2, .25, .05, 5)

@scene("tree_pine", "ต้นสน", ["tree", "mountain", "cold"], .5)
def _(c, P, t, k, seed=0, **_):
    r=random.Random(seed+43)
    trunk(c,P,0,-.96,.037,BARK)
    for j in range(10):
        y=-.22-j*.077;w=.321*(1-j/11)**.76
        for side in (-1,1):
            tip=w*r.uniform(.83,1.09); rise=r.uniform(.02,.048)
            pts=[(0,y-.071),(side*.34*tip,y-.032),(side*.77*tip,y+.011),(side*tip,y-rise)]
            for i in range(11,0,-1):
                u=i/12
                pts.extend([(side*tip*u,y+.019+.039*math.sin(math.pi*u)),
                            (side*tip*(u-.034),y+.043+.042*math.sin(math.pi*u))])
            P.poly(pts,shade((55,91,73),r.uniform(.84,1.23)),False)
            for i in range(4):
                u=(i+1)/5
                P.taper([(side*tip*u,y-.025*(1-u)),(side*tip*(u+.10),y+.009),
                         (side*tip*(u+.16),y-.016)],.009,.001,(97,127,92))

@scene("tree_rain", "ต้นจามจุรี (ร่มใหญ่)", ["tree", "school", "park"], 1.6)
def _(c, P, t, k, seed=0, **_):
    trunk(c, P, 0, -.45, .12, BARK, 1.6)
    for i,(x,y) in enumerate(((-.63,-.67),(.56,-.73),(-.36,-.81),(.22,-.85),(-.09,-.90))):
        bend=(x*.36,-.56-.023*(i%3))
        P.taper([(0,-.35),bend,(x*.78,y+.066),(x,y)],.085,.018,BARK)
        for j in (-1,1):
            tx=x+j*.072+math.sin(t*.6+i)*.008
            P.taper([(x*.72,y+.08),(x,y+.025),(tx,y-.035)],.029,.005,BARK)
            speckle_blob(c,P,tx,y-.04,.15+.035*(i%2),.118,shade(LEAF,.87+.045*i+.045*j),seed+3*i+j)

@scene("tree_frangipani", "ต้นลีลาวดี", ["tree", "temple", "garden"], .8)
def _(c, P, t, k, seed=0, **_):
    r = random.Random(seed + 23)
    bark=(137,128,110)
    trunk(c,P,0,-.44,.077,bark,1.55,lean=.028)
    for i,(x,y) in enumerate(((-.31,-.67),(.29,-.72),(-.08,-.83),(.10,-.79))):
        P.taper([(.009,-.29),(x*.42,-.48),(x*.83,-.55),(x,y)],.064,.023,bark)
        for j in range(7):
            a=-2.99+j*.46+r.uniform(-.13,.13)+.043*math.sin(t+i)
            dx,dy=math.cos(a)*.142,math.sin(a)*.142
            P.curve([(x,y),(x+dx*.48-dy*.15,y+dy*.48+dx*.15),(x+dx,y+dy),
                     (x+dx*.56+dy*.14,y+dy*.56-dx*.14)],shade(LEAF,.83+.05*j),False)
        for j in range(3):
            xx=x+.039*math.cos(j*2.4); yy=y-.035+.025*math.sin(j*2.4)
            P.line([(x,y),(xx,yy)],LEAF,.006)
            for p in range(5):
                a=p*TAU/5+.31*j
                c.save();c.translate(xx,yy);c.rotate(a)
                P.curve([(0,0),(-.013,-.015),(-.005,-.029),(.009,-.026),(.011,-.011)],(249,241,211),False)
                c.restore()
            P.circ(xx,yy,.005,(228,178,76),False)

@scene("tree_tamarind", "ต้นมะขาม (กิ่งยาว)", ["tree", "village"], 1.2)
def _(c, P, t, k, seed=0, **_):
    rng=random.Random(seed+38)
    bark=(93,78,61)
    P.curve([(-.12,-.002),(-.068,-.073),(-.058,-.26),(-.095,-.414),(-.072,-.55),
             (-.03,-.48),(.008,-.54),(.061,-.51),(.024,-.355),(.035,-.217),
             (.022,-.064),(.087,-.008),(.021,-.016),(-.022,-.006)],bark,False)
    for j in range(6):
        x=-.049+j*.012
        P.taper([(x-.023,-.026),(x+.005,-.14),(x+.005,-.29),(x-.028,-.411)],
                .008,.003,shade(bark,.72+.13*(j%3)))
    shoots=[]
    for i,(bx,by,ex,ey) in enumerate([(-.045,-.36,-.426,-.59),(-.039,-.43,-.30,-.78),
            (-.038,-.45,-.092,-.835),(.004,-.382,.232,-.763),(.003,-.32,.416,-.604)]):
        mid=((bx+ex)*.5,by+(ey-by)*.66+.037*(i%2))
        P.taper([(bx,by),mid,(ex*.90,ey+.016),(ex,ey)],.067-i%3*.006,.009,bark)
        for j in range(5):
            u=.32+j*.153
            x=bx+(ex-bx)*u; y=by+(ey-by)*u
            xx=x+rng.uniform(-.098,.098); yy=y-rng.uniform(.055,.14)
            P.taper([(x,y),((x+xx)*.5,y-.025),(xx,yy)],.022,.003,bark)
            shoots.append((xx,yy))
    for i,(x,y) in enumerate(sorted(shoots,key=lambda q:q[1])):
        sw=.007*math.sin(t*.75+i+seed)
        speckle_blob(c,P,x+sw,y,rng.uniform(.094,.148),rng.uniform(.077,.125),
                     shade((79,111,58),.79+.29*rng.random()),seed+3*i,10)
        for j in range(3):
            bx=x+sw+rng.uniform(-.073,.073); by=y+rng.uniform(-.039,.068)
            sign=rng.choice((-1,1));dx=sign*rng.uniform(.035,.082)
            P.line([(bx,by),(bx+dx*.54,by+.023),(bx+dx,by+.071)],(105,121,68),.003, smooth_=True)
            for n in range(1,6):
                u=n/6;lx=bx+dx*u;ly=by+.071*u**1.4
                for d in (-1,1):
                    P.curve([(lx,ly),(lx+d*.012,ly-.009),(lx+d*.021,ly-.008),
                             (lx+d*.014,ly+.002)],(130,149,81) if j%2 else (95,129,69),False)
    for x,y in (shoots[2],shoots[21]):
        P.line([(x,y+.05),(x+.012,y+.096)],bark,.004)
        P.curve([(x+.012,y+.092),(x+.028,y+.102),(x+.036,y+.13),(x+.026,y+.153),
                 (x+.008,y+.164),(x+.014,y+.138),(x+.011,y+.12)],(155,112,69),False)

@scene("bush", "พุ่มไม้เตี้ย", ["plant", "outdoor"], 1.6)
def _(c, P, t, k, seed=0, col=LEAF, **_):
    for i in range(4):
        speckle_blob(c, P, -.4 + i * .27, -.4 - (i % 2) * .1, .3, .4, shade(col, .9 + i * .04), seed + i)
    if not isinstance(P, SilPen):
        rng = random.Random(seed + 19)
        for i in range(27):
            x = -.4 + (i % 4) * .27 + rng.uniform(-.13,.13)
            y = -.48 - (i % 4 % 2) * .1 + rng.uniform(-.15,.15)
            dx = rng.choice((-.055,.055))
            P.curve([(x,y),(x+dx*.35,y-.032),(x+dx,y-.043),(x+dx*.72,y-.012)],
                    shade(col,rng.uniform(1.12,1.35)),False)

@scene("bush_flower", "พุ่มดอกไม้", ["plant", "garden"], 1.6)
def _(c, P, t, k, seed=0, flower=(220, 80, 120), **_):
    for i in range(4):
        speckle_blob(c, P, -.4 + i * .27, -.4 - (i % 2) * .1, .3, .4, shade(LEAF, .9 + i * .04), seed + i)
    if not isinstance(P, SilPen):
        r = random.Random(seed + 29)
        for i in range(16):
            P.circ(r.uniform(-.6, .6), r.uniform(-.75, -.2), .04, flower)

@scene("grass_tall", "หญ้าสูง/กกริมน้ำ", ["plant", "field", "pond"], 2.0)
def _(c, P, t, k, seed=0, col=(110, 140, 70), **_):
    r = random.Random(seed + 31)
    for i in range(60):
        x = r.uniform(-1, 1); h = r.uniform(.4, 1.0); sw = math.sin(t * 1.3 + x * 3) * .05 * h
        ex=x+sw+r.uniform(-.11,.11)
        P.taper([(x,0),(x+sw*.46,-h*.51),(ex,-h)],.018,.001,shade(col,r.uniform(.75,1.14)))
        if i%6==0:
            P.taper([(ex,-h+.067),(ex+.009,-h+.026),(ex+.008,-h-.031)],.022,.004,(155,129,82))

@scene("rice_plants", "ต้นข้าว (แปลงนา)", ["plant", "field", "farm", "thai"], 3.0)
def _(c, P, t, k, seed=0, gold=False, **_):
    col = (200, 180, 80) if gold else (110, 170, 70)
    r = random.Random(seed + 37)
    for row in reversed(range(4)):
        y = -.05 - row * .25
        for i in range(22):
            x = -1 + i * .095 + (row % 2) * .045
            for d in (-1, 0, 1):
                sw = math.sin(t * 1.2 + x * 2) * .03
                P.taper([(x,y+.05),(x+d*.031+sw*.4,y-.146),(x+d*.073+sw,y-.221-.025*(i%3))],
                        .016,.001,shade(col,.82+(3-row)*.047+d*.045))
            if gold:
                P.ell(x + .04, y - .22, .015, .04, (220, 190, 80))

@scene("flower_lotus", "ดอกบัว", ["plant", "pond", "temple", "thai"], 1.0)
def _(c, P, t, k, seed=0, **_):
    P.ell(-.3, -.03, .3, .06, (60, 120, 70)); P.ell(.35, -.02, .25, .05, (70, 130, 80))
    P.taper([(0,-.02),(-.012,-.22),(0,-.419)],.019,.012,(80,120,70))
    P.curve([(-.058,-.444),(0,-.392),(.056,-.445),(0,-.425)],(85,132,78),False)
    for i, a in enumerate((-.7, -.35, 0, .35, .7)):
        c.save(); c.translate(0, -.4); c.rotate(a)
        P.curve([(0, 0), (-.07, -.15), (0, -.32), (.07, -.15)], (240, 170, 190) if i % 2 else (250, 200, 210))
        c.restore()

@scene("flower_pot", "กระถางต้นไม้", ["plant", "house"], .7)
def _(c, P, t, k, seed=0, **_):
    for i in range(6):
        a = -math.pi / 2 + (i - 2.5) * .35
        P.taper([(0, -.4), (math.cos(a) * .25, -.4 + math.sin(a) * .45)], .08, .01, LEAF)
    P.poly([(-.25, -.42), (.25, -.42), (.18, 0), (-.18, 0)], (170, 96, 60), True, shade=.5)
    P.rect(-.28, -.46, .56, .06, (150, 84, 52))

@scene("cactus_succulent", "กระบองเพชร", ["plant", "desert"], .6)
def _(c, P, t, k, seed=0, **_):
    for side,y,h in ((-1,-.29,.20),(1,-.44,.25)):
        x=side*.205
        P.line([(side*.042,y),(side*.135,y+.012),(x,y-.036),(x,y-h)],(75,128,84),.077,smooth_=True)
        P.line([(side*.067,y-.006),(side*.15,y),(x-.009,y-.047),(x-.009,y-h)],(137,165,102),.009,smooth_=True)
    P.curve([(-.073,-.015),(-.074,-.70),(-.055,-.785),(.006,-.816),(.058,-.78),
             (.079,-.66),(.073,-.016),(0,0)],(84,137,89),True,tension=.42)
    for i in (-1,0,1):
        x=.037*i
        P.line([(x,-.016),(x*1.08,-.40),(x,-.72),(x*.56,-.784)],(133,163,103),.008,smooth_=True)
        for j in range(9):
            y=-.06-j*.079+i*.012
            P.line([(x-.008,y-.009),(x,y),(x+.012,y-.005)],(222,208,157),.003)

@scene("vines_hanging", "เถาวัลย์ห้อย", ["plant", "forest", "horror"], .8)
def _(c, P, t, k, seed=0, **_):
    r = random.Random(seed + 41)
    for i in range(6):
        x = r.uniform(-.35, .35); ln = r.uniform(.5, 1.0); sw = math.sin(t * .8 + i) * .03
        pts = [(x, -1.0), (x + sw * .5, -1.0 + ln * .5), (x + sw, -1.0 + ln)]
        P.line(pts, (60, 90, 50), .012, smooth_=True)
        for j in range(5):
            u = (j + 1) / 6
            P.ell(x + sw * u + .025, -1.0 + ln * u, .03, .015, LEAF)

# ================================================================ buildings (24)
def stilt_house(c, P, w=1.0, lit_win=True, door_open=0.0, tone=1.0, seed=0, t=0.0):
    hh = .42; st = .28; roof = .3; x = -.5
    gy = 0; wall_y = gy - st - hh
    for i in range(5):
        px = x + .04 + i * (w - .08) / 4
        P.rect(px - .012, gy - st - .01, .024, st + .01, (40, 32, 30))
    P.rect(x, wall_y, w, hh, (110, 80, 62), True, shade=.4)
    if not isinstance(P, SilPen):
        for i in range(int(w / .035)):
            P.line([(x + i * .035, wall_y), (x + i * .035, wall_y + hh)], (84, 60, 48), .004)
    P.rect(x - .02, gy - st - .03, w + .04, .03, (60, 46, 40))
    P.poly([(x - .12, wall_y + .02), (x + .22, wall_y - roof), (x + .78, wall_y - roof), (x + 1.12, wall_y + .02)], (70, 50, 46), True, shade=.4)
    for wx in (x + .18, x + .62):
        ww, wh = .16, hh * .36; wy = wall_y + hh * .3
        if lit_win:
            glow(P.c, wx + ww / 2, wy + wh / 2, ww * 1.6, (255, 180, 90), .35)
        P.rect(wx, wy, ww, wh, (255, 204, 120) if lit_win else (30, 24, 22), True)
        P.line([(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], (90, 60, 40), .006)
    P.rect(x + .42, wall_y + hh * .25, .14, hh * .75, (30, 22, 20) if door_open else (90, 62, 46), True)
    lx = x + .9
    for d in (0, .04):
        P.line([(lx + d, gy - st), (lx + d + .1, gy)], (90, 66, 50), .01)
    for i in range(1, 6):
        u = i / 6
        P.line([(lx + .1 * u, gy - st + st * u), (lx + .04 + .1 * u, gy - st + st * u)], (90, 66, 50), .008)

@scene("house_stilt", "บ้านไม้ใต้ถุนสูง (ไฟเปิด)", ["building", "village", "thai", "house"], 1.5)
def _(c, P, t, k, seed=0, lit_=True, **_): stilt_house(c, P, lit_win=lit_, t=t)
@scene("house_stilt_dark", "บ้านไม้ใต้ถุนสูง (มืด)", ["building", "village", "thai", "night"], 1.5)
def _(c, P, t, k, seed=0, **_): stilt_house(c, P, lit_win=False, t=t)

@scene("house_thai_traditional", "เรือนไทยหลังคาจั่วสูง", ["building", "thai", "traditional"], 1.2)
def _(c, P, t, k, seed=0, **_):
    for i in range(4):
        P.rect(-.42 + i * .27, -.25, .04, .25, (60, 44, 34))
    P.rect(-.45, -.55, .9, .3, (150, 100, 60), True, shade=.4)
    for i in range(10):
        P.line([(-.45 + i * .09, -.55), (-.45 + i * .09, -.25)], (110, 74, 44), .006)
    P.poly([(-.55, -.53), (-.2, -1.0), (.2, -1.0), (.55, -.53)], (130, 60, 40), True, shade=.4)
    for s_ in (-1, 1):
        P.taper([(s_ * .2, -1.0), (s_ * .25, -1.04), (s_ * .3, -1.0)], .03, .01, (220, 180, 80))
    P.rect(-.1, -.5, .2, .25, (60, 40, 30))

scene("house_concrete", "บ้านปูนชั้นเดียว", ["building", "city", "house"], 1.5)(built_scenery.house_concrete)

scene("shophouse", "ตึกแถว", ["building", "city", "thai"], 1.3)(built_scenery.shophouse)

scene("temple_hall", "โบสถ์/วิหาร", ["building", "temple", "thai"], 1.3)(built_scenery.temple_hall)

scene("chedi", "เจดีย์", ["building", "temple", "thai"], .6)(built_scenery.chedi)

scene("pagoda_gold", "เจดีย์ทอง", ["building", "temple", "thai"], .6)(built_scenery.pagoda_gold)

scene("sala", "ศาลาไม้", ["building", "temple", "village"], 1.3)(built_scenery.sala)

scene("school_building", "อาคารเรียน", ["building", "school"], 1.8)(built_scenery.school_building)

scene("hospital_building", "โรงพยาบาล", ["building", "hospital"], 1.4)(built_scenery.hospital_building)

scene("condo_tower", "ตึกสูง/คอนโด", ["building", "city"], .5)(built_scenery.condo_tower)

scene("shack", "เพิงไม้/กระท่อม", ["building", "field", "village"], 1.2)(built_scenery.shack)

scene("hut_field", "ห้างนา (ขนำ)", ["building", "field", "thai"], 1.0)(built_scenery.hut_field)

scene("hunting_stand", "ห้างนั่งยามบนต้นไม้", ["building", "forest", "night"], .7)(built_scenery.hunting_stand)

scene("market_stall", "แผงลอยตลาด", ["building", "market", "thai"], 1.3)(built_scenery.market_stall)

scene("noodle_cart", "รถเข็นก๋วยเตี๋ยว", ["building", "street", "food", "thai"], 1.1)(built_scenery.noodle_cart)

scene("bus_stop", "ป้ายรถเมล์", ["building", "city"], 1.2)(built_scenery.bus_stop)

scene("gas_station", "ปั๊มน้ำมัน", ["building", "road"], 1.4)(built_scenery.gas_station)

scene("bridge_wood", "สะพานไม้", ["building", "river", "village"], 2.4)(built_scenery.bridge_wood)

scene("pier", "ท่าน้ำ", ["building", "river"], 2.0)(built_scenery.pier)

scene("water_tower", "หอถังน้ำ", ["building", "village"], .6)(built_scenery.water_tower)

scene("electric_pole", "เสาไฟฟ้า สายไฟ", ["building", "road", "thai"], .6)(built_scenery.electric_pole)

scene("wall_brick", "กำแพงอิฐ", ["building", "wall"], 2.5)(built_scenery.wall_brick)

scene("wall_cemetery", "กำแพงป่าช้า", ["building", "cemetery", "horror"], 2.5)(built_scenery.wall_cemetery)

scene("cemetery_gate", "ประตูป่าช้า", ["building", "cemetery", "horror"], 1.0)(built_scenery.cemetery_gate)

# ================================================================ terrain / rocks (14)
scene("rock", "ก้อนหิน", ["terrain", "outdoor"], 1.4)(built_scenery.rock)

scene("rocks_small", "หินก้อนเล็ก", ["terrain"], 2.0)(built_scenery.rocks_small)

@scene("boulder_moss", "หินใหญ่มีตะไคร่", ["terrain", "forest"], 1.3)
def _(c, P, t, k, seed=0, **_):
    r=random.Random(seed+43)
    built_scenery.stone(P,0,0,1.29,.95,r,(126,125,115))
    for i in range(58):
        x=r.uniform(-.37,.17); y=-.80-.20*x+r.uniform(.0,.11)
        P.ell(x,y,r.uniform(.014,.054),r.uniform(.009,.025),shade((103,126,70),r.uniform(.78,1.22)),False)

@scene("cliff", "หน้าผา", ["terrain", "mountain"], 1.0)
def _(c, P, t, k, seed=0, **_):
    rim=[(-.50,-.91),(-.35,-.97),(-.15,-.94),(.03,-.99),(.19,-.92)]
    toe=[(-.51,0),(-.40,-.018),(-.13,-.007),(.18,-.025),(.43,0)]
    r=random.Random(seed+47)
    seams=[[(x,y),(x+.026,y+.25),(x-.019,-.48),((x+tx)*.5,-.23),(tx,ty)] for (x,y),(tx,ty) in zip(rim,toe)]
    for i in range(4):
        P.poly(seams[i]+seams[i+1][::-1],((146,126,98),(117,104,92),(155,135,106),(105,94,85))[i],False)
        for j in range(2,5):
            left,right=[tuple(a*.35+b*.65 for a,b in zip(s[j-1],s[j])) for s in seams[i:i+2]]
            x,y=left;xx,yy=right
            P.line([left,(x*.55+xx*.45,y*.55+yy*.45+r.uniform(-.014,.014)),right],(106,92,79),.009)
    P.poly(rim+[(.10,-1.02),(-.17,-1.034),(-.45,-.988)],(115,133,86),False)

@scene("mountain", "ภูเขา", ["terrain", "far", "mountain"], 2.0)
def _(c, P, t, k, seed=0, col=(100, 120, 130), **_):
    r=random.Random(seed+45)
    peaks=[(-1,0),(-.84,-.19),(-.55,-.64),(-.38,-.53),(-.27,-.66),(-.074,-.98),
           (.027,-.866),(.085,-.875),(.30,-.58),(.49,-.71),(.66,-.52),(.76,-.34),(1,0)]
    rim=[]
    for a,b in zip(peaks,peaks[1:]):
        rim.append(a)
        for j in range(1,4):
            u=j/4
            rim.append((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u+r.uniform(-.024,.024)))
    P.poly(rim+[peaks[-1]],mix(col,(189,181,150),.19),False)
    for i in (2,5,9):
        x,y=peaks[i]; toe=min(.92,x+.25)
        P.poly([peaks[i],*rim[i*4+1:i*4+5],(toe+.04,-.19),(toe,0),(x+.12,-.18),
                (x+.076,y*.56),(x+.05,y*.59)],shade(col,.77),False)
        for j in range(4):
            u=(j+1)/6
            P.taper([(x+.062*u,y+.136*u),(x-.032-u*.058,y*.73),
                     (x-.055-u*.089,y*.62),(x-.15-u*.092,y*.37)],.007,.001,mix(col,(221,214,191),.35))
    P.poly([(-.204,-.765),peaks[5],peaks[6],(.048,-.81),(-.024,-.855),
            (-.049,-.802),(-.085,-.892),(-.12,-.838)],(220,222,207),False)

@scene("hills_far", "เนินเขาไกลๆ", ["terrain", "far"], 3.0)
def _(c, P, t, k, seed=0, col=(70, 100, 90), **_):
    pts = [(-1.0, 0)]
    for i in range(13):
        x = -1.0 + i / 12 * 2
        pts.append((x, -.55 - .3 * math.sin(i * .9 + seed) * math.sin(i * .35 + 1)))
    pts.append((1.0, 0))
    P.curve(pts, col, False, tension=.7)

@scene("dirt_mound", "เนินดิน/หลุมศพดิน", ["terrain", "cemetery"], 2.0)
def _(c, P, t, k, seed=0, **_):
    P.curve([(-.9, 0), (-.5, -.6), (.5, -.65), (.9, 0)], (110, 84, 60), True, shade=.6)
    r = random.Random(seed + 67)
    for i in range(10):
        fill_ellipse(c, r.uniform(-.6, .6), r.uniform(-.5, -.1), .02, .015, lit((80, 60, 44), k))

@scene("puddle", "แอ่งน้ำ", ["terrain", "rain"], 3.0)
def _(c, P, t, k, seed=0, **_):
    P.ell(0, -.3, .95, .28, (90, 120, 140), False, a=.8)
    for x,y,span in ((-.52,-.24,.25),(.16,-.4,.19),(-.2,-.14,.32)):
        P.taper([(x,y),(x+span*.45,y-.008),(x+span,y)],.014,.002,(192,216,220),.72)
    P.ell(-.2, -.35, .3, .06, (200, 220, 230), False, a=.4)
    P.line([(-.80,-.23),(-.66,-.16),(-.40,-.103)],(178,189,173),.012,.76,True)
    P.taper([(.24,-.47),(.47,-.456),(.64,-.468)],.018,.003,(74,112,123),.74)
    rr = (t * .6) % 1
    c.save(); c.translate(.3, -.3); c.scale(1, .3); c.arc(0, 0, rr * .4, 0, TAU); c.restore()
    src(c, (220, 236, 245), (1 - rr) * .6); c.set_line_width(.01); c.stroke()

@scene("stream", "ลำธาร", ["terrain", "water", "forest"], 3.0)
def _(c, P, t, k, seed=0, **_):
    P.curve([(-1.0, -.1), (-.4, -.35), (.3, -.25), (1.0, -.4), (1.0, -.1), (.3, 0), (-.4, -.05)], (80, 130, 150), False, shade=.4)
    for i in range(8):
        x = ((i * .25 + t * .2) % 2.0) - 1.0
        P.line([(x, -.2), (x + .12, -.21)], (220, 240, 250), .01, .7)

@scene("pond", "บ่อน้ำ/หนองน้ำ", ["terrain", "water", "village"], 3.0)
def _(c, P, t, k, seed=0, **_):
    P.ell(0, -.3, .98, .3, (60, 100, 90), True, shade=.4)
    P.ell(-.2, -.35, .5, .1, (130, 170, 170), False, a=.4)

@scene("road_dirt", "ถนนลูกรัง", ["terrain", "road", "village"], 4.0)
def _(c, P, t, k, seed=0, **_):
    P.poly([(-1.0, 0), (-.2, -.5), (.2, -.5), (1.0, 0)], (170, 120, 80), False)
    r = random.Random(seed + 71)
    for side in (-1,1):
        P.taper([(side*.48,-.002),(side*.31,-.21),(side*.106,-.494)],.032,.003,(194,146,101))
    for i in range(75):
        u=r.random();span=.192+.79*u
        P.ell(r.uniform(-span,span),-.495+.49*u,.004+.009*u,.002+.004*u,(130,90,60),False,a=.76)

@scene("road_asphalt", "ถนนลาดยาง", ["terrain", "road", "city"], 4.0)
def _(c, P, t, k, seed=0, **_):
    P.poly([(-1.0, 0), (-.2, -.5), (.2, -.5), (1.0, 0)], (70, 72, 76), False)
    for i in range(5):
        y = -.05 - i * .1; w = .02 * (1 - i * .18)
        P.rect(-w, y - .05, w * 2, .04, (240, 230, 160), False)

@scene("rice_paddy_dike", "คันนา", ["terrain", "field", "thai"], 4.0)
def _(c, P, t, k, seed=0, **_):
    P.poly([(-1.0, 0), (-1.0, -.06), (1.0, -.1), (1.0, 0)], (120, 100, 70), False)
    P.rect(-1.0, -.3, 2.0, .24, (120, 160, 150), False, a=.6)
    for i in range(20):
        x = -.95 + i * .1
        P.line([(x, -.12), (x, -.28)], (110, 170, 70), .01)

@scene("sand_beach", "หาดทราย+คลื่น", ["terrain", "beach", "water"], 4.0)
def _(c, P, t, k, seed=0, **_):
    P.rect(-1.0, -.25, 2.0, .25, (230, 210, 160), False)
    off = math.sin(t * .8) * .03
    P.curve([(-1.0, -.25 + off), (-.5, -.3 + off), (0, -.24 + off), (.5, -.3 + off), (1.0, -.24 + off), (1.0, -.5), (-1.0, -.5)], (80, 150, 180), False)
    P.line([(-1.0, -.25 + off), (-.5, -.3 + off), (0, -.24 + off), (.5, -.3 + off), (1.0, -.24 + off)], (240, 250, 250), .015, smooth_=True)

# ================================================================ sky objects (12)
@scene("moon_full", "พระจันทร์เต็มดวง", ["sky", "night"], 1.0)
def _(c, P, t, k, seed=0, **_):
    glow(c, 0, -.5, 1.0, (190, 210, 235), .35)
    P.circ(0, -.5, .28, (240, 240, 230), False)
    for x, y, r_ in ((-.08, -.55, .05), (.1, -.42, .04), (.04, -.62, .03)):
        P.circ(x, y, r_, (210, 214, 210), False)

@scene("moon_crescent", "พระจันทร์เสี้ยว", ["sky", "night"], 1.0)
def _(c, P, t, k, seed=0, **_):
    glow(c, 0, -.5, .9, (190, 210, 235), .3)
    c.push_group()
    P.circ(0, -.5, .26, (240, 240, 228), False)
    c.set_operator(cairo.OPERATOR_CLEAR); c.arc(-.12, -.58, .24, 0, TAU); c.fill()
    c.pop_group_to_source(); c.paint()

@scene("moon_red", "พระจันทร์สีเลือด", ["sky", "night", "horror"], 1.0)
def _(c, P, t, k, seed=0, **_):
    glow(c, 0, -.5, 1.0, (220, 80, 60), .4)
    P.circ(0, -.5, .28, (200, 70, 50), False)

@scene("sun", "พระอาทิตย์", ["sky", "day"], 1.0)
def _(c, P, t, k, seed=0, **_):
    glow(c, 0, -.5, 1.0, (255, 220, 140), .5)
    P.circ(0, -.5, .25, (255, 230, 150), False)

@scene("sun_set", "พระอาทิตย์ตก (ครึ่งดวง)", ["sky", "dusk"], 2.0)
def _(c, P, t, k, seed=0, **_):
    glow(c, 0, 0, 1.0, (255, 160, 90), .5)
    c.save(); c.rectangle(-1, -1, 2, 1); c.clip(); P.circ(0, 0, .35, (255, 190, 110), False); c.restore()

def cloud_bank(c,P,t,seed,col):
    r=random.Random(seed+53)
    outline=[(-.78,-.26),(-.72,-.34),(-.59,-.37),(-.53,-.48),(-.43,-.49),
             (-.35,-.60),(-.24,-.63),(-.16,-.71),(-.04,-.72),(.09,-.66),
             (.15,-.55),(.27,-.58),(.39,-.52),(.44,-.43),(.58,-.42),
             (.63,-.33),(.77,-.27),(.70,-.21),(.39,-.19),(.19,-.15),
             (-.07,-.17),(-.29,-.15),(-.48,-.21),(-.67,-.21)]
    c.save();c.translate(math.sin(t*.12+seed)*.035,0)
    shape=[(x,y+r.uniform(-.019,.019)) for x,y in outline]
    P.curve(shape,col,False)
    P.curve([(-.70,-.27),(-.48,-.33),(-.32,-.30),(-.19,-.40),(-.02,-.44),
             (.13,-.37),(.32,-.39),(.49,-.31),(.68,-.28),(.51,-.23),
             (.15,-.20),(-.14,-.22),(-.45,-.23)],shade(col,.82),False,a=.64)
    c.restore()

@scene("cloud", "ก้อนเมฆ", ["sky", "day"], 2.0)
def _(c, P, t, k, seed=0, col=(250, 250, 250), **_):
    cloud_bank(c,P,t,seed,col)

@scene("cloud_dark", "เมฆครึ้ม", ["sky", "rain", "storm"], 2.0)
def _(c, P, t, k, seed=0, **_):
    c.save();c.scale(1.13,.82)
    cloud_bank(c,P,t,seed+13,(101,110,125))
    c.restore()

@scene("stars_patch", "ดาวระยิบ", ["sky", "night"], 2.0)
def _(c, P, t, k, seed=0, n=50, **_):
    r = random.Random(seed + 73)
    for i in range(n):
        x, y = r.uniform(-1, 1), r.uniform(-1, 0); s = r.uniform(.004, .012); ph = r.uniform(0, TAU)
        if s>.009:
            glow(c,x,y,s*4,(181,204,244),.46+.18*math.sin(t+ph))
            P.taper([(x,y-s*2.9),(x,y),(x,y+s*3.5)],s*.52,.001,(213,226,249),.72)
        fill_ellipse(c, x, y, s, s, (230, 236, 250), .4 + .6 * abs(math.sin(t * 1.5 + ph)))

@scene("lightning_bolt", "ฟ้าผ่า", ["sky", "storm"], .6)
def _(c, P, t, k, seed=0, **_):
    on = (t * 1.7) % 3 < .12
    if not on:
        return
    r = random.Random(seed + int(t))
    pts = [(0, -1.0)]
    for i in range(8):
        pts.append((pts[-1][0] + r.uniform(-.12, .12), -1.0 + (i + 1) / 8))
    glow(c, 0, -.5, 1.0, (200, 220, 255), .4)
    for j in (2,5):
        x,y=pts[j]
        P.taper([(x,y),(x+.10,y+.06),(x+.08,y+.12),(x+.19,y+.19)],.011,.001,(184,207,255))
    P.line(pts, (240, 246, 255), .02)
    for j,d in [(1,-1),(4,1),(6,-1)]:
        x,y=pts[j]
        P.line([(x,y),(x+d*.041,y+.063),(x+d*.087,y+.071),(x+d*.105,y+.113)],(208,220,255),.004)

@scene("birds_flock", "ฝูงนกบินไกลๆ", ["sky"], 2.0)
def _(c, P, t, k, seed=0, **_):
    r = random.Random(seed + 79)
    for i in range(9):
        bx = r.uniform(-.8, .8) - t * .03; by = r.uniform(-.8, -.3) + math.sin(t * .5 + i) * .02
        f = math.sin(t * r.uniform(7, 9) + i); s = r.uniform(.03, .05)
        for side in (-1,1):
            P.taper([(bx,by),(bx+side*s*.48,by-f*s*.55-.006),
                     (bx+side*s,by-f*s*.64+.004)],.012,.001,(46,48,49))
        P.ell(bx,by,.007,.012,(52,49,46),False)

@scene("kite", "ว่าว", ["sky", "festival", "thai"], .6)
def _(c, P, t, k, seed=0, **_):
    sw = math.sin(t * 1.4) * .05
    P.poly([(sw, -1.0), (.2 + sw, -.75), (sw, -.45), (-.2 + sw, -.75)], (220, 70, 60), True)
    P.line([(sw, -.45), (sw * .5, -.2), (0, 0)], INK, .006, smooth_=True)

@scene("sky_lantern", "โคมลอย", ["sky", "festival", "night"], .6)
def _(c, P, t, k, seed=0, **_):
    yy = -.5 - (t * .05 % .3)
    glow(c, 0, yy, .4, (255, 170, 90), .5)
    P.curve([(-.12, yy + .15), (-.15, yy - .1), (0, yy - .2), (.15, yy - .1), (.12, yy + .15)], (255, 200, 130), True)

# ================================================================ urban / misc (12)
@scene("fence_wood_row", "รั้วไม้ระแนงยาว", ["fence", "village"], 4.0)
def _(c, P, t, k, seed=0, **_):
    for i in range(30):
        x = -1.0 + i * .069
        P.rect(x, -.5, .05, .5, (150, 120, 84), True)
    for y in (-.4, -.15):
        P.line([(-1.0, y), (1.0, y)], (120, 92, 64), .02)

@scene("fence_barbed", "รั้วลวดหนาม", ["fence", "field"], 4.0)
def _(c, P, t, k, seed=0, **_):
    for i in range(6):
        P.line([(-1.0 + i * .4, 0), (-1.0 + i * .4, -.5)], BARK, .02)
    for y in (-.45, -.3, -.15):
        P.line([(-1.0, y), (1.0, y)], (120, 120, 120), .004)
        for i in range(20):
            x = -.95 + i * .1
            P.line([(x - .01, y - .01), (x + .01, y + .01)], (120, 120, 120), .004)
            P.line([(x-.014,y+.014),(x-.003,y),(x+.008,y-.012)],(92,99,96),.005)

@scene("clothesline", "ราวตากผ้า", ["house", "village"], 2.5)
def _(c, P, t, k, seed=0, **_):
    for x in (-.95, .95):
        P.line([(x, 0), (x, -.85)], BARK, .02)
    P.line([(-.95, -.82), (0, -.76), (.95, -.82)], (60, 60, 60), .005, smooth_=True)
    for i, (x, colr) in enumerate(((-.6, (220, 220, 210)), (-.2, (90, 120, 170)), (.25, (200, 80, 80)), (.6, (96, 58, 96)))):
        sw = math.sin(t * 1.2 + i) * .02
        P.poly([(x - .12, -.78), (x + .12, -.78), (x + .1 + sw, -.45), (x - .1 + sw, -.45)], colr, True)

@scene("haystack", "กองฟาง", ["farm", "field"], 1.4)
def _(c, P, t, k, seed=0, **_):
    r = random.Random(seed + 83)
    P.line([(-.02,-.75),(-.03,-.93)],BARK,.025)
    for layer,(base,half,top) in enumerate(((-.02,.61,-.49),(-.27,.48,-.70),(-.50,.31,-.84))):
        fringe=[(half-j*2*half/32,base+r.uniform(-.02,.014)) for j in range(33)]
        P.poly([(-half,base),(-half*.62,top+.09),(-.05,top),(.12,top+.026),(half*.68,top+.16)]+fringe,
               ((161,119,56),(188,146,68),(211,166,84))[layer],False)
        for j in range(63):
            u=r.uniform(-1,1); x=u*half; yy=top+.03+abs(u)*.13
            P.line([(x*.36,yy),(x*.76,(yy+base)*.51),(x,base+r.uniform(-.025,.015))],
                   r.choice(((244,207,128),(152,110,57),(202,160,87))),r.uniform(.003,.008),.86,True)

@scene("woodpile", "กองฟืน", ["village", "house"], 1.5)
def _(c, P, t, k, seed=0, **_):
    for row in range(3):
        for i in range(5 - row):
            x = -.4 + i * .2 + row * .1; y = -.1 - row * .18
            P.poly([(x-.081,y-.053),(x+.157,y-.142),(x+.245,y-.061),(x+.039,y+.084)],BARK,False)
            P.ell(x,y,.095,.09,(181,138,93),True)
            for rad in (.062,.038):
                P.ell(x-.009,y+.003,rad,rad*.89,None,(139,96,62))
            P.line([(x+.082,y+.011),(x+.046,y-.004),(x+.031,y+.012)],BARK,.007)

@scene("garbage_pile", "กองขยะ", ["city", "dirty"], 1.6)
def _(c, P, t, k, seed=0, **_):
    r = random.Random(seed + 89)
    P.poly([(-.34,-.07),(-.36,-.34),(-.13,-.39),(.03,-.32),(.01,-.07)],(164,129,82))
    P.poly([(-.13,-.39),(.03,-.32),(.01,-.07),(-.14,-.12)],(125,94,64),False)
    for x,y,w,h,col in ((.11,-.09,.17,.30,(67,81,68)),(-.32,0,.19,.25,(62,66,67)),(.35,-.01,.14,.19,(80,86,86))):
        knot=x+r.uniform(-.04,.04)
        P.curve([(x-w,y-.04),(x-w*.85,y-h*.57),(knot-.025,y-h),(knot+.02,y-h),
                 (x+w*.92,y-h*.55),(x+w,y-.035),(x+w*.43,y),(x-w*.46,y)],col)
        P.poly([(knot,y-h),(knot-.03,y-h-.036),(knot+.025,y-h-.03)],col)
        for d in (-1,1):
            P.line([(knot,y-h+.014),(x+d*w*.44,y-h*.55),(x+d*w*.61,y-h*.27)],shade(col,1.3),.008,.85,True)

@scene("cobweb", "ใยแมงมุม (มุม)", ["horror", "house", "abandoned"], 1.0)
def _(c, P, t, k, seed=0, **_):
    for i in range(6):
        a = i / 5 * math.pi / 2
        P.line([(-.5, -1.0), (-.5 + math.cos(a) * .9, -1.0 + math.sin(a) * .9)], (220, 220, 220), .004, .7)
    for j in range(1, 6):
        r_ = j * .17
        pts = [(-.5 + math.cos(i / 5 * math.pi / 2) * r_, -1.0 + math.sin(i / 5 * math.pi / 2) * r_) for i in range(6)]
        for a,b in zip(pts,pts[1:]):
            mid=((a[0]+b[0])*.5,(a[1]+b[1])*.5+.012*r_)
            P.line([a,mid,b],(220,225,222),.004,.7,True)
        x,y=pts[j%4+1]
        P.ell(x,y+.007,.008,.011,(201,223,225),False,a=.78)

@scene("crack_wall", "รอยร้าวผนัง", ["horror", "abandoned"], 1.0)
def _(c, P, t, k, seed=0, **_):
    r = random.Random(seed + 97)
    pts = [(0, -1.0)]
    for i in range(7):
        pts.append((pts[-1][0] + r.uniform(-.12, .12), -1.0 + (i + 1) / 7))
    P.line(pts, (40, 34, 30), .012)
    for j in (2,4,5):
        x,y=pts[j]
        P.poly([(x,y),(x+.025,y+.021),(x+.009,y+.057)],(132,120,101),False)
    for i in (2, 4):
        P.line([pts[i], (pts[i][0] + r.uniform(.1, .2), pts[i][1] + .1)], (40, 34, 30), .008)

@scene("signboard_shop", "ป้ายร้าน", ["city", "shop"], 2.5)
def _(c, P, t, k, seed=0, col=(200, 60, 50), **_):
    P.rect(-1.0, -.8, 2.0, .7, col, True, shade=.4)
    P.rect(-.9, -.7, 1.8, .5, mix(col, (255, 255, 255), .7), False)
    for i in range(3):
        P.rect(-.7 + i * .5, -.6, .35, .3, col, False, a=.6)

@scene("neon_sign", "ป้ายไฟนีออน", ["city", "night"], 2.0)
def _(c, P, t, k, seed=0, col=(255, 80, 160), **_):
    on = math.sin(t * 9) * math.sin(t * 2.3) > -.7
    P.rect(-.9, -.8, 1.8, .6, (30, 30, 36), True, r=.06)
    if on:
        glow(c, 0, -.5, 1.0, col, .35)
    P.rect(-.75, -.65, 1.5, .3, None, col if on else (90, 60, 80))

@scene("traffic_light", "ไฟจราจร", ["city", "road"], .4)
def _(c, P, t, k, seed=0, state=None, **_):
    P.line([(0, 0), (0, -.65)], (90, 90, 96), .03)
    P.rect(-.1, -1.0, .2, .38, (30, 30, 34), True, r=.04)
    s = state if state is not None else int(t / 3) % 3
    for i, colr in enumerate(((230, 60, 50), (240, 190, 60), (70, 200, 100))):
        on = i == s
        if on:
            glow(c, 0, -.93 + i * .12, .15, colr, .4)
        P.circ(0, -.93 + i * .12, .04, colr if on else shade(colr, .35), False)

@scene("billboard", "ป้ายโฆษณาใหญ่", ["city", "road"], 1.6)
def _(c, P, t, k, seed=0, **_):
    for x in (-.4, .4):
        P.line([(x, 0), (x, -.5)], (110, 110, 116), .03)
    P.rect(-.75, -1.0, 1.5, .5, (240, 236, 226), True)
    P.rect(-.7, -.95, .6, .4, (200, 80, 70), False); P.circ(.35, -.75, .15, (240, 200, 80), False)



# ================================================================ extra (14)
@scene("tree_fruit_jackfruit", "ต้นขนุน", ["tree", "village", "thai"], .9)
def _(c, P, t, k, seed=0, **_):
    round_tree(c, P, t, seed + 101, (60, 100, 54), 6, .13, (.28, .22))
    if not isinstance(P, SilPen):
        for x, y in ((-.04, -.45), (.06, -.5)):
            P.ell(x, y, .045, .07, (150, 160, 70))

@scene("tree_willow", "ต้นหลิวกิ่งย้อย", ["tree", "pond", "horror"], 1.0)
def _(c, P, t, k, seed=0, **_):
    r = random.Random(seed + 104)
    trunk(c,P,0,-.73,.085,BARK_D,1.5,lean=-.04)
    for i,(x,y) in enumerate(((-.29,-.73),(.32,-.71),(.12,-.83),(-.12,-.86))):
        P.taper([(-.015,-.40),(x*.45,-.64),(x,y)],.061,.012,BARK)
        speckle_blob(c,P,x,y,.15,.105,(71,108+i*3,70),seed+103+i,12)
        for j in range(6):
            xx=x+r.uniform(-.11,.11); lean=r.uniform(-.09,.09); ln=r.uniform(.34,.58)
            def strand(u):
                return (xx+lean*u+.024*math.sin(t*.9+i+j+2*u)*u, y+ln*u)
            P.line([strand(u/6) for u in range(7)],(74,105,66),.006,smooth_=True)
            for n in range(1,14):
                px,py=strand(n/14); d=(-1)**n
                P.taper([(px,py),(px+d*.018,py+.022),(px+d*.017,py+.051)],.012,.001,(91,132+j*3,73))

@scene("tree_stump", "ตอไม้", ["terrain", "forest"], 1.3)
def _(c, P, t, k, seed=0, **_):
    P.rect(-.3, -.45, .6, .45, BARK, True, shade=.5)
    P.ell(0, -.45, .3, .08, (190, 150, 100), True)
    for r_ in (.08, .16, .23):
        ellipse_path(c, 0, -.45, r_, r_ * .27); src(c, lit((150, 110, 70), k)); c.set_line_width(.006); c.stroke()

@scene("log_fallen", "ขอนไม้ล้ม", ["terrain", "forest"], 3.0)
def _(c, P, t, k, seed=0, **_):
    P.rect(-.9, -.3, 1.7, .28, BARK, True, shade=.5, r=.1)
    P.ell(.8, -.16, .08, .14, (190, 150, 100), True)
    P.curve([(-.5, -.3), (-.3, -.38), (0, -.3)], (90, 130, 70), False)

@scene("mushrooms", "เห็ด", ["plant", "forest"], 1.4)
def _(c, P, t, k, seed=0, col=(200, 80, 60), **_):
    for x, s in ((-.3, .6), (0, 1.0), (.3, .7)):
        P.rect(x - .05 * s, -.4 * s, .1 * s, .4 * s, (236, 230, 214), True)
        P.curve([(x - .22 * s, -.38 * s), (x, -.7 * s), (x + .22 * s, -.38 * s)], col, True)
        if not isinstance(P, SilPen):
            P.circ(x - .06 * s, -.52 * s, .025 * s, (250, 250, 240), False); P.circ(x + .08 * s, -.46 * s, .02 * s, (250, 250, 240), False)

@scene("fern", "เฟิร์น", ["plant", "forest"], 1.2)
def _(c, P, t, k, seed=0, **_):
    for i in range(7):
        a = -math.pi / 2 + (i - 3) * .35; sw = math.sin(t * 1.2 + i) * .03
        ex, ey = math.cos(a) * .55 + sw, math.sin(a) * .8
        P.line([(0, 0), (ex * .5, ey * .6), (ex, ey)], (70, 120, 60), .012, smooth_=True)
        for j in range(1, 7):
            u = j / 7
            px, py = ex * u, ey * u
            for d in (-1, 1):
                span=.109*(1-u*.7)
                P.curve([(px,py),(px+d*span*.43,py-.017),(px+d*span,py-.034),
                         (px+d*span*.61,py+.004)],(86,137,75),False)

@scene("water_hyacinth", "ผักตบชวา", ["plant", "pond", "river"], 2.0)
def _(c, P, t, k, seed=0, **_):
    r = random.Random(seed + 107)
    for i in range(6):
        x=-.66+i*.25+r.uniform(-.06,.06); bob=math.sin(t+i)*.01
        for j in (-1,0,1):
            xx=x+j*.094; yy=bob-r.uniform(.12,.17)
            P.taper([(x,bob-.018),(x+j*.054,bob-.09),(xx,yy)],.029,.012,(108,150,81))
            P.curve([(xx,yy),(xx-.048,yy-.024),(xx-.046,yy-.067),
                     (xx+.012,yy-.081),(xx+.053,yy-.04)],shade(LEAF,1.05+j*.09),False)
        if i % 3 == 0:
            P.line([(x,bob-.025),(x+.026,bob-.30)],(99,139,78),.009)
            for j in range(7):
                xx=x+.017+j*.0015+(-1)**j*.016; yy=bob-.197-j*.016
                for dx,dy in ((-.013,-.005),(.007,-.013),(.015,.004)):
                    P.ell(xx+dx,yy+dy,.013,.016,(183,149+j*4,214),False)

@scene("graves_row", "แถวหลุมศพ", ["cemetery", "horror"], 3.0)
def _(c, P, t, k, seed=0, **_):
    for i in range(5):
        x = -.8 + i * .4; h = .5 + (i % 2) * .15
        P.curve([(x - .12, 0), (x - .12, -h * .8), (x, -h), (x + .12, -h * .8), (x + .12, 0)], (150, 150, 148), True, shade=.6, tension=.6)

@scene("ruins_wall", "ซากกำแพงเก่า", ["ruins", "temple", "horror"], 1.6)
def _(c, P, t, k, seed=0, **_):
    edge=[(-.6,0),(-.6,-.7),(-.51,-.70),(-.51,-.81),(-.38,-.81),(-.34,-.67),
          (-.19,-.61),(-.07,-.61),(-.07,-.72),(.05,-.72),(.11,-.53),(.27,-.52),
          (.28,-.60),(.39,-.60),(.44,-.44),(.52,-.44),(.52,-.32),(.6,-.32),(.6,0)]
    P.poly(edge,(170,120,90),True,shade=.6)
    c.save();c.move_to(*edge[0])
    for pt in edge[1:]: c.line_to(*pt)
    c.close_path();c.clip()
    for row in range(5):
        for i in range(-1,6):
            P.rect(-.6 + i * .2 + (row % 2) * .1, -.15 - row * .12, .2, .12, None, (130, 90, 66))
    P.curve([(-.6, -.6), (-.4, -.75), (-.3, -.6)], (90, 130, 70), False)
    c.restore()

@scene("buddha_statue", "พระพุทธรูปกลางแจ้ง", ["temple", "statue", "thai"], .8)
def _(c, P, t, k, seed=0, col=(220, 180, 80), **_):
    P.rect(-.38, -.15, .76, .15, (200, 196, 186), True)
    P.ell(0, -.25, .35, .12, col, True, shade=.4)
    P.curve([(-.25, -.25), (-.22, -.6), (0, -.68), (.22, -.6), (.25, -.25)], col, True, shade=.5)
    P.circ(0, -.78, .13, col, True)
    P.poly([(-.04, -.9), (0, -1.0), (.04, -.9)], col)
    if not isinstance(P, SilPen):
        for s_ in (-1, 1):
            P.line([(s_ * .06 - .02, -.78), (s_ * .06 + .02, -.78)], (150, 110, 40), .008)

@scene("lamp_post_old", "เสาตะเกียงโบราณ", ["street", "night", "light"], .4)
def _(c, P, t, k, seed=0, lit_=True, **_):
    P.line([(0, 0), (0, -.8)], (50, 50, 54), .025)
    if lit_:
        glow(c, 0, -.88, .4, (255, 200, 120), .45)
    P.poly([(-.08, -.8), (.08, -.8), (.1, -.96), (-.1, -.96)], (255, 220, 150) if lit_ else (90, 90, 90), True)
    P.poly([(-.12, -.96), (0, -1.02), (.12, -.96)], (50, 50, 54), True)

@scene("tent_camp", "เต็นท์แคมป์", ["camp", "forest"], 1.6)
def _(c, P, t, k, seed=0, col=(70, 120, 90), **_):
    peak=(-.22,-.72); ridge=(.35,-.80)
    P.poly([peak,ridge,(.76,-.15),(.25,-.015)],shade(col,.81))
    P.poly([(-.69,0),peak,(.25,-.015)],col)
    P.poly([(-.53,-.014),(-.22,-.58),(.08,-.025)],(37,48,43))
    P.poly([(-.22,-.58),(-.34,-.21),(-.50,-.09),(-.54,-.014)],shade(col,1.28))
    P.line([peak,ridge],shade(col,1.45),.011)
    for u in (.17,.62,.91):
        x=peak[0]+.57*u;y=peak[1]-.08*u
        P.line([(x,y),(x+.22,y+.37),(x+.47-.06*u,-.018-.13*u)],shade(col,1.18),.007,.8,True)
    for start,end in ((peak,(-.81,-.026)),(ridge,(.87,-.17))):
        P.line([start,end],(176,154,116),.005)
        P.line([end,(end[0]-.015,end[1]+.024)],BARK,.011)

@scene("swing_tree", "ชิงช้าใต้ต้นไม้", ["park", "horror", "child"], 1.32)
def _(c, P, t, k, seed=0, swing=True, **_):
    a = math.sin(t * 1.5) * .3 if swing else 0
    trunk(c,P,-.44,-.96,.09,BARK,1.4,lean=.038)
    P.taper([(-.42,-.68),(-.35,-.89),(-.16,-.99),(.14,-1.005),(.35,-1.07)],.102,.022,BARK)
    for i,(x,y) in enumerate(((-.38,-1.00),(-.51,-.94),(.32,-1.06))):
        speckle_blob(c,P,x,y,.137,.077,LEAF_D,seed+i,8)
    for s_ in (-.12, .12):
        P.line([(s_, -1.0), (s_ + math.sin(a) * .55, -1.0 + math.cos(a) * .55)], (90, 80, 70), .008)
        P.line([(s_-.008,-.981),(s_+.007,-1.016)],(159,137,101),.012)
    P.rect(-.16 + math.sin(a) * .55, -1.0 + math.cos(a) * .55, .32, .04, BARK, True)

@scene("well_pump", "ที่สูบน้ำมือโยก", ["village", "house"], .6)
def _(c, P, t, k, seed=0, **_):
    P.rect(-.08, -.7, .16, .7, (70, 90, 110), True, shade=.4)
    P.line([(0, -.65), (.35, -.8)], (70, 90, 110), .03)
    P.line([(-.08, -.5), (-.25, -.45)], (70, 90, 110), .035)
    P.rect(-.3, -.05, .6, .05, (150, 150, 146), True)
from .set_dressings import dress

dress(REG, [
    ("tree_tamarind tree_banyan tree_rain tree_mango tree_fruit_jackfruit", [("fern",.20,-1),("log_fallen",.23,1)]),
    ("tree_pine tree_bamboo tree_dead tree_dark tree_round", [("boulder_moss",.34,1),("mushrooms",.14,-1)]),
    ("banana_plant tree_sugar_palm tree_coconut tree_frangipani tree_round_light", [("bush_flower",.24,1),("grass_tall",.25,-1)]),
    ("house_stilt house_stilt_dark shack hut_field house_thai_traditional", [("woodpile",.30,-1),("well_pump",.37,1)]),
    ("house_concrete shophouse school_building hospital_building condo_tower", [("lamp_post_old",.45,1),("flower_pot",.16,-1)]),
    ("market_stall noodle_cart bus_stop gas_station sala", [("tree_frangipani",.91,-1),("bush",.29,1)]),
    ("temple_hall chedi pagoda_gold cemetery_gate buddha_statue", [("wall_cemetery",.30,1),("ruins_wall",.44,-1)]),
    ("boulder_moss rocks_small tree_stump log_fallen cliff", [("grass_tall",.48,-1),("fern",.42,1)]),
    ("tent_camp swing_tree hunting_stand pier bridge_wood", [("rocks_small",.28,-1),("tree_stump",.39,1)]),
    ("haystack fence_wood_row fence_barbed water_tower electric_pole", [("rice_plants",.31,1),("bush",.34,-1)]),
])
from .story_worlds import WORLDS
from .world_art import station_art

def _station(world,label,col,icon,fixture,thai):
    @scene(f"{world}_{fixture}",f"{thai} — {label}",[world,fixture,"set"],1.48)
    def paint(c,P,t,k,**kw):
        if world in TEAMS:structure(c,P,world,fixture,t)
        else:station_art(c,P,fixture,icon,col,t)

from .hero_pack import TEAMS, worlds as hero_worlds
from .workshop_sets import structure
for world,(label,col,icons,*_) in (*WORLDS.items(), *hero_worlds()):
    for i,(fixture,thai) in enumerate((("gateway","ซุ้มทางเข้า"),("counter","เคาน์เตอร์"),("showcase","ตู้กระจก"),
        ("noticeboard","กระดานข่าว"),("flagpole","เสาธง"),("supply_rack","ชั้นเก็บอุปกรณ์"),("kiosk","เครื่องบริการ"),
        ("cart","รถเข็น"),("hanging_sign","ป้ายแขวน"),("workbench","โต๊ะปฏิบัติงาน"))):
        _station(world,label,col,icons.split()[i%2],fixture,thai)
from .folio_sets import install as _install_folio
_install_folio(scene)
from .exp_scenery import install as _install_exp
_install_exp(scene)
REG_COUNT = len(REG)
