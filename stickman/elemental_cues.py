"""Positional, diegetic one-shots. A gesture supplies a spine; the medium animates it."""
from math import sin, cos, pi, tau, hypot
from .core import Pen, W, H, clamp, mix, shade, smooth, smooth_line, fill_ellipse, taper


def gesture(mode,s,n,total,u):
    lane=n-(total-1)/2
    angle=tau*n/total
    if mode=="scan":  # A travelling curtain combs a broad strip of the set.
        return -180+360*u+48*(s-.5)+20*lane, (s-.5)*146+8*lane
    if mode=="lock":
        side=(-1)**n; r=(1-.83*s)*(1-.55*smooth(u))
        return side*(22+165*r), (30*lane+side*sin(pi*s)*76)*r
    if mode=="progress":
        return -150+310*s, 13*lane-45*s*s+14*sin(s*tau)
    if mode=="route":
        return -175+352*s, 14*lane+45*sin(s*tau*1.1-.4)-54*s
    if mode=="confirmed":  # An upward-opening crown, landing at the supplied position.
        return (30*lane)*(s+.24), -125*s+50*s*s+12*abs(lane)*s
    if mode=="question":  # A searching stalk doubles back as the answer slips away.
        a=-pi/2+s*1.25*pi
        return 12*lane+(32+30*s)*cos(a), 36-114*s+43*sin(a)
    if mode=="compare":
        side=(-1)**n
        return side*(110-56*sin(pi*s)), 60-119*s+16*(n//2)
    if mode=="countdown":
        a=angle+s*.68+u*.36
        r=(95-63*s)*(1-.60*u)
        return r*cos(a),r*sin(a)*.74-17*s
    if mode=="pin":
        return 23*lane*(1-s)+26*sin(s*pi+lane), -185*(1-s*s)
    a=angle+.35*sin(s*pi)
    return (14+142*s)*cos(a), (12+88*s)*sin(a)


def spine(mode,crest,s,n,total,u):
    x,y=gesture(mode,s,n,total,u)
    lane=n-(total-1)*.5
    if crest=="loom":   # The two sheds alternately cross.
        return x+9*sin(tau*s),y+16*(-1)**n*cos(1.5*tau*s)
    if crest=="lens":   # Refraction through a gathering caustic.
        squeeze=.45+1.30*abs(2*s-1)
        return x*squeeze,y-30*sin(pi*s)
    if crest=="reed":   # Splayed, unequal lengths like reeds bending in wind.
        return x*(.70+.08*n)+lane*(16*s+7),y+lane*11*s
    if crest=="coil":
        a=s*1.6*tau+u*2+n*.55
        return x+29*cos(a),y+23*sin(a)
    a=lane*.20+.42*sin(pi*u)
    return x*cos(a)-y*sin(a),x*sin(a)+y*cos(a)


def water(p,pts,v,n,col,light,dark):
    # Curling sheets with a foamy lip, thin at the root and folded at the front.
    top=[]; bottom=[]
    for m,(x,y) in enumerate(pts):
        f=m/(len(pts)-1); q=pts[min(m+1,len(pts)-1)]
        prev=pts[max(0,m-1)];dx=q[0]-prev[0];dy=q[1]-prev[1];l=hypot(dx,dy) or 1
        width=(2+12*sin(pi*f)**.75)*(1+.29*sin(f*9-v*11+n))
        nx=-dy/l;ny=dx/l
        top.append((x+nx*width,y+ny*width));bottom.append((x-nx*width*.55,y-ny*width*.55))
    p.curve(top+bottom[::-1],col,False,.81,tension=.45)
    if len(pts)>8:
        smooth_line(p.c,bottom[2:-2:2],dark,2,.61)
    smooth_line(p.c,top[-7:],light,3,.94)
    x,y=pts[-1]
    for j in range(3):
        a=2.2*j+n;dist=8+14*((v*2+j*.24)%1)
        fill_ellipse(p.c,x+cos(a)*dist,y+sin(a)*dist,4-j*.6,2+j*.5,light,.8)


def fire(p,pts,v,n,col,light,dark):
    taper(p.c,pts,6,2,col,.67)
    for j in range(0,len(pts)-2,2):
        f=j/(len(pts)-1);x,y=pts[j];qx,qy=pts[j+2]
        # Tongues detach upwards even when the underlying gesture sweeps sideways.
        size=(19+17*sin(pi*f))*(.72+.28*sin(v*24+j*2+n))
        tip=(x+size*.46*sin(j+n+v*13),y-size)
        p.curve([(x-6,y+3),(x-7,y-.35*size),tip,(qx+4,qy-7),(qx,qy+3)],
                col if j%4 else dark,False,.9,tension=.52)
        p.poly([(x-3,y),(tip[0]*.43+x*.57,y-size*.59),(qx,qy)],light,False,.92)
    x,y=pts[-1]
    for j in range(3):
        f=(v*2.7+j*.32)%1
        fill_ellipse(p.c,x+12*sin(n+j+f*2),y-37*f,1.8,3.8,light,1-f)


def vine(p,pts,v,n,col,light,dark):
    taper(p.c,pts,6,1.6,dark)
    for j in range(2,len(pts)-1,3):
        x,y=pts[j]; x1,y1=pts[j+1]; dx=x1-x;dy=y1-y
        l=hypot(dx,dy) or 1; dx/=l;dy/=l
        side=(-1)**(n+j); size=(10+12*(1-j/len(pts)))*min(1,v*6)
        ex=x+(dx*.4-dy*side)*size;ey=y+(dy*.4+dx*side)*size
        p.curve([(x,y),((x+ex)/2+dx*size*.34,(y+ey)/2+dy*size*.34),
                 (ex,ey),((x+ex)/2-dx*size*.21,(y+ey)/2-dy*size*.21)],
                light if j%2 else col,False,tension=.42)
    p.circ(*pts[-1],3.7,light,False)


def echo(p,pts,v,n,col,light,dark):
    # Compression crests propagate normal to the path, with air between the fronts.
    for j in range(1,len(pts)-1,2):
        x,y=pts[j];q=pts[j+1];dx=q[0]-x;dy=q[1]-y
        l=hypot(dx,dy) or 1;dx/=l;dy/=l
        amp=4+(8+11*sin(pi*j/len(pts)))*(1+sin(v*14-j*.58))*.5
        arc=[(x-dy*z*amp-dx*6*z*z,y+dx*z*amp-dy*6*z*z) for z in (-1,-.5,0,.5,1)]
        smooth_line(p.c,arc,col,4.7,.74);smooth_line(p.c,arc[1:4],light,2.1,.95)


def sand(p,pts,v,n,col,light,dark):
    # A moving slip face deposits a low bank; grains fall away in short avalanches.
    bottom=[(x+6,y+(4+12*sin(pi*j/(len(pts)-1)))) for j,(x,y) in enumerate(pts)]
    p.poly(pts+bottom[::-1],dark,False,.64)
    for j,(x,y) in enumerate(pts):
        for m in range(3):
            phase=(v*(1.9+.3*m)+j*.371+m*.21+n*.17)%1
            xx=x+(8+5*m)*phase; yy=y-6+(16+4*m)*phase*phase
            fill_ellipse(p.c,xx,yy,2.7-m*.34,1.6+m*.28,light if m==1 else col,.94)


def frost(p,pts,v,n,col,light,dark):
    joints=pts[::3]+[pts[-1]]
    for j,(start,end) in enumerate(zip(joints,joints[1:])):
        x,y=start;qx,qy=end; dx=qx-x;dy=qy-y;l=hypot(dx,dy) or 1
        nx=-dy/l;ny=dx/l
        w=3+3*(1-j/len(joints))
        p.poly([start,(x+.4*dx+w*nx,y+.4*dy+w*ny),end,
                (x+.4*dx-w*nx,y+.4*dy-w*ny)],col,False)
        p.line([start,end],light,1.8)
        for side in (-1,1):
            size=(8+6*((j+n)%3))*clamp(7*v-.18*j)
            p.poly([start,(x+dx*.6+side*nx*size,y+dy*.6+side*ny*size),
                    (x+.55*dx,y+.55*dy)],light if side==1 else col,False,.9)


MEDIA={
    "tide":(water,(196,251,240)), "ember":(fire,(255,213,118)),
    "grove":(vine,(208,236,136)), "echo":(echo,(245,202,255)),
    "dune":(sand,(255,222,155)), "frost":(frost,(232,251,255)),
}


def landing(p,power,v,col,light,dark):
    """Secondary motion once a falling cue has hit the caller's x/y."""
    if power=="tide":
        for side in (-1,1):
            pts=[(side*q*(25+72*v),-54*(1-v)*sin(pi*q)) for q in (0,.2,.4,.6,.8,1)]
            taper(p.c,pts,7*(1-v)+1,1,light,1-v)
    elif power=="grove":
        for n in range(5):
            x=(n-2)*19*smooth(v*2);y=-(35-7*abs(n-2))*smooth(v*3)
            p.curve([(0,2),(x*.4-6,y*.5),(x,y),(x*.8+5,y*.6)],light if n%2 else col,False)
    elif power=="frost":
        for n in range(7):
            x=(n-3)*14;y=-(15+25*(n%2)+8*cos(n))*smooth(v*4)
            p.poly([(x-8,3),(x+3*(n-3),y),(x+8,1)],col,False)
            p.line([(x,0),(x+3*(n-3),y)],light,1.8)
    elif power=="echo":
        for n in range(3):
            r=10+110*v-11*n
            if r>2:p.ell(0,0,r,r*.18,None,light,a=(1-v)*.85)
    else:
        for n in range(16):
            x=(n-7.5)*(4+5*v)*v
            h=(22+29*abs(sin(n*2.7)))*(1 if power=="ember" else .45)
            y=-4*h*v*(1-v)
            fill_ellipse(p.c,x,y,2+(n%3),2+(power=="ember")*2,light if n%3 else dark,1-v*.7)


from . import ink_fx as ink

def elemental_cue(effect,world,title,col,mode,label):
    power,crest=world.split("_")
    material,highlight=MEDIA[power]
    light=mix(col,highlight,.86);dark=shade(col,.66)
    total={"loom":4,"lens":3,"reed":5,"coil":2,"vane":4}[crest]
    @effect(f"{world}_{mode}",f"{label} — {title}",[world,"positional","story_marker",power,mode],dur=2.4)
    def paint(c,t,u,a,x=None,y=None,**kw):
        if not 0<u<1 or a<=0:return
        c.translate(W/2 if x is None else x,H/2 if y is None else y)
        # Bound group allocation on full-resolution frames; composite once for linear opacity.
        c.rectangle(-350,-310,700,600);c.clip();c.push_group()
        size=1.29-.32*(1-u)**9*cos(16*u)
        c.scale(size,size)
        p=Pen(c,ol=1.8)
        for n in range(total):
            delay=.035*n
            if mode=="countdown":delay=.11*n
            elif mode=="compare":delay=.21*(n%2)+.028*(n//2)
            v=clamp((u-delay)/(1-delay))
            if v<=0:continue
            if mode=="countdown":
                strength=1-smooth((u-(.75-.11*n))/.25)
                if strength<=0:continue
            else:strength=1
            if mode in ("route","scan","pulse"):
                end=clamp(v*1.23);start=max(0,end-(.39+.22*sin(pi*v)))
            elif mode in ("confirmed","pin","lock"):
                end=1-(1-v)**3;start=max(0,(v-.68)*1.6)
            elif mode=="progress":
                # The leading edge advances all the way through the shot.
                end=.02+.98*smooth(v);start=0
            else:
                end=1-(1-v)**1.8;start=0
            if power=="frost":end=clamp(end+.014*sin(end*8*pi))
            elif power=="grove":end=end**1.25
            elif power=="ember":start=max(start,end-.77)
            if end-start<.002:continue
            pts=[spine(mode,crest,start+(end-start)*j/18,n,total,u) for j in range(19)]
            if strength<1:c.push_group()
            ink.stroke(c,[(px+2,py+4) for px,py in pts],ink.INK,14,.65)
            material(p,pts,v,n,col,light,dark)
            ink.stroke(c,pts,light,3.8,.82)
            if power in ("frost","echo","ember"):
                ink.spark(c,*pts[-1],7+5*sin(pi*v),light,.91,v*pi)
            else:
                p.ell(*pts[-1],4,3,light)
            if strength<1:c.pop_group_to_source();c.paint_with_alpha(strength)
        if mode=="pin" and u>.58:
            landing(p,power,(u-.58)/.42,col,light,dark)
        c.pop_group_to_source();c.paint_with_alpha(clamp(a)*smooth(u*10)*smooth((1-u)*7))
