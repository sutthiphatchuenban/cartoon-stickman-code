"""Blocking scores for the mission performances. Coordinates are shoulder-relative."""
import math


# left/right wrist (outward, down) in arm bones; torso lean, head tilt, sink, stance.
MARKS = {
    "trace": ((.38,.78),(-.78,.52), .045,.19,.09,"near"),
    "measure": ((.24,-.20),(.85,.18), .02,-.16,.04,"wide"),
    "shade": ((-.80,1.08),(.20,-1.50), -.06,-.12,.08,"trail"),
    "cradle": ((-.95,.92),(-.96,.72), -.03,.18,.12,"near"),
    "welcome": ((1.58,-.63),(1.72,-.34), .01,-.08,-.05,"wide"),
    "gather": ((-.73,.62),(-1.22,.84), .07,.12,.08,"trail"),
    "signal": ((.28,1.38),(.73,-1.62), .06,-.12,-.02,"trail"),
    "hush": ((.32,1.53),(-.77,-.73), -.08,-.19,.13,"near"),
    "coil": ((-.64,.20),(-.85,.58), -.09,.18,.25,"brace"),
    "brace": ((1.17,.54),(.71,-.34), -.09,.08,.20,"brace"),
    "barrier": ((-.88,-.30),(.98,-.84), -.13,-.12,.19,"trail"),
    "offer": ((-.28,.53),(.98,.35), .09,.09,.06,"trail"),
    "pledge": ((.17,1.67),(-.95,.36), -.015,-.09,-.02,"wide"),
    "plant": ((.35,1.30),(.80,1.47), .09,.22,.22,"brace"),
    "shield": ((-.24,-1.37),(-.63,-.74), -.12,.25,.24,"brace"),
    "blind": ((.60,-1.08),(.82,1.08), -.14,-.27,.14,"trail"),
    "listen": ((.13,-1.07),(.22,1.48), -.10,-.27,.09,"near"),
    "peer": ((.35,1.34),(.39,-1.32), .115,.28,.05,"trail"),
    "hug": ((-1.42,.51),(-1.32,.37), -.03,.12,.22,"near"),
    "rub": ((-1.32,.23),(-.43,1.01), .045,-.16,.17,"near"),
    "withdraw": ((-.61,.43),(.49,.74), -.15,.20,.20,"trail"),
    "fall": ((.25,1.69),(.18,1.57), -.06,.30,.29,"near"),
    "lift": ((.88,-1.26),(1.09,-1.16), .025,-.17,-.05,"wide"),
    "float": ((.91,.28),(.44,-.91), .05,-.21,-.03,"near"),
    "probe": ((.16,1.32),(1.65,.18), .09,.15,.13,"trail"),
    "anchor": ((.66,1.28),(-.32,.65), -.09,.11,.22,"brace"),
    "frame": ((.13,-.84),(.62,-.54), .06,-.15,.09,"wide"),
    "point": ((-.49,.94),(1.06,-1.32), .06,-.20,-.03,"trail"),
    "sweep": ((1.59,.42),(-.42,.88), -.08,.19,.19,"wide"),
    "stop": ((.73,-.84),(1.48,-.17), -.09,-.08,.12,"brace"),
}

# Read each row left to right: ten different discoveries made mid-action, in MOODS order.
MOODS = "decipher reunited outnumbered uplift vow dazzled eavesdrop chill betrayed wonder".split()
SCORES = {
    "wave": "trace welcome stop signal pledge blind listen hug withdraw float",
    "wai": "cradle gather brace offer pledge shield hush rub fall lift",
    "bow": "measure gather anchor welcome plant shade peer hug fall float",
    "walk": "trace signal barrier offer pledge blind listen rub withdraw point",
    "run": "peer welcome brace signal plant shield hush coil fall lift",
    "sit": "measure welcome stop offer pledge shade listen hug fall frame",
    "sit_floor": "trace gather coil lift pledge shield hush rub withdraw float",
    "read": "probe welcome barrier offer pledge blind peer hug fall frame",
    "offer": "measure gather withdraw lift plant shield hush rub fall float",
    "chin_think": "trace signal coil offer pledge shade listen hug withdraw point",
    "scratch_head": "measure welcome brace signal anchor blind hush rub fall frame",
    "hands_hips": "probe gather stop welcome pledge shade peer hug withdraw lift",
    "jump_joy": "frame welcome barrier signal pledge blind listen coil fall float",
    "clap": "measure gather brace lift pledge shield hush rub withdraw frame",
    "point_up": "trace welcome stop point plant shade listen hug fall lift",
    "salute": "peer signal barrier offer pledge blind hush rub withdraw float",
    "slump": "cradle gather coil lift anchor shade listen hug fall frame",
    "kneel": "probe gather brace offer plant shield peer rub withdraw float",
    "reach_forward": "measure welcome stop lift pledge blind listen coil fall frame",
    "listen": "trace signal barrier offer anchor shade hush hug withdraw point",
    "beckon": "probe gather brace welcome pledge shield peer rub fall lift",
    "shrug": "measure welcome withdraw offer plant blind listen hug fall float",
    "guard": "trace gather barrier signal pledge shield hush coil withdraw frame",
    "reach_up": "frame welcome brace lift plant blind listen hug fall point",
    "push": "probe gather stop sweep anchor shield peer rub withdraw float",
    "stretch": "measure welcome barrier signal pledge blind hush hug fall lift",
    "squat": "trace gather coil offer plant shade listen rub withdraw frame",
    "carry_box": "cradle welcome brace lift pledge shield peer hug fall float",
    "whisper": "trace gather stop signal anchor blind hush rub withdraw point",
    "look_around": "peer welcome barrier offer pledge shade listen coil fall frame",
}

