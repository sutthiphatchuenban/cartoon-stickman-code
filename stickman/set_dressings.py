"""Reusable, grounded two-piece set dressings. Heights and offsets are in anchor heights."""
from .core import asset_frame


def dress(reg, settings, placement=None):
    for bases, accents in settings:
        for base_id in bases.split():
            base = reg[base_id]
            for accent_id, size, side in accents:
                accent = reg[accent_id]
                dx = side * (base.aspect * .40 + accent.aspect * size * .27)
                width = max(base.aspect, 2 * abs(dx) + accent.aspect * size)
                ax=0;ay=-.018;dy=0
                if placement:
                    ax,ay,dx,dy,size,width=placement(base,accent,size,side)

                def draw(c, x, y, h, t=0, k=(1,1,1), flip=False, _b=base, _a=accent,
                         _dx=dx, _size=size, _ax=ax, _ay=ay, _dy=dy, **kw):
                    asset_frame(c,x,y,h,flip)
                    _b.draw(c,_ax,_ay,1,t=t,k=k,**kw)
                    _a.draw(c,_dx,_dy,_size,t=t,k=k,**kw)
                    c.restore()

                reg.add(f"{base_id}_with_{accent_id}",f"{base.th} กับ{accent.th}",
                        [*base.tags,"set_dressing",accent_id],draw,aspect=width)
