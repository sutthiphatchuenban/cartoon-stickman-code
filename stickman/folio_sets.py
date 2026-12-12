"""Grounded sets with action drawn into the architecture, not on placards."""
import math

from .folio_ink import (
    BRASS, CREAM, GREEN, INK, PALETTES, ROSE, STEEL, STONE, WATER, WOOD,
    illustration, transform,
)


def rock(d, x, y, w, h, color=STONE):
    d.poly(color, (x-w/2, y), (x-w*.44, y-h*.7), (x-w*.15, y-h),
           (x+w*.31, y-h*.86), (x+w*.5, y-h*.21), (x+w*.4, y))
    d.wash(d.light,(x-w*.43,y-h*.68),(x-w*.15,y-h*.98),(x+w*.30,y-h*.85),
           (x+w*.12,y-h*.57),(x-w*.18,y-h*.49))
    d.wash(d.dark,(x+w*.31,y-h*.84),(x+w*.49,y-h*.21),(x+w*.39,y-.3),
           (x+w*.13,y-h*.13),(x+w*.12,y-h*.57))
    d.line(d.light, 1, (x-w*.39, y-h*.64), (x-w*.11, y-h*.89), (x+w*.05, y-h*.85))


def roof(d, x, y, w, h, color):
    d.poly(color, (x-w, y), (x-w*.6, y-h), (x+w*.58, y-h), (x+w, y))
    d.poly(d.dark, (x+w*.58, y-h), (x+w*.74, y-h-2), (x+w+8, y-3), (x+w, y))
    rows=max(2, round(h/5))
    for row in range(1,rows):
        v = row/rows
        half=w*(.58+.40*v); yy=y-h+h*v
        d.line(d.dark,1.05,(x-half,yy),(x+half,yy))
        for j in range(7):
            xx=x+half*((j+.5*(row%2))/3.5-.94)
            d.line(d.light,.8,(xx,yy+.45),(xx+(xx-x)*.04, min(y-.8,yy+3)))
    d.line(d.light,1,(x-w*.57,y-h+1),(x+w*.57,y-h+1))
    d.bar(x-w, y, 2*w, 3, WOOD)


def pier(d, x, y, w, bottom=98):
    d.poly(STONE, (x, y), (x+w, y), (x+w-2, bottom), (x-2, bottom))
    depth=min(w*.24,5)
    d.wash(d.dark,(x+w-depth,y),(x+w,y),(x+w-2,bottom),(x+w-depth-2,bottom))
    rows=max(1,round((bottom-y)/8))
    count=max(1,round(w/15))
    for j in range(rows):
        v=j/rows; xx=x-2*v; yy=y+(bottom-y)*v; rh=(bottom-y)/rows
        if j: d.line(d.dark,.9,(xx+.5,yy),(xx+w-.6,yy))
        for i in range(count):
            joint=xx+(i+(.27 if j%2 else .74))*(w-depth)/count
            d.line(d.dark,.82,(joint,yy+.5),(joint-2/rows,yy+rh-.6))
            d.line(CREAM,.63,(joint+.9,yy+1),(min(joint+5,xx+w-depth),yy+1))


def bridge(d, m, s, t):
    w = (36, 34, 45, 49, 52)[m]; y = 74-m*2
    pier(d, -w-17, y-3, 21); pier(d, w-5, y-3, 23)
    span = w if m >= 2 else 2*w
    a = (0, -.22, -.46, -.77, -1.02)[s]
    for sign in ((1, -1) if m >= 2 else (1,)):
        with transform(d.p, -sign*w, y, angle=sign*a):
            d.p.c.scale(sign, 1)
            d.bar(0, -3, span, 6, WOOD)
            for i in range(1, round(span/7)):
                x=i*7
                d.line(d.dark, .9, (x,-2.5),(x-1,2.4))
                d.pin(x+1.6, -.4, .75)
            for i in range(4+m%3):
                x = i*(span-4)/(3+m%3)
                d.rod(x, -4, x, -12, 1.7, d.base)
                d.line(d.dark, 1, (x+1, 0), (x+1, 2))
                if m in (1, 3) and i < 3+m%3:
                    d.rod(x, -4, x+(span-4)/(3+m%3), -12, 1.4, STEEL)
            d.rod(0, -12, span-4, -12, 2, d.base)
    d.rod(-w-12, y, -w-12, 10+m*2, 4.5, d.base)
    d.rod(-w-12, 11+m*2, -w+3, 11+m*2, 3.2, d.base)
    d.oval(-w+2, 13+m*2, 3.8, 3.8, BRASS)
    d.line(INK, 1.3, (-w+2, 11+m*2), (-w+.73*span*math.cos(a), y+.73*span*math.sin(a)-5))
    d.oval(-w, y, 3.6, 3.6, BRASS)


def oven(d, m, s, t):
    w = 45+m*2; y = 36-(m%3)*3
    d.bar(19, y-22, 12+m, 34, d.dark); d.bar(17, y-24, 17+m, 5, STONE)
    d.soft(d.base, (-w, 84), (-w+2, 59), (-w*.66, y+5), (0, y-5), (w*.66, y+5), (w, 62), (w+1, 85))
    d.arc(d.light,1.8,(-w*.8,54),(-w*.59,y+7),(-w*.23,y))
    d.wash(d.dark,(w*.66,y+9),(w*.83,y+17),(w*.95,65),(w*.97,81),(w*.82,81),(w*.84,62))
    if m in (2, 4):
        for side in (-1, 1):
            for j in range(3):
                xx=side*(w-8+j%2*2); yy=63+j*7
                d.line(d.light, 1.15, (xx-5, yy), (xx+4, yy+1))
                d.line(d.light, 1, (xx, yy), (xx+side, yy-4))
    elif m==3:
        roof(d, 0, y+3, w-7, 11, d.dark)
    d.soft(INK, (-27, 85), (-26, 62), (-17, 52), (0, 49), (18, 54), (26, 65), (27, 85))
    for j in range(9):
        a = math.pi+j*math.pi/9; b=a+math.pi/9
        arch=lambda angle,rx,ry:(rx*math.cos(angle),78+ry*math.sin(angle))
        d.poly(d.light if j==4 else WOOD, arch(a,26.8,29),arch(a,33,35),
               arch(b,33,35),arch(b,26.8,29))
    if s in (1, 2):
        for j in range(4):
            x = -17+j*10; h = 8+((j*7)%11)+s*3
            d.soft(BRASS, (x-6, 80), (x-3, 71), (x+2+math.sin(t+j), 81-h), (x+6, 76), (x+3, 82))
            d.wash(CREAM,(x-2,80),(x+1,81-h*.55),(x+3,78),(x+2,80))
    if s in (3, 4):
        for j in range(2+m%3): d.oval(-16+j*11, 77, 7.5, 5+j%3, BRASS)
    if s == 0: d.bar(-24, 61, 48, 23, d.dark, 6); d.rod(-4, 70, 5, 70, 2.5, BRASS)
    pier(d, -w-3, 84, 2*w+6)
    if s == 4:
        d.rod(18, 79, 69, 89, 3); d.oval(20, 80, 14, 3, WOOD); d.oval(20, 77, 8, 4, BRASS)


