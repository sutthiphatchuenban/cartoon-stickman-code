# -*- coding: utf-8 -*-
"""Core drawing toolkit for the stickman cartoon style (pycairo + numpy).

Coordinate rules used by EVERY asset in this package
----------------------------------------------------
* Picture (world-camera) area is W x H = 1920 x 800. The final video is 1920 x 1080
  with 140 px black bars top and bottom (cinema 2.4:1 look).
* An asset is drawn with  draw(ctx, x, y, h, ...)  where (x, y) is the BOTTOM-CENTRE
  of the asset (where it touches the ground) and h is its height in pixels.
* Inside an asset function we work in a unit box: origin = bottom-centre, height = 1,
  y goes UP as negative numbers (top of asset is y = -1).
* k = light tint (r, g, b multipliers). (1,1,1) = daylight. Night ~ (.62,.72,.9).
"""
import contextlib, contextvars, math, os, random, subprocess
import numpy as np
import cairo
from PIL import Image, ImageFilter

W, H = 1920, 800
FW, FH, BAR = 1920, 1080, 140
FPS = 60
TAU = math.tau
PKG = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(os.environ.get("STICKMAN_CACHE", os.path.join(PKG, "..", ".cache")))
os.makedirs(CACHE, exist_ok=True)
INK = (16, 16, 19)

# ----------------------------------------------------------------- colour / easing
def C(c, a=1.0):
    return (c[0] / 255, c[1] / 255, c[2] / 255, a)

def src(ctx, c, a=1.0):
    ctx.set_source_rgba(*C(c, a))

def lit(c, k):
    if isinstance(k, (int, float)):
        k = (k, k, k)
    return tuple(max(0, min(255, c[i] * k[i])) for i in range(3))

def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))

def shade(c, f):
    return tuple(max(0, min(255, c[i] * f)) for i in range(3))

def clamp(v, a=0.0, b=1.0):
    return a if v < a else b if v > b else v

def smooth(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)

def ease_io(u):
    u = clamp(u)
    return 0.5 - 0.5 * math.cos(math.pi * u)

def ease_out(u):
    u = clamp(u)
    return 1 - (1 - u) ** 3

def ease_in(u):
    u = clamp(u)
    return u ** 3

def ramp(t, a, b):
    """0 before a, 1 after b, smooth in between."""
    return smooth((t - a) / (b - a)) if b > a else float(t >= a)

def pulse(t, a, b, fade=.3):
    """1 between a and b with soft edges."""
    return ramp(t, a, a + fade) * (1 - ramp(t, b - fade, b))

# ----------------------------------------------------------------- paths
def ellipse_path(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(rx, 1e-5), max(ry, 1e-5))
    ctx.arc(0, 0, 1, 0, TAU); ctx.restore()

def fill_ellipse(ctx, x, y, rx, ry, c, a=1.0):
    ellipse_path(ctx, x, y, rx, ry); src(ctx, c, a); ctx.fill()

def catmull(ctx, pts, closed=True, tension=1.0):
    n = len(pts)
    if n < 2:
        return
    ctx.move_to(*pts[0])
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]
        p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else p2
        kk = tension / 6
        c1 = (p1[0] + (p2[0] - p0[0]) * kk, p1[1] + (p2[1] - p0[1]) * kk)
        c2 = (p2[0] - (p3[0] - p1[0]) * kk, p2[1] - (p3[1] - p1[1]) * kk)
        ctx.curve_to(*c1, *c2, *p2)
    if closed:
        ctx.close_path()

def blob(ctx, cx, cy, rx, ry, n=9, jit=0.18, seed=0):
    r = random.Random(seed)
    pts = []
    for i in range(n):
        a = TAU * i / n + r.uniform(-.15, .15)
        kk = 1 + r.uniform(-jit, jit)
        pts.append((cx + math.cos(a) * rx * kk, cy + math.sin(a) * ry * kk))
    catmull(ctx, pts)

