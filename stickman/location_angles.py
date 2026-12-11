# -*- coding: utf-8 -*-
"""True 4-Angle Perspective Architecture System for all 177+ locations.

Every location layout gets an explicit 4-angle kit tailored to its spatial archetype:
  - Room / interior       : ("eye", "reverse", "doorway", "high")
  - Linear street/corridor: ("eye", "reverse", "side_track", "top_down")
  - Elevated / vertical   : ("eye", "low", "high", "reverse")
  - Open exterior / yard  : ("eye", "reverse", "3q_l", "low")
  - Vehicle interior      : ("eye", "dash_rev", "side_track", "low")

Angle 1 ("eye") always paints the layout's original base art unchanged.
Angles 2-4 paint genuine multi-layer pycairo perspective scenes matched to the
layout's material theme, lighting mood, props/scenery, and optional per-layout
custom angle hooks (`@layout(..., angles=dict(reverse=..., ...))`).
"""
import math, random, zlib
import cairo
from .core import *
from . import scenery as SC, props as PR
from . import set_paint as art

X0, X1, Y0, Y1 = -320, 2720, -160, 960

ANGLE_DESCRIPTIONS = {
    "eye": ("มุมหลักระดับสายตา", "Establishing main view"),
    "reverse": ("มุมย้อน 180° ผนัง/ฝั่งตรงข้ามจริง", "True 180-deg opposite wall / looking back"),
    "doorway": ("มุมแง้มประตู / ลอดกรอบประตู", "Threshold / doorway peek POV"),
    "high": ("มุมสูงกดลง / มุมเพดาน", "High-angle / corner CCTV looking down"),
    "low": ("มุมต่ำเงยขึ้น", "Dramatic low-angle / worm's-eye looking up"),
    "side_track": ("มุมด้านข้างตามแนวเดิน", "Lateral side-tracking walk-and-talk view"),
    "top_down": ("มุมสูง Bird's-Eye มองดิ่งลงพื้น", "Architectural Bird's-Eye floor plan"),
    "3q_l": ("มุมเฉียง 3/4 กรอบฉากหน้าซ้าย", "Oblique 3/4 perspective with left foreground frame"),
    "3q_r": ("มุมเฉียง 3/4 กรอบฉากหน้าขวา", "Oblique 3/4 perspective with right foreground frame"),
    "dash_rev": ("มุมย้อนจากหน้ารถ / กระจกมองหลัง", "Dashboard front-reverse POV looking back at passengers"),
}

REAL_PAINTED_ANGLES = frozenset((
    "reverse", "doorway", "high", "low", "side_track", "top_down", "3q_l", "3q_r", "dash_rev",
))

ARCHETYPE_KITS = {
    "room": ("eye", "reverse", "doorway", "high"),
    "corridor": ("eye", "reverse", "side_track", "top_down"),
    "vertical": ("eye", "low", "high", "reverse"),
    "open": ("eye", "reverse", "3q_l", "low"),
    "vehicle": ("eye", "dash_rev", "side_track", "low"),
}

# Explicit archetype overrides where tag heuristics could be ambiguous
_ARCHETYPE_OVERRIDES = {
    # Vehicles
    "bus_interior": "vehicle",
    "ang_car_interior_back": "vehicle",
    # Vertical / elevated
    "under_house": "vertical",
    "rooftop": "vertical",
    "mountain_view": "vertical",
    "exp_rooftop_bar": "vertical",
    "exp_storm_lighthouse": "vertical",
    "exp_dragon_peak": "vertical",
    "rescue": "vertical",
    "weather": "vertical",
    "tide_lens": "vertical",
    "grove_coil": "vertical",
    "echo_reed": "vertical",
    "echo_vane": "vertical",
    "dune_coil": "vertical",
    "frost_coil": "vertical",
    "atlas_cable_gondola": "vertical",
    "atlas_sandstone_steps": "vertical",
    "atlas_pigeon_loft": "vertical",
    "atlas_roof_apiary": "vertical",
    "atlas_orrery": "vertical",
    "atlas_balloon_post": "vertical",
    "atlas_cloud_ferry": "vertical",
    "ang_thai_house_stairs_low": "vertical",
    "ang_thai_house_stairs_high": "vertical",
    "ang_rooftop_low_sky": "vertical",
    # Linear corridors / streets / alleys / platforms / canals / tunnels
    "soi_alley": "corridor",
    "city_street": "corridor",
    "rural_road": "corridor",
    "hospital": "corridor",
    "train_platform": "corridor",
    "rail": "corridor",
    "canal_houses": "corridor",
    "overpass": "corridor",
    "roadside_gas_station": "corridor",
    "exp_bts_station": "corridor",
    "exp_crime_alley": "corridor",
    "exp_asylum_corridor": "corridor",
    "exp_catacomb_tunnel": "corridor",
    "exp_samurai_street": "corridor",
    "exp_cyberpunk_street": "corridor",
    "atlas_mangrove_walk": "corridor",
    "atlas_lava_tube": "corridor",
    "atlas_noodle_dryer": "corridor",
    "atlas_night_tram": "corridor",
    "atlas_jelly_gallery": "corridor",
    "atlas_clock_escapement": "corridor",
    "atlas_mirror_maze": "corridor",
    "ang_corridor_deep_pov": "corridor",
    "ang_street_topdown": "corridor",
    # Rooms that have interior tag in tags even if spec['interior'] is False
    "exp_cafe_hipster": "room",
    "exp_shopping_mall": "room",
    "exp_police_station": "room",
    "exp_airport_gate": "room",
    "exp_esports_arena": "room",
    "exp_detective_office": "room",
    "exp_morgue_room": "room",
    "exp_haunted_mansion": "room",
    "exp_palace_throne": "room",
    "exp_medieval_tavern": "room",
    "exp_starship_bridge": "room",
    "exp_sci_fi_lab": "room",
    "exp_magic_academy": "room",
    "ang_thai_house_reverse": "room",
    "ang_interrogation_ots": "room",
    # Open exteriors
    "ang_courtyard_topdown": "open",
    "ang_forest_canopy_low": "open",
}


def get_archetype(layout_name, spec=None):
    if layout_name in _ARCHETYPE_OVERRIDES:
        return _ARCHETYPE_OVERRIDES[layout_name]
    spec = spec or {}
    tags = set(spec.get("tags", []))
    if spec.get("interior") or "interior" in tags:
        if tags & {"corridor", "tunnel"}:
            return "corridor"
        return "room"
    if tags & {"one-point", "street", "road", "alley", "canal", "station", "rail", "bridge"}:
        return "corridor"
    if tags & {"rooftop", "roof", "mountain", "cliff", "mesa"}:
        return "vertical"
    return "open"


def get_kit(layout_name, spec=None):
    spec = spec or {}
    if spec.get("angle_kit"):
        return tuple(spec["angle_kit"])
    return ARCHETYPE_KITS[get_archetype(layout_name, spec)]


# ================================================================ Material & Theme Palette Resolver
def _theme(layout_name, spec):
    """Derive rich architectural materials & visual motifs for any of the 177 layouts."""
    tags = set(spec.get("tags", [])) | {layout_name}
    th = spec.get("th", "")
    seed = zlib.crc32(layout_name.encode())

    # Base palette dictionary: wall, wall2, trim, floor, floor2, ceiling, accent, outdoor_ground, kind, style
    t = dict(
        style="thai_wood",
        wall=(138, 98, 66), wall2=(104, 72, 48), trim=(74, 48, 30),
        floor=(112, 78, 52), floor2=(84, 56, 36), ceil=(66, 46, 32),
        accent=(212, 162, 82), lamp=(255, 212, 134),
        ground=(92, 98, 68), road=(88, 86, 84), water=False,
        kind="planks", neon=False, horror=bool(tags & {"horror", "abandoned", "asylum", "morgue", "cemetery", "dungeon"}),
        seed=seed,
    )

    if tags & {"scifi", "orbital", "cyberpunk", "exp_starship_bridge", "exp_sci_fi_lab", "exp_esports_arena", "exp_cyberpunk_street"}:
        t.update(style="scifi", wall=(58, 72, 92), wall2=(40, 50, 68), trim=(96, 126, 152),
                 floor=(50, 58, 72), floor2=(34, 40, 52), ceil=(32, 40, 54),
                 accent=(82, 226, 255), lamp=(132, 234, 255), ground=(48, 54, 68),
                 road=(42, 46, 58), kind="panels", neon=True)
    elif tags & {"hospital", "medical", "hospital_ward", "exp_morgue_room", "exp_asylum_corridor"}:
        t.update(style="hospital", wall=(204, 214, 208), wall2=(134, 166, 156), trim=(92, 118, 112),
                 floor=(178, 186, 184), floor2=(142, 152, 150), ceil=(192, 200, 198),
                 accent=(86, 154, 144), lamp=(228, 246, 244), kind="tiles")
        if t["horror"]:
            t.update(wall=(156, 168, 154), wall2=(92, 114, 100), floor=(132, 138, 130), lamp=(188, 224, 196))
    elif tags & {"temple", "temple_hall_inside", "funeral_sala", "exp_palace_throne", "exp_crematorium_yard", "shrine"}:
        t.update(style="temple", wall=(164, 52, 46), wall2=(216, 204, 182), trim=(216, 174, 72),
                 floor=(142, 112, 86), floor2=(116, 38, 40), ceil=(112, 34, 34),
                 accent=(234, 192, 84), lamp=(255, 204, 116), ground=(154, 138, 110), kind="tiles")
    elif tags & {"cave", "dungeon", "exp_catacomb_tunnel", "exp_crystal_cavern", "tide_reed", "atlas_salt_cathedral",
                 "atlas_lava_tube", "atlas_amber_vault", "atlas_underground_lake", "atlas_cheese_cave"}:
        t.update(style="cave", wall=(78, 76, 84), wall2=(54, 52, 60), trim=(42, 40, 48),
                 floor=(68, 66, 72), floor2=(48, 46, 52), ceil=(44, 42, 50),
                 accent=(126, 214, 232) if "magic" in tags or "crystal" in layout_name else (228, 168, 92),
                 lamp=(144, 224, 248) if "magic" in tags or "crystal" in layout_name else (246, 182, 108),
                 ground=(72, 68, 74), kind="stone")
    elif tags & {"bathroom", "thai_bathroom"}:
        t.update(style="bathroom", wall=(196, 212, 214), wall2=(118, 158, 168), trim=(84, 112, 122),
                 floor=(152, 174, 178), floor2=(118, 142, 148), ceil=(184, 196, 198),
                 accent=(94, 152, 166), lamp=(232, 244, 246), kind="tiles")
    elif tags & {"shop", "store", "convenience_store", "exp_shopping_mall", "exp_cafe_hipster", "exp_airport_gate"}:
        t.update(style="modern_shop", wall=(222, 218, 208), wall2=(178, 184, 186), trim=(74, 86, 98),
                 floor=(196, 192, 184), floor2=(166, 164, 158), ceil=(210, 212, 214),
                 accent=(64, 156, 114) if "convenience" in layout_name else (218, 144, 72),
                 lamp=(248, 246, 234), kind="tiles", neon=("convenience" in layout_name))
    elif tags & {"office", "office_floor", "dorm_room", "classroom", "exp_police_station", "exp_detective_office",
                 "ang_interrogation_ots", "museum", "lab"}:
        t.update(style="modern_room", wall=(198, 196, 186), wall2=(142, 148, 152), trim=(72, 76, 82),
                 floor=(148, 134, 116), floor2=(118, 108, 96), ceil=(186, 188, 186),
                 accent=(88, 134, 172), lamp=(244, 240, 224), kind="plaster")
    elif tags & {"gothic", "medieval", "fantasy", "magic", "exp_haunted_mansion", "exp_medieval_tavern",
                 "exp_magic_academy", "exp_ancient_ruins"}:
        t.update(style="gothic", wall=(96, 84, 78), wall2=(68, 56, 52), trim=(54, 40, 36),
                 floor=(92, 76, 66), floor2=(64, 52, 46), ceil=(56, 46, 44),
                 accent=(188, 136, 74), lamp=(255, 194, 108), ground=(96, 88, 72), kind="stone")
    elif tags & {"sea", "beach", "river", "canal", "dock", "lagoon", "coast", "reef", "wetland",
                 "canal_houses", "exp_floating_market", "exp_pirate_deck"}:
        t.update(style="water", wall=(124, 92, 64), wall2=(88, 66, 48), trim=(62, 46, 34),
                 floor=(118, 88, 62), floor2=(84, 62, 44), ceil=(76, 58, 44),
                 accent=(86, 156, 176), lamp=(255, 208, 128), ground=(158, 146, 114), water=True, kind="planks")
    elif tags & {"dunes", "mesa", "sundial", "spring", "wellshaft", "awnings"} or layout_name.startswith("dune_"):
        t.update(style="desert", wall=(194, 154, 106), wall2=(156, 116, 74), trim=(112, 76, 46),
                 floor=(178, 142, 98), floor2=(142, 108, 70), ceil=(134, 98, 64),
                 accent=(216, 126, 62), lamp=(255, 204, 124), ground=(196, 158, 104), road=(168, 132, 86), kind="plaster")
    elif layout_name.startswith("frost_") or tags & {"icecut", "glasshall", "seracs", "lodge"}:
        t.update(style="frost", wall=(152, 178, 196), wall2=(110, 138, 158), trim=(74, 98, 118),
                 floor=(176, 198, 212), floor2=(136, 162, 180), ceil=(128, 154, 174),
                 accent=(138, 224, 246), lamp=(220, 242, 255), ground=(196, 214, 224), road=(156, 178, 194), kind="stone")
    elif tags & {"city", "street", "soi_alley", "overpass", "rooftop", "roadside_gas_station", "train_platform",
                 "exp_bts_station", "exp_crime_alley", "exp_rooftop_bar", "night_market", "market"}:
        t.update(style="thai_city", wall=(166, 158, 146), wall2=(126, 120, 114), trim=(74, 72, 74),
                 floor=(108, 108, 112), floor2=(84, 84, 88), ceil=(76, 78, 84),
                 accent=(226, 152, 68), lamp=(255, 206, 126), ground=(114, 112, 108), road=(78, 80, 86), kind="plaster")
    elif tags & {"forest", "deep_forest", "forest_path", "cemetery", "village", "field", "farm", "mountain", "garden", "grove"}:
        t.update(style="nature", wall=(126, 92, 62), wall2=(92, 66, 44), trim=(64, 44, 30),
                 floor=(104, 78, 52), floor2=(76, 56, 38), ceil=(60, 44, 32),
                 accent=(126, 164, 88), lamp=(255, 204, 116), ground=(84, 102, 66), road=(148, 118, 84), kind="planks")

    if "bus" in tags or "bus" in layout_name:
        t["vehicle_kind"] = "bus"
    elif "car" in layout_name:
        t["vehicle_kind"] = "car"
    t["is_forest"] = bool(tags & {"forest", "deep_forest", "forest_path", "cemetery", "grove", "thicket", "canopy", "ang_forest_canopy_low"})
    t["is_market"] = bool(tags & {"market", "night_market", "festival", "food", "exp_moo_kratha", "exp_temple_fair", "exp_ayutthaya_market"})
    t["is_thai_house"] = bool(tags & {"bedroom", "kitchen", "living_room", "under_house", "abandoned_house", "attic", "grocery_shop", "ang_thai_house_reverse"})
    t["is_station"] = bool(tags & {"train_platform", "rail", "station", "exp_bts_station"})
    t["is_night_city"] = bool(tags & {"city", "soi_alley", "overpass", "rooftop", "exp_crime_alley", "exp_cyberpunk_street", "exp_rooftop_bar"})
    t["tags"] = tags
    t["name"] = layout_name
    t["th"] = th
    return t


