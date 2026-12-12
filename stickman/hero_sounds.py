"""Original guardian calls: crest mechanisms excited by six different power cores."""
import numpy as np
from .material_audio import texture

TAU = 2 * np.pi

# Root (Hz) and signature intervals (semitones). Each row is a power, each
# column a crest: shuttle, lens, tongue, spring and rotor respectively.
VOICES = (
    ((294,(0,5,7,5)), (440,(7,2,0,9)), (247,(0,2,7,4)), (196,(0,7,2,-5)), (330,(0,4,5,9))),
    ((262,(0,7,3,10)), (392,(0,1,7,12)), (220,(0,3,-2,7)), (147,(0,-5,1,7)), (311,(7,3,0,6))),
    ((330,(0,4,7,2)), (349,(0,7,9,4)), (196,(0,5,2,4)), (220,(0,3,5,-2)), (294,(4,2,7,0))),
    ((277,(0,6,2,7)), (415,(0,7,1,8)), (233,(7,0,3,1)), (165,(0,6,-1,5)), (370,(0,2,8,6))),
    ((208,(0,3,5,-2)), (311,(5,0,1,7)), (175,(0,1,5,3)), (131,(0,-2,-5,1)), (262,(0,5,1,-2))),
    ((392,(0,7,11,4)), (523,(0,12,7,14)), (349,(7,4,9,0)), (262,(0,11,4,7)), (466,(0,2,9,7))),
)

# Relative entrance times and degrees in the team's signature. A negative
# degree is a low pedal, rather than a transposition of the entire call.
SCORES = {
    "single": ("หนึ่งครั้ง", (0,), (0,)),
    "double": ("สองครั้ง", (0,.37), (0,1)),
    "triple": ("สามครั้ง", (0,.20,.49), (0,1,2)),
    "approach": ("ใกล้เข้ามา", (0,.28,.49,.65,.78), (-1,0,2,1,3)),
    "depart": ("ห่างออกไป", (0,.13,.31,.54,.79), (3,1,2,0,-1)),
    "hesitate": ("เว้นลังเล", (0,.11,.58), (1,1,0)),
    "answer": ("รับส่ง", (0,.15,.55,.72), (0,2,1,0)),
    "steady": ("จังหวะสม่ำเสมอ", (0,.19,.38,.57,.76), (0,1,0,2,0)),
    "urgent": ("จังหวะเร่ง", (0,.23,.42,.56,.67,.75,.82), (0,0,1,2,1,2,3)),
    "finish": ("จังหวะจบ", (0,.14,.30,.57), (2,1,3,-1)),
}


def _phase(hz, sr):
    return TAU * np.cumsum(hz) / sr


def _loom(t, u, f, hand):
    # Shuttle crosses two separately damped strings; the pick position
    # suppresses different harmonics on the return stroke.
    x = np.zeros_like(t)
    for onset, interval, gain in ((0,1,1), (.085,1.5,.57)):
        v = np.maximum(0, u-onset)
        p = TAU*f*interval*np.maximum(0, t-onset*(t[-1] if len(t) else 0))
        pick = .24 if hand > 0 else .38
        x += gain * sum(np.sin(k*p)*np.sin(k*np.pi*pick)*np.exp(-(3+k*.8)*v)/k
                        for k in range(1,7)) * np.minimum(1,v*100)
    return x


def _lens(t, u, f, hand):
    # Opposing sweeps meet at a focal point and resolve into a clear fifth.
    spread = .23*(1-u)**2
    a = _phase(f*(1+spread), _sr(t))
    b = _phase(f*(1-spread*.71), _sr(t))
    return ((np.sin(a)+.72*np.sin(b))*(.45+.55*np.sin(np.pi*u)) +
            .35*np.sin(1.5*a)*u) * np.sin(np.pi*u)**.9


def _sr(t):
    return 1/t[1] if len(t)>1 else 48000


def _reed(t, u, f, hand):
    # Breath pressure opens the tongue, then relaxes the vowel and pitch.
    breath = np.sin(np.pi*u)**.68
    p = _phase(f*(1-.09*np.exp(-u*14)+.008*np.sin(31*t)*breath), _sr(t))
    return breath*(np.sin(p)+.42*breath*np.sin(3*p)+
                   .21*np.sin(5*p)*np.exp(-2*u)+.13*np.sin(2*p)*(1-u))


def _coil(t, u, f, hand):
    # A bent spring: pitch rebounds around equilibrium as FM sidebands die away.
    bend = hand*.38*np.cos(17*u)*np.exp(-3.7*u)
    p = _phase(f*(1+bend), _sr(t))
    return (np.sin(p+2.3*np.exp(-5*u)*np.sin(1.43*p)) +
            .28*np.sin(.5*p)) * np.exp(-3*u)


def _vane(t, u, f, hand):
    # Speeding blades chop a pitched airflow; the hub spins at half pitch.
    blade = (.5+.5*np.cos(TAU*(1.9*u+3.4*u*u)))**2
    p = _phase(f*(.74+.34*np.sin(np.pi*u)+.11*hand*u), _sr(t))
    return np.sin(np.pi*u)**.65*((.18+.82*blade)*np.sin(p)+
                                 .23*np.sin(.5*p)+.14*blade*np.sin(3*p))


