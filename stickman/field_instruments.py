"""Thirty workshop tools and their working parts, in bottom-centred unit space."""
import math
from .core import TAU, shade, mix
from .hero_pack import TEAMS

WOOD=(145,99,64); BRASS=(201,157,83); STEEL=(112,135,143); IVORY=(239,223,181)
INK=(52,59,61); GLASS=(133,194,199); CLAY=(179,107,80); LEAF=(98,143,90)

# Ordered by power and mechanism in hero_pack. The second object is a detachable working part.
TOOLS=(
    ("net","สวิงตาถี่","กระสวยซ่อมอวน"),("sextant","เครื่องวัดมุมดาว","กระจกขอบฟ้า"),
    ("conch","แตรสังข์","กรวยขานรับ"),("reel","รอกหยั่งน้ำ","ตุ้มวัดความลึก"),
    ("paddle","พายหางปลา","ใบจักรน้ำ"),
    ("bellows","หีบลมเตา","ท่อเป่าลม"),("crucible","เบ้าหลอม","คีมจับเบ้า"),
    ("kiln","เตาเผาเคลือบ","ถ้วยทดลองเคลือบ"),("crank","สว่านข้อเสือ","ดอกเจาะเกลียว"),
    ("wheel","หินลับหมุน","เหยียบส่งแรง"),
    ("basket","กระบุงเก็บเมล็ด","ฝาหวายสาน"),("press","แท่นทับใบไม้","ใบไม้แห้ง"),
    ("pipes","ขลุ่ยลูกแถว","ลิ้นไผ่"),("vine","ขอเกี่ยวเถา","บันไดเชือก"),
    ("whirligig","กังหันเมล็ด","ผลปีกคู่"),
    ("harp","พิณสามเหลี่ยม","กุญแจตั้งสาย"),("dish","จานรับเสียง","หูฟังสายคู่"),
    ("horn","แตรขด","ปากเป่า"),("drum","กลองเชือกรั้ง","ไม้ตีคู่"),
    ("chime","ราวกระดิ่งลม","ลูกตุ้มแขวน"),
    ("shuttle","กระสวยทอพรม","หลอดด้าย"),("hourglass","นาฬิกาทราย","กรวยร่อน"),
    ("flask","กระติกหนัง","ถ้วยเดินทาง"),("winch","กว้านบ่อทราย","ตะขอคู่"),
    ("sail","ใบเรือทราย","สมอสามแฉก"),
    ("snowshoe","รองเท้าเดินหิมะ","สายรัดข้อเท้า"),("prism","ปริซึมหักเห","ฉากรับรุ้ง"),
    ("auger","สว่านเจาะน้ำแข็ง","ช้อนตักเกล็ด"),("sled","เลื่อนตัวอย่าง","แคร่เก็บหลอด"),
    ("scoop","พลั่วหิมะ","ที่ขูดน้ำแข็ง"),
)

def polar(x,y,r,a):
    return x+r*math.cos(a),y+r*math.sin(a)

def wheel(p,x,y,r,t=0):
    p.circ(x,y,r,WOOD);p.circ(x,y,r*.79,INK)
    for n in range(8):
        p.line([(x,y),polar(x,y,r*.82,n*TAU/8+t)],BRASS,.021)
    p.circ(x,y,r*.15,IVORY)

def slats(p,x,y,w,h,n,col):
    for a in range(n):
        dx=w*(a+.5)/n;p.line([(x+dx,y),(x+dx,y+h)],col,.012)

def spindle(p,x,y,r,h,col):
    p.rect(x-r*.68,y-h,1.36*r,h,col)
    for dy in (0,-h):p.ell(x,y+dy,r,r*.27,WOOD)
    for a in range(1,6):p.line([(x-r*.66,y-a*h/6),(x+r*.66,y-a*h/6-.018)],IVORY,.012)

def bell(p,x,y,r,col):
    p.curve([(x-r,y),(x-r*.64,y-r*.68),(x-r*.41,y-r*1.52),
             (x+r*.34,y-r*1.53),(x+r*.66,y-r*.62),(x+r,y)],col)
    p.ell(x,y,r,r*.23,shade(col,.62));p.circ(x,y+.018,r*.16,BRASS)

