"""Grounded architecture for the field workshops; no signs with a team icon pasted on."""
import math
from .core import TAU, mix, shade
from .built_scenery import box
from .field_instruments import WOOD, STEEL, BRASS, LEAF, IVORY, INK, CLAY, GLASS, wheel, tool
from .hero_pack import TEAMS

# Place, ground profile, dominant landmark, secondary landmark, placement and scale.
# x/y are the ground contacts, not the top-left corners of screen-space decals.
SITES=(
 ("อู่ชุนอวนปากคลอง","lagoon","pier","tree_coconut",260,1330,365,520),
 ("ระเบียงดูดาวชายฝั่ง","observatory","cliff","rock",1520,290,465,170),
 ("ถ้ำสังข์ริมผา","cavern","boulder_moss","pond",290,1690,390,95),
 ("ท่ากว้านวัดน้ำ","canal","water_tower","bridge_wood",1500,240,480,215),
 ("โรงเก็บเรือกรรเชียง","boathouse","pier","shack",385,1580,260,400),
 ("โรงสูบลมเนินถ่าน","chimneys","woodpile","hut_field",310,1490,190,360),
 ("ห้องเททองแดง","furnace","rocks_small","woodpile",1540,275,118,180),
 ("ลานผึ่งเครื่องปั้น","terraces","shack","market_stall",290,1520,330,265),
 ("สะพานเครื่องจักร","truss","electric_pole","gas_station",1520,310,385,230),
 ("โรงโม่ริมน้ำ","mill","stream","tree_willow",320,1550,100,515),
 ("เรือนรวบรวมเมล็ด","greenhouse","bush_flower","flower_pot",345,1540,148,106),
 ("หอเก็บใบไม้","archive","tree_stump","fern",1460,290,138,160),
 ("เวทีปี่กลางไผ่","thicket","tree_bamboo","sala",270,1520,592,325),
 ("สะพานแขวนยอดไม้","canopy","tree_banyan","vines_hanging",1510,290,610,240),
 ("ทุ่งเพาะเมล็ดปีก","orchard","tree_frangipani","hut_field",310,1510,420,290),
 ("ระเบียงพิณริมน้ำ","arcade","pier","flower_lotus",1510,330,245,80),
 ("ลานฟังเสียงจากฟ้า","dish","rock","tent_camp",270,1500,175,215),
 ("หอแตรประกาศเวลา","belfry","shophouse","lamp_post_old",1520,265,430,245),
 ("ลานซ้อมกลอง","tiers","wall_brick","market_stall",260,1540,135,255),
 ("ช่องเขาระฆังลม","ravine","cliff","tree_dead",1560,310,430,300),
 ("ลานย้อมพรม","awnings","clothesline","hut_field",300,1510,196,280),
 ("ห้องวัดเงาแดด","sundial","rocks_small","ruins_wall",1470,285,88,215),
 ("ศาลาน้ำกลางโอเอซิส","spring","tree_sugar_palm","pond",260,1560,510,118),
 ("บ่อชักรอกคาราวาน","wellshaft","dirt_mound","tent_camp",1460,330,158,270),
 ("ท่าปล่อยเรือทราย","dunes","cactus_succulent","fence_wood_row",320,1580,140,110),
 ("กระท่อมซ่อมรองเท้าหิมะ","lodge","tree_pine","woodpile",1500,300,510,172),
 ("โถงกระจกแสงเหนือ","glasshall","rock","rocks_small",335,1530,135,84),
 ("สถานีเจาะชั้นน้ำแข็ง","icecut","cliff","tent_camp",1540,290,330,217),
 ("ชานชาลาเลื่อนสำรวจ","viaduct","water_tower","shack",310,1500,397,243),
 ("ทางผ่านธารน้ำแข็ง","seracs","mountain","boulder_moss",1530,320,480,175),
)

def _rig(c,p,team,x,y,s,t,part=False):
    c.save();c.translate(x,y);c.scale(s,s);tool(p,team,part,t);c.restore()