MECHANISMS = (_loom, _lens, _reed, _coil, _vane)


def _body(power, t, u, f, rng):
    """Core response: moving water, clinker sparks, wood, cavity, sand, ice."""
    p = TAU*f*t
    if power == 0:
        # A low slosh followed by two surfacing bubbles.
        x = .5*np.sin(.49*p+.9*np.sin(5*u))*np.sin(np.pi*u)**2
        for at, ratio in ((.13,1.4),(.39,2.1)):
            v = np.maximum(0,u-at)
            x += np.sin(p*ratio+6*v**2)*np.minimum(v*80,1)*np.exp(-17*v)
        return x
    if power == 1:
        x = .65*np.sin(.51*p)*np.exp(-4*u)
        for at in (.02,.12,.27,.54):
            v = np.maximum(u-at-rng.uniform(0,.025),0)
            x += np.sin(rng.uniform(2,4.7)*p)*np.minimum(1,100*v)*np.exp(-31*v)
        return x
    if power == 2:
        return (np.sin(.68*p)*np.exp(-8*u)+.6*np.sin(2.61*p)*np.exp(-22*u)
                +.35*np.sin(4.06*p)*np.exp(-35*u))
    if power == 3:
        return (.54*np.sin(.75*p)+.43*np.sin(1.502*p))*np.sin(np.pi*u)**1.4
    if power == 4:
        # Granular slide: rounded, overlapping grains, no broadband noise.
        grains = np.zeros_like(t)
        for at in np.linspace(0,.77,9):
            v = np.clip((u-at-rng.uniform(0,.035))/.17,0,1)
            grains += np.sin(rng.uniform(.65,2.3)*p)*np.sin(np.pi*v)**2
        return grains
    return sum(a*np.sin(r*p)*np.exp(-decay*u) for r,a,decay in
               ((1.998,.7,3),(2.018,.55,3.8),(3.72,.47,5),(5.13,.19,11)))


def render(power, crest, action, d, seed, sr):
    rng = np.random.default_rng(seed)
    root, motif = VOICES[power][crest]
    _, times, degrees = SCORES[action]
    out = np.zeros((int(d*sr),2))
    for j,(at,degree) in enumerate(zip(times,degrees)):
        last = j == len(times)-1
        length = (.48,.69,.58,.54,.76)[crest]
        gain, pan, hand = 1-.16*(j%2), .18*(-1)**j, (-1)**j
        if action in ("approach","depart"):
            near = (j if action=="approach" else len(times)-1-j)/(len(times)-1)
            gain, pan, length = .19+.81*near, -.72+1.4*near, length*(.65+.35*near)
        elif action == "hesitate":
            length *= 1.24 if last else .30
            gain *= 1 if last else .52
        elif action == "answer":
            pan = -.65 if j<2 else .65
            hand = 1 if j<2 else -1
            length *= .65 if j<2 else 1.05
        elif action == "urgent":
            length *= .35 if not last else .76
            gain *= .6+.4*j/(len(times)-1)
        elif action == "finish":
            length *= 1.45 if last else .45
            gain *= 1 if last else .65
        elif action == "single":
            length *= 1.42
        start = int(at*len(out))
        n = min(len(out)-start,max(1,int(sr*length)))
        t = np.arange(n)/sr
        u = np.arange(n)/max(1,n-1)
        f = root*2**((motif[degree] if degree>=0 else -5)/12)*rng.uniform(.992,1.008)
        voice = MECHANISMS[crest](t,u,f,hand)
        body = _body(power,t,u,f,rng)
        if action=="finish" and last:
            body += .64*np.sin(TAU*f*.5*t)*np.exp(-2*u)
        contact=texture(rng,n,510,4100)*np.exp(-t/.009)
        x = (voice + .32*body + .24*contact)*gain*np.minimum(1,t/.004)*np.minimum(1,(n-1-np.arange(n))/(.019*sr))
        sweep = np.clip(pan+.17*hand*np.sin(np.pi*u),-.95,.95)
        out[start:start+n,0] += x*np.sqrt(.5*(1-sweep))
        out[start:start+n,1] += x*np.sqrt(.5*(1+sweep))
    if power==3:
        dry = out.copy()
        for delay,g in ((.081,.36),(.163,.19),(.249,.09)):
            k = int(delay*sr)
            if 0<k<len(out):
                out[k:] += g*dry[:-k,::-1]
    end = min(len(out),int(.014*sr))
    if end:
        out[-end:] *= np.linspace(1,0,end)[:,None]
    return out


def register(sound, teams, sr):
    for team,(title,_,power,crest) in teams.items():
        for action,(label,_,_) in SCORES.items():
            @sound(f"{team}_call_{action}",f"สัญญาณ{title} — {label}",
                   ["foley",team+"_call",action],dur=1.65)
            def play(d,seed,_p=power,_c=crest,_a=action,**kw):
                return render(_p,_c,_a,d,seed,sr)
