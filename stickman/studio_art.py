"""Cel-painted surfaces and subject-specific illustrations for the later collections."""
import math
import random
import cairo
from .core import ObjectPen, mix, src, TAU

INK=(35,32,49)
GOLD=(232,165,67)
MILK=(255,233,187)
TEAL=(40,104,106)
RED=(195,65,48)
BLUE=(40,62,91)

class StudioPen(ObjectPen):
    """Paint the bevel and material inside the actual vector contour."""
    def _finish(self, fill, outline, a, shade_amt):
        c=self.c
        if not outline or fill is None or a<.94:
            return super()._finish(fill,outline,a,shade_amt)
        x,y,r,b=c.fill_extents()
        w,h=r-x,b-y
        u=self.ol
        if min(w,h)<3*u:
            return super()._finish(fill,outline,a,shade_amt)
        path=c.copy_path()
        c.save()
        c.clip()
        def paint(color,opacity=1):
            src(c,self.col(color),opacity)
        def facet(points,color,opacity):
            c.move_to(*points[0])
            for pt in points[1:]: c.line_to(*pt)
            c.close_path()
            paint(color,opacity)
            c.fill()
        def at(i,j): return x+w*i,y+h*j
        dark=mix(fill,(21,27,56),.54)
        light=mix(fill,(255,241,198),.52)
        paint(fill);c.paint()
        facet([at(0,0),at(.74,0),at(.38,.24),at(0,.32)],light,.52)
        facet([at(0,.86),at(.59,.70),at(.84,.40),at(.90,0),at(1,0),at(1,1),at(0,1)],dark,.66)
        # Narrow reflected rim, then hand cut material marks.
        if min(w,h)>7*u:
            R,G,B=fill[:3]
            if R>G*1.13 and G>B*1.15 and R<213:
                for j in range(4):
                    v=.18+j*.20
                    c.move_to(*at(.03,v))
                    c.curve_to(*at(.3,v-.12),*at(.36,v+.09),*at(.85,v-.04))
                    paint(dark if j%2 else MILK,.35);c.set_line_width(.52*u);c.stroke()
            elif max(fill)-min(fill)<42 or B>R*1.17:
                for pos,width in ((.25,.12),(.42,.035)):
                    facet([at(pos,0),at(pos+width,0),at(pos+width-.28,1),at(pos-.28,1)],(255,255,255),.22)
            else:
                for i,j in ((.16,.31),(.23,.25),(.72,.76),(.65,.81)):
                    c.arc(*at(i,j),u*.64,0,TAU);paint(dark,.48);c.fill()
        c.append_path(path)
        c.set_line_width(u*3.1);paint(dark,.62);c.stroke()
        c.save();c.translate(u*1.35,u*1.65);c.append_path(path);c.restore()
        c.set_line_width(u*.91);paint(MILK,.76);c.stroke()
        c.restore()
        c.append_path(path)
        super()._finish(None,outline if outline is not True else u*1.38,a,0)

def star(p,x,y,r,color,n=5):
    p.poly([(x+math.sin(i*math.pi/n)*r*(.46 if i%2 else 1),
             y-math.cos(i*math.pi/n)*r*(.46 if i%2 else 1)) for i in range(n*2)],color)

def clock(p,t,col):
    p.poly([(-.33,0),(-.22,-.22),(-.19,-.64),(.19,-.64),(.22,-.22),(.33,0)],BLUE)
    for i in (-1,1):
        p.rect(i*.23-.035,-.44,.07,.4,GOLD)
        p.line([(i*.23,-.19),(i*.32,-.28),(i*.32,-.39)],GOLD,.019)
    p.rect(-.36,-.07,.72,.07,col,r=.02)
    p.circ(0,-.19,.068,GOLD)
    for r,color in ((.39,GOLD),(.36,BLUE),(.28,col),(.253,INK)):
        p.circ(0,-.60,r,color)
    for j in range(12):
        a=j*TAU/12+t*.09
        star(p,.318*math.sin(a),-.6+.318*math.cos(a),.033,MILK,4)
        p.line([(.22*math.sin(a),-.60+.22*math.cos(a)),(.24*math.sin(a),-.60+.24*math.cos(a))],GOLD,.012)
    for a,r in ((t*.5,.205),(-1.1+t/24,.15)):
        p.line([(0,-.6),(math.sin(a)*r,-.6-math.cos(a)*r)],MILK,.017)
    p.circ(0,-.6,.037,GOLD)

