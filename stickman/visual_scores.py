"""Screen-space light studies, drawn actions, and two-sided changeover mattes."""
from functools import partial
from math import cos, sin, pi, tau, sqrt, exp
import cairo

from .core import W, H


def clip(x):
    return max(0.,min(1.,x))


def lerp(a,b,u):
    return a+(b-a)*u


PAPER=(1,.93,.79)
GRAPHITE=(.115,.114,.164)
CLAY=(.85,.355,.236)
BRASS=(.93,.74,.38)
TEAL=(.19,.52,.51)
PALE=(.72,.87,.88)
SPECTRUM=((.96,.46,.39),(.98,.70,.42),(.94,.86,.55),(.57,.84,.71),(.49,.71,.88),(.69,.58,.82))


class Brush:
    def __init__(self,c,m,score,u):
        self.c,self.m,self.score,self.u=c,m,score,u
        self.u=u+.038*sin(tau*u)+.012*sin(2*tau*u)
        self.n=(5,8,7,11,6,10)[m]
        self.pitch=(1,.76,1.22,.84,1.08,.94)[m]

    def phase(self,z):
        """Different parts of a surface lead, follow or resonate with their neighbours."""
        u=self.u+.024*sin(7*z+self.m)*sin(pi*self.u)
        if self.score==0: return u*(.65+.35*z)+.22*z
        if self.score==1: return u*(1.15-.3*z)+.5*abs(2*z-1)
        if self.score==2: return u+.29*sin(tau*(z-u))
        if self.score==3: return u+.32*cos(pi*z)*sin(pi*u)
        return u+.21*sin(2*tau*z+u*tau)+.13*sin(3*pi*u-z*pi)

    def path(self,pts,col,alpha=1,width=None):
        c=self.c; c.new_path(); c.move_to(*pts[0])
        for pt in pts[1:]: c.line_to(*pt)
        c.set_source_rgba(*col,clip(alpha))
        if width is None:
            c.close_path(); c.fill_preserve()
            c.set_source_rgba(*GRAPHITE,.62*clip(alpha))
            c.set_line_width(1.22); c.stroke()
        else:
            if width>1.15 and alpha>.28:
                c.set_source_rgba(*GRAPHITE,.55*clip(alpha))
                c.set_line_width(width+1.6);c.stroke_preserve()
                c.set_source_rgba(*col,clip(alpha))
            c.set_line_width(width*1.17); c.stroke()

    def wash(self,pts,start,end,stops):
        g=cairo.LinearGradient(*start,*end)
        for offset,tone,opacity in stops:
            g.add_color_stop_rgba(offset,*tone,opacity)
            if offset<.7:g.add_color_stop_rgba(offset+.074,*tone,opacity)
        c=self.c;c.new_path();c.move_to(*pts[0])
        for pt in pts[1:]:c.line_to(*pt)
        c.close_path();c.set_source(g);c.fill()

    def oval(self,x,y,rx,ry,col,alpha=1):
        c=self.c; c.save(); c.translate(x,y); c.scale(max(.025,rx),max(.025,ry))
        c.new_path()
        c.move_to(-1,.04);c.curve_to(-.95,-1.24,.72,-1.41,1,-.09)
        c.curve_to(1.22,1.12,-.93,1.45,-1,.04)
        c.set_source_rgba(*col,clip(alpha));c.fill_preserve()
        if min(rx,ry)>3:
            c.set_source_rgba(*GRAPHITE,.68*clip(alpha));c.set_line_width(1.4/max(rx,ry));c.stroke()
        else:c.new_path()
        c.restore()

    def ribbon(self,spine,offset,col,alpha=1):
        top=[]; bottom=[]
        for i,(x,y) in enumerate(spine):
            dx,dy=offset(i/max(1,len(spine)-1))
            top.append((x+dx,y+dy)); bottom.append((x-dx,y-dy))
        self.path(top+bottom[::-1],col,alpha)


