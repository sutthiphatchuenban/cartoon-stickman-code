# Locations · สถานที่และบรรยากาศแสง (500 layouts × 10 moods = 5,000 IDs · 4 real angles each)

[← Catalog hub](../index.md) · [Visual gallery](../gallery/locations.md) · [Overview scout](../location_scout.jpg) · [4-angle preview](../location_angles_preview.jpg)

<sub>[characters](characters.md) · [acting](acting.md) · [creatures](creatures.md) · [props](props.md) · [scenery](scenery.md) · [locations](locations.md) · [effects](effects.md) · [sounds](sounds.md)</sub>

- **ID pattern:** `<layout>_<mood>` where mood is one of `day`, `dusk`, `night`, `horror`, `memory`, `firstlight`, `overcast`, `golden`, `bluehour`, `misty`.
- **Dressing variants:** append `@1`, `@2`, ... (e.g. `soi_alley_night@3`).
- **4 real angles per map (2,000 painted views):** append `#<angle>` or pass `angle=` using the layout's 4-angle kit below (plus universal `#ots_l`, `#ots_r`, `#dutch_l`, `#dutch_r`, `#3q_r`).
- **Plates:** live in `catalog/<plate>` (20 entries per plate). Full mood-level plate mapping is in `catalog/assets.jsonl`.

