# -*- coding: utf-8 -*-
"""Cinematic Camera Rig, Multi-Curve Easing, Handheld Drift, Depth-of-Field (Rack Focus),
and Universal Multi-Angle Perspective system for `cartoon-stickman-code`.

Works automatically across EVERY location (all 177 layouts x 10 moods = 1,770 location IDs)
and every shot in `story.py` with 100% backward compatibility.
"""
import math, random, zlib
import cairo
from PIL import Image, ImageFilter
from .core import W, H, TAU, src, glow, lit, mix, shade, clamp, vgrad, fill_ellipse, Pen

# ================================================================ 1. Multi-curve easing
def ease_linear(u):
    return clamp(u, 0.0, 1.0)


def ease_io(u):
    u = clamp(u, 0.0, 1.0)
    return u * u * (3.0 - 2.0 * u)


def ease_out(u):
    """Fast launch, smooth cinematic settle (ideal for crash-zoom / whip-pan)."""
    u = clamp(u, 0.0, 1.0)
    return 1.0 - (1.0 - u) ** 3.5


def ease_in(u):
    """Slow dread build, accelerating into impact."""
    u = clamp(u, 0.0, 1.0)
    return u ** 3.0


def ease_overshoot(u):
    """Punchy anime/comic overshoot with micro-bounce settle."""
    u = clamp(u, 0.0, 1.0)
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1.0 + c3 * ((u - 1.0) ** 3) + c1 * ((u - 1.0) ** 2)


def ease_step(u):
    """Hard jump-cut inside a single shot."""
    return 0.0 if u < 1.0 else 1.0


def ease_vertigo(u):
    """Steep Hitchcock S-curve for psychological dolly-zoom."""
    u = clamp(u, 0.0, 1.0)
    return u * u * u * (u * (u * 6.0 - 15.0) + 10.0)


EASE = {
    "linear": ease_linear,
    "ease_io": ease_io,
    "smooth": ease_io,
    "ease_out": ease_out,
    "snap": ease_out,
    "crash": ease_out,
    "ease_in": ease_in,
    "overshoot": ease_overshoot,
    "bounce": ease_overshoot,
    "step": ease_step,
    "cut": ease_step,
    "vertigo": ease_vertigo,
}


def get_ease(name):
    return EASE.get(name or "ease_io", ease_io)


# ================================================================ 2. Natural handheld drift
def handheld_offset(t, cfg):
    """Organic multi-octave camera operator breathing & micro-roll.
    cfg: float (0..1 strength) OR dict(amp=10, speed=1.0, roll=0.012, breath=True)
    Returns (dx_world, dy_world, drot_rad).
    """
    if not cfg:
        return 0.0, 0.0, 0.0
    if isinstance(cfg, (int, float)):
        amp = 14.0 * float(cfg)
        spd = 1.0
        roll = 0.011 * float(cfg)
        breath = True
    else:
        amp = float(cfg.get("amp", 10.0))
        spd = float(cfg.get("speed", 1.0))
        roll = float(cfg.get("roll", 0.009))
        breath = bool(cfg.get("breath", True))
    tt = t * spd
    dx = amp * (0.55 * math.sin(tt * 1.13 + 0.4) + 0.30 * math.sin(tt * 2.71 + 1.9) + 0.15 * math.sin(tt * 5.17))
    dy = amp * (0.50 * math.cos(tt * 0.91 + 0.7) + 0.32 * math.sin(tt * 2.33 + 2.5) + 0.18 * math.cos(tt * 4.61))
    if breath:
        dy += amp * 0.45 * math.sin(tt * 1.45)
    drot = roll * (0.65 * math.sin(tt * 0.83 + 1.2) + 0.35 * math.cos(tt * 2.19))
    return dx, dy, drot