def _is_night(M):
    return bool(M.get("lights")) or bool(M.get("win_night")) or M.get("grade") == "cold"


def _paint_sky(c, M, y_horizon=540, seed=19):
    from . import locations as L
    L.sky(c, M, y_horizon, seed=seed)


def _paint_outdoor_vista(c, M, T, y_hor=480, show_buildings=False, show_water=False):
    """Reusable atmospheric outdoor vista for looking through windows, open doors, or reverse exteriors."""
    from . import locations as L
    _paint_sky(c, M, y_hor + 60, seed=(T["seed"] % 97) + 13)
    art.ridge(c, M, y_hor - 25, 165, (T["seed"] % 41) + 7)
    if show_water or T["water"]:
        vgrad(c, (X0, y_hor - 10, X1, Y1), [
            (0, mix(lit((44, 78, 96), M["k"]), M["haze"], .35)),
            (.5, lit((34, 66, 84), M["k"])),
            (1, lit((22, 44, 58), M["k"])),
        ])
        P = Pen(c, M["k"], ol=2.0)
        for ry in range(int(y_hor + 25), Y1, 38):
            P.line([(X0, ry), (X1, ry)], (146, 188, 206), 2.2, .22)
    else:
        L.treeline(c, M, y_hor + 10, 145, (T["seed"] % 53) + 5, .58)
        L.ground(c, M, y_hor, T["ground"], (T["seed"] % 29) + 3)
    if show_buildings or T["is_night_city"]:
        R = random.Random(T["seed"] + 404)
        P = Pen(c, M["k"], ol=2.0)
        for bx in range(X0, X1, 150):
            bw = R.randint(105, 165)
            bh = R.randint(150, 340)
            col = mix(lit((68, 76, 88), M["k"]), M["haze"], .42)
            P.rect(bx, y_hor - bh + 20, bw, bh, col, False)
            if _is_night(M):
                for wy in range(y_hor - bh + 45, y_hor - 20, 36):
                    for wx in range(bx + 18, bx + bw - 22, 30):
                        if R.random() < .42:
                            P.rect(wx, wy, 14, 20, T["lamp"], False, a=.68)


def _wall_surface(c, M, T, x0, y0, w, h, col=None, kind=None):
    """Paint textured architectural wall rectangle matching theme material."""
    col = lit(col or T["wall"], M["k"])
    kind = kind or T["kind"]
    vgrad(c, (x0, y0, x0 + w, y0 + h), [(0, shade(col, .74)), (.65, col), (1, shade(col, .84))])
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    if kind == "planks":
        step = 56
        for i, xx in enumerate(range(int(x0), int(x0 + w) + step, step)):
            src(c, shade(col, .90 + ((i * 37 + T["seed"]) % 11) / 65))
            c.rectangle(xx, y0, step - 2, h); c.fill()
            src(c, shade(col, .52)); c.rectangle(xx + step - 2, y0, 2, h); c.fill()
    elif kind == "tiles":
        step = 54
        for xx in range(int(x0), int(x0 + w), step):
            round_line(c, [(xx, y0), (xx, y0 + h)], shade(col, .76), 1.4, .55)
        for yy in range(int(y0), int(y0 + h), step):
            round_line(c, [(x0, yy), (x0 + w, yy)], shade(col, .76), 1.4, .55)
    elif kind == "stone":
        paint_noise(c, (x0, y0, x0 + w, y0 + h), shade(col, .66), 120, .42, (T["seed"] % 71) + 9, gamma=1.5, ss=.28)
        for yy in range(int(y0), int(y0 + h), 62):
            round_line(c, [(x0, yy), (x0 + w, yy)], shade(col, .58), 2.0, .45)
    elif kind == "panels":
        for xx in range(int(x0), int(x0 + w), 140):
            round_line(c, [(xx, y0), (xx, y0 + h)], shade(col, .52), 3.0, .65)
            round_line(c, [(xx + 3, y0), (xx + 3, y0 + h)], mix(col, T["accent"], .35), 1.2, .45)
        round_line(c, [(x0, y0 + h * .45), (x0 + w, y0 + h * .45)], T["accent"], 2.4, .38 if _is_night(M) else .18)
    else:
        paint_noise(c, (x0, y0, x0 + w, y0 + h), shade(col, .78), 200, .32, (T["seed"] % 59) + 3, gamma=1.4, ss=.28)
    c.restore()


def _persp_floor(c, M, T, fy=630, vx=960, col=None, kind=None):
    """Converging 1-point architectural floor from y=fy down to Y1."""
    fc = lit(col or T["floor"], M["k"])
    kind = kind or T["kind"]
    vgrad(c, (X0, fy, X1, Y1), [(0, shade(fc, .72)), (.28, fc), (1, shade(fc, .64))])
    for depth in (.09, .22, .40, .66, .95):
        yy = fy + (Y1 - fy) * depth
        round_line(c, [(X0, yy), (X1, yy)], shade(fc, .58), 1.2 + depth * 1.4, .58)
    step = 110 if kind != "tiles" else 92
    for x in range(X0 - 400, X1 + 400, step):
        round_line(c, [(x, fy), (vx + (x - vx) * 2.15, Y1)], shade(fc, .62), 1.8, .64)
    vgrad(c, (X0, fy, X1, fy + 85), [(0, (0, 0, 0), .32), (1, (0, 0, 0), 0)])


def _ceiling_lamp(c, M, T, x=960, y0=60, y1=145, glow_r=380):
    P = Pen(c, M["k"], ol=2.2)
    P.line([(x, y0), (x, y1)], (36, 36, 40), 3.2)
    if T["style"] in ("hospital", "modern_shop", "modern_room", "scifi"):
        P.rect(x - 135, y1, 270, 18, (226, 232, 236) if _is_night(M) else (186, 192, 194), r=4)
        if _is_night(M):
            glow(c, x, y1 + 30, glow_r, T["lamp"], .32)
    else:
        P.poly([(x - 42, y1 + 18), (x + 42, y1 + 18), (x + 20, y1 - 2), (x - 20, y1 - 2)], T["trim"])
        P.circ(x, y1 + 22, 12, T["lamp"] if _is_night(M) else (228, 224, 212))
        if _is_night(M):
            glow(c, x, y1 + 42, glow_r, T["lamp"], .36)


