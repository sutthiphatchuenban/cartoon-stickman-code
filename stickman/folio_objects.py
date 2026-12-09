"""Portable story objects: each painter has a five-beat physical sequence."""
import math

from .folio_ink import (
    BRASS, CREAM, GREEN, INK, PALETTES, ROSE, STEEL, STONE, WATER, WOOD,
    illustration, transform,
)


def kettle(d, m, s, t):
    w = (27, 35, 29, 22, 32)[m]
    neck = (15, 23, 12, 14, 21)[m]
    with transform(d.p, 0, 0, angle=-.04 * max(s-2, 0)):
        d.arc(d.dark, 6, (-w+2, 43), (-w-17, 34), (-w-21, 54), (-w+3, 70))
        d.poly(d.base, (w-6, 51), (w+8, 41), (w+15, 25), (w+22, 24), (w+17, 45), (w-1, 69))
        d.soft(d.base, (-neck, 33), (neck, 33), (w, 54), (w-2, 86), (w*.6, 96), (-w*.6, 96), (-w, 84), (-w, 55))
        d.arc(d.dark, 1.6, (-w*.9, 87), (-w*.5, 92), (w*.42, 93), (w*.88, 88))
        d.arc(d.light, 1, (w+3, 48), (w+11, 40), (w+16, 29))
        d.oval(w+18, 26.4, 2.4, 1, d.dark)
        for yy in (48, 65):
            d.oval(-w*.86, yy, 2.6, 3.1, d.dark)
            d.pin(-w*.86, yy, 1.35)
        if m in (0,3,4):
            d.fluting(w*.91, 52, 86, d.base)
        d.arc(d.light, 2, (-w+5, 64), (-w+4, 72), (-w+6, 79))
        if m == 0:
            d.arc(CREAM,1.4,(-6,77),(-2,70),(4,63),(6,58))
            for x,yy,sign in ((-3,72,-1),(0,68,1),(3,64,-1)):
                d.wash(d.light,(x,yy),(x+sign*5,yy-2),(x+sign*7,yy-7),(x+sign*2,yy-5))
        elif m == 1:
            d.arc(CREAM, 2, (-w+2, 73), (0, 79), (w-2, 73))
            for j in range(6):
                a=j*math.tau/6
                d.p.ell(5*math.cos(a),60+5*math.sin(a),2.3,2.4,CREAM,False)
            d.oval(0,60,2.2,2.2,BRASS)
        elif m == 2:
            for dx in (-9, 0, 9):
                d.soft(d.light, (dx-3, 70), (dx+2, 62), (dx+6, 62), (dx+3, 69))
        elif m == 3:
            d.arc(WOOD, 3.2, (-w+3, 45), (-w+5, 25), (w-5, 23), (w-3, 45))
        elif m == 4:
            for yy in (56, 64, 82): d.arc(BRASS, 1.7, (-w+3, yy), (0, yy+5), (w-3, yy))
        y = (32, 13, 30, 32, 27)[s]
        d.oval(0, 32, neck, 4, d.dark)
        d.oval(0, y, neck+2, 4, d.light)
        d.oval(0, y-5, 4, 4, BRASS)
        if s == 2:
            for j in range(3):
                d.arc(CREAM, 1.5, (w+16+j*3, 21), (w+12+j*4, 14), (w+17+j*4+math.sin(t), 6))
        if s >= 3:
            d.arc(WATER, 4 if s == 3 else 2, (w+20, 25), (w+31, 31), (w+39, 61+s*4))


def loaf(d, m, s, t):
    w = (38, 48, 34, 29, 44)[m]
    baked_crown = (43, 62, 33, 54, 48)[m]
    crown = baked_crown + (86-baked_crown)*(.66 if s==0 else .30 if s==1 else 0)
    c = CREAM if s <= 1 else d.base
    cut = (0, 0, 0, 12, 26)[s]
    d.soft(c, (-w, 90), (-w+3, crown+12), (-w*.48, crown), (w*.5-cut, crown+2),
           (w-cut, crown+14), (w-cut, 90), (w*.65-cut, 98), (-w*.7, 98))
    for j in range(2+m%3):
        x = -w*.7+j*(2*w-cut-12)/(3+m%3)
        if s >= 2:
            d.wash(d.dark, (x-.7, crown+20), (x+.8, crown+11), (x+8, crown+5),
                   (x+6, crown+11), (x+2, crown+15))
        d.arc(d.light if s >= 2 else WOOD, 2.8, (x, crown+19), (x+3, crown+9), (x+8, crown+6))
    d.arc(WOOD if s>=2 else d.light, 1.3, (-w*.81, 92), (-w*.48, 95),
          (w*.46-cut*.46, 95), (w-cut-3, 91))
    if m in (1, 3, 4) and s >= 2:
        for j in range(7):
            x = -w*.72+j*(w*1.42-cut)/6
            d.oval(x, crown+16+(j*7)%11, 1.7 if m==4 else 1.1, 1.5 if m==4 else .8,
                   d.dark if m==4 else CREAM)
    if s>=2:
        end=w-cut
        d.wash(WOOD,(-w*.86,88),(-w*.45,91),(end*.60,90),(end-2,85),
               (end-3,90),(end*.56,94),(-w*.50,94))
    for j in range(max(0, s-2)):
        x = w-cut+8+j*15
        d.soft(CREAM, (x-7, 94), (x-9, crown+16), (x, crown+6), (x+7, crown+17), (x+8, 96))
        for z in range(4): d.oval(x-3+(z%2)*5, crown+21+z*4, 1.4, 1, WOOD)


