"""Background paintings. Keep all distant shapes outside the surveyed acting area."""
from math import sin,cos,pi,tau
from random import Random
from zlib import crc32
import cairo
from .core import src,mix,shade,lit,fill_ellipse,round_line,vgrad
from . import set_paint as art

# Zenith, high sky, low sky, horizon, shadow, key light.
LIGHT={
 'day':((53,119,166),(99,181,207),(183,222,220),(255,237,196),(38,59,82),(255,233,175)),
 'dusk':((57,49,102),(147,81,124),(242,127,90),(255,213,128),(52,34,72),(255,165,84)),
 'night':((6,14,40),(18,40,82),(34,67,101),(68,106,129),(10,18,43),(142,192,243)),
 'horror':((8,10,21),(19,40,46),(37,68,64),(131,153,114),(8,13,26),(159,195,154)),
 'memory':((118,132,149),(169,177,172),(236,216,176),(255,242,209),(74,53,51),(255,228,159)),
 'firstlight':((59,74,132),(159,147,184),(245,173,158),(255,225,177),(49,45,86),(255,202,166)),
 'overcast':((50,67,89),(100,130,147),(165,183,184),(203,212,205),(31,49,63),(204,219,223)),
 'golden':((84,113,157),(221,147,85),(255,193,93),(255,236,156),(87,46,47),(255,185,73)),
 'bluehour':((17,30,76),(46,74,147),(98,121,182),(225,158,153),(26,25,69),(169,193,255)),
 'misty':((91,129,146),(153,193,188),(199,223,207),(245,239,209),(41,69,77),(221,237,196))
}

def palette(base,layout,mood,seed):
    zenith,high,low,rim,shadow,key=LIGHT[mood]
    salt=crc32(layout.encode())
    fc,fa=base['fog']
    return dict(base,seed=seed,place_seed=salt,time=mood,shade_ink=shadow,key_light=key,
                sky=((0,zenith),(.43,high),(.81,low),(1,rim)),haze=mix(low,rim,.23),
                fog=(mix(fc,low,.32),fa*(.93 if mood=='misty' else .54)))

def poly(c,points,color,alpha=1):
    c.new_path();c.move_to(*points[0])
    for pt in points[1:]:c.line_to(*pt)
    c.close_path();src(c,color,alpha);c.fill()

def block(c,x,y,w,h,color,alpha=1):
    c.rectangle(x,y,w,h);src(c,color,alpha);c.fill()

def sky_detail(c,m,h,seed):
    rng=Random(seed)
    dark=m['win_night']; key=m['key_light']
    if m['stars']:
        for _ in range(164):
            x=rng.uniform(-220,2500);y=rng.uniform(-100,h*.63)
            size=rng.uniform(.6,2.5)
            fill_ellipse(c,x,y,size,size,(231,241,255),rng.uniform(.24,.82))
    if m['celestial']:
        x=310+seed%1240
        y=h*(.66 if m['celestial']=='sunset' else .24)
        radius=36 if dark else 49
        g=cairo.RadialGradient(x,y,0,x,y,radius*5)
        for pos,alpha in ((0,.5),(.26,.22),(1,0)):
            g.add_color_stop_rgba(pos,*(v/255 for v in key),alpha)
        c.set_source(g);c.paint()
        disc=mix(key,(255,249,214),.67)
        fill_ellipse(c,x,y,radius,radius,disc,.94)
        if dark:
            for dx,dy,r in ((-12,9,9),(7,-17,5),(20,6,7)):
                fill_ellipse(c,x+dx,y+dy,r,r,m['haze'],.24)
    art.cloudbank(c,m,seed,max(46,h*.38))
    for j in range(12):
        x=rng.uniform(-380,2380);y=rng.uniform(h*.24,h*.77)
        w=rng.uniform(80,452); thick=rng.uniform(3,16)
        poly(c,[(x,y),(x+w*.3,y-thick),(x+w*.62,y-thick*.55),(x+w,y+2),
                (x+w*.48,y+thick*.32)],key,.09 if dark else .28)

