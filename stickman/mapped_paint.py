"""Project paths, architecture, footings and catalog cutouts through one lens per cut."""
from math import cos, sin, tau, hypot
import cairo

from .core import src, lit, shade, mix, fill_ellipse
from . import place_art
from .mapped_plans import Plan, VIEWS
from .mapped_sites import sites
from .mapped_fixtures import fixture, NEIGHBOURS

MATERIAL = dict(earth=(152, 123, 85), grass=(107, 143, 98), gravel=(149, 147, 136),
                brick=(185, 137, 110), sand=(211, 190, 143), plank=(173, 139, 96),
                concrete=(164, 171, 167), stone=(180, 176, 154), metal=(126, 156, 171))
WOOD, STEEL, WATER = (127, 87, 58), (86, 105, 114), (85, 158, 169)
FLOOR_ITEMS = set('oxcart scarecrow kitchen_stove_gas bicycle pickup_truck boat_wood hospital_bed iv_stand school_desk blackboard well cabinet mat_mattress fire_pit tuk_tuk water_jar rice_sack woodpile fern weather_noticeboard pr_atm_machine pr_ticket_kiosk pr_electric_scooter pr_photo_booth pr_wooden_spinning pr_washing_mach pr_blacksmith_anvil pr_claw_machine pr_oak_barrel pr_wooden_crate pr_bot_charging_dock pr_cryo_pod_blue pr_bio_chamber pr_drum_kit pr_taiko_drum pr_treadmill pr_ship_anchor'.split())


def rect(x, z, w, d):
    return [(x-w/2, z-d/2), (x+w/2, z-d/2), (x+w/2, z+d/2), (x-w/2, z+d/2)]


_EXTENTS = {}


def span(reg, asset):
    # Catalog aspect is a thumbnail hint, not a collision envelope. Measure ink
    # once per item so a wide facade cannot spill across the performing lane.
    if asset not in _EXTENTS:
        surface = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA,None)
        reg.draw(cairo.Context(surface),asset,0,0,100)
        x,_,w,_ = surface.ink_extents()
        _EXTENTS[asset] = max(1,2*max(abs(x),abs(x+w)))/100
    return _EXTENTS[asset]