def tree(p,s,t,col,acc):
    rng=random.Random(s)
    trunk=mix(col,(102,63,48),.63)
    def limb(x,y,l,a,width,level):
        dx=x+l*math.sin(a)
        dy=y-l*math.cos(a)
        p.poly([(x-width,y),(dx-width*.55,dy),(dx+width*.55,dy),(x+width,y)],trunk)
        if level:
            for d in (-1,1):
                limb(dx,dy,l*.72,a*.68+d*rng.uniform(.44,1.04),width*.56,level-1)
        else:
            for j in range(3):
                xx=dx+rng.uniform(-.06,.06)+.008*math.sin(t+j)
                yy=dy-j*.054
                leaf=mix(acc,INK,.37-j*.14)
                p.curve([(xx+.15*math.cos(i*TAU/16)*(1-.13*(i%2)),yy+.116*math.sin(i*TAU/16)*(1-.14*(i%2))) for i in range(16)],leaf)
                for k in range(6):
                    X=xx+rng.uniform(-.11,.07);Y=yy+rng.uniform(-.08,.035)
                    p.ell(X,Y,.021,.012,mix(leaf,MILK,.45),False)
            if 'banyan' in s:
                for j in range(3):
                    p.line([(dx+j*.022,dy),(dx+j*.021,dy+rng.uniform(.17,.36))],trunk,.009)
            elif 'himmapan' in s or 'magic' in s:
                p.ell(dx,dy+.087,.024,.037,GOLD)
    limb(0,-.025,.32,.05,.095,3)
    for i in (-1,1):
        p.poly([(0,-.2),(i*.13,-.052),(i*.25,0),(0,-.014)],trunk)

def tower(p,s,col,acc):
    p.poly([(-.26,-.04),(-.145,-.75),(.145,-.75),(.26,-.04)],col)
    for i,w in enumerate((.245,.218,.195,.17)):
        y=-.10-i*.155
        p.poly([(-w,y),(w,y),(w-.012,y-.08),(-w+.012,y-.08)],acc)
        p.rect(-.04,y-.066,.08,.09,BLUE,r=.026)
    p.rect(-.30,-.07,.60,.07,INK,r=.01)
    p.rect(-.068,-.16,.136,.15,BLUE,r=.04)
    p.rect(-.24,-.73,.48,.055,INK)
    p.rect(-.165,-.89,.33,.16,MILK)
    for i in range(-3,4):
        p.line([(i*.074,-.72),(i*.074,-.80)],INK,.012)
        if abs(i)<2:p.line([(i*.09,-.88),(i*.09,-.74)],GOLD,.018)
    p.rect(-.245,-.81,.49,.021,INK)
    p.poly([(-.23,-.89),(0,-1.01),(.23,-.89)],acc)
    if 'clock' in s:
        p.circ(0,-.55,.147,INK);p.circ(0,-.55,.124,MILK)
        p.line([(-.075,-.6),(0,-.55),(.05,-.64)],INK,.017)

def shop(p,s,col,acc):
    p.rect(-.66,-.86,1.32,.84,col,r=.02)
    p.rect(-.70,-.055,1.40,.055,BLUE)
    p.rect(-.58,-.52,.74,.38,INK,r=.02)
    for i in range(3):
        x=-.55+i*.236
        p.rect(x,-.49,.213,.31,TEAL)
        for j in range(3):
            h=.045+.019*((j+i)%3)
            p.rect(x+.02+j*.061,-.19-h,.05,h,(RED,GOLD,MILK)[j],r=.01)
    p.rect(.23,-.54,.34,.51,BLUE,r=.018)
    p.rect(.26,-.49,.28,.27,TEAL)
    p.circ(.49,-.17,.024,GOLD)
    p.rect(-.7,-.97,1.40,.22,acc,r=.035)
    p.rect(-.65,-.94,1.30,.147,BLUE,r=.025)
    for j in range(9):
        x=-.72+j*.16
        tone=acc if j%2==0 else MILK
        p.poly([(x*.9,-.74),((x+.16)*.9,-.74),(x+.16,-.58),(x,-.58)],tone)
        p.rect(x,-.60,.16,.09,tone,r=.032)
    for i in (-1,1):
        for j in range(4):p.circ(i*(.26+j*.105),-.865,.022,MILK)
    if 'pharmacy' in s or 'clinic' in s:
        p.rect(-.028,-.934,.056,.14,RED,False)
        p.rect(-.07,-.89,.14,.056,RED,False)
    elif 'coffee' in s or 'cafe' in s or 'ramen' in s:
        p.ell(.08,-.858,.04,.025,GOLD)
        p.curve([(-.088,-.88),(.088,-.88),(.046,-.807),(-.046,-.807)],MILK)
        for i in (-1,0,1):p.line([(i*.037,-.894),(i*.037+.015,-.936)],MILK,.009)
    else:star(p,0,-.864,.081,GOLD)

