# -*- coding: utf-8 -*-
"""DEMO story (40 s) showing one quiet homecoming. REPLACE everything below with your own story.
Format reference: <skill>/references/03-story-py-format.md
"""
TITLE = "demo_homecoming"            # used for the output file name
GENRE = "ครอบครัว"  # Replace with the actual story genre. A shot tone overrides it.
TARGET = 40                     # final length in seconds (engine stretches/shrinks pauses to hit it)
FPS = 60
NARRATOR = "N"                  # narrator lines have no quotes in subtitles

# Voices: PyThaiTTS first; voice selects the online Edge fallback. style = post-processing.
VOICES = {
    "N": dict(voice="th-TH-NiwatNeural", rate="-12%", pitch="-4Hz", style="narrator"),
}

# ---------------------------------------------------------------- lines: (id, shot, speaker, text, pause_after)
# Put a SPACE between phrases -> subtitles wrap there.
LINES = [
    ("L01", "S01", "N", "รถเที่ยวสุดท้าย จอดตรงปากทางเข้าหมู่บ้าน", .5),
    ("L01b", "S01", "N", "ผมไม่ได้บอกแม่ ว่าจะกลับมาวันนี้", .55),
    ("L02", "S01", "N", "จากตรงนี้ ผมเดินต่ออีกนิดก็ถึงบ้าน", .6),
    ("L02b", "S02", "N", "เมื่อก่อนแม่เดินมาส่งผม ตรงถนนเส้นนี้ทุกเช้า", .6),
    ("L03", "S02", "N", "สามปีที่ไปเรียนในเมือง ผมจำทางนี้ได้ทุกโค้ง", .45),
    ("L04", "S02", "N", "แต่วันนี้มีคนมายืนรอ ตรงปลายคันนา", .65),
    ("L05", "S03", "N", "แม่ยังใส่เสื้อตัวเดิม ที่ผมซื้อให้", .65),
    ("L05b", "S03", "N", "ครั้งสุดท้ายที่เราคุยกัน ผมเป็นคนวางสายก่อน", .75),
    ("L06", "S03", "N", "พอเห็นผม แม่ก็ยิ้ม", .75),
    ("L06b", "S04", "N", "ผมนึกว่าแม่จะถาม ว่าทำไมไม่โทรมาบ้าง", .6),
    ("L07", "S04", "N", "ผมซ้อมคำขอโทษ มาตลอดทาง", .65),
    ("L07b", "S04", "N", "แต่พอได้ยืนอยู่ตรงหน้าแม่ คำพวกนั้นก็หายไปหมด", .55),
    ("L08", "S04", "N", "สุดท้ายก็พูดได้แค่ แม่ ผมกลับมาแล้ว", 1.1),
]

SHOTS = [
    dict(id="S01", loc="village_golden", tone="อบอุ่น", fade_in=.8,
         amb="amb_birds_day", amb_gain=.13,
         cam=[(0,(960,400,1.0)),("end",(955,420,1.08))]),
    dict(id="S02", loc="rural_road_golden", tone="quiet",
         amb="amb_birds_day", amb_gain=.10,
         actors=[dict(who="teen_boy_spiky", x=[(0,520),(2.4,950)],y=720,
                      act=[(0,"walk_normal"),(2.4,"listen_hard")],look="right")],
         sfx=[("footsteps_dirt",0,.21,{"dur":2.4})]),
    dict(id="S03", loc="rice_field_golden", tone="reunion",
         amb="amb_evening_insects", amb_gain=.09,
         actors=[dict(who="elder_grandma_thin",spot="center",act="smile",look="left")],
         cam={"face":0,"zoom":1.8}),
    dict(id="S04", loc="rice_field_golden", tone="อบอุ่น", fade_out=1.4,
         amb="amb_evening_insects", amb_gain=.09,
         actors=[dict(who="teen_boy_spiky",spot="left",act="smile",look="right"),
                 dict(who="elder_grandma_thin",spot="center",act="smile",look="left")]),
]
# Add a score only if it helps this particular scene.
MUSIC = []
