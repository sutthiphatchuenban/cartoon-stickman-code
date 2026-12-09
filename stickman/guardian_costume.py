"""Layered field costumes: back silhouette, team mechanism, and working hand tool."""
import math
from .core import mix, shade
from .hero_pack import TEAMS


PROFILES = ( # torso, leg, shoulder, arm
    (.96,1.20,.88,1.13), (1.12,.77,1.17,.92), (1.08,1.14,.91,1.21),
    (.88,1.08,.88,1.13), (.94,1.23,1.07,1.05), (1.13,.91,1.13,.99),
)

# Wrist marks in shoulder-relative arm bones: left outward/down, right outward/down.
STATIONS = {
    "warden": (.56,.77,.81,.41,"apart"), "runner": (.71,1.32,.37,-.35,"walk"),
    "seer": (.56,-.92,.93,.35,"together"), "pilot": (1.55,.14,1.34,.04,"apart"),
    "mender": (-.62,.65,.64,.92,"stand"), "scout": (.26,-1.34,1.14,.73,"walk"),
    "keeper": (-.82,.83,.68,.34,"apart"), "diver": (.82,-.37,.91,1.05,"apart"),
    "caller": (1.46,-.56,.44,-.68,"stand"), "weaver": (1.22,.95,.94,-.68,"apart"),
    "stitch": (1.13,.77,1.09,-.26,"apart"),
}


def fit(A, s):
    family = TEAMS[s["power_core"]][2]
    torso,leg,shoulder,arm = PROFILES[family]
    A["hem"] *= torso
    A["leg"] *= leg
    A["sw"] *= shoulder
    A["wid"] *= shoulder
    A["arm"] *= arm


def ready(A,s,t,ph):
    _,_,i,j = TEAMS[s["power_core"]]
    lx,ly,rx,ry,legs = STATIONS[s["station"]]
    a = t*(1.55,3.8,1.23,2.7,1.88,1.06)[i]+j*.47
    wave, beat = math.sin(a),math.cos(a)
    if i == 0: lx += .21*wave; ry -= .27*wave
    elif i == 1: ly += .20*max(0.,beat)**4; rx += .14*beat
    elif i == 2: lx += .20*wave; ry -= .20*beat
    elif i == 3: ly -= .22*math.sin(2*a); ry -= .21*beat
    elif i == 4: rx += .22*wave; ly -= .20*beat
    else: ly -= .13*beat; rx += .12*beat
    return dict(l=(-A["sw"]-lx*A["arm"],A["sh"]+ly*A["arm"]),
                r=(A["sw"]+rx*A["arm"],A["sh"]+ry*A["arm"]),
                legs=legs, stride=.7, bend=(1,-1), lean=(.04,-.03,.02,.025,.065,-.025)[i]*beat,
                head_rot=.055*wave, bob=.035*beat)


def hardware(P, j, x,y, col,t):
    """Five operating mechanisms: shuttle frame, optics, reed bank, winch, rotor."""
    dark = shade(col,.52); brass = (226,190,126); glass = (157,222,217)
    if j == 0:
        P.rect(x-.26,y-.38,.52,.76,dark,r=.07)
        for dx in (-.16,-.05,.05,.16): P.line([(x+dx,y-.30),(x+dx,y+.30)],brass,.032)
        h = y+.17*math.sin(t*2)
        P.poly([(x-.32,h),(x+.18,h-.08),(x+.30,h),(x-.17,h+.08)],col)
    elif j == 1:
        P.poly([(x-.31,y+.31),(x-.36,y+.13),(x+.14,y-.42),(x+.40,y-.17)],dark)
        P.circ(x+.08,y-.11,.28,brass); P.circ(x+.08,y-.11,.21,glass)
        P.line([(x-.03,y-.12),(x+.10,y-.24)],(245,253,230),.045)
    elif j == 2:
        for n in range(4):
            xx = x-.24+n*.145; top = y-.48+n*.13
            P.rect(xx,top,.14,y+.32-top,brass,r=.04)
            P.ell(xx+.07,top+.035,.052,.025,dark,False)
        P.rect(x-.29,y+.12,.64,.09,dark)
    elif j == 3:
        P.rect(x-.21,y-.39,.42,.76,dark,r=.07)
        for n in range(5): P.ell(x,y-.22+.11*n,.30,.087,brass)
        P.line([(x+.14,y+.24),(x+.35,y+.31),(x+.35,y+.46)],dark,.071)
    else:
        P.circ(x,y,.34,dark)
        for n in range(3):
            a=t*1.35+n*math.tau/3
            pts=[(x+r*math.cos(a+b),y+r*math.sin(a+b)) for r,b in ((.05,0),(.46,0),(.40,.50),(.14,.83))]
            P.poly(pts,brass)
        P.circ(x,y,.087,glass)