# ================================================================ 3. 24 Cinematic Camera Presets
# Each preset returns (cx, cy, zoom, rot, bg_zoom_mult)
# bg_zoom_mult != 1.0 enables true Hitchcock Vertigo Dolly-Zoom!
PRESET_META = {
    "establishing_wide": "ภาพกว้างเปิดฉาก พร้อมดันกล้องเข้านุ่มๆ",
    "medium_two_shot": "ภาพกลางจับตัวละครสองคนสนทนากัน",
    "closeup_face": "โคลสอัพใบหน้าตัวละครพร้อมดันกล้องช้าๆ",
    "extreme_closeup_eyes": "เอ็กซ์ตรีมโคลสอัพดวงตาเพิ่มความกดดัน",
    "slow_push_in": "ดอลลี่ดันกล้องเข้าช้าๆ สร้างบรรยากาศลุ้น",
    "slow_pull_out": "ดอลลี่ถอยหลังเผยความกว้างและโดดเดี่ยว",
    "pan_left_to_right": "แพนกล้องจากซ้ายไปขวาสำรวจฉาก",
    "pan_right_to_left": "แพนกล้องจากขวาไปซ้ายสำรวจฉาก",
    "tracking_follow": "กล้องติดตามการเดินของตัวละครแบบคงที่",
    "orbit_drift": "กล้องลอยโค้งนุ่มๆ รอบตัวละคร",
    "crash_zoom_face": "แครชซูมกระชากเข้าใบหน้าตัวละครฉับพลัน",
    "crash_zoom_thing": "แครชซูมกระชากเข้าผีหรือวัตถุสำคัญฉับพลัน",
    "dolly_zoom_vertigo": "ดอลลี่ซูมแบบ Vertigo ฉากหลังยืดหดสวนทางตัวละคร",
    "dutch_creep_left": "เอียงกล้องดัตช์ซ้ายค่อยๆ บีบเข้าหาความหลอน",
    "dutch_creep_right": "เอียงกล้องดัตช์ขวาค่อยๆ บีบเข้าหาความหลอน",
    "low_angle_loom": "กล้องมุมต่ำเงยขึ้นให้ผีหรือตัวร้ายดูสูงข่ม",
    "high_angle_dread": "กล้องมุมสูงกดลงให้ตัวละครดูตัวเล็กอึดอัด",
    "reveal_tilt_up": "ไล่กล้องจากพื้น/เท้าเงยขึ้นช้าๆ เปิดตัวผี",
    "reveal_tilt_down": "ไล่กล้องจากฟ้า/เพดานก้มลงเปิดฉาก",
    "whip_pan_right": "แพนกระชากเร็วไปขวาเปลี่ยนจุดโฟกัส",
    "whip_pan_left": "แพนกระชากเร็วไปซ้ายเปลี่ยนจุดโฟกัส",
    "jumpscare_snap": "นิ่งลุ้นแล้วกระชากซูมตุ้งแช่เต็มหน้า",
    "ots_left_talk": "มุมข้ามไหล่ฝั่งซ้าย โฟกัสผู้พูดฝั่งขวา",
    "ots_right_talk": "มุมข้ามไหล่ฝั่งขวา โฟกัสผู้พูดฝั่งซ้าย",
}


def _lerp5(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(5))


