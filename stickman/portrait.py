"""Neutral facial anatomy. A Look animates these landmarks; it does not select them."""
from dataclasses import dataclass
from functools import lru_cache
from hashlib import blake2b

from .core import mix


# span, height, corner tilt, upper and lower arc, iris width
EYES = (
    (1.03,1.28,-.04,1.26,1.24,.65), (.99,.81,-.22,.79,.76,.57),
    (1.18,.92,.22,.93,.95,.52), (.82,1.39,.06,1.36,1.17,.77),
    (1.20,.78,-.03,.59,.65,.53), (.98,1.08,-.28,1.51,.71,.64),
    (1.11,.98,.12,.78,1.30,.60),
)


@dataclass(frozen=True)
class Face:
    eyes: tuple
    spacing: float
    eye_y: float
    brow: int
    brow_weight: float
    nose: int
    nose_width: float
    nose_height: float
    mouth_width: float
    mouth_y: float
    lip: int
    cheek: int


@lru_cache(maxsize=1024)
def identity(key):
    b=blake2b(key.encode("utf-8"),digest_size=16).digest()
    e,brow,nose=b[1]%len(EYES),b[2]%5,b[3]%7
    if key=="chibi_blazer_host":
        e,brow,nose=0,2,0
    return Face(EYES[e],.265+.20*b[4]/255,.095+.15*b[5]/255,
                brow,.72+1.05*b[6]/255,nose,.83+.48*b[7]/255,.80+.39*b[8]/255,
                .108+.175*b[9]/255,.575+.118*b[10]/255,b[11]%5,b[12]%9)


def cheeks(p,f,skin):
    tone=mix(skin,(105,66,56),.55)
    if f.cheek in (1,2):
        for side in (-1,1):
            for dx,dy in ((.02,.01),(.09,-.02),(.12,.05),(-.04,.04)):
                p.circ(side*(.48+dx),.40+dy,.016 if f.cheek==1 else .024,tone,False)
    elif f.cheek==3:p.circ(-.36,.54,.030,tone,False)
    elif f.cheek==4:
        for side in (-1,1):
            p.line([(side*.41,.52),(side*.46,.55),(side*.47,.58)],tone,.016,smooth_=True)


def nose(c,p,f,skin):
    c.save();c.translate(0,.27);c.scale(f.nose_width,f.nose_height)
    mid=mix(skin,(124,78,66),.43);edge=mix(skin,(83,58,56),.66)
    if f.nose==0:  # small button, two short wings
        p.ell(0,.13,.099,.071,mid,False,shade=.5)
        p.line([(-.059,.17),(-.030,.177)],edge,.016)
    elif f.nose==1:  # straight high bridge
        p.poly([(-.018,-.12),(.025,-.11),(.112,.147),(.037,.210),(-.084,.177)],mid,False)
        p.line([(-.084,.177),(.024,.20),(.088,.171)],edge,.021)
    elif f.nose==2:  # wide, low bridge
        p.curve([(-.153,.146),(-.10,.086),(-.043,.104),(0,.057),(.084,.083),(.154,.136),(.105,.177),(-.084,.186)],mid,False)
        for d in (-1,1):p.ell(d*.094,.153,.029,.015,edge,False)
    elif f.nose==3:  # upturned tip
        p.curve([(-.085,.129),(-.012,.077),(.062,.066),(.111,.117),(.073,.168),(-.027,.192)],mid,False)
        p.line([(-.047,.17),(.005,.15),(.067,.162)],edge,.022)
    elif f.nose==4:  # long, curved bridge and projecting tip
        p.curve([(-.04,-.118),(.026,-.058),(.086,.048),(.152,.136),(.113,.213),(.027,.222),(.003,.166),(-.060,.147)],mid,False)
        p.line([(-.047,.154),(.012,.158),(.042,.194)],edge,.019)
    elif f.nose==5:  # short wedge
        p.poly([(-.010,-.014),(.126,.133),(-.098,.159)],mid,False)
        p.line([(-.082,.159),(.10,.137)],edge,.020)
    else:  # soft bulb with a narrower stem
        p.curve([(-.027,-.054),(.037,-.048),(.074,.069),(.129,.133),(.107,.20),(0,.223),(-.092,.180),(-.086,.118),(-.037,.066)],mid,False)
        p.line([(-.055,.186),(-.016,.205),(.064,.197)],edge,.018,smooth_=True)
    c.restore()
