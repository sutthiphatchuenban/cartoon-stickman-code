"""Guardian wildlife. Draw in bottom-anchored unit space; the gait drives the pose."""
from math import sin, cos, pi, tau
from .core import mix, shade


def eye(p,x,y,r):
    p.ell(x,y,r,r*1.14,(245,234,201))
    p.circ(x+r*.27,y,r*.54,(32,35,46),False)


def moth(p,i,j,b,t,base,dark,pale):
    # The leading edge hinges as a unit; the hindwing lags the stroke.
    p.c.translate(0,-.05*b)
    for d in (-1,1):
        length=(.57,.48,.72,.56,.78)[j]*(1+.07*d*b)
        rise=(.84,.93,.75,.70,.99,.86)[i]
        tip=-rise+.18*b; by=-.48
        end=(d*length,tip)
        hind=(
            ((.49,-.40),(.46,-.20),(.29,-.15),(.14,-.27)),  # broad atlas fan
            ((.42,-.45),(.28,-.20),(.35,-.015),(.17,-.12),(.12,-.36)),
            ((.63,-.45),(.40,-.43),(.55,-.29),(.29,-.32),(.39,-.18),(.13,-.30)),
            ((.34,-.48),(.26,-.21),(.13,-.095),(.10,-.28)),
            ((.49,-.51),(.50,-.34),(.38,-.37),(.35,-.22),(.19,-.27))
        )[j]
        p.curve([(d*.03,by),end,(d*length*.85,tip+.15),
                 *((d*x,y+.07*sin(t-.7)) for x,y in hind)],
                base,tension=(.90,.50,.92,1,.40,.15)[i])
        # A scalloped, lobed or swept trailing edge, cut from the wing rather than stamped on.
        n=(3,2,5,4,2)[j]
        outer=(
            ((.65,-.04),(1,0),(.93,.13)),((.56,.04),(1.06,-.07),(.72,.19)),
            ((.38,-.012),(.67,-.08),(.98,-.10),(.91,.10)),
            ((.46,-.08),(.66,0),(.86,-.06),(1,.02),(.9,.13)),
            ((.56,-.01),(.83,-.025),(1,.08),(.92,.17)),
            ((.48,.05),(.48,-.045),(.77,-.045),(.82,-.10),(1.03,-.05),(.88,.16))
        )[i]
        margin=[(d*length*(1-v/n),tip+(.48+.12*b)*v/n+.055*(v%2)) for v in range(1,n)]
        p.curve([(0,-.53),*((d*x*length,tip+y) for x,y in outer),*margin,(d*.13,-.39)],
                pale,tension=(.85,.35,1,.85,.18,.1)[i])
        p.line([(d*.06,-.53),(d*length*.55,tip+.11),end],dark,.013)
        p.taper([(d*.03,-.59),(d*.09,-.75),(d*.19,-.79+.02*b)],.023,.006,dark)
    p.ell(0,-.43,.052,.19,dark); p.circ(0,-.61,.062,base)


