"""Kinetic natural history plates. Coordinates are in hundredths of creature height."""
from math import atan2, cos, sin, pi, tau
from functools import partial
from cairo import Matrix

from .core import INK, Pen, asset_frame, catmull, mix


def _lerp(a, b, u):
    return a + (b-a)*u


def _polar(x, y, a, r):
    return x+r*cos(a), y+r*sin(a)


class Plate:
    def __init__(self, p, colors, morph, act, clock):
        self.p, self.m, self.act, self.t = p, morph, act, clock
        self.skin, self.fin = colors
        self.light = mix(self.skin, (252, 231, 184), .58)
        self.dark = mix(self.skin, (27, 38, 51), .48)
        self.n = (3, 5, 4, 7, 6, 8)[morph]
        self.long = (1.0, .74, 1.24, .86, 1.13, .92)[morph]

    def wave(self, i=0):
        t = self.t
        if self.act == 0: return .27*sin(t+i*.43)
        if self.act == 1: return .38+.55*cos(t*1.35-i*.68)
        if self.act == 2: return -.34+.59*sin(t*.71+i*.92)
        if self.act == 3: return .86*sin(t+i*.38)*cos(t*.42-i*.25)
        return .25*sin(t*2.7-i*.8)+.68*sin(t*.65-i*.34)

    def foot(self,j,offset):
        # Contact stroke slides backwards; the return stroke alone lifts.
        phase=self.t*(.76,1.22,.55,.94,1.67)[self.act]+offset
        travel=(5.5,12,3,7,10)[self.act]
        return travel*cos(phase),max(0,sin(phase))**1.5*(5,12,4,8,15)[self.act]

    def eye(self, x, y, r=3):
        self.p.circ(x, y, r*1.45, self.light)
        self.p.circ(x+.10*r, y, r*1.12, self.dark, False)
        self.p.circ(x+.22*r, y, r*.82, INK, False)
        self.p.circ(x+.4*r, y-.4*r, .29*r, (255,247,218), False)

    def crease(self, points, width=1.1):
        self.p.line(points, self.dark, width, smooth_=True)

    def patch(self, points, color):
        self.p.curve(points, color, outline=False, tension=.68)

    def limb(self, pts, base=4, tip=1.1, col=None):
        self.p.taper(pts, base, tip, col or self.fin, outline=True)

    def vane(self, root, tip, breadth, col=None):
        x,y=root; u,v=tip
        n=max(.1, ((u-x)**2+(v-y)**2)**.5)
        dx,dy=(y-v)*breadth/n,(u-x)*breadth/n
        mid=(_lerp(x,u,.54),_lerp(y,v,.54))
        self.p.curve([root,(mid[0]+dx,mid[1]+dy),tip,(mid[0]-dx*.6,mid[1]-dy*.6)],col or self.fin)
        self.p.line([root,mid,tip],self.dark,1)


def feather_star(s):
    p=s.p
    for j in range(s.n+3):
        a=-2.95+2.75*j/(s.n+2); w=s.wave(j)
        curl=(.04,-.29,.94,.46,.58)[s.act]
        pts=[_polar(0,-14,max(-pi+.04,min(-.04,a+(w*.34+curl*(1 if j%2 else -1))*(i/6)**1.6)),
                    (69+9*s.long)*i/6) for i in range(7)]
        for i in range(1,6):
            x,y=pts[i]
            for side in (-1,1):
                s.vane((x,y),_polar(x,y,a+side*.78+w*.45,13-i*.9),2.1,s.light)
        s.limb(pts,3,1)
        for i in range(1,5):
            x,y=pts[i]; ax,ay=pts[i-1]
            angle=atan2(y-ay,x-ax)
            p.line([_polar(x,y,angle-pi/2,1.15),_polar(x,y,angle+pi/2,1.15)],s.light,.9)
    for j in range(5): s.limb([(0,-15),((j-2)*5,-5),((j-2)*10,-2)],3,.7,s.skin)
    p.ell(0,-14,10,7,s.skin)
    for j in range(5):
        a=tau*j/5
        s.crease([_polar(0,-14,a+.35,6.6),_polar(0,-14,a,4),_polar(0,-14,a-.25,2)],1.2)
    p.ell(0,-14,2.4,1.8,s.fin)