def parasol(d, m, s, t):
    r = (8, 19, 33, 46, 37)[s]
    h = (35, 28, 33, 21, 39)[m]
    y = (8, 9, 12, 14, 27)[s]
    d.rod(0, y-5, 0, 87, 3.5, WOOD)
    d.arc(BRASS, 4, (0, 84), (0, 94), (7, 97), (11, 90))
    n = 4+m
    for j in range(n):
        a = -1+2*j/n; b = -1+2*(j+1)/n
        edge = lambda f: y+h+(1-f*f)*(45-r)*.98
        d.soft(d.base if j%2 else d.light, (0, y), (a*r, edge(a)), ((a+b)*r/2, (edge(a)+edge(b))/2-3),
               (b*r, edge(b)), (b*r*.62, (y+edge(b))/2-4))
        if r>15:
            mid = (a+b)/2
            d.wash(d.light if j%2 else CREAM, (mid*r*.23, y+(edge(mid)-y)*.27),
                   (mid*r*.75, y+(edge(mid)-y)*.83), ((mid*.8+a*.2)*r*.74, y+(edge(mid)-y)*.80))
    if s == 4:
        for x in (-30, -15, 20, 31):
            d.line(WATER, 2, (x, 6+abs(x)%7), (x-4, 17+abs(x)%7))
    if m in (2, 3) and s>=2:
        for j in range(n+1):
            f = -1+2*j/n; yy = edge(f)
            d.line(d.light, 1.2, (f*r, yy), (f*r, yy+4+m%2*2))
            if m==3: d.oval(f*r, yy+6, 1.4, 1.6, CREAM)