def shore(d, m, s, t):
    y = (82, 77, 68, 61, 54)[s]
    d.soft(WATER, (-64, 87), (-51, y+4), (-24, y), (2, y+2), (35, y-1), (64, y+9),
           (61, 86), (44, 94), (14, 96), (-12, 92), (-41, 98))
    for j in range(3+m):
        x = -49+j*15; h = (j*13+m*7)%35+12
        rock(d, x, 88+(j%2)*4, 18+(j%3)*5, h, d.dark if j%2 else STONE)
    for j in range(3+s):
        x = -49+(j*19)%88; yy = 88-j%3*3
        d.arc(CREAM, 1.6, (x, yy), (x+4, yy+1), (x+10, yy))
    for j in range(3+m):
        x = -52+j*3
        d.arc(GREEN, 2.3, (x, 84), (x+2, 69), (x-5+j, 55-j%3*4))
    d.rod(41, 90, 43, 26+m*3, 3.4)
    for j in range(6): d.line(CREAM, 1.4, (41, 39+j*6), (45, 39+j*6))
    if m==4:
        for j in range(4):
            x=-22+j*11
            d.soft(CREAM,(x-4,89),(x-4,85),(x-1,84),(x+3,85),(x+4,89),(x,91))
            d.line(WOOD,.9,(x-2,85),(x,90),(x+2,85))


def auditorium(d, m, s, t):
    for row in range(3):
        y = 57+row*17; x0 = -47-row*4; n = 4+m%3
        d.poly(d.dark, (x0-6, y+3), (47+row*4, y+3), (52+row*4, y+8), (x0-7, y+8))
        for j in range(n):
            x = x0+7+j*(86+row*7)/(n-1)
            h = 9+((m+row)%3)*2
            d.rod(x, y+1, x, y+7, 2, STEEL)
            d.bar(x-6, y-h, 12, h, d.base, 2.8)
            d.line(d.light,1,(x-4,y-h+2.6),(x+4,y-h+2.6))
            open_ = (j+row)%5 < s
            d.poly(d.light, (x-6, y-2), (x+6, y-2), (x+8, y+(4 if open_ else -6)), (x-5, y+(4 if open_ else -6)))
    for x in (-52, 54): d.rod(x, 58, x, 23-m*2, 3, STEEL)
    d.arc(BRASS, 2, (-52, 23-m*2), (0, 33-m*2), (54, 23-m*2))
    for j in range(5+m):
        x = -46+j*90/(4+m); y = 32-m*2-abs(x)*.16
        d.poly(d.light if j%2 else d.base, (x-3, y), (x+3, y), (x+1, y+6))


def drying(d, m, s, t):
    ht = 28-m*3
    for x in (-53, 54):
        d.rod(x, 96, x, ht-5, 4.5); d.rod(x, 70, x+(-10 if x<0 else 10), 95, 2.7)
    d.arc(d.dark, 2, (-53, ht), (-25, ht+5), (0, ht+7), (29, ht+4), (54, ht))
    for j in range(s+1):
        x = -41+j*20; y = ht+7-abs(x)*.115; h = 23+(m*8+j*4)%24
        a = 1.8*math.sin(t*1.5+j)
        if m in (1, 3):
            d.poly(WOOD,(x-2,y-4),(x+2,y-5),(x+1,y+6),(x-2,y+5))
            for f in range(4):
                xx = x+f*2-3
                for side in (-1,1):
                    v=y+h*(.37+.11*f)+side*3
                    d.soft(GREEN if m==1 else BRASS,(xx,v),(xx+side*4,v+1),
                           (xx+side*6,v+7),(xx+side*2,v+5))
                d.arc(GREEN if m==1 else BRASS, 2.6, (x, y+2), (xx, y+h*.5), (xx+f-2+a, y+h-f))
        else:
            if m==2:
                d.poly(CREAM,(x-7,y),(x+7,y-1),(x+8+a,y+h),(x-8,y+12))
            elif m==4:
                d.poly(d.light,(x-7,y),(x+7,y-1),(x+8+a,y+h-1),(x-6+a,y+h))
            else:
                d.soft(d.light if j%2 else d.base, (x-7, y), (x+7, y-1), (x+9+a, y+h-1),
                       (x+3+a, y+h+1), (x-5+a, y+h-2), (x-8, y+12))
            d.arc(CREAM, 1.3, (x-4, y+4), (x-2, y+h*.45), (x-2+a, y+h-4))
            if m!=2:
                d.wash(d.dark,(x+4,y+2),(x+6+a,y+h-3),(x+2+a,y+h-4))
        d.bar(x-1, y-2, 2, 6, WOOD)


def greenhouse(d, m, s, t):
    w = 45+m*2; cap = (16, 24, 10, 21, 14)[m]; y = 44
    for j in range(5):
        x = -w+8+j*(2*w-16)/4; h = 12+(m*3+j*6)%20
        d.bar(x-5, 85, 10, 9, WOOD)
        d.rod(x, 84, x+1, 84-h, 1.5, GREEN)
        for q in (-1, 1): d.oval(x+q*3, 83-h*.6+q*2, 4, 2, GREEN)
        if m==0: d.oval(x+2,83-h,3,2,ROSE)
        elif m==3: d.oval(x+3,84-h*.7,2.2,2.2,BRASS)
    for j in range(5):
        x = -w+j*w/2
        d.rod(x, 95, x, y, 2.2, d.base); d.rod(x, y, x+9, cap, 2, d.base)
        if j != 4: d.line(STEEL, 1.3, (x+3, y+14), (x+9, y+5))
    d.rod(-w+9, cap, w+9, cap, 3, d.base); d.rod(-w, y, w, y, 3, d.base)
    d.rod(w+9, cap, w+12, 84, 3, d.base); d.rod(w, 95, w+12, 84, 2, d.base)
    pier(d, -w-2, 94, 2*w+3)
    l = -w*.49+9; r = l+w*.63
    dy = (y-cap)*(1-s*.31); dx = -9-s*1.6
    d.poly(d.light, (l, cap), (r, cap), (r+dx, cap+dy), (l+dx, cap+dy))
    pane=lambda u,v:(l+(r-l)*u+dx*v,cap+dy*v)
    d.wash(WATER,pane(.08,.07),pane(.53,.07),pane(.22,.91),pane(.08,.91))
    d.wash(CREAM,pane(.57,.07),pane(.64,.07),pane(.32,.91),pane(.25,.91))
    for f in (.35,.77):
        d.line(STEEL,1,(l+(r-l)*f,cap),(l+(r-l)*f+dx,cap+dy))
    d.line(CREAM, 1.7, (l+3, cap+dy*.2), (r-3+dx*.5, cap+dy*.74))


