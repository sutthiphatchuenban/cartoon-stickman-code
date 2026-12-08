"""World-space set pieces, painted into the location's cached parallax layers."""
import math
import random

from .core import Pen, fill_ellipse, lit, mix, round_line, shade, vgrad


def ridge(c, m, horizon, relief, seed, near=False):
    rng = random.Random(seed)
    edge = []
    phase = rng.uniform(0, 6)
    for x in range(-400, 2801, 18):
        wave = (.48 + .23*math.sin(x/269+phase) + .19*math.sin(x/116-phase)
                + .061*math.sin(x/38) + rng.uniform(-.032,.032))
        edge.append((x, horizon-relief*wave))
    base = mix(lit((60,89,84),m['k']),m['haze'],.43 if near else .67)
    p = Pen(c)
    p.poly(edge+[(2800,horizon+40),(-400,horizon+40)],base,False)
    for i in range(2,len(edge)-3):
        x,y=edge[i]
        if edge[i-1][1]>y and edge[i+1][1]>=y:
            end=(x+rng.uniform(45,110),horizon+10)
            p.poly([(x,y),edge[i+1],edge[i+2],end,(x+22,(y+horizon)*.5)],
                   shade(base,.83),False,a=.62)


def cloudbank(c,m,seed,level):
    rng=random.Random(seed)
    sky=m['sky']
    crest=mix(sky[-1][1],(255,239,210),.45 if not m['win_night'] else .05)
    belly=mix(sky[0][1],m['haze'],.57)
    p=Pen(c)
    for j in range(6):
        x=-510+j*608+rng.uniform(-165,145); y=level+rng.uniform(-94,84)
        w=rng.uniform(205,480); h=rng.uniform(23,64)
        outline=[(x,y),(x+w*.10,y-h*.25),(x+w*.18,y-h*.32),(x+w*.25,y-h*.75),
                 (x+w*.32,y-h*.87),(x+w*.41,y-h*.62),(x+w*.52,y-h*1.08),
                 (x+w*.6,y-h),(x+w*.69,y-h*.43),(x+w*.79,y-h*.47),(x+w*.91,y-h*.16),
                 (x+w,y),(x+w*.67,y+h*.07),(x+w*.24,y+h*.11)]
        p.curve(outline,crest,False,a=.37)
        p.curve([(x+w*.07,y),(x+w*.27,y-h*.29),(x+w*.39,y-h*.25),
                 (x+w*.54,y-h*.60),(x+w*.66,y-h*.33),(x+w*.82,y-h*.16),
                 (x+w*.97,y),(x+w*.51,y+h*.09)],belly,False,a=.34)


def palm(c,m,x,y,h,seed):
    rng=random.Random(seed);p=Pen(c,m['k']); lean=h*rng.uniform(-.15,.15)
    tip=(x+lean,y-h*.82)
    p.taper([(x,y),(x+lean*.21,y-h*.28),(x+lean*.69,y-h*.57),tip],
            h*.038,h*.021,(99,91,67))
    for j in range(8):
        a=rng.uniform(-.13,.13)+j*math.pi/7; length=h*rng.uniform(.20,.33)
        dx=math.cos(a)*length; dy=(.58*math.sin(a)-.43)*length
        mid=(tip[0]+dx*.51,tip[1]+dy*.56-length*.25)
        end=(tip[0]+dx,tip[1]+dy+length*.22)
        color=rng.choice([(58,94,64),(74,106,61),(87,119,67),(69,108,74)])
        p.line([tip,mid,end],color,max(1,h*.009),smooth_=True)
        for i in range(1,15):
            u=i/15;v=1-u
            xx=v*v*tip[0]+2*u*v*mid[0]+u*u*end[0]; yy=v*v*tip[1]+2*u*v*mid[1]+u*u*end[1]
            leaf=length*(.13+.29*math.sin(u*math.pi))
            for side in (-1,1):
                p.taper([(xx,yy),(xx+dx*.077+side*leaf*.14,yy+side*leaf*.30),
                         (xx+dx*.12+side*leaf*.24,yy+leaf*(.77+side*.32))],
                        max(1,h*.011),.45,shade(color,1+side*.12))


