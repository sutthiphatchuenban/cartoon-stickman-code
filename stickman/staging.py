# -*- coding: utf-8 -*-
"""Staging rules: real-world nominal sizes, wall/ceiling mounts, solid extents and
annotation helpers shared by the engine's placement checks and review tools.

The catalog draws in unit space (height = 1).  For placement we need to know how
tall an asset really is compared with an adult stickman (h = 1.0).  ``NOMINAL``
stores that ratio; ``nominal_for`` falls back to a conservative waist-high prop.
Mounted pieces must be authored at their wall/ceiling anchor and are never
auto-scaled from the floor line.
"""
import cairo
from functools import lru_cache

W, H = 1920, 800

# Staging height as a ratio of an adult stickman (1.0 == 330 px at the floor line).
# Curated for the pieces stories actually place on the ground; unknown props fall
# back to 0.55 (a waist-high object), which is safer than the old flat 200 px.
NOMINAL = {
    # vehicles / transport
    "bicycle": .42, "motorbike": .45, "motorbike_helmet": .18, "wheelchair": .50,
    "tuk_tuk": .72, "pickup_truck": .74, "car_sedan": .55, "taxi_car": .56,
    "van_passenger": .82, "city_bus": 1.10, "songthaew": .88, "oxcart": .55,
    "boat_wood": .26, "longtail_boat": .40, "gas_pump": .62, "road_barrier": .45,
    "street_lamp": .92, "traffic_light": .78, "signpost_warning": .55,
    # doors / built openings
    "door_wood": 1.24, "door_slat_thai": 1.24, "gate_iron": 1.18, "shop_shutter": .90,
    "window_wood": .85, "window_bars": .85, "stairs_wood": .95,
    "fence_bamboo": .55,
    # furniture
    "table_wood": .32, "table_low": .14, "chair_wood": .40, "stool_plastic": .30,
    "bench_bamboo": .22, "cabinet": .55, "wardrobe_mirror": .78, "mirror_round": .62,
    "spirit_house": .52, "altar_buddha": .48, "coffin": .24, "coffin_flowers": .30,
    "mat_mattress": .10, "mosquito_net": 1.15, "bed_wood": .38,
    "hospital_bed": .34, "iv_stand": .72, "bed_curtain_screen": .82,
    "school_desk": .34, "office_desk": .40, "office_chair": .45,
    "locker_row": .82, "plastic_table_round": .38, "plastic_chair": .34,
    "store_shelf": .82, "cash_counter": .58, "metal_bench": .30,
    "funeral_wreath": .55, "funeral_portrait": .55, "toilet_bowl": .38,
    "wash_basin": .45, "parasol": .50,
    # street / market
    "market_stall": .55, "noodle_cart": .58, "ice_chest": .38, "water_jar": .42,
    "bucket": .24, "basket_bamboo": .28, "plastic_crate": .20, "pinto": .16,
    "trash_bin": .34, "potted_plants_row": .42, "laundry_rack": .55,
    "water_tank_roof": .62, "fire_pit": .22, "scarecrow": .62,
    # home electronics / appliances
    "fridge": .82, "drink_fridge": .90, "vending_machine": .88, "gas_cylinder": .42,
    "rice_cooker": .20, "fan_stand": .45, "ac_outdoor": .42, "tv_old": .28,
    "radio_old": .20, "ceiling_fan": .18, "ac_unit": .25,
    "laptop": .10, "desktop_computer": .22, "phone": .07,
    # ritual / small objects
    "oil_lamp": .26, "candle": .18, "candle_group": .24, "flashlight": .10,
    "lantern_paper": .38, "torch_fire": .55, "incense": .28, "garland": .18,
    "offering_tray": .14, "amulet": .08, "sacred_thread": .25, "talisman_paper": .18,
    "doll_creepy": .17, "doll_kuman": .20, "grave_stone": .42, "chedi_small": .55,
    "bone_pile": .18, "sarong_hanging": .72, "chain_hanging": .60,
    "bulb_hanging": .20, "fluorescent": .12, "string_lights": .25,
    # expansion props (common ones)
    "pr_mookratha_pot": .16, "pr_somtum_mortar": .22, "pr_dumbbell_set": .55,
    "pr_treadmill": .52, "pr_cat_tree": .62, "pr_air_fryer": .25,
    "pr_microwave_modern": .25, "pr_toaster_pop": .20, "pr_water_dispenser": .50,
    "pr_atm_machine": .72, "pr_ticket_kiosk": .72, "pr_photo_booth": .85,
    "pr_espresso_mach": .48, "pr_washing_mach": .55, "pr_dryer_mach": .55,
    "pr_electric_scooter": .48, "pr_rolling_suitcase": .32, "pr_yellow_suitcase": .32,
    "pr_fish_aquarium": .45, "pr_arcade_cab": .85, "pr_claw_machine": .82,
    "pr_dj_turntable": .28, "pr_drum_kit": .55, "pr_retro_keyboard": .08,
    "pr_mech_keyboard": .08, "pr_curved_monitor": .28, "pr_stock_monitor": .28,
    "pr_quad_drone": .20, "pr_ring_light": .70, "pr_karaoke_speaker": .62,
    "pr_police_siren_light": .22, "pr_crime_tape_post": .62,
    "pr_evidence_bag_knife": .35, "pr_evidence_bag_key": .30,
    "pr_metal_safe": .52, "pr_iron_shackles": .45, "pr_handcuffs_steel": .30,
    "pr_medical_fridge": .78, "pr_morgue_tray": .28, "pr_defibrillator": .38,
    "pr_iv_drip_stand": .72, "pr_ekg_monitor": .45,
    "pr_corkboard_clues": .62, "pr_ouija_board": .12,
    "pr_crystal_ball_purple": .20, "pr_crystal_ball_green": .20,
    "pr_cursed_musicbox": .28, "pr_creepy_chest": .38,
    "pr_wooden_crate": .42, "pr_oak_barrel": .55, "pr_blacksmith_anvil": .42,
    "pr_pipa_lute": .18, "pr_taiko_drum": .55, "pr_medieval_lute": .18,
    "pr_quiver_full": .40, "pr_brass_scale": .45, "pr_handcarts": .50,
    "pr_laser_rifle": .18, "pr_plasma_rifle": .18, "pr_railgun_heavy": .20,
    "pr_energy_shield": .55, "pr_holo_projector": .28, "pr_cryo_pod_blue": .88,
    "pr_bio_chamber": .90, "pr_fusion_core": .88, "pr_teleport_pad": .22,
    "pr_witch_cauldron": .38, "pr_dragon_egg_red": .30, "pr_dragon_egg_blue": .30,
    "pr_dragon_egg_gold": .30, "pr_genie_lamp": .16, "pr_paladin_shield": .55,
    # common scenery that stories place as a single talking point
    "sala": .80, "hut_field": .80, "house_stilt": 1.55, "house_stilt_dark": 1.55,
    "house_thai_traditional": 1.35, "shack": .85, "temple_hall": 1.65,
    "chedi": .95, "pagoda_gold": .95, "buddha_statue": .60, "pier": .25,
    "bridge_wood": .35, "water_tower": 1.25, "bus_stop": .85, "market_stall": .55,
    "noodle_cart": .58, "cemetery_gate": .75, "grave_stone": .42,
}

