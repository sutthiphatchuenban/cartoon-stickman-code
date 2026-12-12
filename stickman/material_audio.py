"""Material responses for story foley. Randomness is local to each take."""
import numpy as np
from scipy.signal import butter, sosfilt
from functools import lru_cache

SR=48000
TAU=2*np.pi

@lru_cache(maxsize=128)
def band(lo,hi):
    return butter(2,(lo,hi),btype="bandpass",fs=SR,output="sos")

def texture(rng,n,lo,hi):
    x=sosfilt(band(lo,hi),rng.standard_normal(n))
    return x/max(1e-6,np.std(x))

# Measured in Hz, relative excitation and exponential decay time.
MODES={
    "door": [(146,.54,.064),(227,.68,.049),(391,.53,.034),(643,.39,.028),(921,.17,.018),(1620,.09,.013)],
    "floor": [(89,.41,.073),(153,.46,.056),(258,.22,.035),(521,.15,.024),(1193,.10,.012)],
    "shoe": [(117,.37,.036),(193,.29,.028),(411,.16,.018),(727,.11,.012)],
    "tin": [(583,.31,.046),(934,.28,.054),(1367,.43,.032),(2051,.32,.025),(3253,.19,.022),(5103,.08,.014)],
    "latch": [(620,.25,.019),(1107,.4,.017),(2348,.48,.029),(3917,.3,.013)],
    "rail": [(138,.48,.07),(249,.28,.035),(501,.18,.037),(1481,.22,.089),(3271,.13,.075)],
    "block": [(408,.65,.052),(1062,.33,.025),(2129,.14,.014)],
    "tray": [(237,.46,.104),(523,.41,.16),(772,.27,.081),(1498,.32,.074),(2785,.16,.05)]
}

def hit(kind,rng):
    t=np.arange(int(.6*SR))/SR
    pitch=rng.uniform(.979,1.021)
    if kind=="tin":pitch*=rng.uniform(.8,1.29)
    x=np.zeros_like(t)
    for f,g,d in MODES[kind]:
        x+=g*rng.uniform(.63,1.12)*np.sin(TAU*f*pitch*t+rng.uniform(-.45,.45))*np.exp(-t/d)
    if kind in ("door","floor","shoe","tin"):
        # Diffuse resonances of a panel, excited at a slightly different point per hit.
        metal=kind=="tin"
        x*=.49 if not metal else .36
        for _ in range(14):
            freq=rng.uniform(760,5600) if metal else rng.uniform(120,1420)
            decay=rng.uniform(.009,.047) if metal else rng.uniform(.007,.033)
            x+=.115*np.sin(TAU*freq*t+rng.uniform(0,TAU))*np.exp(-t/decay)
        if kind=="door":
            x+=.29*texture(rng,len(t),122,570)*np.exp(-t/.039)
        if kind=="floor":
            x+=.17*texture(rng,len(t),180,720)*np.exp(-((t-.095)/.025)**2)
    hard=kind in ('latch','tin','tray','rail')
    x+=texture(rng,len(t),370,6200 if hard else 3200)*(.56 if hard else .38)*np.exp(-t/(.004 if hard else .008))
    if kind in ('floor','shoe'):
        x+=texture(rng,len(t),125,1250)*.44*np.exp(-t/.024)
        x+=texture(rng,len(t),680,3900)*.084*np.exp(-((t-.062)/.029)**2)
    return x*np.minimum(1,t/.0007)*np.minimum(1,(.6-t)/.018)

def take(key,d,seed,**kw):
    rng=np.random.default_rng(seed+47)
    out=np.zeros((int(d*SR),2))
    def add(x,at,gain=1,pan=0):
        a=int(at*SR);n=min(len(out)-a,len(x))
        if n>0:out[a:a+n]+=x[:n,None]*gain*np.sqrt([1-pan,1+pan])
    if key.startswith('footstep'):
        single=key=='footstep_wood'
        rate=kw.get('rate',3.6 if key=='footsteps_run' else 1.8)
        if rate<=0:raise ValueError("rate must be positive")
        at=.007 if single else .07
        for i in range(1 if single else int(d*rate*1.2)+1):
            if at>=d-.035:break
            pan=.13*(-1)**i
            kind='floor' if 'wood' in key else 'shoe'
            add(hit(kind,rng),at,rng.uniform(.74,1),pan)
            add(hit('shoe',rng),at+rng.uniform(.055,.096),.41,pan)
            if kind=='shoe':
                for _ in range(19):
                    n=int(SR*rng.uniform(.007,.037))
                    add(texture(rng,n,810,5100)*np.hanning(n),at+rng.uniform(.002,.146),rng.uniform(.015,.093),pan)
            at+=rng.uniform(.94,1.06)/rate
    elif key=='door_knock':
        for i in range(kw.get('n',3)):
            add(hit('door',rng),.012+i*.28+rng.uniform(0,.019),rng.uniform(.7,1))
    elif key in ('door_slam','body_fall','thud'):
        add(hit('floor',rng),.02,1.1)
        if key=='door_slam':
            add(hit('door',rng),.027,1.32)
            add(texture(rng,15600,60,490)*np.exp(-np.arange(15600)/3570),.03,.59)
            add(hit('latch',rng),.033,.62)
            add(hit('latch',rng),.088,.24)
        if key=='body_fall':
            add(hit('shoe',rng),.127,.73,.23)
            add(texture(rng,12000,140,1720)*np.hanning(12000),.05,.12)
    elif key=='water_splash':
        for i in range(106):
            at=.012+rng.exponential(.12)
            n=int(SR*rng.uniform(.012,.092))
            grain=texture(rng,n,220,4200 if i%3 else 1800)
            add(grain*np.hanning(n),at,.21*np.exp(-at*4),rng.uniform(-.58,.58))
        for i in range(64):
            at=rng.uniform(.026,.73)
            add(drop(rng),at,rng.uniform(.02,.20)*np.exp(-at*3),rng.uniform(-.56,.56))
    elif key in ('water_drip','water_drips_loop'):
        at=.004 if key=='water_drip' else .27
        while at<d:
            add(drop(rng),at,rng.uniform(.6,1),rng.uniform(-.18,.18))
            add(drop(rng),at+.057,.18)
            if key=='water_drip':break
            at+=rng.uniform(.78,2.15)
    return out

def drop(rng):
    t=np.arange(5760)/SR
    f=rng.uniform(610,1920)
    phase=TAU*f*(t-.003*(1-np.exp(-t/.012)))
    return (np.sin(phase)*np.exp(-t/.018)+.28*texture(rng,len(t),910,4900)*np.exp(-t/.004))*np.minimum(t/.001,1)

def room(x,tags,loop):
    # Separate left/right early reflections, without feedback or added room noise.
    music='music' in tags or 'score' in tags
    low=26 if music or loop or 'horror' in tags else 44
    y=sosfilt(highpass(low),x,axis=0)
    wet=.045 if music or loop else .135
    out=y.copy()
    for ms,amount in ((7.4,.82),(13.1,.65),(21.7,.48),(33.4,.32),(51.2,.20),(79.4,.1)):
        delay=int(ms*.001*SR)
        if delay<len(y):
            out[delay:]+=wet*amount*y[:-delay,::-1]
    edge=min(len(out)//2,480)
    if edge:
        out[:edge]*=np.minimum(1,np.arange(edge)/24)[:,None]
        out[-edge:]*=np.linspace(1,0,edge)[:,None]
    return out

@lru_cache(maxsize=4)
def highpass(low):
    return butter(2,low,btype='highpass',fs=SR,output='sos')
