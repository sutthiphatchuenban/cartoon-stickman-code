"""Short, spatially local sources shared by the story sound banks."""
import math
from .material_audio import texture
import numpy as np

TAU = 2 * math.pi


class Stage:
    def __init__(self, d, sr, seed):
        self.out = np.zeros((int(d * sr), 2), dtype=np.float32)
        self.sr = sr
        self.rng = np.random.default_rng(seed)

    def emit(self, voice, at, length, hz, gain, pan):
        start = int(at * self.sr)
        n = min(max(1, int(length * self.sr)), len(self.out) - start)
        if n <= 0 or gain == 0:
            return
        t = np.arange(n) / self.sr
        u = t / length
        p = TAU * hz * t
        r = self.rng
        sin, exp = np.sin, np.exp
        arch = np.maximum(0, sin(np.pi * u))
        if voice == "bow":
            q = p + .23 * sin(31*t)
            x = arch**.65 * (sin(q) + .36*sin(2*q) + .21*sin(3*q+.06*sin(48*t)))
        elif voice == "pipe":
            q = p - 1.5*(1-exp(-19*t)) + .15*sin(27*t)
            x = arch**.55 * (sin(q) + .29*arch*sin(3*q))
        elif voice == "choir":
            x = arch * (sin(p+.5*sin(p*2)) + .55*sin(1.004*p+.8*sin(p*3)))
        elif voice == "tine":
            x = exp(-3*u)*sin(p + 2.8*exp(-9*u)*sin(2.01*p))
        elif voice == "harp":
            x = sum(a*exp(-(2+k)*u)*sin(k*p) for k,a in ((1,1),(2,.5),(3,.24),(5,-.17)))
        elif voice == "reed":
            q = p + .19*sin(33*t) - .55*exp(-42*t)
            x = arch**.6 * np.tanh(1.8*(sin(q)+.29*sin(2*q)))
        elif voice == "bell":
            x = sum(a*exp(-b*u)*sin(k*p) for k,a,b in ((1,.8,2),(2.71,.42,4),(4.13,.27,6),(5.4,.15,9)))
        elif voice == "skin":
            q = p + TAU*hz*.003*(1-exp(-45*t))
            x = exp(-5*u)*(sin(q)+.31*exp(-8*u)*sin(1.62*q))
        elif voice == "wood":
            x = exp(-7*u)*sin(p) + .6*exp(-18*u)*sin(2.86*p) + .24*exp(-32*u)*sin(4.2*p)
        elif voice in ("brush", "paper", "grit", "cloth"):
            # Interpolate *low-rate* random contact pressure; never a broadband bed.
            rate, ridges = {"brush": (2.1,9), "paper": (3.4,6), "grit": (1.7,17), "cloth": (.9,3)}[voice]
            phase = t*min(4200, hz*rate)
            knots = r.uniform(-1,1,int(phase[-1])+2)
            rough = np.interp(phase,np.arange(len(knots)),knots)
            comb = (.5+.5*sin(TAU*ridges*u+.55*sin(19*u)))**(4 if voice=="grit" else 2)
            x = arch * rough * (.16+1.5*comb)
        elif voice == "ratchet":
            teeth = np.mod((8*u+9*u*u),1)
            x = exp(-8*teeth) * arch**.45 * (sin(p)+.5*sin(2.5*p))
        elif voice == "motor":
            q = p * (.98+.026*u) + .08*sin(44*t)
            x = arch**.55 * (.68*sin(q)+.38*sin(2*q)+.25*sin(5*q))*(.8+.2*sin(q/5))
        elif voice == "rub":
            q = p + .24*sin(TAU*(6*t+2*u*u))
            x = arch*(sin(q)+.35*sin(3*q))*(.7+.3*sin(47*u))
        elif voice == "spring":
            q = p + 2.8*exp(-2.8*u)*sin(47*u)
            x = exp(-3*u)*(sin(q)+.5*sin(2.37*q))
        elif voice == "bubble":
            x = exp(-6*u)*sin(p*(.6+1.3*u))
        elif voice == "call":
            q = p*(.8+.37*u) + 2.1*sin(8*u)
            x = arch*(sin(q)+.23*sin(2*q))*(.68+.32*sin(17*u))
        elif voice == "wheel":
            q = p*(1.12-.24*u)
            x = arch * (.5*sin(q)+.32*sin(q*2.013)+.17*sin(q*5))*(.25+.75*sin(q/8)**4)
        elif voice == "hum":
            x = arch**.5*(sin(p)+.35*sin(1.013*p)+.19*sin(3*p))*(.8+.2*sin(8*t))
        elif voice == "snap":
            x = exp(-17*u)*(sin(p*(1.4-.7*u))+.8*sin(p*2.81)+.4*sin(p*4.33))
        else:
            raise KeyError(voice)
        if voice in ("wood","skin","snap","ratchet"):
            contact=texture(r,n,280,3900)
            if voice=="ratchet":
                x=.29*x+.72*contact*exp(-11*teeth)*arch
            else:
                x=.64*x+.52*contact*exp(-t/.011)
        elif voice in ("rub","wheel","motor"):
            friction=texture(r,n,130,1150 if voice=="rub" else 640)
            x=.28*x+.34*friction*arch
        edge = np.minimum(1, (t + .5/self.sr)/min(.004,length*.18))
        edge *= np.minimum(1, (length-t)/min(.025,length*.25))
        x *= edge*gain
        dst = self.out[start:start+n]
        dst[:,0] += x*math.sqrt((1-pan)*.5)
        dst[:,1] += x*math.sqrt((1+pan)*.5)

    def finish(self):
        n = min(int(.012*self.sr),len(self.out)//4)
        if n:
            self.out[-n:] *= np.linspace(1,0,n)[:,None]
        return self.out
