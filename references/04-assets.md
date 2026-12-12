# 04: Assets: choosing, placing and staging

## 1. Find an asset

1. **Fastest search (recommended for AI & scripts):** run `tools/search_catalog.py` (reads `catalog/assets.jsonl`
   without importing `cairo`, and returns matching IDs with their `pack` style and exact `catalog/<plate>.png` path).
   Use `--pack core,thai_life` to keep a consistent Thai stickman visual style across a story (packs: `core`, `thai_life`, `hero`, `atlas`, `exp`, `ghosts`, `angles`, `mapped`):
```powershell
& $PY "$SK\tools\search_catalog.py" ผี --cat creatures,characters
& $PY "$SK\tools\search_catalog.py" --cat loc --pack core,thai_life ตลาด กลางคืน
& $PY "$SK\tools\search_catalog.py" --pack ghosts --limit 20
& $PY "$SK\tools\search_catalog.py" --plate teen_boy_spiky
```
2. **Browse by category:** open the short hub `catalog/index.md`, then the split table `catalog/index/<category>.md`
   (with a `plate` column on every row; `locations.md` lists 500 layouts instead of 5,000 mood duplicates), or `grep` `catalog/assets.jsonl`.
   View the PNG sheets with the `view` tool. Example: `catalog/characters_2.png`.
   Search rows print `cell rNcM`; crop exactly that cell with
   `& $PY "$SK\tools\view_asset.py" <id>` (writes `.cache/view/<id>.png`) and **look at it before choosing**.
   For a whole location, `view_asset.py <location_id>` shows the set, and
   `& $PY "$SK\tools\staging_review.py" --layout <layout> --mood <mood>` shows all four real angles with
   named spots (white circles) and baked hazards (orange boxes). Do this before writing a shot in that set.
3. **Or search via Python registries:**
```powershell
& $PY -c "import sys; sys.path.insert(0, r'$SK'); from stickman import characters, creatures, props, scenery, locations, effects, acting; print(props.REG.find('lamp'), creatures.REG.find('ghost','thai'))"
Push-Location $SK
try { & $PY -m stickman.sounds --list } finally { Pop-Location }
```
4. Hear the sounds: `catalog/sounds_all_preview.mp3` (same order as the table in `catalog/index/sounds.md`).
5. If the closest candidate has the wrong identity, silhouette, material or action for the shot,
   [make the missing asset inside this project](05-new-assets.md). Keep the requested subject;
   use existing assets that fit for the rest of the shot.

Maintainers: from the skill root, run `python -m stickman.catalog` after changing the library
(or `python -m stickman.catalog --index` to rebuild only `catalog/index.md`, `catalog/index/*.md`, `catalog/assets.jsonl` and `catalog/gallery/*.md`),
then `python -m tools.check_catalog`, `python -m tools.check_faces` and `python -m tools.check_vignettes`
with the skill interpreter before publishing. Open the regenerated plates as well; these checks
cannot judge whether a design reads well in a scene.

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