def rig(ctx,P,A,s,t):
    _,col,i,j = TEAMS[s["power_core"]]
    dark,lit = shade(col,.56),mix(col,(254,239,195),.53)
    role=s["station"]; sh=A["sh"]; hem=A["hem"]
    if role == "stitch":
        # A travelling loom: the spool pays out a loose selvage to a high bobbin.
        P.line([(-.52,hem-.26),(-1.28,sh+.76),(-1.31,sh-.57)],dark,.10)
        for n in range(6):
            P.ell(-1.31,sh-.44+n*.13,.18,.094,lit if n%2 else col)
        P.line([(-1.46,sh-.36),(-1.62,sh+.18),(-1.54,sh+.83),(-.98,hem-.15)],(245,188,102),.041, smooth_=True)
        hardware(P,j,-.94,hem-.24,col,t)
        return
    ctx.save(); ctx.translate(0,sh)
    span={"pilot":1.16,"runner":.82,"diver":.90,"keeper":1.06,"stitch":.76}.get(role,1.)
    ctx.scale(span,1)
    sway=.09*math.sin(t*1.9+j*.63)
    for sign in (-1,1):
        ctx.save(); ctx.scale(sign,1)
        if i == 0: # articulated ray fins with three radiating ribs
            tip=1.77+sway*sign
            P.curve([(.37,.04),(.89,-.30),(tip,-.62),(1.54,.18),(1.25,.84),(.79,1.35),(.45,.87)],col)
            for dx,dy in ((tip,-.56),(1.48,.26),(1.20,.83)):
                P.line([(.53,.69),(.78,.28),(dx,dy)],lit,.039)
        elif i == 1: # twin chimney stacks and glowing vents over a bellows
            ctx.rotate(.26)
            ctx.translate(.28,-.10)
            P.rect(.54,-.74,.44,1.97,dark,r=.10)
            P.poly([(.50,-.76),(1.02,-.76),(.93,-.50),(.58,-.50)],lit)
            for n in range(3): P.rect(.62,-.41+n*.21,.28,.072,(238,156,83),r=.02)
            for n in range(3): P.ell(.70,.56+n*.19,.39,.17,col)
        elif i == 2: # branching espalier, leaf pairs sit at the ends of twigs
            stem=[(.44,1.46),(.82,.83),(1.04,.13),(1.26,-.59+sway)]
            P.line(stem,dark,.15)
            for x,y,dx,dy in ((.88,.67,.62,-.20),(1.02,.16,.52,-.30),(1.22,-.48,.16,-.60)):
                P.curve([(x,y),(x+.13,y-.24),(x+dx,y+dy),(x+dx*.84,y+dy+.20),(x+.16,y+.10)],col)
                P.line([(x,y),(x+dx*.92,y+dy+.03)],lit,.033)
        elif i == 3: # flared acoustic horns on bent brass necks
            for n in range(2):
                yy=-.45+n*.85
                P.line([(.46,yy+.67),(.81,yy+.52),(1.04,yy+.18)],dark,.115)
                P.poly([(.90,yy+.24),(1.15,yy+.24),(1.60,yy-.08),(1.34,yy-.42)],col)
                P.ell(1.47,yy-.26,.20,.23,lit); P.ell(1.49,yy-.26,.12,.15,dark)
        elif i == 4: # asymmetrical lateen sail and rolled counterweight
            if sign < 0:
                tip=-1.38+sway
                P.poly([(.49,1.41),(.84,tip),(1.88,.71)],lit)
                P.line([(.49,1.48),(.84,tip)],dark,.11)
                P.line([(.61,.67),(1.40,.01)],col,.065)
                P.line([(.54,1.15),(1.65,.45)],col,.065)
            else:
                P.rect(.45,.22,.71,1.10,dark,r=.22)
                for yy in (.47,.99): P.rect(.43,yy,.74,.12,lit)
        else: # stepped, faceted cryo-crystals
            for x,y,dx,dy in ((.47,1.32,.85,-2.16),(.60,1.39,1.13,-1.47),(.55,1.52,1.02,-.64)):
                tip=(x+dx,y+dy)
                P.poly([(x,y),(x+dx*.45-.09,y+dy*.57),tip,(x+dx*.72+.14,y+dy*.50),(x+.18,y+.04)],col)
                P.line([(x+.08,y),(x+dx*.64,y+dy*.55),tip],lit,.052)
        ctx.restore()
    ctx.restore()
    # The team mechanism is belt-mounted, not a second floating badge.
    P.line([(-A["sw"]*.54,sh+.30),(-.85,hem-.21)],dark,.16)
    hardware(P,j,-.94,hem-.24,col,t)


