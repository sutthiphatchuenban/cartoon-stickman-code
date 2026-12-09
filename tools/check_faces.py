"""Run from the skill root: python -m tools.check_faces."""
import cairo
import numpy as np
from PIL import Image
from stickman import characters
from stickman.core import Look, surf_np


def head(key, look, view="front"):
    surface=cairo.ImageSurface(cairo.FORMAT_ARGB32,100,100)
    c=cairo.Context(surface);c.translate(50,50);c.scale(41,41)
    cast=characters.resolve(key)
    spec=dict(face_id=cast["face_id"],skin=cast["skin"],age="adult",hair="none")
    characters.draw_head(c,characters.CharacterPen(c,ol=.028),spec,look,view)
    return surf_np(surface).copy()


def check():
    faces=set()
    first=next(iter(characters.REG))
    back=head(first,Look(),"back")
    for key in characters.REG:
        neutral=head(key,Look())
        assert np.all(neutral[30:38,44:56,:3]==255),f"Daylight forehead is not white: {key}"
        assert np.array_equal(neutral[:,:,3],back[:,:,3]),f"Head outline changed: {key}"
        assert np.array_equal(head(key,Look(),"back"),back),f"Visible features from behind: {key}"
        grey=Image.fromarray(neutral[42:84,22:79,:3].mean(axis=2).astype("uint8"))
        thumb=grey.resize((32,24),Image.Resampling.LANCZOS).tobytes()
        assert thumb not in faces,f"Same neutral face: {key}"
        faces.add(thumb)
        blink=head(key,Look(blink=1))
        assert np.any(neutral[46:66,20:80]!=blink[46:66,20:80]),f"No blink: {key}"
        mouth=lambda t: head(key,Look(t=t,mouth="talk",mouth_amt=1))[69:90,34:66]
        assert np.any(mouth(0)!=mouth(.14)),f"Speech articulation frozen: {key}"
    print(f"{len(faces)} distinct neutral faces; identical outlines and back views; blink and speech pass.")


if __name__=="__main__":
    check()