def cable(d, m, s, t):
    hi = 13+m*2; lo = 40+m
    for x, y in ((-53, lo), (54, hi)):
        d.rod(x-9, 96, x, y, 4, STEEL); d.rod(x+9, 96, x, y, 4, STEEL)
        for j in range(3):
            yy = y+14+j*14; width = (yy-y)/(96-y)*8
            d.line(d.dark, 1.5, (x-width, yy+9), (x+width, yy-1))
        d.oval(x, y, 5, 5, d.dark); d.oval(x, y, 2, 2, BRASS)
    d.line(INK, 1.8, (-55, lo-4), (55, hi-4)); d.line(d.dark, 1.4, (-55, lo+4), (55, hi+4))
    x = -44+s*22; y = lo-(x+53)/107*(lo-hi)
    d.oval(x, y-4, 3, 3, STEEL); d.rod(x, y-3, x+1, y+13, 2.4, STEEL)
    w = 10+m*1.6
    d.poly(d.base, (x-w, y+13), (x+w, y+13), (x+w+2, y+32), (x+w-3, y+37), (x-w+2, y+37), (x-w-2, y+30))
    d.wash(d.dark,(x+w*.67,y+14),(x+w-.5,y+14),(x+w+1,y+31),(x+w-3,y+36),(x+w*.67,y+36))
    d.line(d.light,1,(x-w+2,y+32),(x+w-3,y+32))
    for j in range(2+m%2):
        xx = x-w+3+j*(2*w-4)/(2+m%2)
        d.bar(xx, y+16, (2*w-6)/(2+m%2)-1, 9, d.light)
    if m==1:
        for j in range(4): d.oval(x-6+j*4, y+27-j%2, 2.8, 2.8, ROSE)
    elif m==4:
        for dx in (-4, 2): d.rod(x+w+dx, y+38, x+w+dx+5, y+17, 1.6, CREAM)
    elif m==3:
        d.bar(x-w-2,y+12,2*w+4,3,d.dark)


def observatory(d, m, s, t):
    w = 36+m*2; y = 58
    pier(d, -w+3, y, 2*w-6)
    for x in (-w*.55, 0, w*.55): d.bar(x-4, 69, 8, 16, d.dark, 3)
    d.soft(d.base, (-w-2, y), (-w*.92, 40), (-w*.55, 23-m), (0, 17-m),
           (w*.55, 23-m), (w*.92, 41), (w+2, y))
    for yy,ww in ((35-m*.6,w*.79),(47,w*.94)):
        d.arc(d.dark,1.1,(-ww,yy),(0,yy+4),(ww,yy))
        for f in (-.68,-.32,.37,.7):
            d.pin(ww*f,yy+2.4, .87)
    for j in (-1, 1):
        d.arc(d.light, 1.7, (j*w*.09, 19-m), (j*w*.44, 33-m), (j*w*.55, 55))
    d.bar(-w-4, y-2, 2*w+8, 5, d.dark)
    if s:
        d.poly(INK, (-2, 18-m), (2+s, 19-m), (s*5+4, 55), (0, 55))
        with transform(d.p, 6+s, 39, angle=.23+s*.14):
            d.bar(-4, -11-s*5, 8, 24+s*5, STEEL); d.bar(-5, -12-s*5, 10, 4, BRASS)
    for j in range(3): d.bar(-11-j*3, 89+j*3, 22+j*6, 3, STONE)


def theatre(d, m, s, t):
    w = 40+m*3; cap = 12+m%3*3
    for x in (-w, w): d.bar(x-3, cap+2, 6, 81-cap, WOOD)
    if m==1: d.bar(-w,cap+6,2*w,74-cap,CREAM)
    if m==4:
        for x in (-w-2,w+2): d.oval(x,cap+13,5,8,BRASS)
    roof(d, 0, cap+6, w+5, 7, d.base)
    d.bar(-w-4, 79, w*2+8, 13, d.base)
    for j in range(3):
        x=-w+3+j*(2*w-4)/3
        d.bar(x,82,(2*w-12)/3,7,d.dark,1)
        d.line(d.light,.9,(x+2,88),(x+(2*w-12)/3-2,88))
    for x in (-w+4, w-4): d.rod(x, 92, x, 98, 4)
    gap = (0, 8, 18, 29, w-6)[s]
    for sign in (-1, 1):
        d.soft(d.base, (sign*w, cap+9), (sign*gap, cap+9), (sign*(gap+2), 34), (sign*(gap+8), 52),
               (sign*(gap+3), 77), (sign*w, 78))
        d.arc(d.light, 2, (sign*(w-4), cap+10), (sign*(gap+11), 44), (sign*(gap+8), 51))
        if w-gap>12:
            for f in (.28,.65):
                xx=gap+(w-gap)*f
                d.wash(d.dark,(sign*xx,cap+11),(sign*(xx+(w-xx)*.31),50),
                       (sign*(xx+2),75),(sign*(xx+4),49))
    if s >= 2:
        for j in range(s-1):
            x = -8+j*10; y = 62-j%2*4+math.sin(t+j)
            d.rod(x, 79, x, y-3, 1.3)
            d.poly(d.dark if m==1 else d.light, (x, y-5), (x+6, y+6), (x-6, y+6))
            d.oval(x, y-7, 3.6, 4, d.dark if m==1 else CREAM)
            if m==0:
                for dx in (-3,3): d.line(STEEL,.7,(x+dx,y-9),(x+dx*2,cap+8))
            if m%2: d.poly(BRASS, (x-4, y-10), (x-1, y-16), (x+4, y-10))


