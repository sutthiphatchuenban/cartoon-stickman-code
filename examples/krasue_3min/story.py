# -*- coding: utf-8 -*-
"""EXAMPLE: กระสือ (3 minutes). Original story. Written in the storytelling style the user approved:
cold open with a question to the viewer -> horror peak -> reveal -> TITLE -> flashback (sepia memory) -> twist cliff-hanger.
Copy this file's PATTERNS, not its story.
"""
TITLE = "krasue"
TARGET = 180
FPS = 60
NARRATOR = "N"

VOICES = {
    "N": dict(voice="th-TH-NiwatNeural", rate="-12%", pitch="-4Hz", style="narrator"),
    "W": dict(voice="th-TH-NiwatNeural", rate="-30%", pitch="-6Hz", style="whisper", sub_col=(200, 255, 210)),
    # female voice is often rejected by the service -> engine falls back to Niwat + 'old_woman' pitch style automatically
    "Y": dict(voice="th-TH-PremwadeeNeural", rate="-15%", pitch="+0Hz", style="normal", fallback_style="old_woman", sub_col=(255, 226, 150)),
}

LINES = [
    # ---- S01 cold open: question to the viewer, promise of the twist
    ("K01", "S01", "N", "ถ้าคืนไหนคุณเห็นแสงสีเขียว ลอยต่ำๆ อยู่กลางทุ่ง", 0.4),
    ("K02", "S01", "N", "อย่าจ้องมันนานนะครับ", 0.5),
    ("K03", "S01", "N", "เพราะบางที มันอาจกำลังจ้องคุณกลับมาเหมือนกัน", 0.7),
    ("K04", "S01", "N", "ผมเคยจ้องมันครับ ตอนอายุสิบห้า", 0.4),
    ("K05", "S01", "N", "และนั่นคือคืนที่ผมรู้ว่า คนที่ผมรักที่สุดในบ้าน ไม่ใช่คน", 1.0),
    # ---- S02 the night: silence builds tension
    ("K06", "S02", "N", "คืนนั้นเป็นคืนเดือนมืด ไฟดับทั้งหมู่บ้านตั้งแต่หัวค่ำ", 0.4),
    ("K07", "S02", "N", "ผมนอนอยู่ในมุ้ง ได้ยินเสียงหมาหอนรับกันเป็นทอดๆ", 0.4),
    ("K08", "S02", "N", "แล้วอยู่ดีๆ ทุกเสียงก็เงียบลงพร้อมกัน", 0.8),
    ("K09", "S02b", "N", "มีอยู่เสียงเดียวที่ยังดังอยู่", 0.3),
    ("K10", "S02b", "N", "เสียงอะไรบางอย่าง ลากผ่านใบตองแห้งอยู่ใต้ถุนบ้าน", 0.4),
    ("K11", "S02b", "N", "ช้าๆ เหมือนกำลังหาอะไรบางอย่าง", 0.8),
    # ---- S03 POV through the floor
    ("K12", "S03", "N", "ผมคลานไปแนบตากับร่องไม้กระดาน", 0.4),
    ("K13", "S03", "N", "ข้างล่างมืดสนิท จนกระทั่งมีแสงสีเขียวจางๆ ลอยผ่านกอกล้วย", 0.4),
    ("K14", "S03", "N", "มันลอยต่ำจากพื้นไม่ถึงศอก พร้อมกลิ่นคาวที่คลุ้งขึ้นมาถึงบนบ้าน", 0.8),
    # ---- S04 reaction close-up
    ("K15", "S04", "N", "ผมกลั้นหายใจ มือเย็นเฉียบ", 0.3),
    ("K16", "S04", "N", "ผมเคยได้ยินผู้ใหญ่ เล่าเรื่องแสงแบบนี้มาตั้งแต่เด็ก", 0.4),
    ("K17", "S04", "N", "แต่ไม่เคยคิดเลยว่า วันหนึ่งจะได้เห็นมันกับตาตัวเอง", 0.8),
    # ---- S05 the creature appears
    ("K18", "S05", "N", "แสงนั้นค่อยๆ ลอยออกมาจากหลังกอกล้วย", 0.4),
    ("K19", "S05", "N", "มันคือหัวของผู้หญิงคนหนึ่ง ผมยาวสยายปิดหน้า", 0.4),
    ("K20", "S05", "N", "ใต้คางลงไปไม่มีตัว มีแต่หัวใจกับไส้ ที่ห้อยระย้าเรืองแสงอยู่กลางอากาศ", 0.7),
    ("K21", "S05", "N", "มันหยุดนิ่ง แล้วค่อยๆ เงยหน้าขึ้นมา", 0.6),
    # ---- S06 the reveal (three beats: slip -> name -> meaning)
    ("K22", "S06", "N", "ผมหลุดปากออกไปคำเดียว", 0.5),
    ("K23", "S06", "W", "น้าแก้ว", 1.2),
    ("K24", "S06", "N", "ใบหน้านั้น คือน้าสาวที่เลี้ยงผมมาตั้งแต่เด็ก และมันกำลังยิ้มให้ผม", 1.4),
    # ---- S07 = silent TITLE card (dur=)
    # ---- S08.. flashback
    ("K25", "S08", "N", "เรื่องทั้งหมด เริ่มต้นตั้งแต่ปีที่ผมย้ายมาอยู่กับน้า", 0.6),
    ("K26", "S08", "N", "บ้านผมอยู่ที่หนองบัวแดง หมู่บ้านริมทุ่ง ที่ไฟฟ้าเพิ่งเข้าถึงได้ไม่กี่ปี", 0.4),
    ("K27", "S08", "N", "พอพ่อแม่ผมเสียไปในอุบัติเหตุ น้าแก้วก็รับผมมาเลี้ยงคนเดียว", 0.8),
    ("K28", "S09", "N", "น้าเป็นคนใจดี พูดน้อย ยิ้มเก่ง", 0.3),
    ("K29", "S09", "N", "ทุกเช้าน้าจะตื่นมาก่อไฟ ต้มข้าวให้ผมกินก่อนไปโรงเรียน", 0.4),
    ("K30", "S09", "N", "แต่ผมไม่เคยเห็นน้า กินข้าวพร้อมผมเลยสักครั้ง", 0.8),
    ("K31", "S10", "N", "คนในหมู่บ้านไม่ค่อยมีใครคุยกับน้า", 0.3),
    ("K32", "S10", "N", "เวลาน้าเดินผ่าน ผู้ใหญ่จะรีบเรียกลูกหลานเข้าบ้าน แล้วซุบซิบกันเบาๆ", 0.4),
    ("K33", "S10", "N", "ตอนนั้นผมคิดแค่ว่า เขาคงไม่ชอบน้า เพราะน้าอยู่ตัวคนเดียว", 0.8),
    ("K34", "S11", "N", "มีอยู่อย่างเดียวที่ผมสงสัยมาตลอด", 0.3),
    ("K35", "S11", "N", "น้ามีผ้าพันคอสีแดงผืนเก่า ที่ไม่เคยถอดออกเลย ไม่ว่าอากาศจะร้อนแค่ไหน", 0.4),
    ("K36", "S11", "N", "แม้แต่ตอนอาบน้ำ น้าก็ยังพันมันไว้", 0.8),
    ("K37", "S12", "N", "ยายจันทร์บ้านข้างๆ เคยกระซิบบอกผมครั้งหนึ่ง", 0.3),
    ("Y01", "S12", "Y", "ถ้าเห็นผ้าถุงตากอยู่ใต้ถุนตอนกลางคืน อย่าไปแตะมันนะลูก แล้วอย่าออกไปไหน จนกว่าไก่จะขัน", 0.8),
    # ---- S13 back to the night: twist + cliff-hanger
    ("K38", "S13", "N", "คืนนั้น ผมก้มลงมองผ่านร่องกระดานอีกครั้ง", 0.4),
    ("K39", "S13", "N", "และเห็นอะไรบางอย่าง ยืนนิ่งอยู่ในความมืดใต้ถุนบ้าน", 0.5),
    ("K40", "S13", "N", "ร่างของผู้หญิงในผ้าถุงผืนเดิม ที่ไม่มีหัว", 0.7),
    ("K41", "S13", "N", "มันกำลังยืนรอ ให้หัวของมันกลับมา", 2.0),
]