def glider(p,i,j,b,t,base,dark,pale):
    p.c.translate(0,-.05*b); p.c.rotate(.10*sin(t*.71))
    nose=(.36+.028*i,-.56)
    tail=-.68-.038*j
    ty=-.48+.18*b
    tails=(
        ((-.45,-.42),(tail-.01,ty-.14),(tail+.065,ty),(tail-.05,ty+.12),(-.42,-.34)),
        ((-.47,-.48),(tail,ty-.16),(tail+.08,ty+.02),(-.50,-.32)),
        ((-.45,-.44),(tail,ty-.08),(tail+.07,ty+.10),(-.43,-.33)),
        ((-.48,-.44),(tail,ty-.11),(tail+.10,ty),(tail,ty+.11),(-.47,-.32)),
        ((-.45,-.47),(tail,ty),(tail+.06,ty+.10),(-.48,-.33)),
        ((-.46,-.46),(tail+.09,ty-.15),(tail-.05,ty-.16),(tail+.05,ty+.06),(-.46,-.34))
    )[i]
    p.curve([(-.18,-.43),*tails],dark,tension=(.75,.28,.96,.85,.2,.08)[i])
    for side in (-1,1):
        tip=(.02+.055*j+.09*b,-.48+side*(.35+.026*i))
        wrist=(tip[0]-.21,tip[1]-side*.06)
        root=(.18,-.48)
        foil=base if side==1 else dark
        if j==2:  # Flying-fish fan: articulated rays overlap at their common root.
            for m in range(5):
                end=(tip[0]-.105*m,tip[1]+side*.038*m)
                p.curve([root,end,(end[0]-.09,end[1]+side*.029),(-.21,-.44)],foil,tension=.38)
                p.line([root,end],pale,.012)
        elif j==1:
            p.curve([root,tip,(tip[0]-.29,tip[1]),(-.36,-.48)],foil)
            p.curve([root,(tip[0]-.05,tip[1]+side*.06),(-.22,-.48)],pale,False)
        elif j==3:
            p.curve([root,(.34,tip[1]),(.02,tip[1]-side*.14),
                     (-.34,tip[1]+side*.02),(-.26,-.44)],foil,tension=.43)
        else:
            pts=[root,tip,wrist,(-.23,tip[1]-side*.15),(-.39,tip[1]-side*.11),
                 (-.37,-.48)] if j==0 else [root,tip,(-.30,-.46),(-.18,tip[1]+side*.03),(-.55,-.45)]
            p.poly(pts,foil)
            p.line([root,wrist,(-.29,-.46)],pale,.018)
    p.curve([(-.31,-.42),(-.19,-.54),(.09,-.55),(.19,-.68),
             (.24,-.61),nose,(.33,-.46),(.09,-.41)],base)
    eye(p,.27,-.55,.032)


def sprite(p,i,j,b,t,base,dark,pale):
    # A colonial sky jelly: each bell pulses ahead of its streaming oral arms.
    poses=(((0,0,1),),((-.20,-.27,.64),(.17,0,.84)),
           ((-.33,-.09,.50),(-.04,-.29,.68),(.29,0,.66)),
           ((-.26,0,.75),(.23,-.30,.57)),((-.23,-.14,.86),(.26,-.04,.46),(.31,-.46,.38)))
    for n,(x,y,s) in enumerate(poses[j]):
        v=t-.9*n; pump=cos(v); r=(.24+.022*i)*(1+.18*pump)
        c=p.c;c.save();c.translate(x,y-.04*sin(v));c.scale(s,s)
        for m in range(3+i%3):
            f=m/(2+i%3)-.5
            pts=[(2*f*r+.055*z*sin(v-3*z+m),-.54+z*(.40-.07*cos(m)))
                 for z in (0,.25,.5,.75,1)]
            p.taper(pts,.050,.009,pale if m%2 else dark)
        crown=(
            ((-.92,.28),(-.68,.78),(0,.93),(.68,.78),(.92,.28)),
            ((-.80,.38),(-.74,.94),(-.22,.69),(.18,1.21),(.68,.56)),
            ((-.96,.44),(-.80,.72),(-.34,.65),(0,.99),(.36,.65),(.83,.73),(.96,.44)),
            ((-1,.60),(-.63,.88),(0,.67),(.61,.89),(1,.60)),
            ((-.68,.71),(0,.91),(.68,.71)),
            ((-.85,.34),(-.85,.68),(-.31,.68),(-.12,1.04),(.16,1.04),(.32,.68),(.84,.68))
        )[i]
        p.curve([(-r,-.49),*((xx*r,-.49-yy*(.39+.07*(1-pump))) for xx,yy in crown),
                 (r,-.49),(.40*r,-.56),(0,-.49),(-.48*r,-.55)],
                base,tension=(1,.38,.9,.95,.18,.08)[i])
        eye(p,r*.35,-.61,.034);c.restore()