def implement(ctx,P,role,team,t,hand):
    """Bottom grip at the wrist. Equipment is stowed when a story supplies a prop."""
    col=TEAMS[team][1]; dark=shade(col,.52); light=mix(col,(255,239,200),.62)
    brass=(221,179,107)
    ctx.save();ctx.translate(*hand)
    if role=="warden": # scalloped forearm shield
        P.poly([(-.18,-.34),(.17,-.50),(.52,-.32),(.47,.13),(.19,.46),(-.14,.19)],col)
        P.line([(.16,-.37),(.19,.29)],light,.07)
    elif role=="runner":
        P.poly([(-.07,.15),(.07,.18),(.37,-.54),(.20,-.61)],dark)
        for n in range(3): P.line([(.14+n*.04,-.24-n*.09),(.27+n*.04,-.18-n*.09)],light,.06)
    elif role=="seer":
        P.line([(0,.13),(.18,-.35)],brass,.07); P.circ(.21,-.51,.27,dark)
        P.circ(.21,-.51,.20,light); P.circ(.15,-.56,.061,(250,246,217))
    elif role=="pilot":
        P.line([(-.08,.07),(.16,-.12),(.39,.02),(.58,-.17)],dark,.105)
        P.ell(.59,-.19,.12,.075,brass)
    elif role=="mender":
        P.line([(-.09,.12),(.33,-.40)],dark,.13)
        P.poly([(.18,-.36),(.19,-.61),(.31,-.67),(.31,-.50),(.47,-.45),(.55,-.56),(.56,-.38),(.39,-.27)],brass)
    elif role=="scout":
        P.line([(0,.16),(.12,-.78)],dark,.072)
        P.poly([(.12,-.78),(.63,-.69),(.45,-.58),(.62,-.43),(.09,-.49)],light)
    elif role=="keeper":
        P.line([(-.15,.88),(.22,-.94)],dark,.10)
        P.poly([(.22,-1.21),(.43,-.92),(.21,-.70),(.01,-.96)],brass)
        P.circ(.22,-.96,.084,col)
    elif role=="diver":
        P.line([(0,.09),(.14,-.16)],dark,.095)
        P.rect(.06,-.31,.45,.28,brass,r=.075); P.ell(.50,-.18,.075,.16,light)
    elif role=="caller":
        P.poly([(-.05,-.08),(.20,-.15),(.66,-.42),(.76,.11),(.18,.05),(-.04,.05)],brass)
        P.ell(.71,-.15,.085,.27,dark)
    elif role=="weaver":
        P.poly([(-.13,.18),(.18,-.32),(.49,-.46),(.41,-.11),(.05,.20)],brass)
        P.line([(.06,.07),(.33,-.22)],col,.07)
    else: # stitch's swinging light cage
        ctx.rotate(.13*math.sin(t*2))
        P.line([(0,0),(.19,.12),(.24,.23)],dark,.055)
        P.poly([(-.05,.25),(.23,.12),(.52,.25),(.43,.69),(.04,.69)],brass)
        P.poly([(.02,.31),(.43,.31),(.36,.60),(.10,.60)],(255,215,119))
        P.line([(.22,.26),(.22,.64)],dark,.035)
    ctx.restore()
