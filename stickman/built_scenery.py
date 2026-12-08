"""Small architectural studies. x runs along a facade, d into the set and z up."""
import math
import random

from .core import mix, shade


def pt(x, d, z):
    return x + .49*d, -z - .24*d


INK = (47, 44, 40)
CREAM = (224, 208, 174)
WOOD = (135, 89, 55)
TEAL = (54, 103, 102)
GLASS = (83, 131, 142)
IRON = (79, 91, 91)
RED = (164, 66, 46)
GOLD = (214, 164, 68)


def plane(p, corners, color, edge=False):
    p.poly([pt(*v) for v in corners], color, edge)


def beam(p, a, b, color, width):
    p.line([pt(*a), pt(*b)], color, width)


def box(p, x, d, z, w, depth, h, color):
    r, back, top = x+w, d+depth, z+h
    plane(p, [(r,d,z),(r,back,z),(r,back,top),(r,d,top)], shade(color,.65))
    plane(p, [(x,d,top),(r,d,top),(r,back,top),(x,back,top)], mix(color,CREAM,.38))
    plane(p, [(x,d,z),(r,d,z),(r,d,top),(x,d,top)], color)


def window(p,x,z,w,h,lit=False):
    p.rect(x,-z-h,w,h,INK,False)
    p.rect(x+.008,-z-h+.009,w-.016,h-.018,(241,189,105) if lit else GLASS,False)
    p.poly([(x+.012,-z-.014),(x+w*.62,-z-h+.012),(x+w*.82,-z-h+.012),
            (x+w*.23,-z-.014)],(243,221,171) if lit else (154,188,190),False,a=.55)
    p.rect(x+w*.51,-z-h,.009,h,shade(CREAM,.78),False)
    box(p,x-.012,-.014,z-.012,w+.024,.044,.015,CREAM)


def roof(p,x,w,d,depth,z,rise,color,tile=True):
    """Hipped eaves, tile courses and ridge caps in the same projection as the walls."""
    a,b=x,x+w; l,r=a+w*.13,b-w*.13; mid=d+depth*.54
    box(p,a,d,z-.03,w,depth,.03,shade(color,.49))
    plane(p,[(b,d,z),(b,d+depth,z),(r,mid,z+rise)],shade(color,.72))
    plane(p,[(a,d,z),(b,d,z),(r,mid,z+rise),(l,mid,z+rise)],color)
    rows=6 if tile else 3
    for j in range(rows):
        t=j/rows
        left=a+(l-a)*t; right=b+(r-b)*t; dep=d+(mid-d)*t; high=z+rise*t
        beam(p,(left,dep,high),(right,dep,high),shade(color,.76),.006)
        for i in range(1, max(3,int(w*16))):
            u=(i-(j%2)*.45)/max(3,int(w*16)); v=t+.9/rows
            beam(p,(left+(right-left)*u,dep,high),
                 (a+(l-a)*v+(w+(r-l-w)*v)*u,d+(mid-d)*v,z+rise*v),
                 mix(color,CREAM,.23),.004)
    beam(p,(l,mid,z+rise),(r,mid,z+rise),mix(color,CREAM,.4),.015)


def steps(p,x,w,z,n=3):
    for j in range(n):
        box(p,x+j*.008,-.12+j*.035,j*z/n,w-j*.016,.14-j*.035,z/n,shade(CREAM,.78+j*.06))


def house_concrete(c,p,t,k,lit_=False,**kw):
    box(p,-.59,0,0,1.03,.38,.105,(151,137,111))
    box(p,-.57,0,.105,.99,.36,.42,(228,201,151))
    window(p,-.52,.26,.23,.19,lit_); window(p,.14,.25,.22,.20,lit_)
    box(p,-.20,-.01,.10,.19,.04,.345,(106,65,45))
    p.rect(-.176,-.414,.14,.13,(104,139,135),False)
    roof(p,-.66,1.17,-.055,.47,.54,.255,RED)
    for x in (-.24,.05):
        box(p,x,-.14,.08,.032,.032,.39,CREAM)
    steps(p,-.29,.42,.105)
    roof(p,-.32,.46,-.18,.22,.47,.086,TEAL)