def weaving(d, m, s, t):
    w = (21, 32, 25, 30, 18)[m]
    for x in (-w, w): d.rod(x, 8, x, 96, 4)
    for y in (16, 86): d.rod(-w-4, y, w+4, y, 5)
    for sign in (-1, 1):
        for yy in (16, 86):
            d.pin(sign*w, yy, 1.6)
    for i in range(2*w//5): d.line(CREAM, 1.1, (-w+3+i*5, 17), (-w+3+i*5, 85))
    top = 84-14*s
    for y in range(top, 86, 3):
        d.line(d.base if (y-top)//3%(m+2) else d.light, 3, (-w+2, y), (w-2, y))
        for x in range(-w+3+5*((y-top)//3%2), w-2, 10):
            d.line(d.light, .85, (x, y-.7), (x, y+.7))
        if m in (1, 3) and (y-top)%6==0:
            for x in range(-w+4, w-3, 9):
                d.line(CREAM, 1.2, (x, y+1), (x+3, y-1))
    x = (-w, 0, w, -w//2, w//2)[s]
    d.poly(WOOD, (x-15, top-5), (x-5, top-10), (x+14, top-9), (x+6, top-4))
    d.line(d.light, 2, (x-4, top-7), (x+4, top-7))


def pottery(d, m, s, t):
    w, neck, foot, h = ((27, 10, 14, 18), (34, 28, 11, 51), (22, 12, 15, 8),
                         (35, 18, 19, 38), (21, 20, 18, 23))[m]
    y = h+(96-h)*(.72, .39, 0, 0, 0)[s]
    d.soft(d.base, (-neck, y), (neck, y), (neck+1, y+5), (w, y+(96-y)*.34),
           (w*.92, y+(96-y)*.72), (foot, 96), (-foot, 96), (-w, y+(96-y)*.62), (-neck, y+7))
    span = 96-y
    if s>=2:
        d.wash(d.light,(-neck*.49,y+5),(-w*.54,y+span*.26),
               (-w*.57,y+span*.47),(-w*.47,y+span*.51),
               (-w*.40,y+span*.31),(-neck*.34,y+6))
        d.arc(d.dark,1.3,(-foot*.78,93),(0,94.5),(foot*.78,93))
    for v in (.23,.70,.79):
        ww = w*(.66 if v<.4 else .73)
        d.arc(d.light if v==.23 else d.dark, min(1.3,span*.035),
              (-ww,y+span*v),(0,y+span*(v+.07)),(ww,y+span*v))
    d.oval(0, y, neck, max(2, neck*.19), d.light)
    d.oval(0, y, neck*.78, max(1, neck*.11), d.dark)
    if m==3 and s>=2:
        for sign in (-1, 1): d.arc(d.base, 4, (sign*(w-4), y+11), (sign*(w+6), y+8), (sign*(w+7), y+18), (sign*w, y+21))
    elif m==4 and s==4:
        for j in range(3):
            d.rod(-8+j*7, y, -13+j*13, y-13-j*2, 2.3)
            d.oval(-13+j*13, y-17-j*2, 2.1, 4.2, d.dark)
    if s >= 3:
        for j in range(2+m%2):
            yy = y+(96-y)*.46+j*4
            d.arc(CREAM, 2.5, (-w*.88, yy), (0, yy+4), (w*.88, yy))
    if s == 4:
        for x in range(-int(w*.6), int(w*.7), 7):
            d.poly(BRASS, (x-2, 78), (x, 75), (x+2, 78), (x, 82))


def optics(d, m, s, t):
    y = 44+(m%2)*6
    d.rod(-23, 96, 0, y+8, 4); d.rod(22, 96, 0, y+8, 4)
    d.rod(1, y+8, 3, 94, 3, d.dark)
    with transform(d.p, 0, y, angle=(-.06, -.22, -.43, -.65, -.83)[s]):
        r = (7, 11, 8, 13, 9)[m]; end = 22+s*4
        d.bar(-31, -5, 22, 10, BRASS)
        d.bar(-19, -r, 47, r*2, d.base, 3)
        for x in (-15, 13):
            d.bar(x, -r+.7, 3.6, 2*r-1.4, BRASS)
            d.pin(x+1.8, 0, 1)
        d.line(d.light, 1.4, (-9, -r*.64), (10, -r*.64))
        d.bar(20, -r+2, end-10, 2*r-4, d.light)
        d.bar(end+7, -r-2, 5, 2*r+4, BRASS)
        d.oval(end+12, 0, 2.5, r, WATER)
        d.arc(CREAM, .8, (end+11.8,-r*.64),(end+10.9,-r*.3),(end+11,0))
        if m in (1, 3): d.bar(-9, -r-6, 23, 4, STEEL)
    d.oval(0, y+7, 5, 5, BRASS)


def strings(d, m, s, t):
    w, n, neck = ((21, 4, 36), (25, 5, 26), (18, 3, 41), (28, 6, 31), (15, 4, 42))[m]
    d.rod(0, 10, 0, neck+15, 7, WOOD)
    d.soft(d.base, (-4, neck), (-w*.72, neck+4), (-w*.6, neck+17), (-w, 76), (-w*.82, 91),
           (0, 98), (w*.85, 91), (w, 74), (w*.55, neck+15), (w*.69, neck+5), (4, neck))
    d.oval(0, 62, 6+m*.6, 7, d.dark); d.bar(-8, 82, 16, 3, BRASS)
    for sign in (-1, 1):
        d.arc(d.light, 1.2, (sign*w*.78, 70),(sign*w*.81, 83),
              (sign*w*.58, 89),(sign*w*.21, 94))
        d.arc(WOOD, .85, (sign*(8+m*.6), 58),(sign*(9+m*.6),62),(sign*(8+m*.6),66))
    if m in (2, 4):
        for sign in (-1, 1):
            d.arc(INK, 1.7, (sign*10, 64), (sign*12, 61), (sign*11, 68), (sign*8, 71))
    if m in (0, 1):
        for j in range(5): d.line(BRASS, .9, (-3, 20+j*4), (3, 20+j*4))
    for i in range(n):
        x = (i-(n-1)/2)*1.3
        d.rod(0, 9+i*3, (-1)**i*7, 8+i*3, 2, BRASS)
        if s != 0:
            d.line(CREAM, .8, (x, 10+i), (x+(3*math.sin(t*9+i) if s==3 else 0), 63), (x, 82))
    if s in (2, 3):
        y = 74 if s == 2 else 58
        d.poly(BRASS, (4, y), (12, y-7), (15, y-2), (10, y+4))
    if s == 4: d.arc(d.light, 4, (3, 17), (28, 19), (36, 61), (w-2, 83))


def sailboat(d, m, s, t):
    w = (39, 50, 35, 46, 42)[m]; mast = (-8, 4, -4, 9, -12)[m]
    d.rod(mast, 9, mast, 80, 3.4)
    if s < 4:
        width = (4, 13, 24, 34)[s]
        d.soft(d.light, (mast+2, 13), (mast+width*.62, 43), (mast+width, 66), (mast+2, 62))
        if m%2 or s == 3: d.poly(CREAM, (mast-2, 25), (-w+3, 68), (mast-3, 61))
        d.line(WOOD, 1.2, (mast, 12), (-w+3, 75))
    else:
        d.rod(-25, 66, 27, 69, 6, CREAM)
        for x in (-18, 0, 20): d.line(d.base, 2, (x, 64), (x, 71))
    d.poly(d.base, (-w, 72), (-w*.68, 79), (w*.65, 77), (w, 67), (w*.68, 89), (0, 97), (-w*.68, 92))
    d.arc(d.light, 2, (-w+6, 78), (-w*.5, 85), (0, 86), (w*.7, 80))
    d.arc(d.dark, 1.3, (-w*.78,86),(-w*.44,90),(0,92),(w*.48,88),(w*.78,80))
    for u in (-.58,-.15,.42,.67):
        d.pin(w*u,85+(1-abs(u))*3, .92)
    if m==2:
        d.arc(WOOD, 2.4, (-w-2, 76), (-w-7, 73), (-w-9, 65))
    elif m==3:
        d.rod(-w*.8, 80, -w-5, 63, 2.7); d.rod(w*.7, 80, w+3, 61, 2.7)
    elif m==4:
        d.rod(w*.62, 73, w*.62, 43, 2.2)
        if s in (2, 3): d.poly(d.base, (w*.62+1, 45), (w*.94, 65), (w*.62+1, 64))


def shoot(d, m, s, t):
    n = s+1; top = 82-16*s; bend = (6, -8, 3, 10, -5)[m]
    d.arc(GREEN, 3, (0, 94), (bend//2, (94+top)/2), (bend, top))
    for j in range(n):
        y = 83-j*14; sign = (-1)**j; x = bend*(94-y)/(94-top)
        w = (12, 21, 10, 16, 18)[m]
        d.soft(d.base, (x, y), (x+sign*w*.45, y-9), (x+sign*w, y-12-m), (x+sign*w*.7, y), (x, y+2))
        d.line(d.light, 1, (x, y), (x+sign*w*.82, y-9))
        for u in (.34,.58):
            d.line(d.dark, .72,(x+sign*w*u,y-u*11),(x+sign*w*(u+.04),y-u*11-3))
    if s >= 3:
        for j in range(4+m):
            a = math.tau*j/(4+m)
            col = (CREAM, ROSE, STEEL, BRASS, ROSE)[m] if s==4 else GREEN
            d.oval(bend+math.cos(a)*(4+s), top+math.sin(a)*(4+s), 3+m%2, 4+m%3, col)
        d.oval(bend, top, 4, 4, BRASS)
    d.soft(WOOD, (-20, 98), (-10, 92), (-3, 90), (6, 92), (13, 92), (20, 98))


def geode(d, m, s, t):
    n = (7, 9, 6, 11, 8)[m]
    def shell(x, y, rx, ry, f, col):
        d.poly(col, *((x+rx*f*math.cos(j*math.tau/n)*(.92+.08*(j%3)),
                       y+ry*f*math.sin(j*math.tau/n)) for j in range(n)))
    x = -s*3; y = 60; w = (32, 37, 28, 41, 33)[m]
    shell(x, y, w, 37, 1, STONE)
    if s:
        shell(x, y, w, 37, .82, d.dark)
        shell(x, y, w, 37, .64, d.light)
        shell(x, y, w, 37, .48, d.base)
    for j in range(2+s):
        a = (j*1.83+m)*.87
        xx = x+math.cos(a)*w*.36; yy = y+math.sin(a)*15
        if s > 1:
            d.poly(CREAM, (xx-3, yy+4), (xx-2, yy-2), (xx+1, yy-6-j), (xx+4, yy+3))
            d.wash(d.light,(xx+1,yy-6-j),(xx+4,yy+3),(xx,yy+3))
        else: d.line(d.dark, 1.6, (xx-3, yy), (xx, yy+3), (xx+5, yy+1))
    if s >= 3: shell(w*.65, 83, 12+s, 15, 1, d.base)
    if s == 4: shell(w+12, 90, 8, 7, 1, d.light)


def timepiece(d, m, s, t):
    w = (25, 34, 22, 29, 18)[m]; y = 92-w-(2 if s==4 else 0)
    d.arc(BRASS, 4, (-8, y-w), (-9, y-w-12), (0, y-w-17), (9, y-w-12), (8, y-w))
    d.oval(0, y, w+3, w+5, d.base); d.oval(0, y, w-2, w, CREAM)
    d.oval(0,y+w*.46,w*.19,w*.19,d.light)
    d.line(INK, .85,(0,y+w*.46),(w*.09,y+w*.38))
    for j in range(12):
        a = j*math.tau/12
        d.line(INK, 1.4, ((w-5)*math.cos(a), y+(w-4)*math.sin(a)), ((w-8)*math.cos(a), y+(w-7)*math.sin(a)))
    a = (-1.57, -.8, .2, 1.6, 2.7)[s]
    d.rod(0, y, math.cos(a)*(w-9), y+math.sin(a)*(w-9), 2, d.dark)
    d.rod(0, y, -w*.38, y-s*2+2, 2.8, WOOD); d.oval(0, y, 2, 2, BRASS)
    if s == 0:
        d.oval(0, y+2, w-1, w-1, d.base); d.oval(0, y+2, w*.5, w*.5, d.light)
        for j in range(8):
            a=j*math.tau/8
            d.line(BRASS,1,(w*.58*math.cos(a),y+2+w*.58*math.sin(a)),
                   (w*.77*math.cos(a),y+2+w*.77*math.sin(a)))
    elif s == 1: d.oval(-w*.8, y+3, w*.45, w-1, d.light)
    elif s == 4: d.gear(w*.74, y+w-3, 10, 8, a, BRASS)


def pages(d, m, s, t):
    w, h = ((30, 54), (23, 66), (34, 43), (27, 60), (21, 48))[m]
    a = (3, 12, 25, 37, 29)[s]; y = 97-h
    d.poly(d.base, (-a-3, y-3), (0, y+2), (w+3, y-4), (w+3, 91), (0, 98), (-a-3, 92))
    for sign, width in ((-1, a), (1, w)):
        d.soft(CREAM, (0, y+5), (sign*width*.5, y+1), (sign*width, y), (sign*width, 87), (0, 94))
        for yy in (88,90):
            d.arc(WOOD,.7,(sign*width*.94,yy),(sign*width*.53,yy+2),(sign*width*.09,yy+5))
        for j in range(3+m):
            yy = y+12+j*4
            if sign>0 and m in (2,3,4) and j>1:
                continue
            d.arc(d.dark, 1, (sign*width*.18, yy+1), (sign*width*.48, yy), (sign*width*.85, yy-2))
        if sign>0 and m in (2,3,4):
            x=width*.47; yy=(y+17+86)/2
            if m==2:
                d.arc(GREEN,1.1,(x-4,yy+7),(x,yy),(x+3,yy-7))
                for dx,dy,k in ((-2,3,-1),(0,0,1),(2,-4,-1)):
                    d.wash(GREEN,(x+dx,yy+dy),(x+dx+k*4,yy+dy-1),(x+dx+k*6,yy+dy-5))
            elif m==3:
                d.arc(WATER,1.35,(x-7,yy-7),(x-2,yy-4),(x-4,yy+2),(x+3,yy+6))
                d.line(WOOD,1,(x-6,yy+5),(x,yy),(x+6,yy-3))
                d.pin(x, yy,.9)
            else:
                d.arc(WOOD,1,(x-6,yy+5),(x-5,yy-1),(x+1,yy-5),(x+5,yy-2),(x+4,yy+5))
    if s == 3: d.poly(d.light, (0, 94), (-9, 81), (-11, y-9), (0, y+5))
    if s == 4: d.poly(ROSE, (w*.49, y), (w*.68, y), (w*.68, 97), (w*.57, 93), (w*.49, 98))


def lantern(d, m, s, t):
    w = (19, 27, 14, 21, 25)[m]; h = (35, 46, 24, 31, 39)[m]
    d.arc(WOOD, 3, (-w*.6, h), (-w*.8, h-16), (0, h-25), (w*.8, h-16), (w*.6, h))
    d.soft(d.light, (-w*.72, h), (w*.72, h), (w, h+16), (w*.72, 84), (0, 88), (-w*.72, 84), (-w, h+16))
    for sign in (-1,1):
        d.arc(CREAM,1.3,(sign*w*.54,h+5),(sign*w*.74,h+16),(sign*w*.56,79))
    d.oval(0,81,w*.40,2.2,WOOD)
    if s in (1, 2, 3):
        a = (0, 6, 14, 21, 0)[s]
        d.soft(BRASS, (-5, 78), (-6, 70), (2+math.sin(t)*2, 70-a), (6, 72), (3, 79))
        d.oval(0, 76, 2, 3, CREAM)
    if s in (0, 4):
        d.bar(-w*.78, 64 if s==4 else h+3, w*1.56, 10 if s==4 else 19, d.base)
    if m in (0, 1, 4):
        for yy in range(h+11, 80, 8 if m==1 else 12):
            d.arc(d.base, 1.25, (-w*.84, yy), (0, yy+3), (w*.84, yy))
    for k in (-1, 1): d.rod(k*w*.72, h+2, k*w*.66, 86, 2, d.base)
    d.oval(0, h, w*.83, 4, d.base); d.bar(-w*.73, 84, w*1.46, 12, d.dark, 3)


def roller(d, m, s, t):
    w = (19, 31, 15, 24, 28)[m]
    if not s:
        with transform(d.p, 0, 12):
            _roller_body(d, m, s, w)
    else:
        _roller_body(d, m, s, w)
    if s:
        d.poly(CREAM, (-w-6, 87), (w+3, 87), (w+12, 98), (-w-2, 98))
        for j in range(s*2):
            x = -w+3+j*(2*w-5)/8
            d.poly(d.base, (x, 90), (x+3, 90), (x+5, 95), (x+2, 95))


def _roller_body(d, m, s, w):
    d.rod(-12, 9, 0, 40, 8, WOOD); d.arc(STEEL, 4, (0, 40), (3, 47), (-w-4, 52), (-w-4, 72), (w, 72))
    d.bar(-w, 57, 2*w, 29, d.base, 5); d.oval(w, 71.5, 4, 14, d.dark)
    d.oval(w,71.5,2.1,4,STEEL); d.pin(w,71.5,1.1)
    for j in range(3+m):
        x = -w+3+j*(2*w-7)/(3+m)
        d.arc(d.light, 1.8, (x, 60), (x+2, 67+s*2), (x-1, 81))


def bellows(d, m, s, t):
    h = (6, 13, 24, 33, 17)[s]; w = (24, 32, 20, 27, 35)[m]
    with transform(d.p, 0, 32-h):
        _bellows_body(d, s, w, h)


def _bellows_body(d, s, w, h):
    pivot = (-w, 65); end = w+9
    d.poly(d.base, pivot, (w, 65-h), (w+4, 65-h*.6), (w+6, 65), (w+2, 65+h*.55), (w, 65+h))
    for q in (-.58,.08):
        d.wash(d.dark,pivot,(w,65+q*h),(w+2,65+(q+.24)*h))
    for q in (-.6, 0, .6): d.rod(*pivot, w, 65+q*h, 1.7, d.light)
    for k in (-1, 1): d.rod(*pivot, end, 65+k*h, 4, WOOD)
    for j in range(3):
        x = w*(.22+j*.29)
        for sign in (-1, 1): d.oval(x, 65+sign*(x+w)/(end+w)*h, 1.35, 1.35, BRASS)
    d.poly(BRASS, (-w+2, 60), (-w-21, 63), (-w-22, 67), (-w+2, 69))
    if s == 4:
        for j in (-1, 0, 1): d.arc(STEEL, 1.6, (-w-26, 65+j*2), (-w-33, 65+j*5), (-w-40, 63+j*7))


def reel(d, m, s, t):
    w = (18, 26, 22, 15, 29)[m]; h = (37, 25, 40, 46, 29)[m]
    with transform(d.p, 0, 38-h/2 if not s else 5):
        _reel_body(d, m, s, w, h)


def _reel_body(d, m, s, w, h):
    d.bar(-w*.62, 51-h/2, w*1.24, h, WOOD)
    rr = w*(.88-s*.075)
    for i in range(6+m):
        y = 52-h/2+i*h/(6+m)
        d.oval(0, y, rr, 4.5, d.base if i%3 else d.light)
    for y in (49-h/2, 55+h/2): d.oval(0, y, w, 5, WOOD)
    for i in range(1,6+m):
        yy = 52-h/2+i*h/(6+m)
        d.arc(d.light, .8,(-rr*.83,yy),(-rr*.36,yy+2),(rr*.35,yy+3))
    d.oval(0, 49-h/2, 4, 2, INK)
    if s:
        d.arc(d.base, 2.5, (rr-1, 58), (rr+5, 60), (w+s*3, 86), (w+s*5, 92), (w+s*7, 89-s))
    if s == 4: d.oval(w+28, 86, 3, 5, BRASS)


def pack(d, m, s, t):
    w = (24, 30, 19, 33, 22)[m]; y = (36, 47, 22, 57, 32)[m]
    d.arc(d.dark, 5, (-w+2, y+7), (-w-10, y+11), (-w-11, 75), (-w+2, 84))
    d.soft(d.base, (-w, y+11), (-w*.66, y), (w*.7, y), (w, y+10), (w, 86), (w*.67, 96), (-w*.68, 96), (-w, 85))
    d.oval(0, y+5, w*.79, 5, d.dark)
    if s in (2, 3):
        for j in range(1 if s==2 else 3):
            d.rod(-w*.45+j*8, y+3, -w*.4+j*9, y-15+j*3, 6, (CREAM, WOOD, GREEN)[j])
    yy = (y+21, y-12, y-14, y-16, y+27)[s]
    if m in (1,3):
        for j in range(4):
            xx=-w*.54+j*w*.34
            d.arc(WOOD,1.25,(xx, max(y+12,69)),(xx*.95,80),(xx*.83,90))
    else:
        d.wash(d.dark,(w*.70,y+10),(w*.92,y+12),(w*.91,81),(w*.65,89),(w*.75,78))
    d.soft(d.light, (-w*.84, y+1), (w*.84, y+1), (w*.7, yy), (0, yy+4), (-w*.7, yy))
    for j in range(7):
        u=(j-3)/4
        edge=yy+2.7*(1-u*u)
        d.line(WOOD, 1,(u*w*.8-1.2,edge-.5),(u*w*.8+1.1,edge-.5-u*.4))
    d.bar(-4, yy, 8, 5, BRASS)
    d.bar(-2.2, yy+1.3, 4.4, 2.1, d.dark)
    d.arc(d.dark, 1.7, (-w+4, 80), (0, 85), (w-4, 80))
    if m==0: d.poly(CREAM, (-w+5, 76), (-w+8, 67), (0, 69), (-2, 78))
    elif m in (1, 3):
        for j in range(4):
            d.arc(d.light, 1.1, (-w+3, 75+j*3), (0, 79+j*3), (w-3, 75+j*3))
    elif m==2:
        for sign in (-1,1): d.bar(sign*w-4, 69, 8, 16, d.dark, 2)
    else:
        d.bar(-w*.6, 70, w*.7, 11, d.light, 2); d.oval(-w*.25, 72, 1.3, 1.3, BRASS)
    if s == 4: d.rod(-w, 93, w, 91, 6, CREAM)


def mill(d, m, s, t):
    w = (16, 22, 14, 26, 20)[m]; y = (48, 55, 39, 57, 43)[m]
    d.soft(d.base, (-w, y), (w, y), (w*.77, y+13), (w*.82, 91), (w*.57, 97), (-w*.65, 97), (-w*.85, 82), (-w*.73, y+12))
    d.oval(0, y, w, 5, d.light)
    d.oval(0,y,w*.67,2.9,d.dark); d.oval(0,y,3.8,2,STEEL)
    for sign in (-1,1):
        d.arc(d.dark,.9,(sign*w*.7,y+6),(sign*w*.52,y+13),(sign*w*.58,71))
    a = (2.9, 2.2, 1.4, .6, -.2)[s]
    d.rod(0, y-3, 0, y-13, 3, STEEL)
    x, yy = 26*math.cos(a), y-15+5*math.sin(a)
    d.rod(0, y-13, x, yy, 3.5, STEEL); d.oval(x, yy-4, 5, 6, WOOD)
    d.bar(-w*.55, 73, w*1.1, 13, d.dark, 2)
    d.bar(-w*.53, 74+s*1.8, w*1.06, 10, WOOD, 2); d.oval(0, 79+s*1.8, 2.8, 2, BRASS)
    if s==4:
        for j in range(6): d.oval(-8+j*3, 78+abs(2-j), 2.5, 1.8, CREAM)


def fins(d, m, s, t):
    n = (3, 4, 5, 6, 8)[m]; r = (22, 27, 31, 34, 28)[s]
    d.rod(0, 36, 3, 97, 3.5)
    for j in range(n):
        with transform(d.p, 0, 39, angle=math.tau*j/n+s*.31+(t if s==3 else 0)):
            d.poly(d.light if j%2 else d.base, (0, 0), (-4, -r*.57), (r*.20, -r), (r*.49, -r*.7), (r*.36, -r*.28))
            d.wash(d.dark, (0,0),(r*.20,-r),(r*.23,-r*.53))
            d.line(d.dark, 1.3, (0, 0), (r*.16, -r*.57))
    d.oval(0, 39, 5, 5, BRASS)
    if s in (0, 4): d.arc(d.base, 2, (2, 56), (13, 63), (11, 73 if s==0 else 87))


def chime(d, m, s, t):
    n = 3+m; w = 17+m*3
    d.line(WOOD, 2, (-w, 32), (0, 9), (w, 32)); d.rod(-w-2, 32, w+2, 32, 4)
    for j in range(n):
        x = -w+2+j*(2*w-4)/(n-1)
        h = 18+((j*7+m*3)%23)
        dx = (0, 3, 7, -5, -2)[s]*math.cos(j*.45+t*.7)
        d.line(CREAM, 1.6, (x, 34), (x+dx*.32, 48))
        d.rod(x+dx*.32, 48, x+dx, 48+h, 4 if m%2 else 5.2, d.base if j%2 else BRASS)
        d.p.ell(x+dx,48+h,1.55 if m%2 else 2.05,.8,d.dark,False)
    x = (0, 5, 15, -12, -4)[s]
    d.line(WOOD, 1.5, (0, 34), (x, 83)); d.oval(x, 72, 4, 4, WOOD)
    d.poly(d.light, (x, 81), (x+4, 87), (x, 97), (x-4, 89))


def hourglass(d, m, s, t):
    w = (20, 27, 17, 24, 30)[m]; y = 14+(m%3)*6
    for x in (-w, w): d.rod(x, y+2, x, 93, 3.5)
    d.soft(d.light, (-w+4, y+4), (w-4, y+4), (w*.58, 39), (2, 55), (w*.7, 75),
           (w-4, 91), (-w+4, 91), (-w*.7, 75), (-2, 55), (-w*.6, 40))
    if s < 4:
        yy = y+8+(45-y)*s/4; ww = (w-6)*(1-s/5)
        d.poly(BRASS, (-ww, yy), (ww, yy), (1, 53), (-1, 53))
    if s:
        d.poly(BRASS, (-w+6, 89), (0, 88-s*6), (w-6, 89))
        d.wash(d.dark,(0,88-s*6),(w-6,89),(4,88))
        if s < 4: d.line(BRASS, 1, (0, 54), (0, 87-s*6))
    for sign in (-1,1):
        d.arc(CREAM,1.2,(sign*(w-6),y+7),(sign*w*.59,39),(sign*4,51))
    for yy in (y, 94): d.bar(-w-4, yy-3, 2*w+8, 6, d.base, 2)


def folding(d, m, s, t):
    n = (6, 8, 9, 7, 11)[m]
    spread = (.09, .38, .73, 1.12, 1.42)[s]
    pivot = (0, 92)
    for i in range(n):
        a = -spread+2*spread*i/(n-1)
        b = a+2*spread/(n-1)
        r = (64, 59, 71, 66, 57)[m]
        tip = lambda angle, radius: (radius*math.sin(angle), 92-radius*math.cos(angle))
        if i < n-1:
            d.poly(d.base if i%2 else d.light, tip(a, 21), tip(a, r), tip((a+b)/2, r+1.5), tip(b, r), tip(b, 21))
            d.wash(d.dark,tip(b,23),tip(b,r-1),tip((a+2*b)/3,r))
            if m in (1, 3, 4) and s>1:
                d.line(CREAM, 1.2, tip(a,r-7), tip((a+b)/2,r-8-m%2*3), tip(b,r-7))
        d.rod(*pivot, *tip(a, r-2), 1.6, WOOD)
    d.oval(0, 92, 3, 3, BRASS)


def crystal(d, m, s, t):
    n = (3, 5, 4, 6, 7)[m]; w = 15+m*2
    for j in range(n):
        x = -w+j*2*w/(n-1); h = (18+s*10)*(1-.37*abs(x)/w)+((j*7)%11)
        lean = x*.38; b = 6+(j%3)
        d.poly(d.base, (x-b, 93), (x+lean-b, 93-h+9), (x+lean, 93-h), (x+lean+b, 93-h+8), (x+b, 92))
        d.poly(d.light, (x-b, 92), (x+lean-b, 93-h+9), (x+lean, 93-h), (x+1, 92))
        d.wash(CREAM,(x+lean-b,93-h+9),(x+lean,93-h),(x+lean*.85,93-h+12))
    d.soft(STONE, (-w-9, 95), (-w-1, 89), (0, 91), (w, 88), (w+9, 97), (-w-3, 98))


def piston(d, m, s, t):
    w = (15, 11, 20, 18, 13)[m]; y = (27, 14, 5, 20, 37)[s]
    d.rod(0, y+2, 0, 62, 4, STEEL); d.rod(-w, y, w, y, 5)
    d.bar(-w, 45, 2*w, 44, d.base, 4)
    d.bar(w*.20,49,w*.48,32,STEEL,1.8)
    for j in range(5): d.line(INK,.78,(w*.27,54+j*5),(w*(.47 if j%2 else .56),54+j*5))
    d.bar(w*.30,50+(39-y)*.55,w*.32,2.4,ROSE)
    for j in range(3+m): d.line(d.light, 1.2, (-w+3, 52+j*4), (-w*.18, 52+j*4))
    d.oval(0, 46, w, 3, STEEL); d.bar(-w-3, 87, 2*w+6, 9, d.dark)
    d.arc(d.dark, 3.4, (w, 80), (w+12, 82), (w+14, 95), (w+26, 93), (w+28, 83-s*4))
    d.rod(w+28, 82-s*4, w+29, 75-s*4, 3, BRASS)


# Family slug, Thai search label, five models, five illustrated beats.
OBJECTS = (
    (kettle, "tea", "กาน้ำ", "herbal_kettle enamel_pot oolong_ewer travel_kettle copper_chaipot", "covered filling steaming pouring last_drop"),
    (loaf, "bakery", "ขนมอบ", "rye_boule sesame_baton milk_loaf corn_roll olive_bread", "kneaded proofed baked sliced portioned"),
    (parasol, "weather", "ร่ม", "oilpaper_parasol rain_umbrella sunshade lace_parasol folding_brolly", "furled loosening half_open spread sheltering"),
    (weaving, "weaving", "กี่ทอผ้า", "sash_loom sampler_loom ribbon_loom tapestry_frame braid_frame", "warped cast_on underway patterned finished"),
    (pottery, "clay", "เครื่องปั้น", "bud_vase soup_coupe bottle_vase water_crock brush_pot", "centered pulled shaped banded glazed"),
    (optics, "optics", "กล้องส่อง", "field_scope comet_finder school_refractor cloud_scope birding_scope", "parked extended sighting tracking zenith"),
    (strings, "music", "เครื่องสาย", "travel_lute round_mandola spike_fiddle parlor_guitar pocket_viol", "unstrung tuned poised plucked slung"),
    (sailboat, "sailing", "เรือใบจำลอง", "pond_sloop toy_cutter reed_dinghy lagoon_skiff lake_yawl", "reefed loosening half_sail full_sail stowed"),
    (shoot, "garden", "ไม้ดอก", "basil_sprig bean_shoot flax_stem marsh_aster sweet_pea", "sprout leaf_pair branching budding flowering"),
    (geode, "geology", "ตัวอย่างหิน", "quartz_nodule agate_pocket calcite_egg jasper_seam celestine_geode", "rough cleaved exposed separated sampled"),
    (timepiece, "horology", "นาฬิกาพก", "rail_watch brass_timer fob_watch moon_dial pendant_watch", "covered opening started elapsed servicing"),
    (pages, "bindery", "สมุดทำมือ", "field_journal choir_folio herbarium_book pocket_atlas sketch_album", "ajar opening reading turning bookmarked"),
    (lantern, "lamplight", "โคมไฟ", "reed_lantern melon_lamp signal_lantern oil_globe festival_light", "shuttered kindled glowing bright damped"),
    (roller, "print", "ลูกกลิ้งพิมพ์", "lino_brayer wallpaper_roller bookplate_brayer border_wheel relief_roller", "inked proof_start first_pass double_pass impression"),
    (bellows, "airflow", "เครื่องเป่าลม", "hearth_bellows glassworkers_bellows reed_bellows kiln_bellows hearthside_puffer", "flat cracked drawing full blowing"),
    (reel, "fiber", "หลอดม้วน", "silk_spool cable_bobbin lace_bobbin kite_reel waxed_thread", "wound loose drawn paying_out threaded"),
    (pack, "travel", "กระเป๋า", "post_satchel picnic_pannier climbing_pack tackle_creel survey_bag", "latched open packing loaded strapped"),
    (mill, "pantry", "โม่มือ", "coffee_mill spice_grinder pepper_mill grain_mill salt_grinder", "parked turning grinding collecting drawer_out"),
    (fins, "wind", "กังหัน", "meadow_spinner foil_pinwheel flower_whirligig seed_spinner star_rotor", "tethered starting catching spinning easing"),
    (chime, "resonance", "โมบายเสียง", "brass_chime glass_chime reed_chime shell_chime silver_chime", "still stirred ringing backswing settling"),
    (hourglass, "sand", "นาฬิกาทราย", "kitchen_glass lecture_glass voyage_glass watch_glass alchemy_glass", "full started midpoint running_low spent"),
    (folding, "festival", "พัดพับ", "silk_fan dance_fan reed_fan opera_fan moon_fan", "folded cracked fanned presenting fully_spread"),
    (crystal, "cavern", "กลุ่มผลึก", "moon_quartz ember_spar frost_crystal dream_amethyst moss_prism", "nucleating budding clustered mature towering"),
    (piston, "pneumatics", "ปั๊มมือ", "cycle_pump fountain_primer mattress_pump sample_pump footbath_pump", "rest lifting drawn returning pressed"),
)

# The names printed under Thai thumbnails; slugs remain stable English search terms.
NAMES = (
    ("กาชาสมุนไพร กาเคลือบ กาอู่หลง กาพกพา กาชาทองแดง", "ปิดฝา เติมน้ำ ไอน้ำขึ้น รินน้ำ หยดสุดท้าย"),
    ("ขนมปังไรย์ ขนมปังแท่งงา ขนมปังนม ขนมปังข้าวโพด ขนมปังมะกอก", "นวดแล้ว พักแป้ง อบแล้ว ตัดแผ่น แบ่งเสิร์ฟ"),
    ("ร่มกระดาษน้ำมัน ร่มกันฝน ร่มบังแดด ร่มลูกไม้ ร่มพับ", "หุบ คลายสาย กางครึ่ง กางเต็ม กันฝน"),
    ("กี่ทอสไบ กี่ฝึกทอ กี่ทอริบบิ้น กรอบทอพรม กรอบถักเปีย", "ขึงเส้นยืน เริ่มทอ ทอครึ่งผืน ขึ้นลาย ทอเสร็จ"),
    ("แจกันดอกเดี่ยว ชามซุป แจกันคอขวด ไหใส่น้ำ กระบอกพู่กัน", "ตั้งก้อนดิน ดึงผนัง ขึ้นรูป เขียนแถบ เคลือบ"),
    ("กล้องภาคสนาม กล้องหาดาวหาง กล้องหักเหแสง กล้องดูเมฆ กล้องดูนก", "พักกล้อง ยืดลำกล้อง ตั้งแนว ติดตาม เงยสูง"),
    ("ลูตเดินทาง แมนโดลาทรงกลม ซอคันทวน กีตาร์ห้องรับแขก ไวโอลจิ๋ว", "ยังไม่ขึงสาย ตั้งสาย พร้อมเล่น ดีดสาย คล้องสะพาย"),
    ("เรือใบสลูป เรือคัตเตอร์จิ๋ว เรือกก เรือเล็กลากูน เรือยอว์ลทะเลสาบ", "รวบใบ คลายใบ ครึ่งใบ เต็มใบ เก็บใบ"),
    ("ต้นโหระพา ต้นถั่ว ต้นแฟลกซ์ แอสเตอร์บึง ถั่วลันเตาหอม", "งอก ใบคู่ แตกกิ่ง ติดตูม ออกดอก"),
    ("ก้อนควอตซ์ โพรงอาเกต ไข่แคลไซต์ สายแร่แจสเปอร์ จีโอดเซเลสทีน", "หินดิบ ผ่าซีก เปิดผลึก แยกก้อน เก็บตัวอย่าง"),
    ("นาฬิการถไฟ นาฬิกาจับเวลาทองเหลือง นาฬิกาพกสายโซ่ นาฬิกาจันทรา นาฬิกาจี้", "ปิดฝา เปิดฝา เริ่มจับเวลา เวลาผ่านไป ถอดซ่อม"),
    ("สมุดภาคสนาม สมุดประสานเสียง สมุดพรรณไม้ แผนที่พกพา สมุดวาดเขียน", "แง้มปก เปิดเล่ม อ่าน พลิกหน้า คั่นหน้า"),
    ("โคมสาน โคมทรงแตง โคมสัญญาณ ตะเกียงแก้ว โคมเทศกาล", "ปิดบังแสง จุดไฟ เรืองแสง สว่างเต็ม หรี่ไฟ"),
    ("ลูกกลิ้งพิมพ์เสื่อน้ำมัน ลูกกลิ้งลายผนัง ลูกกลิ้งตราหนังสือ ล้อพิมพ์ขอบ ลูกกลิ้งพิมพ์นูน", "ลงหมึก เริ่มปรู๊ฟ รีดครั้งแรก รีดซ้ำ ลายพิมพ์เสร็จ"),
    ("สูบลมเตาผิง สูบลมช่างแก้ว สูบลมลิ้นปี่ สูบลมเตาเผา สูบลมข้างเตา", "แฟบ แง้ม ดูดลม พองเต็ม เป่าลม"),
    ("หลอดไหม กระสวยสายเคเบิล กระสวยลูกไม้ รอกเชือกว่าว หลอดด้ายเคลือบ", "ม้วนแน่น คลาย ดึงสาย ปล่อยสาย ร้อยปลาย"),
    ("กระเป๋าไปรษณีย์ ตะกร้าปิกนิก เป้ปีนเขา ตะกร้าตกปลา กระเป๋าสำรวจ", "ติดสลัก เปิดฝา เริ่มบรรจุ เต็มใบ รัดเสร็จ"),
    ("โม่กาแฟ โม่เครื่องเทศ โม่พริกไทย โม่ธัญพืช โม่เกลือ", "จอดมือหมุน เริ่มหมุน บด รองผง ดึงลิ้นชัก"),
    ("กังหันทุ่งหญ้า กังหันฟอยล์ กังหันดอกไม้ กังหันเมล็ด กังหันดาว", "ผูกไว้ เริ่มหมุน รับลม หมุนเต็ม ชะลอ"),
    ("กระดิ่งทองเหลือง กระดิ่งแก้ว กระดิ่งกก โมบายเปลือกหอย กระดิ่งเงิน", "นิ่ง ไหว กระทบเสียง แกว่งกลับ สงบ"),
    ("นาฬิกาทรายครัว นาฬิกาทรายห้องเรียน นาฬิกาทรายเดินเรือ นาฬิกาทรายยาม นาฬิกาทรายนักแปรธาตุ", "ทรายเต็ม เริ่มไหล ครึ่งเวลา ใกล้หมด หมดเวลา"),
    ("พัดไหม พัดรำ พัดกก พัดงิ้ว พัดจันทรา", "พับ แง้ม คลี่ ยกแสดง กางสุด"),
    ("ควอตซ์จันทรา สปาร์ถ่านไฟ ผลึกน้ำค้างแข็ง แอเมทิสต์นิทรา ปริซึมมอส", "ก่อตัว แตกยอด จับกลุ่ม โตเต็ม สูงตระหง่าน"),
    ("สูบจักรยาน สูบนำน้ำพุ สูบที่นอน สูบเก็บตัวอย่าง สูบอ่างแช่เท้า", "พัก ยกขึ้น ดึงสุด กดกลับ กดสุด"),
)


def install(prop):
    for i, (painter, family, label, models, states) in enumerate(OBJECTS):
        for m, model in enumerate(models.split()):
            for s, state in enumerate(states.split()):
                key = f"object_{model}_{state}"
                color = PALETTES[i%3][m]
                if painter is loaf: color = ((168,109,66),(188,141,83),(193,148,94),(182,131,69),(148,109,75))[m]
                if painter is shoot: color = ((93,144,99),(108,151,87),(99,140,111),(106,146,101),(113,153,95))[m]
                def draw(c, p, t, k, silhouette=None, *, _p=painter, _m=m, _s=s, _col=color, **kw):
                    if silhouette:
                        from .scenery import SilPen
                        p = SilPen(c, k, silhouette)
                    illustration(p, _p, _m, _s, t, _col)
                name, beat = NAMES[i]
                prop(key, f"{name.split()[m]} — {beat.split()[s]}",
                     [family, model, state, label], 1.65)(draw)
