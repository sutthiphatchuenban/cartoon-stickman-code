"""Ink accents, tapered strokes and action timing in 1920 x 800 screen space."""
import math, random
from math import pi, sin, cos, tau, exp
from .core import W,H,src,mix,clamp,fill_ellipse
import cairo

PAPER=(255,238,193)
INK=(32,29,45)

def shape(c,pts,col,a):
    c.new_path()
    c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    c.close_path()
    src(c,col,a);c.fill()

def stroke(c,pts,col,width,a=1):
    """Envelope across a curved centre line, with pressure strongest near the tip."""
    left=[];right=[]
    for j,(x,y) in enumerate(pts):
        x0,y0=pts[max(0,j-1)];x1,y1=pts[min(len(pts)-1,j+1)]
        dx=x1-x0;dy=y1-y0;v=j/(len(pts)-1)
        k=width*(.024+sin(pi*v)**.68*(.31+.43*v))/max(.01,math.hypot(dx,dy))
        left.append((x-dy*k,y+dx*k));right.append((x+dy*k,y-dx*k))
    shape(c,left+right[::-1],col,a)

def spark(c,x,y,r,col,a,rotation=0):
    pts=[]
    for j in range(8):
        theta=rotation+j*pi/4
        size=r*(.24 if j%2 else 1 if j%4 else .69)
        pts.append((x+cos(theta)*size,y+sin(theta)*size))
    shape(c,pts,col,a)

def streaks(c,t,a,col=PAPER,horizontal=False):
    rng=random.Random(801)
    for i in range(46):
        progress=(t*rng.uniform(.95,1.86)+rng.random())%1
        theta=i*2.4+rng.random()*.29
        start=.25+.35*rng.random()+progress*.5
        w=rng.uniform(4,22)
        y=rng.uniform(0,H)
        if horizontal:
            x=progress*(W+910)-810
            pts=[(x+j*90,y+sin(j*.42+i)*2) for j in range(10)]
        else:
            pts=[(960+cos(theta)*(start+j*.066)*1060,400+sin(theta)*(start+j*.066)*476) for j in range(10)]
        alpha=a*sin(pi*progress)**.65
        stroke(c,[(x+3,y+4) for x,y in pts],INK,w+5,.49*alpha)
        stroke(c,pts,col,w,alpha*.94)

def slashes(c,t,a,col,acc,cross):
    for i in range(2 if cross else 1):
        v=((t-.12*i+.05)%1.2)/1.2
        end=1-(1-min(1,v*2.75))**3
        tail=clamp((v-.32)/.68)**1.55
        for j in range(4):
            pts=[]
            for k in range(35):
                q=tail+(end-tail)*k/34
                x=141+1634*q
                y=692-566*q-115*sin(pi*q)+[0,-52,38,61][j]*(.26+sin(pi*q))
                pts.append((x,H-y if i else y))
            alpha=a*min(1,v*14,(1-v)*3)
            w=(59,12,7,3)[j]
            stroke(c,pts,INK,w+7,alpha*.62)
            stroke(c,pts,col,w,alpha)
            if j==0:stroke(c,[(x,y-6) for x,y in pts],acc,14,alpha)
        for j in range(12):
            q=(j*.618)%1
            if tail<q<end:
                x=141+1634*q;y=692-566*q-115*sin(pi*q)
                spark(c,x,(H-y if i else y)+sin(j*13)*105*v,17*sin(pi*v),acc,a,j*.4)

def constellation(c,t,a,col,acc):
    # Broken chains of stars at different depths, without a rectangular grid.
    for j,chain in enumerate([[(121,345),(292,128),(438,178),(555,96),(702,193)],
                             [(1104,220),(1226,133),(1392,266),(1490,184),(1751,243),(1674,396),(1490,184)],
                             [(904,635),(1120,563),(1241,675),(1460,626)]]):
        prev=None
        for k,(x,y) in enumerate(chain):
            x+=12*sin(t*.52+j);y+=8*cos(t*.64+j)
            if prev:
                c.move_to(*prev);c.line_to(x,y);src(c,col,.55*a);c.set_line_width(2.8);c.stroke()
            v=.5+.5*sin(t*(1.65+j*.3)+k*2)
            spark(c,x,y,12+v*19,col,a,.18)
            fill_ellipse(c,x,y,4,4,acc,a)
            prev=x,y

