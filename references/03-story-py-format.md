# 03: The `story.py` format (complete reference)

`story.py` is plain Python data. The engine reads these names:

```python
TITLE = "krasue"          # ASCII, used for the output file name
TARGET = 180              # wanted length in seconds. Pauses are scaled automatically to hit it exactly
FPS = 60                  # keep 60
NARRATOR = "N"            # speaker id of the narrator (no quotes in subtitles)
VOICES = {...}            # speaker id -> voice settings
LINES = [...]             # all spoken lines, in order
SHOTS = [...]             # all shots, in order
MUSIC = [...]             # music cues over several shots
MIX = {}                  # optional overall SFX/ambience/music balance (see section 5)
ENCODER = "auto"          # optional: auto (GPU if one works, else CPU) | cpu | amf | nvenc | qsv
```

## 1. VOICES

```python
VOICES = {
  "N": dict(voice="th-TH-NiwatNeural", rate="-12%", pitch="-4Hz", style="narrator"),
  "W": dict(voice="th-TH-NiwatNeural", rate="-30%", pitch="-6Hz", style="whisper", sub_col=(200, 255, 210)),
  "Y": dict(voice="th-TH-PremwadeeNeural", rate="-15%", style="normal", fallback_style="old_woman", sub_col=(255, 226, 150)),
}
```
| key | meaning |
|---|---|
| `provider` / `local_voice` | Default `pythaitts`: `newvoice_male`, `newvoice_female`, or bundled `paradee`. Explicit `edge` bypasses local synthesis. `elevenlabs` uses `voice_id` (and optional `model`, `settings`) with the key from `$env:ELEVENLABS_API_KEY`; see `06-sound-and-voice.md`. |
| `voice` | Edge voice for online fallback, e.g. `th-TH-NiwatNeural` or `th-TH-PremwadeeNeural`. If no local voice is specified, female Thai Edge presets select MakHam female; otherwise MakHam male. |
| `rate` / `pitch` | edge-tts strings, e.g. `"-12%"`, `"-4Hz"` |
| `style` | post-processing: `narrator, normal, whisper, ghost, memory, phone, old_woman, woman, child, old_man, monster` |
| `fallback_style` | style used when the voice is unavailable and the engine falls back to Niwat (e.g. `woman`, `old_woman`, `child`) |
| `sub_col` | subtitle colour (r,g,b) for this speaker |
| `gain`, `pan` | mix level (1.0) and stereo position (-1..1) |
| `subs=False` | no subtitles for this speaker |

## 2. LINES

```python
LINES = [
  # (id,   shot,  speaker, "text with spaces between phrases",          pause_after_seconds)
  ("K01", "S01", "N", "ถ้าคืนไหนคุณเห็นแสงสีเขียว ลอยต่ำๆ อยู่กลางทุ่ง", 0.4),
  ("Y01", "S12", "Y", "อย่าไปแตะมันนะลูก", 0.8),
]
```
Lines play in list order, inside their shot. A shot's length = `lead` + its lines (+ pauses) + `tail`,
or `dur` if larger. Silent shots (no lines) MUST have `dur=`.

## 3. Time references (used everywhere a time is needed)

All times inside a shot are **seconds from the start of that shot**. You can write:

| write | means |
|---|---|
| `0`, `2.5` | seconds from the shot start |
| `"start"`, `"end"` | start / end of the shot |
| `"end-1.5"` | 1.5 s before the shot ends |
| `"50%"` | half-way through the shot |
| `"K05"` | the moment line K05 starts speaking |
| `"K05.end"` | the moment line K05 finishes |
| `"K05+0.8"`, `"K05.end-0.3"` | offsets |
| `"S03"`, `"S03.end"` | start/end of another shot (mainly for MUSIC) |

**Keyframes**: any value can be a constant OR a list `[(time, value), ...]`. Numbers and tuples are eased
smoothly; strings (acts, looks) switch at the key time.
```python
x=[(0, 600), ("K04", 900), ("end", 1100)]          # moves, eases between keys
act=[(0, "walk_normal"), ("K04-0.5", "look_around")]  # switches act at that moment
```