Locations: 500 layouts × 10 moods = 5,000 IDs, and **every layout has 4 real painted camera angles** (`500 × 4 = 2,000` architectural perspective views, NOT 2D mirror flips — preview in [catalog/location_angles_preview.jpg](../catalog/location_angles_preview.jpg)).
Use `loc="<id>#<angle>"` or `angle="<angle>"` in `story.py` — actively switch across the map's 4 angles during a scene instead of staying on `#eye`:
- **Mapped pack** (`--cat loc --pack mapped`): 323 layouts × 10 moods = 3,230 IDs. All use `eye`, `reverse`, `side_track`, `high` on the same ground plan. Actor spots `approach` and `workside` follow the shot angle automatically. For an original set, [inspect a real site reference before drawing](08-location-design.md).
- **Rooms/interiors (non-mapped examples):** `eye`, `reverse` (true opposite wall), `doorway` (doorway peek), `high` (corner CCTV/high)
- **Corridors/streets/canals:** `eye`, `reverse` (looking back), `side_track` (walk-and-talk lateral), `top_down` (Bird's-Eye)
- **Vertical (rooftop/stairs/under_house/cliffs):** `eye`, `low`, `high`, `reverse`
- **Open exteriors (village/temple/forest/market):** `eye`, `reverse`, `3q_l`, `low`
- **Vehicles (bus/car):** `eye`, `dash_rev` (dashboard looking back), `side_track` (side windows), `low` (ceiling/straps)
- Plus universal overlays on any map: `ots_l`, `ots_r`, `dutch_l`, `dutch_r`, `3q_r`.

The original 30 layouts are `village, rice_field, forest_path, deep_forest, under_house,
bedroom, kitchen, living_room, temple, cemetery, river, market, city_street, classroom, school_yard, hospital,
rural_road, mountain_view, abandoned_house, beach, museum, rail, arena, orbital, reef,
bakery, theatre, weather, print, rescue`. Moods: `day`, `dusk`, `night`, `horror` (green, foggy),
`memory` (sepia), `firstlight`, `overcast`, `golden`, `bluehour`, `misty`.
The Thai life pack adds 17 hand-painted layouts, `exp_locations.py` adds 30 expansion worlds, and `exp_angles.py` adds **10 dedicated multi-angle perspective sets** (`ang_thai_house_reverse`, `ang_thai_house_stairs_low`, `ang_thai_house_stairs_high`, `ang_corridor_deep_pov`, `ang_street_topdown`, `ang_courtyard_topdown`, `ang_car_interior_back`, `ang_interrogation_ots`, `ang_rooftop_low_sky`, `ang_forest_canopy_low`).

### Thai life pack: ชุดชีวิตไทยร่วมสมัย

[ดูภาพทั้งชุด](../catalog/gallery/thai_life.md). These are distinct places, not recolours. Several are true one-point
perspective sets, so the picture has depth instead of a flat stage.

| layout | ฉาก | named spots |
|---|---|---|
| `soi_alley` | ซอยตึกแถว มุมลึกเข้าซอย (one-point) | `left center right deep shop_l shop_r` |
| `night_market` | ตลาดนัดกลางคืน เต็นท์ ไฟระย้า โต๊ะพลาสติก | `left center right stall table far` |
| `convenience_store` | ร้านสะดวกซื้อ 24 ชม. | `counter aisle fridge door center` |
| `grocery_shop` | ร้านโชห่วยห้องแถวไม้ | `counter owner door center chest` |
| `overpass` | บนสะพานลอย มีหลังคา วิวเมือง | `left center right stairs rail` |
| `train_platform` | ชานชาลารถไฟ (one-point) | `left center edge bench far` |
| `canal_houses` | คลองบ้านริมน้ำ เรือหางยาว (one-point) | `pier_left pier_right boat far center` |
| `rooftop` | ดาดฟ้าตึก แท็งก์น้ำ ราวตากผ้า | `left center right edge tank` |
| `temple_hall_inside` | ภายในวิหาร เสาแดง พระประธาน (one-point) | `aisle left right altar kneel` |
| `funeral_sala` | ศาลาสวดอภิธรรม พวงหรีด | `coffin left right chairs monks` |
| `hospital_ward` | หอผู้ป่วยรวม ม่านกั้นเตียง | `bed1 bed2 bed3 aisle door` |
| `attic` | ห้องใต้หลังคา หน้าต่างกลม | `center window boxes trunk` |
| `thai_bathroom` | ห้องน้ำบ้าน โอ่ง ขัน | `mirror jar center door` |
| `roadside_gas_station` | ปั๊มน้ำมันริมทาง | `pump1 pump2 shop road center` |
| `bus_interior` | ในรถเมล์ | `seat1 seat2 stand aisle driver` |
| `office_floor` | ออฟฟิศวิวเมือง (actors at `desk*` stand behind the desks) | `desk1 desk2 window door center` |
| `dorm_room` | ห้องหอพัก | `bed desk window door center` |

**Dressing variants `@N`.** Append `@1`, `@2`, ... to a Thai life location id, e.g. `soi_alley_night@3`.
Architecture and spots stay fixed, but parked bikes, signs, shutters, plants, laundry, colours and lit windows
are re-chosen, so a story can return to the same soi without a copied frame. These older layouts also re-dress
with `@N` (colours, curtains, rugs, vehicles, floor props, trees): `village bedroom kitchen living_room temple market
city_street rural_road classroom`. Other older layouts accept `@N` but keep their picture. The plain id never changes.

**New props (43):** vehicles `car_sedan taxi_car van_passenger city_bus songthaew longtail_boat wheelchair
motorbike_helmet`; home and shop `fridge drink_fridge vending_machine ice_chest gas_cylinder rice_cooker ceiling_fan
ac_unit ac_outdoor store_shelf cash_counter shop_shutter plastic_crate string_lights potted_plants_row laundry_rack
water_tank_roof`; office `laptop desktop_computer office_desk office_chair locker_row newspaper`; street `traffic_light
road_barrier metal_bench gas_pump plastic_table_round plastic_chair`; ritual and care `pinto funeral_wreath
funeral_portrait bed_curtain_screen toilet_bowl wash_basin`.

**New cast (38):** jobs and silhouettes missing before, such as `man_postman`, `man_rescue_volunteer`, `man_firefighter`,
`woman_lottery_seller`, `woman_reporter`, `man_office_boss`, `man_programmer`, `woman_influencer`, `man_tuk_tuk_driver`,
`man_rubber_tapper`, `man_forest_ranger`, `woman_morlam_singer`, `man_likay`, `woman_nun`, `elder_brahmin`, `elder_agong`,
`elder_ama`, `elder_herbal_healer`, `kid_chubby_tank`, `teen_gamer`, `teen_vocational`.

**Extras that never repeat:** `from stickman.cast_thai import random_cast` then
`random_cast(seed, n, age=None|"child"|"teen"|"adult"|"elder", gender=None|"f"|"m")` returns n distinct spec
dicts (stable per seed) for crowds, queues and passers-by. Use a different seed per scene.

**Framings and new effects (23):** see §5 and §6.

### Story starters

**Story Atlas:** [ดูตัวอย่างชุดใหม่ทั้ง 8 หมวด](../catalog/gallery/atlas.md)
ในตาราง ID ให้ค้น `ensemble_` (ตัวละคร), `vignette_` (ท่าทาง), `fauna_` (สัตว์),
`object_` (ของ), `setpiece_` (ชิ้นฉาก), `atlas_` (สถานที่), `visual_` (เอฟเฟกต์) หรือ `audio_` (เสียง)
ตัวอย่างสถานที่: `atlas_balloon_post_firstlight` เปิดไปรษณีย์ลอยฟ้าตอนเช้า,
`atlas_whale_fall_bluehour` สำรวจลานกระดูกวาฬ และ `atlas_puppet_screen_night` เปิดม่านโรงละครเงา
ฉากใหม่เป็น **60 ผัง × 10 สภาพแสง** จึงมี 600 ID ไม่ใช่สถานที่คนละแห่ง 600 แห่ง
เสียงมีทั้งดนตรี เหตุการณ์ในฉาก จังหวะ และเสียงวัตถุ ตัวละครใช้หัวกลมและผิวขาวเช่นเดิม

**ชุดซูเปอร์ฮีโร่ออริจินัล:** 30 ทีม ตั้งชื่อจากพลัง (`tide`, `ember`, `grove`, `echo`, `dune`, `frost`)
และกลไกประจำทีม (`loom`, `lens`, `reed`, `coil`, `vane`) เช่น `tide_loom` คือทีมกี่ทอคลื่น
ใช้ชื่อทีมค้นในแค็ตตาล็อกเพื่อจับคู่ผู้พิทักษ์ ฐาน สัตว์คู่หู อุปกรณ์ เอฟเฟกต์ และเสียงสัญญาณ
แต่ละทีมมี 10 บทบาท ส่วน `lantern_stitch` เป็นฮีโร่รับเชิญ เลือกจากของที่ต้องใช้ในช็อตก่อนเลือกสี:
เช่น นักร่อนถ้ำสังข์มีครีบกางออก ส่วนคนส่งเสียงช่องเขาระฆังใช้ปากแตร
ชื่อ ID เก่า `core` และ `relay` ยังใช้ได้ แต่ตอนนี้หมายถึง **เครื่องมือหลัก** และ **ชิ้นส่วนที่ใช้คู่กัน**
เช่น `ember_lens_core_field` เป็นเบ้าหลอม และ `ember_lens_relay_field` เป็นคีมจับเบ้า
แบบ `diagram` วางทั้งสองส่วนให้เทียบกัน; `packed` เป็นสภาพเก็บเดินทาง ไม่ใช่เครื่องมือชนิดใหม่
สถานที่แต่ละแห่งยังมี 10 สภาพแสง ไม่ได้นับเป็น 10 ผังคนละแบบ

[ดูหกตัวอย่างที่จัดเข้าฉากแล้ว](../catalog/workshop_preview.jpg) · [ฟังสัญญาณของทั้งหกทีมตามลำดับภาพ](../catalog/workshop_calls.mp3)

| ตัวอย่างช็อต | ID |
|---|---|
| ผู้พิทักษ์มองหาเพื่อนที่อู่ชุนอวนยามรุ่ง | `tide_loom_warden` · `mission_look_around_reunited` · `tide_loom_firstlight` |
| ศิษย์ช่างเก็บใบไม้เข้าแท่นทับก่อนพายุมา | `grove_lens_mender` · `grove_lens_relay_field` · `grove_lens_core_field` |
| หน่วยสำรวจพบทางใหม่ผ่านธารน้ำแข็ง | `frost_vane_day` · `frost_vane_route` · `frost_vane_call_answer` |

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
- **Real-world heights instead of token pixels.** `stickman/staging.py: NOMINAL` stores each common prop
  as a ratio of an adult (1.0 ≈ 330 px at the floor line). Omit `h=` for a `thing`/actor and the engine
  multiplies that ratio by `loc.height_at(y)` (or the mapped spot's adult height). Key ratios:
  door 1.24 · adult 1.0 · motorbike 0.45 · bicycle 0.42 · car 0.55 · tuk-tuk 0.72 · songthaew 0.88 ·
  noodle cart 0.58 · market stall 0.55 · spirit house 0.52 · table 0.32 · chair 0.40 · coffin 0.24 ·
  fridge 0.82 · water jar 0.42 · spirit ghost 0.9–1.1 (creatures may set h explicitly).
  An explicit `h=` outside 0.55–1.65× the expected value is a scale warning; delete the number instead.
- Wall/ceiling pieces (windows, curtains, clocks, calendars, hanging bulbs, chains, ceiling fans) are
  **mounted**: anchor them at the wall/ceiling point with an explicit y/h. Never auto-place them on the
  floor line; a mounted piece anchored at floor height is reported as `mount-anchor`.
- Typical thing heights (legacy pixel hints, only for mental scale): person 330 · door 420 · table 100 ·
  lamp 90 · dog 120 · krasue 400–450 · ghost person 320 · house 300 · tree 400–600 · banana plant 220 ·
  grave 120 · coffin 90 · title text 260–300.
- **Proportion & Scale Rules (CRITICAL — always match character size to the set):**
  - **Prefer `spot=` or automatic perspective height** (omit `h=`) so characters automatically match the set's true scale (`loc.height_at(y)`).
  - **Car interior (`ang_car_interior_back_*`)**: ALWAYS use `spot="driver"` or `spot="passenger"` (`h=640, legs="sit", view="back"`) so the character sits properly behind the foreground seat backrest (`p=1.02`) with their head aligned to the headrest & steering wheel — never place a tiny `h=300` standing person in front of the dashboard!
  - **Bird's-Eye / Top-Down (`ang_street_topdown_*`, `ang_courtyard_topdown_*`)**: `adult_h=195` is built in so characters stay realistically proportioned against rooftops and cars (~180–210 px).
  - **Doorways & furniture**: an adult standing next to a door should be **0.75–0.85× the door height** (e.g. door `h=400`, adult `h=330`); next to a `car_sedan` (`h=220`), adult `h=300–330`.
  - **Over-the-Shoulder (`angle="ots_l"` / `"ots_r"`)**: ALWAYS pass `ots_who=<character_id_or_index>` (or include the 2nd actor in `actors=[subject, listener]`) so the foreground back-view person is rendered as the **actual blurred character (`view="back"`)** with real hair & clothes — never an anonymous black blob!
  - `make.py check` automatically warns if an actor's manual `h=` looks out of proportion for the location or if a car-interior actor is undersized.
- Named spots exist per location (`locations.get("village_night").spots`): e.g. `house_door`, `center`, `left`, `driver`, `passenger`, `far`, `mid`, `near`. Spots may be `(x, y)` or rich `dict(x, y, h, legs, view)` applied automatically via `spot=`.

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

### Clearance & depth rules (the staging law)

| Rule | Number / action |
|---|---|
| Actor body width for clearance | ≈ `0.52 × h` (adult ≈ 170 px); head ≈ `0.36 × h` wide, top 44% of body |
| Air between an actor and a vehicle/cart/stall edge | **≥ 40 px** horizontal (plus the prop's wheel overhang; measured from actual ink) |
| Wide prop **behind** an actor | must be clear horizontally (vehicle width > 1.25× body ⇒ no >20% overlap) or the wheels read through the body |
| Prop **in front** of an actor | ≤22% body overlap fine; 22–40% warns; a vehicle/cart covering >40% or any piece covering >8% of the head is an ERROR |
| Prop–prop overlap | >42% of the smaller ground prop warns (stacking must be explicit) |
| Baked set vehicles vs spot | forbidden; `tools/check_staging.py` fails a layout if body overlap >12% |
| Ground clutter | ≥4 ground props within 260×120 px warns; spread or cut one |
| Intentional overlay | only `allow_overlap=True` (or `mosquito_net`/`curtain`); state why in a comment |

**Commands (run from the skill root or the film folder):**
```powershell
& $PY make.py check                         # static errors + staging summary
& $PY make.py staging                       # staging only, writes build/staging_report.txt
& $PY tools\staging_review.py --project <folder> --at 0.2,0.5,0.8
& $PY tools\check_staging.py --layout <layout> --mood night --angles all
```
The annotated project frames use green = actor body, cyan = head, magenta = thing (label shows
`z=`), orange = baked hazard. A shot may only be approved after these images look clean at the
chosen times, not merely because the text report is empty.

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
| Optional title | Keep the real setting and its ambience. Choose a quiet area for lettering. Omit an unrelated impact or background. |
| Walking to somewhere | actor `x=[(0, 500), ("end", 1300)]`, act `walk_normal`/`walk_scared`, sfx `footsteps_dirt` |
| Gossip / crowd | 3-5 actors at y 680-720, acts `talk_gossip`, `talk_whisper`, `arms_crossed_annoyed`, `look` at the subject |
| Memory / flashback | `*_memory` locations (sepia), music `music_memory_pluck`, warm acts (`smile`, `cook_stir`) |
| Elder warns | elder `act="stern_warn"`, `speaker=<id>`, child `act="uneasy"`, cam push-in to `zoom 1.6` |
| Jump scare | fx `flash_white` + `shake` + sfx `sting_boom` at the same time ref |
| Ending | fx `fade_black` from `"end-2"` or `fade_out=2.2`, let the final line breathe and continue the room tone |
| Someone is watched / spied on | fx `frame_doorway`, `frame_curtain_peek`, `frame_fence_slats`, `frame_keyhole` or `frame_foliage`; the watched actor stays in the open centre |
| Looking from far away | fx `frame_binoculars`; place the subject near the centre of one lens |
| Two people talking | alternate `frame_over_shoulder` with `side=-1` and `side=1`, and move `cam` toward each speaker |
| Filming / live stream / found clip | fx `frame_phone_screen` (or the older `rec_camera`, `cctv`) |
| Riding in a car / bus | `loc=bus_interior_*` or any road set with fx `frame_car_window` |
| Ghost in the mirror | fx `frame_mirror` + creature `alpha` fade-in |
| Flashback | `*_memory` location + fx `flashback_frame`; cut in and out with `whip_pan` or `flash_white` |
| Phone call between two places | fx `split_divider`; the two actors stand either side of it, `look` toward the divider |
| Comedy beats | positional fx `idea_bulb`, `dizzy_stars`, `gloom_cloud`, `shock_lines`, `focus_lines` with `{"x":..,"y":..}` above the head |
| Rainy-night mood indoors | fx `rain_on_glass` + `window_light`, or `leaf_shadow_dapple` for a calm day |
| A crowd that should not look cloned | actors from `random_cast(seed, n)`; vary `look` and `act`, step `y` by 10–20 px |

## 6. Camera grammar & Multi-Angle Directing

- 1 shot = 1 idea. Use cinematic camera presets (`cam="slow_push_in"`, `"dolly_zoom_vertigo"`, `"crash_zoom_face"`, `"dutch_creep_left"`, `"reveal_tilt_up"`, `"ots_left_talk"`, `"tracking_follow"`) or custom keyframes with easing (`"snap"`, `"linear"`, `"vertigo"`).
- Alternate **wide establishing** → **medium / 3/4 (`angle="3q_l"`)** → **shot/reverse-shot (`angle="eye"` ↔ `angle="reverse"` or `angle="ots_l"` ↔ `angle="ots_r"`)** → **reaction close-up (`dof="bg"`)**.
- Use `angle="low"` or `ang_thai_house_stairs_low_*` / `ang_forest_canopy_low_*` when revealing a towering ghost; use `angle="high"` or `angle="top_down"` / `ang_street_topdown_*` when showing vulnerability or tracking pursuit.
- Add `handheld=0.45` on tense walking / found-footage shots and `dof=[(0, {"bg":0,"fg":7}), ("K05", {"bg":7,"fg":0})]` for dramatic rack-focus reveals.
- After every scary line: cut to a reaction close-up or hold a slow push / `dolly_zoom_vertigo`.
- Never let the focus point leave the screen. Keep faces in the upper-middle third (subtitles are in the bottom bar, not over the picture).
- **Vary the picture.** Between shots in one place, change at least one of these:
  `angle=` (`reverse`, `low`, `high`, `top_down`, `ots_l/r`, `3q_l/r`, `dutch_l/r`), camera size/preset, `frame_*` foreground, `dof`, the mood, or the `@N` dressing variant.
  `make.py check` validates `angle`, `cam_preset`, and warns if consecutive shots repeat the same picture.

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