# Period, anticipation, attack, hold, release; second hand follows (negative = leads).
CUES = ((3.4,.15,.53,.73,.96,.08), (2.65,.14,.34,.64,.92,.06),
        (2.1,.10,.20,.59,.90,-.055), (2.8,.14,.40,.65,.95,-.09),
        (3.4,.18,.39,.79,.98,-.12), (2.55,.09,.17,.53,.95,.055),
        (3.2,.11,.33,.79,.97,.12), (2.3,.12,.30,.68,.94,-.06),
        (3.65,.20,.31,.74,.98,.12), (3.4,.12,.56,.78,.98,-.08))

# How far each wrist may leave its original task, and the arc of its travel.
# The reading hand keeps the page; the waving hand keeps its high silhouette.
PATHS = {
    "wave": (1,.44,-.38), "wai": (.62,.83,.14), "bow": (.51,.84,.29),
    "walk": (.89,.74,.22), "run": (.61,.90,-.27), "sit": (.92,.72,.24),
    "sit_floor": (.78,.96,-.24), "read": (.27,1,-.28), "offer": (.45,.83,-.30),
    "chin_think": (.95,.45,.25), "scratch_head": (.90,.54,-.34),
    "hands_hips": (.46,.98,.29), "jump_joy": (.75,.64,-.42),
    "clap": (.77,.73,-.18), "point_up": (.98,.34,-.36), "salute": (.95,.38,-.31),
    "slump": (.57,.94,.33), "kneel": (.83,.95,-.23),
    "reach_forward": (.91,.55,.31), "listen": (.96,.46,-.32),
    "beckon": (.92,.57,-.36), "shrug": (.75,.92,-.27),
    "guard": (.52,.84,.25), "reach_up": (.61,.85,-.37), "push": (.74,.50,.30),
    "stretch": (.82,.59,-.40), "squat": (.94,.67,.24),
    "carry_box": (.32,.69,-.21), "whisper": (.96,.37,-.31),
    "look_around": (.81,1,-.36),
}


def ease(v):
    v = min(1., max(0., v))
    return v*v*(3.-2.*v)


def envelope(u, a, b, c, d):
    return ease((u-a)/(b-a)) * (1.-ease((u-c)/(d-c)))


def stage(base, action, mood):
    n = MOODS.index(mood)
    mark = MARKS[SCORES[action].split()[n]]
    path = PATHS[action]
    period, a, b, c, d, lag = CUES[n]

    def perform(t, A, ph):
        body = dict(base(t, A, ph))
        # Enter already in the first beat rather than flashing an identical thumbnail.
        u = (t / period + .21) % 1.
        w = envelope(u, a,b,c,d)
        anticipate = envelope(u, 0,a*.6,a,b)
        breath = math.sin(2*math.pi*u)
        for i, side in enumerate(("l","r")):
            sg = 2*i-1
            x,y = body[side]
            mx,my = mark[i]
            v = envelope((u-(lag if i else 0))%1.,a,b,c,d)
            tx = sg*(A["sw"]+A["arm"]*mx)
            ty = A["sh"]+A["arm"]*my
            if mood == "chill":
                tx += .045*math.sin(38*t+i)
            if mood == "decipher" and i:
                ty += .10*math.sin(2*math.pi*(3*u))
            arc = math.sin(math.pi*v)*path[2]*A["arm"]
            body[side] = (x+(tx-x)*v*path[i]-sg*.12*anticipate+sg*arc*.52,
                          y+(ty-y)*v*path[i]+.10*anticipate+.023*breath*v+arc)
            if v > 0 or anticipate > 0:
                body.pop("el_"+side,None)
        body["lean"] = body.get("lean",0)*(1-w)+mark[2]*(w-.28*anticipate)
        body["head_rot"] = body.get("head_rot",0)*(1-w)+mark[3]*w
        sink = min(0.,mark[4]) if body.get("airborne") else mark[4]
        body["bob"] = body.get("bob",0)+sink*w+.04*anticipate
        if body.get("legs","stand") in ("apart","together","stand"):
            body["blocking"] = (mark[5],w)
        return body
    return perform