## 4. SHOTS (one dict per shot)

```python
dict(id="S05", loc="under_house_horror", lead=1.2, tail=0.3, dur=None,
     fade_in=0, fade_out=0, vignette=0.7, grade=None, loc_overlay=True, bg=(0,0,0),
     cam=[(0, (1150, 380, 1.08)), ("K21", (1050, 330, 1.25)), ("end", {"face": 0, "zoom": 2.4})],
     shake=[("K19", 0.6, 14)],
     actors=[...], things=[...], fx=[...], sfx=[...], amb="auto", amb_gain=0.3,
     title=None, draw=None)
```
| key | meaning |
|---|---|
| `id` | unique shot id (`S01`...) |
| `loc` | location id from the catalog (`<layout>_<mood>`), optionally with `@N` dressing (`soi_alley_night@3`) and/or `#angle` universal camera angle (`village_night#reverse`, `soi_alley_night#low`, `temple_hall_inside_night#top_down`), or `None` for plain `bg` |
| `angle` | universal multi-angle view for ANY of the 500 layouts: `eye` (default), `reverse` (180° reverse shot), `low`, `high`, `top_down` (Bird's-Eye overhead), `3q_l`, `3q_r`, `ots_l`, `ots_r` (renders ACTUAL foreground character in `view="back"` with soft DoF blur!), `dutch_l`, `dutch_r` |
| `ots_who` | optional character id, spec dict, or actor index (e.g. `ots_who="man_office"` or `ots_who=1`) rendered in real `view="back"` close-up foreground when `angle="ots_l"` / `"ots_r"`; if omitted with ≥2 actors, `actors[1]` is promoted automatically so there is never a weird generic black silhouette |
| `cam_preset` | shorthand for one of 24 built-in cinematic camera presets (or pass string/dict directly to `cam=`; see §6) |
| `cam_ease` | default easing for `cam` keyframes (`ease_io`, `linear`, `ease_out`/`snap`, `ease_in`, `overshoot`, `step`, `vertigo`); individual keyframes also accept 3-tuples `(time, val, "snap")` |
| `handheld` | natural organic camera-operator drift (`0.0..1.0` or `dict(amp=10, speed=1.0, roll=0.009, breath=True)`) |
| `dof` | true Depth-of-Field / Rack Focus blur: `"bg"`, `"fg"`, `dict(bg=6, fg=0)`, or keyframed `[(0, {"bg": 0, "fg": 7}), ("K05", {"bg": 7, "fg": 0})]` |
| `lens` | optional cinema lens polish: `"anamorphic_flare"`, `"chromatic"`, or `dict(anamorphic_flare=True, chromatic=True, flare_col=(96,178,255))` |
| `lead` / `tail` | silence before the first line / after the last line (scaled to hit TARGET) |
| `dur` | minimum shot length (required for silent shots) |
| `fade_in` / `fade_out` | seconds of fade from/to black |
| `cam` | camera: `(cx, cy, zoom)` world point at the screen centre. Default `(960,400,1.0)` = whole picture. See §6 |
| `shake` | list of `(time, duration, strength_px)` |
| `grade` | override colour grade: `sepia`, `cold`, `warm`, `bw`, `night` (default comes from the location mood) |
| `loc_overlay` | False = switch off the location's moving fog/dust (good for close-ups) |
| `amb` | ambience sound id, `"auto"` (location default), or `"none"` |
| `title` | optional lettering over the scene `dict(text="วันนั้น", at=0.4, size=140, y=175)`. Glow and flicker default off. |
| `draw` | advanced: `def f(ctx, t, shot)` custom drawing in world space (after actors; `draw_front=True` for front) |

### 4a. actors (people, from characters.py)

```python
dict(who="teen_boy_spiky",           # character id (or a spec dict, see 05-new-assets.md)
     spot=None,                      # optional named spot from loc.spots (auto-sets x, y, h, legs, view to match scene proportions!)
     x=960, y=730,                   # feet position in WORLD coords (keyframes allowed)
     h=None,                         # height px; default = automatic perspective size from y and age
     scale=1.0,                      # multiply the automatic size
     act="neutral",                  # acting preset id (acting.py) OR raw pose name (characters.POSES); keyframes allowed
     legs=None,                      # force the legs: "sit" (chair/bench) "floor" (cross-legged) "kneel" "squat" "stand"
                                     #   -> lets ANY act be done seated, e.g. act="eat", legs="sit"
     talk=["K05"],                   # mouth moves while these lines play
     speaker="Y",                    # OR: mouth moves for every line of this speaker in this shot
     look="camera",                  # "left" "right" "up" "down" "camera", a world x to look at, or (gx, gy)
     facing="auto",                  # "auto" (faces walking direction), "left", "right"
     view="front",                   # "front" or "back" (back of head)
     face={"tear": [("K17", 0), ("K17.end", .9)], "sweat": 1},   # override Look fields (keyframes ok)
     held=[("r", "oil_lamp", 0.9, 0.0)],   # (hand, prop id, size in head units, angle)
     enter="K03", exit="end-1",      # only visible between these times
     shadow=True, front=False, z=None, auto_walk=True)
```
- Moving `x`/`y` automatically gives a walk cycle with feet that do not slide (distance-based).
- Depth: everything is drawn in order of `y` (further up the screen = further away = drawn first). Use
  `z=` to override (smaller z = drawn earlier/behind); `z=` supports keyframes.
- `front=True` draws it after the location's foreground layer.
- `spot=` is validated against `loc.spots` (including angle-prefixed marks on mapped sets). It fills
  x/y/h from the spot, but explicit `x=`/`y=`/`h=` override it. Omit `h=` unless the spot data is
  wrong — auto-perspective is safer than a guessed pixel value.
- At equal depth (`z`), things draw **before** actors, so a prop on the same ground line ends up behind
  the character. To place it in front, give the prop a bigger `y`/`z`, or `front=True` for a deliberate
  foreground layer.
- **Sitting on furniture**: with `legs="sit"` the seat surface (where the bottom rests) is at world y
  `characters.seat_y(who, y, h)`. Recipe: a bench prop drawn at ground `Y` with size `H` has its seat at `Y - 0.44*H`;
  put the actor's feet a little BEHIND that line so the hips land on the seat (kitchen example: bench at
  y=700 h=120 -> seat 647; kid `y=684, legs="sit"`). Render one frame and check that the bottom touches the seat.