def crawler(p,i,j,b,t,base,dark,pale):
    n=4+j
    for m in range(n):
        f=m/(n-1); v=t-4.1*f; x=(f-.5)*(1.04+.04*j)
        arch=(.09,.24,.055,.32,.13)[j]
        y=-.25-arch*sin(pi*f)-.035*cos(v)
        r=.14+.075*sin(pi*f)+.008*(i%3)
        height=(.84,1.08,.67,.91,1.18)[j]*(1+.085*i)
        for far in (-1,1):
            phase=v+(pi if far<0 else 0)
            reach=(.15,.095,.075,.13,.20,.095)[i]
            foot=(x-.08+reach*cos(phase),-.025-.10*max(0,sin(phase)))
            knee=(x-(.12,.17,.07,.15,.23,.09)[i],y+(.09,.019,.13,.06,.02,.08)[i])
            p.taper([(x,y),knee,foot],(.053,.038,.077,.044,.058,.068)[i],.014,dark,outline=True)
        crown=(
            ((-.9,.53),(-.64,1),(.48,.97)), ((-.93,.48),(-.1,1.38),(.43,1.19)),
            ((-.98,.56),(-.71,1.08),(-.23,.69),(.18,1.18),(.58,.8)),
            ((-1,.64),(-.82,1.13),(.37,1.28)), ((-1.22,1.39),(-.32,1.08),(.44,.80))
        )[j]
        p.curve([(x-r,y),*((x+xx*r,y-yy*r*height) for xx,yy in crown),
                 (x+r,y-.03),(x+r*.69,y+r*.49),(x-.65*r,y+.10)],base,tension=.55)
        p.line([(x-r*.7,y-.025),(x+.01,y-r*.75)],pale,.019)
    p.taper([(x+.04,y),(x+.15,y-.13),(x+.21,y-.13+.05*b)],.024,.008,dark)
    eye(p,x+.062,y-.017,.038)


def beetle(p,i,j,b,t,base,dark,pale):
    # Three-quarter front view. Elytra split to expose two beating flight foils.
    opening=(.1+.9*max(0,b))*(1,.65,.82,.46,1.05)[j]
    w=(.32,.23,.27,.39,.255)[j]; horn=.10+.045*i
    for d in (-1,1):
        for n in range(3):
            dx=d*(w+.07+.076*n); step=.05*cos(t+n+d)
            p.line([(d*.13,-.50+n*.09),(dx,-.40+n*.06),
                    (dx+d*(.05+step),-.03-.07*n)],dark,.039)
        p.curve([(d*.07,-.38),(d*(w+.34*opening),-.55-.29*opening),
                 (d*(w+.19*opening),-.34),(d*.12,-.26)],pale)
        backs=(((.12,-.79),(.28,-.78),(w,-.61)),((.08,-.97),(.20,-.77),(w,-.52)),
               ((.10,-.91),(.23,-.81),(.31,-.57)),((.12,-.72),(.32,-.69),(w,-.53)),
               ((.07,-.92),(.21,-.80),(w,-.60)))[j]
        p.curve([(d*.04,-.32),(d*.03,-.64),
                 *((d*(xx+opening*(.32 if yy<-.75 else .13)),yy) for xx,yy in backs),
                 (d*w,-.37),(d*.18,-.25)],base,tension=(.95,.49,.82,1,.54,.22)[i])
        p.line([(d*.13,-.37),(d*w*.74,-.55),(d*(.14+.15*opening),-.76)],pale,.021)
    if i in (0,2,3):
        mantle=(
            ((-.31,-.39),(0,-.34),(.31,-.39),(.26,-.22),(.08,-.12),(-.10,-.12),(-.27,-.23)),
            (),
            ((-.28,-.48),(-.08,-.37),(0,-.50),(.08,-.37),(.28,-.48),(.22,-.24),(0,-.12),(-.22,-.24)),
            ((-.32,-.32),(-.22,-.43),(0,-.37),(.22,-.43),(.32,-.32),(.19,-.18),(-.19,-.18))
        )[i]
        p.curve(mantle,dark,tension=.60)
    else:
        p.ell(0,-.25,.21,.15,dark)
    for d in (-1,1):
        eye(p,d*.14,-.245,.033)
        p.taper([(d*.085,-.20),(d*(.11+horn*.29+.08*(j==4)),-.12),
                 (d*(.045+horn*.38),-.02)],horn*(.53 if j==4 else .28),.016,pale,outline=True)