def ice_halo(b):
    for j,col in enumerate(SPECTRUM):
        v=b.phase(j/5); pts=[]
        for i in range(55):
            z=i/54; a=lerp(-2.87,-.27,z)+.3*sin(tau*v)
            r=132+b.m*9+2.9*j
            x,y=r*cos(a),r*sin(a)
            if b.m==1: x*=1.6; y*=.62
            elif b.m==2: y+=46*abs(cos(a))
            elif b.m==3: x+=45*sin(2*a); y*=.78
            elif b.m==4: y+=47*cos(3*a)
            elif b.m==5: x*=.82; y+=22*abs(sin(4*a))
            pts.append((x,y+94))
        b.ribbon(pts,lambda z:(.45*sin(z*pi),2.6*sin(pi*z)**.45),col,.78)
        if j in (0,5):b.path(pts,PAPER,.54,1.12)
        if j==2:
            for idx in (9,44):
                x,y=pts[idx];r=14+4*sin(tau*v)
                g=cairo.RadialGradient(x,y,0,x,y,r)
                g.add_color_stop_rgba(0,*PAPER,.75);g.add_color_stop_rgba(.22,*col,.38)
                g.add_color_stop_rgba(1,*col,0)
                b.c.arc(x,y,r,0,tau);b.c.set_source(g);b.c.fill()


def mirage(b):
    for j in range(b.n+3):
        u=j/(b.n+2); v=b.phase(u); pts=[]
        for i in range(51):
            x=(i-25)*8; z=i/50
            skyline=(sin(z*pi*3+b.m)+.48*cos(z*(5+b.m)*pi))*(15+2*b.m)
            y=skyline*(1-1.6*u)+(u-.5)*66+sin(z*(3+b.m)*pi+tau*v)*8*u
            pts.append((x,y))
        b.ribbon(pts,lambda z:(0,(2+u*3)*sin(pi*z)),PALE if j%3 else TEAL,.34+.17*u)


def caustic(b):
    def node(i,j):
        v=b.phase((i+j*.6)/(b.n+3))
        return ((i-b.n*.5)*35+16*sin(j*1.6+i*.8+v*tau),
                (j-2.5)*22+9*cos(j*2.1-i*.4+v*tau))
    for j in range(5):
        for i in range(b.n):
            p=node(i,j); q=node(i+1,j); r=node(i,j+1); end=node(i+1,j+1)
            if (i+j+b.m)%4==0: b.path([p,q,end,r],TEAL,.13)
            for dest in (q,r):
                mid=((p[0]+dest[0])/2+4*sin(i+j+b.u*tau),(p[1]+dest[1])/2+3)
                b.path([p,mid,dest],PALE,.17,5); b.path([p,mid,dest],PAPER,.64,1.7)


def lightwell(b):
    for j in range(b.n):
        z=(j+.5)/b.n; v=b.phase(z); x=(z-.5)*260; flick=sin(v*tau)
        head=(x,-86+7*cos(z*pi)); foot=(x*b.pitch+49*flick,86)
        half=(5+8*sin(z*pi))*(1+.3*flick)
        b.wash([(head[0]-half*.35,head[1]),(head[0]+half*.35,head[1]),
                (foot[0]+half*2,foot[1]),(foot[0]-half*2,foot[1])],head,foot,
               ((0,PAPER,.46),(.36,BRASS,.22),(.94,BRASS,.06),(1,PAPER,.02)))
        b.oval(*foot,half*2.5,4+2*sin(z*pi),PAPER,.4)
        for i in range(2):
            h=(v+i*.45)%1; b.oval(lerp(head[0],foot[0],h),lerp(head[1],foot[1],h),1.9,1.9,PAPER,.75)