def shophouse(c,p,t,k,lit_=False,**kw):
    for i,color in reversed(list(enumerate([(217,176,127),(170,191,168),(208,152,121)]))):
        x=-.60+i*.36
        box(p,x,0,0,.36,.23,.84,color)
        for j in range(2):
            xx=x+.035+j*.158
            window(p,xx,.52,.127,.21,lit_ and (i+j)%2==0)
            p.ell(xx+.064,-.738,.063,.048,shade(color,.66),False)
            p.line([(xx,-.737),(xx+.126,-.737)],CREAM,.012)
        box(p,x+.018,-.023,.465,.325,.095,.043,CREAM)
        p.rect(x+.036,-.345,.284,.333,shade(TEAL,.78),False)
        for j in range(13):
            p.line([(x+.04,-.025-j*.023),(x+.316,-.025-j*.023)],IRON,.007)
        roof(p,x-.005,.37,-.09,.17,.363,.069,(RED,TEAL,(175,129,63))[i],False)
        box(p,x-.006,0,.84,.372,.23,.036,CREAM)
        box(p,x+.043,.015,.876,.274,.06,.042+i%2*.038,color)


def temple_hall(c,p,t,k,**kw):
    for j in range(3):
        box(p,-.61+j*.025,-.012,j*.035,1.03-j*.05,.33,.035,(206,190,154))
    box(p,-.52,.02,.105,.88,.27,.336,(157,68,46))
    for x in (-.47,-.23,.01,.25):
        window(p,x,.17,.13,.196,True)
        box(p,x-.027,-.03,.105,.034,.055,.343,CREAM)
        box(p,x-.038,-.033,.392,.056,.061,.052,GOLD)
    for j,(x,w,h,r) in enumerate([(-.65,1.15,.465,.19),(-.53,.96,.59,.174),(-.39,.73,.726,.144)]):
        roof(p,x,w,-.035,.38,h,r,(RED,TEAL,RED)[j])
        for end,s in [(x,-1),(x+w,1)]:
            xx,yy=pt(end,-.035,h)
            p.taper([(xx-s*.095,yy-.02),(xx,yy),(xx+s*.036,yy-.031),(xx+s*.06,yy-.093)],.026,.002,GOLD)
    # The projecting entrance gable reads separately from the long tiled nave.
    x=-.18
    p.poly([(x-.215,-.435),(x,-.762),(x+.215,-.435)],GOLD,False)
    p.poly([(x-.17,-.451),(x,-.705),(x+.17,-.451)],(110,48,46),False)
    for j in range(5):
        y=-.465-j*.041
        for s in (-1,1):
            p.taper([(x,y),(x+s*(.115-j*.021),y-.027),(x+s*(.12-j*.021),y-.055)],.012,.002,GOLD)
    for s in (-1,1):
        for j in range(8):
            u=(j+.5)/8
            xx=x+s*.212*(1-u); yy=-.438-.315*u
            p.taper([(xx,yy),(xx+s*.016,yy-.011),(xx+s*.017,yy-.027)],.008,.001,GOLD)
    p.curve([(x,-.482),(x-.031,-.527),(x-.012,-.567),(x,-.61),(x+.013,-.563),(x+.029,-.526)],GOLD,False)
    p.taper([(x,-.72),(x-.015,-.8),(x+.02,-.856)],.024,.002,GOLD)
    steps(p,x-.15,.3,.105)


def turned(p,profile,color,gold=False):
    """Turn a section about its axis; adjacent gores share their exact boundary."""
    stops=32
    for i in range(stops):
        a,b=(math.pi*j/stops for j in (i,i+1))
        u=(i+.5)/stops
        shine=math.exp(-((u-.32)/(.09 if gold else .22))**2)
        tone=mix(shade(color,.65+.32*math.sin(math.pi*u)),(255,237,177),shine*(.79 if gold else .28))
        def point(v,ring):
            z,r=ring
            return (-r*math.cos(v),-z+.085*r*math.sin(v))
        p.poly([point(a,q) for q in profile]+[point(b,q) for q in reversed(profile)],tone,False)