# ================================================================ 1. REVERSE ANGLE (True 180° opposite view)
def _build_reverse(loc):
    M = loc.M
    T = _theme(loc.layout, loc._spec)
    arch = get_archetype(loc.layout, loc._spec)
    R = random.Random(T["seed"] + 101)

    if arch == "room":
        def outside(c):
            _paint_outdoor_vista(c, M, T, y_hor=470, show_buildings=T["is_night_city"], show_water=T["water"])

        def opposite_wall(c):
            P = Pen(c, M["k"], ol=2.4)
            fy = loc.floor_y
            _wall_surface(c, M, T, X0, Y0, X1 - X0, fy - Y0)
            # Side perspective walls + ceiling plane converging inward for genuine room enclosure
            P.poly([(X0, Y0), (220, 72), (220, fy), (X0, fy + 165)], shade(T["wall"], .66), False)
            P.poly([(X1, Y0), (1700, 72), (1700, fy), (X1, fy + 165)], shade(T["wall"], .62), False)
            P.poly([(X0, Y0), (X1, Y0), (1700, 72), (220, 72)], T["ceil"], False)
            P.rect(220, 68, 1480, 14, T["trim"], False)
            P.rect(X0, fy - 24, X1 - X0, 24, T["trim"], False)
            _persp_floor(c, M, T, fy, vx=960)

            # Wainscoting for hospital/modern/temple
            if T["style"] in ("hospital", "modern_room", "temple", "bathroom"):
                P.rect(220, fy - 190, 1480, 166, T["wall2"], False)
                P.rect(220, fy - 194, 1480, 6, T["trim"], False)

            # Architectural opposite-wall focal feature: entrance door + side window/exit
            if T["style"] == "modern_shop":
                # Glass storefront entrance looking out to the street!
                c.save(); c.rectangle(580, 165, 760, fy - 165); c.clip()
                c.set_operator(cairo.OPERATOR_CLEAR); c.paint()
                c.restore()
                P.rect(575, 160, 770, 16, T["trim"])
                for gx in (580, 830, 1090, 1340):
                    P.rect(gx - 7, 165, 14, fy - 165, T["trim"])
                P.rect(580, 178, 760, 28, T["accent"], False, a=.85)
                P.rect(860, 385, 14, 88, (218, 224, 228))
                P.rect(1046, 385, 14, 88, (218, 224, 228))
                # Cashier/display shelves flanking entrance
                PR.REG.draw(c, "store_shelf", 385, fy + 10, 290, k=M["k"])
                PR.REG.draw(c, "drink_fridge", 1535, fy + 10, 310, k=M["k"])
            elif T["style"] == "hospital":
                # Double hospital swing doors with circular porthole windows + exit sign
                P.rect(710, 195, 500, fy - 195, (148, 174, 168), shade=.32)
                P.line([(960, 195), (960, fy)], (64, 82, 78), 4)
                for px in (835, 1085):
                    P.circ(px, 345, 42, (28, 42, 46))
                    P.circ(px, 345, 36, (176, 206, 202) if not _is_night(M) else (88, 132, 118), False, a=.45)
                P.rect(895, 132, 130, 34, (44, 152, 92), r=5)
                if _is_night(M):
                    glow(c, 960, 150, 150, (88, 236, 136), .28)
                PR.REG.draw(c, "locker_row", 390, fy + 8, 260, k=M["k"])
                PR.REG.draw(c, "wheelchair", 1490, fy + 18, 210, k=M["k"])
            elif T["style"] == "temple":
                # Ornate red temple double doors looking out to temple courtyard + red pillars
                c.save(); c.rectangle(740, 170, 440, fy - 170); c.clip()
                c.set_operator(cairo.OPERATOR_CLEAR); c.paint()
                c.restore()
                P.poly([(740, 170), (610, 195), (610, fy + 38), (740, fy)], (146, 36, 38), shade=.4)
                P.poly([(1180, 170), (1310, 195), (1310, fy + 38), (1180, fy)], (146, 36, 38), shade=.4)
                P.rect(724, 154, 472, 20, T["accent"])
                for px in (410, 1510):
                    P.rect(px - 36, 72, 72, fy - 72, (152, 34, 38), shade=.45)
                    P.rect(px - 44, 72, 88, 34, T["accent"])
            elif T["style"] == "scifi":
                # Hexagonal airlock bulkhead door + glowing strip lights
                P.poly([(720, 175), (1200, 175), (1260, 235), (1260, fy), (660, fy), (660, 235)], (72, 88, 108), shade=.4)
                P.line([(960, 175), (960, fy)], (28, 36, 48), 5)
                P.rect(680, 210, 22, fy - 240, T["accent"], False, a=.65)
                P.rect(1218, 210, 22, fy - 240, T["accent"], False, a=.65)
                if _is_night(M):
                    glow(c, 960, 380, 320, T["accent"], .22)
            elif T["style"] == "cave":
                # Cave mouth / arched stone tunnel looking back toward outside light
                c.save()
                c.move_to(720, fy); c.curve_to(720, 195, 1200, 195, 1200, fy); c.close_path(); c.clip()
                c.set_operator(cairo.OPERATOR_CLEAR); c.paint()
                c.restore()
                P.line([(690, fy), (705, 220), (960, 145), (1215, 220), (1230, fy)], T["wall2"], 26, smooth_=True)
                if _is_night(M):
                    glow(c, 960, 340, 340, T["lamp"], .22)
            else:
                # Thai wooden house / modern room reverse wall: ajar entrance door + rear window + light switch/clock
                door_x = 760
                c.save(); c.rectangle(door_x, 195, 260, fy - 195); c.clip()
                c.set_operator(cairo.OPERATOR_CLEAR); c.paint()
                c.restore()
                P.rect(door_x - 14, 182, 288, 18, T["trim"])
                P.rect(door_x - 14, 182, 16, fy - 182, T["trim"])
                P.rect(door_x + 258, 182, 16, fy - 182, T["trim"])
                # Half-open wooden door swung inward for depth
                P.poly([(door_x, 195), (door_x - 108, 218), (door_x - 108, fy + 36), (door_x, fy)],
                       shade(T["wall"], .84), shade=.42)
                P.circ(door_x - 86, 445, 7, T["accent"])
                # Rear shuttered/curtained window on the right side
                from . import locations as L
                L.window(c, M, 1210, 215, 290, 210, bars=3 if T["horror"] else 0, shutters=T["kind"] == "planks")
                # Wall clock & calendar on left wall
                PR.REG.draw(c, "wall_clock", 455, 315, 92, k=M["k"])
                PR.REG.draw(c, "calendar", 455, 470, 118, k=M["k"])

            _ceiling_lamp(c, M, T, 960, 72, 142)

        return [(.48, outside), (1.0, opposite_wall)]

    if arch == "corridor":
        # True 1-point reverse looking BACK down the alley / corridor / platform / canal / road
        def far_back(c):
            if loc.interior:
                src(c, lit(shade(T["wall"], .42), M["k"])); c.paint()
            else:
                _paint_outdoor_vista(c, M, T, y_hor=465, show_buildings=T["is_night_city"], show_water=T["water"])

        def tunnel_rev(c):
            P = Pen(c, M["k"], ol=2.3)
            vx, vy = 960, 445
            if T["water"]:
                # Canal looking back: wooden stilt houses lining BOTH banks in 1-point perspective + footbridge + reflections!
                vgrad(c, (X0, vy, X1, Y1), [(0, lit((38, 70, 86), M["k"])), (.55, lit((28, 56, 72), M["k"])), (1, lit((18, 38, 52), M["k"]))])
                for ry in range(vy + 18, Y1, 26):
                    P.line([(vx - 260 - (ry - vy) * .9, ry), (vx + 260 + (ry - vy) * .9, ry)], (124, 168, 186), 2.0, .18)
                # Distant arched wooden footbridge spanning canal
                P.poly([(vx - 230, vy - 18), (vx - 90, vy - 56), (vx + 90, vy - 56), (vx + 230, vy - 18),
                        (vx + 230, vy + 4), (vx + 90, vy - 34), (vx - 90, vy - 34), (vx - 230, vy + 4)], (118, 86, 58))
                for bx in range(vx - 190, vx + 200, 38):
                    P.line([(bx, vy - 58), (bx, vy - 26)], (84, 58, 38), 3)
                # Converging wooden stilt houses & walkways on left and right canal banks
                for side in (-1, 1):
                    # Continuous wooden walkway deck receding to vanishing point
                    P.poly([(vx + side * 195, vy + 4), (vx + side * 780, Y1),
                            (X1 if side > 0 else X0, Y1), (X1 if side > 0 else X0, vy + 80)], (104, 74, 48), shade=.32)
                    # Stilt posts dipping into water
                    for k in range(5):
                        u = (k + .25) / 5.0
                        px = vx + side * (210 + 620 * (u ** 1.35))
                        py = vy + 10 + (Y1 - vy) * (u ** 1.35)
                        P.rect(px - 6 * (1 + u), py - 10, 12 * (1 + u), 85 + 95 * u, (68, 46, 30))
                    # Continuous perspective wooden house facades & overhanging pitched roofs
                    for k in range(4):
                        u0, u1 = k / 4.0, (k + .98) / 4.0
                        x_far = vx + side * (230 + 780 * (u0 ** 1.32))
                        x_near = vx + side * (230 + 780 * (u1 ** 1.32))
                        yb_far = vy + 18 + 310 * (u0 ** 1.32)
                        yb_near = vy + 18 + 310 * (u1 ** 1.32)
                        yt_far = vy - 120 - 320 * (u0 ** 1.32)
                        yt_near = vy - 120 - 320 * (u1 ** 1.32)
                        c_b = (128, 92, 62) if k % 2 == 0 else (112, 78, 52)
                        P.poly([(x_far, yt_far), (x_near, yt_near), (x_near, yb_near), (x_far, yb_far)], c_b, shade=.36)
                        # Overhanging tiled eaves
                        P.poly([(x_far - side * 16, yt_far + 26), (x_near - side * 34, yt_near + 52),
                                (x_near, yt_near - 28), (x_far, yt_far - 14)], (126, 60, 44), shade=.35)
                        # Warm glowing riverside window & water reflection
                        if _is_night(M) or M.get("celestial") == "sunset":
                            mx = (x_far + x_near) * .5
                            my = (yt_far + yt_near) * .5 + (yb_far - yt_far) * .32
                            ww = max(14, abs(x_near - x_far) * .28)
                            wh = max(18, (yb_far - yt_far) * .22)
                            P.rect(mx - ww / 2, my - wh / 2, ww, wh, T["lamp"], r=3, a=.78)
                            glow(c, mx, my, 120 + 80 * u1, T["lamp"], .22)
                            glow(c, vx + side * (140 + 380 * u1), yb_near + 36, 95, T["lamp"], .18)
                if "longtail_boat" in PR.REG:
                    PR.REG.draw(c, "longtail_boat", vx + 30, vy + 245, 130, k=M["k"])
            elif loc.interior:
                # Interior corridor looking back toward bright/dim entrance doorway
                P.poly([(X0, Y0), (vx - 210, vy - 165), (vx - 210, vy + 115), (X0, Y1)], T["wall"], shade=.4)
                P.poly([(X1, Y0), (vx + 210, vy - 165), (vx + 210, vy + 115), (X1, Y1)], shade(T["wall"], .92), shade=.4)
                P.poly([(X0, Y0), (X1, Y0), (vx + 210, vy - 165), (vx - 210, vy - 165)], T["ceil"], shade=.3)
                P.poly([(X0, Y1), (vx - 210, vy + 115), (vx + 210, vy + 115), (X1, Y1)], T["floor"], shade=.35)
                # Far exit doorway at vanishing point
                P.rect(vx - 140, vy - 135, 280, 250, (24, 30, 36) if _is_night(M) else (196, 212, 220))
                if _is_night(M):
                    glow(c, vx, vy - 10, 280, T["lamp"], .28)
                # Receding door frames & ceiling light strips
                for k in range(1, 5):
                    u = k / 5.0
                    xl = vx - 210 - (vx - 210 - X0) * (u ** 1.55)
                    xr = vx + 210 + (X1 - (vx + 210)) * (u ** 1.55)
                    yt = vy - 165 - (vy - 165 - Y0) * (u ** 1.55)
                    yb = vy + 115 + (Y1 - (vy + 115)) * (u ** 1.55)
                    P.line([(xl, yt), (xl, yb)], T["trim"], 3 + 4 * u)
                    P.line([(xr, yt), (xr, yb)], T["trim"], 3 + 4 * u)
                    P.line([(xl, yb), (xr, yb)], shade(T["floor"], .62), 2 + 2 * u, .65)
                    lw = 80 + 180 * u
                    P.rect(vx - lw / 2, yt + 10, lw, 10 + 8 * u, T["lamp"] if _is_night(M) else (220, 224, 226), r=3)
            else:
                # Outdoor street/soi/platform looking back toward main road mouth with TRUE vanishing-point rooflines!
                P.poly([(X0, Y1), (vx - 185, vy), (vx + 185, vy), (X1, Y1)], T["road"], shade=.32)
                # Sidewalks
                P.poly([(X0, Y1), (X0, vy + 195), (vx - 185, vy), (vx - 250, vy)], (134, 130, 124), shade=.3)
                P.poly([(X1, Y1), (X1, vy + 195), (vx + 185, vy), (vx + 250, vy)], (134, 130, 124), shade=.3)
                # Road center dashes converging back
                for k in range(6):
                    u0, u1 = k / 6.0, (k + 0.5) / 6.0
                    y0 = vy + (Y1 - vy) * (u0 ** 1.45)
                    y1 = vy + (Y1 - vy) * (u1 ** 1.45)
                    w0, w1 = 4 + 14 * u0, 4 + 14 * u1
                    P.poly([(vx - w0, y0), (vx + w0, y0), (vx + w1, y1), (vx - w1, y1)], (228, 198, 86), False)
                # Smoothly converging shophouse facades (continuous vanishing-point cornice, NO sawtooth!)
                for side in (-1, 1):
                    for k in range(5):
                        u0, u1 = k / 5.0, (k + 1.0) / 5.0
                        x_far = vx + side * (225 + 980 * (u0 ** 1.40))
                        x_near = vx + side * (225 + 980 * (u1 ** 1.40))
                        yb_far = vy + 380 * (u0 ** 1.40)
                        yb_near = vy + 380 * (u1 ** 1.40)
                        # True perspective roof line converging to (vx, vy - 18)
                        yt_far = vy - 185 - 420 * (u0 ** 1.40)
                        yt_near = vy - 185 - 420 * (u1 ** 1.40)
                        c_b = T["wall"] if (k + (side > 0)) % 2 == 0 else T["wall2"]
                        P.poly([(x_far, yt_far), (x_near, yt_near), (x_near, yb_near), (x_far, yb_far)], c_b, shade=.36)
                        # Ground-floor shop shutter + colored awning receding in perspective
                        ya_far = yb_far - (yb_far - yt_far) * .36
                        ya_near = yb_near - (yb_near - yt_near) * .36
                        P.poly([(x_far, ya_far), (x_near, ya_near), (x_near, yb_near), (x_far, yb_far)], shade(c_b, .58))
                        awn_col = T["accent"] if k % 2 == 0 else (68, 114, 148)
                        P.poly([(x_far, ya_far - 14), (x_near, ya_near - 26),
                                (x_near - side * 28, ya_near + 8), (x_far - side * 12, ya_far + 4)], awn_col, shade=.3)
                        # Upper windows + vertical neon/shop signs at night
                        if _is_night(M):
                            mx = (x_far + x_near) * .5
                            my = (yt_far + yt_near) * .5 + (yb_far - yt_far) * .28
                            ww = max(12, abs(x_near - x_far) * .34)
                            wh = max(14, (yb_far - yt_far) * .16)
                            if (k + (side > 0)) % 2 == 0:
                                P.rect(mx - ww / 2, my - wh / 2, ww, wh, T["lamp"], r=3, a=.74)
                                glow(c, mx, my, 120 + 90 * u1, T["lamp"], .20)
                            if k in (2, 3):
                                sx = x_near - side * 32
                                sy = ya_near - 95 * (1 + u1 * .5)
                                scol = (238, 92, 86) if side < 0 else (76, 198, 232)
                                P.rect(sx - 12, sy, 24, 68 * (1 + u1 * .4), scol, r=4, a=.88)
                                glow(c, sx, sy + 35, 130, scol, .20)
                # Overhead Thai utility poles & power cables arcing cleanly across alley
                for k in (1, 3):
                    u = k / 4.0
                    px = vx - (210 + 760 * (u ** 1.35))
                    py = vy + 360 * (u ** 1.35)
                    P.rect(px - 6, py - 420 * (.55 + u), 12 + 6 * u, 420 * (.55 + u), (64, 66, 70))
                for cy in (110, 145, 180):
                    P.line([(X0, cy - 30), (vx, cy + 48), (X1, cy - 25)], (24, 24, 28), 2.8, smooth_=True)

        return [(.50, far_back), (1.0, tunnel_rev)]

    # Open exterior / vertical / vehicle reverse: genuine opposite-facing vista with foreground depth
    def rev_far(c):
        _paint_outdoor_vista(c, M, T, y_hor=455, show_buildings=T["is_night_city"], show_water=T["water"])

    def rev_mid(c):
        P = Pen(c, M["k"], ol=2.3)
        # Reversed winding path receding toward back-left instead of right
        P.poly([(1180, 455), (1260, 455), (860, Y1), (340, Y1)], T["road"], False)
        if T["is_forest"]:
            for tx, th in ((210, 470), (540, 390), (1490, 420), (1760, 510)):
                SC.REG.draw(c, "tree_banyan" if tx > 1400 else "tree_dark", tx, 665 + (tx % 45), th, k=M["k"])
        elif T["style"] == "temple":
            SC.REG.draw(c, "temple_hall", 1380, 620, 360, k=M["k"])
            PR.REG.draw(c, "bell_temple" if "bell_temple" in PR.REG else "lantern_paper", 420, 610, 180, k=M["k"])
        elif T["is_market"]:
            for sx in (360, 1460):
                P.rect(sx - 180, 355, 360, 295, T["wall2"], shade=.35)
                P.poly([(sx - 210, 365), (sx + 210, 365), (sx + 185, 295), (sx - 185, 295)], T["accent"], shade=.35)
            P.line([(180, 250), (960, 325), (1740, 250)], (42, 38, 36), 4.0, smooth_=True)
            if _is_night(M):
                for lx in range(280, 1680, 140):
                    ly = 255 + 70 * math.sin((lx - 180) / 1560 * math.pi)
                    P.circ(lx, ly, 9, T["lamp"])
                    glow(c, lx, ly, 90, T["lamp"], .24)
        else:
            if "house_stilt" in SC.REG and T["style"] in ("thai_wood", "nature"):
                SC.REG.draw(c, "house_stilt", 1420, 635, 310, k=M["k"])
                SC.REG.draw(c, "banana_plant", 390, 675, 240, k=M["k"])
            else:
                # Reverse terrace / balustrade / architectural boundary wall
                P.rect(X0, 545, X1 - X0, 28, T["trim"], shade=.35)
                for bx in range(X0 + 40, X1, 130):
                    P.rect(bx, 570, 22, 110, T["wall2"])

    return [(.52, rev_far), (1.0, rev_mid)]