# Pieces that hang from a wall or ceiling.  They are authored at the mount point,
# so floor perspective scaling and floor-ground checks must not be applied.
CEILING = {
    "bulb_hanging", "fluorescent", "chain_hanging", "string_lights",
    "ceiling_fan", "chandelier", "lantern_paper", "sarong_hanging",
    "sacred_thread", "garland", "smoke_detector",
}
WALL = {
    "wall_clock", "calendar", "photo_frame", "window_wood", "window_bars",
    "curtain", "ac_unit", "blackboard", "altar_buddha", "fire_extinguisher",
    "pr_corkboard_clues", "pr_security_cam_prop", "shop_shutter",
}


# Prefixes used by mapped packs / angle kits to namespace a spot per camera view.
# Any spot whose first token is one of these belongs to that view only.
VIEW_PREFIXES = {
    "eye", "reverse", "side_track", "high", "top_down", "low", "3q_l", "3q_r",
    "doorway", "dash_rev", "otl", "otr", "front",
}


def mount_for(asset_id):
    """'floor' | 'wall' | 'ceiling' - how the asset's bottom anchor should behave."""
    if asset_id in CEILING:
        return "ceiling"
    if asset_id in WALL:
        return "wall"
    return "floor"


# Props whose whole purpose is to overlay people (net over a sleeper, curtain in
# front of a hiding character). Overlap checks skip them by default.
SOFT_OVERLAP = {"mosquito_net", "curtain", "sarong_hanging"}

# Large street clutter that must never be painted/anchor inside an actor spot.
# Used to keep baked set dressing warnings focused on real hazards instead of
# beds/chairs/shrines that actors legitimately stand in front of.
HAZARD_IDS = {
    "motorbike", "bicycle", "tuk_tuk", "pickup_truck", "car_sedan", "taxi_car",
    "van_passenger", "city_bus", "songthaew", "oxcart", "noodle_cart",
    "market_stall", "spirit_house", "coffin_flowers",
}
HAZARD_PREFIXES = ("car_", "van_", "food_cart", "coffee_cart", "ice_cream",
                   "pr_cart", "pr_truck", "pr_van", "pr_booth", "pr_kiosk")

# Only vehicles are treated as hazards when BAKED into a set layer: carts/stalls/
# shrines are legitimate storefront furniture that characters stand in front of.
BAKED_HAZARD = {"motorbike", "bicycle", "tuk_tuk", "pickup_truck", "car_sedan",
                "taxi_car", "van_passenger", "city_bus", "songthaew", "oxcart"}
BAKED_PREFIXES = ("car_", "van_")


def is_hazard(asset_id):
    return asset_id in HAZARD_IDS or asset_id.startswith(HAZARD_PREFIXES)