| # | layout | pack | angles (4 real views) | ชื่อไทย | tags | day plate |
|---|---|---|---|---|---|---|
| 1 | `village` | `core` | `eye`, `reverse`, `3q_l`, `low` | หมู่บ้านริมทุ่ง | exterior, village, thai | `locations_1.png` |
| 2 | `rice_field` | `core` | `eye`, `reverse`, `3q_l`, `low` | ทุ่งนากว้าง | exterior, field, farm, thai | `locations_1.png` |
| 3 | `forest_path` | `core` | `eye`, `reverse`, `3q_l`, `low` | ทางเดินในป่า | exterior, forest | `locations_1.png` |
| 4 | `deep_forest` | `core` | `eye`, `reverse`, `3q_l`, `low` | ป่าลึกทึบ | exterior, forest, horror | `locations_1.png` |
| 5 | `under_house` | `core` | `eye`, `low`, `high`, `reverse` | ใต้ถุนบ้าน | exterior, house, thai, horror | `locations_2.png` |
| 6 | `bedroom` | `core` | `eye`, `reverse`, `doorway`, `high` | ห้องนอนบ้านไม้ | interior, house, thai | `locations_2.png` |
| 7 | `kitchen` | `core` | `eye`, `reverse`, `doorway`, `high` | ครัวไทยบ้านไม้ | interior, house, food, thai | `locations_2.png` |
| 8 | `living_room` | `core` | `eye`, `reverse`, `doorway`, `high` | ห้องนั่งเล่น (ทีวี หิ้งพระ) | interior, house | `locations_2.png` |
| 9 | `temple` | `core` | `eye`, `reverse`, `3q_l`, `low` | ลานวัด | exterior, temple, thai, spiritual | `locations_3.png` |
| 10 | `cemetery` | `core` | `eye`, `reverse`, `3q_l`, `low` | ป่าช้า | exterior, cemetery, horror | `locations_3.png` |
| 11 | `river` | `core` | `eye`, `reverse`, `3q_l`, `low` | ท่าน้ำริมแม่น้ำ | exterior, river, thai | `locations_3.png` |
| 12 | `market` | `core` | `eye`, `reverse`, `3q_l`, `low` | ตลาดสด | exterior, market, thai, city | `locations_3.png` |
| 13 | `city_street` | `core` | `eye`, `reverse`, `side_track`, `top_down` | ถนนในเมือง | exterior, city, road | `locations_4.png` |
| 14 | `classroom` | `core` | `eye`, `reverse`, `doorway`, `high` | ห้องเรียน | interior, school | `locations_4.png` |
| 15 | `school_yard` | `core` | `eye`, `reverse`, `3q_l`, `low` | หน้าโรงเรียน/สนาม | exterior, school | `locations_4.png` |
| 16 | `hospital` | `core` | `eye`, `reverse`, `side_track`, `top_down` | ทางเดินโรงพยาบาล | interior, hospital | `locations_4.png` |
| 17 | `rural_road` | `core` | `eye`, `reverse`, `side_track`, `top_down` | ถนนลูกรังชนบท | exterior, road, village | `locations_5.png` |
| 18 | `mountain_view` | `core` | `eye`, `low`, `high`, `reverse` | ยอดเขา/หน้าผา | exterior, mountain | `locations_5.png` |
| 19 | `abandoned_house` | `core` | `eye`, `reverse`, `doorway`, `high` | บ้านร้าง | interior, house, horror, abandoned | `locations_5.png` |
| 20 | `beach` | `core` | `eye`, `reverse`, `3q_l`, `low` | ชายหาด | exterior, beach, sea | `locations_5.png` |
| 21 | `museum` | `core` | `eye`, `reverse`, `doorway`, `high` | หอจัดแสดง | museum, interior | `locations_11.png` |
| 22 | `rail` | `core` | `eye`, `reverse`, `side_track`, `top_down` | ชานชาลารถไฟ | rail, exterior | `locations_11.png` |
| 23 | `arena` | `core` | `eye`, `reverse`, `3q_l`, `low` | สนามกรีฑา | arena, exterior | `locations_12.png` |
| 24 | `orbital` | `core` | `eye`, `reverse`, `doorway`, `high` | สถานีวงโคจร | orbital, interior | `locations_12.png` |
| 25 | `reef` | `core` | `eye`, `reverse`, `doorway`, `high` | ศูนย์สำรวจแนวปะการัง | reef, interior | `locations_13.png` |
| 26 | `bakery` | `core` | `eye`, `reverse`, `doorway`, `high` | ครัวประกวดขนม | bakery, interior | `locations_13.png` |
| 27 | `theatre` | `core` | `eye`, `reverse`, `doorway`, `high` | โรงละคร | theatre, interior | `locations_14.png` |
| 28 | `weather` | `core` | `eye`, `low`, `high`, `reverse` | สถานีอุตุนิยม | weather, exterior | `locations_14.png` |
| 29 | `print` | `core` | `eye`, `reverse`, `doorway`, `high` | โรงพิมพ์ชุมชน | print, interior | `locations_15.png` |
| 30 | `rescue` | `core` | `eye`, `low`, `high`, `reverse` | ฐานกู้ภัยภูเขา | rescue, exterior | `locations_15.png` |
| 31 | `tide_loom` | `hero` | `eye`, `reverse`, `3q_l`, `low` | อู่ชุนอวนปากคลอง — กี่ทอคลื่น | tide_loom, lagoon, superhero, exterior | `locations_16.png` |
| 32 | `tide_lens` | `hero` | `eye`, `low`, `high`, `reverse` | ระเบียงดูดาวชายฝั่ง — เลนส์คลื่น | tide_lens, observatory, superhero, exterior | `locations_16.png` |
| 33 | `tide_reed` | `hero` | `eye`, `reverse`, `doorway`, `high` | ถ้ำสังข์ริมผา — ลิ้นปี่คลื่น | tide_reed, cavern, superhero, interior | `locations_17.png` |
| 34 | `tide_coil` | `hero` | `eye`, `reverse`, `side_track`, `top_down` | ท่ากว้านวัดน้ำ — ขดลวดคลื่น | tide_coil, canal, superhero, exterior | `locations_17.png` |
| 35 | `tide_vane` | `hero` | `eye`, `reverse`, `doorway`, `high` | โรงเก็บเรือกรรเชียง — ใบพัดคลื่น | tide_vane, boathouse, superhero, interior | `locations_18.png` |
| 36 | `ember_loom` | `hero` | `eye`, `reverse`, `3q_l`, `low` | โรงสูบลมเนินถ่าน — กี่ทอถ่านดาว | ember_loom, chimneys, superhero, exterior | `locations_18.png` |
| 37 | `ember_lens` | `hero` | `eye`, `reverse`, `doorway`, `high` | ห้องเททองแดง — เลนส์ถ่านดาว | ember_lens, furnace, superhero, interior | `locations_19.png` |
| 38 | `ember_reed` | `hero` | `eye`, `reverse`, `3q_l`, `low` | ลานผึ่งเครื่องปั้น — ลิ้นปี่ถ่านดาว | ember_reed, terraces, superhero, exterior | `locations_19.png` |
| 39 | `ember_coil` | `hero` | `eye`, `reverse`, `3q_l`, `low` | สะพานเครื่องจักร — ขดลวดถ่านดาว | ember_coil, truss, superhero, exterior | `locations_20.png` |
| 40 | `ember_vane` | `hero` | `eye`, `reverse`, `3q_l`, `low` | โรงโม่ริมน้ำ — ใบพัดถ่านดาว | ember_vane, mill, superhero, exterior | `locations_20.png` |
| 41 | `grove_loom` | `hero` | `eye`, `reverse`, `doorway`, `high` | เรือนรวบรวมเมล็ด — กี่ทอพฤกษา | grove_loom, greenhouse, superhero, interior | `locations_21.png` |
| 42 | `grove_lens` | `hero` | `eye`, `reverse`, `doorway`, `high` | หอเก็บใบไม้ — เลนส์พฤกษา | grove_lens, archive, superhero, interior | `locations_21.png` |
| 43 | `grove_reed` | `hero` | `eye`, `reverse`, `3q_l`, `low` | เวทีปี่กลางไผ่ — ลิ้นปี่พฤกษา | grove_reed, thicket, superhero, exterior | `locations_22.png` |
| 44 | `grove_coil` | `hero` | `eye`, `low`, `high`, `reverse` | สะพานแขวนยอดไม้ — ขดลวดพฤกษา | grove_coil, canopy, superhero, exterior | `locations_22.png` |
| 45 | `grove_vane` | `hero` | `eye`, `reverse`, `3q_l`, `low` | ทุ่งเพาะเมล็ดปีก — ใบพัดพฤกษา | grove_vane, orchard, superhero, exterior | `locations_23.png` |
| 46 | `echo_loom` | `hero` | `eye`, `reverse`, `3q_l`, `low` | ระเบียงพิณริมน้ำ — กี่ทอเสียงสะท้อน | echo_loom, arcade, superhero, exterior | `locations_23.png` |
| 47 | `echo_lens` | `hero` | `eye`, `reverse`, `3q_l`, `low` | ลานฟังเสียงจากฟ้า — เลนส์เสียงสะท้อน | echo_lens, dish, superhero, exterior | `locations_24.png` |
| 48 | `echo_reed` | `hero` | `eye`, `low`, `high`, `reverse` | หอแตรประกาศเวลา — ลิ้นปี่เสียงสะท้อน | echo_reed, belfry, superhero, exterior | `locations_24.png` |
| 49 | `echo_coil` | `hero` | `eye`, `reverse`, `3q_l`, `low` | ลานซ้อมกลอง — ขดลวดเสียงสะท้อน | echo_coil, tiers, superhero, exterior | `locations_25.png` |
| 50 | `echo_vane` | `hero` | `eye`, `low`, `high`, `reverse` | ช่องเขาระฆังลม — ใบพัดเสียงสะท้อน | echo_vane, ravine, superhero, exterior | `locations_25.png` |
| 51 | `dune_loom` | `hero` | `eye`, `reverse`, `3q_l`, `low` | ลานย้อมพรม — กี่ทอเนินทราย | dune_loom, awnings, superhero, exterior | `locations_26.png` |
| 52 | `dune_lens` | `hero` | `eye`, `reverse`, `3q_l`, `low` | ห้องวัดเงาแดด — เลนส์เนินทราย | dune_lens, sundial, superhero, exterior | `locations_26.png` |
| 53 | `dune_reed` | `hero` | `eye`, `reverse`, `3q_l`, `low` | ศาลาน้ำกลางโอเอซิส — ลิ้นปี่เนินทราย | dune_reed, spring, superhero, exterior | `locations_27.png` |
| 54 | `dune_coil` | `hero` | `eye`, `low`, `high`, `reverse` | บ่อชักรอกคาราวาน — ขดลวดเนินทราย | dune_coil, wellshaft, superhero, exterior | `locations_27.png` |
| 55 | `dune_vane` | `hero` | `eye`, `reverse`, `3q_l`, `low` | ท่าปล่อยเรือทราย — ใบพัดเนินทราย | dune_vane, dunes, superhero, exterior | `locations_28.png` |
| 56 | `frost_loom` | `hero` | `eye`, `reverse`, `doorway`, `high` | กระท่อมซ่อมรองเท้าหิมะ — กี่ทอเกล็ดน้ำค้าง | frost_loom, lodge, superhero, interior | `locations_28.png` |
| 57 | `frost_lens` | `hero` | `eye`, `reverse`, `doorway`, `high` | โถงกระจกแสงเหนือ — เลนส์เกล็ดน้ำค้าง | frost_lens, glasshall, superhero, interior | `locations_29.png` |
| 58 | `frost_reed` | `hero` | `eye`, `reverse`, `doorway`, `high` | สถานีเจาะชั้นน้ำแข็ง — ลิ้นปี่เกล็ดน้ำค้าง | frost_reed, icecut, superhero, interior | `locations_29.png` |
| 59 | `frost_coil` | `hero` | `eye`, `low`, `high`, `reverse` | ชานชาลาเลื่อนสำรวจ — ขดลวดเกล็ดน้ำค้าง | frost_coil, viaduct, superhero, exterior | `locations_30.png` |
| 60 | `frost_vane` | `hero` | `eye`, `reverse`, `3q_l`, `low` | ทางผ่านธารน้ำแข็ง — ใบพัดเกล็ดน้ำค้าง | frost_vane, seracs, superhero, exterior | `locations_30.png` |
| 61 | `atlas_balloon_post` | `atlas` | `eye`, `low`, `high`, `reverse` | ไปรษณีย์บอลลูน | atlas, cloud, exterior | `locations_31.png` |
| 62 | `atlas_kite_port` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | ท่าผูกว่าวยักษ์ | atlas, coast, exterior | `locations_31.png` |
| 63 | `atlas_parachute_loft` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ห้องพับร่มชูชีพ | atlas, hangar, interior | `locations_32.png` |
| 64 | `atlas_cloud_ferry` | `atlas` | `eye`, `low`, `high`, `reverse` | ชานพักเรือเมฆ | atlas, cloud, exterior | `locations_32.png` |
| 65 | `atlas_pigeon_loft` | `atlas` | `eye`, `low`, `high`, `reverse` | หอนกส่งจดหมาย | atlas, roof, exterior | `locations_33.png` |
| 66 | `atlas_airship_dock` | `atlas` | `eye`, `reverse`, `doorway`, `high` | อู่จอดเรือเหาะ | atlas, hangar, interior | `locations_33.png` |
| 67 | `atlas_wind_tunnel` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ห้องทดสอบกระแสลม | atlas, lab, interior | `locations_34.png` |
| 68 | `atlas_cable_gondola` | `atlas` | `eye`, `low`, `high`, `reverse` | สถานีตู้โดยสารข้ามเหว | atlas, mesa, exterior | `locations_34.png` |
| 69 | `atlas_roof_apiary` | `atlas` | `eye`, `low`, `high`, `reverse` | ลานเลี้ยงผึ้งบนดาดฟ้า | atlas, roof, exterior | `locations_35.png` |
| 70 | `atlas_solar_kitchen` | `atlas` | `eye`, `low`, `high`, `reverse` | ครัวกระจกสุริยะ | atlas, mesa, exterior | `locations_35.png` |
| 71 | `atlas_kelp_farm` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ฟาร์มสาหร่ายใต้ทะเล | atlas, sea, interior | `locations_36.png` |
| 72 | `atlas_bathysphere` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | สถานีลูกบอลดำน้ำ | atlas, dock, exterior | `locations_36.png` |
| 73 | `atlas_jelly_gallery` | `atlas` | `eye`, `reverse`, `side_track`, `top_down` | อุโมงค์แมงกะพรุน | atlas, lab, interior | `locations_37.png` |
| 74 | `atlas_whale_fall` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ลานซากกระดูกวาฬ | atlas, sea, interior | `locations_37.png` |
| 75 | `atlas_tide_calendar` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | ลานอ่านปฏิทินน้ำขึ้น | atlas, coast, exterior | `locations_38.png` |
| 76 | `atlas_pearl_barges` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | แพคัดไข่มุก | atlas, dock, exterior | `locations_38.png` |
| 77 | `atlas_wave_organ` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | ลานออร์แกนคลื่น | atlas, coast, exterior | `locations_39.png` |
| 78 | `atlas_mangrove_walk` | `atlas` | `eye`, `reverse`, `side_track`, `top_down` | ทางเดินเหนือรากโกงกาง | atlas, wetland, exterior | `locations_39.png` |
| 79 | `atlas_coracle_yard` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | อู่สานเรือกระด้ง | atlas, dock, exterior | `locations_40.png` |
| 80 | `atlas_flood_archive` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | ห้องจดหมายเหนือน้ำ | atlas, wetland, exterior | `locations_40.png` |
| 81 | `atlas_salt_cathedral` | `atlas` | `eye`, `reverse`, `doorway`, `high` | โถงผลึกเกลือ | atlas, cave, interior | `locations_41.png` |
| 82 | `atlas_root_library` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ห้องสมุดในโพรงรากไม้ | atlas, cave, interior | `locations_41.png` |
| 83 | `atlas_lava_tube` | `atlas` | `eye`, `reverse`, `side_track`, `top_down` | ทางสำรวจท่อลาวาเย็น | atlas, cave, interior | `locations_42.png` |
| 84 | `atlas_listening_well` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | บ่อฟังเสียงใต้พิภพ | atlas, garden, exterior | `locations_42.png` |
| 85 | `atlas_mushroom_press` | `atlas` | `eye`, `reverse`, `doorway`, `high` | โรงพิมพ์สปอร์เห็ด | atlas, micro, interior | `locations_43.png` |
| 86 | `atlas_amber_vault` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ห้องเก็บอำพัน | atlas, cave, interior | `locations_43.png` |
| 87 | `atlas_geode_studio` | `atlas` | `eye`, `reverse`, `doorway`, `high` | สตูดิโอผ่าหินจีโอด | atlas, lab, interior | `locations_44.png` |
| 88 | `atlas_underground_lake` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ท่าแพทะเลสาบใต้ดิน | atlas, cave, interior | `locations_44.png` |
| 89 | `atlas_sandstone_steps` | `atlas` | `eye`, `low`, `high`, `reverse` | บันไดสลักหน้าผา | atlas, mesa, exterior | `locations_45.png` |
| 90 | `atlas_seed_bunker` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | คลังเมล็ดใต้เนินดิน | atlas, garden, exterior | `locations_45.png` |
| 91 | `atlas_paper_marbling` | `atlas` | `eye`, `reverse`, `doorway`, `high` | โรงลอยสีบนกระดาษ | atlas, attic, interior | `locations_46.png` |
| 92 | `atlas_letterpress_type` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ห้องตู้ตัวอักษรเรียงมือ | atlas, attic, interior | `locations_46.png` |
| 93 | `atlas_puppet_screen` | `atlas` | `eye`, `reverse`, `doorway`, `high` | โรงฉายเงากระดาษ | atlas, hall, interior | `locations_47.png` |
| 94 | `atlas_glassblower` | `atlas` | `eye`, `reverse`, `doorway`, `high` | เตาเป่าแก้วกลวง | atlas, hangar, interior | `locations_47.png` |
| 95 | `atlas_weaving_pit` | `atlas` | `eye`, `reverse`, `doorway`, `high` | กี่ทอผ้าแบบหลุม | atlas, attic, interior | `locations_48.png` |
| 96 | `atlas_bookbindery` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ห้องเย็บสันหนังสือ | atlas, hall, interior | `locations_48.png` |
| 97 | `atlas_porcelain_clinic` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ห้องซ่อมชามกระเบื้อง | atlas, lab, interior | `locations_49.png` |
| 98 | `atlas_felt_workshop` | `atlas` | `eye`, `reverse`, `doorway`, `high` | โต๊ะขึ้นรูปหมวกสักหลาด | atlas, attic, interior | `locations_49.png` |
| 99 | `atlas_lantern_launch` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | ลานประกอบโคมกระดาษ | atlas, garden, exterior | `locations_50.png` |
| 100 | `atlas_indigo_vats` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | ลานหมักคราม | atlas, garden, exterior | `locations_50.png` |
| 101 | `atlas_zoetrope` | `atlas` | `eye`, `reverse`, `doorway`, `high` | หอภาพเคลื่อนไหว | atlas, hall, interior | `locations_51.png` |
| 102 | `atlas_long_camera` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ห้องกล้องรูเข็ม | atlas, attic, interior | `locations_51.png` |
| 103 | `atlas_phonograph` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ห้องอัดเสียงกระบอกไข | atlas, hall, interior | `locations_52.png` |
| 104 | `atlas_planetarium` | `atlas` | `eye`, `reverse`, `doorway`, `high` | โดมฉายหมู่ดาว | atlas, lab, interior | `locations_52.png` |
| 105 | `atlas_mirror_maze` | `atlas` | `eye`, `reverse`, `side_track`, `top_down` | ทางแยกในเขาวงกตกระจก | atlas, hall, interior | `locations_53.png` |
| 106 | `atlas_music_box` | `atlas` | `eye`, `reverse`, `doorway`, `high` | เวทีในกล่องดนตรี | atlas, micro, interior | `locations_53.png` |
| 107 | `atlas_clock_escapement` | `atlas` | `eye`, `reverse`, `side_track`, `top_down` | ทางเดินในนาฬิกาลูกตุ้ม | atlas, micro, interior | `locations_54.png` |
| 108 | `atlas_typewriter_keys` | `atlas` | `eye`, `reverse`, `doorway`, `high` | เมืองใต้แป้นพิมพ์ดีด | atlas, micro, interior | `locations_54.png` |
| 109 | `atlas_prism_fountain` | `atlas` | `eye`, `low`, `high`, `reverse` | ลานน้ำพุแยกลำแสง | atlas, roof, exterior | `locations_55.png` |
| 110 | `atlas_orrery` | `atlas` | `eye`, `low`, `high`, `reverse` | ระเบียงแบบจำลองสุริยะ | atlas, roof, exterior | `locations_55.png` |
| 111 | `atlas_noodle_dryer` | `atlas` | `eye`, `reverse`, `side_track`, `top_down` | ตรอกตากเส้นหมี่ | atlas, garden, exterior | `locations_56.png` |
| 112 | `atlas_sugar_house` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | โรงเคี่ยวน้ำตาลโตนด | atlas, wetland, exterior | `locations_56.png` |
| 113 | `atlas_rice_mortar` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | ลานกระเดื่องตำข้าว | atlas, garden, exterior | `locations_57.png` |
| 114 | `atlas_cheese_cave` | `atlas` | `eye`, `reverse`, `doorway`, `high` | ถ้ำบ่มเนยแข็ง | atlas, cave, interior | `locations_57.png` |
| 115 | `atlas_steam_laundry` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | ลานซักผ้าพลังไอน้ำ | atlas, dock, exterior | `locations_58.png` |
| 116 | `atlas_parcel_chute` | `atlas` | `eye`, `reverse`, `doorway`, `high` | โถงคัดพัสดุด้วยรางลื่น | atlas, hangar, interior | `locations_58.png` |
| 117 | `atlas_cinema_queue` | `atlas` | `eye`, `low`, `high`, `reverse` | ลานโรงหนังกลางแปลง | atlas, roof, exterior | `locations_59.png` |
| 118 | `atlas_night_tram` | `atlas` | `eye`, `reverse`, `side_track`, `top_down` | วงเวียนรถราง | atlas, roof, exterior | `locations_59.png` |
| 119 | `atlas_rain_harvest` | `atlas` | `eye`, `reverse`, `3q_l`, `low` | ลานเก็บน้ำฝน | atlas, wetland, exterior | `locations_60.png` |
| 120 | `atlas_sundial_court` | `atlas` | `eye`, `low`, `high`, `reverse` | ลานนาฬิกาเงาต้นไม้ | atlas, mesa, exterior | `locations_60.png` |
| 121 | `soi_alley` | `thai_life` | `eye`, `reverse`, `side_track`, `top_down` | ซอยตึกแถว (มุมมองลึกเข้าซอย) | exterior, city, street, thai, one-point | `locations_61.png` |
| 122 | `night_market` | `thai_life` | `eye`, `reverse`, `3q_l`, `low` | ตลาดนัดกลางคืน (เต็นท์ ไฟระย้า โต๊ะพลาสติก) | exterior, market, food, thai, city, festival | `locations_61.png` |
| 123 | `convenience_store` | `thai_life` | `eye`, `reverse`, `doorway`, `high` | ร้านสะดวกซื้อ 24 ชม. (ภายใน) | interior, shop, store, city, modern | `locations_62.png` |
| 124 | `grocery_shop` | `thai_life` | `eye`, `reverse`, `doorway`, `high` | ร้านโชห่วยห้องแถวไม้ | interior, shop, thai, village, retro | `locations_62.png` |
| 125 | `overpass` | `thai_life` | `eye`, `reverse`, `side_track`, `top_down` | บนสะพานลอยข้ามถนน (เมือง) | exterior, city, road, bridge, modern | `locations_63.png` |
| 126 | `train_platform` | `thai_life` | `eye`, `reverse`, `side_track`, `top_down` | ชานชาลาสถานีรถไฟ (มุมลึก) | exterior, station, train, travel, one-point, thai | `locations_63.png` |
| 127 | `canal_houses` | `thai_life` | `eye`, `reverse`, `side_track`, `top_down` | คลองบ้านริมน้ำ (เรือหางยาว ท่าน้ำ) | exterior, river, canal, water, thai, village, one-point | `locations_64.png` |
| 128 | `rooftop` | `thai_life` | `eye`, `low`, `high`, `reverse` | ดาดฟ้าตึกกลางเมือง | exterior, city, rooftop, modern, sky | `locations_64.png` |
| 129 | `temple_hall_inside` | `thai_life` | `eye`, `reverse`, `doorway`, `high` | ภายในวิหาร (เสาแดง พระประธาน มุมลึก) | interior, temple, thai, spiritual, one-point | `locations_65.png` |
| 130 | `funeral_sala` | `thai_life` | `eye`, `reverse`, `3q_l`, `low` | ศาลาสวดอภิธรรม (งานศพ) | exterior, temple, funeral, thai, spiritual, horror | `locations_65.png` |
| 131 | `hospital_ward` | `thai_life` | `eye`, `reverse`, `doorway`, `high` | หอผู้ป่วยรวม (เตียงเรียง ม่านกั้น) | interior, hospital, modern | `locations_66.png` |
| 132 | `attic` | `thai_life` | `eye`, `reverse`, `doorway`, `high` | ห้องใต้หลังคา (คานเอียง หน้าต่างกลม) | interior, house, horror, mystery, abandoned | `locations_66.png` |
| 133 | `thai_bathroom` | `thai_life` | `eye`, `reverse`, `doorway`, `high` | ห้องน้ำบ้าน (โอ่ง ขัน กระเบื้อง) | interior, house, bathroom, thai, horror | `locations_67.png` |
| 134 | `roadside_gas_station` | `thai_life` | `eye`, `reverse`, `side_track`, `top_down` | ปั๊มน้ำมันริมทาง (หลังคาไฟสว่าง) | exterior, road, gas_station, travel, modern | `locations_67.png` |
| 135 | `bus_interior` | `thai_life` | `eye`, `dash_rev`, `side_track`, `low` | ในรถเมล์ (ที่นั่ง ราวจับ หน้าต่าง) | interior, bus, travel, city, transport | `locations_68.png` |
| 136 | `office_floor` | `thai_life` | `eye`, `reverse`, `doorway`, `high` | ออฟฟิศชั้นสูง (โต๊ะทำงาน วิวเมือง) | interior, office, city, modern, work | `locations_68.png` |
| 137 | `dorm_room` | `thai_life` | `eye`, `reverse`, `doorway`, `high` | ห้องหอพักนักศึกษา (เตียง โต๊ะ โน้ตบุ๊ก) | interior, house, city, modern, teen, university | `locations_69.png` |
| 138 | `exp_moo_kratha` | `exp` | `eye`, `reverse`, `3q_l`, `low` | ร้านหมูกระทะบุฟเฟต์ | modern, thai, food, nightlife | `locations_69.png` |
| 139 | `exp_cafe_hipster` | `exp` | `eye`, `reverse`, `doorway`, `high` | คาเฟ่มินิมอล | modern, cafe, interior | `locations_70.png` |
| 140 | `exp_bts_station` | `exp` | `eye`, `reverse`, `side_track`, `top_down` | สถานีรถไฟฟ้าลอยฟ้า | modern, thai, transport, city | `locations_70.png` |
| 141 | `exp_shopping_mall` | `exp` | `eye`, `reverse`, `doorway`, `high` | โถงห้างสรรพสินค้า | modern, city, shop, interior | `locations_71.png` |
| 142 | `exp_temple_fair` | `exp` | `eye`, `reverse`, `3q_l`, `low` | ลานงานวัดชิงช้าสวรรค์ | modern, thai, festival | `locations_71.png` |
| 143 | `exp_police_station` | `exp` | `eye`, `reverse`, `doorway`, `high` | สถานีตำรวจและห้องขัง | modern, mystery, police, interior | `locations_72.png` |
| 144 | `exp_airport_gate` | `exp` | `eye`, `reverse`, `doorway`, `high` | เกตสนามบินเห็นเครื่องบิน | modern, travel, interior | `locations_72.png` |
| 145 | `exp_esports_arena` | `exp` | `eye`, `reverse`, `doorway`, `high` | เวทีแข่งอีสปอร์ต | modern, gamer, nightlife, interior | `locations_73.png` |
| 146 | `exp_floating_market` | `exp` | `eye`, `reverse`, `3q_l`, `low` | ตลาดน้ำเรือพายไทย | modern, thai, river, market | `locations_73.png` |
| 147 | `exp_rooftop_bar` | `exp` | `eye`, `low`, `high`, `reverse` | รูฟท็อปบาร์วิวตึกระฟ้า | modern, city, nightlife | `locations_74.png` |
| 148 | `exp_detective_office` | `exp` | `eye`, `reverse`, `doorway`, `high` | ออฟฟิศนักสืบนัวร์ | mystery, detective, noir, interior | `locations_74.png` |
| 149 | `exp_morgue_room` | `exp` | `eye`, `reverse`, `doorway`, `high` | ห้องดับจิตชันสูตรศพ | horror, medical, mystery, interior | `locations_75.png` |
| 150 | `exp_asylum_corridor` | `exp` | `eye`, `reverse`, `side_track`, `top_down` | ทางเดินโรงพยาบาลบ้าร้าง | horror, asylum, interior | `locations_75.png` |
| 151 | `exp_crime_alley` | `exp` | `eye`, `reverse`, `side_track`, `top_down` | ตรอกจุดเกิดเหตุอาชญากรรม | mystery, crime, city, noir | `locations_76.png` |
| 152 | `exp_haunted_mansion` | `exp` | `eye`, `reverse`, `doorway`, `high` | โถงคฤหาสน์ผีสิงบันไดคู่ | horror, gothic, interior | `locations_76.png` |
| 153 | `exp_crematorium_yard` | `exp` | `eye`, `reverse`, `3q_l`, `low` | ลานเมรุเผาศพวัดเก่า | horror, thai, temple | `locations_77.png` |
| 154 | `exp_catacomb_tunnel` | `exp` | `eye`, `reverse`, `side_track`, `top_down` | อุโมงค์สุสานใต้ดิน | horror, dungeon, interior | `locations_77.png` |
| 155 | `exp_storm_lighthouse` | `exp` | `eye`, `low`, `high`, `reverse` | หน้าผาประภาคารกลางพายุ | horror, sea, mystery | `locations_78.png` |
| 156 | `exp_ayutthaya_market` | `exp` | `eye`, `reverse`, `3q_l`, `low` | ตลาดโบราณสมัยอยุธยา | period, thai, market | `locations_78.png` |
| 157 | `exp_palace_throne` | `exp` | `eye`, `reverse`, `doorway`, `high` | ท้องพระโรงราชสำนักไทย | period, thai, royal, interior | `locations_79.png` |
| 158 | `exp_samurai_street` | `exp` | `eye`, `reverse`, `side_track`, `top_down` | ถนนเมืองเอโดะโบราณ | period, japan, town | `locations_79.png` |
| 159 | `exp_medieval_tavern` | `exp` | `eye`, `reverse`, `doorway`, `high` | โรงเตี๊ยมไม้ยุคกลาง | period, medieval, fantasy, interior | `locations_80.png` |
| 160 | `exp_pirate_deck` | `exp` | `eye`, `reverse`, `3q_l`, `low` | ดาดฟ้าเรือโจรสลัดกลางทะเล | period, pirate, sea | `locations_80.png` |
| 161 | `exp_ancient_ruins` | `exp` | `eye`, `reverse`, `3q_l`, `low` | ปราสาทหินโบราณกลางป่า | period, thai, ancient, adventure | `locations_81.png` |
| 162 | `exp_cyberpunk_street` | `exp` | `eye`, `reverse`, `side_track`, `top_down` | ถนนไซเบอร์พังก์นีออน | scifi, cyberpunk, city | `locations_81.png` |
| 163 | `exp_starship_bridge` | `exp` | `eye`, `reverse`, `doorway`, `high` | สะพานเดินเรือยานอวกาศ | scifi, space, interior | `locations_82.png` |
| 164 | `exp_sci_fi_lab` | `exp` | `eye`, `reverse`, `doorway`, `high` | ห้องแล็บวิจัยไฮเทค | scifi, lab, interior | `locations_82.png` |
| 165 | `exp_magic_academy` | `exp` | `eye`, `reverse`, `doorway`, `high` | โถงโรงเรียนเวทมนตร์ | fantasy, magic, school, interior | `locations_83.png` |
| 166 | `exp_crystal_cavern` | `exp` | `eye`, `reverse`, `3q_l`, `low` | ถ้ำผลึกคริสตัลเรืองแสง | fantasy, cave, magic | `locations_83.png` |
| 167 | `exp_dragon_peak` | `exp` | `eye`, `low`, `high`, `reverse` | ยอดเขาภูเขาไฟรังมังกร | fantasy, dragon, fire, mountain | `locations_84.png` |
| 168 | `ang_thai_house_reverse` | `angles` | `eye`, `reverse`, `doorway`, `high` | เรือนไม้ไทยมุมย้อนมองออกชาน | thai, interior, angle, reverse, horror | `locations_84.png` |
| 169 | `ang_thai_house_stairs_low` | `angles` | `eye`, `low`, `high`, `reverse` | บันไดเรือนไทยมุมเงยต่ำ | thai, interior, angle, low, horror | `locations_85.png` |
| 170 | `ang_thai_house_stairs_high` | `angles` | `eye`, `low`, `high`, `reverse` | บันไดเรือนไทยมุมสูงมองลง | thai, interior, angle, high, horror | `locations_85.png` |
| 171 | `ang_corridor_deep_pov` | `angles` | `eye`, `reverse`, `side_track`, `top_down` | ทางเดินยาวมุมลึก 1-Point | modern, interior, angle, corridor, horror | `locations_86.png` |
| 172 | `ang_street_topdown` | `angles` | `eye`, `reverse`, `side_track`, `top_down` | ซอยไทยมุมสูง Bird's-Eye | modern, thai, city, angle, top_down | `locations_86.png` |
| 173 | `ang_courtyard_topdown` | `angles` | `eye`, `reverse`, `3q_l`, `low` | ลานวัด/ลานบ้านมุมสูง Bird's-Eye | thai, temple, village, angle, top_down, horror | `locations_87.png` |
| 174 | `ang_car_interior_back` | `angles` | `eye`, `dash_rev`, `side_track`, `low` | ในรถมุมเบาะหลังมองหน้ารถ | modern, transport, interior, angle, pov | `locations_87.png` |
| 175 | `ang_interrogation_ots` | `angles` | `eye`, `reverse`, `doorway`, `high` | ห้องสอบสวนมุมเฉียง 3/4 | modern, mystery, detective, interior, angle | `locations_88.png` |
| 176 | `ang_rooftop_low_sky` | `angles` | `eye`, `low`, `high`, `reverse` | ดาดฟ้าตึกมุมเงยฟ้ากว้าง | modern, city, angle, low, drama | `locations_88.png` |
| 177 | `ang_forest_canopy_low` | `angles` | `eye`, `reverse`, `3q_l`, `low` | ป่าลึกมุมเงยยอดไม้สูง | nature, forest, angle, low, horror | `locations_89.png` |
| 178 | `mapped_delta_seed_exchange` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · ยุ้งฉางข้าวไม้สักโบราณ / กระสอบข้าว | mapped, delta, court, stall, seed_exchange | `locations_89.png` |
| 179 | `mapped_delta_transplant_nursery` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · ต้นข้าว (แปลงนา) / ถังน้ำ | mapped, delta, rows, bed, transplant_nursery | `locations_90.png` |
| 180 | `mapped_delta_bund_lookout` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · ห้างนั่งยามบนต้นไม้ / หุ่นไล่กา | mapped, delta, bank, lookout, bund_lookout | `locations_90.png` |
| 181 | `mapped_delta_threshing_floor` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · กองฟาง / เกวียน | mapped, delta, yard, loft, threshing_floor | `locations_91.png` |
| 182 | `mapped_delta_pump_intake` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · ที่สูบน้ำมือโยก / ขดเชือก | mapped, delta, bank, gauge, pump_intake | `locations_91.png` |
| 183 | `mapped_delta_mill_delivery` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · กังหันน้ำไม้โรงสีข้าว / กระสอบข้าว | mapped, delta, yard, hoist, mill_delivery | `locations_92.png` |
| 184 | `mapped_delta_seedling_class` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · ศาลาไม้ / โต๊ะนักเรียน | mapped, delta, fork, forum, seedling_class | `locations_92.png` |
| 185 | `mapped_delta_harvest_kitchen` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · บ้านไม้ใต้ถุนสูง (ไฟเปิด) / เตาแก๊ส | mapped, delta, court, hearth, harvest_kitchen | `locations_93.png` |
| 186 | `mapped_delta_irrigator_rest` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · ต้นตาล / โอ่งน้ำ | mapped, delta, bank, shade, irrigator_rest | `locations_93.png` |
| 187 | `mapped_delta_ox_watering` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · บ่อน้ำ/หนองน้ำ / เกวียน | mapped, delta, fork, trough, ox_watering | `locations_94.png` |
| 188 | `mapped_delta_straw_weighing` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · กองฟาง / ตาชั่งทองเหลืองสองแขน | mapped, delta, bays, scale, straw_weighing | `locations_94.png` |
| 189 | `mapped_delta_field_mail` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · เสาไฟฟ้า สายไฟ / จักรยาน | mapped, delta, fork, gate, field_mail | `locations_95.png` |
| 190 | `mapped_delta_barn_audit` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · ยุ้งฉางข้าวไม้สักโบราณ / ลูกคิดไม้จีนโบราณ | mapped, delta, aisle, rack, barn_audit | `locations_95.png` |
| 191 | `mapped_delta_sickle_coop` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · เพิงไม้/กระท่อม / หีบไม้ | mapped, delta, bays, bench, sickle_coop | `locations_96.png` |
| 192 | `mapped_delta_paddy_watch` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · ห้างนั่งยามบนต้นไม้ / ตะเกียงน้ำมัน (ตะเกียงเจ้าพายุ) | mapped, delta, rows, lookout, paddy_watch | `locations_96.png` |
| 193 | `mapped_delta_sack_mending` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · บ้านไม้ใต้ถุนสูง (มืด) / ตะกร้าสาน | mapped, delta, aisle, bench, sack_mending | `locations_97.png` |
| 194 | `mapped_delta_dike_crossing` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · สะพานไม้ / ป้ายเตือน | mapped, delta, bank, gate, dike_crossing | `locations_97.png` |
| 195 | `mapped_delta_gleaners_shelter` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · ต้นจามจุรี (ร่มใหญ่) / กระติ๊บข้าวเหนียว | mapped, delta, fork, shade, gleaners_shelter | `locations_98.png` |
| 196 | `mapped_delta_winnowing_school` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ทุ่งนา · อาคารเรียน / ตะกร้าสาน | mapped, delta, yard, forum, winnowing_school | `locations_98.png` |
| 197 | `mapped_orchard_grafting_school` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · เรือนกระจกสวนพฤกษศาสตร์ / โต๊ะนักเรียน | mapped, orchard, bays, forum, grafting_school | `locations_99.png` |
| 198 | `mapped_orchard_jackfruit_pick` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · ต้นขนุน / ตะกร้าสาน | mapped, orchard, rows, bed, jackfruit_pick | `locations_99.png` |
| 199 | `mapped_orchard_coconut_drop` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · ต้นมะพร้าว / มะพร้าวน้ำหอมเสียบหลอด | mapped, orchard, rows, hoist, coconut_drop | `locations_100.png` |
| 200 | `mapped_orchard_banana_weighhouse` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · ต้นกล้วย / ตาชั่งทองเหลืองสองแขน | mapped, orchard, court, scale, banana_weighhouse | `locations_100.png` |
| 201 | `mapped_orchard_tamarind_drying` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · ต้นมะขาม (กิ่งยาว) / กระสอบเครื่องเทศเส้นทางสายไหม | mapped, orchard, yard, loft, tamarind_drying | `locations_101.png` |
| 202 | `mapped_orchard_lime_irrigator` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · ที่สูบน้ำมือโยก / โอ่งน้ำ | mapped, orchard, bank, gauge, lime_irrigator | `locations_101.png` |
| 203 | `mapped_orchard_orchard_dispatch` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · ที่ทำการไปรษณีย์ไทย / กระเป๋ากันความร้อนไรเดอร์ | mapped, orchard, yard, hoist, orchard_dispatch | `locations_102.png` |
| 204 | `mapped_orchard_fruit_auction` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · แผงลอยตลาด / ทุเรียนหมอนทองลูกใหญ่ | mapped, orchard, bays, forum, fruit_auction | `locations_102.png` |
| 205 | `mapped_orchard_preserve_kitchen` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · เรือนไทยหลังคาจั่วสูง / กระทะเหล็กผัดไฟลุก | mapped, orchard, aisle, hearth, preserve_kitchen | `locations_103.png` |
| 206 | `mapped_orchard_juice_press` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · ซุ้มกาแฟริมทางไม้ / สมูทตี้เบอร์รีปั่น | mapped, orchard, court, bench, juice_press | `locations_103.png` |
| 207 | `mapped_orchard_shade_trial` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · เรือนกระจกสวนพฤกษศาสตร์ / กระถางต้นมอนสเตอร่าคาเฟ่ | mapped, orchard, rows, bed, shade_trial | `locations_104.png` |
| 208 | `mapped_orchard_seed_vault` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · ยุ้งฉางข้าวไม้สักโบราณ / ตู้ไม้ | mapped, orchard, aisle, rack, seed_vault | `locations_104.png` |
| 209 | `mapped_orchard_fruit_cart_ford` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · ท่าน้ำ / เกวียน | mapped, orchard, bank, gate, fruit_cart_ford | `locations_105.png` |
| 210 | `mapped_orchard_pollinator_walk` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · พุ่มดอกไม้ / สมุดบันทึกเก่า | mapped, orchard, fork, lookout, pollinator_walk | `locations_105.png` |
| 211 | `mapped_orchard_orchard_tea` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · เรือนน้ำชาไม้ไผ่ริมสระ / กาน้ำชาดินเผาจีน | mapped, orchard, court, shade, orchard_tea | `locations_106.png` |
| 212 | `mapped_orchard_cider_store` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · เพิงไม้/กระท่อม / ถังไม้โอ๊คหมักไวน์ | mapped, orchard, bays, rack, cider_store | `locations_106.png` |
| 213 | `mapped_orchard_fallen_fruit_fork` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · ตอไม้ / ถังน้ำ | mapped, orchard, fork, bed, fallen_fruit_fork | `locations_107.png` |
| 214 | `mapped_orchard_orchard_delivery` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · ตึกแถว / รถกระบะ | mapped, orchard, bays, hoist, orchard_delivery | `locations_107.png` |
| 215 | `mapped_orchard_sapling_well` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สวนผลไม้ · บ่อน้ำหินกลางหมู่บ้านยุคกลาง / ถังไม้ตักน้ำบ่อโบราณ | mapped, orchard, bank, trough, sapling_well | `locations_108.png` |
| 216 | `mapped_estuary_trap_makers` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · เพิงไม้/กระท่อม / ไซดักปลาไม้ไผ่ไทย | mapped, estuary, bank, bench, trap_makers | `locations_108.png` |
| 217 | `mapped_estuary_net_drying` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · รั้วไม้ระแนงยาว / แห/ตาข่ายจับปลา | mapped, estuary, yard, loft, net_drying | `locations_109.png` |
| 218 | `mapped_estuary_shell_sorting` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · แผงลอยตลาด / เปลือกหอย — ชิ้นเดี่ยว | mapped, estuary, bays, rack, shell_sorting | `locations_109.png` |
| 219 | `mapped_estuary_tide_record` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · ท่าน้ำ / มาตรวัด — ชิ้นเดี่ยว | mapped, estuary, bank, gauge, tide_record | `locations_110.png` |
| 220 | `mapped_estuary_fish_smokehouse` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · บ้านไม้ใต้ถุนสูง (ไฟเปิด) / กองไฟ | mapped, estuary, aisle, hearth, fish_smokehouse | `locations_110.png` |
| 221 | `mapped_estuary_mangrove_survey` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · ต้นไทร/ต้นโพธิ์ใหญ่ (ผูกผ้า) / เข็มทิศเดินเรือโบราณ | mapped, estuary, fork, lookout, mangrove_survey | `locations_111.png` |
| 222 | `mapped_estuary_skiff_landing` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · ซุ้มท่าเรือค้าขายโบราณ / เรือไม้ | mapped, estuary, bank, hoist, skiff_landing | `locations_111.png` |
| 223 | `mapped_estuary_salt_pan` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · ห้างนา (ขนำ) / กระสอบเครื่องเทศเส้นทางสายไหม | mapped, estuary, rows, bed, salt_pan | `locations_112.png` |
| 224 | `mapped_estuary_fisher_auction` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · เรือนแพค้าขายตลาดน้ำโบราณ / ตาชั่งทองเหลืองสองแขน | mapped, estuary, court, scale, fisher_auction | `locations_112.png` |
| 225 | `mapped_estuary_shrimp_packing` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · อาคารโรงงานอุตสาหกรรมหลังคาฟันเลื่อย / ลังไม้สินค้าท่าเรือโบราณ | mapped, estuary, bays, hoist, shrimp_packing | `locations_113.png` |
| 226 | `mapped_estuary_reed_cutters` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · หญ้าสูง/กกริมน้ำ / ตะกร้าสาน | mapped, estuary, bank, bed, reed_cutters | `locations_113.png` |
| 227 | `mapped_estuary_lagoon_clinic` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · โรงพยาบาล / กล่องปฐมพยาบาลฉุกเฉิน | mapped, estuary, fork, shade, lagoon_clinic | `locations_114.png` |
| 228 | `mapped_estuary_water_sample` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · หอถังน้ำ / ถังน้ำ | mapped, estuary, bank, gauge, water_sample | `locations_114.png` |
| 229 | `mapped_estuary_reef_school` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · ศาลาไม้ / กิ่งปะการัง — ชิ้นเดี่ยว | mapped, estuary, court, forum, reef_school | `locations_115.png` |
| 230 | `mapped_estuary_mudflat_hide` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · ห้างนั่งยามบนต้นไม้ / กล้องส่องทางไกลทองเหลือง | mapped, estuary, fork, lookout, mudflat_hide | `locations_115.png` |
| 231 | `mapped_estuary_tide_bell` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · หอระฆังวัดสมัยใหม่ / ระฆังทองเหลืองวัดเก่า | mapped, estuary, bank, gate, tide_bell | `locations_116.png` |
| 232 | `mapped_estuary_oyster_pens` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · ท่าน้ำ / ขดเชือก | mapped, estuary, rows, bed, oyster_pens | `locations_116.png` |
| 233 | `mapped_estuary_estuary_larder` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · บ้านไม้ใต้ถุนสูง (มืด) / หม้อข้าว (เตาถ่าน) | mapped, estuary, aisle, rack, estuary_larder | `locations_117.png` |
| 234 | `mapped_estuary_fishpond_aerator` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ปากน้ำ · บ่อน้ำ/หนองน้ำ / แบตเตอรี่พลังงานสุริยะ | mapped, estuary, bank, gauge, fishpond_aerator | `locations_117.png` |
| 235 | `mapped_port_anchor_smith` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ปั้นจั่นไม้ต่อเรือโบราณ / สมอเรือเหล็กขนาดใหญ่ | mapped, port, yard, bench, anchor_smith | `locations_118.png` |
| 236 | `mapped_port_pilot_transfer` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ประภาคารริมทะเลแถบแดงขาว / เข็มทิศเดินเรือโบราณ | mapped, port, bank, gate, pilot_transfer | `locations_118.png` |
| 237 | `mapped_port_manifest_gate` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ป้อมยามหมู่บ้านจัดสรร / สมุดบัญชีลับคราบเก่า | mapped, port, aisle, gate, manifest_gate | `locations_119.png` |
| 238 | `mapped_port_ropewalk` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ซุ้มท่าเรือค้าขายโบราณ / ขดเชือก | mapped, port, rows, loft, ropewalk | `locations_119.png` |
| 239 | `mapped_port_container_seal` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · กองตู้คอนเทนเนอร์สีฟ้าแดง / แม่กุญแจ | mapped, port, bays, bench, container_seal | `locations_120.png` |
| 240 | `mapped_port_ferry_ticket` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ศาลาท่าน้ำเรือด่วนเจ้าพระยา / ตู้ขายตั๋วรถไฟฟ้า BTS | mapped, port, court, queue, ferry_ticket | `locations_120.png` |
| 241 | `mapped_port_slipway` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ปั้นจั่นไม้ต่อเรือโบราณ / เรือไม้ | mapped, port, bank, hoist, slipway | `locations_121.png` |
| 242 | `mapped_port_chandlers_row` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ตึกแถว / โคมรถม้าวิกตอเรีย | mapped, port, aisle, rack, chandlers_row | `locations_121.png` |
| 243 | `mapped_port_cruise_baggage` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · เรือสำราญขนาดใหญ่สีขาว / กระเป๋าเดินทางล้อลากสีฟ้า | mapped, port, bays, hoist, cruise_baggage | `locations_122.png` |
| 244 | `mapped_port_harbor_post` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ที่ทำการไปรษณีย์ไทย / กระเป๋ากันความร้อนไรเดอร์ | mapped, port, fork, gate, harbor_post | `locations_122.png` |
| 245 | `mapped_port_beacon_battery` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ประภาคารริมทะเลแถบแดงขาว / แบตเตอรี่พลังงานสุริยะ | mapped, port, yard, bench, beacon_battery | `locations_123.png` |
| 246 | `mapped_port_sail_loft` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ราวตากผ้า / ม้วนผ้าไหมไทยลายทอง | mapped, port, rows, loft, sail_loft | `locations_123.png` |
| 247 | `mapped_port_wreck_salvage` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ซากเรืออับปางผุพัง / โซ่ห้อย | mapped, port, bank, hoist, wreck_salvage | `locations_124.png` |
| 248 | `mapped_port_quay_first_aid` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · หอไลฟ์การ์ดไม้ริมชายหาด / กล่องปฐมพยาบาลฉุกเฉิน | mapped, port, court, shade, quay_first_aid | `locations_124.png` |
| 249 | `mapped_port_marina_supply` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · เรือยอชต์หรูใบขาว / โอ่งน้ำ | mapped, port, bank, rack, marina_supply | `locations_125.png` |
| 250 | `mapped_port_freight_scale` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · เรือบรรทุกสินค้าเดินสมุทร / ตาชั่งทองเหลืองสองแขน | mapped, port, bays, scale, freight_scale | `locations_125.png` |
| 251 | `mapped_port_harbor_customs` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ป้อมตำรวจจราจรสี่แยก / กระเป๋าเอกสารนักสืบหนังน้ำตาล | mapped, port, aisle, queue, harbor_customs | `locations_126.png` |
| 252 | `mapped_port_quay_shuttle` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · ป้ายรถเมล์ / กระเป๋าเดินทาง | mapped, port, fork, queue, quay_shuttle | `locations_126.png` |
| 253 | `mapped_port_foghorn_watch` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตท่าเรือ · เสาสัญญาณวิทยุและโทรทัศน์ / วิทยุสื่อสารวอล์กกี้ทอล์กกี้ | mapped, port, yard, lookout, foghorn_watch | `locations_127.png` |
| 254 | `mapped_rail_parcel_platform` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · โรงจอดหัวรถจักรไอน้ำ / กล่องกระดาษ | mapped, rail, bays, hoist, parcel_platform | `locations_127.png` |
| 255 | `mapped_rail_signal_school` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · ซุ้มทางเข้า — ชานชาลารถไฟ / สัญญาณราง — ชิ้นเดี่ยว | mapped, rail, yard, forum, signal_school | `locations_128.png` |
| 256 | `mapped_rail_station_clock` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · หอนาฬิกากลางเมือง / นาฬิกาพกทองคำสายโซ่ | mapped, rail, court, lookout, station_clock | `locations_128.png` |
| 257 | `mapped_rail_crossing_lodge` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · ป้อมยามหมู่บ้านจัดสรร / โคมกระดาษ | mapped, rail, fork, gate, crossing_lodge | `locations_129.png` |
| 258 | `mapped_rail_lost_luggage` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · เคาน์เตอร์ — ชานชาลารถไฟ / กระเป๋าเดินทางล้อลากสีเหลือง | mapped, rail, aisle, rack, lost_luggage | `locations_129.png` |
| 259 | `mapped_rail_tram_interchange` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · ตอม่อและรางรถไฟฟ้า BTS / ตู้ขายตั๋วรถไฟฟ้า BTS | mapped, rail, fork, gate, tram_interchange | `locations_130.png` |
| 260 | `mapped_rail_water_stop` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · หอถังน้ำประปาทรงแชมเปญ / ถังไม้ตักน้ำบ่อโบราณ | mapped, rail, bank, gauge, water_stop | `locations_130.png` |
| 261 | `mapped_rail_wagon_repair` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · อาคารโรงงานอุตสาหกรรมหลังคาฟันเลื่อย / ทั่งตีเหล็กช่างโบราณ | mapped, rail, yard, bench, wagon_repair | `locations_131.png` |
| 262 | `mapped_rail_railway_canteen` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · รถเข็นก๋วยเตี๋ยว / กล่องข้าวเบนโตะ | mapped, rail, court, hearth, railway_canteen | `locations_131.png` |
| 263 | `mapped_rail_sleepers_store` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · กองฟืน / ลังไม้สินค้าท่าเรือโบราณ | mapped, rail, rows, rack, sleepers_store | `locations_132.png` |
| 264 | `mapped_rail_station_bikes` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · อาคารสถานีรถไฟชานเมือง / จักรยาน | mapped, rail, bays, rack, station_bikes | `locations_132.png` |
| 265 | `mapped_rail_porters_rest` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · ป้ายรถเมล์หลังคาโค้ง / กระเป๋าเดินทางล้อลากสีฟ้า | mapped, rail, aisle, shade, porters_rest | `locations_133.png` |
| 266 | `mapped_rail_survey_siding` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · กระดานข่าว — ชานชาลารถไฟ / เข็มทิศเดินเรือโบราณ | mapped, rail, yard, lookout, survey_siding | `locations_133.png` |
| 267 | `mapped_rail_rail_mail` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · ที่ทำการไปรษณีย์ไทย / กระเป๋ากันความร้อนไรเดอร์ | mapped, rail, bays, hoist, rail_mail | `locations_134.png` |
| 268 | `mapped_rail_viaduct_inspection` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · สะพานลอยคนข้ามเมือง / โดรนถ่ายภาพสี่ใบพัด | mapped, rail, bank, lookout, viaduct_inspection | `locations_134.png` |
| 269 | `mapped_rail_heritage_ticket` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · โรงจอดหัวรถจักรไอน้ำ / ตั๋วโดยสาร — ชิ้นเดี่ยว | mapped, rail, aisle, queue, heritage_ticket | `locations_135.png` |
| 270 | `mapped_rail_commuter_steps` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · ทางเชื่อมสกายวอล์กกระจก / สกู๊ตเตอร์ไฟฟ้าพับได้ | mapped, rail, fork, gate, commuter_steps | `locations_135.png` |
| 271 | `mapped_rail_station_flower_court` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · ต้นลีลาวดี / พวงมาลัย | mapped, rail, court, shade, station_flower_court | `locations_136.png` |
| 272 | `mapped_rail_rail_dispatch` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านรถไฟ · เครื่องบริการ — ชานชาลารถไฟ / วิทยุตำรวจสายตรวจ | mapped, rail, bays, bench, rail_dispatch | `locations_136.png` |
| 273 | `mapped_campus_botany_practicum` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · เรือนกระจกสวนพฤกษศาสตร์ / สมุดบันทึกเก่า | mapped, campus, rows, bed, botany_practicum | `locations_137.png` |
| 274 | `mapped_campus_sports_muster` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · โดมสนามกีฬาขนาดใหญ่ / ถ้วยรางวัลแชมป์สีทอง | mapped, campus, court, forum, sports_muster | `locations_137.png` |
| 275 | `mapped_campus_astronomy_line` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · ท้องฟ้าจำลองโดมขาว / เครื่องวัดดาวแอสโทรแลบ | mapped, campus, fork, lookout, astronomy_line | `locations_138.png` |
| 276 | `mapped_campus_student_post` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · ที่ทำการไปรษณีย์ไทย / จดหมาย | mapped, campus, bays, rack, student_post | `locations_138.png` |
| 277 | `mapped_campus_chemistry_muster` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · หอประชุมมหาวิทยาลัย / ถังดับเพลิงสีแดง | mapped, campus, yard, forum, chemistry_muster | `locations_139.png` |
| 278 | `mapped_campus_dorm_laundry` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · ตึกหอพักนักศึกษา / เครื่องซักผ้าฝาหน้า | mapped, campus, rows, loft, dorm_laundry | `locations_139.png` |
| 279 | `mapped_campus_reading_garden` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · ต้นจามจุรี (ร่มใหญ่) / หนังสือ | mapped, campus, court, shade, reading_garden | `locations_140.png` |
| 280 | `mapped_campus_canteen_return` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · แผงลอยตลาด / จานกับข้าว | mapped, campus, aisle, rack, canteen_return | `locations_140.png` |
| 281 | `mapped_campus_robotics_demo` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · อาคารเรียน / โดรนถ่ายภาพสี่ใบพัด | mapped, campus, bays, forum, robotics_demo | `locations_141.png` |
| 282 | `mapped_campus_school_radio` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · เสาสัญญาณวิทยุและโทรทัศน์ / ไมโครโฟนคอนเดนเซอร์พอดแคสต์ | mapped, campus, yard, bench, school_radio | `locations_141.png` |
| 283 | `mapped_campus_ceremony_gate` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · ประตูรั้วโรงเรียนมัธยม / พานดอกไม้ธูปเทียน | mapped, campus, fork, gate, ceremony_gate | `locations_142.png` |
| 284 | `mapped_campus_student_clinic` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · โรงพยาบาล / เสาน้ำเกลือ | mapped, campus, court, shade, student_clinic | `locations_142.png` |
| 285 | `mapped_campus_art_foundry` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · อาคารโรงงานอุตสาหกรรมหลังคาฟันเลื่อย / โถเบญจรงค์ลายไทย | mapped, campus, yard, bench, art_foundry | `locations_143.png` |
| 286 | `mapped_campus_mapping_class` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · สะพานไม้ / เข็มทิศเดินเรือโบราณ | mapped, campus, bank, lookout, mapping_class | `locations_143.png` |
| 287 | `mapped_campus_campus_cycle_stop` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · ซุ้มประตูสวนสาธารณะ / จักรยาน | mapped, campus, fork, gate, campus_cycle_stop | `locations_144.png` |
| 288 | `mapped_campus_rehearsal_arcade` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · ศาลาไม้ / กลองยาวไทยพวงมาลัย | mapped, campus, aisle, forum, rehearsal_arcade | `locations_144.png` |
| 289 | `mapped_campus_campus_debate` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · ซุ้มประตูชัยกลางวงเวียน / กระดานดำ | mapped, campus, court, forum, campus_debate | `locations_145.png` |
| 290 | `mapped_campus_exam_queue` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · หอประชุมมหาวิทยาลัย / โต๊ะนักเรียน | mapped, campus, aisle, queue, exam_queue | `locations_145.png` |
| 291 | `mapped_campus_school_seed_library` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตการศึกษา · ต้นมะขาม (กิ่งยาว) / ตะกร้าสาน | mapped, campus, rows, rack, school_seed_library | `locations_146.png` |
| 292 | `mapped_fair_wheel_queue` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ชิงช้าสวรรค์งานวัดหมุนได้ / ตู้ขายตั๋วรถไฟฟ้า BTS | mapped, fair, aisle, queue, wheel_queue | `locations_146.png` |
| 293 | `mapped_fair_float_launch` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ท่าน้ำ / กระทงใบตองจุดธูปเทียน | mapped, fair, bank, hoist, float_launch | `locations_147.png` |
| 294 | `mapped_fair_ribbon_dance` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ศาลาการเปรียญหลังคาทอง / พัดรำ — คลี่ | mapped, fair, court, forum, ribbon_dance | `locations_147.png` |
| 295 | `mapped_fair_lantern_rows` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ต้นลีลาวดี / โคมกระดาษ | mapped, fair, rows, loft, lantern_rows | `locations_148.png` |
| 296 | `mapped_fair_prize_pickup` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · หน้าร้านเกมอาเขตไฟนีออน / ตู้คีบตุ๊กตาไฟสีชมพู | mapped, fair, bays, queue, prize_pickup | `locations_148.png` |
| 297 | `mapped_fair_puppet_call` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · เวทีคอนเสิร์ตกลางแจ้งโครงเหล็ก / ตุ๊กตากุมารทอง (บนหิ้ง) | mapped, fair, yard, forum, puppet_call | `locations_149.png` |
| 298 | `mapped_fair_garland_lane` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · แผงลอยตลาด / พวงมาลัย | mapped, fair, aisle, stall, garland_lane | `locations_149.png` |
| 299 | `mapped_fair_bell_procession` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · หอระฆังวัดสมัยใหม่ / ระฆังทองเหลืองวัดเก่า | mapped, fair, fork, gate, bell_procession | `locations_150.png` |
| 300 | `mapped_fair_fair_first_aid` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · เต็นท์แคมป์ / กล่องปฐมพยาบาลฉุกเฉิน | mapped, fair, bays, shade, fair_first_aid | `locations_150.png` |
| 301 | `mapped_fair_charity_count` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · โบสถ์/วิหาร / กระปุกออมสินสีชมพู | mapped, fair, court, scale, charity_count | `locations_151.png` |
| 302 | `mapped_fair_shadow_screen` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ป้ายบิลบอร์ดขนาดใหญ่ริมทางด่วน / ตะเกียงน้ำมัน (ตะเกียงเจ้าพายุ) | mapped, fair, yard, forum, shadow_screen | `locations_151.png` |
| 303 | `mapped_fair_rice_offerings` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ศาลาไม้ / บาตรพระสีดำพร้อมฝา | mapped, fair, rows, rack, rice_offerings | `locations_152.png` |
| 304 | `mapped_fair_merit_gate` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ซุ้มประตูชัยกลางวงเวียน / พานบายศรีเครื่องบูชาไทย | mapped, fair, fork, gate, merit_gate | `locations_152.png` |
| 305 | `mapped_fair_fire_watch` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ที่สูบน้ำมือโยก / ถังดับเพลิงสีแดง | mapped, fair, bank, lookout, fire_watch | `locations_153.png` |
| 306 | `mapped_fair_token_booth` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ป้อมยามหมู่บ้านจัดสรร / เหรียญทอง/สมบัติ | mapped, fair, bays, queue, token_booth | `locations_153.png` |
| 307 | `mapped_fair_family_portrait` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ศาลาหกเหลี่ยมกลางสวน / ตู้ถ่ายรูปสติกเกอร์ | mapped, fair, court, forum, family_portrait | `locations_154.png` |
| 308 | `mapped_fair_fair_shuttle` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ป้ายรถเมล์ / รถตุ๊กตุ๊ก | mapped, fair, fork, queue, fair_shuttle | `locations_154.png` |
| 309 | `mapped_fair_wish_tree` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ต้นไทร/ต้นโพธิ์ใหญ่ (ผูกผ้า) / สายสิญจน์ (วง) | mapped, fair, rows, bed, wish_tree | `locations_155.png` |
| 310 | `mapped_fair_food_vouchers` | `mapped` | `eye`, `reverse`, `side_track`, `high` | งานวัด · ซุ้มฟู้ดทรักตลาดนัด / ลอตเตอรี่ | mapped, fair, aisle, queue, food_vouchers | `locations_155.png` |
| 311 | `mapped_food_mortar_corner` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · แผงลอยตลาด / ครกสากตำส้มตำ | mapped, food, court, bench, mortar_corner | `locations_156.png` |
| 312 | `mapped_food_river_noodles` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · เรือนแพค้าขายตลาดน้ำโบราณ / ชามก๋วยเตี๋ยวเรือ | mapped, food, bank, stall, river_noodles | `locations_156.png` |
| 313 | `mapped_food_steamer_alley` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · ตึกแถว / เข่งติ่มซำร้อนๆ | mapped, food, aisle, loft, steamer_alley | `locations_157.png` |
| 314 | `mapped_food_coffee_roaster` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · ซุ้มกาแฟริมทางไม้ / เครื่องชงกาแฟเอสเพรสโซ | mapped, food, yard, hearth, coffee_roaster | `locations_157.png` |
| 315 | `mapped_food_bread_delivery` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · หน้าร้านเบเกอรี่กันสาดชมพู / ถาดครัวซองต์อบใหม่ | mapped, food, bays, hoist, bread_delivery | `locations_158.png` |
| 316 | `mapped_food_coconut_ice` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · ต้นมะพร้าว / ถ้วยไอศกรีมซันเดย์ | mapped, food, court, stall, coconut_ice | `locations_158.png` |
| 317 | `mapped_food_sticky_rice_rows` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · ต้นมะม่วง / ข้าวเหนียวมะม่วงสุก | mapped, food, rows, rack, sticky_rice_rows | `locations_159.png` |
| 318 | `mapped_food_wok_demonstration` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · ซุ้มฟู้ดทรักตลาดนัด / กระทะเหล็กผัดไฟลุก | mapped, food, yard, forum, wok_demonstration | `locations_159.png` |
| 319 | `mapped_food_tea_exchange` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · เรือนน้ำชาไม้ไผ่ริมสระ / ชาเขียวมัทฉะเย็น | mapped, food, fork, stall, tea_exchange | `locations_160.png` |
| 320 | `mapped_food_spice_wholesale` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · ซุ้มแผงผ้าตลาดยุคกลาง / กระสอบเครื่องเทศเส้นทางสายไหม | mapped, food, bays, scale, spice_wholesale | `locations_160.png` |
| 321 | `mapped_food_fish_grill` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · ท่าน้ำ / กองไฟ | mapped, food, bank, hearth, fish_grill | `locations_161.png` |
| 322 | `mapped_food_lunchbox_lane` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · หน้าร้านสะดวกซื้อ 24 ชม. / กล่องข้าวเบนโตะ | mapped, food, aisle, queue, lunchbox_lane | `locations_161.png` |
| 323 | `mapped_food_noodle_workshop` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · หน้าร้านราเมนญี่ปุ่นโคมแดง / ชามราเมนร้อนๆ ตะเกียบ | mapped, food, rows, forum, noodle_workshop | `locations_162.png` |
| 324 | `mapped_food_birthday_pickup` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · หน้าร้านเบเกอรี่กันสาดชมพู / เค้กวันเกิดปักเทียนสามเล่ม | mapped, food, bays, queue, birthday_pickup | `locations_162.png` |
| 325 | `mapped_food_hotpot_court` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · ศาลาไม้ / หม้อชาบูสุกี้เดือด | mapped, food, court, hearth, hotpot_court | `locations_163.png` |
| 326 | `mapped_food_barbecue_shelter` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · เต็นท์แคมป์ / กระทะหมูกระทะร้อนๆ | mapped, food, yard, shade, barbecue_shelter | `locations_163.png` |
| 327 | `mapped_food_night_tea_fork` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · หน้าร้านคาเฟ่มินิมอลกันสาด / ชาไทยเย็นสีส้มสด | mapped, food, fork, stall, night_tea_fork | `locations_164.png` |
| 328 | `mapped_food_boat_curry_steps` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · บ้านไม้ใต้ถุนสูง (ไฟเปิด) / ชามต้มยำกุ้งน้ำข้น | mapped, food, bank, hearth, boat_curry_steps | `locations_164.png` |
| 329 | `mapped_food_fruit_soda_line` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ตลาดอาหาร · ซุ้มกาแฟริมทางไม้ / ชานมไข่มุกแก้วใหญ่ | mapped, food, aisle, queue, fruit_soda_line | `locations_165.png` |
| 330 | `mapped_craft_potters_court` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · เพิงไม้/กระท่อม / แจกันสังคโลกสุโขทัย | mapped, craft, court, bench, potters_court | `locations_165.png` |
| 331 | `mapped_craft_weavers_lane` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · ซุ้มประตูตลาดเส้นทางสายไหม / กงปั่นด้ายโบราณ | mapped, craft, rows, loft, weavers_lane | `locations_166.png` |
| 332 | `mapped_craft_type_foundry` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · โต๊ะปฏิบัติงาน — โรงพิมพ์ชุมชน / แม่พิมพ์ตัวอักษรไม้โบราณ | mapped, craft, bays, bench, type_foundry | `locations_166.png` |
| 333 | `mapped_craft_bell_casting` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · หอระฆังวัดสมัยใหม่ / ระฆังทองเหลืองวัดเก่า | mapped, craft, yard, hearth, bell_casting | `locations_167.png` |
| 334 | `mapped_craft_bookbinders_walk` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · หน้าร้านหนังสืออิสระ / สมุดข่อยพับโบราณไทย | mapped, craft, aisle, rack, bookbinders_walk | `locations_167.png` |
| 335 | `mapped_craft_paper_wash` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · ที่สูบน้ำมือโยก / ถังน้ำ | mapped, craft, bank, trough, paper_wash | `locations_168.png` |
| 336 | `mapped_craft_mask_carvers` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · ศาลาไม้ / หัวโขนยักษ์ปิดทอง | mapped, craft, court, bench, mask_carvers | `locations_168.png` |
| 337 | `mapped_craft_ink_merchants` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · เครื่องบริการ — โรงพิมพ์ชุมชน / ขวดหมึกปากกาขนนก | mapped, craft, fork, stall, ink_merchants | `locations_169.png` |
| 338 | `mapped_craft_silk_dryers` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · ราวตากผ้า / ม้วนผ้าไหมไทยลายทอง | mapped, craft, rows, loft, silk_dryers | `locations_169.png` |
| 339 | `mapped_craft_basket_exchange` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · แผงลอยตลาด / ตะกร้าสาน | mapped, craft, bays, stall, basket_exchange | `locations_170.png` |
| 340 | `mapped_craft_lantern_shop` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · เรือนไทยหลังคาจั่วสูง / โคมกระดาษ | mapped, craft, aisle, stall, lantern_shop | `locations_170.png` |
| 341 | `mapped_craft_boat_carvers` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · กองฟืน / เรือไม้ | mapped, craft, bank, hoist, boat_carvers | `locations_171.png` |
| 342 | `mapped_craft_anvil_yard` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · อาคารโรงงานอุตสาหกรรมหลังคาฟันเลื่อย / ทั่งตีเหล็กช่างโบราณ | mapped, craft, yard, hearth, anvil_yard | `locations_171.png` |
| 343 | `mapped_craft_woodblock_press` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · เคาน์เตอร์ — โรงพิมพ์ชุมชน / ลูกกลิ้งหมึก — ชิ้นเดี่ยว | mapped, craft, aisle, bench, woodblock_press | `locations_172.png` |
| 344 | `mapped_craft_instrument_repair` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · โต๊ะปฏิบัติงาน — โรงละคร / ขิมไทยเครื่องสายโบราณ | mapped, craft, court, bench, instrument_repair | `locations_172.png` |
| 345 | `mapped_craft_clock_repair` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · หอนาฬิกากลางเมือง / กล่องเฟืองจักรกลไอน้ำ | mapped, craft, bays, bench, clock_repair | `locations_173.png` |
| 346 | `mapped_craft_stone_lettering` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · ซากกำแพงเก่า / ศิลาจารึกอักษรเฮียโรกลิฟิก | mapped, craft, yard, bench, stone_lettering | `locations_173.png` |
| 347 | `mapped_craft_reed_mat_rows` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · หญ้าสูง/กกริมน้ำ / ที่นอนปิกนิก/ฟูกบนพื้น | mapped, craft, rows, loft, reed_mat_rows | `locations_174.png` |
| 348 | `mapped_craft_kiln_fuel_fork` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านช่าง · กองฟืน / กองไฟ | mapped, craft, fork, hoist, kiln_fuel_fork | `locations_174.png` |
| 349 | `mapped_heritage_sema_survey` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · โบสถ์/วิหาร / สมุดบันทึกเก่า | mapped, heritage, rows, lookout, sema_survey | `locations_175.png` |
| 350 | `mapped_heritage_reliquary_gate` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · เจดีย์ / พระเครื่อง/ตะกรุด | mapped, heritage, fork, gate, reliquary_gate | `locations_175.png` |
| 351 | `mapped_heritage_fresco_copyists` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · ศาลเจ้าร้างปกคลุมเถาวัลย์ / ขวดหมึกปากกาขนนก | mapped, heritage, aisle, bench, fresco_copyists | `locations_176.png` |
| 352 | `mapped_heritage_bell_archive` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · หอกลองและหอระฆังจีน / ระฆังทองเหลืองวัดเก่า | mapped, heritage, court, rack, bell_archive | `locations_176.png` |
| 353 | `mapped_heritage_royal_barge` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · ซุ้มท่าเรือค้าขายโบราณ / ฉัตรทองเก้าชั้นโบราณ | mapped, heritage, bank, hoist, royal_barge | `locations_177.png` |
| 354 | `mapped_heritage_excavation_grid` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · ซากกำแพงเก่า / พลั่ว/จอบ | mapped, heritage, rows, bed, excavation_grid | `locations_177.png` |
| 355 | `mapped_heritage_pottery_register` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · เคาน์เตอร์ — หอจัดแสดง / ไหดินเผากรีกโบราณ | mapped, heritage, bays, rack, pottery_register | `locations_178.png` |
| 356 | `mapped_heritage_fossil_cleaning` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · โต๊ะปฏิบัติงาน — หอจัดแสดง / รอยกระดูก — ชิ้นเดี่ยว | mapped, heritage, yard, bench, fossil_cleaning | `locations_178.png` |
| 357 | `mapped_heritage_scriptorium` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · หอสมุดโบราณเสาหิน / สมุดข่อยพับโบราณไทย | mapped, heritage, aisle, bench, scriptorium | `locations_179.png` |
| 358 | `mapped_heritage_sundial_plaza` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · หอดูดาวทองเหลืองโบราณ / เครื่องวัดดาวแอสโทรแลบ | mapped, heritage, court, forum, sundial_plaza | `locations_179.png` |
| 359 | `mapped_heritage_ceremonial_well` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · บ่อน้ำหินกลางหมู่บ้านยุคกลาง / พานดอกไม้ธูปเทียน | mapped, heritage, bank, trough, ceremonial_well | `locations_180.png` |
| 360 | `mapped_heritage_inscription_fork` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · ศิลาจารึกรูนไวกิ้ง / ม้วนราชโองการประทับครั่งแดง | mapped, heritage, fork, gate, inscription_fork | `locations_180.png` |
| 361 | `mapped_heritage_jade_inventory` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · ตู้กระจก — หอจัดแสดง / ตราหยกจักรพรรดิ | mapped, heritage, bays, rack, jade_inventory | `locations_181.png` |
| 362 | `mapped_heritage_old_court_music` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · เรือนฮันอกเกาหลีโบราณ / พิณผีผาจีนโบราณ | mapped, heritage, court, forum, old_court_music | `locations_181.png` |
| 363 | `mapped_heritage_palm_leaf_drying` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · ต้นตาล / สมุดข่อยพับโบราณไทย | mapped, heritage, rows, loft, palm_leaf_drying | `locations_182.png` |
| 364 | `mapped_heritage_stone_boatyard` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · สะพานไม้ / สมอเรือเหล็กขนาดใหญ่ | mapped, heritage, bank, hoist, stone_boatyard | `locations_182.png` |
| 365 | `mapped_heritage_arch_restoration` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · ประตูชัยโรมันหินอ่อน / ลังไม้สินค้าท่าเรือโบราณ | mapped, heritage, yard, bench, arch_restoration | `locations_183.png` |
| 366 | `mapped_heritage_silk_caravan` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · ซุ้มประตูตลาดเส้นทางสายไหม / ม้วนผ้าไหมไทยลายทอง | mapped, heritage, fork, stall, silk_caravan | `locations_183.png` |
| 367 | `mapped_heritage_shrine_conservation` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตโบราณสถาน · ปราสาทหินขอมโบราณ / โถเบญจรงค์ลายไทย | mapped, heritage, aisle, bench, shrine_conservation | `locations_184.png` |
| 368 | `mapped_civic_clinic_triage` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · อาคารโรงพยาบาลทันสมัยกากบาทแดง / เตียงคนไข้ | mapped, civic, bays, shade, clinic_triage | `locations_184.png` |
| 369 | `mapped_civic_fire_drill` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · สถานีดับเพลิงประตูแดง / ถังดับเพลิงสีแดง | mapped, civic, yard, forum, fire_drill | `locations_185.png` |
| 370 | `mapped_civic_postal_sort` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · ที่ทำการไปรษณีย์ไทย / กระเป๋ากันความร้อนไรเดอร์ | mapped, civic, rows, rack, postal_sort | `locations_185.png` |
| 371 | `mapped_civic_court_petition` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · อาคารศาลยุติธรรม / แฟ้มคดีลับตราประทับแดง | mapped, civic, aisle, queue, court_petition | `locations_186.png` |
| 372 | `mapped_civic_cashpoint_queue` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · อาคารธนาคารเสาใหญ่ / ตู้เอทีเอ็มกดเงิน | mapped, civic, aisle, queue, cashpoint_queue | `locations_186.png` |
| 373 | `mapped_civic_community_notice` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · ป้ายบิลบอร์ดขนาดใหญ่ริมทางด่วน / บอร์ดเบาะแสโยงด้ายแดง | mapped, civic, fork, forum, community_notice | `locations_187.png` |
| 374 | `mapped_civic_public_fountain` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · น้ำพุกลางลานสาธารณะ / ตู้กดน้ำร้อนน้ำเย็น | mapped, civic, court, trough, public_fountain | `locations_187.png` |
| 375 | `mapped_civic_flood_relief` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · ศาลาท่าน้ำเรือด่วนเจ้าพระยา / กระสอบข้าว | mapped, civic, bank, hoist, flood_relief | `locations_188.png` |
| 376 | `mapped_civic_street_cleaners` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · ป้อมยามหมู่บ้านจัดสรร / ไม้กวาด | mapped, civic, yard, rack, street_cleaners | `locations_188.png` |
| 377 | `mapped_civic_bike_registry` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · ป้อมตำรวจจราจรสี่แยก / จักรยาน | mapped, civic, bays, queue, bike_registry | `locations_189.png` |
| 378 | `mapped_civic_park_fitness` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · ซุ้มประตูสวนสาธารณะ / แท่นวางดัมเบลยกน้ำหนัก | mapped, civic, court, forum, park_fitness | `locations_189.png` |
| 379 | `mapped_civic_blood_drive` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · เต็นท์แคมป์ / เสาน้ำเกลือ | mapped, civic, bays, shade, blood_drive | `locations_190.png` |
| 380 | `mapped_civic_mobile_library` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · ป้ายรถเมล์ / หนังสือ | mapped, civic, fork, stall, mobile_library | `locations_190.png` |
| 381 | `mapped_civic_street_light_store` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · เสาไฟฟ้า สายไฟ / โคมรถม้าวิกตอเรีย | mapped, civic, rows, rack, street_light_store | `locations_191.png` |
| 382 | `mapped_civic_waterworks_bank` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · หอถังน้ำประปาทรงแชมเปญ / บ่อน้ำ | mapped, civic, bank, gauge, waterworks_bank | `locations_191.png` |
| 383 | `mapped_civic_civic_ballot` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · หอประชุมมหาวิทยาลัย / หีบไม้ | mapped, civic, court, queue, civic_ballot | `locations_192.png` |
| 384 | `mapped_civic_bus_pass_office` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · ป้ายรถเมล์หลังคาโค้ง / ตู้ขายตั๋วรถไฟฟ้า BTS | mapped, civic, aisle, queue, bus_pass_office | `locations_192.png` |
| 385 | `mapped_civic_solar_charging` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · สถานีชาร์จรถไฟฟ้า EV / สกู๊ตเตอร์ไฟฟ้าพับได้ | mapped, civic, rows, rack, solar_charging | `locations_193.png` |
| 386 | `mapped_civic_recycling_weighyard` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ศูนย์ชุมชน · อาคารโรงงานอุตสาหกรรมหลังคาฟันเลื่อย / ตาชั่งทองเหลืองสองแขน | mapped, civic, yard, scale, recycling_weighyard | `locations_193.png` |
| 387 | `mapped_upland_ridge_lookout` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · หน้าผา / กล้องส่องทางไกลทองเหลือง | mapped, upland, fork, lookout, ridge_lookout | `locations_194.png` |
| 388 | `mapped_upland_stream_gauge` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · ลำธาร / มาตรวัด — ชิ้นเดี่ยว | mapped, upland, bank, gauge, stream_gauge | `locations_194.png` |
| 389 | `mapped_upland_ranger_checkin` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · บ้านพักรีสอร์ตไม้สามเหลี่ยม / สมุดบันทึกเก่า | mapped, upland, bays, gate, ranger_checkin | `locations_195.png` |
| 390 | `mapped_upland_fern_transect` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · เฟิร์น / แว่นขยายนักสืบกรอบทองเหลือง | mapped, upland, rows, bed, fern_transect | `locations_195.png` |
| 391 | `mapped_upland_camp_cookhouse` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · เต็นท์แคมป์ / หม้อข้าว (เตาถ่าน) | mapped, upland, court, hearth, camp_cookhouse | `locations_196.png` |
| 392 | `mapped_upland_trail_bivouac` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · หินใหญ่มีตะไคร่ / ที่นอนปิกนิก/ฟูกบนพื้น | mapped, upland, yard, shade, trail_bivouac | `locations_196.png` |
| 393 | `mapped_upland_rope_bridge` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · สะพานไม้มีหลังคายุคเก่า / ขดเชือก | mapped, upland, bank, gate, rope_bridge | `locations_197.png` |
| 394 | `mapped_upland_pine_seed_rows` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · ต้นสน / ตะกร้าสาน | mapped, upland, rows, bed, pine_seed_rows | `locations_197.png` |
| 395 | `mapped_upland_survey_cairn` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · หินก้อนเล็ก / เข็มทิศเดินเรือโบราณ | mapped, upland, fork, lookout, survey_cairn | `locations_198.png` |
| 396 | `mapped_upland_weather_mast` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · เสาสัญญาณวิทยุและโทรทัศน์ / ถุงลมบอกทิศ — ชิ้นเดี่ยว | mapped, upland, yard, gauge, weather_mast | `locations_198.png` |
| 397 | `mapped_upland_tea_pickers` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · เรือนน้ำชาไม้ไผ่ริมสระ / กาน้ำชาดินเผาจีน | mapped, upland, court, shade, tea_pickers | `locations_199.png` |
| 398 | `mapped_upland_cabin_supplies` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · กองฟืน / ตะเกียงน้ำมันทองเหลือง | mapped, upland, aisle, rack, cabin_supplies | `locations_199.png` |
| 399 | `mapped_upland_summit_rescue` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · หอคอยไม้เฝ้าระวังข้าศึก / กล่องปฐมพยาบาลฉุกเฉิน | mapped, upland, bays, shade, summit_rescue | `locations_200.png` |
| 400 | `mapped_upland_mushroom_walk` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · เห็ด / ตะกร้าสาน | mapped, upland, fork, bed, mushroom_walk | `locations_200.png` |
| 401 | `mapped_upland_spring_collection` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · บ่อน้ำหินกลางหมู่บ้านยุคกลาง / โอ่งน้ำ | mapped, upland, bank, trough, spring_collection | `locations_201.png` |
| 402 | `mapped_upland_star_camp` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · เต็นท์แคมป์ / เครื่องวัดดาวแอสโทรแลบ | mapped, upland, yard, lookout, star_camp | `locations_201.png` |
| 403 | `mapped_upland_longhouse_gallery` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · บ้านไม้ใต้ถุนสูง (ไฟเปิด) / แจกันสังคโลกสุโขทัย | mapped, upland, aisle, forum, longhouse_gallery | `locations_202.png` |
| 404 | `mapped_upland_terrace_tools` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · ห้างนา (ขนำ) / พลั่ว/จอบ | mapped, upland, rows, rack, terrace_tools | `locations_202.png` |
| 405 | `mapped_upland_ridge_mail` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เส้นทางดอย · ต้นไม้ตาย กิ่งแห้ง / กระเป๋ากันความร้อนไรเดอร์ | mapped, upland, fork, gate, ridge_mail | `locations_203.png` |
| 406 | `mapped_ruins_silent_midway` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · ชิงช้าสวรรค์สวนสนุกร้างขึ้นสนิม / ตู้ขายตั๋วรถไฟฟ้า BTS | mapped, ruins, aisle, queue, silent_midway | `locations_203.png` |
| 407 | `mapped_ruins_wreckers_inlet` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · ซากเรืออับปางผุพัง / โคมรถม้าวิกตอเรีย | mapped, ruins, bank, hoist, wreckers_inlet | `locations_204.png` |
| 408 | `mapped_ruins_sealed_ward` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · ตึกโรงพยาบาลร้างหน้าต่างแตก / เครื่องวัดชีพจรโรงพยาบาล | mapped, ruins, bays, rack, sealed_ward | `locations_204.png` |
| 409 | `mapped_ruins_bellfall_court` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · หอระฆังโกธิกเก่าคร่ำคร่า / นาฬิกาพกทองคำสายโซ่ | mapped, ruins, court, forum, bellfall_court | `locations_205.png` |
| 410 | `mapped_ruins_ruined_class` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · อาคารเรียนร้างกลางดึก / โต๊ะนักเรียน | mapped, ruins, rows, forum, ruined_class | `locations_205.png` |
| 411 | `mapped_ruins_cinder_search` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · โครงบ้านถูกไฟไหม้ดำเป็นตอตะโก / ตู้เซฟเหล็กรหัสหมุน | mapped, ruins, yard, lookout, cinder_search | `locations_206.png` |
| 412 | `mapped_ruins_well_of_letters` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · บ่อน้ำร้างต้องสาปมีหลังคา / จดหมาย | mapped, ruins, bank, trough, well_of_letters | `locations_206.png` |
| 413 | `mapped_ruins_ivy_crossing` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · โบสถ์ร้างกลางหมอก / สายสิญจน์ (วง) | mapped, ruins, fork, gate, ivy_crossing | `locations_207.png` |
| 414 | `mapped_ruins_hotel_key_desk` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · โรงแรมร้างไฟติดห้องเดียว / กุญแจเก่า | mapped, ruins, aisle, rack, hotel_key_desk | `locations_207.png` |
| 415 | `mapped_ruins_factory_recovery` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · โรงงานร้างปล่องควันผุ / กล่องเฟืองจักรกลไอน้ำ | mapped, ruins, yard, hoist, factory_recovery | `locations_208.png` |
| 416 | `mapped_ruins_cemetery_records` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · ประตูเหล็กดัดสุสานร้าง / สมุดบัญชีลับคราบเก่า | mapped, ruins, bays, rack, cemetery_records | `locations_208.png` |
| 417 | `mapped_ruins_pagoda_vigil` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · เจดีย์ร้างกลางคืนหมอกลง / ธูปปักกระถาง | mapped, ruins, court, shade, pagoda_vigil | `locations_209.png` |
| 418 | `mapped_ruins_signal_remains` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · ประภาคารร้างมืดมิด / วิทยุตำรวจสายตรวจ | mapped, ruins, fork, lookout, signal_remains | `locations_209.png` |
| 419 | `mapped_ruins_orchard_memorial` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · ต้นไม้ตายซากกิ่งหงิกงอ / รูปถ่ายเก่า | mapped, ruins, rows, bed, orchard_memorial | `locations_210.png` |
| 420 | `mapped_ruins_cabin_inventory` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · กระท่อมกลางป่าตอกไม้ปิดหน้าต่าง / สมุดบันทึกต้องสาปติดแม่กุญแจ | mapped, ruins, bays, rack, cabin_inventory | `locations_210.png` |
| 421 | `mapped_ruins_crypt_walk` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · ซุ้มอุโมงค์สุสานใต้ดิน / เทียนหลายเล่ม | mapped, ruins, aisle, gate, crypt_walk | `locations_211.png` |
| 422 | `mapped_ruins_moat_watch` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · หอคอยผู้คุมเรือนจำเก่า / กล้องส่องทางไกลทองเหลือง | mapped, ruins, bank, lookout, moat_watch | `locations_211.png` |
| 423 | `mapped_ruins_fairground_prop_yard` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · เต็นท์ละครสัตว์ร้างสยอง / เครื่องอัดเสียงรีลทูรีล | mapped, ruins, yard, rack, fairground_prop_yard | `locations_212.png` |
| 424 | `mapped_ruins_mausoleum_offerings` | `mapped` | `eye`, `reverse`, `side_track`, `high` | เขตซากเมือง · สุสานหินอ่อนตระกูลเก่า / พวงมาลัย | mapped, ruins, court, shade, mausoleum_offerings | `locations_212.png` |
| 425 | `mapped_fieldlab_wind_calibration` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · กังหันลมผลิตไฟฟ้าสีขาว / ถุงลมบอกทิศ — ชิ้นเดี่ยว | mapped, fieldlab, rows, gauge, wind_calibration | `locations_213.png` |
| 426 | `mapped_fieldlab_solar_testbed` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · สถานีชาร์จรถไฟฟ้า EV / แบตเตอรี่พลังงานสุริยะ | mapped, fieldlab, rows, bed, solar_testbed | `locations_213.png` |
| 427 | `mapped_fieldlab_cloud_observation` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · หอดูดาวทองเหลืองโบราณ / กล้อง DSLR เลนส์ใหญ่ | mapped, fieldlab, yard, lookout, cloud_observation | `locations_214.png` |
| 428 | `mapped_fieldlab_radio_sounding` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · เสาสัญญาณวิทยุและโทรทัศน์ / วิทยุสื่อสารวอล์กกี้ทอล์กกี้ | mapped, fieldlab, fork, gauge, radio_sounding | `locations_214.png` |
| 429 | `mapped_fieldlab_reef_sampling` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · ท่าน้ำ / กิ่งปะการัง — ชิ้นเดี่ยว | mapped, fieldlab, bank, trough, reef_sampling | `locations_215.png` |
| 430 | `mapped_fieldlab_rain_collection` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · หอถังน้ำ / มาตรวัด — ชิ้นเดี่ยว | mapped, fieldlab, bank, gauge, rain_collection | `locations_215.png` |
| 431 | `mapped_fieldlab_specimen_intake` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · เคาน์เตอร์ — หอจัดแสดง / แว่นขยายนักสืบกรอบทองเหลือง | mapped, fieldlab, bays, rack, specimen_intake | `locations_216.png` |
| 432 | `mapped_fieldlab_soils_lab` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · ห้างนา (ขนำ) / พลั่ว/จอบ | mapped, fieldlab, yard, bed, soils_lab | `locations_216.png` |
| 433 | `mapped_fieldlab_fern_greenhouse` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · เรือนกระจกสวนพฤกษศาสตร์ / เฟิร์น | mapped, fieldlab, aisle, bed, fern_greenhouse | `locations_217.png` |
| 434 | `mapped_fieldlab_fossil_mapping` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · หินใหญ่มีตะไคร่ / รอยกระดูก — ชิ้นเดี่ยว | mapped, fieldlab, rows, bed, fossil_mapping | `locations_217.png` |
| 435 | `mapped_fieldlab_insect_class` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · ต้นจามจุรี (ร่มใหญ่) / กระดานดำ | mapped, fieldlab, court, forum, insect_class | `locations_218.png` |
| 436 | `mapped_fieldlab_night_camera_hide` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · ห้างนั่งยามบนต้นไม้ / โดรนถ่ายภาพสี่ใบพัด | mapped, fieldlab, fork, lookout, night_camera_hide | `locations_218.png` |
| 437 | `mapped_fieldlab_seismograph_station` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · บ้านพักรีสอร์ตไม้สามเหลี่ยม / ตู้เซิร์ฟเวอร์ไฟสถานะ | mapped, fieldlab, bays, gauge, seismograph_station | `locations_219.png` |
| 438 | `mapped_fieldlab_water_pump_trial` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · ที่สูบน้ำมือโยก / แบตเตอรี่พลังงานสุริยะ | mapped, fieldlab, bank, gauge, water_pump_trial | `locations_219.png` |
| 439 | `mapped_fieldlab_acoustic_survey` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · กอไผ่ / ไมโครโฟนคอนเดนเซอร์พอดแคสต์ | mapped, fieldlab, yard, lookout, acoustic_survey | `locations_220.png` |
| 440 | `mapped_fieldlab_sample_archive` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · ชั้นเก็บอุปกรณ์ — หอจัดแสดง / ลังไม้สินค้าท่าเรือโบราณ | mapped, fieldlab, aisle, rack, sample_archive | `locations_220.png` |
| 441 | `mapped_fieldlab_field_briefing` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · เต็นท์แคมป์ / กระดานข่าว — สถานีอุตุนิยม | mapped, fieldlab, court, forum, field_briefing | `locations_221.png` |
| 442 | `mapped_fieldlab_antenna_relay` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · หอเรดาร์ตรวจจับอวกาศ / จอควบคุมสถานีอวกาศ | mapped, fieldlab, fork, gauge, antenna_relay | `locations_221.png` |
| 443 | `mapped_fieldlab_shell_counts` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีภาคสนาม · หาดทราย+คลื่น / เปลือกหอย — ชิ้นเดี่ยว | mapped, fieldlab, rows, bed, shell_counts | `locations_222.png` |
| 444 | `mapped_orbit_cargo_lock` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · เครนประกอบหุ่นยนต์ยักษ์ / ลังไม้สินค้าท่าเรือโบราณ | mapped, orbit, bays, hoist, cargo_lock | `locations_222.png` |
| 445 | `mapped_orbit_starmap_court` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · หอส่งสัญญาณโฮโลแกรมชมพู / แผนที่ดาวโฮโลแกรมสีทอง | mapped, orbit, court, forum, starmap_court | `locations_223.png` |
| 446 | `mapped_orbit_rover_charge` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · สถานีชาร์จรถไฟฟ้า EV / แท่นชาร์จหุ่นยนต์ | mapped, orbit, rows, rack, rover_charge | `locations_223.png` |
| 447 | `mapped_orbit_launch_muster` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · จรวดอวกาศพร้อมปล่อยบนฐาน / หมวกนักบินอวกาศวางตั้ง | mapped, orbit, yard, forum, launch_muster | `locations_224.png` |
| 448 | `mapped_orbit_transfer_concourse` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · รางรถไฟลอยฟ้าแม่เหล็กอนาคต / ตู้ขายตั๋วรถไฟฟ้า BTS | mapped, orbit, aisle, queue, transfer_concourse | `locations_224.png` |
| 449 | `mapped_orbit_terraform_survey` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · หอคอยปรับสภาพบรรยากาศดาว / สูบเก็บตัวอย่าง — ดึงสุด | mapped, orbit, fork, lookout, terraform_survey | `locations_225.png` |
| 450 | `mapped_orbit_coolant_channel` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · โรงไฟฟ้าฟิวชันทรงกลม / แคปซูลแช่แข็งอวกาศ | mapped, orbit, bank, gauge, coolant_channel | `locations_225.png` |
| 451 | `mapped_orbit_dome_nursery` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · โดมชีวภาพป่าไม้ในอวกาศ / หลอดเพาะเลี้ยงชีวภาพสีเขียว | mapped, orbit, rows, bed, dome_nursery | `locations_226.png` |
| 452 | `mapped_orbit_orbital_customs` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · ประตูวาร์ปอวกาศวงแหวนฟ้า / ผลึกบันทึกข้อมูลควอนตัม | mapped, orbit, bays, gate, orbital_customs | `locations_226.png` |
| 453 | `mapped_orbit_airlock_clinic` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · คลินิกดัดแปลงไซเบอร์แวร์ / กล่องยานาโนรักษาทันที | mapped, orbit, court, shade, airlock_clinic | `locations_227.png` |
| 454 | `mapped_orbit_starship_refit` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · ยานอวกาศสีเงินบนลานจอด / เครื่องไอพ่นเจ็ตแพ็กตั้งพื้น | mapped, orbit, yard, hoist, starship_refit | `locations_227.png` |
| 455 | `mapped_orbit_comm_relay` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · หอเรดาร์ตรวจจับอวกาศ / ไซเบอร์เด็คเครื่องเจาะระบบ | mapped, orbit, fork, gauge, comm_relay | `locations_228.png` |
| 456 | `mapped_orbit_reservoir_deck` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · น้ำพุพลังงานพลาสมา / ตู้กดน้ำร้อนน้ำเย็น | mapped, orbit, bank, trough, reservoir_deck | `locations_228.png` |
| 457 | `mapped_orbit_probe_assembly` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · ผนังห้องแล็บไฮเทค / ดาวเทียม — ชิ้นเดี่ยว | mapped, orbit, aisle, bench, probe_assembly | `locations_229.png` |
| 458 | `mapped_orbit_wreck_quarantine` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · ซากยานอวกาศตกบนดาวร้าง / ลูกบาศก์อารยธรรมต่างดาว | mapped, orbit, bays, gate, wreck_quarantine | `locations_229.png` |
| 459 | `mapped_orbit_maglev_interchange` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · ฐานลิฟต์อวกาศเสียดฟ้า / โฮเวอร์บอร์ดลอยตัวนีออน | mapped, orbit, fork, gate, maglev_interchange | `locations_230.png` |
| 460 | `mapped_orbit_meteor_gallery` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · แท่งศิลาดำเอเลี่ยนเรืองแสง / เข็มทิศชี้ทางเวทมนตร์ | mapped, orbit, court, forum, meteor_gallery | `locations_230.png` |
| 461 | `mapped_orbit_crystal_growbeds` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · กลุ่มผลึกเอเลี่ยนสีฟ้าเรืองแสง / ขดลวดเครื่องวาร์ปอวกาศ | mapped, orbit, rows, bed, crystal_growbeds | `locations_231.png` |
| 462 | `mapped_orbit_power_exchange` | `mapped` | `eye`, `reverse`, `side_track`, `high` | สถานีวงโคจร · เสาสร้างสนามพลังป้องกันฐาน / แกนเตาปฏิกรณ์ฟิวชัน | mapped, orbit, yard, gauge, power_exchange | `locations_231.png` |
| 463 | `mapped_fable_rune_apprentices` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · แท่นบูชาอักขระเวทมนตร์สีฟ้า / แผ่นศิลาอักขระเวทมนตร์ | mapped, fable, court, forum, rune_apprentices | `locations_232.png` |
| 464 | `mapped_fable_airship_mooring` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · เรือเหาะแฟนตาซีใบสีทอง / ขดเชือก | mapped, fable, bank, hoist, airship_mooring | `locations_232.png` |
| 465 | `mapped_fable_potion_exchange` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · ร้านขายยาเวทมนตร์หลังคาม่วง / หม้อต้มยาแม่มดเดือดปุดๆ | mapped, fable, bays, stall, potion_exchange | `locations_233.png` |
| 466 | `mapped_fable_harp_garden` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · ต้นไม้ผลึกแก้วในแดนเวทมนตร์ / พิณทองคำเอลฟ์ | mapped, fable, rows, bed, harp_garden | `locations_233.png` |
| 467 | `mapped_fable_fairy_post` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · บ้านเห็ดยักษ์ของภูตน้อย / กุญแจทองคำเปิดประตูดันเจี้ยน | mapped, fable, fork, gate, fairy_post | `locations_234.png` |
| 468 | `mapped_fable_spell_library` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · หอคอยโรงเรียนเวทมนตร์ / คัมภีร์อักขระโบราณสีม่วง | mapped, fable, aisle, rack, spell_library | `locations_234.png` |
| 469 | `mapped_fable_ember_forge` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · น้ำพุลาวาภูเขาไฟ / คทาเวทมนตร์อัคคี | mapped, fable, yard, hearth, ember_forge | `locations_235.png` |
| 470 | `mapped_fable_cloud_offerings` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · วิหารเมฆาบนสวรรค์ / พานดอกไม้ธูปเทียน | mapped, fable, court, forum, cloud_offerings | `locations_235.png` |
| 471 | `mapped_fable_frost_bridge` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · สะพานออบซิเดียนข้ามบ่อลาวา / คทาผลึกน้ำแข็งนิรันดร์ | mapped, fable, bank, gate, frost_bridge | `locations_236.png` |
| 472 | `mapped_fable_windmill_grain` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · กังหันเวทมนตร์พลังลม / กระสอบข้าว | mapped, fable, rows, rack, windmill_grain | `locations_236.png` |
| 473 | `mapped_fable_lighthouse_stairs` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · ประภาคารลอยฟ้าส่องทางเรือเหาะ / ลูกโลกแผนที่กาแล็กซี | mapped, fable, fork, lookout, lighthouse_stairs | `locations_237.png` |
| 474 | `mapped_fable_clockmakers_yard` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · หอนาฬิกาจักรราศีหมุนได้ / นาฬิกาทรายกรอบทองเหลือง | mapped, fable, yard, bench, clockmakers_yard | `locations_237.png` |
| 475 | `mapped_fable_worldroot_walk` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · ต้นไม้โลกยักษ์เรืองแสงทอง / คัมภีร์สมุนไพรวิเศษ | mapped, fable, aisle, gate, worldroot_walk | `locations_238.png` |
| 476 | `mapped_fable_wishwater_bank` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · น้ำพุแห่งความเยาว์วัยเรืองแสง / ขวดยาฟื้นมานาสีฟ้า | mapped, fable, bank, trough, wishwater_bank | `locations_238.png` |
| 477 | `mapped_fable_moon_porters` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · ประตูสวรรค์แสงสีทอง / หีบสมบัติเวทมนตร์สีคราม | mapped, fable, bays, hoist, moon_porters | `locations_239.png` |
| 478 | `mapped_fable_guild_trials` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · อาคารกิลด์นักผจญภัย / คันธนูเอลฟ์สีทอง | mapped, fable, court, forum, guild_trials | `locations_239.png` |
| 479 | `mapped_fable_crystal_orchard` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · หอคอยคริสตัลสูงเสียดฟ้า / ลูกแก้วมานาบริสุทธิ์ | mapped, fable, rows, bed, crystal_orchard | `locations_240.png` |
| 480 | `mapped_fable_dragons_crossing` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · ศาลมังกรทองบนยอดเขา / ไข่มังกรทองคำในตำนาน | mapped, fable, fork, gate, dragons_crossing | `locations_240.png` |
| 481 | `mapped_fable_dwarven_exchange` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ดินแดนนิทาน · ประตูเมืองคนแคระกลางภูเขา / ทั่งตีเหล็กช่างโบราณ | mapped, fable, yard, scale, dwarven_exchange | `locations_241.png` |
| 482 | `mapped_stage_soundcheck_yard` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · เวทีคอนเสิร์ตกลางแจ้งโครงเหล็ก / ลำโพงสตูดิโอสีเหลืองดำ | mapped, stage, yard, forum, soundcheck_yard | `locations_241.png` |
| 483 | `mapped_stage_mask_call` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · ตู้กระจก — โรงละคร / หัวโขนหนุมานสีขาว | mapped, stage, court, bench, mask_call | `locations_242.png` |
| 484 | `mapped_stage_film_queue` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · หน้าโรงภาพยนตร์ป้ายไฟนีออน / ตู้ขายตั๋วรถไฟฟ้า BTS | mapped, stage, aisle, queue, film_queue | `locations_242.png` |
| 485 | `mapped_stage_street_busker` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · หอนาฬิกากลางเมือง / กีตาร์โปร่งไม้ | mapped, stage, fork, forum, street_busker | `locations_243.png` |
| 486 | `mapped_stage_riverside_chorus` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · ศาลาท่าน้ำเรือด่วนเจ้าพระยา / ไมโครโฟนคอนเดนเซอร์พอดแคสต์ | mapped, stage, bank, forum, riverside_chorus | `locations_243.png` |
| 487 | `mapped_stage_drum_circle` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · ศาลาหกเหลี่ยมกลางสวน / กลองไทโกะศึกญี่ปุ่น | mapped, stage, court, forum, drum_circle | `locations_244.png` |
| 488 | `mapped_stage_costume_fitting` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · ชั้นเก็บอุปกรณ์ — โรงละคร / ม้วนผ้าไหมไทยลายทอง | mapped, stage, bays, rack, costume_fitting | `locations_244.png` |
| 489 | `mapped_stage_puppet_workshop` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · โต๊ะปฏิบัติงาน — โรงละคร / ตุ๊กตากุมารทอง (บนหิ้ง) | mapped, stage, rows, bench, puppet_workshop | `locations_245.png` |
| 490 | `mapped_stage_projection_test` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · ป้ายบิลบอร์ดขนาดใหญ่ริมทางด่วน / ม้วนเทปวิดีโอ VHS ลึกลับ | mapped, stage, yard, lookout, projection_test | `locations_245.png` |
| 491 | `mapped_stage_record_exchange` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · ตึกแถว / เครื่องเล่นแผ่นเสียงปากแตร | mapped, stage, aisle, stall, record_exchange | `locations_246.png` |
| 492 | `mapped_stage_prop_checkin` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · เคาน์เตอร์ — โรงละคร / สเลตฉาก — ชิ้นเดี่ยว | mapped, stage, bays, rack, prop_checkin | `locations_246.png` |
| 493 | `mapped_stage_procession_split` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · ซุ้มประตูชัยกลางวงเวียน / กลองยาวไทยพวงมาลัย | mapped, stage, fork, gate, procession_split | `locations_247.png` |
| 494 | `mapped_stage_water_music` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · เรือนแพค้าขายตลาดน้ำโบราณ / ระนาดเอกดนตรีไทย | mapped, stage, bank, forum, water_music | `locations_247.png` |
| 495 | `mapped_stage_light_rigging` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · เครนก่อสร้างตึกสูงสีเหลือง / ไฟริงไลท์ขาตั้งไลฟ์สด | mapped, stage, rows, hoist, light_rigging | `locations_248.png` |
| 496 | `mapped_stage_karaoke_garden` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · เรือนน้ำชาไม้ไผ่ริมสระ / ตู้ลำโพงคาราโอเกะล้อลาก | mapped, stage, court, forum, karaoke_garden | `locations_248.png` |
| 497 | `mapped_stage_band_loadin` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · กองตู้คอนเทนเนอร์สีฟ้าแดง / กลองชุดคอนเสิร์ต | mapped, stage, yard, hoist, band_loadin | `locations_249.png` |
| 498 | `mapped_stage_interview_lane` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · เสาสัญญาณวิทยุและโทรทัศน์ / เครื่องอัดเสียงรีลทูรีล | mapped, stage, aisle, bench, interview_lane | `locations_249.png` |
| 499 | `mapped_stage_opera_gate` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · หอกลองและหอระฆังจีน / พัดจีบโบราณสีแดงทอง | mapped, stage, fork, gate, opera_gate | `locations_250.png` |
| 500 | `mapped_stage_lute_repair` | `mapped` | `eye`, `reverse`, `side_track`, `high` | ย่านมหรสพ · โต๊ะปฏิบัติงาน — โรงละคร / พิณลูทนักกวี | mapped, stage, bays, bench, lute_repair | `locations_250.png` |