def eval_preset(shot, name, t, opts=None):
    """Evaluate a named cinematic camera preset at shot-local time t.
    Returns (cx, cy, zoom, rot, bg_zoom_mult).
    """
    opts = opts or {}
    dur = max(0.05, shot.dur)
    u = clamp(t / dur, 0.0, 1.0)
    target = int(opts.get("target", opts.get("face", opts.get("actor", 0))))
    thing_idx = int(opts.get("thing", 0))
    dx = float(opts.get("dx", 0.0))
    dy = float(opts.get("dy", 0.0))
    z_mul = float(opts.get("zoom_mul", 1.0))

    has_actors = bool(shot.spec.get("actors"))
    has_things = bool(shot.spec.get("things"))

    def actor_face(idx=0, z=2.4):
        if has_actors and 0 <= idx < len(shot.spec["actors"]):
            cx, cy, _, _ = shot._focus({"face": idx, "zoom": z}, t)
            return cx, cy
        return 960.0, 360.0

    def actor_body(idx=0, z=1.5):
        if has_actors and 0 <= idx < len(shot.spec["actors"]):
            cx, cy, _, _ = shot._focus({"actor": idx, "zoom": z}, t)
            return cx, cy
        return 960.0, 440.0

    def thing_pt(idx=0, at=0.68, z=2.3):
        if has_things and 0 <= idx < len(shot.spec["things"]):
            cx, cy, _, _ = shot._focus({"thing": idx, "at": at, "zoom": z}, t)
            return cx, cy
        return actor_face(0, z)

    cx, cy, z, rot, bgm = 960.0, 400.0, 1.0, 0.0, 1.0

    if name == "establishing_wide":
        e = ease_io(u)
        cx, cy, z = 960.0, 400.0, 1.0 + 0.08 * e
    elif name == "medium_two_shot":
        e = ease_io(u)
        if has_actors and len(shot.spec["actors"]) >= 2:
            x0, y0 = actor_body(0)
            x1, y1 = actor_body(1)
            cx, cy = (x0 + x1) * 0.5, (y0 + y1) * 0.5 - 30.0
        else:
            cx, cy = actor_body(target)
        z = 1.32 + 0.12 * e
    elif name == "closeup_face":
        e = ease_io(u)
        cx, cy = actor_face(target)
        z = 2.40 + 0.28 * e
    elif name == "extreme_closeup_eyes":
        e = ease_io(u)
        cx, cy = actor_face(target)
        cy -= 12.0
        z = 3.35 + 0.35 * e
    elif name == "slow_push_in":
        e = ease_io(u)
        tx, ty = actor_body(target) if has_actors else (960.0, 400.0)
        cx = 960.0 + (tx - 960.0) * 0.35 * e
        cy = 400.0 + (ty - 400.0) * 0.25 * e
        z = 1.02 + 0.24 * e
    elif name == "slow_pull_out":
        e = ease_io(u)
        tx, ty = actor_body(target) if has_actors else (960.0, 400.0)
        cx = tx + (960.0 - tx) * e
        cy = (ty - 20.0) + (400.0 - (ty - 20.0)) * e
        z = 1.48 - 0.48 * e
    elif name == "pan_left_to_right":
        e = ease_io(u)
        cx, cy, z = 480.0 + 960.0 * e, 400.0, 1.18
    elif name == "pan_right_to_left":
        e = ease_io(u)
        cx, cy, z = 1440.0 - 960.0 * e, 400.0, 1.18
    elif name == "tracking_follow":
        tx, ty = actor_body(target)
        cx, cy, z = tx, ty - 25.0, 1.48
    elif name == "orbit_drift":
        tx, ty = actor_body(target) if has_actors else (960.0, 400.0)
        cx = tx + math.sin(u * math.pi) * 85.0
        cy = ty - 20.0 + math.cos(u * math.pi * 2.0) * 18.0
        z = 1.24 + 0.14 * math.sin(u * math.pi)
        rot = math.sin(u * math.pi) * 0.025
    elif name == "crash_zoom_face":
        at = float(opts.get("at", 0.30))
        cu = clamp((u - at) / max(0.08, float(opts.get("speed", 0.16))), 0.0, 1.0)
        e = ease_out(cu)
        fx, fy = actor_face(target)
        cx = 960.0 + (fx - 960.0) * e
        cy = 400.0 + (fy - 400.0) * e
        z = 1.06 + 1.74 * e
    elif name == "crash_zoom_thing":
        at = float(opts.get("at", 0.30))
        cu = clamp((u - at) / max(0.08, float(opts.get("speed", 0.16))), 0.0, 1.0)
        e = ease_out(cu)
        fx, fy = thing_pt(thing_idx, float(opts.get("at_h", 0.72)))
        cx = 960.0 + (fx - 960.0) * e
        cy = 400.0 + (fy - 400.0) * e
        z = 1.06 + 1.62 * e
    elif name == "dolly_zoom_vertigo":
        # Subject stays nearly steady in frame while background zooms dramatically!
        e = ease_vertigo(u)
        fx, fy = actor_face(target) if has_actors else (960.0, 390.0)
        cx, cy = fx, fy + 20.0
        z = 1.42 + 0.12 * e
        bgm = 0.78 + 0.74 * e
        rot = 0.025 * math.sin(u * math.pi)
    elif name == "dutch_creep_left":
        e = ease_io(u)
        fx, fy = actor_body(target) if has_actors else (960.0, 400.0)
        cx = 960.0 + (fx - 960.0) * 0.45 * e
        cy = 400.0 + (fy - 400.0) * 0.35 * e
        z = 1.14 + 0.36 * e
        rot = -0.05 - 0.10 * e
    elif name == "dutch_creep_right":
        e = ease_io(u)
        fx, fy = actor_body(target) if has_actors else (960.0, 400.0)
        cx = 960.0 + (fx - 960.0) * 0.45 * e
        cy = 400.0 + (fy - 400.0) * 0.35 * e
        z = 1.14 + 0.36 * e
        rot = 0.05 + 0.10 * e
    elif name == "low_angle_loom":
        e = ease_io(u)
        fx, fy = actor_face(target) if has_actors else (960.0, 340.0)
        cx = fx
        cy = fy + 95.0 - 110.0 * e
        z = 1.25 + 0.45 * e
    elif name == "high_angle_dread":
        e = ease_io(u)
        fx, fy = actor_body(target) if has_actors else (960.0, 460.0)
        cx = fx
        cy = fy - 45.0 + 40.0 * e
        z = 1.18 + 0.30 * e
    elif name == "reveal_tilt_up":
        e = ease_io(u)
        fx, fy = actor_face(target) if has_actors else thing_pt(thing_idx, 0.78)
        cx = fx
        cy = (fy + 290.0) - 290.0 * e
        z = 1.95 - 0.15 * e
    elif name == "reveal_tilt_down":
        e = ease_io(u)
        fx, fy = actor_body(target) if has_actors else (960.0, 450.0)
        cx = fx
        cy = 180.0 + (fy - 180.0) * e
        z = 1.45 - 0.25 * e
    elif name == "whip_pan_right":
        e = ease_out(u)
        cx, cy, z = 420.0 + 1080.0 * e, 400.0, 1.22
    elif name == "whip_pan_left":
        e = ease_out(u)
        cx, cy, z = 1500.0 - 1080.0 * e, 400.0, 1.22
    elif name == "jumpscare_snap":
        at = float(opts.get("at", 0.55))
        if u < at:
            fx, fy = actor_body(target) if has_actors else (960.0, 400.0)
            cx, cy, z, rot = fx, fy, 1.15 + 0.12 * (u / max(0.05, at)), 0.0
        else:
            su = clamp((u - at) / 0.08, 0.0, 1.0)
            e = ease_out(su)
            fx, fy = thing_pt(thing_idx, 0.74) if has_things else actor_face(target)
            cx, cy = fx, fy
            z = 1.27 + 1.85 * e
            rot = 0.09 * e * math.sin((u - at) * 42.0)
    elif name == "ots_left_talk":
        e = ease_io(u)
        fx, fy = actor_face(target) if has_actors else (1120.0, 380.0)
        cx, cy, z = fx - 75.0, fy + 25.0, 1.72 + 0.14 * e
    elif name == "ots_right_talk":
        e = ease_io(u)
        fx, fy = actor_face(target) if has_actors else (800.0, 380.0)
        cx, cy, z = fx + 75.0, fy + 25.0, 1.72 + 0.14 * e

    return (cx + dx, cy + dy, z * z_mul, rot + float(opts.get("rot", 0.0)), bgm)


