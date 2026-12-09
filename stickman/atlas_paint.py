"""Ground planes, built fabric and practical fittings for the story atlas."""
import math
import random

import cairo

from .core import C, Pen, lit, mix, shade

STONE=(133,125,117); WOOD=(140,99,67); STEEL=(94,119,128)
DARK=(51,62,68); BRASS=(203,156,83); BONE=(226,212,177); SEA=(88,149,151)


def block(p,x,y,w,h,d,col):
    """Front lower-left origin; depth recedes to the right."""
    dx,dy=d,-d*.48
    p.rect(x,y-h,w,h,col,False,shade=.85)
    p.poly([(x+w,y),(x+w+dx,y+dy),(x+w+dx,y+dy-h),(x+w,y-h)],shade(col,.66),False)
    p.poly([(x,y-h),(x+dx,y+dy-h),(x+w+dx,y+dy-h),(x+w,y-h)],mix(col,BONE,.34),False)
    p.line([(x,y-h),(x+w,y-h)],mix(col,BONE,.53),1.65)


def pool(p,x,y,rx,ry,col,opacity):
    c=p.c
    c.save();c.translate(x,y);c.scale(rx,ry)
    g=cairo.RadialGradient(0,0,0,0,0,1)
    for stop,a in ((0,1),(.48,.82),(.78,.32),(1,0)):
        g.add_color_stop_rgba(stop,*C(lit(col,p.k),a*opacity))
    c.set_source(g);c.arc(0,0,1,0,math.tau);c.fill();c.restore()


def brace(p,a,b,width,col):
    x,y=a;xx,yy=b
    length=math.hypot(xx-x,yy-y)
    nx,ny=(yy-y)/length*width/2,(x-xx)/length*width/2
    face=[(x-nx,y-ny),(xx-nx,yy-ny),(xx+nx,yy+ny),(x+nx,y+ny)]
    p.poly(face,col,shade=.9)
    p.line(face[2:],mix(col,BONE,.52),2.3)
    for u in (.045,.955):
        p.circ(x+(xx-x)*u,y+(yy-y)*u,max(1.7,width*.16),DARK,False)


def rock(p,x,y,w,h,col):
    pts=[(x-w*.5,y-h*.09),(x-w*.41,y-h*.56),(x-w*.12,y-h),
         (x+w*.21,y-h*.91),(x+w*.49,y-h*.32),(x+w*.46,y),(x-w*.23,y+h*.04)]
    p.poly(pts,col,False,shade=.9)
    p.poly([pts[2],pts[3],pts[4],(x+w*.15,y-h*.25)],mix(col,BONE,.18),False)
    p.poly([pts[0],pts[1],pts[2],(x-w*.17,y-h*.24)],shade(col,.8),False)


def strata(p,r,y,h,col):
    pts=[]
    x=-650
    while x<3300:
        pts.append((x,y-h*(.42+.30*math.sin(x/257+r.random()*.38)+r.random()*.28)))
        x+=r.randrange(70,166)
    p.poly(pts+[(pts[-1][0],y+12),(-650,y+12)],col,False,shade=.7)
    for i in range(1,len(pts)-1):
        a,b=pts[i:i+2]
        if a[1]<pts[i-1][1] and a[1]<b[1]:
            p.poly([a,b,(b[0]+37,y+7),(a[0]+27,y-h*.18)],shade(col,.78),False)


def geology(p,kind,y,col,seed):
    r=random.Random(seed)
    if kind=='cave':
        # A scalloped vault, with curved bedding in front of the remote rock faces.
        for j in range(2):
            pts=[(x,-65+60*j+(63+28*j)*math.cos(x/194+seed*.41+j)
                  +39*math.sin(x/99+j)+r.randrange(-12,13)) for x in range(-490,2991,53)]
            p.poly([(-490,-200),(2998,-200)]+pts[::-1],shade(col,.93-.24*j),False)
            for n in range(1,len(pts)-7,7):
                p.line([(x,yy-13) for x,yy in pts[n:n+5]],mix(col,BONE,.18),2.5,.57)
    for offset,ht,c in ((-66,203,mix(col,SEA,.26)),(-19,123,shade(col,.91)),(7,55,shade(col,.82))):
        strata(p,r,y+offset,ht,c)


