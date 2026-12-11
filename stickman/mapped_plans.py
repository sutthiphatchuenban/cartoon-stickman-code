"""Meter-space forecourts. X/Z are east/north; all elevations are above the same datum."""
from dataclasses import dataclass, replace
from math import cos, sin, radians, hypot


@dataclass(frozen=True)
class Survey:
    landmark: tuple
    station: tuple
    marker: tuple
    spine: tuple
    width: float


# Building apron, working station, district boundary, public right of way.
SURVEYS = {
    'bank': Survey((-5.2, 4.1), (4.6, -4.2), (7.2, 3.5), ((-10, 0), (0, 0), (10, 0)), 2.3),
    'rows': Survey((5.1, 4.8), (-4.8, -4.3), (-7, 5.2), ((0, -9), (0, 0), (0, 9)), 2),
    'court': Survey((-5.4, 4.5), (4.6, 5), (6.1, -6.2), ((-9, -3), (0, 0), (8, -4)), 3.2),
    'bays': Survey((-5.3, 4.8), (5.1, -4.4), (-6.4, -5.8), ((-10, 0), (0, 0), (10, 0)), 2.7),
    'aisle': Survey((-4.8, 4.8), (4.7, -4.3), (6.2, 5.3), ((0, -9), (0, 0), (0, 9)), 2.5),
    'fork': Survey((5.4, 4.6), (-4.8, 5), (6, -5.8), ((-9, 0), (0, 0), (0, -9)), 2.1),
    'yard': Survey((-5.8, 5), (4.5, -4.6), (6, 5.4), ((-10, -2), (0, 0), (9, 1)), 3.6),
}

# District amenities on the far perimeter are functional, not randomly scattered decor.
# Fixture, boundary material, public paving, district orientation in degrees.
DISTRICTS = {
    'delta': ('haystack', 'earth', 'gravel', 0),
    'orchard': ('tree_fruit_jackfruit', 'grass', 'earth', -10),
    'estuary': ('grass_tall', 'sand', 'plank', 7),
    'port': ('sc_container_stack', 'concrete', 'plank', 0),
    'rail': ('sc_retro_train_depot', 'gravel', 'brick', -6),
    'campus': ('sc_dorm_building', 'grass', 'brick', 5),
    'fair': ('sala', 'earth', 'brick', 10),
    'food': ('market_stall', 'brick', 'stone', -8),
    'craft': ('shack', 'gravel', 'plank', 4),
    'heritage': ('chedi', 'grass', 'stone', 8),
    'civic': ('sc_townhouse_row', 'concrete', 'brick', -3),
    'upland': ('tree_pine', 'grass', 'gravel', -9),
    'ruins': ('sc_dead_willow', 'earth', 'stone', 6),
    'fieldlab': ('tent_camp', 'grass', 'gravel', -4),
    'orbit': ('sc_colony_dome', 'gravel', 'metal', 3),
    'fable': ('sc_autumn_magic_tree', 'grass', 'stone', 9),
    'stage': ('theatre_kiosk', 'brick', 'plank', -5),
}

# Shift lens vertically so every camera keeps the central performance mark in frame.
VIEWS = {'eye': (0, 2.7), 'reverse': (180, 2.7), 'side_track': (90, 3.2), 'high': (-22, 10.5)}


class Lens:
    def __init__(self, angle, bearing, distance=18, center_y=588):
        yaw, self.alt = VIEWS[angle]
        self.s, self.c = sin(radians(yaw - bearing)), cos(radians(yaw - bearing))
        self.distance = distance
        self.horizon = center_y - self.alt * self.scale(0,0)

    def depth(self, x, z):
        return self.s * x + self.c * z

    def scale(self, x, z):
        return 1800 / (self.distance + self.depth(x, z))

    def point(self, x, z, h=0):
        k = self.scale(x, z)
        return 960 + k * (self.c * x - self.s * z), self.horizon + k * (self.alt - h)


def towards(p, distance):
    x, z = p
    scale = distance / hypot(x, z)
    return x * scale, z * scale


class Plan:
    def __init__(self, row):
        self.family, self.thai, self.marker, self.name, self.form, self.landmark, self.prop, self.station = row
        self.layout = f'mapped_{self.family}_{self.name}'
        self.survey = SURVEYS[self.form]
        self.moored = self.family == 'port' and self.name == 'marina_supply'
        if self.moored:
            self.survey = replace(self.survey, landmark=(self.survey.landmark[0], 7.7))
        self.fruit_rows = self.family == 'orchard' and self.form == 'rows' and self.landmark.startswith('tree_')
        self.fixture, self.ground, self.paving, self.bearing = DISTRICTS[self.family]
        self.marks = {'meeting': (0, 0), 'approach': towards(self.survey.landmark, 2.1),
                      'workside': towards(self.survey.station, 2.15)}

    def lanes(self):
        s = self.survey
        yield from ((a, b, s.width) for a, b in zip(s.spine, s.spine[1:]))
        if self.form == 'fork':
            yield (0, 0), (0, 9), s.width
        for p, setback in ((s.landmark, 3.2 if self.moored else 2.35), (s.station, 1.85)):
            yield (0, 0), towards(p, hypot(*p) - setback), 1.65

    def lens(self, angle):
        if angle == 'high' and (self.fruit_rows or self.layout == 'mapped_rail_lost_luggage'):
            return Lens(angle, self.bearing, distance=28, center_y=435)
        return Lens(angle, self.bearing)

    def spots(self):
        spots = {}
        for angle in VIEWS:
            lens = self.lens(angle)
            for name, (x, z) in self.marks.items():
                value = (*lens.point(x, z), 1.72 * lens.scale(x, z))
                spots[f'{angle}_{name}'] = value
                if angle == 'eye':
                    spots[name] = value
        return spots