# ================================================================ 4. Universal Multi-Angle Perspective System
ANGLES = {
    "eye": "มุมระดับสายตาปกติ (Eye-Level)",
    "front": "มุมด้านหน้าปกติ (Front)",
    "reverse": "มุมย้อนกลับ 180° ผนัง/ฝั่งตรงข้ามจริง (True Reverse Shot สำหรับตัดสลับบทสนทนา)",
    "doorway": "มุมแง้มประตู / มองลอดกรอบประตู (Threshold / Doorway Peek POV)",
    "low": "มุมต่ำเงยขึ้น (True Low-Angle / Worm's-Eye ทำให้ตัวละคร/ผีดูสูงข่ม)",
    "high": "มุมสูงมองลง / มุมเพดาน (True High-Angle / Corner CCTV ทำให้ตัวละครดูตัวเล็ก/ถูกจ้องมอง)",
    "side_track": "มุมด้านข้างตามแนวทางเดิน/ถนน (Lateral Side-Tracking สำหรับตัวละครเดินคุย)",
    "top_down": "มุมบนสุดมองดิ่งลงพื้น (Bird's-Eye / God's-Eye Top-Down Floor Plan)",
    "3q_l": "มุมเฉียง 3/4 ด้านซ้าย (Oblique 3/4 พร้อมกรอบฉากหน้าซ้าย)",
    "3q_r": "มุมเฉียง 3/4 ด้านขวา (Oblique 3/4 พร้อมกรอบฉากหน้าขวา)",
    "dash_rev": "มุมย้อนจากคอนโซลหน้ารถ/กระจกมองหลัง (Dashboard Reverse POV มองผู้โดยสาร)",
    "ots_l": "มุมข้ามไหล่ฝั่งซ้าย (Over-the-Shoulder ซ้าย)",
    "ots_r": "มุมข้ามไหล่ฝั่งขวา (Over-the-Shoulder ขวา)",
    "dutch_l": "มุมเอียงดัตช์ซ้าย (Dutch Angle -7° เพิ่มความไม่สบายใจ)",
    "dutch_r": "มุมเอียงดัตช์ขวา (Dutch Angle +7° เพิ่มความไม่สบายใจ)",
}


