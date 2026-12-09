"""Small illustrated objects in bottom-centred unit space."""
import math
from .core import TAU, mix, shade
from .built_scenery import box

INK=(53,58,61); PAPER=(237,225,193); GOLD=(218,166,70); BLUE=(91,144,160)

def object_art(p,key,col,t):
    if key.endswith(("_core","_relay")):
        from .hero_pack import tool_art
        tool_art(p,key,t)
    elif key=="fossil":
        p.poly([(-.49,-.02),(-.53,-.39),(-.30,-.61),(.37,-.56),(.51,-.29),(.40,-.025)],(155,136,109))
        p.line([(-.39,-.29),(-.16,-.34),(.13,-.32),(.32,-.40)],PAPER,.033, smooth_=True)
        for j in range(9):
            x=-.30+j*.072;p.line([(x-.035,-.39),(x,-.33),(x-.023,-.23)],PAPER,.019)
    elif key=="ammonite":
        p.ell(0,-.34,.38,.33,(169,133,94));pts=[]
        for j in range(99):
            u=j/98;a=u*TAU*2.1;r=.018+.30*u*u
            pts.append((r*math.cos(a),-.34+r*math.sin(a)))
        p.line(pts,INK,.016)
        for i in range(18):
            a=i*TAU/18;p.line([(.30*math.cos(a),-.34+.26*math.sin(a)),(.36*math.cos(a+.08),-.34+.306*math.sin(a+.08))],PAPER,.009)
    elif key=="signal":
        box(p,-.21,0,0,.36,.15,.07,INK);p.rect(-.032,-.80,.064,.75,INK)
        p.rect(-.135,-.92,.27,.53,(58,63,58),r=.08)
        for j,c in enumerate(((210,84,67),(242,190,76),(92,194,143))):
            p.circ(0,-.819+j*.156,.057,c if j==2 else shade(c,.56))
    elif key=="ticket":
        p.poly([(-.50,-.38),(.47,-.42),(.50,-.064),(-.47,-.023)],PAPER)
        p.line([(-.42,-.31),(.34,-.343)],col,.029)
        for j in range(12):p.line([(-.41+j*.046,-.17),(-.40+j*.046,-.08)],INK,.007+.003*(j%3))
        p.circ(.30,-.19,.068,None,col)
    elif key in ("medal","stopwatch","compass","gauge"):
        metal=GOLD if key=="medal" else INK
        if key=="medal":p.poly([(-.22,-.94),(-.066,-.94),(.08,-.59),(.20,-.94),(.32,-.94),(.11,-.46),(-.065,-.46)],col)
        if key=="stopwatch":p.rect(-.055,-.727,.11,.10,metal);p.ell(0,-.73,.09,.027,col)
        p.circ(0,-.33,.32,metal);p.circ(0,-.33,.266,PAPER if key!="medal" else GOLD)
        for i in range(12):
            a=i*TAU/12;p.line([(.21*math.cos(a),-.33+.21*math.sin(a)),(.247*math.cos(a),-.33+.247*math.sin(a))],metal,.011)
        if key=="medal":
            p.poly([(math.cos(i*math.pi/5-1.57)*(.17 if i%2==0 else .078),-.33+math.sin(i*math.pi/5-1.57)*(.17 if i%2==0 else .078)) for i in range(10)],PAPER)
        else:
            a={"compass":-1.1,"stopwatch":t*1.4,"gauge":-.55+.1*math.sin(t)}[key]
            p.line([(0,-.33),(.204*math.cos(a),-.33+.204*math.sin(a))],(176,71,61),.02);p.circ(0,-.33,.029,INK)
    elif key=="satellite":
        for side in (-1,1):
            p.line([(0,-.37),(side*.56,-.37)],INK,.028)
            p.rect(min(side*.61,side*.24),-.54,.37,.32,BLUE)
            for j in range(3):p.line([(side*(.28+j*.102),-.53),(side*(.28+j*.102),-.23)],PAPER,.009)
            p.line([(side*.24,-.38),(side*.61,-.38)],PAPER,.01)
        box(p,-.15,0,.16,.25,.14,.42,GOLD);p.line([(0,-.55),(.09,-.79)],INK,.019);p.ell(.09,-.79,.13,.032,PAPER)
    elif key=="capsule":
        p.curve([(-.37,-.12),(-.32,-.35),(-.14,-.73),(.10,-.76),(.32,-.36),(.38,-.13)],PAPER)
        p.ell(0,-.119,.37,.077,INK);p.circ(.03,-.48,.105,col);p.circ(.03,-.48,.073,BLUE)
    elif key=="coral":
        for j in range(9):
            x=(j-4)*.083;y=-.28-.42*abs(math.sin(j*1.72+.3));p.taper([(0,0),(x*.42,-.19),(x*.78,-.28),(x,y)],.08,.026,(197,110,92))
            for d in (-1,1):p.taper([(x*.91,y*.78),(x+d*.05,y*.86),(x+d*.061,y-.023)],.026,.01,(220,142,110))
    elif key=="shell":
        p.curve([(0,-.02),(-.39,-.32),(-.36,-.53),(-.12,-.62),(.18,-.60),(.39,-.43),(.26,-.19)],(221,179,142))
        for i in range(11):
            a=-2.38+i*.157;p.line([(0,-.05),(.48*math.cos(a),-.05+.53*math.sin(a))],(163,115,88),.011)
    elif key=="croissant":
        for j in range(7):
            u=(j-3)/3;sz=1-.56*abs(u);p.ell(.35*u,-.15-.15*(1-u*u),.125*sz,.16*sz,(199+5*(j%3),139,69))
            p.line([(.35*u-.028,-.17-.19*(1-u*u)),(.35*u+.018,-.17-.12*(1-u*u))],PAPER,.012)
    elif key=="cake":
        for z,r in ((.02,.40),(.22,.29),(.42,.17)):
            p.rect(-r,-z-.19,2*r,.19,(191,121,105));p.ell(0,-z-.19,r,.052,PAPER)
            for j in range(6):p.circ((j-2.5)*r*.30,-z-.18,.02,(209,145,152),False)
        p.circ(0,-.66,.056,(171,65,67))
    elif key=="mask":
        p.curve([(-.32,-.70),(0,-.76),(.31,-.69),(.22,-.27),(0,-.07),(-.23,-.29)],PAPER)
        for d in (-1,1):p.ell(d*.14,-.52,.079,.037,INK)
        p.line([(-.12,-.34),(0,-.28),(.13,-.35)],col,.022,smooth_=True)
    elif key=="clapper":
        p.rect(-.42,-.46,.84,.43,INK);p.poly([(-.42,-.46),(-.43,-.55),(.34,-.79),(.37,-.70)],INK)
        for j in range(5):
            x=-.37+j*.144;y=-.535-j*.045;p.line([(x,y),(x+.055,y+.043)],PAPER,.037)
        for y in (-.35,-.25,-.16):p.line([(-.34,y),(.31,y)],PAPER,.012)
    elif key=="windsock":
        p.line([(-.34,0),(-.34,-.85)],INK,.027)
        for j in range(6):
            x=-.34+j*.112;y=-.82+j*.022;w=.17-.018*j;shift=.015*math.sin(t*2)*j/6
            p.poly([(x,y+shift),(x+.112,y+.024+shift),(x+.112,y+w+.006+shift),(x,y+w+shift)],PAPER if j%2 else col)
    elif key=="roller":
        p.line([(-.33,-.50),(-.32,-.28),(0,-.20),(.32,-.28),(.32,-.50)],INK,.029)
        p.rect(-.33,-.62,.66,.22,col,r=.048);p.ell(.32,-.51,.033,.111,INK)
        p.line([(0,-.22),(0,-.03)],(130,91,62),.078)
    elif key=="typeblock":
        box(p,-.30,0,0,.50,.28,.47,(135,101,69))
        p.poly([(-.23,-.51),(-.13,-.52),(.025,-.66),(.15,-.60),(.18,-.54),(.06,-.55),(.031,-.60),(-.04,-.54)],INK)
        p.line([(-.24,-.22),(.15,-.22)],PAPER,.014)
    elif key=="beacon":
        box(p,-.25,0,0,.43,.15,.11,INK);p.rect(-.17,-.37,.33,.26,col,r=.07)
        p.ell(0,-.38,.16,.048,(249,201,105));p.rect(-.046,-.64,.083,.24,PAPER,r=.032)
        p.circ(0,-.65,.06,GOLD)
    else:
        raise KeyError(key)