def stupa(p,col,gold):
    for j in range(3):
        w=.66-j*.084
        box(p,-w*.55,0,j*.04,w,.17-j*.03,.04,shade(col,.87+j*.05))
    if gold:
        profile=[(.12,.27),(.15,.285),(.18,.245),(.20,.25),(.22,.22),(.24,.235),(.27,.217),
                 (.30,.195),(.35,.16),(.41,.129),(.48,.11),(.54,.079),(.56,.065)]
    else:
        profile=[(.12,.275),(.15,.282),(.17,.25),(.19,.258),(.21,.205),(.24,.183),
                 (.27,.206),(.31,.202),(.36,.181),(.41,.15),(.45,.11),(.48,.052)]
    turned(p,profile,col,gold)
    z=profile[-1][0]
    box(p,-.067,0,z,.127,.046,.045,col)
    for i in range(11):
        u=i/11; h=z+.045+i*.032; r=.081*(1-u)**.84
        turned(p,[(h,r*.76),(h+.006,r),(h+.015,r),(h+.03,r*.64)],col,gold)
    tip=z+.4
    p.taper([(0,-tip),(0,-tip-.09)],.015,.001,GOLD)


def chedi(c,p,t,k,col=(224,216,192),**kw):
    stupa(p,col,False)


def pagoda_gold(c,p,t,k,**kw):
    stupa(p,(201,142,41),True)
    for s in (-1,1):
        for j in range(3):
            x=s*(.24-j*.012); z=.125+j*.023
            p.ell(x,-z,.018-j*.004,.01,GOLD,False)
        p.taper([(s*.217,-.175),(s*.217,-.227)],.011,.001,GOLD)


def posts(p,positions,z,h,thick,color):
    for x,d in sorted(positions,key=lambda pair:-pair[1]):
        box(p,x,d,z,thick,thick,h,color)


def sala(c,p,t,k,**kw):
    box(p,-.57,0,.035,.97,.33,.095,(153,113,76))
    posts(p,[(x,d) for x in (-.52,-.05,.34) for d in (0,.26)],.13,.44,.035,WOOD)
    for x in (-.5,-.03,.36):
        for s in (-1,1):
            beam(p,(x,0,.44),(x+s*.09,0,.555),WOOD,.022)
    for x in (-.49,.005):
        box(p,x,0,.303,.31,.04,.019,WOOD)
        for j in range(6):
            box(p,x+j*.054,0,.13,.013,.015,.171,WOOD)
    steps(p,-.20,.24,.13)
    roof(p,-.64,1.13,-.045,.40,.58,.263,(146,60,43))
    for x,s in [(-.64+1.13*.13,-1),(-.64+1.13*.87,1)]:
        xx,yy=pt(x,-.045+.40*.54,.58+.263)
        p.taper([(xx,yy),(xx+s*.014,yy-.023),(xx+s*.022,yy-.049)],.016,.001,GOLD)


def school_building(c,p,t,k,**kw):
    box(p,-.83,0,.026,1.44,.35,.56,(224,196,143))
    for z in (.10,.36):
        for i in range(8):
            window(p,-.775+i*.17,z,.113,.126)
        box(p,-.84,-.036,z-.07,1.48,.15,.036,CREAM)
        for i in range(9):
            box(p,-.815+i*.173,-.034,z-.036,.019,.025,.22,(181,148,106))
        beam(p,(-.81,-.035,z+.044),(.595,-.035,z+.044),TEAL,.012)
    roof(p,-.89,1.57,-.056,.43,.606,.177,RED)
    steps(p,-.285,.4,.09)
    roof(p,-.31,.45,-.13,.22,.30,.107,TEAL)
    beam(p,(.54,-.1,.018),(.54,-.1,.86),IRON,.009)
    for i,col in enumerate([RED,CREAM,(56,69,108),CREAM,RED]):
        p.rect(.54,-.856+i*.012,.09,.012,col,False)