def panorama(c,m,v,p):
    h=v.horizon
    if h<-80:return
    family=p.family
    seed=m['place_seed']+int((v.s+2*v.c)*791)
    rng=Random(seed)
    c.save();c.rectangle(-320,-160,3040,h+160);c.clip()
    sky_detail(c,m,h,seed)
    rural=family in ('orchard','delta','estuary','upland','fable','ruins','fieldlab')
    urban=family in ('port','rail','campus','food','civic','orbit','stage')
    relief=335 if family in ('upland','ruins','fable') else 126 if rural else 70
    art.ridge(c,m,h,relief,seed)
    if rural:art.ridge(c,m,h+12,relief*.59,seed+14,True)
    far=mix(lit((46,72,94),m['k']),m['haze'],.46)
    mid=mix(lit((38,73,69),m['k']),m['haze'],.26)
    lamp=(255,195,99) if m['lights'] else mix(far,m['shade_ink'],.58)
    if urban:
        x=-345
        while x<2700:
            w=rng.randint(54,152);y=h-rng.randint(48,187 if family in ('orbit','civic') else 113)
            col=mix(far,m['haze'],rng.uniform(.0,.26))
            block(c,x,y,w,h-y,col)
            block(c,x+w*.76,y,w*.24,h-y,shade(col,.84))
            block(c,x+12,y-9,w*.44,10,col)
            if family=='orbit':
                round_line(c,[(x+w*.5,y),(x+w*.5,y-42)],far,3)
                fill_ellipse(c,x+w*.5,y-43,4,4,lamp)
            for j in range(2,int(w/13)):
                for i in range(1,int((h-y)/19)):
                    if rng.random()>.64:block(c,x+j*12,y+i*16,6,7,lamp,.68)
            x+=w+rng.randint(0,24)
    if family in ('port','rail'):
        for x in (-70,730,1720,2210):
            y=h-rng.randint(115,182)
            poly(c,[(x-29,h),(x,y),(x+17,y),(x+43,h),(x+29,h),(x+8,y+26),(x-17,h)],mid)
            round_line(c,[(x-54,y+4),(x+176,y+4)],mid,10)
            round_line(c,[(x-41,y),(x+7,y-38),(x+159,y)],mid,4)
            round_line(c,[(x+108,y),(x+108,y+61)],mid,3)
    if not urban or family in ('campus','food','stage'):
        for j in range(17):
            x=j*188-390+rng.randrange(100); w=rng.uniform(90,183)
            y=h-rng.uniform(22,75)
            if family in ('upland','fieldlab','ruins','orchard'):continue
            block(c,x,y,w,h-y,far)
            pitch=rng.uniform(26,70)
            poly(c,[(x-14,y),(x+w*.33,y-pitch),(x+w*.75,y-pitch),(x+w+18,y)],mid)
            poly(c,[(x-14,y),(x+w*.33,y-pitch),(x+w*.65,y)],mix(far,mid,.46))
            for i in range(3):block(c,x+14+i*w*.28,y+8,w*.15,14,lamp,.68)
    for j in range(59):
        x=-368+j*54+rng.randint(-22,22)
        height=rng.uniform(12,56) if urban else rng.uniform(23,95)
        if family in ('upland','fieldlab','ruins'):
            for k in range(3):
                y=h-height*(1.66-.41*k);w=height*(.27+.085*k)
                poly(c,[(x-w,y+height*.89),(x,y),(x+w,y+height*.89)],mid)
        else:
            col=mix(mid,far,rng.random()*.5)
            for i in range(4):
                xx=x+i*17;yy=h-height*rng.uniform(.06,.63)
                fill_ellipse(c,xx,yy,29,height*.55,col)
            block(c,x-18,h-height*.42,90,height*.45,col)
    if family in ('delta','estuary','orchard','fair'):
        for x in (-120,315,1480,2150):
            art.palm(c,m,x+rng.randint(-90,75),h+17,rng.randint(98,195),seed+x)
    if family in ('fair','food','craft','stage'):
        for x in range(-480,2800,540):
            pts=[(x+i*27,h-174+57*sin(pi*i/20)) for i in range(21)]
            round_line(c,pts,mid,3)
            for i,(xx,yy) in enumerate(pts[1::2]):
                col=lit(((203,71,51),(237,171,63),(44,149,140))[i%3],m['k'])
                poly(c,[(xx-10,yy-2),(xx+11,yy+1),(xx+3,yy+29)],col)
    c.restore()