- **Lying** (`act="lie_awake"`, `"sleep"`, pose `lie_down`): `x` = centre of the body, head on the left
  (`facing="left"` puts the head on the right), `y` = the floor/mattress surface the body rests on.

### 4b. things (creatures, props, scenery: any id from those catalogs)

```python
dict(id="krasue", x=[("K18", 1750), ("K19.end+1", 1000)], y=560, h=430,
     kw={"cover": [(0, 1.0), ("K21+2.2", 0.15)], "grin": 0.0},   # asset options (keyframes ok)
     alpha=[("K39", 0.0), ("K39+2", 1.0)],                        # fade in/out
     flip=False, enter=None, exit=None, shadow=False, front=False, z=None,
     allow_overlap=False)

# preferred: use the set's named ground mark and let the engine size it
dict(id="motorbike", spot="parking")          # h auto ≈ 0.45 × adult at that ground line
dict(id="noodle_cart", spot="cart", flip=True)
dict(id="spirit_house", x=1250, y=660)        # h auto from NOMINAL (0.52 adult units)
```
`y` is the bottom of the asset (ground contact); floating things are drawn above it.
- `spot=` works exactly like actor spots, including `#angle`-prefixed mapped marks. Explicit x/y win.
- Omit `h=`: the engine applies the real-world ratio from `stickman/staging.py` (`NOMINAL`) ×
  `loc.height_at(y)` (or the spot's adult height on mapped sets). A motorbike ≈0.45, car ≈0.55,
  tuk-tuk ≈0.72, noodle cart ≈0.58, spirit house ≈0.52, door ≈1.24 adult heights. Unknown props fall
  back to 0.55 (waist-high), never the old flat 200 px.
- Wall/ceiling pieces (`wall_clock`, `curtain`, `window_*`, `bulb_hanging`, `chain_hanging`,
  `ceiling_fan`, …) are **mounted**: anchor them at the wall/ceiling point with an explicit y and h;
  they are not floor-scaled. A mounted piece anchored on the floor line is a staging warning.
- `z=` defaults to the evaluated `y`. Give a thing a larger `y`/`z` to put it in front; a smaller one to
  put it behind. At equal depth things draw behind actors.
- `allow_overlap=True` suppresses overlap warnings **only** for deliberate compositions (e.g. a body
  bag over a table). Do not use it to hide a fixable collision.

### 4c. fx (effects.py; screen space)

```python
fx=[("fog_low",),                                    # always on
    ("flash_white", "K19"),                          # one-shot from K19 (uses its default duration)
    ("rain_heavy", 0, "K10"),                        # on from 0 until K10
    ("heartbeat_vignette", 0, None, {"bpm": 110}),   # options dict always LAST
    ("location_label", 1.0, {"text": "หนองบัวแดง", "d": 4}),
    ("speech_bubble", "K04", "K04.end", {"x": 820, "y": 260, "text": "หา?"})]
```
Options: `a` (strength 0..1), `d` (duration of one-shots), `x`,`y` (screen position for positional ones), `text`.
Location and time labels are film-style captions (no box): a large Prompt-font line that wipes in, a thin
accent rule and an optional small `sub` line, over a soft dark falloff that keeps them readable.
`{"text": "หนองบัวแดง", "sub": "บ้านเกิดของแม่ · พ.ศ. 2539", "pos": "top_left", "d": 4}`.
`pos`: `top_left` (location default), `top_right` (time default), `bottom_left`, `bottom_right`, `center`;
`x`,`y` override it. `accent=(r,g,b)` changes the rule colour. Put them in empty sky/wall, never over faces
or the key action, and keep `d` ≥ 3.5 s so the reveal finishes. No letter-spacing tags on Thai.
Transitions like `fade_black`, `iris_close`, `wipe_left` stay closed after they finish (use at the end of a shot).
Framings (`frame_doorway`, `frame_window`, `frame_foliage`, `frame_keyhole`, `frame_binoculars`, `frame_car_window`,
`frame_fence_slats`, `frame_curtain_peek`, `frame_over_shoulder`, `frame_mirror`, `frame_phone_screen`, `frame_grass_hide`)
are foreground silhouettes over the whole shot: `("frame_over_shoulder", {"side": 1})`. Keep the subject inside the opening.
`whip_pan` is a 0.45 s transition (`("whip_pan", "end-0.45")`).

### 4d. sfx (sounds.py)

Set GENRE and shot tone as in [scene direction](09-scene-direction.md). The example below is for horror only.

```python
sfx=[("sting_boom", "K19", 0.8),                         # (sound id, time, gain)
     ("heartbeat", 1, 0.6, {"dur": 8, "bpm": 72, "bpm_end": 96}),   # 4th = options for the sound
     ("dog_howl", "K07+2.6", 0.3, {"f0": 470})]
```

## 5. MUSIC (across shots)

```python
MUSIC = [("drone_low", "S01", "S06.end", 0.45),          # (sound id, from, to, gain[, options])
         ("music_memory_pluck", "S08", "S12.end", 0.4),
         ("drone_rise", "S13", "S13.end", 0.5)]
```
Music, ambience and sfx are automatically lowered (ducked) under voices. Their loudest moments
are also capped relative to the average speech level. To change the whole film's balance, add:

```python
MIX = dict(sfx=.45, ambience=.65, music=.65, sfx_ceiling_db=-6)
```

Defaults: `sfx=.55`, `ambience=.75`, `music=.75`, `sfx_duck=.55`, `bed_duck=.40`,
`sfx_ceiling_db=-4`, `bed_ceiling_db=-14`. Lower values are quieter. Use `None` for a ceiling only
when a deliberate effect must be louder than the voice.

## 6. Camera, Multi-Angle & Cinematic Rig (`camera_cinema.py`)

`cam` value = `(cx, cy, zoom)` or `(cx, cy, zoom, rotation_rad)`: the WORLD point shown at the screen
centre. The picture shows `1920/zoom x 800/zoom` world pixels.
- Wide shot: `(960, 400, 1.0)`. Locations extend from x=-300 to 2700, so you can pan.
- Slow push-in (most shots): `[(0, (960,400,1.0)), ("end", (1000,410,1.12))]`.
- **Per-keyframe easing (3-tuples)**: `[(0, (960,400,1.0)), ("K04", {"face": 0, "zoom": 2.7}, "snap")]`.
  Curves: `ease_io` (smooth default), `linear` (constant tracking), `ease_out`/`snap`/`crash` (fast crash-zoom slam), `ease_in` (accelerating dread), `overshoot` (comic/punchy bounce), `step` (hard jump-cut), `vertigo` (steep dolly-zoom).
- **Focus helpers** (follow the target with 8-frame smoothing):
  - `{"face": 0, "zoom": 2.6}`: face of actor #0
  - `{"actor": 1, "zoom": 1.6}`: body centre of actor #1
  - `{"thing": 0, "at": .72, "zoom": 2.4, "dy": 40}`: thing #0, at 72% of its height
  - extra keys: `dx`, `dy`, `rot`
- **24 Built-in Cinematic Camera Presets** (`cam="dolly_zoom_vertigo"` or `cam={"preset": "crash_zoom_face", "target": 0, "at": 0.3}`):
  - Coverage: `establishing_wide`, `medium_two_shot`, `closeup_face`, `extreme_closeup_eyes`
  - Moves: `slow_push_in`, `slow_pull_out`, `pan_left_to_right`, `pan_right_to_left`, `tracking_follow`, `orbit_drift`
  - Horror / Dramatic: `crash_zoom_face`, `crash_zoom_thing`, `dolly_zoom_vertigo` (true Hitchcock background-vs-subject dolly-zoom!), `dutch_creep_left`, `dutch_creep_right`, `low_angle_loom`, `high_angle_dread`, `reveal_tilt_up`, `reveal_tilt_down`, `whip_pan_right`, `whip_pan_left`, `jumpscare_snap`, `ots_left_talk`, `ots_right_talk`
- **Painted views and actor marks:** Each layout has four painted views; check its `angle_kit` rather than assuming every universal framing is a painted perspective. For `mapped_*`, the kit is `eye`, `reverse`, `side_track`, `high`. Keep `spot="approach"` or `spot="workside"` on the actor across cuts: these names resolve relative to the shot angle, so do not copy eye-view coordinates into the reverse shot.
- **Staging is validated, not guessed:** `make.py check` / `make.py staging` report actor collisions, props covering faces/torsos, wide vehicles behind bodies, baked set hazards, out-of-scale explicit `h=`, floor-anchored wall pieces and clutter clusters. `tools/staging_review.py --project <folder>` renders annotated frames (actor body green, head cyan, things magenta, baked hazards orange) at three times per shot. Look at them before approving a shot.
- **Universal Multi-Angle (`angle=` or `loc#angle`) — works on ALL 500 layouts**:
  - `eye` (normal), `reverse` (180° opposite wall/shot-reverse-shot), `low` (looming worm's-eye), `high` (vulnerable high-angle), `top_down` (true Bird's-Eye overhead floor view), `3q_l`/`3q_r` (3/4 angled depth + wall frame), `ots_l`/`ots_r` (over-the-shoulder silhouette), `dutch_l`/`dutch_r` (Dutch tilt).
- **Handheld Drift (`handheld=0.6`)**, **Depth-of-Field / Rack Focus (`dof="bg"` or keyframed `dof=[(0, {"bg":0,"fg":7}), ("K05", {"bg":7,"fg":0})]`)**, and **Lens FX (`lens="anamorphic_flare"` or `dict(chromatic=True)`)** combine freely on any shot.
- Zoom guide: 1.0 wide · 1.3-1.6 medium · 2.0-2.6 close-up · 3+ extreme close-up.