def hospital_building(c,p,t,k,**kw):
    box(p,-.64,.12,0,.97,.27,.86,(209,217,208))
    for j in range(4):
        z=.12+j*.177
        for i in range(5):
            x=-.552+i*.18
            window(p,x,z,.146,.108)
        box(p,-.6,.038,z-.032,1.01,.12,.023,(144,171,168))
    box(p,.245,0,0,.275,.25,.96,(227,225,206))
    for j in range(5):
        window(p,.30,.1+j*.145,.13,.091)
    p.rect(.365,-.919,.035,.103,RED,False);p.rect(.331,-.885,.102,.035,RED,False)
    box(p,-.49,-.07,0,.47,.19,.233,(204,204,188))
    window(p,-.44,.018,.35,.185)
    posts(p,[(-.54,-.16),(.015,-.16)],0,.252,.032,IRON)
    box(p,-.59,-.18,.252,.69,.25,.047,TEAL)


def condo_tower(c,p,t,k,seed=0,lit_=True,**kw):
    r=random.Random(seed+43)
    box(p,-.226,.05,0,.29,.23,.95,(110,133,145))
    box(p,-.125,.09,.95,.167,.17,.046,IRON)
    box(p,.087,0,0,.082,.14,.923,(184,171,150))
    for j in range(13):
        z=.038+j*.068
        for i in range(3):
            window(p,-.19+i*.081,z,.064,.043,lit_ and r.random()<.29)
        box(p,-.239,-.03,z-.014,.323,.128,.012,(193,193,175))
        for i in range(2):
            d=.095+i*.083
            plane(p,[(.064,d,z),(.064,d+.055,z),(.064,d+.055,z+.046),(.064,d,z+.046)],shade(GLASS,.67))


def thatch(p,x,w,z,rise):
    roof(p,x,w,-.04,.32,z,rise,(161,128,75),False)
    r=random.Random(28)
    for i in range(90):
        u=(i+.5)/90; xx=x+w*u
        beam(p,(x+w*(.13+.74*u),.13,z+rise-.007),(xx,-.04,z-r.uniform(.006,.042)),
             shade((176,139,84),r.uniform(.65,1.22)),r.uniform(.004,.009))


def shack(c,p,t,k,seed=0,**kw):
    r=random.Random(seed+25)
    posts(p,[(-.49,0),(.29,0),(.3,.25)],0,.16,.037,WOOD)
    box(p,-.5,0,.085,.84,.28,.398,shade(WOOD,.69))
    for i in range(16):
        x=-.494+i*.052
        box(p,x,-.008,.09+r.uniform(0,.012),.049,.014,.38,shade(WOOD,r.uniform(.84,1.21)))
    p.rect(-.19,-.399,.179,.307,(53,43,33),False)
    window(p,.073,.23,.177,.125)
    for j in range(3):
        beam(p,(.076,0,.25+j*.031),(.248,0,.25+j*.031),WOOD,.012)
    thatch(p,-.57,1.00,.506,.26)
    steps(p,-.221,.25,.09,2)


def hut_field(c,p,t,k,**kw):
    posts(p,[(x,d) for x in (-.399,.255) for d in (0,.22)],0,.635,.033,WOOD)
    for x,s in [(-.388,1),(.274,-1)]:
        beam(p,(x,0,.09),(x+s*.20,0,.34),WOOD,.021)
    box(p,-.46,-.035,.33,.825,.31,.047,WOOD)
    for j in range(13):
        beam(p,(-.438+j*.063,-.035,.38),(-.438+j*.063,.266,.38),CREAM,.005)
    for z in (.48,.55):
        beam(p,(-.38,.22,z),(.29,.22,z),WOOD,.019)
    for x in (-.33,-.21):
        beam(p,(x,-.16,.015),(x+.07,0,.37),WOOD,.016)
    for j in range(4):
        beam(p,(-.326+j*.016,-.15+j*.035,.05+j*.08),(-.211+j*.016,-.15+j*.035,.05+j*.08),WOOD,.012)
    thatch(p,-.49,.86,.66,.236)