def surface(c,m,h,seed,kind):
    rng=Random(seed);c.save()
    c.rectangle(-320,h,3040,960-h);c.clip()
    for j in range(218):
        x=rng.uniform(-340,2660);y=rng.uniform(max(h,-150),940)
        d=(y-h)/(960-h)
        w=(.18+d)*rng.uniform(7,86)
        col=m['shade_ink'] if j%3 else m['key_light']
        poly(c,[(x,y),(x+w*.4,y-3*d),(x+w,y+2*d),(x+w*.61,y+6*d)],col,.17)
        if kind=='grass' and j%2:
            for i in (-1,0,1):
                poly(c,[(x,y),(x+i*10*d,y-(12-abs(i)*4)*d),(x+4*d,y)],col,.36)
    g=cairo.LinearGradient(0,h,0,960)
    for pos,alpha in ((0,.29),(.18,.04),(.53,0),(1,.32)):
        col=m['key_light'] if pos<.3 else m['shade_ink']
        g.add_color_stop_rgba(pos,*(i/255 for i in col),alpha)
    c.set_source(g);c.paint();c.restore()

def room_trim(c,m,fy,wall,kind):
    shadow=m['shade_ink']; key=m['key_light']
    block(c,170,87,1660,14,shadow,.49)
    block(c,170,102,1660,4,key,.32)
    for x in (187,1812):
        block(c,x-9,88,18,fy-88,shadow,.45)
        block(c,x-6,92,4,fy-101,key,.41)
    if kind!='planks':
        for x in range(195,1770,146):
            block(c,x,fy-144,132,97,shadow,.26)
            block(c,x+4,fy-140,125,89,wall,.84)
            block(c,x,fy-47,132,3,key,.33)
    sx=364+m['place_seed']%1100
    for i in range(3):
        x=sx+i*94
        poly(c,[(x,109),(x+79,109),(x-144,fy),(x-242,fy)],key,.075)
        poly(c,[(x-242,fy),(x-144,fy),(x-228,fy+115),(x-362,fy+115)],key,.14)
    block(c,172,fy-13,1656,12,shadow,.55)

def finish(c,m,inside):
    # World-space light on the cached set only, never over actors or titles.
    x=230+m['place_seed']%1460
    dark=m['win_night']
    g=cairo.RadialGradient(x,123,25,x,123,1030 if inside else 1540)
    light=(255,178,91) if inside and m['lights'] else m['key_light']
    for off,tone,alpha in ((0,light,.16 if dark else .115),(.39,light,.013),(.72,m['shade_ink'],.05),(1,m['shade_ink'],.24)):
        g.add_color_stop_rgba(off,*(v/255 for v in tone),alpha)
    c.set_source(g);c.paint()
    if inside:
        for x in (-320,2720):
            g=cairo.LinearGradient(x,0,420 if x<0 else 1510,0)
            g.add_color_stop_rgba(0,.035,.035,.085,.63)
            g.add_color_stop_rgba(1,.035,.035,.085,0)
            c.set_source(g);c.paint()