def aperture(p,x,y,w,h,col,night):
    block(p,x-10,y+8,w+20,h+18,11,shade(col,.70))
    p.rect(x,y-h,w,h,DARK,False)
    p.rect(x+10,y-h+10,w-17,h-17,(90,113,135) if night else (170,199,196),False,shade=.95)
    for j in range(1,5):
        p.rect(x+w*j/5-3,y-h+6,7,h-8,col,False)
    p.rect(x+3,y-h*.44,w-4,7,col,False)
    block(p,x-10,y+9,w+24,9,10,col)


def middle(c,m,kind,base,seed,wall,ground):
    """Opaque/attached terrain transitions stay with their horizon when the camera travels."""
    p=Pen(c,m['k'],ol=2);r=random.Random(seed)
    if kind in ('lab','hall','hangar','attic'):
        for j,x in enumerate(range(-525+seed%201,2760,733)):
            w,h={'attic':(167,103),'hangar':(308,112),'hall':(142,142),'lab':(192,91)}[kind]
            if kind=='lab':
                # The lab already has a clerestory. Fit service panels below it instead.
                col=mix(wall,STEEL,.33)
                block(p,x,base-40,w,77,11,col)
                for n in range(6):
                    p.line([(x+12,base-53-n*8),(x+w*.48,base-53-n*8)],shade(col,.66),2.4)
                p.circ(x+w*.78,base-80,14,BONE);p.line([(x+w*.78,base-80),(x+w*.78+7,base-85)],DARK,2)
            else:
                aperture(p,x,base-270-j%2*13,w,h,mix(wall,WOOD,.31),m['win_night'])
            # Projection of the glazing onto the floor, including the missing muntins.
            for n in range(5):
                xx=x+n*w/5
                p.poly([(xx,base+3),(xx+w/5-5,base+3),(xx-89+w*.23,base+71),
                        (xx-96,base+71)],(243,221,167),False,a=.048 if m['win_night'] else .15)
        if kind in ('lab','hangar'):
            for x in range(-379,2850,351):
                block(p,x,base,14,219,8,shade(wall,.78))
                block(p,x-5,base+1,26,17,7,wall)
            p.line([(-330,base-214),(2730,base-214)],mix(wall,STEEL,.48),12)
        return
    if kind=='roof':
        for x in range(-400,2800,191):
            ht=r.randrange(52,119)
            block(p,x,base-10,158,ht,38,mix(wall,STEEL,.52))
            block(p,x-4,base-ht-6,165,8,40,shade(wall,.78))
            for n in range(3):
                p.rect(x+14+n*44,base-ht+12,27,19,BRASS if m['lights'] else DARK,False,a=.77)
        block(p,-365,base+20,3140,42,18,shade(wall,.84))
        for x in range(-364,2790,184):block(p,x,base-17,181,9,23,mix(wall,BONE,.3))
    elif kind in ('coast','dock','wetland','cloud'):
        if kind in ('dock','cloud'):
            for x in range(-392,2790,289):
                block(p,x,base+12,23,48,11,shade(WOOD,.82))
                p.line([(x+20,base-26),(x+142,base-2),(x+295,base-26)],WOOD,3.8,smooth_=True)
            block(p,-385,base+27,3140,15,12,ground)
        else:
            pts=[(x,base+9+11*math.sin(x/170)+r.randrange(-4,5)) for x in range(-390,2820,36)]
            p.poly(pts+[(x,y+8) for x,y in reversed(pts)],mix(ground,BONE,.55),False)
            for j in range(34):
                x=r.randint(-370,2770);y=base+22
                if kind=='coast':rock(p,x,y,r.randrange(16,54),r.randrange(6,23),mix(ground,STONE,.76))
                else:
                    for n in range(5):
                        dx=r.randrange(-19,18);p.taper([(x,y),(x+dx*.5,y-17),(x+dx,y-r.randrange(28,48))],3,1,shade(wall,.69))
    elif kind in ('sea','cave','mesa','garden'):
        if kind=='garden':
            for x in range(-500,2800,269):
                col=mix(ground,wall,.46)
                block(p,x,base+11,266,25,18,col)
                for n in range(5):p.line([(x+40+n*55,base+8),(x+46+n*55,base-12)],shade(col,.7),2)
        else:
            for _ in range(47):
                x=r.randint(-400,2750);y=base+r.randrange(2,34)
                rock(p,x,y,r.randrange(18,96),r.randrange(6,34),mix(ground,wall,r.uniform(.22,.74)))
    elif kind=='micro':
        for x in range(-405,2720,335):
            block(p,x,base+9,328,37,31,mix(wall,WOOD,.54))
            for xx in (x+24,x+296):
                p.circ(xx,base-13,6,STEEL);p.line([(xx-3,base-11),(xx+3,base-15)],DARK,2)