def is_baked_hazard(asset_id):
    return asset_id in BAKED_HAZARD or asset_id.startswith(BAKED_PREFIXES)


def soft_overlap(asset_id):
    return asset_id in SOFT_OVERLAP


def nominal_for(asset_id, kind="prop"):
    """Real height as a ratio of an adult (1.0), or None when unknown/manual."""
    if mount_for(asset_id) != "floor":
        return None
    if asset_id in NOMINAL:
        return NOMINAL[asset_id]
    # Generic suffix/word hints make the table work for the long tail (300+ props
    # per expansion pack, project-local originals) without requiring an entry for
    # every ID.  Specific NOMINAL entries above always win.
    # Match whole underscore tokens ("unknown_cart" -> cart, but "street" is not
    # "tree" and "scarf" is not "car").
    tokens = set(asset_id.split("_"))
    for key, ratio in (
        ("truck", .75), ("songthaew", .88), ("bus", 1.05), ("van", .82),
        ("car", .55), ("tuk", .72), ("boat", .30), ("oxcart", .55),
        ("motorbike", .45), ("bicycle", .42), ("cart", .58), ("stall", .58),
        ("kiosk", .72), ("booth", .80), ("shrine", .52),
        ("door", 1.20), ("gate", 1.15), ("window", .85), ("tower", 1.00),
        ("house", 1.35), ("shack", .85), ("tree", .90), ("shelf", .80),
        ("cabinet", .55), ("fridge", .85), ("machine", .60), ("monitor", .28),
        ("screen", .30), ("terminal", .35), ("pump", .60), ("bed", .35),
        ("table", .32), ("chair", .40), ("bench", .25), ("coffin", .25),
        ("statue", .70), ("jar", .40), ("crate", .30), ("barrel", .50),
        ("lantern", .30), ("lamp", .50), ("wreath", .55),
    ):
        if key in tokens:
            return ratio
    return .55 if kind == "prop" else None


@lru_cache(maxsize=4096)
def solid_width(asset_id, kind="prop"):
    """Ink width of the solid drawing in height units (1.0 = asset height).

    Mirrors catalog.cell_prop / mapped_paint.span: measure the actual painting,
    not the nominal aspect hint, so wheel/fender overhangs are counted.
    """
    from . import props as PR, scenery as SC
    reg = PR.REG if kind == "prop" else SC.REG if kind == "scenery" else None
    if reg is None or asset_id not in reg:
        return None
    try:
        surface = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)
        reg.draw(cairo.Context(surface), asset_id, 0, 0, 100)
        _, _, w, _ = surface.ink_extents()
        return max(.05, w / 100)
    except Exception:
        try:
            return max(.05, float(reg[asset_id].aspect))
        except Exception:
            return None


def screen_box(x, y, h, width_units, kind="thing", label="", z=None):
    """World-space placement box. (x,y) bottom-centre; y grows down."""
    w = max(1.0, (width_units or .5) * h)
    box = dict(x0=x - w / 2, x1=x + w / 2, y0=y - h, y1=y,
               cx=x, cy=y - h * .5, w=w, h=h, kind=kind, label=label, z=y if z is None else z)
    return box


def overlap(a, b):
    """Intersection area plus ratios relative to the smaller/a actor box."""
    ix = max(0.0, min(a["x1"], b["x1"]) - max(a["x0"], b["x0"]))
    iy = max(0.0, min(a["y1"], b["y1"]) - max(a["y0"], b["y0"]))
    area = ix * iy
    amin = max(1.0, a["w"] * a["h"])
    bmin = max(1.0, b["w"] * b["h"])
    return area, area / amin, area / bmin, ix, iy


def actor_boxes(x, y, h):
    """Body box plus a tighter head/face box used for occlusion errors."""
    body = screen_box(x, y, h, .52, kind="actor")
    head = dict(x0=x - .18 * h, x1=x + .18 * h,
                y0=y - .98 * h, y1=y - .56 * h,
                cx=x, cy=y - .77 * h, w=.36 * h, h=.42 * h,
                kind="head", label="head", z=y)
    return body, head


def obstacle_boxes(loc, floor_y=None):
    """Baked ground props recorded while the location layers were painted."""
    try:
        return loc.ensure_obstacles()
    except Exception:
        return []


# ------------------------------------------------------------------ PIL annotations
def annotate(draw, box, colour, scale=1.0, bar_px=0, label=True):
    """Draw a world-space staging box onto a scaled PIL image (video bars included)."""
    x0 = box["x0"] * scale
    x1 = box["x1"] * scale
    y0 = bar_px + box["y0"] * scale
    y1 = bar_px + box["y1"] * scale
    draw.rectangle([x0, y0, x1, y1], outline=colour, width=2)
    if label:
        txt = box.get("label") or box.get("kind", "")
        z = box.get("z")
        if z is not None:
            txt += f"  z={z:.0f}"
        draw.text((x0 + 3, max(0, y0 - 13)), txt, fill=colour)