def hopper(p,i,j,b,t,base,dark,pale):
    phase=(t/tau)%1
    air=max(0,sin(pi*min(1,phase/.64)))
    high=(.26,.36,.19,.32,.40,.22)[i]
    p.c.translate(.06*sin(t),-high*air)
    lean=.07*air
    bulk=(.93,1.5,.70,1.20,.79)[j]; length=(1,.76,1.18,.88,1.1)[j]
    p.c.scale(length,1)
    for d in (-1,1):
        hip=(-.12+d*.055,-.26); knee=(-.39-.025*j+d*.05,-.36*bulk+.10*air)
        ankle=(-.30+.24*(1-air)-.13*air,-.046)
        p.taper([hip,knee],.18*bulk,.12*bulk,base,outline=True)
        p.line([knee,ankle,(ankle[0]+.15,-.026)],dark,.052)
        p.line([(.18,-.25),(.28,-.12),(.25+.12*air,-.025)],dark,.035)
    back=(
        ((-.30,.52),(-.15,.97),(.04,.94)),((-.32,.91),(-.15,.76),(-.08,1.20),(.08,.98)),
        ((-.39,.18),(-.29,.89),(-.09,1.16),(.05,1.0)),((-.30,.84),(-.15,1.06),(-.02,.82),(.10,1.01)),
        ((-.33,.64),(-.18,1.01),(.08,1.01)),((-.29,.54),(-.25,1.07),(-.10,1.07),(-.04,1.30),(.10,1.30))
    )[i]
    p.curve([(-.30,-.20),*((x,-.25-v*.23*bulk-lean) for x,v in back),(.18,-.46),
             (.29,-.53),(.44+.025*j,-.34),(.31,-.23),(.04,-.20)],base)
    p.curve([(-.29,-.30),(.02,-.45),(.16,-.40),(-.18,-.26)],pale)
    eye(p,.27,-.39,.06)


def snail(p,i,j,b,t,base,dark,pale):
    lift=.045*b; head=(.41+.06*b,-.29+lift)
    p.curve([(-.65,-.035),(-.42,-.16),(.13,-.22),(.36,-.37+lift),
             head,(.48,-.17),(.35,-.05),(.04,-.028),(-.29,-.039)],pale)
    for n in (-1,1):
        tip=(head[0]+.08*n+.04*b,head[1]-.12-.035*n)
        p.taper([head,tip],.034,.024,dark);eye(p,*tip,.030)
    cx=-.14; cy=-.37; turns=1.25+.13*j
    if j in (0,2,4):  # Conch, turret and limpet: the shell itself defines the skyline.
        n=(4,0,6,0,1)[j]; lean=(-.32,0,-.08,0,.12)[j];height=(.48,0,.68,0,.42)[j]+.022*i
        for m in range(n-1,-1,-1):
            f=m/n; xx=cx+lean*f;yy=-.15-height*f
            w=(.40+.01*i)*(1-f)**.7;top=height/n+.065*(1-f)
            p.curve([(xx-w,yy-.02),(xx-w*(.78,.98,.92,.72,1.02,.88)[i],yy-top*(.68,.98,.66,.85,.58,.82)[i]),
                     (xx+lean/n,yy-top),(xx+w*.73,yy-top*.68),(xx+w,yy-.04),
                     (xx+.25*w,yy+.018)],base,tension=(1,.25,.85,.90,.34,.08)[i])
            p.line([(xx-w*.74,yy-.056),(xx-.36*w,yy-top*.55),(xx-.11*w,yy-top*.68)],
                   pale,.021,smooth_=True)
        return
    pts=[]
    for m in range(55):
        f=m/54; a=f*turns*tau-.4
        pts.append((cx+(.012+.31*f)*cos(a)+(.05*j-.10)*f,
                    cy+(.014+(.21+.025*i)*f)*sin(a)-(.045*j)*f))
    p.taper(pts,.045,.23,base,outline=True)
    p.line(pts[::2],pale,.026)


