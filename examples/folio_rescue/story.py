"""Silent staging study: a paper conservator lifts a wet folio on a mesh tray."""
from stickman import props
from stickman.core import Pen, asset_frame

TITLE = "folio_rescue"
TARGET = 4
LINES = []

CONSERVATOR = dict(face_id="folio_rescue_mali", age="adult", skin="white", hair="bun",
                   top="shirt", top_col="sky", apron="teal", bottom="pants", bottom_col="navy")


def drying_screen(c, x, y, h, t=0, k=(1, 1, 1), flip=False, **_):
    asset_frame(c, x, y, h, flip)
    c.translate(.80, .12)
    p = Pen(c, k, ol=.015)
    p.poly([(-.82, -.21), (.53, -.11), (.82, -.82), (-.46, -.95)], (103, 140, 136))
    for n in range(1, 11):
        u = n / 11
        p.line([(-.82 + 1.35*u, -.21 + .10*u), (-.46 + 1.28*u, -.95 + .13*u)],
               (205, 219, 197), .011)
    for n in range(1, 6):
        u = n / 6
        p.line([(-.82 + .36*u, -.21 - .74*u), (.53 + .29*u, -.11 - .71*u)],
               (57, 91, 94), .013)
    p.curve([(-.49, -.35), (-.27, -.81), (.57, -.72), (.40, -.48), (.29, -.25)],
            (216, 198, 155), shade=.8)
    for n in range(4):
        y0 = -.65 + n*.073
        p.line([(-.23 - n*.035, y0), (.19, y0+.045), (.32-n*.02, y0+.04)],
               (117, 104, 85), .014, smooth_=True)
    p.line([(-.82, -.21), (.53, -.11), (.82, -.82), (-.46, -.95), (-.82, -.21)],
           (110, 75, 50), .071)
    p.line([(-.67, -.51), (-.84, -.47), (-.91, -.45)], (110, 75, 50), .082)
    c.restore()


props.REG.add("folio_rescue_mesh_tray", "ตะแกรงช้อนกระดาษเปียก", ["paper", "conservation"],
              drying_screen, aspect=1.8)

SHOTS = [dict(id="lift", loc="atlas_bookbindery_day", dur=4,
              actors=[dict(who=CONSERVATOR, x=870, y=710, h=440, act="neutral",
                           held=[("r", "folio_rescue_mesh_tray", 1.05, -.13)])])]