def press(d, m, s, t):
    w = 30+m*3; y = 41+m
    for x in (-w, w): d.rod(x, 97, x, 18, 6, d.dark)
    d.bar(-w-5, 15, 2*w+10, 8, WOOD)
    h = (0, 8, 16, 22, 4)[s]
    d.rod(0, 11, 0, y+h, 5, STEEL)
    for yy in range(26, y+h, 3): d.line(INK, 1.1, (-2.4, yy+1), (2.4, yy-1))
    d.bar(-5,17,10,5,BRASS,1)
    for x in (-w,w): d.pin(x,19,1.8)
    with transform(d.p, 0, 11, angle=(-.18, -.4, .02, .38, .2)[s]):
        d.rod(-18, 0, 19, 0, 3.4, BRASS)
    d.bar(-w+4, y+h, 2*w-8, 6, d.base); d.bar(-w-6, y+29, 2*w+12, 7, WOOD)
    d.poly(CREAM, (-w+1, y+28), (w-4, y+28), (w+10, y+25), (-w+9, y+25))
    if s == 4:
        d.soft(CREAM, (w-18, y+28), (w+11, y+24), (w+22, 83), (w-3, 92))
        for i in range(3+m): d.line(d.base, 1.5, (w-9+i, 76+i*2), (w+7+i, 74+i*2))
    d.rod(-w+3, 96, w-3, y+37, 3)


def carousel(d, m, s, t):
    w = 44+m*2
    d.oval(0, 92, w, 6, d.dark); d.rod(0, 20, 0, 92, 5, BRASS)
    for j in range(4+m%2):
        a = math.tau*j/(4+m%2)+s*.34+(t*.45 if s==2 else 0)
        x = (w-8)*math.cos(a); y = 73+math.sin(a)*8
        d.rod(x, 32, x, y+4, 2.1, BRASS)
        d.soft(d.light if j%2 else WOOD, (x-9, y), (x-6, y-4), (x+2, y-4), (x+6, y-10),
               (x+10, y-7), (x+7, y-2), (x+3, y+3), (x-6, y+3))
        d.wash(d.base,(x-5,y-3),(x+1,y-3),(x,y+.6),(x-4,y+.6))
        d.p.circ(x+7,y-7,.85,INK,False)
        for q in (-5, 4): d.rod(x+q, y+2, x+q-2, y+8, 1.7)
    for j in range(8):
        l = -w+j*w/4; r = l+w/4
        d.poly(d.base if j%2 else CREAM, (0, 11-m), (r, 31), (r, 36), ((l+r)/2, 39), (l, 36), (l, 31))
    d.rod(0, 10-m, 0, 5-m*.5, 2.1, BRASS)
    d.poly(d.light, (0, 3), (11+m, 5), (0, 8))


def wheel(d, m, s, t):
    r = 30+m*2; x = -11; y = 94-r
    pier(d, 23, 36-m*3, 22); d.bar(22, 31-m*3, 36, 7, WOOD)
    d.oval(x, y, r, r, d.dark); d.oval(x, y, r-4, r-4, d.base)
    a = s*.27+(t*.55 if s in (2, 3) else 0)
    for j in range(7+m):
        ang=a+math.tau*(j+.5)/(7+m)
        pt=lambda radius,offset=0:(x+radius*math.cos(ang+offset),y+radius*math.sin(ang+offset))
        d.wash(d.dark,pt(r*.30),pt(r-5),pt(r-5,.08),pt(r*.35,.055))
        d.pin(*pt(r-2),1.25)
    d.spoke(x, y, r-3, 7+m, a, WOOD)
    for j in range(7+m):
        ang = a+j*math.tau/(7+m)
        with transform(d.p, x+r*math.cos(ang), y+r*math.sin(ang), angle=ang):
            d.bar(-2, -4, 6, 9, WOOD)
            d.line(d.light, .85, (2.5,-3),(2.5,3.8))
    d.rod(x-11, 97, x, y+1, 4.5, STEEL); d.rod(x+11, 97, x, y+1, 4.5, STEEL)
    d.oval(x, y, 4, 4, BRASS)
    for j in range(s):
        d.arc(WATER, 2.4, (25+j*3, 37-m*3), (20+j*3, 48), (18+j*3, 60+s*7), (15+j*3, 88))


def portal(d, m, s, t):
    w = 31+m*3; n = 7+2*(m%3); base = 58
    for j in range(n):
        a = math.pi+j*math.pi/n; b = math.pi+(j+1)*math.pi/n
        pt = lambda angle, radius: (radius*math.cos(angle), base+radius*math.sin(angle))
        d.poly(d.dark if j%3==0 else d.base, pt(a,w), pt(a,w+9), pt(b,w+9), pt(b,w))
        d.wash(d.light,pt(a,w+8.8),pt(b,w+8.8),pt(b-.025,w+7),pt(a+.025,w+7))
        d.wash(d.dark,pt(a,w),pt(b,w),pt(b-.032,w+2.3),pt(a+.032,w+2.3))
        if j%2==0:
            x, y = pt((a+b)/2, w+4)
            d.oval(x, y, 1.6, 2.3, BRASS)
    for sign in (-1, 1):
        x = sign*(w+4); pier(d, x-6, 57, 12); d.bar(x-9, 93, 18, 5, STONE)
        if m==1:
            d.arc(GREEN,2.4,(x,92),(x-sign*5,83),(x+sign*3,72),(x-sign,61))
        if m==2:
            d.poly(CREAM,(x-4,61),(x,63),(x+2,74),(x+4,60))
        if m==4:
            d.poly(BRASS,(x-4,79),(x,71),(x+4,79),(x,86))
    if s:
        for j in range(s):
            r = 7+j*3
            pts = []
            for i in range(17):
                a = math.tau*i/16+.55*j+t*.18
                pts.append((r*math.cos(a), 64+(r+7)*math.sin(a)))
            d.arc(d.light if j%2 else BRASS, 1.5, *pts)
        d.poly(CREAM, (0, 52-s), (4+s, 64), (0, 74+s), (-4-s, 64))


def fountain(d, m, s, t):
    w = 38+m*3; yy = 70-m*3
    d.oval(0, 91, w+4, 6, STONE)
    d.soft(d.base, (-w, 82), (-w*.6, 92), (0, 96), (w*.64, 92), (w, 82))
    for j in range(-3,4):
        x=j*w*.18
        d.line(d.light,1.1,(x,87),(x*.77,93-abs(j)*.9))
    d.oval(0, 82, w, 6, WATER); d.rod(0, 81, 0, yy-21, 5, STONE)
    for j in range(2+m%2):
        y = yy-j*14; rr = 22-j*5
        d.soft(d.light, (-rr, y), (rr, y), (rr*.4, y+7), (-rr*.4, y+7)); d.oval(0, y, rr, 3, WATER)
    if s:
        y = yy-(1+m%2)*14
        for sign in (-1, 1):
            d.arc(WATER, 2.4, (0, y-2), (sign*5, y-s*6), (sign*(7+s), y-s*4), (sign*(9+s*2), y))
            for j in range(s):
                x = sign*(17+j*3)
                d.arc(WATER, 1.8, (x, yy+1), (x+sign*3, yy+6), (x+sign*5, 79-j%2))


