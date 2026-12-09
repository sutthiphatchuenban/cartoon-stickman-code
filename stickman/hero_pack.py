"""Original guardian teams. A team's power core appears on its suits, tools and sets."""
import math
from .core import TAU, mix, shade

POWERS = (
    ("tide", "คลื่น", (50,152,162)), ("ember", "ถ่านดาว", (194,103,67)),
    ("grove", "พฤกษา", (97,155,96)), ("echo", "เสียงสะท้อน", (151,108,177)),
    ("dune", "เนินทราย", (195,157,83)), ("frost", "เกล็ดน้ำค้าง", (107,161,197)),
)
CRESTS = (("loom","กี่ทอ"),("lens","เลนส์"),("reed","ลิ้นปี่"),("coil","ขดลวด"),("vane","ใบพัด"))
TEAMS = {}
for i,(power,thai,tint) in enumerate(POWERS):
    for j,(crest,title) in enumerate(CRESTS):
        key = power + "_" + crest
        col = mix(tint, ((62,66,79),(244,222,174),(137,85,96),(82,135,122),(127,120,168))[j], .27)
        TEAMS[key] = (title+thai, col, i, j)

def core_art(p, key, t=0):
    """Bottom-anchored power core: six silhouettes and five different mechanisms."""
    _, col, i, j = TEAMS[key]
    light = mix(col,(255,239,188),.75)
    dark = shade(col,.56)
    if i == 0:
        p.curve([(-.38,-.24),(-.32,-.51),(.04,-.91),(.12,-.64),(.39,-.35),(.27,-.09),(-.12,-.04)],col)
    elif i == 1:
        p.poly([(-.39,-.17),(-.34,-.58),(-.16,-.44),(-.07,-.97),(.10,-.62),(.31,-.76),(.39,-.26),(.14,-.04),(-.18,-.04)],col)
    elif i == 2:
        p.curve([(-.29,-.06),(-.44,-.45),(-.18,-.72),(.37,-.92),(.33,-.43),(.16,-.14)],col)
    elif i == 3:
        for n in range(3):
            x=(n-1)*.25; r=.34 if n==1 else .23
            p.ell(x,-.45,.16,r,col)
    elif i == 4:
        p.poly([(-.49,-.13),(-.29,-.66),(.06,-.88),(.48,-.17),(.21,-.05)],col)
        p.line([(.06,-.84),(.17,-.55),(.39,-.18)],light,.025)
    else:
        p.poly([(0,-.96),(.33,-.66),(.37,-.29),(0,-.02),(-.36,-.28),(-.31,-.68)],col)
        p.line([(0,-.93),(-.18,-.65),(-.30,-.31)],light,.026)
    if j == 0:
        for x in (-.12,0,.12): p.line([(x,-.59),(x,-.27)],dark,.041)
        for y in (-.50,-.36): p.line([(-.17,y),(.17,y)],light,.037)
    elif j == 1:
        p.circ(0,-.44,.15,dark); p.circ(0,-.44,.105,light); p.circ(-.034,-.48,.027,(255,252,239))
    elif j == 2:
        for n in range(3):
            x=(n-1)*.09;p.rect(x-.032,-.57+n*.048,.065,.30-n*.048,light)
    elif j == 3:
        pts=[]
        for n in range(43):
            a=n*.27; r=.018+n*.0037; pts.append((r*math.cos(a),-.44+r*math.sin(a)))
        p.line(pts,light,.039)
    else:
        for n in range(4):
            a=n*TAU/4+t*.6
            p.poly([(0,-.44),(.17*math.cos(a),-.44+.17*math.sin(a)),
                    (.115*math.cos(a+.8),-.44+.115*math.sin(a+.8))],light)

def tool_art(p, icon, t):
    key, kind = icon.rsplit("_",1)
    col = TEAMS[key][1]
    if kind == "relay":
        p.rect(-.33,-.24,.66,.20,shade(col,.52),r=.05)
        for s in (-1,1):
            p.line([(s*.24,-.17),(s*.43,-.44),(s*.47,-.72)],col,.046)
            p.circ(s*.47,-.73,.049,(240,202,128))
    core_art(p,key,t)

def worlds():
    for key,(label,col,_,_) in TEAMS.items():
        yield key,(label,col,f"{key}_core {key}_relay","แกนพลัง เครื่องทวนพลัง")