def angle_cam_adjust(angle, cam, real_angle=False):
    """Apply subtle camera zoom/roll/vertical adjustments needed by a shot angle."""
    if not angle or angle in ("eye", "front"):
        return cam
    cx, cy, z, rot = cam[:4]
    bgm = cam[4] if len(cam) > 4 else 1.0
    if angle == "dutch_l":
        rot -= 0.125
        z = max(z, 1.14)
    elif angle == "dutch_r":
        rot += 0.125
        z = max(z, 1.14)
    elif angle == "ots_l":
        cx += 90.0 / max(z, 1.0)
        z = max(z, 1.24)
    elif angle == "ots_r":
        cx -= 90.0 / max(z, 1.0)
        z = max(z, 1.24)
    elif not real_angle:
        if angle == "low":
            cy -= 42.0 / max(z, 1.0)
            z = max(z, 1.10)
        elif angle == "high":
            cy += 48.0 / max(z, 1.0)
            z = max(z, 1.10)
        elif angle == "3q_l":
            cx += 55.0 / max(z, 1.0)
            z = max(z, 1.08)
        elif angle == "3q_r":
            cx -= 55.0 / max(z, 1.0)
            z = max(z, 1.08)
    return (cx, cy, z, rot, bgm)


def apply_layer_angle_tf(ctx, angle, p=1.0):
    """Transform a background location layer according to universal camera angle."""
    if not angle or angle in ("eye", "front", "dutch_l", "dutch_r", "top_down"):
        return
    if angle == "reverse":
        # Mirror background cleanly around world center x=960 -> true 180-deg reverse wall!
        ctx.translate(960.0, 0.0)
        ctx.scale(-1.0, 1.0)
        ctx.translate(-960.0, 0.0)
    elif angle == "low":
        # Lower horizon & stretch towering architecture upward
        ctx.translate(960.0, 680.0)
        ctx.scale(1.0 + 0.06 * p, 1.18)
        ctx.translate(-960.0, -610.0)
    elif angle == "high":
        # Raise horizon & expose deeper ground plane
        ctx.translate(960.0, 220.0)
        ctx.scale(1.04, 0.92)
        ctx.translate(-960.0, -140.0)
    elif angle == "3q_l":
        ctx.translate(-120.0 * p, 0.0)
    elif angle == "3q_r":
        ctx.translate(120.0 * p, 0.0)