def station_art(c,p,fixture,icon,col,t):
    if fixture=="gateway":
        for x in (-.59,.43):box(p,x,0,0,.13,.13,.86,col)
        box(p,-.62,0,.83,1.24,.15,.14,col); pos=(0,-.838,.15)
    elif fixture=="counter":
        box(p,-.52,0,0,.96,.27,.55,col);box(p,-.55,0,.55,1.02,.30,.045,PAPER);pos=(.04,-.596,.46)
    elif fixture=="showcase":
        box(p,-.45,0,0,.82,.22,.31,col)
        p.rect(-.43,-.91,.83,.59,(194,225,222),False,a=.35);pos=(0,-.33,.62)
        for x in (-.43,.39):p.line([(x,-.32),(x,-.91)],INK,.015)
        p.line([(-.43,-.91),(.39,-.91)],INK,.018)
    elif fixture=="noticeboard":
        for x in (-.38,.35):p.rect(x,-.71,.05,.71,INK)
        box(p,-.48,0,.38,.93,.08,.53,col);p.rect(-.43,-.86,.83,.43,PAPER);pos=(-.13,-.46,.36)
        for j in range(4):p.line([(.10,-.78+j*.079),(.32,-.78+j*.079)],INK,.012)
    elif fixture=="flagpole":
        p.line([(-.23,0),(-.23,-1)],INK,.026)
        p.poly([(-.22,-.97),(.47,-.91),(.41,-.69),(.48,-.50),(-.22,-.56)],col);pos=(.08,-.60,.36)
    elif fixture=="supply_rack":
        for x in (-.5,.43):box(p,x,0,0,.056,.12,.94,INK)
        for y in (.12,.48,.85):box(p,-.5,0,y,.97,.15,.032,col)
        for x in (-.31,.01,.22):box(p,x,0,.155,.18,.12,.16,mix(col,PAPER,.45))
        pos=(0,-.52,.39)
    elif fixture=="kiosk":
        box(p,-.28,0,0,.48,.23,.47,col);box(p,-.37,0,.47,.64,.20,.44,INK)
        p.rect(-.31,-.86,.53,.32,(179,211,197));pos=(-.05,-.55,.31)
    elif fixture=="cart":
        for x in (-.37,.29):p.circ(x,-.092,.092,INK);p.circ(x,-.092,.042,PAPER)
        box(p,-.47,0,.16,.83,.22,.29,col);p.line([(.35,-.33),(.53,-.57),(.63,-.57)],INK,.025)
        pos=(0,-.46,.46)
    elif fixture=="hanging_sign":
        p.line([(-.40,0),(-.40,-.95),(.40,-.95)],INK,.039)
        for x in (-.18,.28):p.line([(x,-.95),(x,-.82)],INK,.01)
        box(p,-.29,0,.39,.69,.05,.43,col);pos=(.05,-.43,.37)
    elif fixture=="workbench":
        for x in (-.47,.36):box(p,x,0,0,.08,.15,.47,INK)
        box(p,-.51,0,.45,.96,.24,.058,PAPER);box(p,-.37,0,.21,.66,.12,.14,col)
        pos=(.06,-.52,.49)
    else:raise KeyError(fixture)
    c.save();c.translate(*pos[:2]);c.scale(pos[2],pos[2]);object_art(p,icon,col,t);c.restore()