# ================================================================ 2. DOORWAY / THRESHOLD PEEK ANGLE
def _build_doorway(loc):
    M = loc.M
    T = _theme(loc.layout, loc._spec)
    fy = loc.floor_y

    def inner_room(c):
        P = Pen(c, M["k"], ol=2.3)
        # Room seen from outside an ajar doorway: oblique back wall + floor receding inside
        _wall_surface(c, M, T, 280, 90, 1360, fy - 135)
        P.poly([(280, 90), (1640, 90), (X1, Y0), (X0, Y0)], T["ceil"], False)
        _persp_floor(c, M, T, fy - 45, vx=1020)
        # Opposite interior window or focal prop inside the room
        from . import locations as L
        if T["style"] == "hospital":
            P.rect(280, fy - 190, 1360, 145, T["wall2"], False)
            if "bed_curtain_screen" in PR.REG:
                PR.REG.draw(c, "bed_curtain_screen", 830, fy - 20, 260, k=M["k"])
            if "wheelchair" in PR.REG:
                PR.REG.draw(c, "wheelchair", 1180, fy + 10, 195, k=M["k"])
        elif T["style"] == "modern_shop":
            # Modern 24h shop interior seen through glass entry door (NO bedroom window!)
            P.rect(280, 115, 1360, 28, T["accent"], False, a=.85)
            if "drink_fridge" in PR.REG:
                PR.REG.draw(c, "drink_fridge", 840, fy - 35, 315, k=M["k"])
            if "store_shelf" in PR.REG:
                PR.REG.draw(c, "store_shelf", 1190, fy - 25, 290, k=M["k"])
        elif T["style"] == "scifi":
            P.rect(760, 210, 440, 190, (26, 44, 62))
            P.rect(780, 230, 400, 150, T["accent"], False, a=.25)
        else:
            L.window(c, M, 980, 195, 290, 200, bars=2 if T["horror"] else 0, shutters=T["kind"] == "planks")
            if T["is_thai_house"] and "table_low" in PR.REG:
                PR.REG.draw(c, "table_low", 1120, fy + 8, 125, k=M["k"])
        _ceiling_lamp(c, M, T, 980, 90, 155, glow_r=360)
        # Warm/eerie shaft of light spilling from the room through the door gap onto hallway floor
        g = cairo.LinearGradient(880, fy - 45, 880, Y1)
        lc = T["lamp"] if _is_night(M) else (250, 244, 228)
        g.add_color_stop_rgba(0, *C(lc, .26))
        g.add_color_stop_rgba(1, *C(lc, .04))
        c.move_to(540, fy - 45); c.line_to(1380, fy - 45); c.line_to(1580, Y1); c.line_to(380, Y1); c.close_path()
        c.set_source(g); c.fill()

    def doorframe_fg(c):
        P = Pen(c, M["k"], ol=2.8)
        # Dark foreground wall & heavy doorframe framing left and right edges (depth p=1.18)
        dark_w = shade(T["trim"], .42)
        dark_d = shade(T["wall2"], .54)
        P.rect(X0, Y0, 470 - X0, Y1 - Y0, dark_w, False)
        P.rect(1440, Y0, X1 - 1440, Y1 - Y0, dark_w, False)
        P.rect(470, Y0, 970, 95 - Y0, dark_w, False)
        # Door jamb moulding
        P.rect(456, 82, 28, Y1 - 82, shade(T["trim"], .65))
        P.rect(1426, 82, 28, Y1 - 82, shade(T["trim"], .65))
        P.rect(456, 82, 998, 28, shade(T["trim"], .65))
        # Ajar door panel angled inward on the left side (classic cinema peek shot!)
        P.poly([(484, 110), (655, 142), (655, Y1 - 35), (484, Y1)], dark_d, shade=.45)
        P.poly([(515, 170), (625, 192), (625, 425), (515, 415)], shade(dark_d, .82))
        P.poly([(515, 465), (625, 475), (625, 760), (515, 775)], shade(dark_d, .82))
        P.circ(626, 462, 11, T["accent"])

    return [(.85, inner_room), (1.18, doorframe_fg)]


# ================================================================ 3. LOW ANGLE (True Worm's-Eye Looking Up)
def _build_low(loc):
    M = loc.M
    T = _theme(loc.layout, loc._spec)

    def sky_up(c):
        if loc.interior:
            vgrad(c, (X0, Y0, X1, Y1), [(0, lit(shade(T["ceil"], .65), M["k"])), (1, lit(T["ceil"], M["k"]))])
        else:
            _paint_sky(c, M, 760, seed=(T["seed"] % 83) + 21)

    def towering(c):
        P = Pen(c, M["k"], ol=2.4)
        if T.get("vehicle_kind") in ("bus", "car"):
            # Dramatic upward look inside bus/car ceiling: overhead grab rails, straps, ceiling vents & strip lights!
            P.poly([(X0, Y0), (X1, Y0), (1680, 390), (240, 390)], (118, 124, 134), shade=.32)
            P.poly([(X0, Y0), (240, 390), (240, 740), (X0, Y1)], (84, 92, 104), shade=.4)
            P.poly([(X1, Y0), (1680, 390), (1680, 740), (X1, Y1)], (84, 92, 104), shade=.4)
            # Overhead recessed fluorescent light panels converging down aisle
            for k in range(4):
                u0, u1 = k / 4.0, (k + .78) / 4.0
                y0 = 40 + 300 * (u0 ** 1.15)
                y1 = 40 + 300 * (u1 ** 1.15)
                w0, w1 = 220 - 110 * u0, 220 - 110 * u1
                P.poly([(960 - w0, y0), (960 + w0, y0), (960 + w1, y1), (960 - w1, y1)],
                       T["lamp"] if _is_night(M) else (228, 234, 238))
            if _is_night(M):
                glow(c, 960, 180, 480, T["lamp"], .30)
            # Converging chrome grab rails & dangling hand straps!
            for side in (-1, 1):
                P.line([(960 + side * 620, Y0 + 40), (960 + side * 260, 410)], (196, 202, 210), 14)
                for k in range(4):
                    u = (k + .3) / 4.0
                    sx = 960 + side * (620 - 360 * u)
                    sy = (Y0 + 40) + (410 - (Y0 + 40)) * u
                    P.line([(sx, sy), (sx, sy + 95 - 35 * u)], (46, 50, 56), 4.5)
                    c.arc(sx, sy + 115 - 40 * u, 22 - 7 * u, 0, TAU)
                    src(c, lit((226, 224, 218), M["k"])); c.set_line_width(6 - 2 * u); c.stroke()
            # Top of passenger seat headrests along bottom edge
            for sx in (360, 1340):
                P.rect(sx, 675, 220, 130, (58, 92, 136), r=22, shade=.35)
        elif loc.interior:
            # Steep upward room perspective: ceiling dominates upper 60%, towering walls converge to top center!
            vx, vy = 960, 145
            P.poly([(X0, Y0), (X1, Y0), (1460, 320), (460, 320)], T["ceil"], shade=.35)
            P.poly([(X0, Y0), (460, 320), (460, 740), (X0, Y1)], T["wall"], shade=.4)
            P.poly([(X1, Y0), (1460, 320), (1460, 740), (X1, Y1)], shade(T["wall"], .90), shade=.4)
            _wall_surface(c, M, T, 460, 320, 1000, 420)
            # Converging ceiling beams / rafters
            for bx in range(X0 + 100, X1, 320):
                P.line([(bx, Y0), (vx + (bx - vx) * .42, 320)], T["trim"], 16)
            # Ground sliver near bottom edge
            P.rect(X0, 735, X1 - X0, Y1 - 735, T["floor"], False)
            _ceiling_lamp(c, M, T, 960, 155, 225, glow_r=440)
        elif T["is_forest"]:
            # Dramatic forest canopy towering into sky from ground level
            for side in (-1, 1):
                for i in range(4):
                    bx = 960 + side * (260 + i * 240)
                    tx = 960 + side * (110 + i * 115)
                    w0 = 64 + i * 18
                    P.poly([(bx - w0 / 2, Y1), (bx + w0 / 2, Y1), (tx + w0 * .22, Y0), (tx - w0 * .22, Y0)],
                           (64, 48, 36), shade=.45)
            # Overhead canopy silhouette framing sky opening at center
            for cx, cy, rx, ry in [(160, 140, 420, 260), (1760, 130, 440, 270), (540, 35, 320, 190), (1380, 40, 330, 195)]:
                fill_ellipse(c, cx, cy, rx, ry, lit((28, 52, 34), M["k"]), .92)
            P.poly([(X0, 720), (X1, 720), (X1, Y1), (X0, Y1)], T["ground"], False)
        elif T["style"] == "temple":
            # Authentic Thai temple low-angle looking UP past gilded red pillars & layered sweeping eaves into the sky!
            for side in (-1, 1):
                # Tall tapered red lacquer columns on left & right
                bx = 960 + side * 660
                tx = 960 + side * 520
                P.poly([(bx - 62, 740), (bx + 62, 740), (tx + 44, 180), (tx - 44, 180)], (146, 34, 38), shade=.42)
                P.poly([(tx - 58, 175), (tx + 58, 175), (tx + 46, 228), (tx - 46, 228)], T["accent"], shade=.35)
                # Sweeping 2-tier Thai terracotta & emerald roof eaves with golden chofa crest!
                ex0 = 960 + side * 270
                ex1 = X1 if side > 0 else X0
                P.poly([(ex0, 235), (ex1, 80), (ex1, 195), (ex0 + side * 95, 255)], (166, 56, 42), shade=.38)
                P.poly([(ex0 + side * 50, 155), (ex1, -20), (ex1, 95), (ex0 + side * 130, 175)], (48, 108, 76), shade=.35)
                P.line([(ex0, 235), (ex1, 80)], T["accent"], 10)
                P.line([(ex0 + side * 50, 155), (ex1, -20)], T["accent"], 9)
                # Chofa horn finial curling up toward sky
                P.line([(ex0, 235), (ex0 - side * 26, 175), (ex0 - side * 14, 128)], T["accent"], 11, smooth_=True)
            P.rect(X0, 728, X1 - X0, Y1 - 728, T["ground"], False)
            P.line([(X0, 728), (X1, 728)], T["trim"], 6)
        elif "rooftop" in T["tags"] or "roof" in T["tags"] or "rooftop" in T["name"]:
            # Dramatic rooftop low-angle looking UP into vast sky over parapet, water tank, radio mast & distant skyline!
            R = random.Random(T["seed"] + 711)
            # Distant skyscraper crowns peeking over rooftop ledge
            for bx in range(X0, X1, 170):
                bw = R.randint(110, 175)
                bh = R.randint(140, 320)
                col = mix(lit((66, 74, 88), M["k"]), M["haze"], .48)
                P.rect(bx, 665 - bh, bw, bh, col, False)
                if _is_night(M):
                    P.circ(bx + bw * .5, 665 - bh - 12, 5, (238, 68, 62))
            # Tall steel rooftop radio/antenna tower on right + rooftop water tank silhouette on left
            P.poly([(1540, 680), (1680, 680), (1625, 95), (1595, 95)], (62, 66, 74), shade=.35)
            for ty in range(180, 660, 80):
                P.line([(1555, ty), (1665, ty + 60)], (44, 48, 56), 4)
                P.line([(1665, ty), (1555, ty + 60)], (44, 48, 56), 4)
            if "water_tank_roof" in PR.REG:
                PR.REG.draw(c, "water_tank_roof", 330, 695, 290, k=M["k"])
            # Concrete rooftop parapet + safety rail framing bottom edge
            P.rect(X0, 665, X1 - X0, 78, T["wall2"], shade=.35)
            P.rect(X0, 655, X1 - X0, 16, T["wall"], shade=.25)
            P.rect(X0, 740, X1 - X0, Y1 - 740, T["floor"], False)
        else:
            # Towering architecture / cliff / city buildings leaning inward into vast sky
            for side in (-1, 1):
                bx0 = 960 + side * 520
                bx1 = X1 if side > 0 else X0
                tx0 = 960 + side * 370
                P.poly([(bx0, 730), (bx1, 730), (bx1, Y0), (tx0, Y0 + 95)], T["wall"], shade=.45)
                if _is_night(M):
                    for wy in range(180, 620, 72):
                        wx = 960 + side * (500 + (wy % 3) * 110)
                        P.rect(wx - 28, wy, 56, 40, T["lamp"], r=3, a=.75)
            P.rect(X0, 725, X1 - X0, Y1 - 725, T["ground"] if not T["is_night_city"] else T["road"], False)
            P.line([(X0, 725), (X1, 725)], T["trim"], 8)

    return [(.45, sky_up), (1.0, towering)]


