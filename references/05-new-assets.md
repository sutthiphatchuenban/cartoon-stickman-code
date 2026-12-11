# 05: Making NEW assets in the same style

The catalog is a starting point, not a limit. Search by meaning as well as by ID and look at the
closest image. If the scene requires a paper conservator lifting a wet folio, an office clerk in a
different colour is not a match. Give the conservator a stable `face_id`, a washable apron and the
right tool; if the lifting screen does not exist, draw and register it. Reuse the room or other
pieces that already fit. Don't add a whole bank of variants to fill a single story need.
See the [four-second working example](../examples/folio_rescue/story.py): the actor and tray are
project originals, while the bookbindery and idle performance come from the catalog.

Define project-only assets above `SHOTS` in `story.py`, outside `if __name__ == "__main__"`, so
validation and rendering workers load the same definitions. Keep original IDs project-prefixed
and check that they are unused before registering. Use the same `who` spec or ID in every shot.
For original acting, pair a pose in `characters.POSES` with a Look/acting preset as in `acting.py`;
for sound, register a tonal stereo cue as in `sounds.py` and listen to it under the narration.
Do not silently edit the installed library while making a film.

Use the [illustrated sampler](../catalog/illustrated_selection.jpg) to match the finish.
Keep detail anchored to the moving shape: scales follow the body, folds follow the hem,
and highlights follow the lit edge. Seed procedural marks once per asset, not per frame.
For intermittent effects, choose a thumbnail time during the action without changing
its timing in the film. Check transparent materials against an actual set.

## 1. New character: just write a spec dict (no code)

```python
MONK_NOVICE_SAD = dict(face_id="temple_novice_pong", skin="white", age="child", hair="shaved", top="robe", top_col="saffron", bottom="none", shoes="bare")
actors=[dict(who=MONK_NOVICE_SAD, x=900, y=720, act="sad")]
```
Spec keys (all optional):
| key | values |
|---|---|
| `age` | `baby child teen adult elder` |
| `face_id` | Stable string identifying the eyes, brows, nose, cheeks and lips inside the same round head. Catalog presets use their character ID. For an original cast member, set this once (e.g. `"novice_pong"`) and keep it when changing costumes or acting presets. [Compare faces without hair or costume](../catalog/face_study.jpg). |
| `build` | `thin normal chubby big` |
| `skin` | `white` by default for stickmen, including all catalog characters. Scene lighting still tints the white surface. Custom specs can explicitly use `porcelain pale light wheat tan brown dark ghost gold grey` or (r,g,b). |
| `hair` | `spiky short messy crew side long long_fringe wavy bob ponytail pigtails bun grey_bun braid curly afro mohawk shaved topknot bald twin_buns side_ponytail half_up pixie undercut` |
| `hair_col` | `black dark brown grey white blonde red blue` or (r,g,b); `hair_len` 1.2..2.6 for long hair; `cover` 0..1 hair over face |
| `hat` | `cap straw conical beanie helmet police nurse headband mongkol headlamp flower cloth bandana crown hood bucket beret chef grad_cap fedora hardhat_white` (+ `hat_col`) |
| `top` | `shirt tee tank jacket suit coat cardigan hoodie blouse sabai farmer singlet uniform police dress robe bare` (+ `top_col`, `inner_col`, `tie_col`, `sash_col`) |
| `bottom` | `pants shorts skirt sarong longskirt none` (+ `bottom_col`, `pattern_col`) |
| `shoes` | `black white sandal bare` or colour name |
| extras | `glasses="round"/"square"`, `beard`, `mustache`, `stubble`, `mole`, `earrings`, `necklace`, `beads`, `scarf="red"`, `apron="mustard"`, `pakoma="red"`, `belt`, `tie`, `strap`, `backpack`, `badge`, `blush`, `redface`, `lips=(r,g,b)`, `tattoo_face`, `headless=True` |
Colour names: see `COL` in `characters.py` (olive slate brick mustard teal plum cream grey navy maroon khaki
indigo white black saffron pink green brown sky red orange purple beige denim mint yellow police army lilac rose).

## 2. New prop / scenery / creature: write a small function in story.py or a module

Rules of the style (follow ALL):
1. **Unit space**: draw around `(0,0)` = bottom-centre; top of the asset at `y=-1`; width ≈ aspect.
   Use `asset_frame(ctx, x, y, h, flip)` ... `ctx.restore()`.