def structure(c,p,team,fixture,t):
    _,accent,i,j=TEAMS[team]
    post=(WOOD,STEEL,WOOD,BRASS,CLAY,STEEL)[i]; pale=mix(accent,IVORY,.67)
    span=(.47,.56,.67,.40,.62)[j]; h=(.79,.94,.70,.87,.80)[j]
    def support(x,y,height):
        foot=x+(.07 if j in (0,3) else -.03)
        if i==2:
            p.taper([(foot-.11,y),(foot+.025,y-height*.20),(x-.015,y-height*.59),(x,y-height)],.116,.061,post)
            p.taper([(foot+.15,y),(foot+.076,y-height*.06),(foot,y-height*.38)],.044,.08,post)
        elif i==4:
            p.poly([(foot-.105,y),(foot-.073,y-height*.34),(x-.04,y-height),(x+.046,y-height),(foot+.079,y-height*.34),(foot+.114,y)],post)
        elif i==5:
            p.poly([(foot-.080,y),(x-.052,y-height),(x+.056,y-height),(foot+.087,y)],post)
            p.poly([(x-.055,y-height*.69),(x+.044,y-height*.77),(x+.11,y-height*.40)],GLASS)
        else:
            p.poly([(foot-.048,y),(x-.035,y-height),(x+.043,y-height),(foot+.056,y)],post)
            if i==1:p.rect(foot-.09,y-.057,.18,.057,STEEL)
            if i==3:p.ell(x,y-height*.78,.072,.036,BRASS)
        if i in (0,2):p.line([(foot-.04,y-.12),(foot+.05,y-.14)],IVORY,.019)
    def roof(y):
        if i==0:
            p.curve([(-span-.08,y),(-.28,y-.24),(.22,y-.10),(span+.09,y-.19),(.24,y+.025),(-.34,y+.09)],pale)
        elif i==1:
            for n in range(3):
                x=-span+n*span*2/3;p.poly([(x,y),(x+.28,y-.19),(x+.28,y-.025),(x+.34,y)],STEEL)
        elif i==2:
            for n in range(7):
                x=-span+n*span/3;p.curve([(0,y-.20),(x+.10,y-.09),(x+.12,y+.065),(x-.06,y+.02)],mix(LEAF,accent,n*.07))
        elif i==3:
            for n in range(6):
                x=-span+n*span/3;p.ell(x+span/6,y,span/6,.14+.05*math.sin(n),BRASS)
        elif i==4:
            p.poly([(-span-.10,y+.05),(-.15,y-.24),(.04,y-.17),(span+.09,y+.04),(.24,y-.015),(-.25,y+.12)],pale)
        else:
            p.poly([(-span-.09,y+.04),(-.09,y-.23),(.10,y-.23),(span+.06,y+.02),(.26,y-.03),(.14,y+.09),(-.16,y-.06)],GLASS)
    if fixture=="gateway":
        if j==1:
            pts=[(span*math.cos(a*math.pi/28),-.05-h*math.sin(a*math.pi/28)) for a in range(29)]
            p.line(pts,post,.104);p.line([(x*.92,y*.93) for x,y in pts],pale,.025)
            for d in (-1,1):support(d*span,0,.28)
            if i==0:p.line([(-span,-.34),(0,-.96),(span,-.34)],WOOD,.018)
        else:
            for x in (-span,span):support(x,0,h)
            roof(-h)
            if j==3:
                wheel(p,-span,-h,.10,t*.23)
                p.line([(-span,-h),(.24,-h-.04),(.24,-h+.30)],INK,.016)
            elif j==2:
                for n in range(5):p.line([(-.32+n*.16,-h),(-.32+n*.16,-h+.12+.11*math.sin(n))],BRASS,.032)
    elif fixture=="counter":
        if i==0:
            p.curve([(-.70,-.45),(-.49,-.08),(.20,-.03),(.58,-.18),(.71,-.47),(.14,-.38)],WOOD)
            p.line([(-.60,-.33),(-.31,-.17),(.33,-.18),(.58,-.33)],pale,.024,smooth_=True)
        elif i in (1,4):
            for n in range(3):box(p,-span+n*.31,0,0,.29,.12,.32+(n%2)*.08,post)
        else:
            for x in (-span+.1,span-.1):support(x,0,.43)
        box(p,-span-.04,0,.40,span*2+.06,.16,.045,pale)
        _rig(c,p,team,-.14,-.46,.42,t);_rig(c,p,team,.30,-.46,.33,t,True)
    elif fixture=="showcase":
        if j==3:
            for d in (-1,1):p.line([(d*.43,0),(d*.27,-.78),(0,-.87)],post,.053)
            p.line([(0,-.87),(0,-.66)],INK,.019)
            p.ell(0,-.43,.30,.31,None,BRASS)
        else:
            box(p,-span*.7,0,0,span*1.25,.18,.18,post)
            if i in (0,2,4):p.curve([(-span*.68,-.19),(-span*.59,-.60),(0,-.91),(span*.60,-.60),(span*.68,-.19)],GLASS,a=.34)
            else:p.poly([(-span*.72,-.19),(-span*.60,-.80),(.05,-.97),(span*.68,-.78),(span*.65,-.18)],GLASS,a=.43)
        _rig(c,p,team,0,-.20,.62,t)
    elif fixture=="noticeboard":
        if i==2:
            support(-.10,0,.95)
            for n in range(3+j%3):
                d=1 if n%2 else -1; y=-.34-n*.115
                p.line([(-.10,y+.05),(d*.27,y-.07)],WOOD,.035)
                p.curve([(d*.16,y-.06),(d*(span+.05),y-.20),(d*(span-.03),y-.04),(d*.25,y+.02)],pale)
        elif i in (0,4):
            for x in (-span,span):support(x,0,.82)
            p.line([(-span,-.80),(0,-.68),(span,-.80)],INK,.024,smooth_=True)
            for n in range(3+j%2):
                x=-span*.81+n*span*.44
                p.poly([(x,-.73),(x+.17,-.70),(x+.14,-.42+.04*(n%2)),(x-.02,-.46)],IVORY if n%2 else pale)
        else:
            support(0,0,.82);p.poly([(-span,-.79),(.28,-.85),(span,-.63),(.33,-.43),(-span,-.40)],post)
            for n in range(j+3):
                x=-.30+n*.087;p.line([(x,-.51),(x+.04,-.61),(x+.07,-.57)],IVORY,.025)
    elif fixture=="flagpole":
        support(-.16,0,1.0); y=-.92
        if i in (1,3):
            p.line([(-.16,y),(.48,y)],STEEL,.03)
            for n in range(j+2):
                x=-.10+n*.095;p.line([(x,y),(x,y+.13+n*.035)],INK,.013)
                p.ell(x,y+.16+n*.035,.046,.069,BRASS)
        else:
            if j in (1,3):
                p.line([(-.16,y),(.43,y)],post,.026)
                for n in range(2+j):
                    x=-.09+n*.095;p.poly([(x,y),(x+.08,y),(x+.035,y+.15+.09*math.sin(n+1))],pale)
            elif j==4:
                for n in range(3):
                    a=t*.65+n*TAU/3;p.poly([(-.16,y),(-.16+.22*math.cos(a),y+.22*math.sin(a)),(-.16+.16*math.cos(a+.62),y+.16*math.sin(a+.62))],pale)
            else:
                pts=[(-.14,y),(.19,y+.055),(span,y+.02+.045*math.sin(t)),(.28,y+.21),(.29,y+.29+j*.055),(-.14,y+.22)]
                p.poly(pts,pale)
        box(p,-.26,0,0,.19,.09,.07,post)
    elif fixture=="supply_rack":
        if j in (0,2):
            for d in (-1,1):p.line([(d*.49,0),(d*.17,-.94)],post,.048)
            for n in range(3):box(p,-.40+n*.06,0,.12+n*.26,.80-n*.12,.10,.037,post)
        else:
            for x in (-span,span):support(x,0,h)
            for n in range(3):box(p,-span,0,.105+n*.28,span*2,.13,.033,post)
        for n in range(3):_rig(c,p,team,(-.17,.12,-.05)[n],-.15-n*.28,.29,t,n%2)
    elif fixture=="kiosk":
        if i in (0,3):
            p.line([(-.36,0),(-.15,-.49),(.13,-.62)],post,.065)
            p.line([(.29,0),(-.15,-.49)],post,.065)
            for a in range(j+2):p.line([(-.2+a*.08,-.42),(-.18+a*.08,-.27)],BRASS,.02)
            _rig(c,p,team,.04,-.49,.62,t)
        elif i==1:
            p.rect(-.44,-.45,.62,.44,CLAY,r=.06);p.rect(-.40,-.73,.14,.31,STEEL)
            p.ell(-.33,-.74,.095,.028,STEEL);p.ell(-.13,-.23,.14,.12,INK)
            p.line([(-.22,-.16),(-.15,-.29),(-.09,-.19),(-.05,-.27)],BRASS,.021)
            _rig(c,p,team,.15,-.45,.67,t)
        elif i==2:
            p.taper([(-.19,-.02),(-.10,-.18),(-.16,-.51),(.04,-.73)],.28,.09,WOOD)
            p.taper([(-.13,-.18),(.25,-.01)],.12,.025,WOOD)
            p.curve([(-.08,-.57),(.14,-.83),(.44,-.82),(.32,-.64)],LEAF)
            p.line([(-.41,-.43),(-.07,-.50),(.17,-.49)],WOOD,.047)
            _rig(c,p,team,-.26,-.46,.51,t,True)
        elif i==4:
            for d in (-1,1):p.line([(d*.43,-.02),(-d*.26,-.58)],WOOD,.048)
            p.poly([(-.43,-.58),(.30,-.69),(.47,-.51),(-.24,-.41)],IVORY)
            p.line([(-.42,-.57),(-.46,-.84),(-.29,-.94)],WOOD,.034)
            _rig(c,p,team,.08,-.56,.54,t)
        else:
            box(p,-.42,0,.10,.65,.16,.46,STEEL)
            p.line([(-.52,-.13),(-.42,-.04),(.43,-.04),(.51,-.14)],GLASS,.040)
            for x in (-.24,.19):p.line([(x,-.05),(x,-.17)],STEEL,.045)
            p.rect(-.35,-.49,.46,.25,GLASS)
            _rig(c,p,team,.04,-.57,.59,t,True)
    elif fixture=="cart":
        if i in (4,5):
            for x in (-.43,.27):support(x,-.084,.20)
            p.line([(-.64,-.20),(-.57,-.061),(-.37,-.04),(.56,-.04)],STEEL,.043,smooth_=True)
        elif j==3:
            wheel(p,-.35,-.18,.18,t*.2);p.line([(.42,0),(.38,-.29)],post,.05)
        else:
            for x in (-.37,.31):wheel(p,x,-.13,.122,t*.25)
        box(p,-.53,0,.22,.89,.16,.07,post)
        p.line([(.29,-.29),(.49,-.55),(.64,-.55)],post,.045)
        _rig(c,p,team,-.05,-.31,.60,t)
    elif fixture=="hanging_sign":
        support(-.40,0,.96)
        p.line([(-.40,-.66),(-.10,-.94),(.42,-.94)],post,.045)
        p.line([(-.4,-.94),(.42,-.94)],post,.045)
        # A tradesman's sign is a suspended tool silhouette. Attach its cables to
        # a crossbar and sling rather than suspending the tool by empty air.
        for x in (-.21,.34):p.line([(x,-.94),(x,-.29)],INK,.014)
        p.line([(-.23,-.28),(.36,-.28)],post,.037)
        _rig(c,p,team,.07,-.27,.73,t)
    elif fixture=="workbench":
        for x in (-span+.07,span-.08):support(x,0,.42)
        p.line([(-span+.07,-.04),(span-.08,-.40)],post,.037)
        box(p,-span,0,.42,span*2,.18,.05,WOOD if i!=5 else STEEL)
        _rig(c,p,team,-.06,-.49,.56,t)
        if j in (0,2,4):support(-span,-.47,.46);p.line([(-span,-.92),(-.19,-.91)],post,.028)
    else:
        raise KeyError(fixture)