def draw_topdown_floor(ctx, loc, t=0.0):
    """Render a true architectural Bird's-Eye / Top-Down floor plan for ANY location."""
    k = loc.k if loc else (1, 1, 1)
    tags = set((loc.tags if loc else []) + ([loc.layout] if loc else []))
    seed = zlib.crc32((loc.id if loc else "topdown").encode())
    R = random.Random(seed)
    P = Pen(ctx, k, ol=2.4)

    is_water = bool(tags & {"canal", "river", "beach", "sea", "reef", "canal_houses"})
    is_road = bool(tags & {"city", "street", "alley", "soi_alley", "rural_road", "night_market", "roadside_gas_station", "train_platform"})
    is_forest = bool(tags & {"forest", "forest_path", "deep_forest", "mountain_view", "village", "rice_field", "cemetery"})
    is_temple = bool(tags & {"temple", "temple_hall_inside", "funeral_sala", "shrine"})
    is_interior = bool(loc.interior if loc else False) or bool(tags & {"interior", "bedroom", "kitchen", "living_room", "office_floor", "dorm_room", "hospital", "hospital_ward", "classroom"})

    if is_water:
        src(ctx, lit((34, 62, 74), k)); ctx.paint()
        for i in range(18):
            y0 = 40 + i * 44
            P.line([(0, y0), (W, y0 + math.sin(t + i) * 14)], (58, 98, 114), 3, .35, smooth_=True)
        # Wooden pier planks on left/right
        P.rect(0, 0, 380, H, (108, 78, 52), shade=.35)
        P.rect(W - 380, 0, 380, H, (108, 78, 52), shade=.35)
        for y0 in range(20, H, 48):
            P.line([(0, y0), (380, y0)], (64, 44, 28), 3)
            P.line([(W - 380, y0), (W, y0)], (64, 44, 28), 3)
    elif is_road:
        src(ctx, lit((68, 70, 76), k)); ctx.paint()
        # Sidewalks + rooftops framing both sides of the road
        P.rect(0, 0, 360, H, (124, 120, 114))
        P.rect(W - 360, 0, 360, H, (124, 120, 114))
        P.rect(0, 0, 210, H, (92, 62, 54), shade=.4)
        P.rect(W - 210, 0, 210, H, (86, 76, 68), shade=.4)
        # Road dashed center line & crosswalk stripes
        for y0 in range(30, H, 110):
            P.rect(W / 2 - 12, y0, 24, 58, (226, 198, 72), False)
        for x0 in range(420, W - 420, 95):
            P.rect(x0, 310, 52, 160, (226, 224, 218), False, a=.72)
    elif is_temple:
        src(ctx, lit((148, 126, 102), k)); ctx.paint()
        for x0 in range(0, W + 1, 120):
            P.line([(x0, 0), (x0, H)], (96, 78, 60), 2.5)
        for y0 in range(0, H + 1, 120):
            P.line([(0, y0), (W, y0)], (96, 78, 60), 2.5)
        # Red ceremonial carpet runner down the center + pillar bases
        P.rect(W / 2 - 210, 0, 420, H, (132, 34, 38), shade=.35)
        P.line([(W / 2 - 188, 0), (W / 2 - 188, H)], (216, 178, 72), 6)
        P.line([(W / 2 + 188, 0), (W / 2 + 188, H)], (216, 178, 72), 6)
        for px in (360, W - 360):
            for py in (180, 620):
                P.circ(px, py, 48, (146, 36, 38), shade=.45)
    elif is_interior:
        wood = (118, 86, 58) if not (tags & {"hospital", "hospital_ward", "office_floor"}) else (178, 184, 186)
        src(ctx, lit(wood, k)); ctx.paint()
        step = 64 if wood[0] < 140 else 110
        for y0 in range(0, H + 1, step):
            P.line([(0, y0), (W, y0)], shade(wood, .65), 2.5)
        if wood[0] >= 140:
            for x0 in range(0, W + 1, step):
                P.line([(x0, 0), (x0, H)], shade(wood, .65), 2.5)
        # Room walls framing the top-down view
        P.rect(0, 0, W, 56, (44, 38, 36))
        P.rect(0, H - 56, W, 56, (44, 38, 36))
        P.rect(0, 0, 56, H, (44, 38, 36))
        P.rect(W - 56, 0, 56, H, (44, 38, 36))
        # Subtle center rug
        P.rect(560, 200, 800, 400, (124, 72, 64), r=12, shade=.3, a=.75)
    else:
        # Outdoor dirt path / grass courtyard seen from above + canopy crowns on edges
        src(ctx, lit((62, 82, 52), k)); ctx.paint()
        P.curve([(680, 0), (1240, 0), (1180, H), (740, H)], (126, 108, 84), shade=.3)
        for _ in range(10):
            tx = R.choice([R.uniform(40, 420), R.uniform(W - 420, W - 40)])
            ty = R.uniform(40, H - 40)
            tr = R.uniform(85, 165)
            P.circ(tx, ty, tr, (38, 68, 36), shade=.45)
            P.circ(tx - tr * .18, ty - tr * .18, tr * .65, (52, 88, 46), False, a=.6)

    # Overhead radial atmospheric lamp pool
    glow(ctx, W * 0.5, H * 0.5, 620, (255, 224, 166) if (loc and loc.M.get("lights")) else (176, 208, 226), 0.22)