def scenery(p,s,t,col,acc,style,**kw):
    if s=='sc_bts_viaduct':
        for x in (-.43,.43):
            p.poly([(x-.083,0),(x-.083,-.40),(x-.21,-.568),(x+.21,-.568),(x+.083,-.4),(x+.083,0)],col)
            p.rect(x-.12,-.07,.24,.07,col)
            p.rect(x-.22,-.60,.44,.065,BLUE)
        p.rect(-.74,-.72,1.48,.14,col)
        p.rect(-.74,-.7,1.48,.043,acc)
        for i in range(13):p.line([(-.72+i*.12,-.72),(-.72+i*.12,-.82)],BLUE,.012)
        p.rect(-.74,-.84,1.48,.024,BLUE)
        p.rect(-.74,-.764,1.48,.018,BLUE)
    elif s=='sc_beach_lifeguard_t':
        for i in (-1,1):
            p.line([(i*.235,0),(i*.17,-.52)],INK,.048)
            p.line([(i*.226,-.035),(-i*.19,-.38)],GOLD,.024)
        p.rect(-.26,-.777,.52,.386,col)
        p.rect(-.235,-.74,.47,.163,TEAL)
        p.rect(-.024,-.741,.048,.162,MILK)
        p.rect(-.36,-.425,.72,.051,RED)
        p.poly([(-.354,-.76),(-.19,-.904),(.19,-.904),(.354,-.76)],RED)
        p.line([(.16,-.9),(.16,-1.06)],INK,.012)
        p.poly([(.16,-1.06),(.34,-1),(.16,-.96)],RED)
        p.circ(.104,-.483,.098,RED)
        p.circ(.104,-.483,.051,col)
        for i in range(6):
            x=-.39+.026*i
            p.rect(x,-.036-i*.067,.132,.021,GOLD)
        for x in (-.39,-.258):p.line([(x,0),(x+.15,-.41)],INK,.016)
    elif 'clock' in s and style=='ferris': clock(p,t,col)
    elif style=='tree_magic': tree(p,s,t,col,acc)
    elif style=='tower' and any(k in s for k in ('clock','lighthouse','watchtower','bell','prison')):tower(p,s,col,acc)
    elif style=='shopfront' and any(k in s for k in ('shop','store','cafe','ramen','coffee','bar','clinic','bakery','pharmacy','diner','laundro','arcade','apothecary','market','kiosk','stall','booth')):shop(p,s,col,acc)
    else:return False
    return True