INDOORS={"cavern","boathouse","furnace","archive","greenhouse","lodge","glasshall","icecut"}

def backdrop(p,profile,col,horizon):
    """Paint the dominant architecture/terrain behind the actor plane, in world pixels."""
    y=horizon
    dark=shade(col,.59);mid=mix(col,WOOD,.40);lit=mix(col,IVORY,.67)
    if profile in ("canal","lagoon","spring","mill"):
        shore={"canal":0,"lagoon":1,"spring":2,"mill":3}[profile]
        p.poly([(-340,y-65),(620,y-86),(1120,y-54),(2740,y-85),(2740,y+77),
                (1570,y+65),(650,y+21),(-340,y+65)],mix(GLASS,col,.38),False)
        for n in range(32):
            x=-300+n*96;y0=y+27*math.sin(n*1.72)
            p.line([(x,y0),(x+40+n%4*12,y0-3)],lit,2.4)
        if shore==0:
            for x in (-350,1330):
                p.poly([(x,y-140),(x+610,y-69),(x+610,y+22),(x,y-61)],STEEL)
                for n in range(9):p.line([(x+n*70,y-137+n*8),(x+n*70,y-70+n*8)],INK,3)
        elif shore==1:
            for x in (74,360,1440):
                p.line([(x,y+16),(x+4,y-184),(x+125,y-103)],WOOD,8)
                pts=[(x+4,y-180),(x+124,y-103),(x+23,y-45)]
                p.poly(pts,lit)
                for n in range(1,6):p.line([(x+5+n*17,y-179+n*11),(x+14+n*11,y-90+n*2)],mid,2)
        elif shore==2:
            for x in (1345,1450,1550):p.ell(x,y+47-(x%19),75,19,LEAF)
        else:
            wheel_world(p,475,y-121,207)
    elif profile in ("observatory","sundial","dish"):
        x={"observatory":610,"sundial":710,"dish":1260}[profile]
        p.ell(x,y-27,259,45,mid)
        if profile=="sundial":
            p.poly([(x-186,y-22),(x+36,y-250),(x+35,y-30)],lit)
            for n in range(11):
                a=n*math.pi/10;p.line([(x+187*math.cos(a),y-23+29*math.sin(a)),(x+227*math.cos(a),y-23+38*math.sin(a))],INK,3)
        elif profile=="observatory":
            for r in (170,197):p.ell(x,y-204,r,r,None,BRASS)
            p.ell(x,y-204,80,197,None,STEEL);p.line([(x-160,y-62),(x+156,y-354)],STEEL,17)
        else:
            p.poly([(x-115,y-26),(x-22,y-245),(x+58,y-245),(x+137,y-26)],STEEL)
            p.curve([(x-299,y-395),(x-209,y-217),(x-15,y-186),(x+218,y-292)],GLASS)
            p.line([(x-38,y-213),(x+5,y-437)],STEEL,13);p.circ(x+5,y-439,23,BRASS)
    elif profile in ("cavern","ravine","icecut","seracs","dunes"):
        for n in range(-2,15):
            x=n*223;peak=y-104-89*math.sin(n*2.7)
            if profile=="dunes":
                p.curve([(x-222,y+29),(x-84,y-50),(x+82,peak),(x+218,y-35),(x+313,y+28)],mix(CLAY,IVORY,.52+.11*math.sin(n)),False)
            elif profile=="cavern":
                p.poly([(x-38,-200),(x+224,-200),(x+212,40),(x+83,128+91*math.cos(n*2)),(x+64,75)],dark)
            else:
                depth=134 if profile=="seracs" else 45
                p.poly([(x-75,y+16),(x-48,peak),(x+49,peak-depth),(x+117,peak+34),(x+177,y+16)],mid if profile=="ravine" else GLASS)
                p.poly([(x+49,peak-depth),(x+117,peak+34),(x+177,y+16),(x+58,y+14)],dark if profile=="ravine" else lit)
        if profile=="icecut":
            for n in range(4):p.line([(-310,y+21+n*19),(590,y+12+n*18),(1560,y+23+n*18),(2720,y+5+n*18)],lit,4)
        if profile=="cavern":
            p.poly([(-350,-180),(545,-180),(381,83),(193,245),(123,418),(166,y-23),(-350,y+80)],dark)
            p.poly([(1120,-180),(2750,-180),(2750,y+70),(1660,y+69),(1747,y-149),(1605,191),(1450,94)],mid)
            p.line([(1732,212),(1810,292),(1780,335),(1877,414)],dark,6)
    elif profile in ("boathouse","truss","greenhouse","glasshall","lodge","viaduct"):
        spacing={"boathouse":680,"truss":320,"greenhouse":430,"glasshall":570,"lodge":790,"viaduct":385}[profile]
        for x in range(-450,2850,spacing):
            if profile=="viaduct":
                p.rect(x,y-258,spacing+1,36,STEEL);p.poly([(x,y-230),(x+61,y-230),(x+43,y+8),(x+4,y+8)],mid)
                p.line([(x+32,y-76),(x+spacing-24,y-223)],STEEL,12)
            elif profile=="truss":
                p.line([(x,y-146),(x+spacing/2,y-355),(x+spacing,y-146),(x,y-146)],STEEL,14)
                p.line([(x+spacing/2,y-355),(x+1.5*spacing,y-355)],STEEL,13)
            elif profile in ("greenhouse","glasshall"):
                p.poly([(x,y-35),(x,y-335),(x+spacing*.45,y-465),(x+spacing,y-335),(x+spacing,y-35)],GLASS,a=.45)
                p.line([(x,y-335),(x+spacing,y-35)],lit,4)
                p.line([(x+spacing*.45,y-465),(x+spacing*.45,y-35)],STEEL,6)
            else:
                p.line([(x,y),(x,y-365),(x+spacing*.53,y-525),(x+spacing,y-365),(x+spacing,y)],WOOD,26)
                p.line([(x,y-362),(x+spacing,y-362)],mid,19)
                if profile=="boathouse":
                    p.curve([(x+90,y-264),(x+193,y-185),(x+spacing-206,y-177),(x+spacing-86,y-261)],WOOD)
                    for dx in (174,spacing-170):p.line([(x+dx,y-360),(x+dx,y-221)],INK,4)
    elif profile in ("chimneys","furnace","belfry","wellshaft"):
        if profile=="chimneys":
            for n,x in enumerate((25,210,670,1870,2200)):
                ht=(322,464,240,359,206)[n];p.poly([(x-51,y),(x-22,y-ht),(x+24,y-ht),(x+53,y)],CLAY)
                for dy in range(32,ht-10,63):p.line([(x-31,y-dy),(x+31,y-dy)],mid,6)
        elif profile=="furnace":
            p.curve([(170,y),(185,y-322),(310,y-461),(630,y-461),(776,y-318),(799,y)],CLAY)
            p.curve([(294,y),(306,y-212),(460,y-293),(653,y-216),(667,y)],INK)
            for n in range(7):
                x=307+n*49;p.poly([(x,y-8),(x+13,y-71-n%3*32),(x+47,y-8)],BRASS)
        elif profile=="belfry":
            for x in (580,858):p.line([(x,y),(x,y-428)],WOOD,28)
            p.poly([(506,y-422),(716,y-568),(944,y-422)],CLAY)
            p.line([(594,y-388),(847,y-388)],WOOD,20)
            for n in range(3):
                x=632+n*86;p.line([(x,y-388),(x,y-310+n*20)],INK,4)
                p.curve([(x-30,y-257+n*20),(x-17,y-310+n*20),(x+18,y-310+n*20),(x+34,y-257+n*20)],BRASS)
        else:
            for x in (430,820):p.line([(x,y),(623,y-415)],WOOD,26)
            wheel_world(p,623,y-365,48);p.line([(649,y-327),(649,y-50)],WOOD,6)
            p.ell(625,y-22,164,45,CLAY);p.ell(625,y-32,116,25,INK)
    elif profile in ("terraces","tiers","arcade","archive"):
        if profile=="arcade":
            for x in range(-420,2720,425):
                pts=[(x+196+190*math.cos(a*math.pi/24),y-185-210*math.sin(a*math.pi/24)) for a in range(25)]
                p.line([(x+386,y)]+pts+[(x+6,y)],mid,29)
        elif profile=="archive":
            for x in (-50,330,1450,1820):
                for n in range(4):
                    yy=y-65-n*93
                    for k in range(7):
                        ht=43+(k*19+n*11)%34;p.rect(x+k*36,yy-ht,29,ht,(mid,CLAY,LEAF,BRASS)[(k+n)%4])
                    p.rect(x-17,yy,284,14,WOOD)
        else:
            for n in range(5):
                x=-320+n*172 if profile=="terraces" else 1160+n*80
                p.poly([(x,y-47*n),(x+1220,y-47*n),(x+1150,y-47*n+42),(x-110,y-47*n+42)],mid if n%2 else lit)
            if profile=="terraces":
                for n in range(8):p.ell(499+n*86,y-208,20+n%3*6,27,CLAY)
    elif profile in ("thicket","canopy","orchard"):
        for n in range(-2,14):
            x=n*236; ht=(206+68*math.cos(n*2.8))
            if profile=="thicket":
                for k in range(4):
                    p.line([(x,y+9),(x+k*17-35,y-ht-k*17)],LEAF,8)
            elif profile=="orchard":
                p.line([(x,y+15),(x+8,y-ht*.67)],WOOD,14);p.ell(x+7,y-ht,79,63,LEAF)
                for k in range(4):p.circ(x-48+k*29,y-ht+24*math.sin(k+n),9,BRASS)
            else:
                p.line([(x,y-149),(x,y-301)],WOOD,12)
                p.line([(x,y-225),(x+104,y-169),(x+236,y-225)],WOOD,7,smooth_=True)
                for k in range(6):p.line([(x+k*39,y-219+46*math.sin(k*math.pi/6)),(x+k*39,y-275+46*math.sin(k*math.pi/6))],WOOD,4)
                p.line([(x,y-276),(x+104,y-220),(x+236,y-276)],WOOD,4,smooth_=True)
    elif profile=="awnings":
        for n,x in enumerate((-160,265,1310,1750,2150)):
            p.line([(x,y),(x+10,y-290)],WOOD,13);p.line([(x+10,y-289),(x+380,y-231)],WOOD,6)
            for k in range(4):
                xx=x+22+k*77;yy=y-284+k*12
                p.poly([(xx,yy),(xx+64,yy+9),(xx+76,yy+138+(k%2)*34),(xx+7,yy+124)],(CLAY,IVORY,GLASS,LEAF)[(k+n)%4])
    else:
        raise KeyError(profile)

def wheel_world(p,x,y,r):
    p.circ(x,y,r,None,WOOD)
    for n in range(12):
        a=n*TAU/12;p.line([(x,y),(x+r*math.cos(a),y+r*math.sin(a))],WOOD,max(4,r*.043))
    p.circ(x,y,r*.09,BRASS)