def practical(p,key,m):
    """Local light has an identifiable source, independent of the ambient sky."""
    lamps={'glassblower':(-17,-123,114),'puppet_screen':(1,-205,106),
           'underground_lake':(0,-106,59),'planetarium':(-11,-167,52),
           'amber_vault':(16,-177,82),'jelly_gallery':(0,-233,63)}
    if key=='lantern_launch':
        for x,y in ((-113,-203),(2,-169),(111,-203)):
            pool(p,x,y,40,58,(255,197,99),.53 if m['lights'] else .25)
    if key in lamps:
        x,y,r=lamps[key];col=SEA if key in ('planetarium','jelly_gallery') else (255,187,86)
        pool(p,x,y,r,r*.79,col,.52 if m['lights'] else .37)
        if key in ('underground_lake','glassblower'):
            pool(p,x,-6,r*.91,r*.12,col,.43)


def hanging(p,key,x,y,h):
    # The catalog puts the bottom of suspended pieces at the anchor, not their hook.
    length={'curtain':1.32,'chain_hanging':1.28,'lantern_paper':1.46}[key]*h
    win=key=='curtain'
    w=h*(1.23 if win else .56)
    block(p,x-w*.62,y+2,11,length,9,WOOD)
    brace(p,(x-w*.6+6,y-length+.27*h),(x-w*.6+h*.2,y-length+4),6,WOOD)
    block(p,x-w*.62-6,y-length+7,w+(h*.16 if win else 12),9,8,WOOD)
    if win:
        for xx in (x-h*.47,x+h*.47):
            p.line([(xx,y-length+4),(xx,y-h)],STEEL,3)
    else:
        p.line([(x,y-length+4),(x,y-h)],STEEL,3)


# The side margins show the site's workflow without filling its central blocking marks.
SUPPLIES=(
    'spools spools folded floats cubbies spools gauges spools planters vessels',
    'buoys buoys gauges outcrop gauges vessels buoys reeds spools cubbies',
    'outcrop cubbies outcrop gauges trays cubbies outcrop buoys outcrop trays',
    'trays cubbies folded vessels spools folded trays folded folded vessels',
    'cubbies folded spools gauges folded spools gauges cubbies vessels gauges',
    'folded vessels trays cubbies vessels cubbies spools gauges vessels planters',
)


