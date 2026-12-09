"""Drawing tools for the domestic, natural-history and folklore folios.

Artwork uses a 100-point grid with its ground line at 100. All visible marks
go through the supplied Pen, including moving parts and secondary details.
"""
import math
from contextlib import contextmanager

from .core import mix

INK = (51, 54, 60)
CREAM = (233, 217, 180)
BRASS = (201, 156, 79)
WOOD = (149, 101, 69)
STONE = (144, 151, 148)
STEEL = (133, 163, 173)
WATER = (92, 161, 173)
GREEN = (94, 139, 102)
ROSE = (191, 111, 101)
PALETTES = (
    ((70, 139, 131), (174, 123, 80), (157, 89, 84), (88, 113, 141), (148, 129, 87)),
    ((158, 95, 102), (178, 135, 75), (94, 126, 112), (116, 105, 139), (118, 142, 154)),
    ((104, 119, 152), (128, 147, 94), (187, 122, 91), (111, 146, 141), (144, 106, 129)),
)


@contextmanager
def transform(p, x=0, y=0, scale=1, angle=0):
    p.c.save()
    try:
        p.c.translate(x, y)
        p.c.rotate(angle)
        p.c.scale(scale, scale)
        yield
    finally:
        p.c.restore()


class Plate:
    def __init__(self, p, color):
        self.p = p
        self.base = color
        self.light = mix(color, CREAM, .56)
        self.dark = mix(color, INK, .52)

    def poly(self, color, *points):
        self.p.poly(points, color, shade=.65)

    def soft(self, color, *points):
        self.p.curve(points, color, shade=.72, tension=.72)

    def oval(self, x, y, rx, ry, color):
        self.p.ell(x, y, rx, ry, color, shade=.68)

    def line(self, color, width, *points):
        self.p.line(points, color, width)

    def arc(self, color, width, *points):
        self.p.line(points, color, width, smooth_=True)

    def bar(self, x, y, w, h, color, radius=1):
        self.p.rect(x, y, w, h, color, r=radius, shade=.6)

    def wash(self, color, *points):
        self.p.poly(points, color, outline=False)

    def pin(self, x, y, r=1.6):
        self.p.ell(x, y, r, r, BRASS, shade=1)
        self.line(INK, r*.33, (x-r*.45, y+r*.35), (x+r*.45, y-r*.35))

    def fluting(self, w, top, bottom, color):
        """Relief on the belly of thrown, cast or spun vessels."""
        for u in (-.77, -.50, .50, .77):
            x = w*u
            self.arc(mix(color, INK, .28), 1.15, (x*.9, top),
                     (x, (top+bottom)/2), (x*.73, bottom))
            self.arc(mix(color, CREAM, .46), .7, (x*.9-.9, top+1),
                     (x-.9, (top+bottom)/2), (x*.73-.7, bottom))

    def rod(self, x, y, u, v, w, color=WOOD):
        self.line(INK, w + 1.8, (x, y), (u, v))
        self.line(color, w, (x, y), (u, v))
        length = math.hypot(u-x, v-y)
        if w >= 3 and length > 2*w:
            with transform(self.p, x, y, angle=math.atan2(v-y, u-x)):
                if color == WOOD:
                    self.arc(mix(WOOD, INK, .38), .55, (0, w*.19), (length*.3, w*.11),
                             (length*.43, -w*.06), (length*.58, w*.1), (length, w*.17))
                    self.p.ell(length*.43, w*.28, min(w*.61, length*.09), w*.09,
                               mix(WOOD, INK, .4), outline=False)
                elif color in (STEEL, BRASS):
                    self.line(mix(color, CREAM, .74), w*.16,
                              (0, -w*.22), (length*.76, -w*.22))

    def gear(self, x, y, r, count, angle, color):
        pts = []
        for i in range(count):
            for f, m in ((0, .82), (.16, 1), (.57, 1), (.76, .82)):
                a = angle + math.tau*(i+f)/count
                pts.append((x+r*m*math.cos(a), y+r*m*math.sin(a)))
        self.poly(color, *pts)
        for i in range(3):
            a = angle+i*math.tau/3
            self.p.circ(x+r*.57*math.cos(a), y+r*.57*math.sin(a), r*.12, self.dark)
        self.oval(x, y, r*.31, r*.31, BRASS)
        self.pin(x, y, r*.12)

    def spoke(self, x, y, r, count, angle, color):
        for j in range(count):
            a = angle + math.tau*j/count
            self.rod(x, y, x+r*math.cos(a), y+r*math.sin(a), 2.4, color)
        self.oval(x, y, 3.3, 3.3, BRASS)


def illustration(p, painter, model, stage, t, color):
    old = p.ol
    with transform(p, 0, -1, .01):
        try:
            p.ol = 1.05
            painter(Plate(p, color), model, stage, t)
        finally:
            p.ol = old