def lenticular(b):
    for j in range(b.n):
        z=(j+.5)/b.n; v=b.phase(z); width=(55+78*sin(pi*z))*b.pitch
        pts=[((i/32-.5)*2*width+23*cos(v*tau+z), (z-.5)*82+
              12*sin(i/32*pi*2+b.m*.4+v*tau)+5*i/32) for i in range(33)]
        b.ribbon(pts,lambda u:(0,(4+7*sin(z*pi))*sin(u*pi)**.75),SPECTRUM[j%6],.44)
        b.path(pts[3:-3],PAPER,.28,1.8)


def interference(b):
    # Moving nulls in a crossed wave field, rather than concentric markers.
    for j in range(b.n+3):
        z=j/(b.n+2); v=b.phase(z)
        pts=[((i-24)*7,(z-.5)*105+sin(i*.18+v*tau)*17+
              cos(i*(.24+.035*b.m)-v*tau)*(12+10*sin(z*pi))) for i in range(49)]
        b.ribbon(pts,lambda u:(0,.7+3.8*abs(sin(u*3*pi-v*tau))),PALE if j%2 else BRASS,.57)


def charcoal(b):
    for j in range(b.n*3):
        z=j/(b.n*3-1); v=b.phase(z); x=(z-.5)*215
        dy=18+43*sin(z*pi)**.6
        pts=[(x+(i-4)*(2.1+b.m*.35)+4*sin(i*.88+j), (i/8-.5)*2*dy+
              12*sin(v*tau+z*2)) for i in range(9)]
        n=3+int((.5+.5*cos(v*tau))*6)
        b.path(pts[:n],GRAPHITE,.82,2.3); b.path([(x+3,y+1) for x,y in pts[:n]],PAPER,.5,1.05)


def torn_caption(b):
    for j in range(3+b.m%3):
        z=(j+1)/6; v=b.phase(z); width=(95+22*cos(j*2))*b.pitch*(.78+.2*cos(v*tau))
        x=-17*sin(v*tau)-width; y=(j-(2+b.m%3)/2)*27; h=21+b.m%2*4
        top=[(x+2*width*i/14,y+3*sin(i*3.1+j)) for i in range(15)]
        bottom=[(xx+4,yy+h+2*sin(i*2.1)) for i,(xx,yy) in enumerate(top)]
        sheet=top+bottom[::-1]
        b.path([(xx+2,yy+3) for xx,yy in sheet],GRAPHITE,.30)
        b.wash(sheet,(x,y),(x+18,y+h),((0,(1,.96,.85),1),(.72,PAPER,1),(1,(.82,.70,.53),1)))
        for n in range(2,14,2):
            xx,yy=bottom[n];b.path([(xx-3,yy-1),(xx+1,yy+1),(xx+3,yy-.5)],PAPER,.72,1.3)
        b.path([(xx,yy+1) for xx,yy in bottom],CLAY,.8,2)
        for i in range(3+j%2):
            xx=x+12+i*width*.42
            b.path([(xx,y+h*.54),(xx+width*(.23+.07*sin(i+j)),y+h*.54)],GRAPHITE,.75,2.5)