def terrace(d, m, s, t):
    for row in range(3):
        left = -48+row*7; right = (17, 35, 57)[row]; yy = 46+row*22
        d.poly(d.dark, (left, yy), (right, yy), (right-4, yy+9), (left-7, yy+9))
        for i in range(1,int((right-left)/10)):
            x=left+i*10
            d.line(WOOD,1.1,(x,yy+2),(x-2,yy+8))
        d.poly(WOOD, (left-8, yy+2), (left+4, yy-6), (right+3, yy-6), (right, yy+2))
        for j in range(3+row):
            x = left+7+j*(right-left-12)/(2+row); h = 4+s*4+(m+j)%4
            d.rod(x, yy-2, x+1, yy-h, 1.6, GREEN)
            for k in range(1+s):
                y = yy-4-k*3; sign = (-1)**k
                if m==3:
                    d.arc(GREEN,1.3,(x,y+1),(x+sign*3,y-3),(x+sign*4,y-8))
                else:
                    d.soft(d.base if j%2 else GREEN, (x, y), (x+sign*3, y-4), (x+sign*(6+m%3), y-5), (x+sign*4, y))
            if s==4: d.oval(x+1, yy-h-1, 3, 2.6, ROSE)


def grotto(d, m, s, t):
    for j in range(7):
        x = -51+j*17; yy = 22+(j%3)*3; h = 14+(j*11+m*7)%28
        d.poly(d.base, (x-9, yy-8), (x+10, yy-7), (x+7, yy+6), (x+2, yy+h), (x-4, yy+9))
        d.wash(d.dark,(x+3,yy-5),(x+9,yy-6),(x+6,yy+6),(x+2,yy+h-1))
        d.line(d.light, 1.5, (x-5, yy-1), (x+1, yy+h-5))
    for x in (-55, 55): rock(d, x, 97, 19, 83, d.dark)
    d.poly(d.dark, (-63, 18), (-45, 9), (-17, 13), (8, 7), (38, 13), (59, 9), (62, 25), (30, 21), (4, 25), (-25, 21), (-57, 28))
    for j in range(3+m):
        x = -36+j*70/(2+m); h = 9+((j*11+m*5)%22)+s*2
        rock(d, x, 96, 13, h, d.base)
    if s:
        for j in range(s):
            x = -34+j*18; y = 52+((j*6+s*4)%22)
            d.soft(WATER, (x, y-3), (x+2, y), (x+1, y+2), (x-2, y+1))


def canopy(d, m, s, t):
    w = 40+m*3; apex = 16+(m%3)*5
    d.rod(-10, apex, -10, 96, 3)
    d.poly(d.dark, (-10, apex), (14, apex-4), (w+10, 88), (w-9, 97))
    d.line(d.light,1.2,(12,apex-1),(w+6,86))
    d.line(d.light,1,(w-8,94),(w+7,87))
    d.poly(d.base, (-w-5, 96), (-10, apex), (w-9, 97))
    gap = 2+s*6
    d.poly(INK, (-10, apex+12), (-10+gap, 95), (-10-gap, 95))
    for sign in (-1, 1):
        d.poly(d.light, (-10, apex+11), (-10+sign*gap, 93), (-10+sign*(gap+5), 89))
        d.line(CREAM, 1.3, (-10+sign*2, apex+7), (-10+sign*(w-8), 91))
    for x, xx, yy in ((-w-16, -24, apex+22), (w+18, 23, apex+16)):
        d.line(WOOD, 1.5, (xx, yy), (x, 95)); d.rod(x-2, 98, x+2, 91, 2)
    if m==2:
        for j in range(6):
            x=16+j*4; yy=apex-2+(j+1)*8
            d.line(BRASS,2,(x,yy),(x+4,yy+4))
    elif m==1:
        d.poly(d.dark,(19,apex+18),(28,apex+32),(17,apex+36))
    elif m==3:
        d.rod(-w+4,90,-w+1,72,2.2)
        d.oval(-w+2,71,3.8,3,BRASS)


def kilnwheel(d, m, s, t):
    w = 28+m*2; top = 60
    d.rod(-w+3, 96, -w+8, top+5, 4); d.rod(w-3, 96, w-8, top+5, 4)
    d.rod(0, 91, 0, top, 4, STEEL); d.oval(0, 88, w-1, 5, d.dark)
    d.oval(0, top+2, w+8, 6, WOOD); d.oval(0, top, w, 4, STONE)
    height = (8, 17, 32, 41, 37)[s]+m%3*2; neck = (14, 11, 8, 13, 16)[m]
    r = 14+m*2
    d.soft(d.base, (-neck, top-height), (neck, top-height), (neck, top-height*.8),
           (r, top-height*.59), (r-2, top-6), (10, top-2), (-10, top-2), (-r, top-height*.52))
    d.oval(0, top-height, neck, 2.6, d.light)
    d.arc(d.dark,.95,(-r*.64,top-5),(0,top-3.5),(r*.64,top-5))
    if s > 1: d.oval(0, top-height, neck-3, 1.6, d.dark)
    for j in range(s): d.arc(d.light, 1.2, (-r*.7, top-6-j*4), (0, top-4-j*4), (r*.7, top-6-j*4))
    if s==4: d.rod(w-4, 57, w+12, 43, 2, BRASS)