def outskirts(c,m,v,p):
    """Distant verge behind the outermost working plots."""
    if v.horizon<0:return
    rng=Random(m['place_seed'])
    y=v.horizon
    wet=p.family in ('estuary','port')
    rural=p.family in ('delta','upland','orchard','fable','ruins','fieldlab')
    if wet:
        block(c,-320,y,3040,76,lit((61,139,155),m['k']))
        for j in range(116):
            x=rng.uniform(-340,2650);yy=rng.uniform(y+3,y+72)
            block(c,x,yy,rng.uniform(12,131),rng.uniform(1,4),m['key_light'],.43)
    elif rural:
        for i in range(4):
            yy=y+18*i
            col=lit(((94,133,80),(164,161,85),(111,149,95),(184,164,97))[i],m['k'])
            edge=[(-350+j*61,yy+11*sin(j*.42+i)+4*cos(j*.15)) for j in range(53)]
            poly(c,edge+[(2830,yy+24),(-350,yy+24)],col,.72)
            round_line(c,edge,m['key_light'],2,.41)
    else:
        wall=mix(m['haze'],m['shade_ink'],.57)
        block(c,-320,y,3040,67,wall)
        block(c,-320,y+64,3040,5,m['shade_ink'],.74)
        for x in range(-320,2720,122):
            block(c,x,y+3,117,53,m['key_light'],.13)
            block(c,x+6,y+9,103,40,wall)
            block(c,x-4,y-7,9,70,m['shade_ink'],.42)
    if not wet:
        for j in range(28):
            x=rng.uniform(-355,2700);yy=y+rng.uniform(71,99)
            if abs(x-960)<225:continue
            for i in range(5):
                r=rng.uniform(12,41)
                col=mix(lit((42,94,66),m['k']),m['haze'],.24+i*.042)
                fill_ellipse(c,x+i*21,yy-r*.48,r,r*.72,col)
                fill_ellipse(c,x+i*21-5,yy-r*.90,r*.63,r*.21,m['key_light'],.21)

def marina_ship(c,m,x,y,width,cargo):
    """Waterline at (x,y), the beam stays inside the surveyed berth."""
    from .core import Pen
    c.save();c.translate(x,y);c.scale(width/300,width/300)
    p=Pen(c,m['k'],ol=3)
    white=(242,238,214);blue=(33,61,87);red=(183,67,43);glass=(73,153,176)
    if cargo:
        p.rect(-122,-115,68,74,white)
        p.rect(-132,-116,87,26,white)
        for i in range(5):p.rect(-125+15*i,-112,11,12,blue,False)
        p.rect(-105,-151,10,35,blue)
        p.line([(-123,-138),(-74,-138)],blue,4)
        for i in range(3):
            for j in range(1+(i!=2)):
                xx=-49+58*i;yy=-83-j*34
                p.rect(xx,yy,56,34,(red,glass,(211,151,48),blue)[i+j])
                for k in range(6):p.line([(xx+7+k*8,yy+5),(xx+7+k*8,yy+29)],blue,2,.45)
        p.poly([(-143,-61),(84,-61),(103,-72),(148,-72),(122,-18),(106,0),(-115,0)],blue)
        p.poly([(-125,-18),(122,-18),(106,0),(-115,0)],red)
        for j in range(6):p.circ(-105+j*39,-44,4,white,False)
    else:
        p.line([(-18,-47),(-18,-222)],blue,5)
        p.poly([(-25,-212),(-25,-66),(-136,-66),(-100,-105)],white)
        p.poly([(-11,-192),(111,-66),(-11,-66)],white)
        p.poly([(-11,-166),(72,-78),(-11,-106)],glass,False)
        p.poly([(-18,-220),(31,-211),(-18,-202)],red)
        p.rect(-72,-59,109,27,white,r=8)
        for j in range(4):p.rect(-63+j*24,-54,19,13,blue,r=3)
        p.poly([(-144,-45),(46,-36),(147,-54),(102,-4),(-110,-4)],white)
        p.poly([(-127,-23),(126,-29),(101,0),(-111,0)],blue)
        for j in range(5):p.circ(-71+j*33,-31,4,blue,False)
    for j in range(5):
        xx=-126+j*49
        p.line([(xx,6+j%2*6),(xx+35,5+j%2*6)],white,3,.74)
    c.restore()