AUNT = "woman_aunt_kaew"
TON = "teen_boy_spiky"
TON_KID = "kid_boy_spiky"

SHOTS = [
    dict(id="S01", loc="village_night", lead=2.2, fade_in=2.0,
         cam=[(0, (1250, 410, 1.0)), ("end", (1420, 410, 1.16))],
         things=[dict(id="krasue_wisp", x=[(0, 1800), ("end", 1450)], y=[(0, 650), ("50%", 630), ("end", 650)], h=260)],
         sfx=[("dog_howl", "K02", .35)]),
    dict(id="S02", loc="bedroom_night", lead=1.0,
         cam=[(0, (960, 470, 1.25)), ("end", (960, 470, 1.5))],
         actors=[dict(who=TON, x=960, y=730, act=[(0, "sit_floor"), ("K07", "listen_hard"), ("K08+1", "frozen_stare")])],
         things=[dict(id="mosquito_net", x=960, y=760, h=460, front=True)],
         sfx=[("dog_howl", "K07+0.8", .5), ("dog_howl", "K07+2.6", .3, {"f0": 470})]),
    dict(id="S02b", loc="bedroom_night", lead=.4,
         cam=[(0, (960, 520, 1.8)), ("end", (940, 520, 2.1))],
         actors=[dict(who=TON, x=960, y=730, act=[(0, "nervous"), ("K10+0.6", "listen_hard"), ("K11", "scared")], look=[(0, "camera"), ("K10+0.6", "down")])],
         things=[dict(id="mosquito_net", x=960, y=760, h=460, front=True)],
         sfx=[("leaves_rustle", "K10-0.3", .7, {"dur": 6}), ("dragging", "K10", .5, {"dur": 5}), ("heartbeat", 1, .6, {"dur": 8, "bpm": 72, "bpm_end": 96})]),
    dict(id="S03", loc="under_house_horror", lead=.8,
         cam=[(0, (1050, 380, 1.05)), ("end", (970, 380, 1.15))],
         things=[dict(id="krasue_wisp", x=[("K13+1", 1750), ("end", 700)], y=600, h=240, enter="K13+0.6")],
         fx=[("peek_floor_gap",)],
         sfx=[("leaves_rustle", "K12", .4, {"dur": 4})]),
    dict(id="S04", loc="bedroom_night", lead=.6, loc_overlay=False,
         cam=[(0, {"face": 0, "zoom": 2.6}), ("end", {"face": 0, "zoom": 3.0})],
         actors=[dict(who=TON, x=960, y=730, act=[(0, "hold_breath"), ("K16", "terrified")], face={"tear": [("K17", 0.0), ("K17.end", 0.9)]})],
         fx=[("green_tint", 0, None, {"a": .6}), ("heartbeat_vignette", 0, None, {"bpm": 110})],
         sfx=[("heartbeat", 0, .7, {"dur": 12, "bpm": 100, "bpm_end": 125}), ("breath_hold", "K15", .6)]),
    dict(id="S05", loc="under_house_horror", lead=1.2,
         cam=[(0, (1150, 380, 1.08)), ("K21", (1050, 330, 1.25)), ("end", (1000, 300, 1.5))],
         things=[dict(id="krasue", x=[("K18", 1750), ("K19.end+1", 1000)], y=[("K18", 560), ("K20", 540), ("end", 550)], h=430,
                      kw={"cover": [(0, 1.0), ("K21+0.3", 1.0), ("K21+2.2", 0.15)], "trail": [("K18", .6), ("K19.end+1", 0.0)]})],
         sfx=[("sting_boom", "K19", .8), ("whisper", "K20", .35)]),
    dict(id="S06", loc="under_house_horror", lead=.8, loc_overlay=False,
         cam=[(0, {"thing": 0, "at": .72, "zoom": 2.4, "dy": 40}), ("end", {"thing": 0, "at": .72, "zoom": 2.8, "dy": 40})],
         things=[dict(id="krasue", x=1000, y=550, h=430, kw={"cover": .1, "grin": [(0, 0.0), ("K24", 0.0), ("K24.end-0.4", 1.0)]})],
         fx=[("green_tint", 0, None, {"a": .5})],
         sfx=[("sting_reveal", "K23.end", 1.0), ("tinnitus", "K24", .3)]),
    dict(id="S07", loc=None, bg=(4, 14, 8), dur=8, lead=0, fade_in=.6, fade_out=1.0,
         title=dict(text="กระสือ", at=.8, size=300, col=(228, 240, 226), glow=(80, 255, 140)),
         fx=[("green_wisp_screen",), ("fog_green",)],
         sfx=[("title_hit", .6, .9)], amb="none"),
    dict(id="S08", loc="village_dusk", lead=1.4, fade_in=1.2,
         cam=[(0, (960, 400, 1.0)), ("end", (1380, 400, 1.04))],
         fx=[("birds_cross",), ("location_label", 1.0, {"text": "หนองบัวแดง", "d": 4})]),
    dict(id="S09", loc="kitchen_memory", lead=.8,
         cam=[(0, (980, 430, 1.05)), ("K30", (900, 430, 1.05)), ("end", (760, 400, 1.35))],
         actors=[dict(who=AUNT, x=640, y=720, act=[(0, "cook_stir"), ("K30", "smile")], look=[(0, "down"), ("K30", "right")]),
                 dict(who=TON_KID, x=1260, y=684, legs="sit", act=[(0, "eat"), ("K30+0.6", "sad")], look=[(0, "down"), ("K30+0.6", "left")])],
         sfx=[("fire_crackle", 0, .25, {"dur": 14})]),
    dict(id="S10", loc="village_memory", lead=.8,
         cam=[(0, (1100, 420, 1.05)), ("end", (900, 420, 1.05))],
         actors=[dict(who=AUNT, x=[(0, 2100), ("end", 450)], y=720, act="walk_normal", look="left", held=[("l", "basket_bamboo", 1.2, 0.0)]),
                 dict(who="woman_village_wife", x=1250, y=690, act="talk_gossip", look=[(0, "right"), ("50%", "left")]),
                 dict(who="woman_vendor", x=1450, y=690, act="talk_whisper", look="left"),
                 dict(who="man_headman", x=1650, y=690, act="arms_crossed_annoyed", look="left"),
                 dict(who="woman_mother_bun", x=[(0, 800), ("40%", 560)], y=700, act="walk_normal"),
                 # foreground lane (y=750) so her walk never shares a plane with the aunt at y=720
                 dict(who="kid_girl_pigtails", x=[(0, 900), ("40%", 660)], y=750, act="walk_normal")]),
    dict(id="S11", loc="bedroom_memory", lead=.8,
         cam=[(0, (960, 470, 1.4)), ("K35", (960, 470, 1.4)), ("end", (960, 520, 2.4))],
         actors=[dict(who=AUNT, x=960, y=720, act=[(0, "comb_hair"), ("K36+0.8", "smile")], look=[(0, "right"), ("K36+0.8", "camera")])]),
    dict(id="S12", loc="village_memory", lead=.8,
         cam=[(0, (960, 440, 1.2)), ("Y01-0.5", (1100, 430, 1.6))],
         things=[dict(id="fence_bamboo", x=1150, y=700, h=160, z=0)],
         actors=[dict(who="elder_grandma_bun", x=1200, y=690, act=[(0, "neutral"), ("Y01", "stern_warn")], speaker="Y", look="left"),
                 dict(who=TON_KID, x=780, y=730, act=[(0, "listen_nod"), ("Y01", "uneasy")], look="right")]),
    dict(id="S13", loc="under_house_horror", lead=1.2, fade_out=2.2,
         cam=[(0, (1000, 400, 1.0)), ("K40-0.5", (1000, 400, 1.05)), ("end", (1000, 410, 1.3))],
         things=[dict(id="ghost_headless_woman", x=1000, y=560, h=250, enter="K39+0.5", alpha=[("K39+0.5", 0.0), ("K39+2.5", 1.0)]),
                 dict(id="krasue_wisp", x=[("K41+0.3", 1900), ("end", 1500)], y=540, h=240, enter="K41+0.3")],
         fx=[("peek_floor_gap",)],
         sfx=[("sting_boom", "K40+0.5", 1.0, {"low": 34}), ("heartbeat", "K39", .6, {"dur": 10, "bpm": 80, "bpm_end": 120})]),
]

MUSIC = [
    ("drone_low", "S01", "S06.end", 0.45),
    ("music_memory_pluck", "S08", "S12.end", 0.4),
    ("drone_rise", "S13", "S13.end", 0.5),
]