def bamboo(c,m,x,y,h,seed):
    rng=random.Random(seed);p=Pen(c,m['k'])
    for j in range(7):
        xx=x+rng.uniform(-.12,.12)*h; lean=rng.uniform(-.31,.31)*h; ht=h*rng.uniform(.69,1)
        stem=(83,103,63);p.taper([(xx,y),(xx+lean*.37,y-ht*.54),(xx+lean,y-ht)],ht*.014,2,stem)
        for i in range(2,8):
            u=i/8; bx=xx+lean*u**1.4; by=y-ht*u
            p.line([(bx-3,by),(bx+3,by-1)],(172,161,104),2)
            direction=(-1)**(i+j); span=ht*rng.uniform(.105,.21)*direction
            p.taper([(bx,by),(bx+span*.54,by-ht*.054),(bx+span,by-ht*.066)],3,1,stem)
            for n in range(6):
                v=(n+1)/7; lx=bx+span*v;ly=by-ht*.063*v**.6
                ex=lx+span*.23;ey=ly+ht*rng.uniform(-.067,.088)
                p.poly([(lx,ly),((lx+ex)*.5, (ly+ey)*.5-4),(ex,ey),
                        ((lx+ex)*.5,(ly+ey)*.5+3)],rng.choice([(49,87,62),(65,102,66),(87,120,73)]),False)


def stilt_home(c,m,x,y,h,lit_window):
    from .built_scenery import box, roof, posts, window
    c.save();c.translate(x,y);c.scale(h,h);p=Pen(c,m['k'],ol=.006)
    wood=(143,98,61)
    posts(p,[(xx,d) for xx in (-.69,-.28,.10,.45) for d in (0,.28)],0,.39,.034,wood)
    box(p,-.72,0,.32,1.24,.35,.068,shade(wood,.72))
    box(p,-.66,.016,.387,1.02,.31,.371,wood)
    for j in range(8):
        z=.40+j*.044
        box(p,-.658,0,z,1.021,.017,.012,shade(wood,.80))
    window(p,-.576,.475,.182,.188,lit_window);window(p,-.289,.475,.177,.188,lit_window)
    p.rect(.134,-.699,.176,.308,shade(wood,.42),False)
    for xx in (-.62,-.36,-.09):
        box(p,xx,-.075,.36,.021,.025,.128,wood)
    box(p,-.66,-.075,.479,.62,.044,.022,wood)
    for j in range(5):
        box(p,.103+j*.018,-.17+j*.028,j*.071,.325-j*.016,.122,.028,wood)
    roof(p,-.78,1.32,-.098,.49,.76,.251,(142,75,51))
    c.restore()


def settee(c,m,x,y,w):
    p=Pen(c,m['k']);z=w*.29
    for dx in (.08,.87):p.rect(x+dx*w,y-29,12,29,(99,71,49),False)
    p.rect(x,y-z-19,w,z,(98,119,110),False,r=15)
    for i in range(3):
        xx=x+19+i*(w-38)/3
        p.rect(xx,y-z-13,(w-47)/3,z*.61,(128,151,136),False,r=11)
        p.rect(xx,y-z*.47,(w-47)/3,z*.21,(149,163,142),False,r=8)
    for xx in (x-4,x+w-22):p.rect(xx,y-z*.64,27,z*.51,(106,128,113),False,r=7)


def paddies(c,m,y0,bottom,vx,seed):
    rng=random.Random(seed)
    p=Pen(c,m['k'])
    def point(b,d):
        return (vx+b*(.15+d*.93)+95*math.sin(d*4), y0+d*(bottom-y0))
    for row,(a,b) in enumerate(zip((0,.061,.154,.31,.55),(.061,.154,.31,.55,1))):
        for i in range(-15,16):
            left=i*385+row%2*145
            color=rng.choice([(121,151,82),(151,161,86),(104,142,90),(143,163,95)])
            wet=(i+row*2)%5==1
            p.poly([point(left,a),point(left+385,a),point(left+385,b),point(left,b)],
                   (113,157,153) if wet else color,False)
            for j in range(1,10):
                u=a+(b-a)*j/10
                p.line([point(left+11,u),point(left+370,u)],(194,209,173) if wet else shade(color,1.16),
                       1+u*2,.57)
            p.line([point(left,a),point(left,(a+b)*.5),point(left,b)],(91,106,60),1+5*b)
        p.line([point(-6500,b),point(6500,b)],(98,106,60),2+b*6)


def waterlight(c,m,y0,y1,x,seed):
    rng=random.Random(seed)
    tint=mix(m['sky'][-1][1],(255,223,177),.29)
    for _ in range(270):
        u=rng.random(); yy=y0+(y1-y0)*u
        xx=x+rng.gauss(0,43+u*158)
        r=(2+u*17)*rng.uniform(.4,1.6)
        fill_ellipse(c,xx,yy,r,.65+u*1.35,tint,rng.uniform(.14,.54))