def ray(p,i,j,b,t,base,dark,pale):
    p.c.translate(0,-.046*b)
    p.taper([(-.03,-.48),(-.19,-.28),(-.44,-.13+.05*b),
             (-.65,-.12+.10*sin(t-.8))],.11,.009,dark,outline=True)
    for d in (-1,1):
        w=(.67,.53,.74,.57,.60)[j]; tip=(d*w,(-.67,-.51,-.39,-.54,-.74)[j]+.17*sin(t+.7*d))
        trailing=(
            ((.43,-.44),(.22,-.38),(.13,-.33)),
            ((.37,-.34),(.14,-.19),(.06,-.25)),
            ((.51,-.37),(.43,-.18),(.32,-.34),(.16,-.15)),
            ((.50,-.38),(.34,-.40),(.21,-.27),(.12,-.36)),
            ((.39,-.50),(.14,-.51),(.11,-.26))
        )[j]
        leading=(
            ((.08,-.80),(.23,-.64)),((.05,-.76),(.16,-.71),(.19,-.61)),
            ((.08,-.85),(.15,-.74),(.20,-.77),(.27,-.63)),
            ((.09,-.86),(.17,-.68),(.24,-.71),(.31,-.61)),
            ((.16,-.68),(.25,-.63)),((.06,-.85),(.15,-.79),(.16,-.70),(.26,-.69))
        )[i]
        pts=[(0,-.78-.018*i),*((d*x,y) for x,y in leading),tip,
             *((d*x,y+.05*b) for x,y in trailing),(0,-.36)]
        p.curve(pts,base,tension=(.85,.18,.69,.8,.28,.05)[i])
        p.curve([(0,-.69),(d*.23,-.56),tip,(d*.25,-.47),(0,-.54)],pale,False)
        eye(p,d*.074,-.645,.030)


def coilworm(p,i,j,b,t,base,dark,pale):
    n=9+j; pts=[]
    for m in range(n):
        f=m/(n-1); arch=sin(pi*f)**(1.0+.45*j)
        x=(f-.5)*(1.04+.19*b)
        y=-.13-arch*(.26+.1*(1-b)+.028*i)-.035*sin(t-4*f)
        if j==1:
            y=-.13-(.06+.29*(1+b))*sin(pi*f)**1.4
        elif j==2:
            y=-.14-.15*(1+sin(2*tau*f-t))*sin(pi*f)
        elif j==3:
            bend=f*1.5*pi-.18*b
            x=-.51+.45*f+.39*sin(bend);y=-.12-.33*(1-cos(bend))+.03*b
        elif j==4:
            x=-.54+.98*f-.24*f**3;y=-.13-(.54+.09*b)*f**2
        pts.append((x,y))
    p.taper(pts,.125,.11,dark,outline=True)
    for n,(x,y) in enumerate(pts):
        r=.076+.049*sin(pi*n/(len(pts)-1))+.02*n/len(pts)
        tone=base if n%3 else dark
        if i in (1,4,5):
            plate={1:((-1,-.2),(-.73,-1.23),(-.05,-.90),(.52,-1.16),(1,0),(.55,.73),(-.63,.65)),
                   4:((-1.12,-.23),(-.62,-.80),(.44,-.91),(1.02,-.31),(.80,.66),(-.69,.67)),
                   5:((-.88,-.56),(-.34,-1.03),(.44,-1.03),(.95,-.48),(.78,.68),(0,.93),(-.85,.54))}[i]
            p.poly([(x+xx*r,y+yy*r) for xx,yy in plate],tone)
        else:
            p.ell(x,y,r,r*(1+.11*(i%3)),tone)
        if i in (1,2,5) and n%2:
            p.poly([(x-r*.5,y-r*.62),(x-.015,y-r*(1.4+.12*j)),(x+r*.52,y-r*.64)],pale)
    eye(p,x+.038,y-.022,.033)