class Painter:
    def __init__(self, c, plan, lens, mood, library):
        self.c, self.p, self.v, self.m, self.lib = c, plan, lens, mood, library

    def face(self, vertices, color, edge=False):
        c = self.c
        for i, point in enumerate(vertices):
            (c.line_to if i else c.move_to)(*self.v.point(*point))
        c.close_path(); src(c, lit(color, self.m['k']))
        if edge:
            c.fill_preserve(); src(c, lit(shade(color, .53), self.m['k'])); c.set_line_width(2); c.stroke()
        else:
            c.fill()

    def slab(self, x, z, w, d, bottom, top, color):
        rim = rect(x, z, w, d)
        sides = list(zip(rim, rim[1:] + rim[:1]))
        sides.sort(key=lambda ab: sum(self.v.depth(*pt) for pt in ab), reverse=True)
        for a, b in sides:
            self.face([(*a,bottom), (*b,bottom), (*b,top), (*a,top)],
                      shade(color, .68 if a[0] == b[0] else .83), True)
        self.face([(*a,top) for a in rim], color, True)

    def strip(self, a, b, width, color):
        dx, dz = b[0]-a[0], b[1]-a[1]
        k = width / (2*hypot(dx, dz)); u, v = -dz*k, dx*k
        self.face([(a[0]+u,a[1]+v), (b[0]+u,b[1]+v), (b[0]-u,b[1]-v), (a[0]-u,a[1]-v)], color)

    def sprite(self, asset, x, z, elevation, h, width=None):
        reg = self.lib.SC.REG if asset in self.lib.SC.REG else self.lib.PR.REG
        if width is not None:
            h = min(h,width/span(reg,asset))
        px, py = self.v.point(x, z, elevation)
        height=self.v.scale(x,z)*h
        if elevation<.2 and asset not in ('pond','stream','sc_cargo_ship','sc_yacht_white','sc_cruise_ship'):
            w=height*min(1.5,span(reg,asset))*.44
            shadow=self.m['shade_ink']
            fill_ellipse(self.c,px,py,w,max(2,w*.12),shadow,.33)
            fill_ellipse(self.c,px,py,w*.76,max(1,w*.066),shadow,.29)
        reg.draw(self.c, asset, px, py, height, k=self.m['k'])

    def floor(self):
        c, m, v, p = self.c, self.m, self.v, self.p
        base = lit(MATERIAL[p.ground], m['k']); horizon = v.horizon
        sky = cairo.LinearGradient(0, -160, 0, max(0,horizon))
        for off, col in m['sky']:
            sky.add_color_stop_rgb(off, *(n/255 for n in col))
        c.set_source(sky); c.paint()
        place_art.panorama(c,m,v,p)
        ground = cairo.LinearGradient(0, horizon, 0, 960)
        for off, col in ((0,mix(base,m['haze'],.49)), (.23,base), (1,mix(base,m['shade_ink'],.43))):
            ground.add_color_stop_rgb(off, *(n/255 for n in col))
        c.rectangle(-320,horizon,3040,960-horizon); c.set_source(ground); c.fill()
        place_art.surface(c,m,horizon,m["place_seed"],p.ground)
        if not p.moored or v.c<-.90:
            place_art.outskirts(c,m,v,p)
        if p.moored:
            # Project the actual wet half-plane z >= 6 in each lens.
            # At depth d, scale = 1800/(distance+d) = (screen_y-horizon)/alt.
            def wet(x,y):
                return 1800*v.c-v.s*(x-960)-(6+v.distance*v.c)*(y-horizon)/v.alt
            area=[(-320,horizon),(2720,horizon),(2720,960),(-320,960)]
            edge=[]
            for start,end in zip(area,area[1:]+area[:1]):
                f,g=wet(*start),wet(*end)
                if f>=0:edge.append(start)
                if (f>=0)!=(g>=0):
                    edge.append(tuple(a+(b-a)*f/(f-g) for a,b in zip(start,end)))
            if edge:
                c.save()
                c.move_to(*edge[0])
                for pt in edge[1:]:c.line_to(*pt)
                c.close_path();c.clip()
                place_art.block(c,-320,horizon,3040,960-horizon,lit(WATER,m['k']))
                from random import Random
                ripple=Random(363)
                for j in range(245):
                    xx=ripple.uniform(-320,2650)
                    yy=ripple.uniform(max(0,horizon),960)
                    place_art.block(c,xx,yy,15+j%10*7,2,m['key_light'],.39)
                c.restore()
        # A fixed perimeter: the same tree line / skyline is seen from its other side.
        east, north, west = NEIGHBOURS[p.family]
        backdrop = [(east,24,3,5.8), (north,-5,19,5.0), (west,-22,-2,5.6),
                    (p.fixture,7,-23,3.8), (p.marker,15,18,2.9), (p.fixture,-16,15,2.8),
                    (west,-18,-18,2.7), (p.marker,19,-19,3.0)]
        for asset,x,z,h in sorted(backdrop,key=lambda item:-v.depth(item[1],item[2])):
            if p.moored and (asset == 'sc_cargo_ship' or (z>6 and asset!=north)):
                continue  # Both marina vessels belong to the wet side, not the district skyline.
            if v.depth(x,z) > 5:
                if p.moored and z>6:
                    self.slab(x,z,3.4,2.4,0,.25,STEEL)
                    self.sprite(asset,x,z,.25,h)
                else:
                    self.sprite(asset,x,z,0,h)
        paving = MATERIAL[p.paving]; rim = shade(paving,.74)
        if p.form == 'bank':
            if not p.moored:
                self.face(rect(0,8.5,20,5), WATER)
            for i in range(18):
                x = -9 + i%7*2.7; z = 6.5 + (i*7%13)*.31
                self.strip((x,z),(x+.85,z+.04),.06,(169,210,199))
            for i in range(-9,10):
                self.face(rect(i,5.6,.93,.68), WOOD)
        elif p.fruit_rows:
            for x in (-7.6, -6.9, 6.9, 7.6):
                self.face(rect(x,0,.38,14),MATERIAL['earth'])
                self.face(rect(x,0,.16,13.9),WATER)
        elif p.form == 'rows':
            for x in (-7,-5,-3,3,5,7):
                self.face(rect(x,0,1,14),rim)
                for z in range(-6,7,2):
                    self.face(rect(x,z,.8,1.75),paving)
        elif p.form == 'court':
            for r,col in ((6.4,rim),(6.1,paving),(4.2,rim),(4,paving)):
                self.face([(r*cos(i*tau/16), r*.75*sin(i*tau/16)) for i in range(16)],col)
        elif p.form == 'bays':
            for x,z in (p.survey.landmark,p.survey.station):
                self.face(rect(x,z,7,4.8),rim)
                for dx in (-3.4,0,3.4): self.face(rect(x+dx,z,.09,4.7),(223,207,151))
        elif p.form == 'aisle':
            for x in (-4.1,4.1): self.face(rect(x,0,4.4,15),shade(paving,.86))
        elif p.form == 'yard':
            self.face(rect(0,0,17,12),rim)
            for x in range(-8,9,2): self.face(rect(x,0,1.95,11.8),paving)
        if p.family == 'rail':
            # Keep the continuous ballast bed outside even the north/south aisle ends.
            self.face(rect(0,-11,21,2.2),shade(MATERIAL['gravel'],.76))
            for x in range(-10,11): self.face(rect(x,-11,.32,1.7),WOOD)
            for z in (-11.55,-10.45): self.face(rect(0,z,21,.1),STEEL)
        for extra, col in ((.2,rim),(0,paving)):
            for a,b,w in p.lanes(): self.strip(a,b,w+extra,col)
        # Set the finish of the public path in ground coordinates.
        for a,b,w in p.lanes():
            dx,dz=b[0]-a[0],b[1]-a[1]
            length=hypot(dx,dz)
            if length<.01:continue
            for side in (-1,1):
                u,vv=-dz/length*w*.46*side,dx/length*w*.46*side
                self.strip((a[0]+u,a[1]+vv),(b[0]+u,b[1]+vv),.047,
                           mix(paving,(255,234,186),.42) if side>0 else shade(paving,.78))
            if p.paving in ("brick","plank","stone","metal"):
                step={"brick":.42,"plank":.33,"stone":.82,"metal":1.5}[p.paving]
                for j in range(1,int(length/step)):
                    x,z=a[0]+dx*j*step/length,a[1]+dz*j*step/length
                    u,vv=-dz/length*w*.445,dx/length*w*.445
                    self.strip((x-u,z-vv),(x+u,z+vv),.021,shade(paving,.77))
                    if p.paving=="brick":
                        for offset in ((-.5,.5) if j%2 else (0,)):
                            xx,zz=x+offset*u,z+offset*vv
                            self.strip((xx,zz),(xx+step*dx/length,zz+step*dz/length),.017,shade(paving,.78))
        # Small joints, rather than a screen-space texture, reveal the ground plane.
        for a,b,w in p.lanes():
            dx,dz=b[0]-a[0],b[1]-a[1]; length=hypot(dx,dz)
            for i in range(2,int(length)):
                x,z=a[0]+dx*i/length,a[1]+dz*i/length
                u,vv=-dz/length*w*.44,dx/length*w*.44
                self.strip((x-u,z-vv),(x+u,z+vv),.018,shade(paving,.89))

    def objects(self):
        p,s = self.p,self.p.survey
        def vessel(asset,x,z,height,width):
            px,py=self.v.point(x,z)
            place_art.marina_ship(self.c,self.m,px,py,self.v.scale(x,z)*width,asset=="sc_cargo_ship")
            # A short surface ripple touches the bottom of the hull in every projection.
            self.strip((x-.55,z),(x+.55,z),.11,(170,208,201))

        def landmark(x,z):
            asset = p.landmark
            if asset.startswith('tree_') or asset in ('grass_tall','fern','banana_plant','bush_flower','rice_plants','mushrooms'):
                self.face([(x+1.8*cos(i*tau/12),z+1.16*sin(i*tau/12)) for i in range(12)],MATERIAL['earth'])
                self.sprite(asset,x,z,0,3.55,3.8)
            elif p.moored:
                vessel(asset,x,z,3.55,3.8)
            elif asset in ('sc_yacht_white','sc_cargo_ship','sc_cruise_ship','sc_shipwreck_hull','pond','stream'):
                self.face(rect(x,z,4.1,2.9),WATER)
                self.slab(x,z-1.3,4.15,.3,0,.12,WOOD); self.sprite(asset,x,z,0,3.55,3.8)
            elif asset in ('cliff','boulder_moss','rocks_small','sand_beach','haystack','woodpile'):
                self.sprite(asset,x,z,0,3.55,3.8)
            else:
                self.slab(x,z,3.8,2.4,0,.12,MATERIAL[p.paving]); self.sprite(asset,x,z,.12,3.55,3.8)
        def station(x,z):
            px,py=self.v.point(x,z)
            size=self.v.scale(x,z)
            fill_ellipse(self.c,px,py,size*1.32,size*.17,self.m["shade_ink"],.28)
            on_floor = p.prop in FLOOR_ITEMS
            parts, level = fixture(p.station,on_floor)
            direction = 1 if z > 0 else -1
            items = [(self.v.depth(dx,direction*dz), (x+dx,z+direction*dz,w,d,b,t,col))
                     for dx,dz,w,d,b,t,col in parts]
            # Caps above the object belong on top even when spanning its anchor.
            items.append((0,None))
            for _, part in sorted(items,key=lambda entry: (entry[1] is not None and entry[1][4] >= 2, -entry[0])):
                if part is None: self.sprite(p.prop,x,z,level,1.35 if on_floor else .76,2.3 if on_floor else 1.98)
                else: self.slab(*part)
            if self.m.get('seed'):
                # Optional removable dressing stays on the side of the working pad.
                item = ('bucket','basket_bamboo','pr_wooden_crate')[self.m['seed'] % 3]
                self.sprite(item,x+1.5,z,0,.45)
        def marker(x,z): self.sprite(p.marker,x,z,0,2.8,2.8)
        objects = [(s.landmark,landmark),(s.station,station),(s.marker,marker)]
        if p.moored:
            objects.append(((7.1,8.8),lambda x,z: vessel('sc_cargo_ship',x,z,2.5,3.6)))
        if p.fruit_rows:
            def fruit_tree(x,z): self.sprite(p.landmark,x,z,0,2.8,2.3)
            objects += [((s.landmark[0],z),fruit_tree) for z in (-4.8,0)]
        def post(x,z):
            self.slab(x,z,.21,.24,0,.78,STEEL); self.slab(x,z,.26,.28,.70,.81,(218,189,122))
        if p.form == 'bank': objects += [((x,5.9),post) for x in (-8,-2,2,8)]
        if p.form == 'bays': objects += [((x,5.7),post) for x in (-8,-2,4,8)]
        return sorted(objects,key=lambda item:-self.v.depth(*item[0]))

    def paint(self, front):
        if not front: self.floor()
        for (x,z),fn in self.objects():
            if (self.v.depth(x,z) < -2.2) == front: fn(x,z)


def layers(lib, plan, angle):
    lens = plan.lens(angle)
    def build(mood):
        def draw(c, front): Painter(c,plan,lens,mood,lib).paint(front)
        # The engine draws p>1 after actors. Keep the transform locked to the ground.
        return [(1,lambda c: draw(c,False)), (1.000001,lambda c: draw(c,True))]
    return build


def install(lib):
    for row in sites():
        p = Plan(row)
        if p.layout in lib.LAYOUTS: raise ValueError(f'duplicate layout: {p.layout}')
        views = {a: layers(lib,p,a) for a in VIEWS}
        label = f'{p.thai} · {lib.SC.REG[p.landmark].th} / {(lib.PR.REG.get(p.prop) or lib.SC.REG[p.prop]).th}'
        lib.layout(p.layout,label,['mapped',p.family,p.form,p.station,p.name],floor=528,adult_h=172,
                   spots=p.spots(),angles={a:views[a] for a in VIEWS if a!='eye'},
                   angle_kit=tuple(VIEWS))(views['eye'])