def tool(p,team,part,t):
    title,col,i,j=TEAMS[team]
    key=TOOLS[i*5+j][0]
    light=mix(col,IVORY,.58)
    if key=="net":
        if part:
            p.poly([(-.39,-.06),(-.49,-.14),(.31,-.80),(.48,-.87),(.40,-.66)],WOOD)
            for n in range(7):
                x=-.16+n*.044;p.line([(x,-.36-n*.039),(x+.10,-.31-n*.039)],IVORY,.021)
        else:
            p.line([(-.37,-.04),(.11,-.54)],WOOD,.065)
            p.curve([(-.24,-.67),(-.07,-.24),(.22,-.27),(.51,-.65),(.20,-.77)],light)
            for n in range(5):
                x=-.18+n*.14;p.line([(x,-.64),(x*.40+.09,-.30)],STEEL,.013)
            p.ell(.14,-.67,.39,.19,None,WOOD)
    elif key=="sextant":
        if part:
            p.poly([(-.41,-.09),(-.26,-.67),(.39,-.82),(.26,-.19)],STEEL)
            p.poly([(-.32,-.17),(-.20,-.61),(.29,-.72),(.18,-.25)],GLASS)
            p.line([(-.19,-.24),(.14,-.61)],IVORY,.022)
        else:
            pts=[polar(-.28,-.83,.76,a*.01) for a in range(26,153,4)]
            p.line([(-.28,-.83),pts[0]]+pts+[(-.28,-.83)],BRASS,.048)
            p.line([(-.28,-.83),(.07,-.13)],STEEL,.047);p.circ(-.28,-.83,.075,WOOD)
            for n in range(10):
                a=.28+n*.13;p.line([polar(-.28,-.83,.70,a),polar(-.28,-.83,.77,a)],INK,.012)
    elif key in ("conch","horn"):
        if part:
            p.poly([(-.47,-.15),(-.46,-.56),(.20,-.40),(.44,-.45),(.45,-.32),(.19,-.30)],BRASS if key=="horn" else CLAY)
            p.ell(-.46,-.35,.052,.21,INK);p.ell(.44,-.38,.028,.071,light)
            if key=="conch":p.line([(-.23,-.52),(-.21,-.19)],IVORY,.028)
        elif key=="conch":
            p.curve([(-.52,-.30),(-.21,-.59),(.12,-.76),(.40,-.65),(.44,-.35),(.22,-.08),(-.19,-.12)],CLAY)
            for n in range(6):
                x=-.37+n*.13;p.line([(x,-.27),(x+.07,-.36-n*.035),(x+.16,-.37-n*.04)],IVORY,.021)
            p.ell(.28,-.28,.13,.16,shade(CLAY,.55))
        else:
            p.ell(-.10,-.31,.27,.25,None,BRASS)
            p.line([(-.32,-.31),(-.30,-.60),(.15,-.65),(.33,-.77)],BRASS,.075, smooth_=True)
            p.poly([(.08,-.57),(.36,-.87),(.52,-.65),(.17,-.50)],BRASS)
    elif key in ("reel","winch"):
        if part:
            p.line([(0,-.9),(0,-.45)],WOOD,.026)
            if key=="reel":p.poly([(0,-.52),(.16,-.27),(0,-.035),(-.16,-.26)],STEEL)
            else:
                p.circ(0,-.87,.066,BRASS)
                p.circ(0,-.87,.029,INK)
                p.rect(-.06,-.56,.12,.18,STEEL,r=.023)
                for y in (-.53,-.47,-.41):p.rect(-.072,y,.144,.028,BRASS)
                for d in (-1,1):p.line([(0,-.57),(d*.05,-.21),(d*.21,-.12),(d*.28,-.33)],STEEL,.066,smooth_=True)
        else:
            for x in (-.36,.30):p.poly([(x-.12,-.03),(x+.15,-.03),(x+.025,-.55)],WOOD)
            spindle(p,0,-.23,.32,.29,col);p.line([(-.4,-.44),(.42,-.44),(.48,-.64),(.58,-.64)],STEEL,.045)
            if key=="reel":p.ell(-.34,-.42,.09,.22,BRASS);p.line([(.04,-.24),(.38,-.09),(.51,-.1)],IVORY,.018)
            else:wheel(p,-.31,-.38,.24,t*.35)
    elif key in ("paddle","scoop","auger"):
        if key=="paddle" and part:
            for n in range(3):
                a=n*TAU/3+t*.4;p.poly([(0,-.45),polar(0,-.45,.42,a),polar(0,-.45,.35,a+.55)],STEEL)
            p.circ(0,-.45,.075,BRASS)
        elif key=="auger" and not part:
            p.line([(-.30,-.75),(-.30,-.89),(.05,-.89),(.05,-.09)],STEEL,.05)
            pts=[(.055+.14*math.cos(n*.22),-.64+n*.0075) for n in range(71)]
            p.rect(-.343,-.875,.086,.18,WOOD,r=.028)
            p.rect(-.015,-.75,.134,.103,STEEL,r=.018)
            p.poly([(.0,-.137),(.1,-.137),(.05,-.014)],STEEL)
            p.line(pts,GLASS,.040)
            for n in range(3):
                y=-.63+n*.17
                p.poly([(-.08,y),(.184,y+.062),(.172,y+.115),(-.084,y+.04)],GLASS)
        else:
            p.line([(-.27,-.88),(.15,-.31)],WOOD,.052)
            if key=="paddle":
                p.curve([(-.02,-.44),(.14,-.47),(.47,-.11),(.37,-.04),(.19,-.07)],WOOD)
            elif part and key=="auger":
                p.ell(.17,-.26,.24,.14,STEEL)
                for n in range(4):p.circ(.04+n*.075,-.25,.018,INK)
            else:
                p.poly([(-.07,-.36),(.27,-.52),(.49,-.16),(.12,-.04)],STEEL if part else GLASS)
                if part:p.line([(.12,-.07),(.48,-.18)],IVORY,.028)
                else:p.line([(-.21,-.70),(-.38,-.74),(-.41,-.91),(-.18,-.94),(-.16,-.79),(-.21,-.70)],WOOD,.042)
    elif key=="bellows":
        if part:
            p.poly([(-.52,-.24),(-.52,-.42),(.18,-.39),(.49,-.66),(.53,-.57),(.24,-.27)],STEEL)
            for x in (-.38,-.28):p.rect(x,-.43,.04,.20,BRASS)
        else:
            p.poly([(-.52,-.16),(-.40,-.65),(-.20,-.75),(.33,-.33),(.52,-.26),(.49,-.17),(.21,-.19)],CLAY)
            for n in range(5):p.line([(-.38+n*.11,-.54+n*.043),(-.41+n*.11,-.22)],WOOD,.032)
            p.line([(-.51,-.65),(-.20,-.74),(.34,-.32)],WOOD,.063)
    elif key=="crucible":
        if part:
            for d in (-1,1):p.line([(d*.31,-.86),(-d*.13,-.31),(-d*.21,-.21),(-d*.12,-.10)],STEEL,.055)
            p.circ(0,-.48,.055,BRASS)
        else:
            p.poly([(-.41,-.62),(.37,-.62),(.48,-.67),(.22,-.09),(0,-.04),(-.28,-.12)],CLAY)
            p.ell(-.01,-.61,.39,.10,INK);p.ell(0,-.59,.31,.052,BRASS)
    elif key in ("kiln","flask"):
        if part:
            p.curve([(-.34,-.38),(.34,-.38),(.22,-.08),(-.19,-.06)],CLAY if key=="kiln" else STEEL)
            p.ell(0,-.38,.34,.075,light)
            if key=="flask":p.ell(.33,-.24,.11,.08,None,STEEL)
            else:
                for n in range(3):p.circ((n-1)*.14,-.23,.039,(BRASS,GLASS,LEAF)[n])
        elif key=="kiln":
            p.curve([(-.46,-.03),(-.45,-.46),(-.23,-.71),(-.13,-.89),(.12,-.89),(.21,-.64),(.42,-.48),(.47,-.04)],CLAY)
            p.curve([(-.21,-.05),(-.18,-.34),(0,-.44),(.21,-.32),(.23,-.05)],INK)
            p.ell(0,-.14,.11,.044,BRASS)
        else:
            p.curve([(-.32,-.15),(-.35,-.48),(-.12,-.63),(-.06,-.80),(.08,-.79),(.17,-.58),(.32,-.43),(.30,-.14),(0,-.05)],WOOD)
            p.line([(-.14,-.62),(-.40,-.80),(-.48,-.31),(-.30,-.19)],CLAY,.025,smooth_=True)
            p.rect(-.075,-.84,.17,.12,BRASS)
    elif key=="crank":
        if part:
            p.poly([(-.08,-.87),(.09,-.87),(.09,-.14),(0,-.03),(-.08,-.14)],STEEL)
            for n in range(7):p.line([(-.08,-.68+n*.078),(.08,-.74+n*.078)],IVORY,.022)
        else:
            p.line([(-.13,-.88),(-.13,-.69),(.19,-.64),(.20,-.36),(-.13,-.30),(-.13,-.06)],STEEL,.055)
            p.ell(-.13,-.87,.17,.06,WOOD);p.ell(.20,-.49,.07,.15,WOOD)
    elif key=="wheel":
        if part:
            p.poly([(-.43,-.07),(-.35,-.17),(.39,-.31),(.49,-.20)],WOOD)
            p.line([(.12,-.22),(.19,-.70)],STEEL,.037)
        else:
            for d in (-1,1):p.line([(d*.36,-.02),(d*.15,-.49)],WOOD,.073)
            p.circ(0,-.51,.35,STEEL);p.circ(0,-.51,.24,None,IVORY);p.circ(0,-.51,.065,BRASS)
    elif key in ("basket","snowshoe"):
        if key=="snowshoe" and part:
            for x in (-.16,.11):p.ell(x,-.41,.12,.32,None,WOOD)
            p.rect(-.23,-.44,.43,.09,CLAY);p.rect(.07,-.47,.10,.14,None,BRASS)
        else:
            rx,ry=(.26,.44) if key=="snowshoe" else (.46,.16 if part else .31)
            p.ell(0,-ry-.06,rx,ry,WOOD)
            for n in range(1,8):
                u=(n-4)/4;v=math.sqrt(1-u*u)
                p.line([(rx*u,-ry-.06-ry*v),(rx*u,-ry-.06+ry*v)],IVORY,.014)
                p.line([(-rx*v,-ry-.06+ry*u),(rx*v,-ry-.06+ry*u)],BRASS,.015)
            if key=="basket" and not part:p.ell(0,-.59,.44,.11,INK);p.ell(0,-.69,.23,.20,None,WOOD)
    elif key=="press":
        if part:
            p.curve([(-.32,-.09),(-.32,-.53),(.02,-.72),(.32,-.87),(.34,-.43),(.10,-.16)],LEAF)
            for n in range(4):p.line([(-.24+n*.11,-.18-n*.15),(-.23+n*.13,-.40-n*.12)],IVORY,.018)
            p.line([(-.39,-.02),(.26,-.78)],WOOD,.018)
        else:
            for y in (-.15,-.34,-.50):p.poly([(-.49,y),(.24,y-.10),(.48,y-.02),(-.27,y+.11)],WOOD if y!=-.34 else IVORY)
            for x in (-.34,.32):p.line([(x,-.13),(x,-.70)],STEEL,.034);p.line([(x-.085,-.67),(x+.085,-.67)],BRASS,.041)
    elif key=="pipes":
        for n in range(2 if part else 7):
            x=-.12+n*.19 if part else -.36+n*.114
            h=.7-n*.055;p.rect(x,-.81,.10,h,BRASS if part else WOOD,r=.025)
            p.ell(x+.05,-.81,.05,.024,INK)
        if not part:p.line([(-.38,-.55),(.41,-.55)],col,.061)
    elif key=="vine":
        if part:
            for x in (-.18,.18):p.line([(x,-.89),(x+.02,-.04)],WOOD,.03)
            for n in range(5):p.line([(-.18,-.80+n*.16),(.19,-.81+n*.16)],BRASS,.038)
        else:
            p.line([(-.35,-.04),(.17,-.66),(.22,-.86),(.05,-.91),(-.12,-.75)],WOOD,.066,smooth_=True)
            for n in range(3):p.ell(-.18+n*.12,-.28-n*.15,.105,.043,LEAF)
    elif key=="whirligig":
        if not part:p.line([(0,-.03),(0,-.67)],WOOD,.049)
        for n in range(2 if part else 5):
            a=n*TAU/(2 if part else 5)+(.2 if part else .6*t)
            p.curve([(0,-.51),polar(0,-.51,.41,a),polar(0,-.51,.42,a+.32),polar(0,-.51,.18,a+.60)],LEAF if n%2 else IVORY)
        p.circ(0,-.51,.068,WOOD)
    elif key=="harp":
        if part:
            p.line([(-.26,-.09),(.16,-.73)],STEEL,.072);p.ell(.15,-.73,.19,.075,WOOD)
        else:
            p.line([(-.37,-.10),(-.37,-.80),(-.24,-.91),(.37,-.68),(-.30,-.07)],BRASS,.078)
            for n in range(7):
                x=-.27+n*.088;p.line([(x,-.83+n*.027),(x,-.13-n*.074)],IVORY,.011)
    elif key=="dish":
        if part:
            p.curve([(-.38,-.32),(-.30,-.78),(0,-.85),(.31,-.74),(.38,-.34)],None,STEEL)
            for x in (-.35,.35):p.ell(x,-.31,.105,.19,INK)
            p.line([(.35,-.16),(.42,-.06),(.17,-.03)],INK,.019)
        else:
            p.poly([(-.33,-.05),(.25,-.05),(.05,-.38),(-.07,-.39)],WOOD)
            p.curve([(-.47,-.80),(-.32,-.37),(-.04,-.29),(.34,-.55)],STEEL)
            p.line([(-.05,-.43),(.06,-.82)],BRASS,.032);p.circ(.06,-.82,.06,IVORY)
    elif key=="drum":
        if part:
            for d in (-1,1):p.line([(d*.27,-.07),(-d*.20,-.76)],WOOD,.035);p.ell(-d*.20,-.79,.084,.093,IVORY)
        else:
            p.rect(-.39,-.65,.78,.47,CLAY);p.ell(0,-.18,.39,.11,WOOD);p.ell(0,-.65,.39,.12,IVORY)
            p.line([(-.36+n*.12,-.59 if n%2==0 else -.20) for n in range(7)],IVORY,.022)
    elif key=="chime":
        if part:
            p.line([(0,-.89),(0,-.43)],INK,.02);p.poly([(0,-.51),(.14,-.30),(0,-.09),(-.14,-.30)],BRASS)
        else:
            p.line([(-.42,-.72),(0,-.92),(.42,-.72),(-.42,-.72)],WOOD,.036)
            for n in range(5):
                x=(n-2)*.17;y=-.4+.12*abs(n-2)/2
                p.line([(x,-.72),(x,y-.15)],INK,.014);bell(p,x,y,.095,BRASS)
    elif key=="shuttle":
        if part:spindle(p,0,-.10,.23,.59,col)
        else:
            p.poly([(-.56,-.39),(-.28,-.54),(.29,-.51),(.55,-.34),(.23,-.20),(-.28,-.24)],WOOD)
            p.ell(0,-.36,.26,.09,INK);slats(p,-.20,-.42,.38,.12,8,IVORY)
    elif key=="hourglass":
        if part:p.poly([(-.43,-.70),(.43,-.70),(.07,-.29),(.06,-.09),(-.07,-.09),(-.07,-.29)],BRASS);p.ell(0,-.70,.43,.09,INK)
        else:
            p.poly([(-.27,-.85),(.27,-.85),(.07,-.48),(.27,-.11),(-.27,-.11),(-.07,-.48)],GLASS)
            p.poly([(-.19,-.69),(.17,-.69),(0,-.48)],BRASS);p.poly([(-.21,-.13),(0,-.31),(.21,-.13)],BRASS)
            for y in (-.91,-.12):p.rect(-.34,y,.68,.085,WOOD,r=.025)
    elif key=="sail":
        p.line([(0,-.04),(0,-.90)],STEEL if part else WOOD,.046)
        if part:
            p.line([(-.32,-.38),(-.22,-.17),(0,-.07),(.22,-.17),(.32,-.38)],STEEL,.065)
            p.ell(0,-.86,.074,.071,None,STEEL)
        else:
            p.curve([(.025,-.87),(.47,-.37),(.44,-.23),(.025,-.15)],IVORY)
            p.poly([(-.03,-.74),(-.33,-.24),(-.03,-.19)],col);p.line([(-.34,-.22),(.44,-.20)],WOOD,.03)
    elif key=="prism":
        if part:
            p.line([(-.25,-.03),(-.06,-.32),(.22,-.02)],WOOD,.044)
            p.rect(-.41,-.81,.82,.49,IVORY)
            for n,c in enumerate((CLAY,BRASS,LEAF,GLASS,col)):p.line([(-.32,-.45-n*.05),(.32,-.52-n*.05)],c,.030)
        else:
            p.poly([(-.47,-.10),(0,-.85),(.36,-.32),(.20,-.08)],GLASS)
            p.poly([(0,-.85),(.18,-.89),(.52,-.34),(.36,-.32)],light)
            p.line([(-.32,-.22),(-.04,-.69)],IVORY,.026)
    elif key=="sled":
        if part:
            for n in range(4):
                x=-.34+n*.19;p.rect(x,-.76,.11,.59,GLASS,r=.05);p.ell(x+.055,-.76,.061,.027,WOOD)
            for y in (-.53,-.22):p.rect(-.42,y,.84,.07,WOOD)
        else:
            p.line([(-.51,-.27),(-.45,-.12),(-.31,-.07),(.50,-.07)],STEEL,.056,smooth_=True)
            for x in (-.24,.28):p.line([(x,-.08),(x-.04,-.32)],WOOD,.047)
            p.rect(-.41,-.36,.85,.085,WOOD);p.line([(.31,-.36),(.35,-.62),(.52,-.68)],WOOD,.055)
    else:
        raise KeyError(key)

