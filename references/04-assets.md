# 04: Assets: choosing, placing and staging

## 1. Find an asset

1. Open `catalog/index.md` (tables: id, Thai name, tags) and the PNG sheets (pictures with ids).
   View the sheets with the `view` tool. Example: `catalog/characters_2.png`.
2. Or search in Python:
```powershell
& $PY -c "import sys; sys.path.insert(0, r'$SK'); from stickman import characters, creatures, props, scenery, locations, effects, acting; print(props.REG.find('lamp'), creatures.REG.find('ghost','thai'))"
& $PY "$SK\stickman\sounds.py" --list
```
3. Hear the sounds: `catalog/sounds_all_preview.mp3` (same order as the table in index.md).

## 2. Ids and what they are

| kind | where it goes in story.py | id examples |
|---|---|---|
| location | `loc=` | `village_night`, `bedroom_memory`, `under_house_horror`, `temple_day`, `hospital_night`, `beach_dusk` |
| character | `actors=[dict(who=...)]` | `teen_boy_spiky`, `woman_aunt_kaew`, `elder_grandma_bun`, `man_monk`, `kid_girl_pigtails` |
| acting preset | actor `act=` | `neutral`, `talk_calm`, `walk_scared`, `terrified`, `cry`, `pray`, `possessed`, `creepy_beckon` |
| creature | `things=[dict(id=...)]` | `krasue`, `krasue_wisp`, `ghost_white_lady`, `phi_pret`, `dog_thai`, `cat_black`, `owl` |
| prop | `things` or actor `held` | `oil_lamp`, `candle`, `door_wood`, `coffin`, `amulet`, `sarong_hanging`, `tv_old` |
| scenery | `things` | `banana_plant`, `tree_banyan`, `house_stilt`, `temple_hall`, `graves_row` |
| effect | `fx=` | `fog_low`, `rain_heavy`, `flash_white`, `peek_floor_gap`, `pinwheel_amber` |
| sound | `sfx=`, `amb=`, `MUSIC` | `sting_boom`, `door_creak`, `heartbeat`, `amb_crickets_night`, `music_memory_pluck` |

Locations: 30 layouts × 10 moods. Layouts: `village, rice_field, forest_path, deep_forest, under_house,
bedroom, kitchen, living_room, temple, cemetery, river, market, city_street, classroom, school_yard, hospital,
rural_road, mountain_view, abandoned_house, beach, museum, rail, arena, orbital, reef,
bakery, theatre, weather, print, rescue`. Moods: `day`, `dusk`, `night`, `horror` (green, foggy),
`memory` (sepia), `firstlight`, `overcast`, `golden`, `bluehour`, `misty`.

### Story starters

รายการ 201–300 ในแต่ละหมวดเป็นชุดเล่าเรื่อง ไม่ใช่ภาพวาดอิสระทุก ID:
ตัวละคร 50 บทบาท × 2 รุ่น, ท่าทาง 50 เหตุการณ์ × 2 อารมณ์, นก 20 ชนิด × 5 แบบ,
พร็อพ 20 ชิ้น × 5 วิธีนำเสนอ, องค์ประกอบฉาก 10 โครงสร้าง × 10 ธีม,
สถานที่ 10 ผัง × 10 สภาพแสง, เครื่องหมายภาพ 10 แบบ × 10 ธีม และเสียงเหตุการณ์ 10 ชนิด × 10 จังหวะ

| ปมเรื่อง | ฉาก / ตัวละคร | ของสำคัญ / เสียง |
|---|---|---|
| ป้ายทะเบียนฟอสซิลสลับกัน ภัณฑารักษ์ต้องเทียบรอยเกลียว | `museum_day`, `museum_curator_senior` | `museum_ammonite_logged`, `display_latch_single` |
| ผู้โดยสารเก็บตั๋วเที่ยวสุดท้ายได้ แต่ไม่ใช่ปลายทางของตัวเอง | `rail_bluehour`, `rail_passenger_junior` | `rail_ticket_field`, `rail_clack_depart` |
| นักวิ่งนำหยุดรอคู่แข่งก่อนถึงเส้นชัย | `arena_golden`, `arena_pacer_junior` | `arena_stopwatch_field`, `track_step_approach` |
| ยานแม่ได้สัญญาณตอบจากแคปซูลที่คิดว่าว่างเปล่า | `orbital_night`, `orbital_navigator_senior` | `orbital_capsule_diagram`, `panel_ping_answer` |
| ภาพถ่ายปะการังสองปีเผยว่าแนวหินไม่ได้อยู่ที่เดิม | `reef_day`, `reef_ecologist_junior` | `reef_coral_logged`, `sonar_return_double` |
| ถาดขนมของผู้เข้าแข่งขันสองคนออกจากเตาพร้อมกัน | `bakery_firstlight`, `bakery_judge_senior` | `bakery_croissant_exhibit`, `baking_tray_double` |
| คนบอกบทต้องขึ้นเวทีแทนนักแสดงที่เสียงหาย | `theatre_dusk`, `theatre_prompter_junior` | `theatre_mask_field`, `stage_block_hesitate` |
| เด็กฝึกงานเห็นถุงลมบอกทิศตรงข้ามกับรายงาน | `weather_overcast`, `weather_observer_junior` | `weather_windsock_field`, `rain_on_tin_urgent` |
| ตัวพิมพ์กลับด้านเปลี่ยนความหมายของประกาศทั้งหมู่บ้าน | `print_day`, `print_typesetter_senior` | `print_typeblock_field`, `press_stamp_finish` |
| นักปีนเขาได้ยินกระดิ่งตอบจากอีกฝั่งของสันเขา | `rescue_misty`, `rescue_tracker_senior` | `rescue_compass_field`, `trail_chime_answer` |