2. **Use `Pen`** (`P = Pen(ctx, k, ol=.014)`): it applies the light tint `k` and the dark outline `INK`.
   `P.rect / P.ell / P.circ / P.poly / P.curve (smooth closed shape) / P.line / P.taper / P.flame / P.glow`.
   Add `shade=.5` for soft volume. Outline width `ol` ≈ 0.012-0.016 of the height.
3. **Flat colours, muted palette** (`WOOD (130,88,56)`, `METAL (150,154,160)`, greens `(60,110,60)`), plus 1-2 small details.
   No photo textures, no gradients except soft shading.
4. **Animate with `t`**: sway `math.sin(t*1.2)*0.02`, flicker, bob. Keep it subtle.
5. **Light sources**: `glow(ctx, x, y, r, (255,190,100), .4)` + `P.flame(...)`.
6. Accept `**_` so unknown options do not crash.

For built scenery, use [the architectural painters](../stickman/built_scenery.py)
and [their plate](../catalog/scenery_2.png) as the reference. Build the front, side
and top in the same projection; place roof courses, braces and steps on those planes.
Leave openings transparent where the background should show through.

For props and natural scenery, compare the [six current material studies](../catalog/props_scenery_comparison.jpg).
Draw the material on the form itself: woven strips narrow with a basket, bands
curve around a jar, and veins and tears move with the banana leaf. Use `ObjectPen`
for these assets and keep the original ground or hand anchor when adapting them.

For full locations, start with the [location scout](../catalog/location_scout.jpg).
Place landmarks at the named interaction spots. Draw distant ridges behind the set,
floor-level detail before furniture, and only edge framing or intentional occluders
in front of actors. [Set painting helpers](../stickman/set_paint.py) work in world
pixels on cached layers; their seed should not vary between frames.

Template (a ghost lantern; put it in story.py and register it):
```python
import math
from stickman.core import Pen, asset_frame, glow, INK
from stickman import props as PR

def ghost_lantern(c, x, y, h, t=0.0, k=(1, 1, 1), flip=False, lit_=True, **_):
    asset_frame(c, x, y, h, flip)
    P = Pen(c, k, ol=.014)
    sw = math.sin(t * 1.1) * .03
    c.save(); c.rotate(sw)
    P.line([(0, -1.0), (0, -.85)], INK, .012)
    if lit_:
        glow(c, 0, -.5, .9, (120, 255, 160), .45)
    P.ell(0, -.5, .3, .36, (200, 240, 210), shade=.5)
    P.rect(-.14, -.88, .28, .06, (90, 60, 40)); P.rect(-.14, -.16, .28, .06, (90, 60, 40))
    c.restore(); c.restore()

PR.REG.add("marsh_story_ghost_lantern", "โคมผี", ["light", "horror"], ghost_lantern, aspect=.7)
# declare real-world placement for staging (ratio of an adult height)
from stickman import staging as STG
STG.CEILING.add("marsh_story_ghost_lantern")     # or STG.NOMINAL[id]=.38 for floor pieces; STG.WALL.add(id)
# then use: things=[dict(id="marsh_story_ghost_lantern", x=900, y=280, h=120)]
```
A floor-standing original must declare `STG.NOMINAL[id] = height / adult_height` (e.g. a 1.2 m cart
next to a 1.7 m adult ⇒ ≈0.7). Wall or ceiling pieces go in `STG.WALL` / `STG.CEILING` and are
authored at their mount point (explicit y/h). Without a declaration the fallback is a waist-high
floor prop (0.55), which will mis-scale a vehicle or a hanging lamp. The solid-width envelope is
measured automatically from the drawing, so wheels/handles count.
Same for creatures (`creatures.REG.add`) and scenery (`scenery.REG.add`).
A new effect: `effects.REG.add(id, th, tags, fn, aspect=W/H)` with `fn(ctx, x, y, h, t=0, ..., **_)` drawing in
screen space 1920×800.

**Before drawing a location**, open an actual site photograph or plan. Record its title, source URL and one visible relationship (for example, which side of the pier is walkable). Use that relationship to place landmarks and actor marks; do not trace the image or invent measurements. See [location design](08-location-design.md).