def winch(d, m, s, t):
    y = 22+m*2
    for sign in (-1, 1):
        d.rod(sign*43, 96, sign*34, y, 5, WOOD); d.rod(sign*51, 96, sign*36, y+8, 3)
    d.rod(-39, y, 39, y, 5, WOOD)
    d.poly(WOOD,(-41,64),(-28,67),(-27,73),(-42,79))
    d.pin(-39,70,1.4)
    d.oval(-23, y+1, 9, 9, d.base); d.spoke(-23, y+1, 6.5, 5, s*.6, BRASS)
    d.oval(20, y+1, 5, 5, STEEL)
    yy = 72-s*10
    d.line(d.dark, 1.7, (-29, 65), (-29, y+1), (-22, y-6), (21, y-4), (24, y), (24, yy))
    d.arc(BRASS, 2, (24, yy), (24, yy+5), (20, yy+5), (19, yy+2))
    if m%2:
        d.line(WOOD, 1.3, (8, yy+14), (21, yy+5), (34, yy+14))
        d.bar(6, yy+14, 30, 5, d.base)
    else:
        d.arc(WOOD, 1.5, (10, yy+14), (20, yy+5), (31, yy+14))
        d.soft(d.base, (10, yy+14), (31, yy+14), (28, yy+25), (14, yy+25))
    d.gear(-29, 71, 11, 9+m, s*.3, d.base); d.rod(-29, 71, -38+s*2, 76+s, 2.5, BRASS)
    for sign in (-1,1):
        d.pin(sign*34,y,2)
    if not m%2:
        for u in (-.55,.18,.65):
            d.line(d.dark,1,(20+u*9,yy+16),(20+u*7,yy+23))


def belfry(d, m, s, t):
    w = 27+m*2; top = 26+m%2*5
    for x in (-w, w):
        d.rod(x, top, x*1.12, 97, 5)
        d.rod(x*.55, top+2, x, top+17, 2.5)
    roof(d, 0, top, w+9, 16+m, d.base)
    d.bar(-w, top+3, 2*w, 4, WOOD)
    with transform(d.p, 0, top+6, angle=(0, -.21, -.42, .33, .11)[s]):
        h = 36+m*2
        d.rod(0, 0, 0, 10, 2.6, STEEL)
        d.soft(BRASS, (-4, 8), (4, 8), (10, 15), (12, h-9), (18, h), (-18, h), (-12, h-9), (-10, 15))
        d.oval(0, h, 17, 3.6, d.dark); d.oval(s-2, h+2, 3.7, 4.5, STEEL)
        for yy,r in ((16,8),(h-6,12.5),(h-3,14)):
            d.arc(WOOD,1.15,(-r,yy),(0,yy+1.8),(r,yy))
            d.arc(CREAM,.8,(-r+.5,yy-.8),(0,yy+1),(r*.6,yy+.3))
        d.arc(CREAM, 1.5, (-8, 17), (-9, h-9), (-12, h-5))
        d.arc(WOOD, 1.5, (4, 4), (19, 16), (w-5, 46), (w-4, 55))


def viaduct(d, m, s, t):
    n = 2+m%3; w = 112/n; yy = 50-m*3
    for j in range(n):
        x = -56+j*w; ww = w*.5; h = 26+m*2
        d.poly(STONE, (x, yy), (x+w, yy), (x+w, 96), (x+w-5, 96),
               (x+w-6, yy+h), (x+w*.76, yy+14), (x+ww, yy+8), (x+w*.24, yy+14), (x+6, yy+h), (x+5, 96), (x, 96))
        inner=((x+6,yy+h),(x+w*.24,yy+14),(x+ww,yy+8),(x+w*.76,yy+14),(x+w-6,yy+h))
        for k,(u,v) in enumerate(zip(inner,inner[1:])):
            a,b=u; e,f=v
            d.wash(d.light,u,v,(e+(k-1)*.7,f-3),(a+(k-2)*.7,b-3))
            d.line(d.dark,.95,(a,b-.6),(a+(k-2)*1.6,b-5))
        for side in (-1,1):
            toe=x+3 if side<0 else x+w-3
            for y0 in range(yy+int(h)+3,94,6):
                d.line(d.dark,.8,(toe-1.6,y0),(toe+1.6,y0))
        for k in range(3):
            xx=x+(k+.5)*w/3
            d.line(d.dark,.85,(xx,yy+1),(xx+.3,yy+4))
    d.bar(-59, yy-4, 119, 5, d.base)
    for j in range(7): d.rod(-55+j*18, yy-4, -55+j*18, yy-10, 1.5, STEEL)
    d.rod(-56, yy-10, 56, yy-10, 1.7, STEEL)
    x = -44+s*22
    d.bar(x-9, yy-18, 20, 11, d.base, 3); d.bar(x-5, yy-22, 9, 6, d.light)
    for dx in (-5, 7): d.oval(x+dx, yy-7, 2.5, 2.5, INK)
    if m in (0,4): d.line(STEEL,1.3,(x,yy-22),(x+4,yy-27),(x+9,yy-25))
    elif m==1: d.bar(x-8,yy-24,3,8,d.dark)
    elif m==2: rock(d,x+4,yy-17,9,6)
    else: d.poly(CREAM,(x+3,yy-17),(x+9,yy-17),(x+9,yy-13),(x+3,yy-13))


def aerie(d, m, s, t):
    w = 35+m*2; y = 33+m%2*5
    for x in (-w, w): d.rod(x, y, x, 95, 3.5)
    roof(d, 0, y, w+6, 21+m, d.base)
    d.bar(-w-3, 90, 2*w+6, 6, WOOD)
    d.rod(-w, 68, w, 62, 2.2)
    for j in range(2+m%3):
        x = -w+9+j*13
        d.line(CREAM, 1.2, (x, y+1), (x, 50+j*2))
        d.arc(WOOD, 1.8, (x-4, 48+j*2), (x-4, 56+j*2), (x+3, 56+j*2), (x+3, 48+j*2))
    for j in range(1+s):
        x = -w+8+j*12; yy = 65-(x+w)/w*3-(j%2)*9
        d.oval(x, yy, 5, 3.3, d.base if j%2 else BRASS); d.oval(x+3.6, yy-3, 2.8, 2.8, d.light)
        d.p.ell(x-.6,yy+.1,2.8,1.5,d.dark,False)
        d.p.circ(x+4.4,yy-3.6,.68,INK,False)
        d.poly(WOOD, (x+5, yy-3), (x+9, yy-2), (x+5, yy-1))
        d.poly(d.dark, (x-3, yy), (x-10, yy-4), (x-7, yy+2))


def basin(d, m, s, t):
    w = 42+m*2
    d.soft(d.dark, (-w, 75), (-w*.74, 90), (-w*.36, 96), (w*.36, 96), (w*.8, 88), (w, 75))
    for u in (-.7,-.43,-.15,.15,.43,.7):
        d.arc(d.light,1.3,(u*w,81),(u*w*.86,87),(u*w*.62,93))
    d.oval(0, 74, w, 8, d.light); d.oval(0, 74, w-4, 5.5, WATER)
    for j in range(2+m%3):
        x = -w+5+j*13; h = 28+(j*9+m*4)%22
        d.arc(GREEN, 2.5, (x, 74), (x+1, 59), (x-3, 74-h))
        d.oval(x-3, 73-h, 2.5, 6, BRASS)
    for j in range(1+s):
        x = -17+j*10; yy = 74+j%2*2
        d.oval(x, yy, 6, 2, GREEN)
        if s>1:
            for dx in (-3, 0, 3): d.oval(x+dx, yy-3-abs(dx)*.3, 2.5, 3+j%2, ROSE if m%2 else CREAM)