## 3. World coordinates and sizes (IMPORTANT)

- The picture is **1920 × 800** world pixels at camera `(960, 400, 1.0)`. y grows DOWN.
- Each location has `floor_y` (usually 640-680) = where a mid-distance person's feet stand.
- **Put feet between `floor_y` and `floor_y + 120`** (e.g. y=690..780). Bigger y = closer = bigger.
- Actor height is automatic: adult ≈ 330 px at `floor_y + 60`; child ×0.62, teen ×0.86, elder ×0.95.
- Typical thing heights (h = px from ground to top):
  person 330 · door 420 · table 100 · lamp 90 · dog 120 (aspect 1.5) · krasue 400-450 · ghost person 320 ·
  house 300 · tree 400-600 · banana plant 220 · grave 120 · coffin 90 · title text 260-300.
- Named spots exist per location (`locations.get("village_night").spots`): e.g. `house_door`, `center`, `left`.

## 4. Depth (who covers whom)

Actors and shot things are sorted by `y` (or `z` if given). A cached location painter
instead draws in call order: a road drawn last can paint across a shrine roof.

1. Lay out the **ground footprints** first. At the shrine's ground y, keep its entire
   base outside both wheel tracks and the road shoulders. Test the named `road` spot
   is still between those shoulders. Apply the same check to dikes, paths and steps.
2. In each layer paint continuous terrain, roads, markings and other ground surfaces
   **before** freestanding objects. Paint the latter back to front by their ground
   contact, not by the top of their silhouette. Keep nearby terrain and its landmarks
   on the same parallax plane so a pan cannot slide one under the other.
3. Inspect the roof, post and base in a wide production frame and at both ends of the
   planned camera move. Intentional hiding (e.g. a person behind a pillar) is fine;
   a ground surface cutting across an upright object is not. Fix the set painter,
   not the thumbnail, and don't move the shrine to foreground just to hide the error.

- A character standing **in front of** a building/sala: give the actor a bigger `y` than the thing, or set the thing `z=0`.
- Something **behind a window/net**: put it in `things` with `front=True` to draw it in front of everyone.
- Background layers (location) are always behind; the location's foreground layer (grass, pillars) covers actors
  unless the actor has `front=True`.

## 5. Staging recipes (copy these)

| Narration says | Shot recipe |
|---|---|
| "ผมนอนอยู่ในมุ้ง" | `loc=bedroom_night`, actor `act="sit_floor"` or `"lie_awake"` (x = body centre), thing `mosquito_net` `front=True`, cam zoom 1.3 |
| Eating / sitting on a bench or chair | any act + `legs="sit"`; feet `y` slightly behind the seat line (seat = bench y - 0.44*bench h). Kitchen example: `x=1260, y=684, legs="sit", act="eat"` |
| Praying / kneeling / sitting on the floor while talking | `legs="kneel"` or `legs="floor"` + `act="talk_calm"` / `"chant"` / `"cry"` |
| "แอบมองลอดร่อง..." | location of what is seen + fx `("peek_floor_gap",)`; things placed between y 420-560 so they show in the gap |
| A reaction close-up | `cam={"face": 0, "zoom": 2.6}`, act `terrified`/`hold_breath`/`teary`, `loc_overlay=False`, fx `heartbeat_vignette` |
| A creature appears | thing x keyframes from off-screen (x 1800+) to centre, slow (3-5 s), sfx `sting_boom` at the reveal line |
| Reveal face | `cam={"thing": 0, "at": .72, "zoom": 2.4}`, kw `cover` from 1 to 0.1 over 2 s, then `grin` |
| Title card | `loc=None, bg=(4,14,8), dur=8, title=dict(...)`, fx `fog_green` or `embers`, sfx `title_hit`, `amb="none"` |
| Walking to somewhere | actor `x=[(0, 500), ("end", 1300)]`, act `walk_normal`/`walk_scared`, sfx `footsteps_dirt` |
| Gossip / crowd | 3-5 actors at y 680-720, acts `talk_gossip`, `talk_whisper`, `arms_crossed_annoyed`, `look` at the subject |
| Memory / flashback | `*_memory` locations (sepia), music `music_memory_pluck`, warm acts (`smile`, `cook_stir`) |
| Elder warns | elder `act="stern_warn"`, `speaker=<id>`, child `act="uneasy"`, cam push-in to `zoom 1.6` |
| Jump scare | fx `flash_white` + `shake` + sfx `sting_boom` at the same time ref |
| Ending | fx `fade_black` from `"end-2"` or `fade_out=2.2`, last line pause 2.0, sfx `sting_boom` low |

## 6. Camera grammar

- 1 shot = 1 idea. Most shots: a slow push-in or pan (`zoom` +0.05..+0.2 over the shot).
- Alternate wide (establishing) → medium (action) → close (reaction).
- After every scary line: cut to a reaction close-up or hold a still frame with a slow push.
- Never let the focus point leave the screen. Keep faces in the upper-middle third (subtitles are in the bottom bar, not over the picture).

## 7. Drawing assets yourself (inside `draw=` or new modules)

```python
from stickman import characters as CH, acting, creatures as CR, props as PR, scenery as SC, effects as FX
from stickman.core import Look
acting.draw(ctx, "teen_boy_spiky", "terrified", x, y, h, t=t, k=loc.k)
CH.draw(ctx, "woman_aunt_kaew", x, y, h, t=t, look=Look(t=t, mouth="smile"), pose="wave")
CR.REG.draw(ctx, "krasue", x, y, h, t=t, k=k, cover=.2, grin=1)
PR.REG.draw(ctx, "oil_lamp", x, y, h, t=t, k=k, lit_=True)
```
`k` = light tint of the location (`loc.k`). Always pass it so objects match the scene lighting.