def fieldstone(c,m,x,y,w,h,rows):
    p=Pen(c,m['k']); rng=random.Random(53)
    for j in range(rows):
        n=14; shift=(j%2)*.47
        for i in range(-1,n):
            a=max(0,(i+shift)/n); b=min(1,(i+1+shift)/n)
            if b<=a: continue
            left=x+a*w; right=x+b*w
            p.poly([(left+2,y+j*h/rows+2),(right-2,y+j*h/rows),
                    (right-3,y+(j+1)*h/rows-1),(left+3,y+(j+1)*h/rows-2)],
                   shade((162,149,121),rng.uniform(.79,1.07)),False)


def forest_floor(c,m,seed):
    rng=random.Random(seed);p=Pen(c,m['k'])
    for _ in range(185):
        x=rng.uniform(-320,2720); y=rng.uniform(558,895)
        if abs(x-940)<180 and y<690: continue
        w=rng.uniform(3,11)*(y/700)
        p.poly([(x-w,y),(x-w*.4,y-3),(x+w,y-4),(x+2,y+1)],
               rng.choice([(129,109,66),(155,126,78),(85,100,65)]),False,a=.74)


def timber(c,m,a,b,w):
    p=Pen(c,m['k']); dx=b[0]-a[0];dy=b[1]-a[1]; length=math.hypot(dx,dy)
    nx,ny=-dy/length*w/2,dx/length*w/2
    def at(u,f):return (a[0]+dx*u+nx*f,a[1]+dy*u+ny*f)
    p.poly([at(0,-1),at(1,-1),at(1,1),at(0,1)],(89,63,44),False)
    p.poly([at(0,-1),at(1,-1),at(1,-.48),at(0,-.48)],(149,109,72),False)
    for f in (.06,.54):
        p.line([at(.03,f),at(.26,f+.13),at(.58,f-.16),at(.96,f+.08)],(64,49,38),1.8)


def cabinet(c,m,x,y,w,h,colors):
    p=Pen(c,m['k']); wood,trim=colors
    p.poly([(x+w,y),(x+w+27,y-12),(x+w+27,y-h-12),(x+w,y-h)],shade(wood,.66),False)
    p.rect(x,y-h,w,h,wood,False)
    for j in range(3):
        xx=x+8+j*w/3
        p.rect(xx,y-h+12,w/3-16,h-25,shade(wood,.69),False)
        p.rect(xx+4,y-h+17,w/3-24,h-36,shade(wood,1.04),False)
        p.line([(xx+w/3-44,y-h+30),(xx+w/3-31,y-h+30)],trim,3)
    p.poly([(x-6,y-h),(x+w+5,y-h),(x+w+34,y-h-14),(x+24,y-h-14)],trim,False)
    p.rect(x-6,y-h,w+11,8,shade(trim,.73),False)


def shelf(c,m,x,y,w):
    p=Pen(c,m['k'])
    for xx in (x+21,x+w-27):
        p.poly([(xx,y),(xx+24,y),(xx,y+31)],(106,79,56),False)
    p.rect(x,y-6,w,10,(168,128,84),False)


def runner(c,m,x,y,w,h,col):
    p=Pen(c,m['k'])
    def at(u,v):return (x+(u-.5)*w*(.83+.17*v),y+h*v)
    p.poly([at(0,0),at(1,0),at(1,1),at(0,1)],col,False)
    for v in (.08,.15,.82,.90):
        p.line([at(.008,v),at(.992,v)],(203,175,119),2.8)
    for i in range(17):
        u=(i+.5)/17
        p.poly([at(u-.022,.47),at(u,.27),at(u+.022,.47),at(u,.67)],shade(col,1.48),False)


def wallmap(c,m,x,y,w,h):
    p=Pen(c,m['k']);p.rect(x-5,y-5,w+10,h+10,(112,90,62),False);p.rect(x,y,w,h,(202,192,151),False)
    for col,pts in [((129,151,111),[(.08,.12),(.29,.09),(.48,.19),(.42,.43),(.26,.61),(.11,.56)]),
                    ((146,159,115),[(.49,.22),(.75,.18),(.90,.36),(.82,.53),(.66,.62),(.57,.85),(.48,.73)])]:
        p.poly([(x+a*w,y+b*h) for a,b in pts],col,False)
    p.line([(x+.22*w,y+.14*h),(x+.35*w,y+.34*h),(x+.33*w,y+.50*h),(x+.54*w,y+.71*h)],
           (80,141,152),3,smooth_=True)
    for i in range(3):p.rect(x+8,y+h-10-i*5,w*(.25-.035*i),2,(115,113,90),False)