def yard(p,index,x,y,seed):
    r=random.Random(seed);form=SUPPLIES[index//10].split()[index%10]
    c=p.c;c.save();c.translate(x,y)
    if x>960:c.scale(-1,1)
    c.scale(.83,.83)
    pool(p,10,1,152,19,DARK,.34)
    if form in ('spools','buoys','floats'):
        trestle(p,-100,0,174,49,WOOD)
        if form=='spools':
            for j in range(3):
                xx=-83+j*60;rad=r.randint(18,30)
                p.rect(xx,-58-2*rad,18,rad*2,WOOD)
                p.ell(xx,-58-rad,rad*.48,rad,STEEL)
                p.ell(xx+18,-58-rad,rad*.48,rad,WOOD)
                p.ell(xx+18,-58-rad,rad*.29,rad*.69,BRASS)
                p.circ(xx+18,-58-rad,3,DARK)
        else:
            for j in range(3):
                xx=-63+j*54;rr=r.randint(15,24)
                p.ell(xx,-61-rr,rr*.83,rr,SEA if j%2 else BRASS)
                p.line([(xx-rr*.75,-61-rr),(xx+rr*.75,-61-rr)],BONE,4)
                p.line([(xx,-62-rr*2),(xx+6,-78-rr*2),(xx+13,-71-rr*2)],WOOD,2)
    elif form in ('trays','cubbies','folded'):
        col=mix(WOOD,STEEL,r.random()*.55)
        trestle(p,-104,0,177,49,col)
        if form=='cubbies':
            block(p,-104,-50,182,98,19,col)
            for n in range(8):
                xx=-99+n%4*44;yy=-143+n//4*45
                p.rect(xx,yy,39,39,shade(col,.69))
                p.rect(xx+12,yy+11,15,7,BONE,False)
        else:
            for j in range(3):
                xx=-90+j*57
                for n in range(r.randrange(2,5)):
                    cc=(BONE,SEA,WOOD)[(n+j)%3] if form=='folded' else WOOD
                    block(p,xx+n%2*3,-53-n*7,48,7,13,cc)
    elif form=='gauges':
        block(p,-93,0,155,25,24,STONE)
        for j in range(2):
            xx=-56+j*81;ht=112-j*38
            block(p,xx,-18,11,ht,8,STEEL)
            p.circ(xx+5,-ht-19,28-j*5,STEEL)
            p.circ(xx+5,-ht-19,22-j*5,BONE)
            p.line([(xx+5,-ht-19),(xx+(-1)**j*12,-ht-26)],DARK,3)
    elif form=='vessels':
        block(p,-98,1,172,12,24,STONE)
        for j in range(3):
            xx=-63+j*56;ht=r.randrange(52,102);rad=r.randrange(16,25)
            p.curve([(xx-rad*.6,-11),(xx-rad,-42),(xx-rad*.7,-ht+8),
                     (xx-rad*.55,-ht),(xx+rad*.55,-ht),(xx+rad,-48),(xx+rad*.63,-11)],(WOOD,SEA,BRASS)[j])
            p.ell(xx,-ht,rad*.58,4,DARK)
    elif form=='outcrop':
        for j in range(9):
            xx=r.randrange(-131,118);w=r.randrange(37,103)
            rock(p,xx,-16+j*2,w,w*r.uniform(.34,.95),mix(STONE,STEEL,r.random()*.8))
    else:
        if form=='planters':block(p,-108,0,181,31,21,WOOD)
        for j in range(21):
            xx=r.randrange(-98,74);yy=-28 if form=='planters' else r.randrange(-9,0)
            dx=r.randrange(-22,25);ht=r.randrange(28,92)
            p.taper([(xx,yy),(xx+dx*.33,yy-ht*.56),(xx+dx,yy-ht)],5,1,(111,137,89))
            p.ell(xx+dx,yy-ht,4,9,BRASS)
    c.restore()


def trestle(p,x,y,w,h,col):
    for xx in (x,x+w):
        block(p,xx+14,y-11,9,h,11,shade(col,.74))
    brace(p,(x+3,y-10),(x+w-2,y-h+10),8,shade(col,.83))
    for xx in (x,x+w):
        block(p,xx,y,11,h,12,col)
    block(p,x-8,y-h+6,w+28,12,18,col)


def gantry(p,x,y,w,h,col):
    for xx in (x,x+w):
        block(p,xx-12,y,38,12,13,STONE)
        block(p,xx,y-10,14,h-10,12,col)
        brace(p,(xx+7,y-h+62),(xx+(55 if xx==x else -44),y-h+7),9,col)
    block(p,x-13,y-h+12,w+43,19,14,col)


def winch(p,x,y):
    block(p,x-29,y,59,12,13,WOOD)
    for dx in (-17,19):block(p,x+dx,y-9,9,24,7,STEEL)
    p.rect(x-17,y-39,45,20,WOOD)
    for n in range(8):p.line([(x-13+n*5,y-38),(x-16+n*5,y-20)],BONE,2.4)
    for dx in (-20,26):p.ell(x+dx,y-30,4,14,STEEL)
    p.line([(x+28,y-29),(x+38,y-37),(x+44,y-35)],BRASS,3.7)


def nest(p,seed,col,count=12):
    r=random.Random(seed)
    for j in range(count):
        x=r.randrange(-226,220);y=r.randrange(-12,3);w=r.randrange(18,59)
        rock(p,x,y,w,w*r.uniform(.23,.53),mix(col,STONE,r.uniform(.1,.45)))


def landing(p,key,seed):
    """Support geometry behind the hero, in the hero's own coordinate system."""
    if key in ('balloon_post','kite_port','airship_dock','cloud_ferry','cable_gondola'):
        block(p,-225,2,435,14,22,WOOD)
        for x in (-222,193):block(p,x,-6,16,42,9,WOOD)
        wx=-170 if key in ('airship_dock','cloud_ferry') else 155
        winch(p,wx,-10)
        ax,ay={'balloon_post':(20,-122),'kite_port':(27,-80),'airship_dock':(-145,-165),
               'cloud_ferry':(-191,-108),'cable_gondola':(215,-372)}[key]
        p.line([(wx,-40),((ax+wx)/2,(ay-40)/2+19),(ax,ay)],WOOD,3,smooth_=True)
        if key=='cable_gondola':
            brace(p,(204,-13),(209,-372),15,STEEL)
            brace(p,(166,-13),(209,-190),10,STEEL)
    elif key in ('pigeon_loft','flood_archive','roof_apiary'):
        if key=='roof_apiary':
            for x in (-186,-54,78):block(p,x-9,3,111,12,18,STONE)
        else:
            w,h=(241,131) if key=='pigeon_loft' else (318,108)
            trestle(p,-w/2,-1,w,h,WOOD)
            # Weather side and returning roof slope recede behind the gable.
            x,y,w,h,dx=( -162,-129,312,158,39) if key=='pigeon_loft' else (-183,-107,356,135,31)
            block(p,x,y,w,h,dx,WOOD)
            peak=-375 if key=='pigeon_loft' else -351
            p.poly([(x+w+22,y-h+6),(-12,peak),(-12+dx,peak-13),(x+w+dx+21,y-h-11)],shade(WOOD,.73))
    elif key in ('parachute_loft','lantern_launch','indigo_vats','noodle_dryer','weaving_pit'):
        for x in (-182,175):
            block(p,x-23,2,48,10,14,STONE)
            brace(p,(x+7,-7),(x+35,-92),10,WOOD)
        if key=='parachute_loft':block(p,-26,-1,95,21,17,WOOD)
    elif key in ('wind_tunnel','jelly_gallery','wave_organ','prism_fountain','orrery','zoetrope','planetarium','listening_well','sundial_court'):
        rad={'wind_tunnel':203,'jelly_gallery':219,'wave_organ':226,'prism_fountain':203,
             'orrery':135,'zoetrope':115,'planetarium':139,'listening_well':149,'sundial_court':207}[key]
        for y,rx,ry,col in ((-4,rad,17,shade(STONE,.66)),(-10,rad,17,STONE)):
            p.ell(0,y,rx,ry,col)
        if key=='wind_tunnel':
            block(p,-49,-18,96,44,18,STEEL)
            for n in range(6):p.rect(-39+n*13,-56,6,23,DARK,False)
        if key=='jelly_gallery':
            p.line([(-154,-19),(-154,-86),(144,-86),(144,-23)],STEEL,9)
    elif key in ('kelp_farm','whale_fall','salt_cathedral','amber_vault','seed_bunker','lava_tube','root_library','sandstone_steps'):
        nest(p,seed,SEA if key in ('kelp_farm','whale_fall') else STONE,25)
        if key=='whale_fall':
            for j in range(9):
                x=-180+40*j
                p.line([(x,-69-j*3),(x+12,-49),(x+8,-21),(x+25,-9)],shade(BONE,.73),7,smooth_=True)
        elif key=='lava_tube':
            p.curve([(-195,-3),(-138,-190),(-20,-260),(111,-212),(163,-91),(159,-2)],shade(STONE,.51))
            p.curve([(-103,-1),(-78,-116),(1,-172),(77,-127),(109,-1)],shade(STONE,.29))
        elif key=='root_library':block(p,-102,-9,197,213,18,shade(WOOD,.51))
        elif key=='amber_vault':
            for x,w,h in ((-197,123,41),(-46,149,89),(124,73,28)):block(p,x,1,w,h,17,STONE)
    elif key in ('bathysphere','tide_calendar','rain_harvest'):
        if key=='bathysphere':
            gantry(p,-163,-2,318,372,STEEL)
            p.ell(0,-368,18,17,WOOD);p.circ(0,-368,8,BRASS)
        elif key=='rain_harvest':
            for x,h in ((-165,291),(144,313)):
                block(p,x,0,13,h,10,WOOD)
            brace(p,(-157,-283),(-48,-223),9,WOOD)
            brace(p,(149,-303),(-41,-223),9,WOOD)
        else:
            for x in range(-197,200,53):rock(p,x,0,51,19,STONE)
    elif key=='pearl_barges':
        # Barges are hauled out onto slipway cradles for sorting, not afloat on the deck.
        for n in range(3):
            x=-203+n*132;ht=11+n%2*35
            block(p,x+2,1,103,10,14,WOOD)
            for dx,lean in ((12,13),(92,-12)):
                brace(p,(x+dx,-6),(x+dx+lean,-ht-19),10,WOOD)
        p.line([(-161,-305),(107,-250),(119,-82)],WOOD,4)
    elif key in ('underground_lake','mangrove_walk'):
        p.curve([(-261,-31),(-211,-78),(-93,-90),(57,-83),(201,-92),(254,-48),
                 (210,-5),(81,2),(-69,-3),(-193,3)],SEA,False,shade=.8)
        for j in range(11):
            x=-220+j*41;y=-16-j%3*13
            p.line([(x,y),(x+14,y+1),(x+28,y-1)],BONE,2,.61)
        if key=='mangrove_walk':
            p.line([(-235,-151),(-91,-173),(45,-171),(210,-207)],WOOD,5)
    elif key in ('coracle_yard','geode_studio','letterpress_type','cheese_cave','felt_workshop'):
        if key=='coracle_yard':
            trestle(p,-182,-1,306,81,WOOD)
            brace(p,(-141,-79),(-19,-181),12,WOOD)
        if key=='letterpress_type':
            block(p,-203,1,391,308,35,shade(WOOD,.75))
            block(p,-212,-305,405,13,36,WOOD)
        if key=='cheese_cave':
            for y in (-29,-132,-235):block(p,-206,y,411,11,25,WOOD)
            brace(p,(-172,-15),(182,-297),13,shade(WOOD,.75))
        if key=='geode_studio':
            for x,y in ((-85,-97),(122,-98)):block(p,x-48,y,94,34,14,WOOD)
        if key=='felt_workshop':
            for x in (-135,-3,132):p.ell(x,-132,25,8,WOOD)
    elif key in ('clock_escapement','typewriter_keys','mirror_maze','long_camera','music_box'):
        if key=='clock_escapement':
            block(p,-191,0,376,25,23,WOOD)
            for x,h in ((-111,224),(35,335),(122,248)):block(p,x,-20,22,h-20,13,STEEL)
            brace(p,(-109,-206),(130,-246),20,STEEL)
            brace(p,(51,-325),(-95,-216),18,STEEL)
        if key=='typewriter_keys':
            for row in range(3):
                block(p,-174+row*9,-170+row*92,380,19,24,STEEL)
        if key=='mirror_maze':
            for j in range(5):
                block(p,-218+j*88,1-j%3*18,78,13,16,WOOD)
        if key=='long_camera':block(p,-61,-146,139,17,21,STEEL)
        if key=='music_box':
            for x in (-185,123):block(p,x,1,24,13,11,BRASS)
    elif key in ('solar_kitchen','glassblower','sugar_house','steam_laundry','rice_mortar'):
        for x in (-183,74):block(p,x,0,91,14,24,STONE)
        if key=='glassblower':block(p,25,-171,101,110,27,shade(WOOD,.69))
        if key=='steam_laundry':
            p.line([(-173,-174),(-200,-174),(-201,-256),(-138,-256)],STEEL,10)
            p.circ(-141,-256,18,BRASS);p.circ(-141,-256,12,BONE)
            p.line([(-141,-256),(-135,-263)],DARK,2.4)
        if key=='rice_mortar':brace(p,(48,-15),(45,-140),20,shade(WOOD,.72))
    elif key in ('bookbindery','mushroom_press','paper_marbling','porcelain_clinic','phonograph'):
        if key=='paper_marbling':
            for x in (-184,189):block(p,x,-106,8,164,9,WOOD)
        if key=='phonograph':
            for x in (-91,64):block(p,x,-157,15,43,9,STEEL)
        if key=='mushroom_press':
            block(p,-155,-91,275,9,23,shade(WOOD,.75))
        if key=='porcelain_clinic':p.ell(-12,-133,55,11,WOOD)
        if key=='bookbindery':block(p,-151,-109,291,14,18,shade(WOOD,.81))
    elif key in ('puppet_screen','cinema_queue','parcel_chute','night_tram'):
        if key=='night_tram':
            for y in (-22,-4):
                block(p,-253,y,505,6,7,STEEL)
            block(p,-150,-42,288,23,14,DARK)
        elif key=='parcel_chute':
            brace(p,(-158,-22),(10,-151),12,WOOD)
            brace(p,(13,-126),(171,-12),12,WOOD)
        else:
            w=396 if key=='cinema_queue' else 425
            gantry(p,-w/2,-1,w,336,WOOD)