def marker(c,u,col,mode):
    # Cut paper silhouettes with a small offset print shadow.
    for dx,dy,tone in ((5,8,INK),(0,0,PAPER)):
        pts=[]
        for j in range(28):
            ang=j*tau/28
            r=1+.045*sin(ang*3+1)+.025*cos(ang*7)
            pts.append((dx+cos(ang)*95*r,dy+sin(ang)*80*r))
        shape(c,pts,tone,.96)
    stroke(c,[(-76+i*12,51+sin(.26*i)*14) for i in range(13)],col,9,.8)
    for i in range(3):
        ang=-2.82+i*.31
        r=114+sin(pi*u*2+i)*7
        stroke(c,[(cos(ang)*(r+j*6),sin(ang)*(r+j*6)) for j in range(6)],PAPER,9)

def framing(c,fn,opts):
    """A narrow bevel along foreground silhouettes, cut out of the original mask."""
    c.push_group_with_content(cairo.CONTENT_COLOR_ALPHA)
    fn(c,**opts)
    mask=c.pop_group()
    c.save()
    c.translate(6,8)
    src(c,INK,.58);c.mask(mask)
    c.restore()
    c.set_source(mask);c.paint()
    c.push_group_with_content(cairo.CONTENT_COLOR_ALPHA)
    src(c,(242,189,115),.44);c.mask(mask)
    c.set_operator(cairo.OPERATOR_DEST_OUT)
    c.translate(5,6);c.set_source_rgba(0,0,0,1);c.mask(mask)
    c.pop_group_to_source();c.paint()

def wipe(c,u,a,direction):
    x=-154+(W+308)*(u*u*(3-2*u))
    edge=[(x+68*sin(j*.082)+9*sin(j*1.64)+4*sin(3*j),j*8-4) for j in range(102)]
    if direction<0:c.translate(W,0);c.scale(-1,1)
    shape(c,[(-300,-4),*edge,(-300,H+4)],(0,0,0),a)
    stroke(c,edge,PAPER,9,a)
    stroke(c,[(x+18,y) for x,y in edge],INK,5,a)

def rain(c,t,n,speed,length,col,a,wind,seed):
    rng=random.Random(seed)
    for i in range(n):
        x0=rng.uniform(-260,W+260);y0=rng.uniform(0,H)
        depth=rng.uniform(.46,1.45)
        h=length*depth
        y=(y0+t*speed*depth)%(H+h)-h
        x=x0+y*wind+18*sin(t*1.8+x0*.002)
        w=depth**2*1.64
        x1=x+h*wind
        shape(c,[(x,y),(x1+w,y+h*.96),(x1,y+h),(x1-w,y+h*.96)],col,a*.64*depth)
    for i in range(max(3,n//16)):
        x=rng.uniform(0,W);y=rng.uniform(646,H)
        q=(rng.random()+t*rng.uniform(2,4))%1
        if q>.7:continue
        for d in (-1,1):
            stroke(c,[(x+d*(q+j*.023)*19,y-52*(q+j*.023)*(.71-q-j*.023)) for j in range(5)],col,3,a*(1-q))
        c.save();c.translate(x,y);c.scale(1,.21)
        c.arc(0,0,25*q,0,tau);src(c,col,a*(.76-q));c.set_line_width(3);c.stroke();c.restore()

def grade(c,top,bottom,a):
    g=cairo.LinearGradient(W*.22,0,W*.36,H)
    for offset,tone,opacity in ((0,top,.31),(.52,mix(top,bottom,.45),.135),(1,bottom,.36)):
        g.add_color_stop_rgba(offset,*(v/255 for v in tone),a*opacity)
    c.set_source(g);c.paint()

def shafts(c,x,t,a,moon):
    color=(189,221,248) if moon else PAPER
    for j in range(5):
        top=x+(j-2)*(66 if moon else 29)
        base=top+(-408 if moon else 34*(j-2))+7*sin(t*.65+j)
        w=(16,26,8,28,13)[j]
        c.move_to(top-w,0);c.line_to(top+w,0)
        c.line_to(base+w*1.86,H);c.line_to(base-w*1.86,H);c.close_path()
        g=cairo.LinearGradient(top,0,base,H)
        for v,opacity in ((0,.27),(.24,.16),(.88,.035),(1,.008)):
            g.add_color_stop_rgba(v,*(i/255 for i in color),opacity*a)
        c.set_source(g);c.fill()
        for i in range(7):
            q=(.153*i+.317*j-t*(.039+i*.002))%1
            xx=top+(base-top)*q+w*sin(i*4+t*.65)
            spark(c,xx,q*H,2+3*sin(pi*q),color,.67*a*sin(pi*q),q*3)