SETS = (
    (bridge, "crossing", "สะพานยก", "canal_drawbridge mill_liftbridge garden_bascule harbor_drawspan castle_footbridge", "level releasing part_raised lifting upright"),
    (oven, "baking", "เตาอบ", "orchard_bread_oven village_clay_oven hillside_bakehouse monastery_oven market_bread_hearth", "sealed kindling firing baking unloading"),
    (shore, "tidal", "ชายฝั่ง", "reed_flats basalt_shore estuary_marker marsh_tidepool cockle_bank", "ebb shallows advancing rising highwater"),
    (auditorium, "performance", "อัฒจันทร์", "school_bleachers recital_seating garden_grandstand festival_gallery rehearsal_terraces", "folded admitting first_rows filling ready"),
    (drying, "craft", "ราวตาก", "indigo_dye_yard herb_drying_line sailcloth_yard flax_drying_yard paper_drying_line", "first_hung second_hung half_loaded filling fully_loaded"),
    (greenhouse, "horticulture", "เรือนกระจก", "orchid_glasshouse fern_house alpine_coldframe citrus_house seedling_house", "closed vent_cracked venting aired fully_open"),
    (cable, "transport", "กระเช้า", "alpine_gondola orchard_cableway cliff_funicular ravine_skycar glacier_lift", "lower_stop departing midspan approaching upper_stop"),
    (observatory, "astronomy", "หอดูดาว", "hill_observatory lunar_dome solar_dome comet_station polar_observatory", "sealed unlatching slit_open sighting surveying"),
    (theatre, "puppetry", "โรงหุ่น", "marionette_booth shadow_play_stage fairy_puppet_tent street_puppet_stage court_mini_theatre", "curtained opening entrance duet ensemble"),
    (press, "printing", "แท่นอัด", "bookbinders_press woodcut_press herbarium_press etching_press paper_sizing_press", "raised lowering contacting pressed released"),
    (carousel, "fairground", "ม้าหมุน", "garden_roundabout fairground_carousel seaside_gallopers toyland_carousel lantern_roundabout", "boarding departing circling coasting arrived"),
    (wheel, "hydraulics", "ระหัดน้ำ", "overshot_millwheel paddy_waterwheel pottery_watermill alpine_paddlewheel canal_scoopwheel", "idle trickling turning full_flow spillway"),
    (portal, "fantasy", "ซุ้มประตูเวท", "moonstone_arch dreaming_threshold frostgate sunken_star_arch ember_portal", "dormant awakened attuning crossing resonance"),
    (fountain, "waterworks", "น้ำพุ", "courtyard_fountain spa_cascade cloister_fountain springhouse_basin moonwell_cascade", "still primed bubbling flowing cascading"),
    (terrace, "agriculture", "แปลงขั้นบันได", "tea_terraces herb_steps alpine_nursery rice_seedbeds hillside_blossom_rows", "planted emerging leafing flourishing flowering"),
    (grotto, "underground", "โพรงหิน", "limestone_grotto salt_cavern ice_gallery quartz_chamber glowstone_hollow", "dry condensing dripping trickling seepage"),
    (canopy, "shelter", "กระโจม", "ridge_bivouac expedition_tent desert_pavilion shepherd_tent pilgrim_shelter", "laced unfastened parted drawn open"),
    (kilnwheel, "ceramics", "แป้นหมุน", "village_kickwheel stoneware_wheel slipware_wheel porcelain_wheel raku_throwing_wheel", "centering opening pulling necking trimming"),
    (winch, "lifting", "รอกยก", "quarry_hoist dock_sling well_windlass orchard_hoist cavern_winch", "lowered tensioned lifting halfway aloft"),
    (belfry, "bells", "หอระฆัง", "garden_belfry monastery_bellgate harbor_mistbell shrine_bellframe alpine_campanile", "rest drawing first_strike return_swing damping"),
    (viaduct, "transit", "สะพานโค้ง", "hill_tram_viaduct coast_rail_arch quarry_tramway valley_mail_viaduct festival_minirail", "entering first_arch midspan last_arch leaving"),
    (aerie, "aviary", "เรือนนก", "finch_flight dove_court songbird_pavilion canary_veranda sparrow_shelter", "first_perch pair trio gathering flock"),
    (basin, "watergarden", "อ่างไม้น้ำ", "lotus_pool reed_basin lily_court spring_marsh_pool enchanted_watergarden", "first_pad twin_pads budding blooming flower_drift"),
)


def cairns(d, m, s, t):
    for j in range(3+m%2):
        x = (-43, 0, 37, 54)[j]; width = (30, 40, 24, 15)[j]; y = 97-(j%2)*2
        for i in range(2+s+(j+1)%3):
            h = 5+(i*3+j+m)%5; w = max(6, width-i*3)
            rock(d, x+math.sin(i*2+m+j)*2, y, w, h, d.base if i%2 else STONE)
            y -= h-1
        if s>=3:
            d.rod(x, y, x, y-13, 1.6)
            d.poly(d.light, (x, y-14), (x+10, y-12), (x+4, y-8), (x, y-9))


SETS += ((cairns, "wayfinding", "หลักหิน", "summit_cairns trail_marker_cairns pilgrim_stone_piles tundra_waystones dream_path_cairns",
          "foundation stacking balanced flagged completed"),)

