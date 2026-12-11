"""Mapped-set regression: run with the skill Python and -m stickman.mapped_check.
All frame buffers live in RAM. No catalog inputs, generated metadata or proof images.
"""
import hashlib
from math import hypot
import cairo
import numpy as np

from . import characters, locations
from .mapped_plans import Plan, VIEWS
from .mapped_sites import sites


def buffer():
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, 384, 160)
    c = cairo.Context(surface); c.scale(.2,.2)
    return surface,c


def pixels(surface):
    surface.flush()
    return np.frombuffer(surface.get_data(),dtype=np.uint8).reshape(160,384,4)


def distance(pt,a,b):
    dx,dz = b[0]-a[0], b[1]-a[1]
    t = min(1,max(0,((pt[0]-a[0])*dx+(pt[1]-a[1])*dz)/(dx*dx+dz*dz)))
    return hypot(pt[0]-a[0]-t*dx,pt[1]-a[1]-t*dz)


def check():
    plans = [Plan(row) for row in sites()]
    assert len(plans)==len({p.layout for p in plans})==323
    assert len(locations.LAYOUTS)==500 and len(locations.REG)==5000
    images = set(); blocked = []
    for p in plans:
        assert all(locations.exists(p.layout+'_'+m) for m in locations.MOODS)
        loc = locations.get(p.layout+'_day'); assert loc.angle_kit == tuple(VIEWS)
        s = p.survey
        for name,pt in p.marks.items():
            # A 70 cm diameter actor must be able to walk from meeting to either mark.
            for i in range(21):
                pos = (pt[0]*i/20,pt[1]*i/20)
                assert any(distance(pos,a,b)+.35<=w/2 for a,b,w in p.lanes()), (p.layout,name,pos)
                for (x,z),w,d in ((s.landmark,3.8,2.4),(s.station,3.2,3.4),(s.marker,2.8,2.8)):
                    assert hypot(max(abs(pos[0]-x)-w/2,0),max(abs(pos[1]-z)-d/2,0))>=.35,(p.layout,name)
        for angle in loc.angle_kit:
            back,front = loc.layers_for(angle)
            surf,c = buffer(); back.draw_fn(c)
            fg,fc = buffer(); front.draw_fn(fc); alpha = pixels(fg)[:,:,3]
            c.save(); c.identity_matrix(); c.set_source_surface(fg); c.paint(); c.restore()
            signature = hashlib.sha256(pixels(surf)[:,:,:3].tobytes()).digest()
            assert signature not in images,(p.layout,angle); images.add(signature)
            lens = p.lens(angle)
            for name,(x,z) in p.marks.items():
                px,py,h = loc.spots[f'{angle}_{name}']
                assert (px,py)==lens.point(x,z) and 0<py-h<py<800 and h<px<1920-h
                actor,ac = buffer(); characters.draw(ac,'teen_boy_spiky',px,py,h)
                mask = pixels(actor)[:,:,3]>128
                assert mask.any() and abs(np.where(mask)[0].max()-py*.2)<3,(p.layout,angle,name)
                hidden = np.mean(alpha[mask]>128)
                if hidden>.15: blocked.append((round(hidden,2),p.layout,angle,name))
        loc.free()
    assert not blocked, (len(blocked),sorted(blocked,reverse=True)[:10])
    print(f'{len(plans)} mapped plans; {len(images)} distinct daylight views; {3*len(images)} grounded actor placements OK')


if __name__=='__main__': check()