def siphonophore(s):
    p=s.p; w=s.wave(); length=60*s.long
    for j in range(s.n+1):
        u=j/s.n; x=(u-.5)*length*1.4; y=-53+9*sin(u*pi+w)
        pts=[(x+6*sin(i*.7+s.wave(j)*2),y+i*(5+u*.8)) for i in range(7)]
        s.limb(pts,2,.65)
        p.ell(x,y,7,10+3*s.wave(j),s.fin)
        p.ell(x,y+3.3,3.8,2.1,s.dark,False)
        p.line([(x-4,y),(x-3,y-3),(x-1,y-4)],s.light,1,smooth_=True)
    p.curve([(-length*.7,-54),(-length*.55,-66),(0,-78-13*w),
             (length*.59,-64),(length*.72,-53),(0,-47)],s.skin)
    s.patch([(-length*.55,-55),(-length*.24,-59),(length*.26,-57),
             (length*.54,-54),(0,-51)],s.fin)
    s.patch([(-length*.47,-61),(-length*.22,-68),(0,-74-10*w),
             (length*.19,-69),(0,-69-7*w),(-length*.23,-65)],s.light)
    for j in range(s.n):
        u=(j+1)/(s.n+1); x=(u-.5)*length
        p.line([(x,-53),(x+3,-63-10*sin(u*pi))],s.light,2)
    if s.m in (1,3,5):
        for j in range(2+s.m//2):
            x=(j-(1+s.m//2)/2)*13
            p.ell(x,-71-5*cos(x*.045),5+s.m*.55,9+s.wave(j)*2,s.fin)


def basket_star(s):
    def branch(x,y,a,l,d,j):
        w=s.wave(j+d); end=_polar(x,y,a+w*.19,l)
        s.limb([(x,y),_polar(x,y,a-w*.14,l*.55),end],1.3+d,1+d*.45)
        if d:
            cx,cy=_polar(x,y,a-w*.14,l*.55)
            s.p.line([_polar(cx,cy,a-pi/2,1.1),_polar(cx,cy,a+pi/2,1.1)],s.light,.8)
        if d:
            for sign in (-1,1):
                bias=(.02,-.18,.49,.35*sin(j),.25*cos(s.t+j))[s.act]
                branch(*end,a+sign*(.39+.22*w)+bias,l*.68,d-1,j+sign)
    for j in range(s.n+1):
        branch(0,-47,j*tau/(s.n+1),17*s.long,2,j)
    s.p.ell(0,-47,13,11,s.skin)
    for j in range(5):
        a=j*tau/5
        s.patch([_polar(0,-47,a-.28,6),_polar(0,-47,a,10),
                 _polar(0,-47,a+.28,6),_polar(0,-47,a,2)],s.fin)
    s.p.ell(0,-47,3,2.6,s.dark)


def comb_jelly(s):
    p=s.p; w=s.wave(); r=(23+s.n)*(1+w*.15)
    for j in (-1,1):
        pts=[(j*(r*.54+i*.8)+6*sin(s.wave(i)*2+j+i*.62),-34+i*4.4) for i in range(8)]
        s.limb(pts,2.4,.7,s.fin)
        for i in (2,4,6):
            x,y=pts[i]; s.limb([(x,y),(x+j*5,y+3),(x+j*7,y+6)],1,.5)
    p.curve([(0,-94),(r,-75),(r*.87,-46),(r*.40,-29),(0,-41),(-r*.53,-27),(-r,-57),(-r*.84,-80)],s.skin)
    s.patch([(-3,-90),(2,-90),(3,-78),(1,-63),(4,-50),(0,-45),(-3,-51),(-1,-68)],s.light)
    for side in (-1,1):
        s.crease([(0,-54),(side*r*.28,-59),(side*r*.54,-72),(side*r*.46,-80)],1)
    for j in range(s.n):
        u=(j+.5)/s.n*2-1
        pts=[(u*r*(.4+.55*sin(pi*i/8)), -88+i*6.3) for i in range(9)]
        p.line(pts,s.dark,1.3, smooth_=True)
        for i in range(1,8,2):
            x,y=pts[i]; p.line([(x-2,y),(x+2,y+s.wave(j+i)*1.8)],s.light,1.8)


def sea_pen(s):
    p=s.p; w=s.wave()
    pts=[(s.long*i*i*.22+10*w*i/9,-5-9.4*i) for i in range(10)]
    s.limb(pts,7,2.5,s.skin)
    for j in range(s.n+2):
        u=(j+.5)/(s.n+2); x=_lerp(pts[1][0],pts[-1][0],u*u); y=-20-u*65
        for side in (-1,1):
            l=(17+17*sin(u*pi))*s.long
            spread=(.84,1.16,.52,.73,1.0)[s.act]
            tip=(x+side*l*(spread+.14*s.wave(j)),y-6-12*u-7*s.wave(j)-(1-spread)*26)
            s.vane((x,y),tip,4+s.m*.4)
            for i in range(1,4):
                a,b=_lerp(x,tip[0],i/4),_lerp(y,tip[1],i/4)
                p.line([(a,b),(a+side*2,b-4)],s.light,1.6)
    p.ell(0,-6,9,5,s.skin)
    s.crease([(-6,-5),(-2,-7),(3,-7),(6,-5)])
    for i in range(2,8):
        x,y=pts[i]; p.line([(x-1.6,y),(x+1.4,y-1)],s.light,1)


def goose_barnacle(s):
    p=s.p
    for j in range(s.n):
        u=(j+.5)/s.n; w=s.wave(j); x=(u-.5)*74; h=41+36*sin(u*pi)
        tip=(x+10*w,-h)
        s.limb([(x*.56,-3),(x*.69,-h*.43),(tip[0]-3,-h*.76),tip],5,4,s.dark)
        x,y=tip
        for i in range(4):
            a=-1.52+i*.4+w*.38
            s.limb([(x+3,y),_polar(x+3,y,a,14),_polar(x+3,y,a+.35,23)],1,.5,s.fin)
        p.curve([(x-8,y+8),(x-8,y-6),(x+2,y-14),(x+8,y-3),(x+5,y+6)],s.skin)
        s.patch([(x-5,y+5),(x-5,y-5),(x+1,y-11),(x,y-2)],s.light)
        s.crease([(x-4,y+6),(x+1,y-3),(x+6,y-2)])
        s.crease([(x+1,y-3),(x+2,y-9),(x+2,y-12)],.85)


def ribbon_eel(s):
    p=s.p; w=s.wave()
    pts=[(-66+i*7.7,-23-35*(i/16)**2+15*sin(i*.55+2*s.wave(i*.5))) for i in range(17)]
    for i in range(2,15):
        x,y=pts[i]; xn,yn=pts[i+1]
        peak=(xn-5,yn-(9+7*(i%3))*s.long)
        p.poly([(x,y),peak,(xn+3,yn-8),(xn,yn)],s.fin)
        p.line([(xn,yn-1),peak],s.light,.75)
    s.limb(pts[::-1],9,1.8,s.skin)
    x,y=pts[-1]; p.curve([(x-10,y),(x-2,y-9),(x+14,y-7+w*2),(x+18,y),(x+1,y+7)],s.skin)
    s.crease([(x+3,y+1),(x+10,y+2),(x+15,y+.5)])
    for i in range(4,15,2):
        u,v=pts[i]
        p.ell(u,v,.95,.66,s.light,False)
    for j in (-1,1): s.vane((x+10,y-4),(x+12+j*4,y-15-w*3),2)
    s.eye(x+4,y-3,2)


def leafy_dragon(s):
    p=s.p; w=s.wave()
    pts=[(-54,-33),(-59,-11),(-38,-10),(-27,-34),(1,-50),(15,-47),(25,-71),(20+5*w,-81),(30,-85)]
    s.limb(pts[::-1],8,1.2,s.skin)
    for j in range(s.n+2):
        u=j/(s.n+1); x=-34+54*u; y=-28-25*sin(u*pi/2)
        side=(-1)**j; tip=(x-12*s.long+3*s.wave(j),y+side*(17+7*sin(pi*u)))
        s.vane((x,y),tip,5)
        for f in (.35,.58):
            cx,cy=_lerp(x,tip[0],f),_lerp(y,tip[1],f)
            p.line([(cx,cy),(cx+side*2.7,cy+side*3)],s.light,.85)
    p.curve([(22,-83),(28,-91),(39,-86),(42,-81),(58,-77+3*w),(58,-72+3*w),(36,-76),(27,-74)],s.skin)
    s.crease([(39,-79),(50,-76+2*w),(56,-75+3*w)])
    for j in range(1,6):
        x,y=pts[j]
        p.line([(x-1.3,y-2),(x+.3,y),(x+.8,y+2)],s.light,1)
    s.eye(34,-84,2.4)


def tripod_fish(s):
    p=s.p; w=s.wave()
    for j,(x,foot) in enumerate([(-38,-61),(5,30),(10,-7)]):
        s.limb([(x,-52),(x*.46+foot*.54+4*s.wave(j),-25),(foot,-2)],3,1)
    s.vane((-43,-53),(-72,-70+8*w),7)
    s.vane((-43,-53),(-73,-39+6*w),6)
    for j in range(s.n):
        x=-27+j*34/s.n; s.vane((x,-62),(x-7,-72-9*sin((j+1)*pi/(s.n+1))),3)
    p.curve([(-46,-54),(-21,-65),(10,-70),(39,-65),(57,-56),(36,-46),(4,-43),(-26,-52)],s.skin)
    s.patch([(-32,-55),(-9,-54),(16,-51),(45,-55),(33,-48),(5,-46),(-16,-51)],s.light)
    s.crease([(28,-64),(32,-59),(31,-53),(26,-49)],1.55)
    s.crease([(40,-54),(47,-55),(53,-56)])
    for i in range(8):
        x=-31+i*7
        p.ell(x,-56-3*sin(pi*i/8),1,.7,s.dark,False)
    s.vane((18,-54),(37+9*w,-70-8*s.long),4); s.eye(36,-59,3.8)


def burrfish(s):
    p=s.p; w=s.wave(); rx=36*s.long*(1+.11*w); ry=31*(1+.19*w)
    s.vane((-rx*.75,-49),(-rx-23,-52+12*w),12)
    for j in range(2*s.n+5):
        a=j*tau/(2*s.n+5)
        p.poly([(rx*cos(a-.09),-50+ry*sin(a-.09)),((rx+8)*cos(a),-50+(ry+10)*sin(a)),
                (rx*cos(a+.09),-50+ry*sin(a+.09))],s.fin)
    p.ell(0,-50,rx,ry,s.skin); s.vane((-2,-47),(-12,-34+5*w),5)
    for j in range(2):
        for i in range(5):
            u=(i-2)*.28+j*.08; v=-.50+j*.23
            x=rx*u; y=-50+ry*v
            s.patch([(x-1.8,y+1),(x+1,y-2.7),(x+1.7,y+.7)],s.light)
            p.line([(x-1.6,y+1.3),(x+1.6,y+1)],s.dark,.75)
    s.crease([(rx*.36,-46),(rx*.39,-43),(rx*.32,-40)])
    s.eye(rx*.62,-57,5); p.ell(rx,-47,5.4,2.7,s.fin)
    for j in range(s.n):
        a=2+j*2/s.n; p.circ(rx*.65*cos(a),-50+ry*.68*sin(a),1.9,s.light,False)


def scallop(s):
    p=s.p; w=s.wave(); n=s.n+5; hinge=(0,-12); r=68*s.long
    for side in (-1,1): p.poly([hinge,(side*25,-10),(side*22,-28)],s.fin)
    for rear in (True,False):
        height=(70+10*w) if rear else (49-13*w)
        for i in range(n):
            a=-2.73+2.32*i/n; b=a+2.32/n
            arc=lambda z,l:(r*cos(z)*l,-13+height*sin(z)*l)
            p.curve([hinge,arc(a,.9),arc((a+b)/2,1.04),arc(b,.94)],s.dark if rear else (s.skin if i%2 else s.fin))
            p.line([hinge,arc((a+b)/2,.93)],s.light,1)
            for f in (.63,.78,.88):
                p.line([arc(a+.018,f),arc((a+b)/2,f+.026),arc(b-.018,f)],s.dark,.78,smooth_=True)
        if rear:
            for i in range(1,n,2):
                a=-2.73+2.32*i/n; p.circ(r*cos(a),-13+height*sin(a),2,s.light)


def horseshoe(s):
    p=s.p; w=s.wave()
    tip=((-79,-16),(-61,-26),(-89,-8),(-70,-39),(-84,-29),(-72,-10))[s.m]
    s.limb([(-20,-35),(-48,-24),(tip[0],min(-5,tip[1]+11*w))],5,1,s.dark)
    for j in range(s.n):
        x=-27+j*45/s.n; v=s.wave(j)
        s.limb([(x,-37),(x+6*v,-19),(x+9+9*v,-7-max(0,v)*10)],3.2,1.4)
        p.poly([(x,-38),(x-8,-53),(x+5,-45)],s.dark)
    p.curve([(-42,-33),(-25,-55),(2,-62),(11,-35),(-6,-23)],s.fin)
    shell=[
        [(-10,-67),(12,-79),(36,-72),(53,-51),(48,-31),(34,-19),(26,-31),(7,-36),(-16,-28)],
        [(-15,-53),(0,-79),(25,-81),(46,-62),(43,-35),(25,-23),(3,-25),(-12,-34)],
        [(-25,-72),(3,-71),(35,-61),(62,-48),(43,-38),(9,-36),(-29,-21),(-9,-47)],
        [(-28,-73),(2,-79),(32,-70),(51,-51),(31,-29),(-19,-18),(6,-37),(18,-50),(1,-60)],
        [(-19,-58),(12,-74),(38,-64),(66,-48),(32,-32),(-3,-29),(-23,-24),(-11,-43)],
        [(-24,-62),(-9,-80),(3,-69),(15,-85),(22,-71),(36,-77),(38,-62),(53,-53),
         (43,-36),(29,-22),(16,-32),(-1,-18),(-7,-32),(-25,-23)]
    ][s.m]
    p.curve(shell,s.skin)
    # Keep carapace relief on the shield, including the crescent profile.
    p.c.save()
    try:
        catmull(p.c,shell,True); p.c.clip()
        s.patch([(-22,-45),(-6,-59),(20,-62),(34,-54),(14,-53),(-5,-48)],s.fin)
        for j in range(4):
            x=-9+j*9
            s.crease([(x,-46),(x+5,-50),(x+8,-50)],1.25)
    finally:
        p.c.restore()
    p.line([(-4,-61),(15,-67),(34,-60),(41,-49)],s.light,2, smooth_=True)
    s.eye(32,-55,2.5)


def rotifer(s):
    p=s.p; w=s.wave(); x=8*w; y=-66-8*w
    s.limb([(-8,-4),(-10,-15),(1,-31),(x,-46)],4,8,s.fin)
    for side in (-1,1): s.limb([(-8,-6),(-8+side*10,-2)],3,.8)
    p.curve([(-9,-25),(-21,-42),(x-13,y),(x+10,y),(18,-44),(5,-28)],s.skin)
    p.ell(0,-44,7,9,s.light)
    for side in (-1,1):
        s.crease([(side*4,-47),(side*2,-42),(side,-41),(0,-45)],1.35)
        p.line([(side*2,-49),(side*3,-51)],s.fin,1)
    s.crease([(-2,-34),(-1,-31),(3,-30)])
    for side in (-1,1):
        breadth=(12,15,7,10,14)[s.act]
        cx=x+side*breadth; p.ell(cx,y,breadth,7,s.fin)
        for j in range(s.n+5):
            a=j*tau/(s.n+5)
            base=(cx+(breadth-1)*cos(a),y+5*sin(a))
            s.limb([base,(base[0]+4*sin(a+w),base[1]-6),(base[0]+8*sin(a+s.wave(j)),base[1]-13)],1.2,.6,s.light)


def tardigrade(s):
    p=s.p; w=s.wave(); n=4; length=84*s.long
    for j in range(n):
        x=(j/3-.5)*length*.72
        for rear in (1,0):
            stride,lift=s.foot(j,j*1.7+rear*pi)
            dx=x+rear*8+stride; y=-5-lift
            s.limb([(x,-42),(dx-3,-20),(dx,y)],8,4,s.dark if rear else s.fin)
            for i in (-1,1): s.limb([(dx,y),(dx+i*3,y+3),(dx+i*5,y+1)],1.8,.7)
    for j in range(5):
        x=(j/4-.5)*length*.73; y=-40+3*s.wave(j)
        p.ell(x,y,17,18+6*sin(pi*j/4),s.skin)
        for off in (-.38,.26):
            s.crease([(x+3,y+off*15-5),(x+7,y+off*15-1),(x+7.5,y+off*15+4)],.95)
        s.patch([(x-7,y+9),(x-1,y+10),(x+4,y+13),(x-3,y+14)],s.light)
        if j<4:
            p.line([(x-12,y-8),(x-13.5,y-2),(x-12.5,y+5)],s.dark,1,smooth_=True)
        p.line([(x-8,y-11),(x-4,y-15),(x+1,y-16)],s.light,1.7)
    p.ell(x+14,y,7,5,s.fin); p.ell(x+17,y,2,2.6,s.dark,False); s.eye(x+7,y-7,1.8)


def water_flea(s):
    p=s.p; w=s.wave(); cx=-4; cy=-48
    s.limb([(-26,-30),(-37,-18),(-45,-8)],3,1)
    for j in range(s.n+1):
        x=-24+j*39/(s.n+1)
        s.vane((x,-38),(x+7+6*s.wave(j),-20),3)
    p.curve([(-32,-28),(-42,-51),(-36,-67),(-13,-75),(8,-73),(25,-56),(10,-34),(-12,-25)],s.skin)
    s.crease([(-32,-33),(-36,-51),(-31,-65),(-14,-71),(4,-70)],1.5)
    s.patch([(-29,-38),(-13,-41),(0,-50),(9,-56),(4,-45),(-11,-36)],s.fin)
    for j in range(3): p.ell(cx-j*6,cy-j*3,4,6,s.light)
    p.ell(21,-62,13,14,s.fin); s.eye(27,-66,4)
    for side in (-1,1):
        elbow=(26+side*8,-81+6*w); end=(elbow[0]+side*20*s.long,elbow[1]-6-5*w)
        s.limb([(20,-67),elbow,end],3,1.6)
        for i in range(4):
            s.limb([end,(end[0]+side*(5+i*2),end[1]-9+i*5)],1.2,.4,s.light)


def stalk_eye(s):
    p=s.p; w=s.wave()
    for j in range(3):
        for side in (-1,1):
            x=(j-1)*12; v=s.wave(j+side)
            s.limb([(x,-43),(x+side*(12+j*5),-32-4*v),(x+side*(20+j*4)+7*v,-4-7*max(0,v))],2.7,1)
    for side in (-1,1): s.vane((-4,-48),(-40,-63+side*10+12*w),6,s.light)
    p.ell(-14,-46,17,9,s.skin); p.ell(6,-47,12,12,s.fin)
    for i in range(3):
        x=-25+6*i
        s.crease([(x,-51),(x+2,-47),(x+1,-41)],1.1)
    s.patch([(1,-53),(6,-56),(11,-51),(8,-48),(5,-50)],s.light)
    for side in (-1,1):
        end=(12+side*24*s.long,-71+side*7*w)
        s.limb([(10,-53),(14+side*10,-67),end],3.2,2,s.skin); s.eye(*end,4)


def colugo(s):
    p=s.p; w=s.wave()
    span=(1,1.17,.54,.88,1.02)[s.act]
    points=[(-44*span,-25),(-25*span,-46),(-32*span,-74-8*w),(1,-57),(34*span,-74+7*w),(22*span,-49),
            (43*span,-25),(16*span,-35),(-1,-18),(-17*span,-34)]
    for i in (0,2,4,6):
        x,y=points[i]; side=1 if x>0 else -1
        points[i]=(x+side*(4 if s.m in (2,4) else -4 if s.m in (1,3) else 0),
                   y+(11 if s.m in (1,4) and i in (0,6) else 0))
    p.curve(points,s.fin)
    for tip in (0,2,4,6):
        x,y=points[tip]; nx,ny=points[(tip+1)%len(points)]
        s.patch([(x*.25,-48+(y+48)*.25),(x*.78,-48+(y+48)*.78),
                 (x*.65+nx*.35,y*.65+ny*.35),(x*.36,-48+(y+48)*.31)],s.light)
    for i in (0,2,4,6):
        x,y=points[i]; s.limb([(1,-47),(x*.54,y*.55-21),(x,y)],3,1,s.skin)
    s.limb([(0,-38),(-8,-21),(-30,-12+5*w)],4,1.4,s.skin)
    p.ell(0,-48,11*s.long,16,s.skin); p.ell(6,-65,11,9,s.skin)
    for side in (-1,1): p.ell(7+side*9,-71,3,5,s.fin)
    for side in (-1,1):
        p.ell(7+side*9,-71.8,1.4,2.7,s.dark,False)
    s.patch([(-6,-56),(0,-53),(7,-55),(7,-46),(2,-37),(-4,-41)],s.light)
    s.crease([(-6,-41),(-3,-43),(-2,-46)],.9)
    s.crease([(4,-46),(5,-43),(6,-42)],.9)
    s.patch([(1,-65),(5,-68),(13,-66),(15,-62),(8,-61)],s.light)
    p.ell(15,-63,1.4,.95,s.dark,False)
    s.eye(12,-66,2.5)


def jerboa(s):
    p=s.p; w=s.wave()
    jump=(0,13,0,2,21)[s.act]*max(0,sin(s.t))
    y=(-42,-44,-32,-44,-46)[s.act]-jump
    pts=[(-14,y),(-37,y-6),(-54,y-27-8*w),(-68,y-14-10*w)]
    s.limb(pts,3,1.8,s.fin); s.vane(pts[-2],pts[-1],4)
    for j in (-1,1):
        x=j*7; v=s.wave(j)
        ankle=(x-5-8*max(0,v),-11-jump)
        s.limb([(x,y),(x+9,y+8),ankle,(x+13+8*v,-3-jump)],5,2,s.skin)
    p.ell(-3,y,18*s.long,15,s.skin); p.ell(13,y-14,12,10,s.skin)
    s.patch([(-15*s.long,y+4),(-4,y+7),(9*s.long,y+2),(6*s.long,y+10),(-5,y+12)],s.light)
    s.patch([(9,y-12),(17,y-14),(23,y-13),(21,y-9),(14,y-7)],s.light)
    p.ell(23,y-13,1.4,1,s.dark,False)
    for i in range(3):
        p.ell(16+i*1.6,y-10-i%2,.6,.5,s.dark,False)
    for j in (-1,1):
        length=(22,13,31,20,27,17)[s.m]
        root=(13+j*5,y-20); tip=(12+j*(6+s.m*1.7)+4*w,y-20-length)
        s.vane(root,tip,3.7+s.m*.38)
        mid=(_lerp(root[0],tip[0],.49),_lerp(root[1],tip[1],.49))
        p.line([(root[0],root[1]-2),(mid[0]-1.2,mid[1]),
                (_lerp(root[0],tip[0],.81),root[1]-.81*length)],
               s.light,1.15,smooth_=True)
    s.eye(20,y-16,2.6); s.limb([(8,y),(19,y+6),(23,y+3)],2.3,1.2)


def pangolin(s):
    p=s.p; w=s.wave()
    for j in range(4):
        x=-22+j*14; dx,lift=s.foot(j,(0,pi,pi,0)[j])
        s.limb([(x,-33),(x+dx*.6,-17),(x+dx,-3-lift)],5,2)
    pts=[(-77,-8+4*w),(-53,-17),(-28,-39),(-5,-52),(21,-46),(36,-32),(55,-29)]
    s.limb(pts[:5][::-1],11,1,s.skin)
    p.curve([(-44,-26),(-30,-52),(-3,-66),(23,-58),(38,-38),(56,-29),(44,-24),(19,-30),(-10,-29)],s.skin)
    for row in range(3):
        for i in range(s.n+1-row):
            u=(i+row*.43)/(s.n+.3)
            x=-44+74*u; y=-29-25*sin(pi*u)+row*5
            p.curve([(x,y),(x+7,y-7),(x+12,y-2),(x-3,y+8)],s.fin if row%2 else s.skin)
            s.patch([(x-.6,y+5),(x+6,y-5),(x+9,y-3),(x+4,y+.6)],s.light)
            s.crease([(x+3,y+1),(x+7,y-2),(x+10,y-2)],.75)
    s.crease([(41,-28),(47,-28),(52,-29)],1)
    p.ell(52,-29.4,1.15,.75,s.dark,False)
    s.eye(38,-35,2.2)


def saiga(s):
    p=s.p; w=s.wave()
    for j,x in enumerate((-28,-17,13,25)):
        dx,lift=s.foot(j,(0,pi,pi,0)[j])
        s.limb([(x,-42),(x-dx*.52,-23-lift*.35),(x+dx,-8-lift),(x+dx+3,-2-lift)],3.8,1.8)
    p.ell(-2,-47,36*s.long,17,s.skin)
    s.patch([(-29*s.long,-46),(-17*s.long,-43),(1,-43),(23*s.long,-47),
             (21*s.long,-39),(-2,-33),(-23*s.long,-37)],s.light)
    s.crease([(-24*s.long,-55),(-18*s.long,-52),(-16*s.long,-47),(-18*s.long,-42)])
    s.vane((-33,-51),(-44,-60+w*5),3)
    p.c.save()
    try:
        p.c.translate(18,-46); p.c.rotate((.91,-.16,.44,.28+w*.47,-.07)[s.act]); p.c.translate(-18,46)
        s.limb([(18,-46),(26,-57),(30,-67)],10,6,s.skin)
        spread=(4,2,8,5,3,9)[s.m]; length=(25,11,29,18,32,20)[s.m]
        for j in (-1,1):
            x=30+j*5
            s.limb([(x,-69),(x+j*(spread-2),-69-length*.4),(x+j*spread,-69-length*.8),
                    (x+j*(spread-3),-69-length)],3,.8,s.light)
            for f in (.25,.41,.58):
                xx=x+j*((spread-2)*f/.4 if f<.4 else spread-2+(f-.4)*5)
                p.line([(xx-.8,-69-length*f),(xx+.8,-69-length*f-.4)],s.dark,.75)
        p.curve([(21,-70),(30,-78),(42,-74),(50,-66),(53,-56+w*3),(45,-53+w*3),(39,-61),(29,-59)],s.skin)
        s.patch([(39,-70),(45,-69),(50,-62),(50,-56+w*3),(44,-58+w*3),(42,-64)],s.light)
        p.ell(48.5,-57+w*3,2.1,1.35,s.dark,False)
        s.vane((25,-68),(14,-76+4*w),3); s.eye(36,-69,2)
    finally:
        p.c.restore()


# Six structural profiles and five motor programs per body plan. These are
# illustrated morphs, not claims about the taxonomy of living species.
_PLATES = (
    (feather_star,"ดาวขนนก","cup shortarm longarm fan arch thicket","listen unfurl furl comb ripple","เฝ้าน้ำ แผ่แขน หุบแขน หวีสายน้ำ ระลอกแขน"),
    (siphonophore,"อาณานิคมลอยน้ำ","bladder raft pennon comb float garland","drift rise sink pulse stream","ลอยช้า พองทุ่น ลดทุ่น บีบลำตัว โบกสาย"),
    (basket_star,"ดาวตะกร้า","fork thistle trellis bramble spindle lattice","poise open clasp braid unfan","พักแขน กางแขน โอบแขน สานกิ่ง คลี่กิ่ง"),
    (comb_jelly,"หวีวุ้น","pear berry spindle melon lantern fluted","suspend inflate deflate scull undulate","ลอยนิ่ง พองตัว ห่อตัว พายหวี ไหวตามน้ำ"),
    (sea_pen,"ปากกาทะเล","quill plume lance candelabra spear brush","sway spread tuck nod flutter","เอนช้า แผ่ใบ เก็บใบ ก้มก้าน พลิ้วใบ"),
    (goose_barnacle,"เพรียงคอห่าน","trio tuft spray bouquet copse grove","wait rake retract sweep flutter","พักพู่ กวาดพู่ หดพู่ โยกก้าน สะบัดพู่"),
    (ribbon_eel,"ปลาไหลริบบิ้น","reed stub streamer lace streamerfin ruffle","hover surface sound weave shimmy","ลอยตัว เงยหัว ดำลง เลื้อยคด พลิ้วครีบ"),
    (leafy_dragon,"มังกรใบไม้ทะเล","twig bud banner frill frond rosette","balance reach curl rock leafdance","ทรงตัว เหยียดคอ ม้วนหาง เอนไหว ระบำใบ"),
    (tripod_fish,"ปลาสามขา","stilts stool stiltray combfin pennon brushfin","stand feel crouch rock fan","ยืนพัก หยั่งน้ำ ย่อครีบ โยกตัว โบกครีบ"),
    (burrfish,"ปลาปักเป้าหนาม","burr button gourd thistle oval pincushion","float swell drawin roll tremble","ลอยตัว ขยายตัว ห่อตัว โคลงตัว สั่นครีบ"),
    (scallop,"หอยพัด","flame cup fan pleat wing ruffle","rest gape shutter paddle clap","พักฝา แง้มฝา หุบฝา พุ้ยน้ำ ขยับฝา"),
    (horseshoe,"แมงดาทะเล","shield bowl plough crescent prow dentate","amble stride settle shuffle paddle","เดินช้า ก้าวยาว ย่อตัว สับเท้า พายขา"),
    (rotifer,"โรติเฟอร์","wheel bud spindle tassel chalice corona","cling browse fold twist whirl","เกาะหลัก กรองน้ำ หุบวง บิดกาย หมุนขน"),
    (tardigrade,"หมีน้ำ","barrel cushion log bolster sausage pillow","trundle stretch tuck knead scramble","เดินช้า ยืดขา งอขา ย่ำสลับ ไต่เร็ว"),
    (water_flea,"ไรน้ำ","lens bead spindle casque keel crest","float stroke fold bob flick","ลอยช้า พายหนวด งอหนวด โยกตัว ดีดหนวด"),
    (stalk_eye,"แมลงตาก้าน","crossbar button longhorn fan bow rack","perch probe crouch preen quiver","เกาะนิ่ง หยั่งก้าน ย่อขา ไซ้ปีก สั่นปีก"),
    (colugo,"บ่าง","cape cowl mantle scallop delta cloak","sail flare fold bank buffet","ร่อนนิ่ง กางพังผืด หุบพังผืด เอียงปีก พลิ้วปีก"),
    (jerboa,"หนูกระโดด","tuft button pennant tassel plume brush","pause bound crouch balance spring","พักขา กระโดดยาว ย่อตัว ถ่วงหาง ดีดขา"),
    (pangolin,"ลิ่น","shingle pebble ridge pinecone lance mosaic","amble stride hunch shuffle climb","เดินช้า ก้าวยาว โก่งหลัง สับขา ปีนไต่"),
    (saiga,"ไซกา","lyre knob sabre curl spire crown","graze stride crouch nod trot","เล็มหญ้า ก้าวยาว ย่อตัว ผงกหัว วิ่งเหยาะ"),
)
_COLORS = (((172,102,77),(225,166,99)),((95,164,166),(185,201,158)),
           ((170,123,159),(229,180,158)),((105,148,185),(191,200,223)),
           ((183,147,97),(133,108,89)),((125,157,120),(193,181,119)))

# Resting plate height, substrate offset, and width allowance for moving extremities.
_FRAME = (
    (94,1,2.4),(84,7,2.1),(88,0,1.5),(96,1,1.1),(92,0,1.6),
    (92,1,2.0),(81,4,2.6),(86,5,2.1),(83,1,2.45),(84,4,2.3),
    (84,8,2.8),(79,4,2.9),(82,1,1.4),(60,1,3.0),(88,4,2.2),
    (77,2,1.9),(76,7,1.9),(94,2,2.1),(67,2,3.2),(98,1,1.7),
)


def _draw(fn, family, morph, act, c,x,y,h,t=0,k=(1,1,1),flip=False,walk=True,speed=1,**_):
    asset_frame(c,x,y,h,flip)
    try:
        height,base,_aspect=_FRAME[family]
        c.scale(1/height,1/height)
        clock=t*tau*(.46+.045*morph)*speed if walk else 0
        # A long narrow morph and a short deep one should read differently
        # even with the outline filled solid and the gait stopped.
        width=(1,.76,1.16,.9,1.03,.82)[morph]
        depth=(1,1.04,.91,1.1,.96,1.07)[morph]
        c.scale(width,depth)
        c.translate(0,base)
        s=Plate(Pen(c,k,ol=1.35),_COLORS[(family+morph)%len(_COLORS)],morph,act,clock)
        # Keep the feet fixed as the spine leans, extends or compresses.
        w=s.wave()
        c.transform(_posture(act,w))
        fn(s)
    finally:
        c.restore()


def _posture(act,w):
    return Matrix(xx=(1,1.06,.94,1.02,.98)[act], xy=(0,-.075,.09,-.045,.055)[act]+w*.04,
                  yy=(1,.95,.9,1.03,.98)[act]+w*.035)


def install(reg):
    for family,(fn,th,morphs,acts,verbs) in enumerate(_PLATES):
        for m,morph in enumerate(morphs.split()):
            for a,(act,verb) in enumerate(zip(acts.split(),verbs.split())):
                body=fn.__name__
                reg.add(f"fauna_{body}_{morph}_{act}",f"{th} {morph} · {verb}",
                        ["fauna","animal",body,morph,act],partial(_draw,fn,family,m,a),aspect=_FRAME[family][2])