def round_line(ctx, pts, c, w, a=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    src(ctx, c, a); ctx.set_line_width(w); ctx.stroke()

def smooth_line(ctx, pts, c, w, a=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    catmull(ctx, pts, closed=False)
    src(ctx, c, a); ctx.set_line_width(w); ctx.stroke()

def taper(ctx, pts, w0, w1, c, a=1.0, edge=None):
    """Filled stroke whose width goes from w0 to w1 along the polyline."""
    n = len(pts)
    left, right = [], []
    for i, p in enumerate(pts):
        q0 = pts[max(i - 1, 0)]; q1 = pts[min(i + 1, n - 1)]
        dx, dy = q1[0] - q0[0], q1[1] - q0[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = (w0 + (w1 - w0) * i / max(n - 1, 1)) / 2
        left.append((p[0] + nx * w, p[1] + ny * w)); right.append((p[0] - nx * w, p[1] - ny * w))
    catmull(ctx, left + right[::-1], closed=True, tension=0.6)
    if edge is None:
        src(ctx, c, a)
    else:
        g = cairo.LinearGradient(*left[0], *right[0])
        for pos, tone in ((0,edge),(.27,mix(c,edge,.36)),(.54,c),(1,shade(c,.74))):
            g.add_color_stop_rgba(pos,*C(tone,a))
        ctx.set_source(g)
    ctx.fill()

def ik2(a, b, l1, l2, bend=1):
    """Two-bone IK. Returns the middle joint (elbow/knee). bend=+1/-1 picks the side."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    d = max(1e-6, min(math.hypot(dx, dy), l1 + l2 - 1e-4))
    ang = math.atan2(dy, dx)
    cosA = clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)
    A = math.acos(cosA) * bend
    return (a[0] + math.cos(ang + A) * l1, a[1] + math.sin(ang + A) * l1)

# ----------------------------------------------------------------- Pen: concise outlined shapes
class Pen:
    """Helper used by asset functions. All colours are tinted by k automatically.

    ol = outline width in the current (unit) coordinate system.
    shade=True adds a soft top-to-bottom darkening inside the shape (cheap volume).
    """
    def __init__(self, ctx, k=(1, 1, 1), ol=0.012, ink=INK):
        self.c, self.k, self.ol, self.ink = ctx, k, ol, ink

    def col(self, c):
        return lit(c, self.k)

    def surface(self, fill, strength):
        return ((0, mix(fill, (255, 227, 189), .34 * strength)),
                (.36, fill), (.76, mix(fill, (27, 38, 55), .33 * strength)),
                (1, mix(fill, (110, 125, 137), .18 * strength)))

    def _finish(self, fill, outline, a, shade_amt):
        c = self.c
        if fill is not None:
            if shade_amt or a >= .95:
                x0, y0, x1, y1 = c.fill_extents()
                strength = .45 + .55 * min(1, shade_amt)
                g = cairo.LinearGradient(x0, y0, x0 + (x1-x0)*.65, y1)
                for pos, tone in self.surface(fill, strength):
                    g.add_color_stop_rgba(pos, *C(self.col(tone), a))
                c.set_source(g); c.fill_preserve()
            else:
                src(c, self.col(fill), a); c.fill_preserve()
        if outline:
            if isinstance(outline, tuple):
                src(c, lit(outline, self.k), a); c.set_line_width(self.ol * 1.4)
            else:
                w = self.ol if outline is True else outline
                edge = mix(self.ink,fill,.24) if fill is not None else self.ink
                src(c, self.col(edge), a); c.set_line_width(w)
            c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
        else:
            c.new_path()

    def poly(self, pts, fill, outline=True, a=1.0, shade=0.0):
        self.c.move_to(*pts[0])
        for p in pts[1:]:
            self.c.line_to(*p)
        self.c.close_path(); self._finish(fill, outline, a, shade)

    def curve(self, pts, fill, outline=True, a=1.0, shade=0.0, tension=1.0):
        catmull(self.c, pts, True, tension); self._finish(fill, outline, a, shade)

    def ell(self, x, y, rx, ry, fill, outline=True, a=1.0, shade=0.0):
        ellipse_path(self.c, x, y, rx, ry); self._finish(fill, outline, a, shade)

    def circ(self, x, y, r, fill, outline=True, a=1.0, shade=0.0):
        self.ell(x, y, r, r, fill, outline, a, shade)

    def rect(self, x, y, w, h, fill, outline=True, a=1.0, shade=0.0, r=0.0):
        c = self.c
        if r > 0:
            r = min(r, abs(w) / 2, abs(h) / 2)
            c.new_sub_path()
            c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
            c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
            c.close_path()
        else:
            c.rectangle(x, y, w, h)
        self._finish(fill, outline, a, shade)

    def line(self, pts, colr, w, a=1.0, smooth_=False):
        stroke = smooth_line if smooth_ else round_line
        stroke(self.c, pts, self.col(colr), w, a)
        if w >= self.ol and colr != self.ink:
            stroke(self.c, [(x-w*.16,y-w*.16) for x,y in pts],
                   self.col(mix(colr,(224,216,192),.40)),w*.26,a*.85)

    def ink_line(self, pts, w=None, a=1.0, smooth_=False):
        self.line(pts, self.ink, w or self.ol, a, smooth_)

    def taper(self, pts, w0, w1, fill, a=1.0, outline=False):
        if outline:
            taper(self.c, pts, w0 + self.ol * 2, w1 + self.ol * 2, lit(self.ink, self.k), a)
        taper(self.c, pts, w0, w1, self.col(fill), a,
              edge=self.col(mix(fill,(233,213,184),.22)))

    def glow(self, x, y, r, colr, a=1.0):
        glow(self.c, x, y, r, colr, a)

    def flame(self, x, y, s, t, seed=0, a=1.0):
        fl = .82 + .18 * math.sin(t * 17 + seed) * math.sin(t * 7.3 + seed * 2)
        glow(self.c, x, y - s * .6, s * 3.2, (255, 170, 70), .35 * a * fl)
        c = self.c
        c.save(); c.translate(x, y); c.scale(s * .55, s * fl)
        c.move_to(0, -1.6); c.curve_to(1, -.6, 1, .1, 0, .2); c.curve_to(-1, .1, -1, -.6, 0, -1.6)
        src(c, (255, 186, 80), a); c.fill()
        c.scale(.55, .6); c.move_to(0, -1.4); c.curve_to(1, -.6, 1, .1, 0, .2); c.curve_to(-1, .1, -1, -.6, 0, -1.4)
        src(c, (255, 242, 190), a); c.fill(); c.restore()

class ObjectPen(Pen):
    """Warm key light and cool reflected shadow for props and scenic set pieces."""
    def surface(self, fill, strength):
        return ((0,mix(fill,(251,224,175),.40*strength)),
                (.24,mix(fill,(244,213,162),.17*strength)),
                (.53,fill),(.84,mix(fill,(39,54,62),.44*strength)),
                (1,mix(fill,(99,125,133),.26*strength)))

def asset_frame(ctx, x, y, h, flip=False):
    """Enter unit space for an asset: bottom-centre (x,y), height h. Call ctx.restore() after."""
    ctx.save(); ctx.translate(x, y); ctx.scale(-h if flip else h, h)

# ----------------------------------------------------------------- numpy <-> cairo
_keep = []

def np_surface(rgb, alpha, keep=True):
    """rgb: float (h,w,3) 0..1 or a colour tuple; alpha float (h,w) 0..1 -> cairo ARGB32 surface.
    NEVER call this every frame without caching the result (memory)."""
    h, w = alpha.shape
    a = np.clip(alpha, 0, 1)[..., None]
    if isinstance(rgb, tuple):
        rgb = np.broadcast_to(np.array(rgb[:3], np.float32) / 255, (h, w, 3))
    pm = np.clip(rgb, 0, 1) * a
    arr = np.empty((h, w, 4), np.uint8)
    arr[..., 0] = (pm[..., 2] * 255 + .5).astype(np.uint8)
    arr[..., 1] = (pm[..., 1] * 255 + .5).astype(np.uint8)
    arr[..., 2] = (pm[..., 0] * 255 + .5).astype(np.uint8)
    arr[..., 3] = (a[..., 0] * 255 + .5).astype(np.uint8)
    surf = cairo.ImageSurface.create_for_data(memoryview(arr), cairo.FORMAT_ARGB32, w, h, w * 4)
    if keep:
        _keep.append(arr)
    return surf

def surf_np(surf):
    surf.flush()
    return np.ndarray((surf.get_height(), surf.get_width(), 4), np.uint8, buffer=surf.get_data(),
                      strides=(surf.get_stride(), 4, 1))

def fbm(w, h, base, octaves=4, seed=0, persist=0.5):
    """Smooth cloudy noise 0..1 (h,w)."""
    rng = np.random.default_rng(seed)
    out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0; s = base
    for _ in range(octaves):
        gw, gh = max(2, int(w / s) + 3), max(2, int(h / s) + 3)
        g = rng.random((gh, gw)).astype(np.float32)
        im = Image.fromarray(g, "F").resize((int(gw * s), int(gh * s)), Image.BICUBIC)
        a = np.asarray(im)[:h, :w]
        out += a * amp; tot += amp; amp *= persist; s = max(2, s / 2)
    out /= tot
    lo, hi = np.percentile(out, 1), np.percentile(out, 99)
    return np.clip((out - lo) / (hi - lo + 1e-6), 0, 1)

def speck_alpha(w, h, n, seed=0, smin=1, smax=3, amin=.25, amax=1.0):
    rng = np.random.default_rng(seed)
    a = np.zeros((h, w), np.float32)
    n = int(n)
    xs = rng.integers(0, w, n); ys = rng.integers(0, h, n)
    sz = rng.integers(smin, smax + 1, n); al = rng.uniform(amin, amax, n).astype(np.float32)
    for s in range(smin, smax + 1):
        m = sz == s
        x, y, v = xs[m], ys[m], al[m]
        for dy in range(s):
            for dx in range(s):
                yy = np.clip(y + dy, 0, h - 1); xx = np.clip(x + dx, 0, w - 1)
                a[yy, xx] = np.maximum(a[yy, xx], v)
    return a

def mask_speckles(ctx, box, density, col, seed, a=1.0, smin=1, smax=3, amin=.25, amax=1, ss=1.5):
    """Grainy speckle texture inside the current clip. density = specks per (screen) pixel."""
    x0, y0, x1, y1 = box
    w, h = max(2, int((x1 - x0) * ss)), max(2, int((y1 - y0) * ss))
    al = speck_alpha(w, h, w * h * density, seed, smin, smax, amin, amax)
    s = np_surface(col, al * a, keep=False)
    ctx.save(); ctx.translate(x0, y0); ctx.scale(1 / ss, 1 / ss)
    ctx.set_source_surface(s, 0, 0); ctx.paint(); ctx.restore()

def paint_noise(ctx, box, col, base, alpha, seed, octaves=4, gamma=1.0, ss=0.5):
    """Cloudy colour stains (texture). Only use while building cached layers."""
    x0, y0, x1, y1 = box
    w, h = max(2, int((x1 - x0) * ss)), max(2, int((y1 - y0) * ss))
    n = fbm(w, h, base * ss, octaves, seed) ** gamma
    s = np_surface(col, n * alpha, keep=False)
    ctx.save(); ctx.translate(x0, y0); ctx.scale((x1 - x0) / w, (y1 - y0) / h)
    ctx.set_source_surface(s, 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR)
    ctx.paint(); ctx.restore()

def vgrad(ctx, box, stops):
    """stops: [(offset, colour[, alpha]), ...] vertical gradient filling box."""
    x0, y0, x1, y1 = box
    g = cairo.LinearGradient(0, y0, 0, y1)
    for o, c, *a in stops:
        g.add_color_stop_rgba(o, *C(c, a[0] if a else 1))
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source(g); ctx.fill()

def hgrad(ctx, box, stops):
    x0, y0, x1, y1 = box
    g = cairo.LinearGradient(x0, 0, x1, 0)
    for o, c, *a in stops:
        g.add_color_stop_rgba(o, *C(c, a[0] if a else 1))
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source(g); ctx.fill()

_GLOW_CACHE = None

def _default_glow_mask():
    global _GLOW_CACHE
    if _GLOW_CACHE is None:
        sz = 256
        yy, xx = np.mgrid[-1:1:sz * 1j, -1:1:sz * 1j]
        rr = np.sqrt(xx * xx + yy * yy)
        # Exact piecewise linear match for default stops: (0, 1), (0.25, .55), (0.6, .15), (1, 0)
        a_f = np.interp(rr, [0.0, 0.25, 0.6, 1.0], [1.0, 0.55, 0.15, 0.0], left=1.0, right=0.0)
        a8 = np.ascontiguousarray(np.rint(a_f * 255).astype(np.uint8))
        surf = cairo.ImageSurface.create_for_data(a8, cairo.FORMAT_A8, sz, sz, sz)
        pat = cairo.SurfacePattern(surf)
        pat.set_filter(cairo.FILTER_BILINEAR)
        _GLOW_CACHE = (a8, surf, pat, sz)
    return _GLOW_CACHE

def glow(ctx, x, y, r, c, a=1.0, falloff=None):
    if r <= 0 or a <= 0:
        return
    if falloff is None:
        _, _, pat, sz = _default_glow_mask()
        ctx.save()
        ctx.translate(x - r, y - r)
        ctx.scale((2.0 * r) / sz, (2.0 * r) / sz)
        ctx.set_source_rgba(*C(c, a))
        ctx.mask(pat)
        ctx.restore()
        return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    for o, kk in falloff:
        g.add_color_stop_rgba(o, *C(c, a * kk))
    ctx.set_source(g); ctx.arc(x, y, r, 0, TAU); ctx.fill()

def light_add(ctx, x, y, r, c, a):
    """Additive light pool (brightens what is under it)."""
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    glow(ctx, x, y, r, c, a, ((0, 1), (.3, .5), (.7, .12), (1, 0))); ctx.restore()

def blurred_surface(alpha, radius, col):
    m = Image.fromarray((np.clip(alpha, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(radius))
    return np_surface(col, np.asarray(m, np.float32) / 255)

# ----------------------------------------------------------------- Thai text (via libass; Pillow lacks raqm)
FONT_DIR = "C\\:/Windows/Fonts"
SKILL_FONT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts")

def _ffmpeg_filter_path(p):
    return os.path.abspath(p).replace("\\", "/").replace(":", "\\:").replace("'", "\\'")

def text_mask(lines, w, h, key, fontsdir=None):
    """lines: [(text, font, size, x, y, bold, extra_ass_tags)] -> float alpha (h,w). Cached as PNG.
    Use this for ANY Thai text drawn inside the picture (titles, notes, signs).
    fontsdir: folder of extra fonts (e.g. SKILL_FONT_DIR for the bundled Prompt family)."""
    fdir = _ffmpeg_filter_path(fontsdir) if fontsdir else FONT_DIR
    png = os.path.join(CACHE, f"txt_{key}.png")
    if not os.path.exists(png):
        ass = os.path.join(CACHE, f"txt_{key}.ass")
        hdr = ("[Script Info]\nScriptType: v4.00+\nPlayResX: %d\nPlayResY: %d\nWrapStyle: 2\n\n[V4+ Styles]\n"
               "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
               "Style: D,Tahoma,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,4,0,0,0,1\n\n"
               "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n") % (w, h)
        ev = []
        for text, font, size, x, y, bold, tags in lines:
            ev.append("Dialogue: 0,0:00:00.00,0:00:05.00,D,,0,0,0,,{\\an4\\pos(%d,%d)\\fn%s\\fs%d\\b%d%s}%s"
                      % (x, y, font, size, 1 if bold else 0, tags, text))
        open(ass, "w", encoding="utf-8").write(hdr + "\n".join(ev) + "\n")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s={w}x{h}:d=1",
                        "-vf", f"ass=txt_{key}.ass:fontsdir='{fdir}'", "-frames:v", "1",
                        "-pix_fmt", "gray", f"txt_{key}.png"], check=True, cwd=CACHE)
    return np.asarray(Image.open(png).convert("L"), np.float32) / 255

def text_surface(text, size=120, font="Angsana New", col=(240, 236, 226), key=None, glow_col=None, glow_r=18):
    """Thai text -> (surface, glow_surface|None, w, h) trimmed to the text. Cache the result yourself."""
    key = key or ("t%x" % (abs(hash((text, size, font))) % (1 << 40)))
    w = int(size * max(4, len(text) * .7)) + 200; h = int(size * 2.2)
    m = text_mask([(text, font, size, 60, h // 2, True, "")], w, h, key)
    ys, xs = np.nonzero(m > .05)
    if len(xs) == 0:
        return None, None, 1, 1
    pad = glow_r * 2 + 10
    m = m[max(0, ys.min() - pad):ys.max() + pad, max(0, xs.min() - pad):xs.max() + pad]
    s = np_surface(col, m)
    g = blurred_surface(np.clip(m * 2.2, 0, 1), glow_r, glow_col) if glow_col else None
    return s, g, m.shape[1], m.shape[0]

# ----------------------------------------------------------------- acting state
class Look:
    """Per-frame face state used by character / ghost heads.
    eye=(gx,gy) gaze -1..1 ; blink/squint 0..1 ; mouth in
    line|smile|grin|frown|open|talk|tremble|o|teeth|smirk|wail ; mouth_amt 0..1 ;
    brow in neutral|up|angry|sad|worried ; sweat/tear/blush 0..1 ; shake 0..1 ; t = time.
    """
    def __init__(self, **kw):
        self.eye = (0.0, 0.0); self.blink = 0.0; self.squint = 0.0
        self.mouth = "line"; self.mouth_amt = 0.6; self.brow = "neutral"
        self.sweat = 0.0; self.tear = 0.0; self.blush = 0.0; self.shake = 0.0
        self.pupil = 1.0      # pupil size multiplier (fear -> small)
        self.dead = False     # hollow white eyes (possessed)
        self.t = 0.0
        self.__dict__.update(kw)

    def copy(self, **kw):
        n = Look(**self.__dict__); n.__dict__.update(kw); return n

def blink_curve(t, seed=0, period=3.7):
    """Natural random blinks -> closure 0..1."""
    r = random.Random(seed)
    x = r.uniform(.5, 2)
    while x < t + 1:
        d = t - x
        if 0 <= d < 0.16:
            return math.sin(math.pi * d / 0.16)
        x += period * r.uniform(.6, 1.4)
    return 0.0

def sweat_drop(ctx, x, y, s, k, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -1); ctx.curve_to(.35, -.35, .7, .15, .45, .55)
    ctx.curve_to(.2, .95, -.2, .95, -.45, .55); ctx.curve_to(-.7, .15, -.35, -.35, 0, -1); ctx.close_path()
    src(ctx, lit((196, 222, 240), k), a); ctx.fill_preserve()
    src(ctx, lit(INK, k), a); ctx.set_line_width(.14); ctx.stroke()
    fill_ellipse(ctx, -.15, .25, .14, .25, (255, 255, 255), a * .9)
    ctx.restore()

# ----------------------------------------------------------------- registry
# While a location layer is painted we record every catalog asset it draws, so the
# engine can keep actors/things out of the furniture already baked into the set.
_DRAW_SINK = contextvars.ContextVar("stickman_draw_sink", default=None)

@contextlib.contextmanager
def record_draws(sink):
    """Collect (id, x, y, h) for every Registry.draw() inside the block."""
    token = _DRAW_SINK.set(sink)
    try:
        yield sink
    finally:
        _DRAW_SINK.reset(token)

class Asset:
    """One catalog entry. fn(ctx, x, y, h, t=0, k=(1,1,1), flip=False, **params)."""
    def __init__(self, id, th, tags, fn, params=None, aspect=1.0, note=""):
        self.id, self.th, self.tags, self.fn = id, th, tags, fn
        self.params = params or {}
        self.aspect = aspect      # width / height, used for catalog framing
        self.note = note

    def draw(self, ctx, x=None, y=None, h=None, t=0.0, k=(1, 1, 1), flip=False, **kw):
        p = dict(self.params); p.update(kw)
        return self.fn(ctx, x, y, h, t=t, k=k, flip=flip, **p)

class Registry(dict):
    def add(self, id, th, tags, fn, params=None, aspect=1.0, note=""):
        if id in self:
            old = self[id].fn
            same_src = old is not None and fn is not None and getattr(old, "__module__", 1) == getattr(fn, "__module__", 2)
            if not same_src:
                raise KeyError("duplicate asset id " + id + " (choose another id)")
        self[id] = Asset(id, th, tags, fn, params, aspect, note)
        return self[id]

    def draw(self, ctx, id, x=None, y=None, h=None, **kw):
        if id not in self:
            raise KeyError(f"unknown asset '{id}'. Look in catalog/index.md")
        sink = _DRAW_SINK.get()
        if sink is not None and x is not None and y is not None and h is not None:
            sink.append((id, float(x), float(y), float(h)))
        return self[id].draw(ctx, x, y, h, **kw)

    def find(self, *words):
        """Search by id / Thai name / tags."""
        out = []
        for a in self.values():
            hay = (a.id + " " + a.th + " " + " ".join(a.tags)).lower()
            if all(w.lower() in hay for w in words):
                out.append(a.id)
        return out
