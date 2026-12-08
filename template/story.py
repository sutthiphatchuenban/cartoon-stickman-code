# -*- coding: utf-8 -*-
"""DEMO story (40 s) showing every feature. REPLACE everything below with your own story.
Format reference: <skill>/references/03-story-py-format.md
"""
TITLE = "demo_salaa"            # used for the output file name
TARGET = 40                     # final length in seconds (engine stretches/shrinks pauses to hit it)
FPS = 60
NARRATOR = "N"                  # narrator lines have no quotes in subtitles

# Voices: PyThaiTTS first; voice selects the online Edge fallback. style = post-processing.
VOICES = {
    "N": dict(voice="th-TH-NiwatNeural", rate="-12%", pitch="-4Hz", style="narrator"),
    "M": dict(voice="th-TH-NiwatNeural", rate="-6%", pitch="+0Hz", style="normal", sub_col=(255, 226, 150)),
    "G": dict(voice="th-TH-NiwatNeural", rate="-22%", pitch="-6Hz", style="old_woman", sub_col=(200, 255, 210)),
}

# ---------------------------------------------------------------- lines: (id, shot, speaker, text, pause_after)
# Put a SPACE between phrases -> subtitles wrap there.
LINES = [
    ("L01", "S01", "N", "เคยไหมครับ เดินผ่านศาลาริมทุ่ง แล้วรู้สึกว่า มีใครนั่งรออยู่", 0.5),
    ("L02", "S01", "N", "ทั้งที่ศาลานั้น ว่างเปล่า", 0.8),
    ("L03", "S02", "N", "เย็นวันนั้น ผมเดินกลับบ้านคนเดียว ฟ้าเริ่มมืดลงเรื่อยๆ", 0.4),
    ("L04", "S02", "N", "แล้วผมก็ได้ยินเสียงใครบางคน เรียกชื่อผมมาจากทางศาลา", 0.5),
    ("L05", "S02", "M", "ใครอยู่ตรงนั้นครับ", 0.6),
    ("L06", "S03", "N", "ใต้หลังคาศาลา มียายแก่คนหนึ่ง นั่งกวักมือเรียกผมอยู่", 0.4),
    ("L07", "S03", "G", "หลานเอ๊ย มานั่งเป็นเพื่อนยายหน่อย", 0.6),
    ("L08", "S03", "N", "ผมเกือบจะก้าวเข้าไปแล้ว ถ้าไม่ก้มลงมองพื้นเสียก่อน", 0.5),
    ("L09", "S04", "N", "ยายคนนั้น ไม่มีเงาบนพื้นเลย", 1.2),
    ("L10", "S04", "N", "ตั้งแต่วันนั้น ผมไม่เคยเดินผ่านทางนั้นอีกเลย", 1.5),
]

# ---------------------------------------------------------------- shots (in order). Times: seconds | "L03" | "L03.end" | "L03+0.5" | "end-1" | "50%"
SHOTS = [
    dict(id="S01", loc="rice_field_dusk", lead=1.5, fade_in=1.2,
         cam=[(0, (900, 400, 1.0)), ("end", (1150, 410, 1.12))],
         things=[dict(id="sala", x=1300, y=640, h=260)],
         fx=[("dust_motes",), ("location_label", 0.6, {"text": "ทุ่งนาท้ายหมู่บ้าน", "d": 3.5})]),
    dict(id="S02", loc="rural_road_dusk", lead=.4,
         cam=[(0, (960, 400, 1.05)), ("end", (1050, 420, 1.15))],
         actors=[dict(who="teen_boy_spiky", x=[(0, 600), ("L04+0.2", 950)], y=720,
                      act=[(0, "walk_normal"), ("L04+0.3", "listen_hard"), ("L05-0.6", "look_around")],
                      talk=["L05"], look=[(0, "right"), ("L05", "left")])],
         sfx=[("footsteps_dirt", 0, .5, {"dur": 5}), ("leaves_rustle", "L04", .6)]),
    dict(id="S03", loc="rice_field_horror", lead=.5,
         cam=[(0, (1300, 460, 1.3)), ("L07.end", (1300, 470, 1.5)), ("L08+1.2", (1300, 560, 1.6))],
         things=[dict(id="sala", x=1300, y=640, h=260, z=0)],
         actors=[dict(who="elder_grandma_thin", x=1300, y=665, act="creepy_beckon", talk=["L07"], look="camera")],
         fx=[("fog_low",), ("heartbeat_vignette", 0, None, {"bpm": 90})],
         sfx=[("sting_reveal", "L07", .7)]),
    dict(id="S04", loc="rice_field_horror", lead=.6, fade_out=1.5,
         cam=[(0, (1300, 560, 1.6)), ("L09", (1300, 600, 2.0)), ("L10", (1300, 430, 1.1))],
         things=[dict(id="sala", x=1300, y=640, h=260, z=0)],
         actors=[dict(who="elder_grandma_thin", x=1300, y=665, act="possessed_smile", shadow=False)],
         fx=[("fog_low",), ("flash_white", "L09.end-0.4")],
         sfx=[("sting_boom", "L09.end-0.4", 1.0)],
         shake=[("L09.end-0.4", .6, 14)]),
]

# ---------------------------------------------------------------- music cues: (sound_id, from, to, gain[, kwargs])  from/to = shot ids / line ids / seconds
MUSIC = [
    ("music_mystery", "S01", "S02.end", 0.3),
    ("drone_rise", "S03", "S04.end", 0.45),
]