NAMES = (
    ("สะพานยกข้ามคลอง สะพานโรงสี สะพานกระดกในสวน สะพานท่าเรือ สะพานปราสาท", "ราบ ปลดล็อก ยกบางส่วน กำลังยก ยกสุด"),
    ("เตาขนมปังสวนผลไม้ เตาดินหมู่บ้าน เตาอบไหล่เขา เตาอบอาราม เตาขนมปังตลาด", "ปิดเตา ก่อไฟ เร่งไฟ อบขนม นำออก"),
    ("หาดกออ้อ ชายฝั่งบะซอลต์ หลักวัดปากน้ำ แอ่งน้ำชายเลน สันดอนหอยแครง", "น้ำลง น้ำตื้น น้ำเริ่มมา น้ำขึ้น น้ำเต็ม"),
    ("อัฒจันทร์โรงเรียน ที่นั่งห้องดนตรี อัฒจันทร์สวน ที่นั่งงานเทศกาล ที่นั่งลานซ้อม", "พับเก็บ เริ่มรับผู้ชม เปิดแถวแรก ทยอยเปิด พร้อมนั่ง"),
    ("ลานตากคราม ราวตากสมุนไพร ลานตากผ้าใบเรือ ลานตากแฟลกซ์ ราวตากกระดาษ", "แขวนชิ้นแรก แขวนชิ้นที่สอง ครึ่งราว เกือบเต็ม เต็มราว"),
    ("โรงกล้วยไม้ โรงเฟิน แปลงกระจกพืชภูเขา โรงส้ม โรงกล้าไม้", "ปิดช่องลม แง้ม ระบายอากาศ เปิดกว้าง เปิดสุด"),
    ("กระเช้าแอลป์ กระเช้าสวนผลไม้ กระเช้าหน้าผา กระเช้าข้ามหุบเหว กระเช้าธารน้ำแข็ง", "สถานีล่าง ออกตัว กลางสาย ใกล้ถึง สถานีบน"),
    ("หอดูดาวบนเขา โดมดูดวงจันทร์ โดมดูดวงอาทิตย์ สถานีดาวหาง หอดูดาวขั้วโลก", "ปิดโดม ปลดกลอน เปิดช่อง ตั้งกล้อง สำรวจฟ้า"),
    ("เวทีหุ่นชัก โรงหนังเงา เต็นท์หุ่นนางฟ้า โรงหุ่นริมทาง โรงละครจิ๋วราชสำนัก", "ปิดม่าน เปิดม่าน ตัวแรกออก คู่แสดง ครบคณะ"),
    ("แท่นอัดปกหนังสือ แท่นพิมพ์แกะไม้ แท่นอัดพรรณไม้ แท่นพิมพ์กัดกรด แท่นอัดกระดาษ", "ยกแท่น ลดระดับ แตะชิ้นงาน อัดแน่น คลายแท่น"),
    ("ม้าหมุนในสวน ม้าหมุนงานวัด ม้าหมุนริมทะเล ม้าหมุนเมืองของเล่น ม้าหมุนประดับโคม", "ขึ้นประจำที่ ออกตัว หมุนรอบ ชะลอ ถึงจุดจอด"),
    ("กังหันรับน้ำด้านบน ระหัดวิดนาน้ำ กังหันโรงปั้น กังหันลำธารเขา ระหัดตักน้ำคลอง", "หยุดนิ่ง น้ำหยด เริ่มหมุน น้ำเต็มราง ระบายน้ำ"),
    ("ซุ้มหินจันทรา ธรณีประตูนิทรา ประตูน้ำค้างแข็ง ซุ้มดาวจมน้ำ ประตูเถ้าถ่าน", "หลับใหล ตื่น ปรับคลื่น เปิดทาง สะท้อนพลัง"),
    ("น้ำพุลานบ้าน น้ำตกขั้นโรงอาบน้ำ น้ำพุระเบียงอาราม อ่างต้นน้ำ น้ำตกบ่อจันทรา", "น้ำนิ่ง เตรียมน้ำ ผุดฟอง ไหล พวยพุ่ง"),
    ("ไร่ชาขั้นบันได สวนสมุนไพรขั้นบันได เรือนเพาะพืชภูเขา แปลงกล้าข้าว แปลงดอกไม้ไหล่เขา", "ลงกล้า แทงยอด แตกใบ งอกงาม ออกดอก"),
    ("ถ้ำหินปูน ถ้ำเกลือ โถงน้ำแข็ง ห้องผลึกควอตซ์ โพรงหินเรืองแสง", "แห้ง จับไอ หยดน้ำ หยดถี่ น้ำซึม"),
    ("เต็นท์สันเขา เต็นท์สำรวจ กระโจมทะเลทราย เต็นท์คนเลี้ยงแกะ เต็นท์นักแสวงบุญ", "ผูกปิด แก้เชือก แหวกม่าน รั้งม่าน เปิดเต็ม"),
    ("แป้นถีบหมู่บ้าน แป้นปั้นสโตนแวร์ แป้นปั้นน้ำดิน แป้นปั้นพอร์ซเลน แป้นปั้นรากุ", "ตั้งศูนย์ เปิดโพรง ดึงผนัง ขึ้นคอ แต่งขอบ"),
    ("รอกเหมืองหิน รอกท่าเรือ กว้านบ่อน้ำ รอกสวนผลไม้ กว้านถ้ำ", "ลดลง ขึงเชือก เริ่มยก ครึ่งระยะ ลอยสูง"),
    ("หอระฆังสวน ซุ้มระฆังอาราม ระฆังหมอกท่าเรือ คานระฆังศาลเจ้า หอระฆังภูเขา", "นิ่ง เหนี่ยวเชือก ตีครั้งแรก แกว่งกลับ ผ่อนเสียง"),
    ("สะพานรถรางภูเขา สะพานรถไฟชายทะเล รางเหมืองหิน สะพานรถไปรษณีย์ รถไฟจิ๋วงานวัด", "เข้าสะพาน ซุ้มแรก กลางช่วง ซุ้มท้าย ออกจากสะพาน"),
    ("กรงนกฟินช์ ลานนกพิราบ ศาลานกเพลง ระเบียงนกคีรีบูน ที่พักนกกระจอก", "เกาะตัวแรก เกาะคู่ สามตัว รวมฝูง เต็มคอน"),
    ("สระบัวหลวง อ่างกออ้อ ลานบัวสาย แอ่งบึงน้ำพุ สวนน้ำต้องมนตร์", "ใบแรก ใบคู่ ตูม เริ่มบาน ดอกลอยเต็ม"),
    ("กองหินยอดเขา หลักหินริมทาง กองหินผู้แสวงบุญ หินบอกทางทุนดรา หลักหินทางฝัน", "วางฐาน ซ้อนชั้น จัดสมดุล ปักธง เสร็จสมบูรณ์"),
)


def install(scene):
    for i, (painter, family, label, models, states) in enumerate(SETS):
        for m, model in enumerate(models.split()):
            for s, state in enumerate(states.split()):
                def draw(c, p, t, k, *, _p=painter, _m=m, _s=s, _col=PALETTES[(i+1)%3][m], **kw):
                    illustration(p, _p, _m, _s, t, _col)
                name, beat = NAMES[i]
                scene(f"setpiece_{model}_{state}", f"{name.split()[m]} — {beat.split()[s]}",
                      [family, model, state, label], 1.72)(draw)