def draw_ots_character(ctx, side, who, k=(1, 1, 1), t=0.0, blur=4.2):
    """Render an ACTUAL stickman character facing away (`view='back'`) in close-up foreground
    with natural dark foreground lighting and soft cinema Depth-of-Field blur.
    Replaces generic black silhouettes with real character hair, collar, clothes, and proportions.
    """
    from . import characters as CH
    from .core import Look
    cx = 250.0 if side < 0 else (W - 250.0)
    # Close-up foreground adult scale: head centered around y=485, shoulders sloping off bottom edge
    h = 920.0
    foot_y = 1225.0
    fg_k = tuple(clamp(v * 0.62, 0.12, 1.0) for v in k)

    s_ots = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c_ots = cairo.Context(s_ots)
    CH.draw(
        c_ots, who, cx, foot_y, h,
        t=t, k=fg_k, look=Look(t=t), pose="neutral",
        flip=(side > 0), view="back",
    )
    if blur and blur >= 0.6:
        s_ots = blur_cairo_surface(s_ots, blur)
    ctx.set_source_surface(s_ots, 0, 0)
    ctx.paint_with_alpha(0.96)


def draw_angle_foreground(ctx, angle, k=(1, 1, 1), ots_who=None, t=0.0, ots_blur=4.2, real_angle=False):
    """Draw foreground framing cues that reinforce the chosen camera angle."""
    if not angle or angle in ("eye", "front", "reverse", "dutch_l", "dutch_r", "doorway", "side_track", "dash_rev"):
        return
    if angle in ("ots_l", "ots_r"):
        s = -1 if angle == "ots_l" else 1
        # Render actual character back-view with real hair/clothes + soft cinema foreground DoF!
        who = ots_who if ots_who is not None else "man_office"
        draw_ots_character(ctx, s, who, k=k, t=t, blur=ots_blur)
    elif real_angle:
        # True architectural angle layers already include their own perspective foreground & lighting.
        return
    elif angle in ("3q_l", "3q_r"):
        # Near foreground architectural wall/pillar frame for 3/4 depth
        x0 = 0 if angle == "3q_l" else W - 185
        g = cairo.LinearGradient(x0, 0, x0 + (185 if angle == "3q_l" else -185), 0)
        g.add_color_stop_rgba(0, 0.03, 0.03, 0.05, 0.94)
        g.add_color_stop_rgba(0.75, 0.05, 0.05, 0.07, 0.78)
        g.add_color_stop_rgba(1, 0.05, 0.05, 0.07, 0.0)
        ctx.set_source(g)
        ctx.rectangle(0 if angle == "3q_l" else W - 240, 0, 240, H)
        ctx.fill()
    elif angle == "low":
        # Subtle dark ground shadow at bottom + overhead sky vignette reinforcing upward gaze
        g = cairo.LinearGradient(0, H - 170, 0, H)
        g.add_color_stop_rgba(0, 0, 0, 0, 0)
        g.add_color_stop_rgba(1, 0.02, 0.02, 0.04, 0.55)
        ctx.set_source(g); ctx.rectangle(0, H - 170, W, 170); ctx.fill()
    elif angle == "high":
        # Subtle overhead shadow ceiling rim reinforcing looking down
        g = cairo.LinearGradient(0, 0, 0, 190)
        g.add_color_stop_rgba(0, 0.02, 0.02, 0.04, 0.62)
        g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 190); ctx.fill()


