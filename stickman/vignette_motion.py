"""Cyclic stage scores: an entrance, three object contacts, a reaction and a reset."""
import math
from functools import partial

from .ensemble_book import BOOTHS, PARTS


# Two wrist tableaux bracketing the object work. The last three pairs describe
# supporting foot width, torso dip and head angle on entry and recovery.
BLOCKS = (
    ((.6,1.3,-.4,1.2),(-.8,.7,1.1,-.3),(.28,.50),(.08,.02),(-.09,.12)),
    ((.6,.6,1.2,1.0),(-1,.52,.25,.71),(.40,.58),(.04,.13),(.16,-.05)),
    ((-.9,.24,-.27,1.45),(.45,1.4,1.3,.24),(.64,.34),(.20,.01),(-.16,.10)),
    ((.85,1.3,.29,1.55),(.78,.93,-.7,1.23),(.25,.43),(.23,.17),(-.18,.19)),
    ((.45,.94,-.46,.86),(-.8,1.1,1.38,.54),(.40,.46),(.10,.09),(.08,-.06)),
    ((-.53,1.35,.76,1.37),(.95,.50,.40,-.22),(.27,.53),(.02,.16),(-.12,.19)),
    ((-.9,-.35,1.2,-.12),(.75,.42,1.48,.46),(.58,.65),(.03,.05),(-.16,-.02)),
    ((.52,.40,-.33,.54),(-.53,1.52,1.0,1.41),(.68,.58),(.03,.30),(.12,-.12)),
    ((-1.2,.51,1.13,.05),(.71,1.0,-.45,.87),(.58,.34),(.02,.26),(.14,-.17)),
    ((.74,.52,.28,-.48),(.47,.98,1.24,.57),(.29,.50),(.07,.12),(.21,-.12)),
    ((-.3,.98,-.38,.58),(-.95,.36,1.07,-.37),(.30,.64),(.18,.02),(-.10,.22)),
    ((.86,.24,-.50,.36),(-.60,1.0,.62,.44),(.38,.26),(.19,.12),(-.21,.17)),
    ((-1.12,.64,.59,.56),(-1.35,.13,1.32,.19),(.40,.69),(.18,.03),(.13,-.09)),
    ((.32,1.43,.83,1.31),(-1.07,1.03,-.41,1.24),(.58,.30),(.22,.15),(.20,-.19)),
    ((.70,.96,-.54,.87),(-.32,1.13,1.59,.48),(.27,.70),(.10,.08),(-.12,.11)),
    ((1.02,.92,-.65,.88),(-.65,.78,.85,.66),(.22,.46),(.24,.18),(.15,-.15)),
    ((-.62,.53,1.01,1.21),(-.81,1.21,.96,.46),(.48,.52),(.08,.09),(-.19,.18)),
    ((.91,1.02,-.64,.76),(-1.07,.23,1.41,.7),(.50,.68),(.15,.06),(.17,-.20)),
    ((.74,1.29,-.73,1.28),(.86,.61,-.58,.65),(.62,.27),(.17,.14),(-.08,.12)),
    ((-.25,1.48,.36,1.53),(.85,.41,1.18,-.34),(.27,.56),(.16,.02),(.11,-.19)),
)

# Fraction spent getting to the bench, lengths of the two strokes, total seconds.
TEMPO = (
    (.24,.16,.17,3.8),(.18,.14,.12,3.4),(.12,.10,.14,2.7),(.23,.13,.11,4.1),
    (.19,.23,.20,4.8),(.16,.15,.22,3.5),(.17,.12,.17,3.3),(.23,.16,.18,4.5),
    (.14,.12,.14,2.9),(.25,.17,.16,4.4),(.23,.19,.15,4.2),(.18,.14,.18,3.7),
    (.17,.19,.16,4.0),(.27,.19,.16,4.9),(.13,.16,.14,3.0),(.18,.20,.21,4.7),
    (.19,.14,.22,3.9),(.14,.11,.15,2.8),(.22,.15,.16,3.6),(.26,.17,.13,4.3),
)

# Entry dip, recovery dip (fractions of leg length), upper-body pitch at
# those marks, and knee height on the two steps. A bow is not a nod.
WEIGHT = (
    (.16,.35,-.12,.28,.22,.21),(.10,.18,.22,-.27,.14,.12),
    (.30,.06,.34,-.16,.52,.33),(.37,.45,-.29,.34,.23,.18),
    (.15,.19,-.18,.13,.12,.10),(.06,.32,-.14,.28,.28,.30),
    (.03,.12,-.20,.20,.21,.23),(.09,.53,-.30,.35,.19,.14),
    (.08,.43,.28,-.38,.55,.42),(.18,.27,.25,-.30,.23,.17),
    (.33,.05,-.27,.21,.32,.48),(.34,.30,.34,-.27,.22,.18),
    (.30,.09,-.32,.25,.23,.30),(.40,.29,.21,-.35,.27,.33),
    (.12,.28,-.20,.38,.48,.30),(.42,.39,.29,-.23,.16,.13),
    (.16,.22,-.32,.32,.15,.17),(.35,.07,-.38,.31,.52,.45),
    (.25,.42,.25,-.29,.18,.23),(.43,.11,-.25,.25,.25,.32),
)