# ================================================================ 4. HIGH ANGLE (Corner CCTV / Upper Overlook)
def _build_high(loc):
    M = loc.M
    T = _theme(loc.layout, loc._spec)

    def high_view(c):
        P = Pen(c, M["k"], ol=2.3)
        if loc.interior:
            # Steep downward corner perspective: floor takes lower 72%, walls meet at a corner in upper-left/right!
            fy = 325
            _wall_surface(c, M, T, X0, Y0, 1080 - X0, fy - Y0)
            _wall_surface(c, M, T, 1080, Y0, X1 - 1080, fy - Y0, col=shade(T["wall"], .86))
            P.line([(1080, Y0), (1080, fy)], T["trim"], 6)
            P.rect(X0, fy - 18, X1 - X0, 18, T["trim"], False)
            # Upper wall door/window drawn BEFORE room furniture so props never get occluded
            P.rect(420, 95, 220, fy - 95, shade(T["wall2"], .82))
            P.rect(1340, 80, 290, 165, (28, 38, 48) if _is_night(M) else (178, 206, 224))
            # Steep expansive floor plane
            _persp_floor(c, M, T, fy, vx=1080)
            # Room-specific furniture seen from corner high/CCTV angle so every room feels distinct & lived-in!
            if T["style"] == "modern_shop":
                # Store aisle shelving & glowing drink coolers lining the corner walls
                if "drink_fridge" in PR.REG:
                    for fx in (320, 560, 800):
                        PR.REG.draw(c, "drink_fridge", fx, fy + 55, 215, k=M["k"])
                if "store_shelf" in PR.REG:
                    PR.REG.draw(c, "store_shelf", 1460, fy + 160, 230, k=M["k"])
                if "cash_counter" in PR.REG:
                    PR.REG.draw(c, "cash_counter", 520, 695, 175, k=M["k"])
            elif T["style"] == "hospital":
                # Aligned ward beds with privacy curtain screens + wheelchair
                if "bed_curtain_screen" in PR.REG:
                    PR.REG.draw(c, "bed_curtain_screen", 460, fy + 165, 215, k=M["k"])
                    PR.REG.draw(c, "bed_curtain_screen", 1480, fy + 165, 215, k=M["k"])
                if "wheelchair" in PR.REG:
                    PR.REG.draw(c, "wheelchair", 980, 630, 165, k=M["k"])
            elif T["is_thai_house"]:
                # Floor mat/rug + low Thai table + wooden cabinet against back wall
                P.poly([(580, 465), (1360, 465), (1510, 760), (430, 760)], (146, 108, 72), shade=.32, a=.82)
                if "table_low" in PR.REG:
                    PR.REG.draw(c, "table_low", 960, 635, 130, k=M["k"])
                if "wardrobe_wood" in PR.REG:
                    PR.REG.draw(c, "wardrobe_wood", 1480, fy + 75, 235, k=M["k"])
            else:
                P.poly([(560, 440), (1380, 440), (1540, 770), (400, 770)],
                       shade(T["accent"], .68), shade=.32, a=.72)
                if "office_desk" in PR.REG and T["style"] == "modern_room":
                    PR.REG.draw(c, "office_desk", 620, 560, 170, k=M["k"])
                    PR.REG.draw(c, "office_desk", 1360, 560, 170, k=M["k"])
            # Subtle CCTV corner shadow vignette from ceiling edge
            vgrad(c, (X0, Y0, X1, 145), [(0, (0, 0, 0), .36), (1, (0, 0, 0), 0)])
            if _is_night(M):
                glow(c, 960, 520, 520, T["lamp"], .24)
        else:
            # High overlook looking DOWN onto street / rooftops / valley far below
            _paint_sky(c, M, 225, seed=(T["seed"] % 67) + 11)
            vgrad(c, (X0, 195, X1, Y1), [
                (0, mix(lit(T["ground"], M["k"]), M["haze"], .55)),
                (.35, lit(T["ground"], M["k"])),
                (1, shade(lit(T["ground"], M["k"]), .58)),
            ])
            # Diagonal avenue far below with warm streetlight pools & tiny car streaks
            P.poly([(X0, 520), (X1, 325), (X1, 470), (X0, 710)], T["road"], False)
            for k in range(7):
                u = k / 7.0
                cx = X0 + (X1 - X0) * u
                cy = 615 - 220 * u
                P.rect(cx, cy, 46, 8, (232, 200, 84), False, a=.65)
                if _is_night(M) or M.get("celestial") == "sunset":
                    glow(c, cx + 25, cy - 35, 95, T["lamp"], .24)
            # Layered dark urban rooftops with side walls (3D depth, NOT floating flat outlines!)
            R = random.Random(T["seed"] + 505)
            for row_i, (y_base, sc) in enumerate(((230, .72), (315, 1.0))):
                for rx in range(X0 + 60, X1, int(250 * sc)):
                    rw = int(R.randint(155, 220) * sc)
                    rh = int(R.randint(58, 92) * sc)
                    ry = y_base + R.randint(-14, 18)
                    top_col = mix(lit(T["wall2"], M["k"]), M["haze"], .35 if row_i == 0 else .12)
                    side_col = shade(top_col, .58)
                    P.rect(rx, ry, rw, rh, top_col, False)
                    P.rect(rx, ry + rh, rw, int(44 * sc), side_col, False)
                    if _is_night(M):
                        for wx in range(rx + 18, rx + rw - 18, 30):
                            if R.random() < .45:
                                P.rect(wx, ry + rh + 10, 12, 16, T["lamp"], False, a=.72)
            # Foreground concrete parapet & safety railing at bottom reinforcing height
            P.rect(X0, 738, X1 - X0, 32, T["wall2"], shade=.4)
            P.rect(X0, 770, X1 - X0, Y1 - 770, shade(T["wall2"], .62), False)
            for px in range(X0 + 60, X1, 140):
                P.rect(px, 695, 12, 48, T["trim"])
            P.line([(X0, 698), (X1, 698)], T["trim"], 9)

    return [(1.0, high_view)]