def display(c,p,team,part,version,t):
    _,col,i,j=TEAMS[team]
    if version=="field":
        tool(p,team,part,t);return
    if version=="packed":
        # A roll, sling, banded case, satchel or drawer, fitted around the instrument.
        c.save();c.translate(-.12,-.025);c.scale(.79,.52)
        if j==0:
            p.poly([(-.58,-.12),(-.33,-.74),(.49,-.56),(.38,-.04)],IVORY)
            p.ell(-.41,-.41,.11,.34,CLAY)
        elif j==1:
            p.curve([(-.48,-.17),(-.37,-.70),(.34,-.65),(.49,-.14),(0,-.035)],WOOD)
            p.line([(-.35,-.54),(-.20,-.94),(.17,-.93),(.34,-.52)],WOOD,.045,smooth_=True)
        elif j==2:
            p.poly([(-.51,-.14),(-.51,-.56),(.36,-.72),(.51,-.59),(.51,-.13),(-.36,-.03)],WOOD)
            p.poly([(-.46,-.57),(-.36,-.89),(.43,-.92),(.35,-.7)],CLAY)
        elif j==3:
            p.curve([(-.52,-.08),(-.50,-.55),(-.28,-.38),(.39,-.61),(.48,-.13),(.23,-.04)],CLAY)
        else:
            p.poly([(-.56,-.15),(-.31,-.52),(.54,-.58),(.42,-.12),(-.29,-.035)],WOOD)
        c.restore()
        c.save();c.translate(.13,-.11);c.rotate(-.27 if part else .30);c.scale(.88,.88)
        tool(p,team,part,t);c.restore()
        p.line([(-.44,-.20),(-.17,-.18),(.14,-.22),(.26,-.27)],shade(col,.63),.044)
    elif version=="exhibit":
        if i in (0,3):
            for d in (-1,1):p.line([(d*.50,-.025),(d*.34,-.53),(d*.20,-.58)],BRASS,.035)
            offset=-.13
        elif i in (1,5):
            p.poly([(-.46,-.04),(-.30,-.24),(.02,-.31),(.43,-.16),(.47,-.04)],STEEL if i==5 else CLAY)
            offset=-.20
        else:
            for d in (-1,1):p.line([(d*.43,-.04),(-d*.17,-.40)],WOOD,.063)
            offset=-.21
        c.save();c.translate(0,offset);c.scale(.83,.83);tool(p,team,part,t);c.restore()
    elif version=="logged":
        # Material sample and its working part tied together for provenance.
        c.save();c.translate(-.14,-.04);c.rotate(-.16);c.scale(.82,.82);tool(p,team,part,t);c.restore()
        p.line([(.04,-.24),(.23,-.12),(.39,-.25)],WOOD,.018,smooth_=True)
        p.poly([(.20,-.26),(.30,-.45),(.55,-.41),(.52,-.17),(.29,-.16)],IVORY)
        for n in range(3):p.line([(.31,-.35+n*.046),(.46-n*.024,-.33+n*.046)],INK,.012)
        p.circ(.26,-.26,.017,WOOD)
    elif version=="diagram":
        for dx,dy,other,sc in ((-.23,-.22,part,.67),(.31,-.23,not part,.44)):
            c.save();c.translate(dx,dy);c.scale(sc,sc);tool(p,team,other,t);c.restore()
        p.line([(-.20,-.16),(-.20,-.09),(.30,-.09),(.30,-.16)],STEEL,.015)
        for n in range(7):
            x=-.15+n*.064;p.line([(x,-.09),(x,-.12 if n%2 else -.14)],STEEL,.012)
    else:
        raise KeyError(version)