def hunting_stand(c,p,t,k,seed=0,**kw):
    r=random.Random(seed+65)
    for x,y,s in [(-.20,-.964,-1),(-.19,-.921,1),(.012,-.965,1)]:
        xx=x+s*.113;yy=y-.041
        p.taper([(x,y+.041),(x+s*.044,y+.009),(xx,yy)],.029,.005,WOOD)
        for j in range(6):
            u=j/6; a=xx-s*u*.101; b=yy+u*.036
            side=(-1)**j
            p.curve([(a,b),(a+s*.014,b+side*.017),(a+s*.043,b+side*.023),
                     (a+s*.023,b+side*.006)],shade((94,113,65),r.uniform(.77,1.19)),False)
    p.poly([(-.27,0),(-.19,-.14),(-.15,-.58),(-.22,-.94),(-.265,-1),(-.18,-.972),
            (-.09,-.803),(-.014,-.98),(.04,-1),(-.047,-.696),(-.086,-.183),(-.034,0)],shade(WOOD,.72),False)
    for i in range(5):
        x=-.173+i*.018
        p.line([(x-.024,-.044),(x+.014,-.37),(x+.015,-.56),(x-.02,-.727)],shade(WOOD,1.1),.007)
    for x in (-.3,.23):
        beam(p,(-.11,0,.43),(x,0,.66),WOOD,.028)
    box(p,-.34,0,.66,.59,.16,.044,WOOD)
    posts(p,[(-.32,0),(.211,0),(.211,.12)],.7,.151,.018,WOOD)
    beam(p,(-.32,0,.84),(.22,0,.84),WOOD,.014)
    for x in (.028,.145):
        beam(p,(x,-.1,.015),(x-.085,0,.706),WOOD,.021)
    for j in range(8):
        beam(p,(.025-j*.01,-.09,.054+j*.083),(.142-j*.01,-.09,.054+j*.083),CREAM,.013)


def awning(p,x,w,z,col):
    for i in range(9):
        a=x+w*i/9; b=a+w/9; tone=col if i%2==0 else CREAM
        plane(p,[(a,-.10,z),(b,-.10,z),(b,.23,z+.12),(a,.23,z+.12)],tone)
        left,hem=pt(a,-.10,z);right,_=pt(b,-.10,z)
        p.curve([(left,hem-.003),(left,hem+.029),((left+right)/2,hem+.043),
                 (right,hem+.029),(right,hem-.003)],shade(tone,.85),False)