# ================================================================ 5. SIDE TRACKING (Lateral Walk-and-Talk)
def _build_side_track(loc):
    M = loc.M
    T = _theme(loc.layout, loc._spec)
    fy = loc.floor_y

    def far_bg(c):
        if loc.interior and T.get("vehicle_kind") not in ("bus", "car"):
            src(c, lit(T["wall2"], M["k"])); c.paint()
        elif T.get("vehicle_kind") in ("bus", "car"):
            _paint_outdoor_vista(c, M, T, y_hor=410, show_buildings=True)
        else:
            _paint_sky(c, M, 470, seed=(T["seed"] % 73) + 17)
            art.ridge(c, M, 455, 130, (T["seed"] % 37) + 9)

    def lateral_wall(c):
        P = Pen(c, M["k"], ol=2.3)
        if loc.interior:
            # Continuous lateral hallway / train / bus interior wall with repeating doors or windows
            _wall_surface(c, M, T, X0, Y0, X1 - X0, fy - Y0)
            P.rect(X0, fy - 24, X1 - X0, 24, T["trim"], False)
            _persp_floor(c, M, T, fy, vx=960)
            if T.get("vehicle_kind") in ("bus", "car"):
                # Row of vehicle side windows showing outdoor sky/city speeding by!
                for wx in range(X0 + 80, X1 - 120, 390):
                    c.save(); c.rectangle(wx, 140, 330, 270); c.clip()
                    c.set_operator(cairo.OPERATOR_CLEAR); c.paint()
                    c.restore()
                    c.rectangle(wx - 4, 136, 338, 278); src(c, lit(T["trim"], M["k"])); c.set_line_width(12); c.stroke()
                # Horizontal grab rail + hanging hand straps
                P.line([(X0, 118), (X1, 118)], (188, 194, 200), 10)
                for sx in range(X0 + 180, X1, 240):
                    P.line([(sx, 118), (sx, 195)], (48, 52, 58), 4)
                    c.arc(sx, 212, 16, 0, TAU); src(c, lit((218, 218, 214), M["k"])); c.set_line_width(5); c.stroke()
                # Seat backs along lower wall
                for sx in range(X0 + 110, X1, 360):
                    P.rect(sx, 455, 145, 215, (58, 92, 136), r=14, shade=.35)
            else:
                # Repeating corridor doors & fluorescent / wall sconces
                for dx in range(X0 + 140, X1 - 140, 480):
                    P.rect(dx, 185, 200, fy - 185, shade(T["wall2"], .84), shade=.32)
                    P.rect(dx + 32, 235, 136, 95, (28, 36, 44) if _is_night(M) else (178, 206, 218))
                    P.circ(dx + 172, 435, 7, T["accent"])
                    _ceiling_lamp(c, M, T, dx + 100, 30, 95, glow_r=260)
        elif T["water"]:
            # Wooden riverside stilt houses, wooden boardwalk pier, glowing reflections & canal water!
            R = random.Random(T["seed"] + 612)
            for bx in range(X0, X1, 360):
                bh = R.randint(330, 420)
                _wall_surface(c, M, T, bx + 12, fy - bh, 336, bh, col=(128, 92, 62), kind="planks")
                # Pitched terracotta wooden roof overhanging pier
                P.poly([(bx - 10, fy - bh + 28), (bx + 370, fy - bh + 28),
                        (bx + 340, fy - bh - 75), (bx + 20, fy - bh - 75)], (134, 62, 46), shade=.38)
                # Wooden porch door & shuttered window
                P.rect(bx + 46, fy - 210, 108, 210, (76, 52, 34))
                P.rect(bx + 195, fy - 210, 112, 115, T["lamp"] if (_is_night(M) or M.get("celestial") == "sunset") else (62, 76, 86), r=3)
                if _is_night(M) or M.get("celestial") == "sunset":
                    glow(c, bx + 250, fy - 150, 150, T["lamp"], .22)
            # Continuous wooden pier deck & stilt pilings above canal water
            P.rect(X0, fy, X1 - X0, 56, (104, 74, 48), shade=.3)
            for px in range(X0 + 40, X1, 160):
                P.rect(px, fy + 52, 20, 140, (66, 44, 28))
            vgrad(c, (X0, fy + 56, X1, Y1), [(0, lit((34, 64, 80), M["k"])), (1, lit((18, 38, 52), M["k"]))])
            for ry in range(fy + 84, Y1, 28):
                P.line([(X0, ry), (X1, ry)], (124, 168, 188), 2.2, .18)
            if "longtail_boat" in PR.REG:
                PR.REG.draw(c, "longtail_boat", 1180, fy + 165, 155, k=M["k"])
        else:
            # Outdoor lateral shophouse / platform facades for smooth side tracking
            R = random.Random(T["seed"] + 606)
            for bx in range(X0, X1, 340):
                bh = R.randint(390, 520)
                bcol = T["wall"] if (bx // 340) % 2 == 0 else T["wall2"]
                _wall_surface(c, M, T, bx, fy - bh, 336, bh, col=bcol)
                # Awning + ground-floor shop shutter or arched window
                P.poly([(bx + 12, fy - 245), (bx + 324, fy - 245), (bx + 334, fy - 195), (bx + 2, fy - 195)],
                       T["accent"] if (bx // 340) % 2 == 0 else shade(T["trim"], 1.25), shade=.35)
                P.rect(bx + 42, fy - 195, 252, 195, shade(bcol, .55))
                if _is_night(M) and R.random() < .65:
                    P.rect(bx + 70, fy - 350, 196, 86, T["lamp"], r=4, a=.75)
                    glow(c, bx + 168, fy - 305, 190, T["lamp"], .22)
            # Sidewalk curb + parallel street / water strip
            P.rect(X0, fy, X1 - X0, 88, (132, 128, 122), False)
            P.line([(X0, fy + 88), (X1, fy + 88)], (68, 66, 66), 6)
            P.rect(X0, fy + 92, X1 - X0, Y1 - fy - 92, (36, 68, 84) if T["water"] else T["road"], False)
            if not T["water"]:
                for dx in range(X0, X1, 210):
                    P.rect(dx, fy + 170, 110, 12, (226, 200, 90), False)
            # Repeating utility poles / streetlamps
            for px in range(X0 + 180, X1, 560):
                P.rect(px, 80, 18, fy + 12 - 80, (74, 76, 80))
                if _is_night(M):
                    P.circ(px + 28, 115, 12, T["lamp"])
                    glow(c, px + 28, 130, 220, T["lamp"], .26)

    return [(.55, far_bg), (1.0, lateral_wall)]


# ================================================================ 6. OBLIQUE 3/4 VIEW (3q_l / 3q_r)
def _build_3q(loc, side=-1):
    M = loc.M
    T = _theme(loc.layout, loc._spec)
    fy = loc.floor_y

    def bg_oblique(c):
        if loc.interior:
            src(c, lit(T["wall2"], M["k"])); c.paint()
        else:
            _paint_outdoor_vista(c, M, T, y_hor=465, show_buildings=T["is_night_city"], show_water=T["water"])

    def mid_oblique(c):
        P = Pen(c, M["k"], ol=2.3)
        # Diagonal vanishing point shifted off-center for dramatic 3/4 composition!
        vx = 1480 if side < 0 else 440
        if loc.interior:
            _wall_surface(c, M, T, X0, Y0, X1 - X0, fy - Y0)
            _persp_floor(c, M, T, fy, vx=vx)
            P.line([(vx, Y0), (vx, fy)], T["trim"], 6)
            _ceiling_lamp(c, M, T, 960, 45, 125)
        else:
            # Angled path/courtyard receding diagonally toward vx
            if side < 0:
                P.poly([(vx - 70, 465), (vx + 70, 465), (1020, Y1), (260, Y1)], T["road"], False)
            else:
                P.poly([(vx - 70, 465), (vx + 70, 465), (1660, Y1), (900, Y1)], T["road"], False)
            # Midground landmark placed opposite foreground frame for balanced depth
            mx = 1360 if side < 0 else 560
            if T["style"] == "temple":
                SC.REG.draw(c, "temple_hall", mx, 635, 340, k=M["k"])
            elif T["is_forest"]:
                SC.REG.draw(c, "tree_banyan", mx, 665, 430, k=M["k"])
            elif T["style"] in ("thai_wood", "nature") and "house_stilt" in SC.REG:
                SC.REG.draw(c, "house_stilt", mx, 645, 315, k=M["k"])
            else:
                P.rect(mx - 190, 290, 380, 345, T["wall"], shade=.38)
                if _is_night(M):
                    P.rect(mx - 110, 360, 220, 88, T["lamp"], r=5, a=.74)
                    glow(c, mx, 404, 240, T["lamp"], .24)

    def fg_frame(c):
        P = Pen(c, M["k"], ol=2.8)
        # Rich dark foreground pillar / tree trunk / awning frame on left (3q_l) or right (3q_r)
        dark = shade(T["trim"], .45)
        if side < 0:
            P.rect(X0, Y0, 235 - X0, Y1 - Y0, dark, False)
            P.rect(225, Y0, 24, Y1 - Y0, shade(T["trim"], .72))
            if T["is_forest"]:
                fill_ellipse(c, 220, 95, 320, 195, lit((22, 42, 26), M["k"]), .94)
            else:
                P.poly([(225, 85), (560, Y0), (225, Y0)], shade(T["trim"], .55))
        else:
            P.rect(W - 235, Y0, X1 - (W - 235), Y1 - Y0, dark, False)
            P.rect(W - 249, Y0, 24, Y1 - Y0, shade(T["trim"], .72))
            if T["is_forest"]:
                fill_ellipse(c, W - 220, 95, 320, 195, lit((22, 42, 26), M["k"]), .94)
            else:
                P.poly([(W - 225, 85), (W - 560, Y0), (W - 225, Y0)], shade(T["trim"], .55))

    return [(.50, bg_oblique), (1.0, mid_oblique), (1.18, fg_frame)]


# ================================================================ 7. DASHBOARD REVERSE (Vehicle Front POV)
def _build_dash_rev(loc):
    M = loc.M
    T = _theme(loc.layout, loc._spec)

    def rear_window_sky(c):
        _paint_outdoor_vista(c, M, T, y_hor=430, show_buildings=True)

    def cabin_reverse(c):
        P = Pen(c, M["k"], ol=2.5)
        is_bus = T.get("vehicle_kind") == "bus"
        # Vehicle interior roof & side pillars looking BACK from dashboard toward passenger seats
        P.poly([(X0, Y0), (X1, Y0), (1680, 165), (240, 165)], (54, 58, 66), shade=.4)
        P.poly([(X0, Y0), (240, 165), (290, 560), (X0, Y1)], (66, 70, 78), shade=.4)
        P.poly([(X1, Y0), (1680, 165), (1630, 560), (X1, Y1)], (66, 70, 78), shade=.4)
        # Rear cabin window frame
        P.rect(240, 165, 1440, 26, (44, 48, 56))
        P.rect(290, 485, 1340, Y1 - 485, (58, 62, 70), False)
        if is_bus:
            # Bus aisle & double rows of passenger seats + overhead grab bars
            for sx in (430, 1180):
                P.rect(sx, 410, 310, 265, (58, 92, 136), r=18, shade=.38)
                P.rect(sx + 20, 390, 270, 35, (74, 112, 160), r=10)
            P.line([(480, 165), (360, Y1)], (186, 192, 198), 10)
            P.line([(1440, 165), (1560, Y1)], (186, 192, 198), 10)
            _ceiling_lamp(c, M, T, 960, 120, 165, glow_r=360)
        else:
            # Car backseat upholstery + headrests
            P.rect(360, 455, 1200, 360, (74, 68, 66), r=24, shade=.4)
            for hx in (580, 1340):
                P.rect(hx - 115, 345, 230, 125, (86, 78, 76), r=26, shade=.35)
        # Foreground rearview mirror hanging at top center & dashboard top lip at bottom
        P.line([(960, Y0), (960, 110)], (26, 28, 32), 10)
        P.rect(820, 102, 280, 72, (28, 30, 36), r=14)
        P.rect(834, 114, 252, 48, (94, 112, 126) if not _is_night(M) else (36, 48, 64), r=8)
        P.poly([(X0, 755), (X1, 755), (X1, Y1), (X0, Y1)], (30, 32, 38), False)

    return [(.50, rear_window_sky), (1.0, cabin_reverse)]


# ================================================================ 8. TOP-DOWN BIRD'S-EYE (Theme-Tailored Plan)
def _build_top_down(loc):
    M = loc.M
    T = _theme(loc.layout, loc._spec)

    def floor_plan(c):
        from . import camera_cinema as CAM
        CAM.draw_topdown_floor(c, loc, t=0.0)
        P = Pen(c, M["k"], ol=2.4)
        # Add subtle theme-specific architectural overlays on top of the floor plan
        if T["is_station"]:
            # Parallel steel rails + platform yellow safety line
            P.rect(0, 0, 560, H, (148, 146, 142))
            P.rect(520, 0, 24, H, (232, 198, 62), False)
            P.rect(560, 0, 620, H, (72, 68, 64))
            for y0 in range(18, H, 42):
                P.rect(610, y0, 520, 14, (92, 72, 52), False)
            for rx in (710, 1020):
                P.rect(rx, 0, 14, H, (158, 164, 170), False)
            P.rect(1180, 0, W - 1180, H, (148, 146, 142))
            P.rect(1196, 0, 24, H, (232, 198, 62), False)
        elif T["is_market"]:
            # Overhead colorful Thai market tent canopies flanking the central aisle
            cols = [(186, 62, 58), (64, 118, 174), (214, 156, 58), (68, 142, 92)]
            for idx, ty in enumerate(range(30, H - 30, 190)):
                P.rect(40, ty, 380, 160, cols[idx % 4], r=8, shade=.35)
                P.rect(W - 420, ty, 380, 160, cols[(idx + 2) % 4], r=8, shade=.35)

    return [(1.0, floor_plan)]


# ================================================================ Bespoke 3D-Consistent Angle Overrides
# These lock exact landmarks & furniture from each iconic layout's #eye view across all 4 angles
# so every cut reads unmistakably as the SAME physical place from a different camera position.

def _bedroom_doorway(loc):
    """Peeking through bedroom's left wooden door INTO the room: sees bed + mosquito net + oil lamp + curtained window!"""
    M = loc.M; T = _theme(loc.layout, loc._spec); fy = loc.floor_y
    def inner(c):
        from . import locations as L
        P = Pen(c, M["k"], ol=2.3)
        _wall_surface(c, M, T, 340, 80, 1260, fy - 115, col=(130, 96, 70), kind="planks")
        P.poly([(340, 80), (1600, 80), (X1, Y0), (X0, Y0)], (64, 46, 34), False)
        _persp_floor(c, M, T, fy - 35, vx=1050, col=(110, 80, 56), kind="planks")
        # Same curtained window on right wall + calendar/photo frame + bed & mosquito net in center!
        L.window(c, M, 1180, 165, 250, 230, curtain=(150, 70, 70))
        PR.REG.draw(c, "photo_frame", 815, 295, 92, k=M["k"])
        PR.REG.draw(c, "calendar", 990, 310, 98, k=M["k"])
        art.runner(c, M, 940, fy - 30, 560, 84, (125, 78, 63))
        PR.REG.draw(c, "bed_wood", 940, fy + 10, 210, k=M["k"])
        PR.REG.draw(c, "mat_mattress", 940, fy - 62, 124, k=M["k"])
        PR.REG.draw(c, "mosquito_net", 940, fy + 10, 330, k=M["k"])
        if _is_night(M):
            PR.REG.draw(c, "oil_lamp", 1220, fy + 15, 78, k=(1, 1, 1))
            glow(c, 1220, fy - 20, 380, (255, 180, 100), .24)
        # Warm light wedge spilling through ajar door onto hallway floor
        g = cairo.LinearGradient(880, fy - 35, 880, Y1)
        g.add_color_stop_rgba(0, *C((255, 206, 136), .20 if _is_night(M) else .14))
        g.add_color_stop_rgba(1, *C((255, 206, 136), .02))
        c.move_to(520, fy - 35); c.line_to(1420, fy - 35); c.line_to(1600, Y1); c.line_to(360, Y1); c.close_path()
        c.set_source(g); c.fill()
    def fg_door(c):
        P = Pen(c, M["k"], ol=2.8)
        dark_w, dark_d = (30, 22, 16), (56, 40, 28)
        P.rect(X0, Y0, 470 - X0, Y1 - Y0, dark_w, False)
        P.rect(1445, Y0, X1 - 1445, Y1 - Y0, dark_w, False)
        P.rect(470, Y0, 975, 92 - Y0, dark_w, False)
        P.rect(456, 80, 26, Y1 - 80, (48, 34, 24))
        P.rect(1432, 80, 26, Y1 - 80, (48, 34, 24))
        P.rect(456, 80, 1002, 26, (48, 34, 24))
        # Half-open wooden slat door on left edge
        P.poly([(482, 106), (650, 138), (650, Y1 - 30), (482, Y1)], dark_d, shade=.45)
        P.poly([(512, 166), (620, 188), (620, 420), (512, 410)], shade(dark_d, .82))
        P.poly([(512, 460), (620, 472), (620, 755), (512, 770)], shade(dark_d, .82))
        P.circ(622, 458, 10, (212, 164, 82))
    return [(.85, inner), (1.18, fg_door)]


def _bedroom_high(loc):
    """Upper-corner bedroom view showing the SAME bed+mosquito net, wardrobe, oil lamp, window & door!"""
    M = loc.M; T = _theme(loc.layout, loc._spec)
    def view(c):
        from . import locations as L
        P = Pen(c, M["k"], ol=2.3)
        fy = 365
        _wall_surface(c, M, T, X0, Y0, 1180 - X0, fy - Y0, col=(130, 96, 70), kind="planks")
        _wall_surface(c, M, T, 1180, Y0, X1 - 1180, fy - Y0, col=(112, 82, 58), kind="planks")
        P.line([(1180, Y0), (1180, fy)], (64, 44, 28), 6)
        P.rect(X0, fy - 18, X1 - X0, 18, (64, 44, 28), False)
        # Back-wall features anchored to walls BEFORE furniture
        PR.REG.draw(c, "door_wood", 360, fy, 270, k=M["k"])
        L.window(c, M, 1380, 95, 260, 195, curtain=(150, 70, 70))
        PR.REG.draw(c, "wardrobe_mirror", 1740, fy + 65, 290, k=M["k"])
        _persp_floor(c, M, T, fy, vx=1180, col=(110, 80, 56), kind="planks")
        # Grounded runner rug + bed + mattress + mosquito net + oil lamp in the exact center of the room!
        P.poly([(540, 455), (1380, 455), (1530, 765), (390, 765)], (125, 78, 63), shade=.32, a=.85)
        PR.REG.draw(c, "bed_wood", 960, 665, 225, k=M["k"])
        PR.REG.draw(c, "mat_mattress", 960, 590, 134, k=M["k"])
        PR.REG.draw(c, "mosquito_net", 960, 668, 355, k=M["k"])
        if _is_night(M):
            PR.REG.draw(c, "oil_lamp", 1290, 665, 82, k=(1, 1, 1))
            glow(c, 1290, 635, 420, (255, 180, 100), .24)
        vgrad(c, (X0, Y0, X1, 135), [(0, (0, 0, 0), .38), (1, (0, 0, 0), 0)])
    return [(1.0, view)]


def _convenience_doorway(loc):
    """Looking IN through Thai 24h convenience store glass sliding doors: header stripes, glowing drink coolers, snack aisles & counter!"""
    M = loc.M; T = _theme(loc.layout, loc._spec); fy = loc.floor_y
    def inner(c):
        P = Pen(c, M["k"], ol=2.2)
        _wall_surface(c, M, T, 280, 75, 1360, fy - 110, col=(236, 236, 230), kind="plaster")
        # Signature Thai convenience store green + orange + red header stripes
        P.rect(280, 108, 1360, 34, (40, 120, 80), False)
        P.rect(280, 142, 1360, 10, (236, 120, 40), False)
        P.rect(280, 152, 1360, 8, (214, 50, 44), False)
        _persp_floor(c, M, T, fy - 35, vx=960, col=(226, 226, 220), kind="tiles")
        # Row of illuminated drink coolers along back wall + snack aisle shelf & cash counter grounded cleanly
        for fx in (660, 855, 1050):
            PR.REG.draw(c, "drink_fridge", fx, fy - 35, 360, k=M["k"], lit_=True)
        PR.REG.draw(c, "store_shelf", 1280, fy + 20, 260, k=M["k"])
        PR.REG.draw(c, "cash_counter", 640, fy + 85, 170, k=M["k"])
        for lx in (740, 1180):
            PR.REG.draw(c, "fluorescent", lx, 98, 60, k=M["k"], lit_=True, t=0)
        if _is_night(M):
            glow(c, 960, 360, 560, (248, 250, 240), .24)
    def glass_door_fg(c):
        P = Pen(c, M["k"], ol=2.6)
        # Exterior dark storefront wall + glass automatic sliding doorway with silver aluminum frame & push handles
        P.rect(X0, Y0, 450 - X0, Y1 - Y0, (44, 52, 60), False)
        P.rect(1470, Y0, X1 - 1470, Y1 - Y0, (44, 52, 60), False)
        P.rect(450, Y0, 1020, 96 - Y0, (44, 52, 60), False)
        # Illuminated exterior store fascia stripes above entrance
        P.rect(450, 18, 1020, 34, (40, 120, 80), False)
        P.rect(450, 52, 1020, 12, (236, 120, 40), False)
        P.rect(450, 64, 1020, 10, (214, 50, 44), False)
        # Aluminum doorway frame & partly open glass sliding panels on left/right
        P.rect(438, 86, 22, Y1 - 86, (166, 174, 180))
        P.rect(1460, 86, 22, Y1 - 86, (166, 174, 180))
        P.rect(438, 86, 1044, 22, (166, 174, 180))
        # Slightly open glass door leaf on left with horizontal safety stripe & vertical chrome handle
        P.rect(460, 108, 130, Y1 - 108, (186, 216, 226), False, a=.22)
        P.rect(584, 108, 12, Y1 - 108, (166, 174, 180))
        P.rect(460, 418, 130, 18, (40, 120, 80), False, a=.82)
        P.rect(560, 365, 10, 118, (226, 232, 236))
    return [(.86, inner), (1.18, glass_door_fg)]


def _convenience_high(loc):
    """Authentic Thai 7-Eleven corner CCTV angle: drink coolers flush on back wall, parallel snack aisles, counter flush near entrance!"""
    M = loc.M; T = _theme(loc.layout, loc._spec)
    def view(c):
        P = Pen(c, M["k"], ol=2.2)
        fy = 365
        _wall_surface(c, M, T, X0, Y0, 1220 - X0, fy - Y0, col=(236, 236, 230), kind="plaster")
        _wall_surface(c, M, T, 1220, Y0, X1 - 1220, fy - Y0, col=(220, 222, 218), kind="plaster")
        # Signature stripes wrapping BOTH corner walls continuously
        P.rect(X0, 74, X1 - X0, 34, (40, 120, 80), False)
        P.rect(X0, 108, X1 - X0, 10, (236, 120, 40), False)
        P.rect(X0, 118, X1 - X0, 8, (214, 50, 44), False)
        P.line([(1220, Y0), (1220, fy)], (142, 146, 148), 5)
        # Glass entrance on right wall (grounded at fy)
        P.rect(1360, 136, 460, fy - 136, (34, 48, 62) if _is_night(M) else (178, 206, 224))
        P.line([(1590, 136), (1590, fy)], (142, 148, 152), 8)
        _persp_floor(c, M, T, fy, vx=1220, col=(226, 226, 220), kind="tiles")
        # Back-wall row of 5 glowing drink fridges flush against wall (floor y = fy)
        for fx in (230, 420, 610, 800, 990):
            PR.REG.draw(c, "drink_fridge", fx, fy + 16, 245, k=M["k"], lit_=True)
        # Parallel grounded snack aisle shelves creating clear walkable customer aisles
        PR.REG.draw(c, "store_shelf", 480, 625, 220, k=M["k"])
        PR.REG.draw(c, "store_shelf", 950, 625, 220, k=M["k"])
        # Cash counter grounded cleanly on right near the glass entrance (matching #eye layout!)
        PR.REG.draw(c, "cash_counter", 1560, 560, 175, k=M["k"])
        vgrad(c, (X0, Y0, X1, 120), [(0, (0, 0, 0), .30), (1, (0, 0, 0), 0)])
        if _is_night(M):
            glow(c, 960, 420, 560, (246, 248, 238), .20)
    return [(1.0, view)]


def _draw_hospital_bed(c, M, x, y, w=250, h=140):
    """Grounded hospital bed with steel headboard/footboard, white pillow & pale green blanket."""
    P = Pen(c, M["k"], ol=2.0)
    # Shadow underneath bed
    fill_ellipse(c, x, y + 6, w * .48, 16, (24, 34, 32), .32)
    # Steel legs
    for lx in (x - w * .44, x + w * .44):
        P.line([(lx, y - h * .38), (lx, y)], (118, 128, 130), 6)
    # Headboard (back) & mattress
    P.rect(x - w * .46, y - h, w * .92, h * .46, (162, 174, 172), r=6)
    P.rect(x - w * .45, y - h * .64, w * .90, h * .36, (226, 234, 230), r=6)
    # Pillow
    P.rect(x - w * .28, y - h * .76, w * .56, h * .20, (242, 246, 244), r=8)
    # Pale green hospital blanket folded over lower half
    P.rect(x - w * .45, y - h * .48, w * .90, h * .26, (124, 168, 154), r=5)
    # Footboard bar
    P.rect(x - w * .46, y - h * .46, w * .92, 10, (148, 158, 158), r=3)


def _hospital_ward_doorway(loc):
    """Peeking through heavy ward swing door into tiled hospital ward with real patient beds, curtains & IV pole!"""
    M = loc.M; T = _theme(loc.layout, loc._spec); fy = loc.floor_y
    def inner(c):
        from . import locations as L
        P = Pen(c, M["k"], ol=2.2)
        _wall_surface(c, M, T, 280, 75, 1360, fy - 110)
        P.rect(280, fy - 195, 1360, 160, T["wall2"], False)
        L.window(c, M, 760, 165, 220, 165, bars=0, shutters=False)
        L.window(c, M, 1140, 165, 220, 165, bars=0, shutters=False)
        _persp_floor(c, M, T, fy - 35, vx=960)
        # Actual aligned hospital beds + privacy curtain screen between them + wheelchair!
        _draw_hospital_bed(c, M, 840, fy + 25, 240, 145)
        PR.REG.draw(c, "bed_curtain_screen", 1045, fy + 15, 240, k=M["k"])
        _draw_hospital_bed(c, M, 1255, fy + 25, 240, 145)
        # IV stand beside bed 1
        P.line([(705, fy + 20), (705, fy - 195)], (166, 176, 178), 4)
        P.line([(688, fy - 195), (722, fy - 195)], (166, 176, 178), 4)
        P.rect(685, fy - 186, 18, 34, (206, 232, 234), r=4, a=.85)
        _ceiling_lamp(c, M, T, 960, 82, 132, glow_r=400)
    def door_fg(c):
        P = Pen(c, M["k"], ol=2.8)
        dark_w, dark_d = shade(T["trim"], .44), shade(T["wall2"], .52)
        P.rect(X0, Y0, 465 - X0, Y1 - Y0, dark_w, False)
        P.rect(1455, Y0, X1 - 1455, Y1 - Y0, dark_w, False)
        P.rect(465, Y0, 990, 92 - Y0, dark_w, False)
        P.rect(452, 80, 26, Y1 - 80, shade(T["trim"], .65))
        P.rect(1442, 80, 26, Y1 - 80, shade(T["trim"], .65))
        P.rect(452, 80, 1016, 26, shade(T["trim"], .65))
        # Ajar hospital door with circular porthole glass on left
        P.poly([(478, 106), (648, 138), (648, Y1 - 28), (478, Y1)], dark_d, shade=.42)
        P.circ(566, 305, 38, (28, 42, 40))
        P.circ(566, 305, 32, (118, 152, 142), False, a=.42)
        P.rect(612, 430, 14, 92, (186, 194, 194))
    return [(.85, inner), (1.18, door_fg)]


def _hospital_ward_high(loc):
    """Upper-corner ward CCTV showing 3 grounded hospital beds, privacy curtains, bedside tables & clear central aisle!"""
    M = loc.M; T = _theme(loc.layout, loc._spec)
    def view(c):
        from . import locations as L
        P = Pen(c, M["k"], ol=2.2)
        fy = 365
        _wall_surface(c, M, T, X0, Y0, 1180 - X0, fy - Y0)
        _wall_surface(c, M, T, 1180, Y0, X1 - 1180, fy - Y0, col=shade(T["wall"], .88))
        P.rect(X0, fy - 145, X1 - X0, 145, T["wall2"], False)
        P.line([(1180, Y0), (1180, fy)], T["trim"], 5)
        L.window(c, M, 310, 95, 220, 155, bars=0, shutters=False)
        L.window(c, M, 760, 95, 220, 155, bars=0, shutters=False)
        P.rect(1440, 115, 260, fy - 115, shade(T["wall2"], .82))
        _persp_floor(c, M, T, fy, vx=1180)
        # 3 grounded patient beds aligned along the back wall with privacy curtain dividers & IV stands
        for bx in (380, 820, 1260):
            _draw_hospital_bed(c, M, bx, 515, 250, 140)
            # Bedside cabinet next to each bed
            P.rect(bx + 135, 435, 58, 76, (176, 186, 182), r=4)
        PR.REG.draw(c, "bed_curtain_screen", 615, 510, 215, k=M["k"])
        PR.REG.draw(c, "bed_curtain_screen", 1055, 510, 215, k=M["k"])
        PR.REG.draw(c, "wheelchair", 1590, 650, 180, k=M["k"])
        vgrad(c, (X0, Y0, X1, 130), [(0, (0, 0, 0), .35), (1, (0, 0, 0), 0)])
        if _is_night(M):
            glow(c, 960, 480, 520, T["lamp"], .22)
    return [(1.0, view)]


def _temple_low(loc):
    """Grounded Thai Ubosot low-angle (reference: whitewashed brick walls, raised stone base, red tapered columns,
    gilded triangular gable (หน้าบัน), 2-tier orange/green glazed tile roof, chofa, bai raka & hang hong!)."""
    M = loc.M; T = _theme(loc.layout, loc._spec)
    def sky_bg(c):
        _paint_sky(c, M, 760, seed=41)
    def ubosot_up(c):
        P = Pen(c, M["k"], ol=2.4)
        # Ground courtyard & raised white stone temple platform (ฐานปัทม์) with central steps
        P.rect(X0, 710, X1 - X0, Y1 - 710, (176, 164, 142), False)
        P.poly([(180, 715), (1740, 715), (1680, 625), (240, 625)], (224, 216, 200), shade=.32)
        for sy in range(638, 716, 18):
            P.rect(740, sy, 440, 14, (206, 198, 182))
        # Whitewashed brick sanctuary wall receding behind portico columns
        P.rect(340, 315, 1240, 310, (232, 224, 208), shade=.28)
        # Central ornate red-and-gold temple entrance door
        P.rect(825, 365, 270, 260, (148, 34, 38), shade=.35)
        P.rect(812, 348, 296, 22, (226, 182, 72))
        P.line([(960, 365), (960, 625)], (226, 182, 72), 4)
        # 4 grounded tapered red lacquer portico columns with gold lotus capitals (เสาบัว)
        for cx in (390, 680, 1240, 1530):
            P.poly([(cx - 32, 628), (cx + 32, 628), (cx + 22, 305), (cx - 22, 305)], (152, 34, 38), shade=.38)
            P.poly([(cx - 34, 305), (cx + 34, 305), (cx + 26, 342), (cx - 26, 342)], (232, 186, 72), shade=.3)
            P.rect(cx - 38, 610, 76, 18, (218, 208, 190))
        # 2-tier sweeping Thai glazed tile roof (orange terracotta center + emerald green trim)
        P.poly([(110, 335), (960, 95), (1810, 335), (1710, 365), (960, 165), (210, 365)], (178, 62, 42), shade=.35)
        P.poly([(220, 240), (960, 22), (1700, 240), (1600, 268), (960, 92), (320, 268)], (46, 114, 78), shade=.35)
        # Gilded carved triangular gable (หน้าบัน) in center
        P.poly([(460, 325), (960, 145), (1460, 325)], (228, 182, 68), shade=.36)
        P.poly([(540, 315), (960, 175), (1380, 315)], (166, 44, 42), shade=.3)
        P.circ(960, 268, 42, (238, 198, 86), shade=.3)
        # Gilded bargeboard with serrated bai raka fins, curled hang hong eaves & tall slender chofa at apex!
        P.line([(110, 335), (960, 95), (1810, 335)], (238, 196, 82), 11)
        P.line([(220, 240), (960, 22), (1700, 240)], (238, 196, 82), 10)
        # Chofa sky-tassel finials at roof peaks
        P.line([(960, 24), (960, -34), (976, -54)], (244, 206, 92), 11, smooth_=True)
        P.line([(960, 96), (960, 48), (974, 34)], (244, 206, 92), 10, smooth_=True)
        # Hang hong (upward curling naga finials at eave tips)
        for ex, side in ((110, -1), (1810, 1), (220, -1), (1700, 1)):
            ey = 335 if abs(ex - 960) > 800 else 240
            P.line([(ex, ey), (ex + side * 26, ey - 32), (ex + side * 12, ey - 54)], (242, 202, 86), 9, smooth_=True)
        if _is_night(M):
            glow(c, 960, 470, 460, (255, 206, 120), .24)
    return [(.45, sky_bg), (1.0, ubosot_up)]


def _rooftop_reverse(loc):
    """Turning around on the rooftop: faces the concrete stairwell penthouse door, water tank, AC compressors & skyline!"""
    M = loc.M; T = _theme(loc.layout, loc._spec)
    def sky_bg(c):
        _paint_outdoor_vista(c, M, T, y_hor=500, show_buildings=True)
    def deck(c):
        P = Pen(c, M["k"], ol=2.3)
        fy = 655
        # Concrete rooftop parapet across mid-ground
        P.rect(X0, 520, X1 - X0, 138, (148, 146, 142), shade=.32)
        P.rect(X0, 508, X1 - X0, 18, (168, 166, 162))
        P.rect(X0, fy, X1 - X0, Y1 - fy, (118, 118, 122), False)
        _persp_floor(c, M, T, fy, vx=960, col=(118, 118, 122), kind="plaster")
        # Concrete rooftop stairwell penthouse (ห้องเครื่อง/ประตูทางขึ้นดาดฟ้า) on left-center!
        P.rect(360, 215, 580, fy - 215, (172, 168, 160), shade=.35)
        P.rect(344, 198, 612, 24, (134, 132, 128))
        # Heavy steel rooftop fire exit door + bulkhead porch lamp
        P.rect(545, 325, 210, fy - 325, (92, 102, 112), shade=.38)
        P.rect(718, 495, 16, 36, (216, 220, 224))
        P.circ(650, 286, 12, (255, 218, 138) if _is_night(M) else (210, 214, 212))
        if _is_night(M):
            glow(c, 650, 290, 220, (255, 202, 116), .30)
        # Blinking red aviation beacon on penthouse roof
        P.line([(420, 198), (420, 128)], (68, 72, 78), 5)
        P.circ(420, 122, 8, (238, 64, 58))
        if _is_night(M):
            glow(c, 420, 122, 75, (255, 72, 64), .32)
        # Grounded rooftop water tank + AC outdoor units on right
        if "water_tank_roof" in PR.REG:
            PR.REG.draw(c, "water_tank_roof", 1420, fy + 10, 255, k=M["k"])
        if "ac_outdoor" in PR.REG:
            PR.REG.draw(c, "ac_outdoor", 1120, fy + 10, 110, k=M["k"], t=0)
            PR.REG.draw(c, "ac_outdoor", 1240, fy + 10, 110, k=M["k"], t=0)
    return [(.48, sky_bg), (1.0, deck)]


def _rooftop_high(loc):
    """High angle from stairwell penthouse roof looking down across rooftop deck & over parapet to Bangkok street below!"""
    M = loc.M; T = _theme(loc.layout, loc._spec)
    def view(c):
        P = Pen(c, M["k"], ol=2.2)
        _paint_sky(c, M, 240, seed=71)
        # Dense distant city towers fading into haze
        R = random.Random(717)
        for bx in range(X0, X1, 135):
            bw = R.randint(95, 145); bh = R.randint(120, 290)
            col = mix(lit((68, 76, 92), M["k"]), M["haze"], .42)
            P.rect(bx, 385 - bh, bw, bh, col, False)
            if _is_night(M) or M.get("celestial") == "sunset":
                for wy in range(385 - bh + 22, 365, 28):
                    for wx in range(bx + 14, bx + bw - 18, 24):
                        if R.random() < .35:
                            P.rect(wx, wy, 10, 14, T["lamp"], False, a=.68)
        # Glowing city avenue far below the building edge
        P.rect(X0, 365, X1 - X0, 145, (52, 56, 66), False)
        for lx in range(X0 + 80, X1, 190):
            P.rect(lx, 425, 65, 8, (238, 196, 86), False, a=.72)
            if _is_night(M) or M.get("celestial") == "sunset":
                glow(c, lx + 30, 425, 85, (255, 198, 112), .22)
        # Foreground rooftop concrete deck & parapet occupying lower half (clear physical ledge!)
        P.rect(X0, 485, X1 - X0, 30, (162, 160, 156))
        P.rect(X0, 515, X1 - X0, Y1 - 515, (118, 118, 122), False)
        _persp_floor(c, M, T, 515, vx=960, col=(118, 118, 122), kind="plaster")
        # Same rooftop props seen from above: water tank, laundry rack, plastic table & chairs!
        if "water_tank_roof" in PR.REG:
            PR.REG.draw(c, "water_tank_roof", 1540, 615, 215, k=M["k"])
        if "laundry_rack" in PR.REG:
            PR.REG.draw(c, "laundry_rack", 460, 640, 160, k=M["k"])
        if "plastic_table_round" in PR.REG:
            PR.REG.draw(c, "plastic_table_round", 960, 685, 115, k=M["k"])
    return [(1.0, view)]


def _bus_low(loc):
    """Authentic low-angle inside Thai city bus looking UP: side windows with night city outside, seat backs,
    curved bus ceiling, glowing fluorescent strip lights, chrome grab poles & hanging straps!"""
    M = loc.M; T = _theme(loc.layout, loc._spec)
    def outside(c):
        _paint_outdoor_vista(c, M, T, y_hor=520, show_buildings=True)
    def cabin_up(c):
        P = Pen(c, M["k"], ol=2.3)
        # Curved bus ceiling converging down the aisle
        P.poly([(X0, Y0), (X1, Y0), (1480, 290), (440, 290)], (176, 182, 190), shade=.28)
        # Left & right upper window pillar frames (transparent cutouts show passing city sky!)
        for side in (-1, 1):
            x_in = 960 + side * 520
            x_out = X1 if side > 0 else X0
            # Solid lower bus body below window sill
            P.poly([(x_in, 540), (x_out, 645), (x_out, Y1), (x_in, Y1)], (126, 134, 146), shade=.35)
            # Upper window lintel beam
            P.poly([(x_in, 290), (x_out, Y0 + 90), (x_out, Y0 + 180), (x_in, 335)], (134, 142, 154), shade=.32)
            # Window divider mullions converging toward front of bus
            for k in range(3):
                u = (k + .25) / 3.0
                px = x_in + (x_out - x_in) * (u ** 1.2)
                yt = 290 + (Y0 + 90 - 290) * (u ** 1.2)
                yb = 540 + (645 - 540) * (u ** 1.2)
                P.line([(px, yt), (px, yb)], (92, 98, 108), 16 + 12 * u)
        # Back bulkhead window frame
        P.rect(440, 290, 1040, 250, (92, 98, 108))
        P.rect(490, 325, 940, 175, (28, 38, 52) if _is_night(M) else (164, 192, 212))
        P.rect(440, 540, 1040, Y1 - 540, (112, 120, 132), False)
        # Glowing overhead fluorescent light panels
        for k in range(4):
            u0, u1 = k / 4.0, (k + .78) / 4.0
            y0 = 15 + 245 * (u0 ** 1.15); y1 = 15 + 245 * (u1 ** 1.15)
            w0, w1 = 210 - 115 * u0, 210 - 115 * u1
            P.poly([(960 - w0, y0), (960 + w0, y0), (960 + w1, y1), (960 - w1, y1)],
                   T["lamp"] if _is_night(M) else (238, 242, 246))
        if _is_night(M):
            glow(c, 960, 140, 440, T["lamp"], .28)
        # Converging chrome grab rails & dangling straps
        for side in (-1, 1):
            P.line([(960 + side * 590, Y0 + 30), (960 + side * 240, 310)], (202, 208, 216), 13)
            for k in range(4):
                u = (k + .25) / 4.0
                sx = 960 + side * (590 - 350 * u)
                sy = (Y0 + 30) + (310 - (Y0 + 30)) * u
                P.line([(sx, sy), (sx, sy + 95 - 35 * u)], (46, 50, 56), 4.5)
                c.arc(sx, sy + 114 - 40 * u, 22 - 7 * u, 0, TAU)
                src(c, lit((232, 230, 224), M["k"])); c.set_line_width(6 - 2 * u); c.stroke()
        # Foreground blue bus seat backs along bottom left/right
        for sx in (180, 1460):
            P.rect(sx, 625, 280, 210, (56, 92, 138), r=24, shade=.36)
            P.rect(sx + 18, 610, 244, 24, (192, 198, 206), r=8)
    return [(.50, outside), (1.0, cabin_up)]


def _canal_plan(loc):
    def plan(c):
        p = Pen(c, loc.M['k'], ol=2)
        p.rect(X0, Y0, X1-X0, Y1-Y0, (57, 106, 102), False)
        rng = random.Random(63)
        for _ in range(210):
            x, y = rng.randrange(400, 1500), rng.randrange(Y0, Y1)
            p.line([(x,y), (x+rng.randrange(12, 70),y-3)], (162, 197, 173), 3, .42)
        # Bank-relative coordinates: roof ridges inland, landing fingers out on the water.
        for bank, side, offset in [(490,1,0),(1460,-1,125)]:
            def deck(y, length, depth):
                x = min(bank, bank+side*length)
                p.rect(x,y,length,depth,(160,112,75))
                for dx in range(8,length,16):
                    p.line([(x+dx,y),(x+dx,y+depth)], (103,71,51), 2)
                for dx in (8,length-8):
                    for dy in (8,depth-8):
                        p.circ(x+dx,y+dy,6,(94,63,44))
            p.rect(min(bank,bank-side*900),Y0,900,Y1-Y0,(115,86,61))
            for y in range(-480+offset, Y1, 290):
                deck(y+175, 175, 65)
                ridge, eave = bank-side*320, bank-side*62
                for edge, col in [(eave,(183,87,58)),(ridge-side*520,(136,65,47))]:
                    p.poly([(edge,y),(ridge,y+30),(ridge,y+245),(edge,y+275)],col)
                    for dy in range(45,240,24):
                        p.line([(ridge,y+dy),(edge,y+dy)], (110,56,42), 2,.6)
        # Moored alongside the right landing; canopy, open bow and exposed drive shaft in plan.
        c.save(); c.translate(1218,413); c.rotate(-.10)
        p.poly([(0,-178),(35,-114),(47,-35),(41,121),(19,149),(-24,147),(-45,112),(-42,-52),(-30,-125)],(180,112,57))
        p.poly([(0,-149),(29,-92),(33,110),(-30,112),(-28,-92)],(92,64,45))
        p.rect(-40,-59,80,124,(65,144,146),r=9)
        for y in (-49,48): p.rect(-39,y,78,7,(224,191,120),False)
        p.rect(-17,99,34,29,(67,68,65)); p.line([(0,114),(14,198)],(179,174,148),6)
        c.restore()
    return [(1.,plan)]


_SHOP_SIGNS = [(192,65,54),(53,126,148),(218,165,61)]


def _alley_plan(loc):
    def plan(c):
        p = Pen(c,loc.M['k'],ol=2)
        p.rect(X0,Y0,X1-X0,Y1-Y0,(149,144,135),False)
        for edge, side in [(610,-1),(1330,1)]:
            for i,y in enumerate(range(-440+(side+1)*54,Y1,236)):
                def slab(inner, outer, dy, h, col):
                    p.rect(min(edge+side*inner,edge+side*outer),y+dy,outer-inner,h,col)
                slab(0,900,0,236,(197,186,164)); slab(115,900,4,224,(141,143,138))
                slab(140,880,16,199,(164,161,149)); slab(26,118,12,205,_SHOP_SIGNS[i%3])
                for dy in range(24,210,30): slab(28,116,dy,8,(224,206,168))
                slab(195,273,38,55,(211,208,192)); p.circ(edge+side*234,y+65,18,(103,109,108))
                slab(-9,0,0,236,(89,88,83))
            for y in ((215,540) if side<0 else (354,)):
                x = edge-side*68
                c.save(); c.translate(x,y); c.rotate(.23*side)
                p.rect(-10,-71,20,143,(47,46,45),r=8); p.rect(-21,-51,42,102,(168,75,57),r=16)
                p.rect(-15,-1,30,42,(63,60,58),r=8); p.line([(-30,-37),(30,-37)],(68,70,70),6); c.restore()
        for dy in (0,11,22):
            p.line([(570,74+dy),(925,180+dy),(1360,245+dy)],(55,55,55),3,smooth_=True)
    return [(1.,plan)]


def _alley_return(loc):
    M = loc.M
    def street(c):
        p = Pen(c,M['k'],ol=2)
        p.rect(X0,436,X1-X0,Y1-436,(149,144,135),False)
        # The lane opens onto a transverse street, not another length of striped highway.
        p.rect(X0,441,X1-X0,22,(114,116,117),False)
        for side in (-1,1):
            def at(depth, height):
                return (870+side*550*depth,420+height*depth)
            for i,(back,front) in enumerate(zip((.20,.32,.52,.88,1.5),(.32,.52,.88,1.5,3.4))):
                def bay(a,b,top,base,col):
                    p.poly([at(a,top),at(b,top),at(b,base),at(a,base)],col)
                bay(back,front,-370,220,(181,171,155)); bay(back+.01,front-.01,-95,210,(93,90,84))
                bay(back,front,-137,-91,_SHOP_SIGNS[(i+side)%3]); bay(back+.02,front-.02,-310,-198,(191,201,192))
                if (i + (side > 0)) % 3 == 0:
                    bay(back+.01,front-.01,-84,205,(110,87,68))
                    for h in (15,91,167):
                        for j in range(7):
                            z = back + (front-back)*(.08+.12*j)
                            bay(z,z+.07*(front-back),h-27-j%3*6,h,_SHOP_SIGNS[(i+j)%3])
                        bay(back+.01,front-.01,h,h+7,(196,166,119))
                else:
                    for h in (-50,-15,20,55,90,125,160): bay(back+.01,front-.01,h,h+4,(153,149,139))
            x,y = at(1.0 if side<0 else .62,220)
            PR.REG.draw(c,'motorbike',x-side*60,y,118 if side<0 else 75,k=M['k'],flip=side>0)
        for dy in (0,13,26):
            p.line([(X0,dy),(420,128+dy),(822,178+dy),(1380,74+dy),(X1,-130+dy)],(43,43,46),4,smooth_=True)
    return [(.4,lambda c: _paint_outdoor_vista(c,M,_theme(loc.layout,loc._spec),455,True)),(1.,street)]


def _temple_court(loc, from_portico):
    from . import locations as L
    M = loc.M
    def distance(c):
        _paint_sky(c,M,545); L.treeline(c,M,510,155,11,.6)
    def court(c):
        p = Pen(c,M['k'],ol=2)
        def landmark(key,x,y,h): SC.REG.draw(c,key,x,y,h,k=M['k'])
        L.ground(c,M,500,(196,186,166),13)
        for x in range(-1600,3500,280):
            p.line([(920+(x-920)*.10,500),(x,Y1)],(153,137,116),2)
        for y in (525,566,646,790): p.line([(X0,y),(X1,y)],(153,137,116),2)
        if from_portico:
            # Looking out from the hall: its own facade is behind the lens.
            landmark('sala',310,540,210); landmark('tree_banyan',1380,605,475)
        else:
            landmark('pagoda_gold',750,536,335)
            # Sightline along the hall's colonnade. The near gable masks the ends
            # of both roof planes; column spacing contracts towards the far end.
            p.poly([(998,602),(1630,503),(1855,504),(1325,640),(998,640)],(203,178,142))
            p.poly([(1180,330),(1770,295),(1770,501),(1180,615)],(208,172,121))
            for x,y,h in [(1740,507,215),(1650,525,226),(1538,547,244),(1390,578,264),(1210,615,285)]:
                p.rect(x-12,y-h,24,h,(154,62,41)); p.rect(x-18,y-12,36,12,(230,190,112))
            for pts,col in [([(1100,138),(1665,180),(1840,303),(1325,357)],(178,74,45)),
                            ([(1120,197),(1700,215),(1870,327),(1350,397)],(66,109,76))]:
                p.poly(pts,col); p.line(pts[2:],(235,184,75),8)
            p.poly([(938,385),(1100,138),(1350,397)],(223,168,67))
            p.poly([(966,373),(1102,171),(1318,383)],(150,54,39))
            p.poly([(1028,350),(1106,238),(1231,357)],(221,164,67))
            p.poly([(976,390),(1318,401),(1318,616),(976,617)],(219,188,143))
            p.rect(1085,423,104,190,(150,51,39)); p.line([(1137,424),(1137,613)],(223,178,85),5)
            for x in (990,1280):
                p.rect(x,392,26,227,(151,53,38)); p.rect(x-5,394,36,17,(231,183,74))
            p.line([(935,373),(938,385),(1100,138),(1104,110)],(237,189,82),7)
            landmark('buddha_statue',810,655,192); landmark('tree_banyan',220,700,635)
    def portico(c):
        p = Pen(c,M['k'],ol=3)
        for x in (145,1700):
            p.poly([(x,810),(x+105,810),(x+89,Y0),(x+15,Y0)],(147,54,44))
            p.rect(x-8,720,121,26,(202,160,77)); p.rect(x-18,746,141,66,(190,174,150))
        p.rect(X0,Y0,X1-X0,215,(113,66,49)); p.rect(X0,45,X1-X0,14,(208,163,72))
    layers = [(.4,distance),(1.,court)]
    if from_portico: layers.append((1.18,portico))
    return layers


_BESPOKE_ANGLES = {
    ('canal_houses', 'top_down'): _canal_plan,
    ('soi_alley', 'top_down'): _alley_plan,
    ('soi_alley', 'reverse'): _alley_return,
    ('temple', 'reverse'): lambda loc: _temple_court(loc, True),
    ('temple', '3q_l'): lambda loc: _temple_court(loc, False),
    ("bedroom", "doorway"): _bedroom_doorway,
    ("bedroom", "high"): _bedroom_high,
    ("convenience_store", "doorway"): _convenience_doorway,
    ("convenience_store", "high"): _convenience_high,
    ("hospital_ward", "doorway"): _hospital_ward_doorway,
    ("hospital_ward", "high"): _hospital_ward_high,
    ("temple", "low"): _temple_low,
    ("rooftop", "reverse"): _rooftop_reverse,
    ("rooftop", "high"): _rooftop_high,
    ("bus_interior", "low"): _bus_low,
}


# ================================================================ Dispatcher
def build_layers(loc, angle):
    """Return list of (parallax, draw_fn) tuples for any real perspective angle of `loc`."""
    # 1. Per-layout custom angle painter hook (highest priority — used when user/author adds bespoke angle art)
    custom = loc._spec.get("angles") or {}
    if angle in custom:
        return custom[angle](loc.M)

    # 2. Bespoke 3D-consistent angle overrides for iconic locations
    bespoke = _BESPOKE_ANGLES.get((loc.layout, angle))
    if bespoke:
        return bespoke(loc)

    # 3. Dedicated architectural angle painters
    if angle == "reverse":
        return _build_reverse(loc)
    if angle == "doorway":
        return _build_doorway(loc)
    if angle == "low":
        return _build_low(loc)
    if angle == "high":
        return _build_high(loc)
    if angle == "side_track":
        return _build_side_track(loc)
    if angle == "top_down":
        return _build_top_down(loc)
    if angle == "3q_l":
        return _build_3q(loc, side=-1)
    if angle == "3q_r":
        return _build_3q(loc, side=1)
    if angle == "dash_rev":
        return _build_dash_rev(loc)
    return loc._spec["layers"](loc.M)