def dish(p,s,col,acc,style,t):
    rng=random.Random(s)
    rice=(255,246,219)
    leaf=(77,146,71)
    orange=(252,125,58)
    if style=='plate':
        p.ell(0,-.18,.58,.18,TEAL)
        p.ell(0,-.22,.60,.18,rice)
        p.ell(0,-.22,.51,.14,TEAL)
    else:
        p.ell(0,-.045,.21,.042,INK)
        p.curve([(-.49,-.43),(.49,-.43),(.31,-.11),(0,-.045),(-.31,-.11)],col)
        p.line([(-.43,-.27),(0,-.175),(.43,-.27)],MILK,.026,smooth_=True)
        p.ell(0,-.43,.527,.164,MILK)
        p.ell(0,-.43,.472,.13,acc)
    if s=='pr_mango_sticky_rice':
        p.ell(-.17,-.31,.267,.17,rice)
        for j in range(55):
            a=rng.random()*TAU;r=rng.random()**.5
            p.ell(-.17+.23*r*math.cos(a),-.34+.117*r*math.sin(a),.017,.008,rng.choice([MILK,GOLD,rice]),False)
        for j in range(6):
            x=.015+j*.059;y=-.298+.012*abs(j-2)
            p.curve([(x,y+.133),(x+.022,y-.024),(x+.094,y-.141),(x+.155,y-.05),(x+.10,y+.101)],acc)
            p.line([(x+.034,y+.045),(x+.06,y-.037),(x+.095,y-.09)],MILK,.012)
    elif 'sushi' in s:
        for i in range(3):
            x=(i-1)*.31
            p.rect(x-.13,-.33,.26,.16,rice,r=.06)
            p.rect(x-.148,-.39,.296,.113,orange,r=.042)
            for j in range(3):p.line([(x-.12+j*.079,-.30),(x-.063+j*.079,-.37)],MILK,.016)
            p.rect(x-.035,-.397,.07,.219,INK)
    elif 'burger' in s:
        for i in range(8):
            x=.13+i*.035
            p.poly([(x,-.20),(x-.05,-.45-i%3*.04),(x,-.47-i%3*.04),(x+.054,-.20)],GOLD)
        for j,c in enumerate([col,leaf,INK,GOLD,RED,leaf]):
            p.rect(-.445,-.27-j*.056,.60,.094,c,r=.047)
        p.curve([(-.44,-.56),(-.35,-.72),(-.14,-.77),(.075,-.72),(.15,-.56)],col)
        for j in range(14):p.ell(rng.uniform(-.34,.04),rng.uniform(-.69,-.59),.015,.008,MILK,False)
    elif 'croissant' in s:
        for x in (-.24,.22):
            for j in range(-3,4):
                p.ell(x+j*.057,-.34+j*j*.013,.064,.126-.023*abs(j),col)
    elif 'icecream' in s or 'bingsu' in s or 'dimsum' in s:
        for j,(x,y) in enumerate([(-.22,-.5),(.22,-.5),(0,-.66)]):
            p.circ(x,y,.192,([RED,MILK,TEAL][j] if 'icecream' in s else rice))
            for i in range(6):
                a=i*TAU/6
                p.ell(x+.103*math.cos(a),y+.073*math.sin(a),.034,.021,acc,False)
        if 'icecream' in s:p.circ(.05,-.845,.066,RED)
    else:
        y=-.31 if style=='plate' else -.46
        if 'krapao' in s:
            p.ell(.13,-.303,.265,.159,rice)
        for i in range(48 if 'krapao' in s else 23):
            x=rng.uniform(-.33,.33);v=y+rng.uniform(-.065,.045)
            if 'krapao' in s:p.ell(x*.51-.205,v+.045,.049,.028,rng.choice([col,col,col,leaf,RED]),.005)
            else:p.line([(x-.08,v),(x,v-.046),(x+.08,v)],GOLD,.019,smooth_=True)
        if 'ramen' in s or 'krapao' in s:
            p.ell(.153,y-.05,.162,.104,rice)
            p.ell(.157,y-.065,.083,.066,GOLD)
        if 'tom_yum' in s or 'pad_thai' in s:
            for x in (-.225,.09):
                for i in range(8):
                    p.circ(x+.094*math.cos(i*.55),y-.06+.078*math.sin(i*.55),.052-i*.003,orange)
        for i in range(6):p.ell(rng.uniform(-.33,.33),y+rng.uniform(-.09,.035),.042,.017,leaf,False)
        if 'ramen' in s or 'noodle' in s:
            for i in range(2):p.line([(.23+i*.042,-.48),(.41+i*.092,-.95)],INK,.019)

def prop_art(p,s,t,col,acc,style,**kw):
    if style in ('plate','bowl') and s in {
        'pr_mango_sticky_rice','pr_krapao_egg','pr_pad_thai_plate','pr_ramen_bowl',
        'pr_tom_yum_bowl','pr_boat_noodle','pr_sushi_platter','pr_mango_bingsu',
        'pr_dimsum_steamer','pr_croissant_tray','pr_burger_plate','pr_icecream_bowl'}:
        dish(p,s,col,acc,style,t)
    elif s.endswith('_staff') or s=='pr_fairy_wand':
        p.poly([(-.018,0),(-.045,-.7),(.045,-.7),(.018,0)],col)
        for i in range(8):
            y=-.52+i*.041
            p.line([(-.028,y),(.028,y+.022)],GOLD,.016)
        for i in (-1,1):
            p.poly([(0,-.65),(i*.145,-.765),(i*.185,-.9),(i*.2,-.765),(0,-.55)],GOLD)
        if 'ice' in s:
            for j in (-1,0,1):
                x=j*.068
                p.poly([(x,-.685),(x-.052,-.84),(x,-1+.086*abs(j)),(x+.052,-.84)],(106,222,252))
        elif 'fire' in s:
            p.curve([(0,-.693),(-.115,-.793),(.012,-1),(.104,-.797)],RED)
            p.ell(0,-.79,.047,.082,GOLD)
        else:star(p,0,-.84,.146,acc,6 if 'holy' in s else 5)
        p.circ(0,-.633,.049,acc)
    elif 'lantern' in s or s=='pr_kerosene_lamp':
        p.circ(0,-.8,.165,None,.022)
        p.rect(-.194,-.68,.388,.545,acc,r=.095)
        for i in (-1,1):p.line([(i*.17,-.68),(i*.215,-.4),(i*.17,-.12)],col,.046)
        p.curve([(0,-.193),(-.089,-.304),(.022,-.53),(.091,-.295)],MILK)
        p.poly([(-.256,-.65),(-.106,-.805),(.106,-.805),(.256,-.65)],col)
        p.rect(-.24,-.149,.48,.142,col,r=.031)
        for y in (-.68,-.151):p.rect(-.24,y,.48,.031,GOLD)
    else:return False
    return True