# Grip angles at contact, stroke apex and release, in the same order as BOOTHS.
GRIPS = (
    (-.14,.33,-.28),(-.48,.06,.22),(-1.08,.12,.88),(.30,-.24,.06),
    (.12,-.76,.24),(-.30,-.72,-.49),(.28,-.43,-.68),(.42,-.49,.21),
    (-.52,.83,-.43),(-.23,.09,.38),(.23,-.33,.16),(.38,-.92,.17),
    (-.10,.22,-.13),(-.23,.02,-.14),(.48,-.27,.64),(-.57,.71,-.48),
    (.07,-.98,.14),(.41,-.49,.21),(.02,-.91,-.61),(-.68,.64,-.49),
    (-.22,.30,-.36),(.44,-.13,-.65),(-.25,.25,-.10),(-.31,.33,-.31),
    (.34,-.14,.51),(-.61,.87,-.34),(.22,-.20,.32),(-.90,-.20,.73),
    (-.67,.43,-.37),(.22,.96,-.24),
)


def duration(i,j):
    a,b,c = BOOTHS[i].strokes
    travel = sum(math.dist(x,y) for x,y in ((a,b),(b,c)))
    return TEMPO[j][3] + .10*travel


def frame(i,j,t,A,ph=0):
    pre,post,width,dip,tilt = BLOCKS[j]
    a,b,c = BOOTHS[i].strokes
    intro,first,second,_ = TEMPO[j]
    u = (t / duration(i,j)) % 1
    stops = (0,intro,intro+first,intro+first+second,.76,.82,1.)
    def key(w,spread,lower,angle,step):
        return (*w,spread,lower,angle,step)
    keys = (key(pre,width[0],dip[0],tilt[0],0),
            key(a,.43,.09,-.04,1), key(b,.50,.035,.075,1),
            key(c,.53,.12,-.065,1), key(post,width[1],dip[1],tilt[1],2),
            key(post,width[1],dip[1],tilt[1],2), key(pre,width[0],dip[0],tilt[0],0))
    k = next(n for n,stop in enumerate(stops[1:]) if u < stop)
    f = (u-stops[k])/(stops[k+1]-stops[k])
    ease = f*f*(3-2*f)
    lx,ly,rx,ry,spread,lower,angle,step = (
        x+(y-x)*ease for x,y in zip(keys[k],keys[k+1]))
    d0,d1,roll0,roll1,knee0,knee1=WEIGHT[j]
    def channel(values):
        return values[k]+(values[k+1]-values[k])*ease
    depth=channel((d0,.10,.045,.18,d1,d1,d0))
    pitch=channel((roll0,.085*(a[2]+a[0]),.13*(b[2]+b[0]),.105*(c[2]+c[0]),roll1,roll1,roll0))
    wrist=channel((roll0,*GRIPS[i],roll1,roll1,roll0))
    # One foot travels at a time; it settles before the other takes the weight.
    # The planted foot stays fixed even during the reverse step into the loop.
    def shift(s):
        if s == -1:
            w = min(1.,step)
            return width[0]+(.69-width[0])*w*w*(3-2*w),knee0*A["leg"]*math.sin(math.pi*w)**2
        w = max(0.,step-1)
        return width[0]+(width[1]-width[0])*w*w*(3-2*w),knee1*A["leg"]*math.sin(math.pi*w)**2
    return dict(l=(-A["sw"]*.95+lx*A["arm"],A["sh"]+ly*A["arm"]),
                r=( A["sw"]*.95+rx*A["arm"],A["sh"]+ry*A["arm"]),
                legs="apart",vignette_feet=(shift(-1),shift(1),spread-.36+depth*.84),
                bob=depth*A["leg"]+.22*lower,hip_roll=pitch,head_rot=angle,wrist_roll=wrist,
                head_dy=.018*math.sin(2*math.pi*u),front_hands=True)


DELIVERY={
    "rehearsal":dict(eye=(.34,.62),mouth="smile",squint=.16),
    "bargain":dict(eye=(-.63,.02),brow="up",mouth="smirk"),
    "hurry":dict(eye=(.88,-.22),brow="worried",mouth="open",sweat=.55),
    "conceal":dict(dart=True,eye=(-.85,.02),squint=.33,mouth="line"),
    "teach":dict(eye=(.59,.48),brow="up",mouth="talk",mouth_amt=.36),
    "retry":dict(eye=(.42,.84),brow="worried",mouth="teeth",squint=.21),
    "announce":dict(eye=(.26,-.46),brow="up",mouth="talk",mouth_amt=.95),
    "unload":dict(eye=(.29,.89),squint=.42,mouth="open",mouth_amt=.38),
    "encore":dict(eye=(-.32,-.22),brow="up",mouth="grin",blush=.35),
    "inspect":dict(eye=(.53,.39),squint=.62,mouth="line"),
    "admire":dict(eye=(.52,-.58),brow="up",mouth="o",mouth_amt=.55),
    "confide":dict(eye=(-.87,-.08),squint=.24,mouth="talk",mouth_amt=.26),
    "welcome":dict(eye=(.65,.02),mouth="smile",blush=.25),
    "fumble":dict(eye=(.12,.64),squint=.76,brow="sad",mouth="o"),
    "deliver":dict(eye=(.76,.22),brow="up",mouth="line"),
    "plead":dict(eye=(-.42,-.50),brow="sad",mouth="frown"),
    "compare":dict(scan=True,eye=(.35,.65),squint=.34,mouth="smirk"),
    "switch":dict(eye=(-.82,.20),brow="up",mouth="grin"),
    "reserve":dict(eye=(.66,.47),brow="angry",mouth="line",squint=.16),
    "discover":dict(eye=(.46,-.39),brow="up",mouth="open",pupil=.73),
}

def install(register, poses):
    for i,booth in enumerate(BOOTHS):
        for j,(role,_,beat,label) in enumerate(PARTS):
            name=f"vignette_{booth.verb}_{beat}"
            if name in poses:
                raise ValueError(f"duplicate stage score: {name}")
            poses[name]=partial(frame,i,j)
            register(name,booth.action+" · "+label,["vignette",booth.key,beat],name,
                     demo=f"ensemble_{booth.key}_{role}",**DELIVERY[beat])