A new location: copy a `@layout(...)` block from `locations.py` into your story (import `locations as LOC`,
decorate your function with `LOC.layout("myplace", "ชื่อ", ["exterior"], floor=660, spots={...}, angles={...}, angle_kit=(...))`).
It automatically gets all 10 moods (`myplace_day`, `myplace_night`, `myplace_firstlight`, ...).
**Mandatory 4 angles per map:** every new or edited location MUST support **4 real painted angles** (`eye` + 3
perspectives matched to its space — e.g. `("eye", "reverse", "doorway", "high")` for rooms,
`("eye", "reverse", "side_track", "top_down")` for streets/corridors, `("eye", "low", "high", "reverse")` for
rooftops/stairs/cliffs, `("eye", "reverse", "3q_l", "low")` for open exteriors, `("eye", "dash_rev", "side_track", "low")`
for vehicles). The `mapped_*` pack specifically uses `eye`, `reverse`, `side_track`, `high`, all projected from one plan; this exact kit is not required of other maps. Pass custom angle layer painters via `angles=dict(reverse=..., doorway=..., high=...)` (or let
[location_angles.py](../stickman/location_angles.py) generate theme-matched perspectives automatically), then
verify all 4 views visually and with `python -m tools.check_angles`.
Inside the layer painters, read `M.get("seed", 0)` to pick dressing (signs, laundry, plants, lit windows) so
`myplace_night@2` gives a fresh arrangement without moving the architecture or the spots; test mood names with
`M.get("mood") == "horror"`, not `M is MOODS[...]`. **Do not bake vehicles/carts into the mid layer near actor
spots** — a real bike is wide enough to project across several silhouettes. Register them as `things`, or keep
them in the outer/margin framing only. Every location must pass
`& $PY tools\check_staging.py --layout myplace --mood night --angles all` before use. For deep one-point sets, copy the `Persp` camera from
[thai_life_sets.py](../stickman/thai_life_sets.py): it projects walls, floors and props so a 330 px adult still
stands on y=720.

## 3. Check a new asset BEFORE using it in the film

```powershell
& $PY -c "import sys,cairo; sys.path.insert(0,r'$SK'); from stickman.core import *; import story; from stickman import props as PR
s=cairo.ImageSurface(cairo.FORMAT_RGB24,800,500); c=cairo.Context(s); src(c,(90,90,96)); c.paint()
PR.REG.draw(c,'marsh_story_ghost_lantern',400,460,400,t=1.0); s.write_to_png('asset_test.png')"
```
`view` the PNG. Checklist: outline present · colours match neighbours · sits on the ground (y) ·
scale right next to a person (330 px) · looks OK at night tint `k=(.58,.68,.9)` · no crash with `flip=True`.
Then run `make.py check`, `make.py staging` and inspect annotated frames of the intended action.
Declared `STG.NOMINAL` / `WALL` / `CEILING`? Solid width realistic beside an adult silhouette?
Clear of the actor spot by ≥40 px? If it is a vehicle, does it sit in a lane/margin rather than on a mark? Compare with an older asset in
the same lighting: stickmen have a round white head and exposed white skin; distinguish them by
eyes, eyebrows, hair, silhouette, garment construction and actual tools. Pick a main cloth, a
different-value underlayer and a small accent; don't tint every surface the same colour. A handle
must meet the palm and an apron or coat must still make sense from behind.
# Matching the illustrated catalog

Keep the stickman rig and ground anchors, but describe the material with shape:
break a coat into a lit shoulder and tucked flank; taper leaf pairs toward the
light; put reflected lines on glass and a darker edge beneath brass rims. Use
the same upper-left light as `Pen`, tint highlights with the scene lighting, and
anchor surface details to the asset so they do not flicker when it moves. Draw
these details in the asset module, not on its catalog thumbnail.

For plants, check the silhouette before adding leaf detail. Follow each branch
from trunk to crown and each blade back to its own petiole; avoid straight beams
under a hollow canopy or blades radiating from one point. Compare at the same
scale in [the tamarind and banana study](../catalog/tamarind_banana_study.jpg).

Inspect joins and material edges at catalog size: a blossom should meet its
stem, ropes should meet a load-bearing branch, and broken masonry should not
leave mortar lines in empty space. Keep sky previews free of ground shadows.
See [sixteen current scenery studies](../catalog/scenery_audit_comparison.jpg).

For paired props, measure the solid extents rather than using a preview aspect
ratio as collision geometry. Place floor companions clear of doors, stair treads
and wheels; specify a real bearing surface for items on desks, benches and
cargo decks. Check the mirrored arrangement and inspect lit/open states
separately. Prop catalog framing fits the solid painter, not its glow.

For moving effects, inspect a short sequence over the intended background, not
only the catalog tile. Keep particle identity between frames, check the onset
and decay of bursts, and test zero opacity against an untouched background.
See the [eight-effect motion study](../catalog/effects_motion_study.mp4).