def market_stall(c,p,t,k,seed=0,col=RED,**kw):
    r=random.Random(seed+17)
    posts(p,[(x,d) for x in (-.50,.395) for d in (0,.19)],0,.71,.026,WOOD)
    box(p,-.55,-.025,.32,1,.245,.06,WOOD)
    box(p,-.47,.04,.06,.83,.14,.04,WOOD)
    for j in range(4):
        x=-.51+j*.238
        box(p,x,-.05,.373,.223,.17,.07,(143,105,66))
        for i in range(13):
            xx=x+.025+(i%5)*.037+(i//5)*.009; yy=-.438-(i//5)*.023+r.uniform(-.008,.007)
            p.ell(xx,yy,.021+r.random()*.007,.021,shade([(203,91,55),(126,152,65),(217,168,71),(125,66,83)][j],r.uniform(.89,1.13)),False)
        for i in range(2):
            beam(p,(x,-.051,.387+i*.029),(x+.22,-.051,.387+i*.029),CREAM,.007)
    awning(p,-.575,1.07,.76,col)


def noodle_cart(c,p,t,k,**kw):
    for x in (-.33,.29):
        p.circ(x,-.112,.108,IRON,True);p.circ(x,-.112,.082,(189,182,152),False)
        for j in range(8):
            a=j*math.pi/4;p.line([(x,-.112),(x+.079*math.cos(a),-.112+.079*math.sin(a))],IRON,.006)
    box(p,-.44,0,.182,.77,.24,.259,(160,175,169))
    box(p,-.456,-.02,.425,.81,.27,.026,CREAM)
    for x in (-.4,.29):
        box(p,x,.1,.45,.018,.02,.355,IRON)
    box(p,-.087,0,.46,.364,.15,.24,(130,168,167))
    window(p,-.072,.48,.312,.196)
    for j in range(3):
        p.ell(.031+j*.072,-.543,.035,.024,(203,160,87),False)
    box(p,-.37,0,.45,.23,.14,.102,(181,184,167));p.ell(-.255,-.558,.12,.023,CREAM,False)
    for j in range(3):
        u=(t*.48+j/3)%1; x=-.25+.033*math.sin(6*u+j)
        p.line([(x,-.57-u*.16),(x+.018,-.598-u*.16),(x+.003,-.621-u*.16)],CREAM,.008,.52*(1-u),True)
    awning(p,-.465,.83,.815,RED)
    beam(p,(.325,0,.35),(.51,0,.392),IRON,.019)


def bus_stop(c,p,t,k,**kw):
    box(p,-.55,0,0,.966,.26,.04,(160,153,132))
    posts(p,[(x,.16) for x in (-.49,.33)],.04,.66,.028,IRON)
    plane(p,[(-.44,.16,.27),(.31,.16,.27),(.31,.16,.65),(-.44,.16,.65)],(133,163,155))
    for j in range(2):
        box(p,-.374+j*.55,-.012,.04,.033,.095,.151,IRON)
    for j in range(3):
        box(p,-.417,-.011+j*.047,.19,.717,.038,.025,WOOD)
    box(p,-.42,.126,.28,.72,.025,.05,WOOD)
    p.rect(-.288,-.65,.183,.235,CREAM,True)
    p.line([(-.264,-.607),(-.20,-.554),(-.224,-.505),(-.143,-.451)],TEAL,.01)
    for j in range(4):
        p.circ(-.262+j*.029,-.601+j*.044,.009,RED,False)
    roof(p,-.566,1.0,-.055,.365,.722,.10,TEAL,False)


def gas_station(c,p,t,k,**kw):
    box(p,-.63,0,0,1.10,.31,.039,(169,166,146))
    posts(p,[(-.496,.16),(.345,.16)],.039,.61,.046,IRON)
    for x in (-.38,.09):
        box(p,x,-.019,.041,.18,.123,.303,CREAM)
        box(p,x,-.023,.045,.18,.12,.108,RED)
        p.rect(x+.02,-.313,.137,.089,IRON,False)
        for i in range(4):
            p.rect(x+.033+i*.027,-.29,.018,.025,(170,199,149),False)
        p.line([(x+.167,-.292),(x+.209,-.286),(x+.224,-.146),(x+.203,-.099),(x+.183,-.171)],INK,.013,smooth_=True)
    box(p,-.65,-.056,.668,1.15,.38,.083,CREAM)
    box(p,-.654,-.061,.707,1.158,.39,.029,RED)


def decking(p,x,w,z,depth,n):
    for i in range(n):
        box(p,x+w*i/n,0,z,w/n-.004,depth,.036,shade(WOOD,.89+.15*math.sin(i*4.2)))


def bridge_wood(c,p,t,k,**kw):
    for i in range(6):
        x=-1+i*.369
        posts(p,[(x,0),(x,.23)],0,.49,.043,WOOD)
        if i<5:
            beam(p,(x,0,.08),(x+.365,0,.44),WOOD,.026)
            beam(p,(x,0,.44),(x+.365,0,.08),WOOD,.022)
    box(p,-1.045,0,.44,1.98,.26,.046,shade(WOOD,.7))
    decking(p,-1.056,2,.488,.28,30)
    for dep in (.247,0):
        for i in range(7):
            box(p,-1.035+i*.319,dep,.523,.024,.024,.171,WOOD)
        beam(p,(-1.04,dep,.693),(.908,dep,.693),WOOD,.021)
        beam(p,(-1.04,dep,.618),(.908,dep,.618),WOOD,.012)


def pier(c,p,t,k,**kw):
    for i in range(6):
        x=-.896+i*.314
        posts(p,[(x,0),(x,.24)],0,.281,.047,WOOD)
        if i<5: beam(p,(x,0,.075),(x+.311,0,.268),WOOD,.026)
    decking(p,-.935,1.69,.28,.316,24)
    posts(p,[(x,d) for x in (-.038,.526) for d in (0,.25)],.316,.347,.029,WOOD)
    roof(p,-.137,.803,-.066,.39,.675,.166,TEAL)
    for x in (-.72,-.57):
        beam(p,(x,-.09,.027),(x,-.02,.336),IRON,.013)
    for j in range(4):
        beam(p,(-.72,-.08,.069+j*.068),(-.57,-.08,.069+j*.068),WOOD,.016)
    for x in (-.89,-.35):
        box(p,x,0,.316,.037,.037,.08,WOOD)


def water_tower(c,p,t,k,**kw):
    for d in (.13,0):
        for s in (-1,1):
            beam(p,(s*.207,d,.008),(s*.128,d,.637),IRON,.024)
        for j in range(2):
            lo=.05+j*.264;hi=lo+.262;w=.197-j*.034
            beam(p,(-w,d,lo),(w-.03,d,hi),IRON,.012);beam(p,(w,d,lo),(-w+.03,d,hi),IRON,.012)
    turned(p,[(.578,.066),(.622,.171),(.664,.226),(.836,.226),(.876,.207),(.928,.061),(.93,.016)],(155,173,170))
    for z,r in [(.656,.219),(.737,.226),(.839,.226)]:
        turned(p,[(z,r),(z+.009,r+.003)],IRON)
    for x in (.125,.172):beam(p,(x,0,.021),(x,0,.653),IRON,.009)
    for j in range(11):beam(p,(.125,0,.05+j*.056),(.172,0,.05+j*.056),CREAM,.006)


def electric_pole(c,p,t,k,**kw):
    p.poly([(-.039,0),(.029,0),(.019,-.98),(-.019,-.98)],(173,164,139),True)
    for j in range(8):p.circ(0,-.12-j*.088,.008,IRON,False)
    for z,w in [(.805,.19),(.914,.267)]:
        box(p,-w,0,z,2*w,.027,.024,WOOD)
        for s in (-1,1):
            x=s*(w-.025)
            beam(p,(0,0,z-.08),(x,0,z),IRON,.013)
            for j in range(3):
                p.ell(x,-z-.03-j*.011,.02-j*.002,.007,(87,116,111),False)
            p.line([(x,-z-.059),(x+s*.14,-z-.041),(x+s*.34,-z+.002)],INK,.006,smooth_=True)
    box(p,-.106,.013,.547,.094,.082,.154,(140,153,146))
    for i in range(5):box(p,-.106+i*.019,0,.557,.009,.035,.126,IRON)


def wall_brick(c,p,t,k,seed=0,**kw):
    r=random.Random(seed+51)
    box(p,-1.04,0,0,1.94,.135,.51,(167,147,122))
    for j in range(7):
        for i in range(-1,12):
            x=-1.04+(i+.5*(j%2))*.176
            left=max(-1.04,x+.004);right=min(.90,x+.171)
            if left>=right:continue
            p.rect(left,-.071*(j+1),right-left,.064,shade((163,90,59),r.uniform(.78,1.19)),False)
    for x in (-1.075,-.103,.862):
        box(p,x,-.025,0,.112,.177,.54,(157,101,74))
        for j in range(7):beam(p,(x,-.025,.07*j),(x+.112,-.025,.07*j),CREAM,.005)
        box(p,x-.013,-.039,.536,.14,.2,.029,CREAM)
    box(p,-1.057,-.009,.508,1.99,.16,.026,(167,146,122))


def pier_stone(p,x,w,h):
    col=(151,151,129)
    box(p,x,0,0,w,.136,h,col)
    for z in (.03,h*.18,h*.89,h):
        box(p,x-.016,-.014,z,w+.032,.164,.025,mix(col,CREAM,.4))
    p.poly([(x-.019,-h-.031),(x+w*.5,-h-.108),(x+w+.022,-h-.031)],shade(col,.9),False)


def wall_cemetery(c,p,t,k,seed=0,**kw):
    r=random.Random(seed+91)
    for j in range(3):
        x=-1+j*.626
        box(p,x,0,0,.62,.093,.367,(142,146,126))
        box(p,x+.042,-.012,.052,.53,.026,.243,(115,125,110))
        box(p,x+.067,-.02,.073,.48,.036,.201,(157,157,133))
        box(p,x-.008,-.01,.357,.65,.12,.033,CREAM)
        for i in range(7):
            xx=x+.061+i*.082
            p.taper([(xx,-.391),(xx+.008,-.434),(xx,-.465)],.028,.001,IRON)
        for i in range(5):
            xx=x+r.uniform(.03,.59)
            p.line([(xx,-.352),(xx-.011,-.319),(xx+.009,-.307),(xx-.009,-r.uniform(.23,.29))],shade(IRON,1.1),.006)
    for x in (-1.043,-.417,.21,.833):pier_stone(p,x,.094,.45)


def cemetery_gate(c,p,t,k,**kw):
    for s in (-1,1):
        for i in range(7):
            x=s*(.022+i*.055);h=.709-.14*math.sin((i+.3)*math.pi/14)
            beam(p,(x,0,.026),(x,0,h),IRON,.01)
            p.poly([(x,-h-.035),(x-.016,-h+.006),(x,-h),(x+.016,-h+.006)],IRON,False)
        for z in (.09,.21,.505):
            beam(p,(s*.018,0,z),(s*.379,0,z),IRON,.014)
        p.line([(s*.015,-.707),(s*.12,-.677),(s*.24,-.603),(s*.376,-.565)],IRON,.018,smooth_=True)
        for j in range(3):
            x=s*(.073+j*.106)
            p.line([(x,-.212),(x+s*.045,-.298),(x+s*.038,-.368),(x,-.38),(x-s*.017,-.349),(x,-.336)],IRON,.011,smooth_=True)
        pier_stone(p,-.475 if s<0 else .355,.107,.735)
    p.circ(.021,-.37,.012,GOLD,False)


def stone(p,x,z,w,h,r,col):
    # Broken crown, bedding plane and shaded lower face share fracture vertices.
    pts=[(-.5,-.08),(-.48,-.41),(-.31,-.77),(-.09,-.97),(.21,-.91),(.43,-.61),(.49,-.27),(.39,-.04),(.10,0),(-.25,-.014)]
    rim=[(x+(a+r.uniform(-.035,.035))*w,-z+(b+r.uniform(-.023,.023))*h) for a,b in pts]
    ridge=(x-.115*w,-z-.48*h); heel=(x+.174*w,-z-.32*h)
    p.poly(rim,col,False)
    for nodes,tone in [([rim[1],*rim[2:5],ridge],1.23),([rim[4],rim[5],heel,ridge],1.04),
                       ([rim[5],rim[6],rim[7],heel],.78),([ridge,heel,rim[7],rim[8],rim[9],rim[0]],.85)]:
        p.poly(nodes,shade(col,tone),False)
    for j in range(5):
        u=(j+.5)/5
        xx=ridge[0]*(1-u)+rim[4][0]*u; yy=ridge[1]*(1-u)+rim[4][1]*u
        p.line([(xx-.04*w,yy+.064*h),(xx,yy),(xx+.075*w,yy-.034*h)],mix(col,CREAM,.4),.008*h)
    for j in range(11):
        u=r.uniform(.08,.90)
        xx=rim[1][0]*(1-u)+ridge[0]*u; yy=rim[1][1]*(1-u)+ridge[1]*u
        p.line([(xx,yy),(xx+.03*w,yy-.016*h),(xx+.09*w,yy-.029*h),
                (xx+.127*w,yy-.057*h)],shade(col,1.16),.005*h)
    for j in range(15):
        u=r.uniform(.12,.93); v=r.uniform(.10,.69)
        xx=rim[2][0]*(1-u)+rim[4][0]*u; yy=rim[2][1]*(1-u)+rim[4][1]*u
        xx=xx*(1-v)+ridge[0]*v; yy=yy*(1-v)+ridge[1]*v
        for _ in range(r.randrange(3,7)):
            p.ell(xx+r.uniform(-.026,.026)*w,yy+r.uniform(-.013,.013)*h,
                  w*r.uniform(.003,.014),h*.006,shade((135,136,98),r.uniform(.81,1.21)),False)


def rock(c,p,t,k,seed=0,**kw):
    stone(p,0,0,1.26,.79,random.Random(seed+3),(133,128,109))


def rocks_small(c,p,t,k,seed=0,**kw):
    r=random.Random(seed+19)
    for x,z,w,h,col in [(-.53,.04,.46,.23,(137,133,115)),(.06,.08,.66,.36,(142,130,108)),
                        (.54,.025,.45,.19,(137,143,129)),(-.24,.008,.50,.205,(120,128,121)),(.33,0,.26,.115,(157,143,119))]:
        stone(p,x,z,w,h,r,col)
