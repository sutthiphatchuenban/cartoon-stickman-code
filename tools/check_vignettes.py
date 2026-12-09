"""Run from the skill root: python -m tools.check_vignettes. No catalog output."""
from hashlib import sha256
from colorsys import rgb_to_hsv

import cairo
import numpy as np

from stickman import acting, characters, portrait
from stickman.core import surf_np
from stickman.ensemble_book import BOOTHS, PARTS
from stickman.vignette_motion import TEMPO, duration


def silhouette(who, t, act=None, **options):
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32,160,160)
    ctx = cairo.Context(surface)
    if act:
        acting.draw(ctx,who,act,80,150,128,t=t,**options)
    else:
        characters.draw(ctx,who,80,150,128,t=t,**options)
    mask = surf_np(surface)[:,:,3]
    ys,xs = np.where(mask>32)
    assert 0<xs.min()<xs.max()<159 and 0<ys.min()<ys.max()<159,(who,act,t)
    return sha256(mask.tobytes()).digest()


def check():
    cast = [k for k in characters.REG if k.startswith("ensemble_")]
    acts = {k for k in acting.REG if k.startswith("vignette_")}
    assert len(cast)==602 and len(acts)==600
    outlines, sequences, profiles = set(),set(),set()
    def profile(k):
        face = portrait.identity(characters.resolve(k)["face_id"])
        return face.eyes,face.brow,face.nose,face.lip,face.cheek
    profiles.update(profile(k) for k in characters.REG if k not in cast)
    for key in cast:
        face = profile(key)
        assert face not in profiles,key
        profiles.add(face)
        mask = silhouette(key,.38)
        assert mask not in outlines and mask!=silhouette(key,.85,view="back",flip=True),key
        outlines.add(mask)

    who = "teen_boy_spiky"
    A = characters.proportions(characters.resolve(who))
    for i,booth in enumerate(BOOTHS):
        company = [characters.resolve("ensemble_"+booth.key+"_"+role) for role,*_ in PARTS]
        hues = {int(rgb_to_hsv(*(v/255 for v in s["top_col"]))[0]*12) for s in company}
        assert len(hues)>=5, f"{booth.key}: cast reads as a single uniform"
        assert any(not s.get("hat") and not s["milliner"] for s in company), booth.key
        for j,(role,_,beat,_) in enumerate(PARTS):
            key = f"vignette_{booth.verb}_{beat}"
            assert key in acts and acting.get(key)[1]==key,key
            assert acting.REG[key].params["demo"]=="ensemble_"+booth.key+"_"+role,key
            pose = characters.POSES[key]
            def sample(t):
                p = pose(t,A,0)
                legs = characters.leg_chains(A,p,0)
                assert any(abs(leg[-1][1]-A["feet"])<1e-8 for leg in legs),key
                return np.array((*p["l"],*p["r"],p["bob"],p["hip_roll"],p["head_rot"],
                                 p["head_dy"],p["wrist_roll"],*(v for leg in legs for pt in leg for v in pt)))
            T = duration(i,j)
            a,b,c,_ = TEMPO[j]
            assert np.allclose(sample(0),sample(T),atol=1e-10),key
            for stop in (0,a,a+b,a+b+c,.76,.82,.91,1):
                assert np.max(abs(sample(T*stop-1e-5)-sample(T*stop+1e-5))) < .0001,key
            trace = np.vstack([sample(t) for t in np.linspace(0,T,121)])
            assert np.isfinite(trace).all() and np.abs(np.diff(trace,axis=0)).max()<.40,key
            assert np.ptp(trace[:,:4],axis=0).max()>.36 and np.ptp(trace[:,9:],axis=0).max()>.08,key
            sequence = tuple(silhouette(who,T*phase,key) for phase in (0,a,a+b,a+b+c,.79))
            assert len(set(sequence))>=4 and sequence not in sequences,key
            sequences.add(sequence)
    print(f"{len(outlines)} distinct cast silhouettes and profiles; {len(sequences)} distinct "
          "body performances with continuous loops and planted support feet.")


if __name__=="__main__":
    check()
