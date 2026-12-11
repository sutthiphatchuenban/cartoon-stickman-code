"""Side elevations for the working station; dimensions in meters from its anchor.

Boxes are emitted separately so the painter can sort a rail, its load, and the
posts in the opposite order in a reverse angle. The public side faces the lane.
"""
TIMBER = (150, 105, 69)
PLANK = (192, 151, 106)
IRON = (85, 103, 111)
BRASS = (199, 157, 83)
CLOTH = (126, 168, 151)
STONE = (160, 153, 135)
LEAF = (102, 140, 89)


def fixture(kind, on_floor):
    boxes = []
    def part(x,z,w,d,b,t,c): boxes.append((x,z,w,d,b,t,c))
    def deck(w,d,h,col): part(0,0,w,d,0,h,col)
    def posts(w,d,h,col):
        for x in (-w/2,w/2):
            for z in (-d/2,d/2): part(x,z,.12,.12,0,h,col)
    level = .08 if on_floor else .83
    if kind in ('stall','shade','gate','hoist','loft'):
        height = 2.65 if kind == 'hoist' else 2.15
        posts(2.5,1.5,height,IRON if kind=='hoist' else TIMBER)
        if kind in ('shade','stall'):
            for i in range(8):
                part(-1.4+i*.4,0,.4,1.9,height,height+.12,CLOTH if i%2 else PLANK)
        else:
            for z in (-.75,.75): part(0,z,2.7,.18,height-.16,height,BRASS if kind=='hoist' else TIMBER)
        if kind == 'loft':
            for i in range(7): part(-1.14+i*.38,0,.15,1.6,height,height+.07,PLANK)
        if kind == 'hoist':
            part(.72,0,.2,1.7,height,height+.17,IRON)
            part(.72,.28,.045,.045,1.4,height,IRON); part(.63,.28,.22,.08,1.4,1.48,BRASS)
    if kind == 'forum':
        for i in range(2): part(0,1.0+i*.42,2.75,.41,0,.26+i*.23,PLANK)
    elif kind == 'queue':
        for x in (-1.12,1.12):
            for z in (-.94,.94): part(x,z,.10,.10,0,.95,BRASS)
            part(x,0,.06,1.88,.76,.82,CLOTH)
    elif kind == 'rack':
        for x in (-1.1,1.1): part(x,.55,.11,.75,0,1.7,TIMBER)
        for y in (.35,1,1.62): part(0,.58,2.3,.72,y,y+.07,PLANK)
    elif kind == 'lookout':
        deck(2.6,1.8,.25,PLANK); level = .25 if on_floor else .96
        for x in (-1.2,1.2): part(x,.76,.14,.14,.25,1.28,TIMBER)
        part(0,.76,2.54,.14,1.17,1.3,TIMBER)
    elif kind == 'gauge':
        part(1,.64,.17,.16,0,2.35,IRON)
        for i in range(8): part(.93,.55,.22 if i%2==0 else .12,.05,.28+i*.25,.33+i*.25,BRASS)
    elif kind in ('trough','bed'):
        deck(2.5,1.55,.28,TIMBER); part(0,0,2.32,1.38,.28,.30,LEAF if kind=='bed' else CLOTH)
        if kind == 'bed':
            for x in (-.8,0,.8): part(x,.05,.27,1.25,.30,.43,LEAF)
        level = .43
    elif kind == 'hearth':
        deck(2.3,1.55,.58,STONE); part(.89,.48,.37,.4,.58,2.0,STONE); level=.58
    elif kind == 'scale':
        deck(2.5,1.55,.25,IRON); part(-1,.56,.12,.12,.25,1.42,IRON)
        part(-.96,.56,.50,.27,1.42,1.73,BRASS); level=.25
    elif kind != 'bench' and kind not in ('stall','shade','gate','hoist','loft'):
        raise ValueError(kind)
    if level >= .8:
        posts(1.64,.86,level-.1,TIMBER); part(0,0,1.98,1.07,level-.1,level,PLANK)
    elif level == .08:
        deck(2.3,1.55,.08,STONE)
    return boxes, level


# Three different neighbours per district. The fourth quadrant looks out over open ground.
NEIGHBOURS = {
    'delta': ('sc_thai_rice_barn','tree_sugar_palm','rice_plants'),
    'orchard': ('tree_mango','sc_greenhouse_glass','tree_tamarind'),
    'estuary': ('house_stilt','tree_coconut','sc_wooden_dock_arch'),
    'port': ('sc_cargo_ship','sc_lighthouse_red','sc_shipyard_crane'),
    'rail': ('water_tower','sc_overpass_arch','rail_gateway'),
    'campus': ('sc_university_hall','school_building','tree_rain'),
    'fair': ('sc_ferris_wheel','temple_hall','tree_frangipani'),
    'food': ('shophouse','sc_bakery_facade','sc_food_truck_stall'),
    'craft': ('sc_old_watermill','house_stilt','sc_silk_bazaar_gate'),
    'heritage': ('temple_hall','tree_banyan','sc_khmer_sanctuary'),
    'civic': ('sc_bank_branch','sc_court_house','sc_bus_shelter_mod'),
    'upland': ('mountain','cliff','sc_camping_cabin'),
    'ruins': ('sc_ruined_abbey','sc_abandoned_school','sc_boarded_cabin'),
    'fieldlab': ('sc_old_observatory','tree_pine','sc_radio_tower'),
    'orbit': ('sc_space_elevator','sc_solar_windmill','sc_terraform_spire'),
    'fable': ('sc_fairy_castle','sc_world_tree_trunk','sc_sky_lighthouse'),
    'stage': ('sc_cinema_marquee','sc_concert_stage','sc_radio_tower'),
}