def imp(p,i,j,b,t,base,dark,pale):
    # A long-armed biped on planted, alternating feet, not a floating mascot.
    hip=(.02,(-.34,-.24,-.43,-.29,-.37)[j]-.04*b)
    shoulder=((-.09,.02,-.02,.16,-.055)[j]+.035*b,
              (-.60,-.48,-.68,-.52,-.63)[j]-.045*b)
    for d in (-1,1):
        foot=(d*(.14+.025*j)+.045*b,-.035-.05*max(0,d*b))
        p.taper([hip,(d*.17,-.19),foot],.11,.052,dark,outline=True)
        p.ell(foot[0]+.035,foot[1],.083,.032,pale)
        hand=(d*(.28+.028*j),-.34-.13*d*b)
        p.taper([shoulder,(d*.24,-.52+.08*d*b),hand],.075,.046,base,outline=True)
        p.ell(*hand,.052,.062,dark)
    waist=(.14,.21,.08,.19,.12)[j];sx,sy=shoulder
    p.curve([(sx-.12,sy),(sx+.10,sy-.04),(hip[0]+waist,hip[1]+.03),
             (hip[0]-waist,hip[1]+.05)],base)
    p.c.translate(shoulder[0],shoulder[1])
    hw=(.17,.23,.14,.18,.20)[j]; ear=.04+.025*i+.08*(j==4)
    horns=(
        ((1.38,-.11),(1.54,-.27),(.85,-.20)),((1.36,-.22),(1.27,-.32-ear),(.78,-.19)),
        ((1.39,-.15),(1.62,-.22-ear),(1.18,-.19-ear),(.72,-.18)),
        ((1.54,-.15),(1.41,-.25-ear),(1.07,-.29-ear),(.72,-.18)),
        ((1.59,-.20),(1.39,-.24),(.69,-.19)),
        ((1.24,-.14),(1.24,-.22),(1.55,-.26),(1.36,-.27-ear),(.75,-.18))
    )[i]
    p.curve([(-hw,.035),*((-hw*x,y) for x,y in horns),(.045,-.20),
             *((hw*x,y) for x,y in reversed(horns)),(hw,-.025),(.04,.08)],
            pale,tension=(.86,.34,.68,1,.21,.12)[i])
    for d in (-1,1):eye(p,d*.088,-.055,.046)


SPECIES={"moth":(moth,1.8),"glider":(glider,1.85),"sprite":(sprite,1.4),
         "crawler":(crawler,1.9),"beetle":(beetle,1.65),"hopper":(hopper,1.5),
         "snail":(snail,1.55),"ray":(ray,1.65),"coilworm":(coilworm,1.6),"imp":(imp,1.1)}


def draw_familiar(p,form,i,j,col,t,speed):
    phase=t*speed*(2.9,5.4,2.4,4.2,3.3,1.95)[i]*(1+.055*j)+.43*j
    b=sin(phase)
    dark=mix(shade(col,.50),(37,37,52),.28)
    pale=mix(col,((186,244,226),(255,194,104),(218,231,141),(228,193,248),
                  (255,219,153),(223,246,255))[i],.73)
    SPECIES[form][0](p,i,j,b,phase,col,dark,pale)