def panel_gutter(b):
    n=2+b.m%3
    for j in range(n):
        z=(j+.5)/n; v=b.phase(z); cx=(z-.5)*258
        width=(106/n+4)*(1+.23*sin(v*tau)); skew=14*cos(v*tau+j)
        top=-52+10*sin(v*tau); bottom=50+7*cos(v*tau)
        if b.m==2:
            cx=(j%2-.5)*116; width=47
            top=-60+(j//2)*61+3*sin(v*tau); bottom=top+52
        elif b.m==3:
            cx,width,top,bottom=((0,117,-58,58) if not j else (49,45,-44,8+7*sin(tau*v)))
        elif b.m==4 and j:
            cx=57; width=49; top=-50+(j-1)*53; bottom=top+45+4*cos(tau*v)
        elif b.m==5:
            cx=(j%2-.5)*100+21*(j//2); width=45
            top=-58+56*(j//2)-8*(j%2); bottom=top+48
        pts=[(cx-width+skew,top),(cx+width+skew,top+6),(cx+width-skew,bottom),(cx-width-skew,bottom-5)]
        b.path(pts+[pts[0]],PAPER,.92,6); b.path(pts+[pts[0]],GRAPHITE,.92,2)
        for i in range(b.m+2):
            u=(i+1)/(b.m+3)
            b.path([(cx-width+skew+4+u*30,top+6),(cx-width+skew+4+u*20,top+13+12*u)],CLAY,.75,2)


def halftone(b):
    for j in range(8):
        for i in range(b.n+4):
            x=(i-(b.n+3)*.5+(j%2)*.5)*15; y=(j-3.5)*14
            z=(i+j*.55)/(b.n+7)
            v=b.phase(z)
            r=.6+7*(.5+.5*sin(tau*(v-z*b.pitch)+j*.34))
            if b.m in (1,4): b.path([(x-r,y),(x,y-r),(x+r,y),(x,y+r)],GRAPHITE,.8)
            elif b.m in (2,5): b.path([(x-r,y+r*.5),(x+r,y-r*.5)],CLAY,.85,max(.8,r*.62))
            else: b.oval(x,y,r,r*.9,GRAPHITE,.8)


def recoil(b):
    for j in range(2+b.m%3):
        z=j/4; v=b.phase(z); y=(j-(1+b.m%3)/2)*28
        span=(104+16*b.m)*(1+.23*cos(tau*v)); pitch=b.n//2+2
        pts=[(-span+2*span*i/70+5*sin(i/70*tau*pitch),y+
              11*sin(i/70*tau*pitch)*(sin(pi*i/70)**.5)) for i in range(71)]
        b.path(pts,GRAPHITE,.87,4); b.path([(x,y-1) for x,y in pts],BRASS,.92,2)
        for sign in (-1,1):
            x=sign*span
            b.path([(x-4,y-8),(x+4,y-8),(x+4,y+8),(x-4,y+8)],TEAL,.95)


def granular(b):
    for j in range(b.n+3):
        z=j/(b.n+2); v=b.phase(z); x=(z-.5)*180; y=24+14*sin(z*pi*2+.45*b.m)
        b.path([(x-13,58),(x-8,y),(x+16,y-10*sin(v*tau)),(x+26,58)],CLAY,.76)
        for i in range(5):
            h=(v+i*.21)%1
            xx=x+(h-.5)*(28+b.m*4); yy=y-65+65*h*h
            b.path([(xx-2,yy),(xx,yy-2.5),(xx+2.5,yy+1),(xx,yy+2)],BRASS,.91)


def cradle(b):
    n=b.n; width=22
    for j in range(n):
        z=j/(n-1); v=b.phase(z); x=(z-.5)*n*width; length=(57+28*cos(z*pi*.8+b.m))
        swing=.78*sin(tau*v+j*.48); dx=length*sin(swing); dy=length*cos(swing)
        end=(x+dx,-42+dy)
        b.path([(x-6,-45),end,(x+6,-45)],GRAPHITE,.84,2)
        b.oval(*end,7+2*sin(pi*z),9,TEAL if j%2 else CLAY)
        b.oval(end[0]-2,end[1]-3,2,2,PAPER)
    b.path([(-n*width*.5,-46),(n*width*.5,-46)],BRASS,.95,4)


def capillary(b):
    for j in range(b.n):
        z=j/(b.n-1); v=b.phase(z); x=(z-.5)*203
        pts=[(x*(1+.035*(b.m-2)*i)+8*sin(i*.68+j),53-i*9) for i in range(11)]
        b.path(pts,PALE,.65,6); n=2+int(8*(.5+.5*sin(v*tau)))
        b.path(pts[:n],TEAL,.96,3); b.oval(*pts[n-1],3,3,TEAL)
        for i in range(2,n,2):
            xx,yy=pts[i]; side=(-1)**(j+i//2)
            end=(xx+side*(9+1.6*b.m),yy-7)
            b.path([(xx,yy),(xx+side*(4+b.m),yy-6),end],TEAL,.82,2.4)
            if b.m in (1,4,5): b.path([end,(end[0]+side*4,end[1]-7)],PALE,.9,1.7)


def rebound(b):
    for j in range(2+b.m%3):
        z=j/4; v=b.phase(z); y=28+19*j
        pts=[]
        for i in range(49):
            q=i/48
            if b.m==3: q=q**.72
            elif b.m==4: q=q*q*(3-2*q)
            elif b.m==5: q=1-(1-q)**1.6
            bounce=abs(sin(q*pi*(2+b.m%3)))**(1.35 if b.m==5 else 1)
            pts.append(((i/48-.5)*221,y-(76+12*j)*(1-q*(.35+.1*b.m))*bounce))
        at=(v+z)%1; idx=int(at*47)
        b.path(pts,GRAPHITE,.35,1.7)
        for i in range(4):
            x,h=pts[max(0,idx-i*2)]
            r=8-i*1.3; squash=1+.38*max(0,1-abs(y-h)/9)
            b.oval(x,h,r*squash,r/squash,CLAY if not i else BRASS,1-i*.19)


def page_fan(b):
    for j in range(b.n):
        z=j/(b.n-1); v=b.phase(z)
        a=-1.24+2.35*z+.42*sin(tau*v); l=(87+23*b.pitch)
        x,y=l*sin(a),42-l*cos(a); wing=(13+7*cos(v*tau))
        pts=[(-9,47),(x-wing,y+3),(x+wing,y-3),(10,46)]
        b.path(pts,PAPER,.97); b.path(pts+[pts[0]],GRAPHITE,.88,1.7)
        for i in (0,1):
            k=.69+i*.09
            b.path([(x*k-wing*.53,lerp(46,y,k)),(x*k+wing*.44,lerp(46,y,k)-1)],CLAY,.8,1.5)


# Full-picture transition painters operate on cells with a moving, reversible
# front. Tiles overlap at the cut so a change of scene cannot show through.
def _front(b,z):
    u=b.u
    cover=1-abs(2*u-1)
    if b.score==0: delay=z
    elif b.score==1: delay=1-abs(2*z-1)
    elif b.score==2: delay=.5+.5*cos(z*2*pi)
    elif b.score==3: delay=abs(2*z-1)
    else: delay=(z*2.73)%1
    v=clip(cover*(1.45+.11*sin(pi*z))-.44*delay)
    return v*v*(3-2*v)


def roller_shade(b):
    n=b.n; height=404/n
    for j in range(n):
        z=(j+.5)/n; k=_front(b,z); y=-202+j*height; sign=(-1)**(j+b.m)
        if not k: continue
        edge=sign*(-482+k*964)
        x0=-482*sign
        b.path([(x0,y),(edge,y),(edge+sign*9*sin(k*pi),y+height*.6),(edge,y+height+1),(x0,y+height+1)],GRAPHITE if j%2 else (.18,.18,.24))
        if k<1:b.path([(edge-sign*13,y),(edge-sign*13,y+height)],PAPER,.67,1.5)
        if k<1: b.path([(edge,y),(edge,y+height)],BRASS,.9,3+5*sin(pi*k))


def timber_fold(b):
    n=b.n; width=964/n
    for j in range(n):
        z=(j+.5)/n; k=_front(b,z); x=-482+j*width
        if not k: continue
        sign=(-1)**(j+b.m); base=x if sign>0 else x+width
        end=base+sign*(width+1)*k
        y=33*sin(pi*k)*sign
        if abs(end-base)<.01:continue
        wood=(.48,.29,.17) if j%2 else (.63,.39,.22)
        b.wash([(base,-203),(end,-203+y),(end,203-y),(base,203)],(base,0),(end,0),
               ((0,(.25,.18,.15),1),(.06,wood,1),(.79,wood,1),(1,(.36,.22,.15),1)))
        for f in (.22,.56,.63):
            xx=lerp(base,end,f)
            b.path([(xx+(end-base)*.025*sin(h*.72+j+f*7),lerp(-196+y*f,196-y*f,h/15))
                    for h in range(16)],GRAPHITE,.31,1.5)
        for yy in (-112,112):
            pin=lerp(base,end,.16)
            b.oval(pin,yy,max(.25,5*k),4,GRAPHITE);b.oval(pin,yy-1,max(.2,3*k),2.6,BRASS)
        if k<1:
            b.path([(end,-203+y),(end,203-y),(end-sign*width*.21*sin(k*pi),202)],PALE,.8)


def patchwork(b):
    nx=b.n; ny=3+b.m%3
    for j in range(ny):
        for i in range(nx):
            z=(i+.8*j+.5)/(nx+.8*ny); k=_front(b,z)
            if not k: continue
            w,h=964/nx,404/ny; x,y=-482+(i+.5)*w,-202+(j+.5)*h
            hw=(w+1)*k*.5; hh=(h+1)*min(1,k*(1+.3*((i+j)%2)))*.5
            color=(GRAPHITE,(.25,.37,.38),(.52,.26,.26),(.72,.53,.31))[(i+j*3+b.m)%4]
            b.wash([(x-hw,y-hh),(x+hw,y-hh),(x+hw,y+hh),(x-hw,y+hh)],
                   (x-hw,y-hh),(x+hw,y+hh),((0,tuple(lerp(v,1,.19) for v in color),1),
                   (.72,color,1),(1,tuple(v*.77 for v in color),1)))
            if hw>6 and hh>5:
                for n in range(7):
                    xx=x-hw+3+(2*hw-6)*n/7
                    b.path([(xx,y+hh-3),(xx+hw*.11,y+hh-3.5)],PAPER,.62,1.4)
            if k<.98: b.path([(x-hw,y+hh),(x+hw,y-hh)],PAPER,.82,2)


def deckle_wipe(b):
    n=b.n+4
    for sign in (-1,1):
        pts=[]
        for j in range(n*6+1):
            z=j/(n*6)
            # Each stock breaks on a different grain: oblique, combed,
            # cross-laid, blade-cut teeth, cloudy pulp, and woven bands.
            grain=(z,abs(sin(z*3*pi)),abs(2*z-1),abs((z*4)%1*2-1),
                   .5+.27*cos(z*2*pi)+.2*sin(5*pi*z),min(.99,int(z*5)/4))[b.m]
            k=_front(b,grain if sign==1 else 1-grain)
            x=(z-.5)*964
            jitter=((8*sin(j*2.47)+7*cos(j)),19*sin(z*9*pi),24*cos(z*3*pi),
                    29*(abs((z*12)%1*2-1)-.5),22*sin(z*5*pi)+8*cos(j),
                    15*(-1)**int(z*12))[b.m]*sin(k*pi)
            pts.append((x,sign*(203-(204*k)+jitter)))
        b.path([(-482,sign*204)]+pts+[(482,sign*204)],PAPER)
        b.path(pts,CLAY,.8,2)


_STUDIES=(
    (ice_halo,"ทรงกลด","optics","bow flattened tangent winged parhelion scalloped",4.4),
    (mirage,"ภาพลวงตา","optics","dune shelf mesa lagoon ridge inversion",3.9),
    (caustic,"แสงหักเหในน้ำ","optics","pool shoal net shoalshelf shoalcrest lattice",3.2),
    (lightwell,"แสงลอดช่อง","optics","rafters blinds grating latticework clerestory colonnade",4.2),
    (lenticular,"เมฆเหลือบสี","optics","shell lens sail stack ridge plume",4.6),
    (interference,"ลายแทรกสอด","optics","silk gauze crosswave moire plait veil",3.6),
    (charcoal,"รอยถ่านเล่าเรื่อง","graphic","hatch scumble sketch grain rub etch",2.4),
    (torn_caption,"แถบกระดาษเล่าเรื่อง","graphic","aside diary letter clipping footnote collage",2.6),
    (panel_gutter,"กรอบลำดับภาพ","graphic","diptych triptych quartet inset strip stack",2.8),
    (halftone,"เม็ดหมึกพิมพ์","graphic","dot diamond slash stipple lozenge rake",2.1),
    (recoil,"สปริงคืนรูป","motion","wire twin coil rack helix concertina",2.2),
    (granular,"แนวทรายไหล","motion","berm talus dune scree ripple bar",2.8),
    (cradle,"ลูกตุ้มคลื่น","motion","row cascade arch curtain lyre fringe",3.1),
    (capillary,"แนวซึมในเส้นใย","motion","wick root reed felt vein weave",2.8),
    (rebound,"ทางกระดอน","motion","hop double skip cascade arc skitter",2.1),
    (page_fan,"พลิกหน้ากระดาษ","graphic","folio leaflet quire notebook atlas codex",2.5),
    (roller_shade,"ม่านริ้วสลับ","transition","broad slatted stepped fine staggered pleated",1.8),
    (timber_fold,"บานพับพลิกฉาก","transition","shutter accordion folio bookfold screen concertina",1.9),
    (patchwork,"เปลี่ยนฉากผืนปะ","transition","quilt mosaic paving brick weave tile",1.7),
    (deckle_wipe,"ขอบกระดาษบรรจบ","transition","torn fibre laid pinked pulp linen",1.8),
)
_SCORES=("relay","converge","rolling","parting","syncopated")
_TH=("ต่อเนื่อง","บรรจบ","ระลอก","แยกทาง","สลับจังหวะ")


def _draw(fn,category,m,score,default,c,x=None,y=None,h=None,t=0,k=(1,1,1),flip=False,
          u=None,start=0,a=1,d=None,dur=None,**_):
    duration=d if d is not None else dur if dur is not None else default
    if duration<=0 or a<=0: return
    progress=(t-start)/duration if u is None else u
    if not 0<progress<1: return
    scene=category=="transition"
    x=W/2 if x is None else x; y=H/2 if y is None else y
    c.save()
    try:
        c.translate(x,y)
        scale=(W/960 if scene or h is None else h/160)
        if scale<=0: return
        c.scale(-scale if flip else scale,scale)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.push_group()
        if scene and abs(progress-.5)<.025:
            # Subpixel rasterizers can leave translucent seams where two
            # opaque pieces meet. Seat the matte on an opaque bed at the cut.
            c.rectangle(-482,-202,964,404)
            c.set_source_rgba(*GRAPHITE,1-abs(progress-.5)*40); c.fill()
        if not scene:
            swell=1+.072*sin(pi*progress)*sin(tau*progress+.4*m)
            c.scale(swell,swell)
        fn(Brush(c,m,score,progress))
        c.pop_group_to_source()
        strength=1 if scene else min(1,progress*8,(1-progress)*8)
        c.paint_with_alpha(clip(a)*strength)
    finally:
        c.restore()


def install(reg,thumb):
    for fn,th,category,variants,duration in _STUDIES:
        for m,variant in enumerate(variants.split()):
            for s,score in enumerate(_SCORES):
                id_=f"visual_{fn.__name__}_{variant}_{score}"
                tags=["effect",category,variant,score]
                if category!="transition": tags.append("positional")
                asset=reg.add(id_,f"{th} {variant} · {_TH[s]}",tags,
                              partial(_draw,fn,category,m,s,duration),aspect=W/H)
                asset.default_dur=duration
                asset.thumb=lambda c,w,h,key=id_:thumb(c,w,h,key)