# ================================================================ 5. True Depth-of-Field / Rack Focus Blur
def blur_cairo_surface(surf, radius):
    """Fast in-place BoxBlur/GaussianBlur on a Cairo ARGB32 surface for true DoF / Rack Focus."""
    r = float(radius or 0.0)
    if r < 0.6:
        return surf
    surf.flush()
    w, h = surf.get_width(), surf.get_height()
    buf = surf.get_data()
    # Downsample slightly for huge blur radii so 60fps stays snappy
    scale = 2 if r >= 4.0 else 1
    img = Image.frombuffer("RGBA", (w, h), buf, "raw", "BGRA", 0, 1).copy()
    if scale > 1:
        small = img.resize((max(1, w // scale), max(1, h // scale)), Image.BILINEAR)
        small = small.filter(ImageFilter.GaussianBlur(radius=r / scale))
        img = small.resize((w, h), Image.BILINEAR)
    else:
        img = img.filter(ImageFilter.GaussianBlur(radius=r))
    out = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    out_buf = out.get_data()
    raw = img.tobytes("raw", "BGRA")
    out_buf[:] = raw
    out.mark_dirty()
    return out


# ================================================================ 6. Cinematic Lens Polish
def draw_lens_fx(ctx, lens_cfg, t, k=(1, 1, 1)):
    """Optional lens treatments: anamorphic_flare, chromatic_ring, horror_vignette."""
    if not lens_cfg:
        return
    if isinstance(lens_cfg, str):
        lens_cfg = {lens_cfg: True}
    if lens_cfg.get("anamorphic_flare"):
        col = lens_cfg.get("flare_col", (96, 178, 255))
        fy = float(lens_cfg.get("flare_y", 260)) + math.sin(t * 0.9) * 14
        a = float(lens_cfg.get("flare_a", 0.22)) * (0.85 + 0.15 * math.sin(t * 3.1))
        g = cairo.LinearGradient(0, fy, W, fy)
        g.add_color_stop_rgba(0, col[0] / 255, col[1] / 255, col[2] / 255, 0)
        g.add_color_stop_rgba(0.35, col[0] / 255, col[1] / 255, col[2] / 255, a * 0.55)
        g.add_color_stop_rgba(0.50, 1.0, 0.98, 1.0, a)
        g.add_color_stop_rgba(0.65, col[0] / 255, col[1] / 255, col[2] / 255, a * 0.55)
        g.add_color_stop_rgba(1, col[0] / 255, col[1] / 255, col[2] / 255, 0)
        ctx.set_source(g)
        ctx.rectangle(0, fy - 18, W, 36)
        ctx.fill()
    if lens_cfg.get("chromatic"):
        # Subtle red/cyan anamorphic edge fringe
        a = float(lens_cfg.get("chromatic_a", 0.16))
        g1 = cairo.LinearGradient(0, 0, 110, 0)
        g1.add_color_stop_rgba(0, 0.95, 0.15, 0.20, a)
        g1.add_color_stop_rgba(1, 0.95, 0.15, 0.20, 0)
        ctx.set_source(g1); ctx.rectangle(0, 0, 110, H); ctx.fill()
        g2 = cairo.LinearGradient(W - 110, 0, W, 0)
        g2.add_color_stop_rgba(0, 0.12, 0.85, 0.95, 0)
        g2.add_color_stop_rgba(1, 0.12, 0.85, 0.95, a)
        ctx.set_source(g2); ctx.rectangle(W - 110, 0, 110, H); ctx.fill()
