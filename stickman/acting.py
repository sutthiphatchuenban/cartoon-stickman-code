# -*- coding: utf-8 -*-
"""100 acting presets = body pose + face (Look) ready to use.

    from stickman import acting
    acting.draw(ctx, "teen_boy_spiky", "terrified", x, y, h, t=t, k=k)
    L, pose = acting.get("terrified", t)      # if you want to tweak before drawing

A preset changes over time (t) by itself: trembling, blinking, talking mouth, etc.
Use `talk=True` to make the mouth move while a line is spoken.
"""
import math
from .core import *
from . import characters
from .guardian_stage import stage

ACT = Registry()

def _a(id, th, tags, pose, demo=None, **look):
    params=dict(pose=pose, look=look)
    if demo:params["demo"]=demo
    ACT.add(id, th, tags, None, params, aspect=.55)

def get(act_id, t=0.0, seed=0, talk=False, gaze=None):
    a = ACT[act_id]
    lk = dict(a.params["look"])
    L = Look(t=t)
    for k_, v in lk.items():
        setattr(L, k_, v)
    if lk.get("auto_blink", True) and not lk.get("blink"):
        L.blink = blink_curve(t, seed)
    if lk.get("scan"):
        L.eye = (math.sin(t * 1.3 + seed) * .9, L.eye[1])
    if lk.get("dart"):
        L.eye = (math.copysign(.9, math.sin(t * 2.7 + seed)), L.eye[1])
    if talk:
        L.mouth = "talk"; L.mouth_amt = max(.6, L.mouth_amt)
    if gaze is not None:
        L.eye = gaze
    return L, a.params["pose"]

def draw(ctx, who, act_id, x, y, h, t=0.0, k=(1, 1, 1), seed=0, talk=False, gaze=None, **kw):
    L, pose = get(act_id, t, seed, talk, gaze)
    return characters.draw(ctx, who, x, y, h, t=t, k=k, look=L, pose=pose, **kw)

# ---------------------------------------------------------------- neutral / daily (20)
_a("neutral", "ยืนเฉย", ["daily"], "idle")
_a("listen_nod", "ฟังพยักหน้า", ["daily", "talk"], "idle", mouth="line", eye=(0, .3))
_a("talk_calm", "พูดปกติ", ["talk"], "talk_gesture", mouth="talk", mouth_amt=.6)
_a("talk_explain", "อธิบาย กางมือ", ["talk"], "explain", mouth="talk", mouth_amt=.7, brow="up")
_a("talk_whisper", "กระซิบ", ["talk", "secret"], "whisper", mouth="talk", mouth_amt=.3, eye=(.8, 0), brow="worried")
_a("talk_gossip", "ซุบซิบนินทา", ["talk", "gossip"], "cover_mouth", mouth="talk", mouth_amt=.4, eye=(.9, .2), squint=.3)
_a("think", "คิด เอามือเท้าคาง", ["daily", "think"], "chin_think", eye=(.6, -.8), mouth="line")
_a("confused", "งง เกาหัว", ["daily", "comic"], "scratch_head", eye=(.3, -.5), mouth="o", mouth_amt=.3, brow="up")
_a("wave_hello", "โบกมือทักทาย", ["daily", "happy"], "wave", mouth="smile")
_a("wai_greet", "ไหว้", ["daily", "polite", "thai"], "wai", mouth="smile", squint=.3)
_a("bow_respect", "ก้มคำนับ", ["polite"], "bow", eye=(0, .9), mouth="line")
_a("walk_normal", "เดินปกติ", ["move"], "walk")
_a("walk_happy", "เดินอารมณ์ดี", ["move", "happy"], "walk", mouth="smile")
_a("run_hurry", "วิ่งรีบ", ["move"], "run", mouth="open", mouth_amt=.4)
_a("sit_rest", "นั่งพัก", ["daily", "sit"], "sit")
_a("sit_floor", "นั่งพับเพียบ/ขัดสมาธิ", ["daily", "sit", "thai"], "sit_floor")
_a("eat", "กินข้าว", ["daily", "food"], "eat", mouth="line")
_a("cook_stir", "ทำอาหาร คน", ["daily", "food"], "stir", mouth="smile", eye=(.7, .5))
_a("sweep_floor", "กวาดบ้าน", ["daily", "chore"], "sweep", eye=(0, .8))
_a("read_book", "อ่านหนังสือ", ["daily"], "read", eye=(0, .9), mouth="line")
# ---------------------------------------------------------------- happy (12)
_a("smile", "ยิ้ม", ["happy"], "idle", mouth="smile")
_a("laugh", "หัวเราะ", ["happy", "comic"], "idle", mouth="open", mouth_amt=.9, squint=.85, auto_blink=False)
_a("grin_proud", "ยิ้มภูมิใจ เท้าเอว", ["happy"], "hands_hips", mouth="grin", brow="up")
_a("joy_jump", "ดีใจกระโดด", ["happy", "comic"], "jump_joy", mouth="open", mouth_amt=1, squint=.8, auto_blink=False)
_a("dance", "เต้น", ["happy", "comic"], "dance", mouth="grin", squint=.5)
_a("clap", "ปรบมือ", ["happy"], "clap", mouth="smile", squint=.4)
_a("shy", "เขิน", ["happy", "love"], "hands_behind", mouth="smile", blush=1, eye=(.6, .7))
_a("love_struck", "ตกหลุมรัก", ["love"], "hug_self", mouth="smile", blush=1, squint=.5, auto_blink=False)
_a("relieved", "โล่งใจ", ["happy"], "slump", mouth="smile", squint=.6, brow="sad")
_a("offer_gift", "ยื่นของให้", ["happy", "polite"], "offer", mouth="smile", eye=(.5, .3))
_a("thumbs_ok", "โอเค ชี้ขึ้น", ["happy"], "point_up", mouth="grin")
_a("salute", "ตะเบ๊ะ", ["army"], "salute", mouth="line", brow="angry")
# ---------------------------------------------------------------- sad (10)
_a("sad", "เศร้า", ["sad"], "slump", mouth="frown", brow="sad", eye=(0, .7))
_a("cry", "ร้องไห้", ["sad"], "cover_face", mouth="wail", mouth_amt=.5, tear=1, brow="sad", squint=.7)
_a("cry_open", "ร้องไห้โฮ", ["sad"], "idle", mouth="wail", mouth_amt=.9, tear=1, squint=.9, brow="sad", auto_blink=False)
_a("teary", "น้ำตาคลอ", ["sad"], "idle", mouth="tremble", tear=.8, brow="sad", eye=(0, .4))
_a("grief_kneel", "คุกเข่าเสียใจ", ["sad", "funeral"], "kneel", mouth="frown", tear=1, brow="sad", eye=(0, 1))
_a("pray", "ไหว้พระ อธิษฐาน", ["spiritual", "thai"], "kneel_pray", squint=1, auto_blink=False, mouth="line")
_a("lonely", "เหงา นั่งกอดเข่า", ["sad"], "sit_floor", mouth="frown", eye=(-.4, .8), brow="sad")
_a("tired", "เหนื่อย", ["sad", "daily"], "slump", mouth="line", squint=.55, sweat=.8)
_a("yawn", "หาว ง่วง", ["daily", "comic"], "yawn", mouth="o", mouth_amt=1, squint=.9, auto_blink=False)
_a("sigh", "ถอนหายใจ", ["sad"], "idle", mouth="o", mouth_amt=.2, squint=.5, brow="sad")
# ---------------------------------------------------------------- anger (8)
_a("angry", "โกรธ", ["angry"], "hands_hips", mouth="frown", brow="angry", redface=True)
_a("shout", "ตะโกนด่า", ["angry"], "fist_shake", mouth="open", mouth_amt=1, brow="angry")
_a("point_accuse", "ชี้หน้าว่า", ["angry", "talk"], "point_forward", mouth="talk", mouth_amt=.9, brow="angry")
_a("arms_crossed_annoyed", "กอดอกไม่พอใจ", ["angry"], "arms_crossed", mouth="frown", brow="angry", squint=.3)
_a("glare", "จ้องเขม็ง", ["angry", "suspicious"], "idle", mouth="line", brow="angry", squint=.45, auto_blink=False)
_a("clench_fists", "กำหมัดแน่น", ["angry", "brave"], "fists", mouth="teeth", brow="angry")
_a("smirk_evil", "ยิ้มเยาะ ร้ายๆ", ["evil"], "arms_crossed", mouth="smirk", brow="angry", squint=.35)
_a("stern_warn", "เตือนเสียงเข้ม (ผู้ใหญ่)", ["talk", "warning"], "point_up", mouth="talk", mouth_amt=.6, brow="angry")
# ---------------------------------------------------------------- surprise / suspicion (12)
_a("surprised", "ตกใจเล็กน้อย", ["surprise"], "idle", mouth="o", mouth_amt=.6, brow="up", pupil=.8)
_a("shocked", "ช็อก ยกมือ", ["surprise", "fear"], "shock", mouth="open", mouth_amt=1, brow="up", pupil=.6, auto_blink=False)
_a("gasp_cover", "อ้าปากค้าง ปิดปาก", ["surprise", "fear"], "cover_mouth2", brow="up", pupil=.7, auto_blink=False)
_a("suspicious", "สงสัย จ้องมอง", ["suspicious"], "chin_think", squint=.45, brow="angry", eye=(.8, 0), mouth="line")
_a("side_eye", "เหลือบมองข้าง", ["suspicious"], "idle", eye=(1, .1), mouth="line", brow="worried")
_a("look_around", "มองซ้ายขวา", ["suspicious", "fear"], "look_around", scan=True, mouth="line", brow="worried")
_a("listen_hard", "เงี่ยหูฟัง", ["suspicious", "fear"], "listen", eye=(.9, -.2), mouth="line", brow="up")
_a("peek", "แอบมอง", ["suspicious", "fear"], "peek", eye=(1, 0), mouth="line", brow="worried")
_a("realize", "นึกออก! ชี้ขึ้น", ["surprise", "think"], "point_up", mouth="o", mouth_amt=.6, brow="up")
_a("facepalm", "เอามือกุมหน้า", ["comic"], "facepalm", mouth="frown", squint=.8)
_a("shrug", "ยักไหล่", ["comic"], "shrug", mouth="smirk", brow="up")
_a("check_time", "ดูนาฬิกา", ["daily"], "check_watch", eye=(-.3, .9), mouth="line")
# ---------------------------------------------------------------- fear / horror (18)
_a("uneasy", "ไม่สบายใจ", ["fear"], "hands_behind", mouth="line", brow="worried", sweat=.6, eye=(.5, .2))
_a("nervous", "ประหม่า เหงื่อตก", ["fear"], "idle", mouth="tremble", brow="worried", sweat=1)
_a("scared", "กลัว", ["fear"], "hug_self", mouth="tremble", brow="worried", sweat=1, pupil=.75, shake=.6)
_a("terrified", "กลัวสุดขีด ตัวสั่น", ["fear", "horror"], "cower", mouth="tremble", brow="worried", sweat=1, pupil=.5, shake=1, auto_blink=False)
_a("frozen_stare", "ตัวแข็ง จ้องไม่กะพริบ", ["fear", "horror"], "stand", mouth="line", pupil=.55, sweat=1, auto_blink=False, brow="up")
_a("scream", "กรีดร้อง", ["fear", "horror"], "scream", mouth="wail", mouth_amt=1, pupil=.45, brow="up", shake=1, auto_blink=False)
_a("cover_eyes", "ปิดตาไม่กล้ามอง", ["fear"], "cover_eyes", mouth="tremble", sweat=1)
_a("cover_ears", "ปิดหู", ["fear"], "cover_ears", mouth="tremble", squint=1, auto_blink=False, brow="worried")
_a("hold_breath", "กลั้นหายใจ", ["fear", "hide"], "cover_mouth2", pupil=.7, sweat=1, auto_blink=False, brow="worried")
_a("tiptoe_sneak", "ย่องเบาๆ", ["fear", "hide", "move"], "tiptoe", mouth="line", brow="worried", dart=True, sweat=.6)
_a("walk_scared", "เดินกลัวๆ", ["fear", "move"], "walk_scared", mouth="tremble", brow="worried", dart=True, sweat=1)
_a("run_panic", "วิ่งหนีป่าราบ", ["fear", "move", "comic"], "run_panic", mouth="wail", mouth_amt=1, pupil=.5, auto_blink=False)
_a("back_away", "ถอยหลังกลัว", ["fear"], "hands_up", mouth="tremble", brow="up", pupil=.6, sweat=1)
_a("hide_crouch", "หมอบซ่อน", ["fear", "hide"], "squat", mouth="line", brow="worried", dart=True, sweat=1)
_a("lie_awake", "นอนลืมตาโพลง", ["fear", "night"], "lie_down", pupil=.7, auto_blink=False, mouth="line")
_a("sleep", "นอนหลับ", ["daily", "night"], "lie_down", squint=1, auto_blink=False, mouth="line")
_a("stagger_faint", "เซจะเป็นลม", ["fear", "sick"], "stagger", squint=.6, mouth="o", mouth_amt=.4, sweat=1)
_a("hold_lamp_scared", "ถือตะเกียงส่อง กลัวๆ", ["fear", "night"], "hold_lamp_up", mouth="tremble", brow="worried", dart=True, sweat=.8)
# ---------------------------------------------------------------- brave / action (8)
_a("brave_stand", "ยืนหยัดกล้าหาญ", ["brave"], "guard", mouth="line", brow="angry")
_a("determined", "มุ่งมั่น", ["brave"], "fists", mouth="line", brow="angry", eye=(.3, 0))
_a("reach_out", "เอื้อมมือ", ["action"], "reach_forward", mouth="o", mouth_amt=.3, eye=(.2, .2), brow="worried")
_a("reach_up", "เอื้อมหยิบข้างบน", ["action"], "reach_up", eye=(.3, -1))
_a("pick_up", "ก้มหยิบของ", ["action"], "pick_up", eye=(0, 1))
_a("knock_door", "เคาะประตู", ["action"], "knock", mouth="line", brow="worried")
_a("push_door", "ผลักประตู", ["action"], "push", mouth="teeth", brow="worried")
_a("carry_box", "ยกของ", ["action"], "carry_box", mouth="teeth", sweat=.6)
# ---------------------------------------------------------------- supernatural states (8)
_a("possessed", "ถูกสิง ตาขาว", ["horror", "possessed"], "possessed", dead=True, mouth="grin", auto_blink=False)
_a("possessed_smile", "ยิ้มแปลกๆ ไม่กะพริบ", ["horror", "creepy"], "stand", mouth="grin", auto_blink=False, eye=(0, 0), pupil=1)
_a("sleepwalk", "เดินละเมอ", ["horror", "night"], "zombie", squint=1, auto_blink=False, mouth="o", mouth_amt=.3)
_a("trance", "ตกอยู่ในภวังค์", ["horror", "creepy"], "stand", dead=True, mouth="line", auto_blink=False)
_a("creepy_beckon", "กวักมือเรียก หลอนๆ", ["horror", "creepy"], "beckon", mouth="smile", auto_blink=False, pupil=1)
_a("chant", "ท่องคาถา", ["spiritual"], "wai", squint=1, mouth="talk", mouth_amt=.4, auto_blink=False)
_a("shaman_point", "หมอผีชี้ไล่", ["spiritual", "brave"], "point_forward", mouth="open", mouth_amt=.8, brow="angry")
_a("phone_call", "คุยโทรศัพท์", ["daily", "modern"], "phone", mouth="talk", mouth_amt=.5)
# ---------------------------------------------------------------- extra daily (4)
_a("stretch_wake", "บิดขี้เกียจตื่นนอน", ["daily", "morning"], "stretch", mouth="o", mouth_amt=.6, squint=.8, auto_blink=False)
_a("comb_hair", "หวีผม", ["daily"], "comb_hair", mouth="smile", eye=(1, .2), squint=.3)
_a("beckon_friendly", "กวักมือเรียก", ["daily", "happy"], "beckon", mouth="smile")
_a("point_left", "ชี้ไปทางซ้าย", ["talk"], "point_left", mouth="talk", mouth_amt=.5, eye=(-1, 0))

REG = ACT

for action, label, gesture in [
    ("welcome","ทักทาย","wave"),("answer","ตอบคำถาม","explain"),("wait","รอ","hands_behind"),
    ("inspect","พิจารณา","chin_think"),("approach","เดินเข้าไป","walk"),("sit_by","นั่งข้าง ๆ","sit"),
    ("present","ยื่นของ","offer"),("listen_to","ฟัง","listen"),("turn_back","เหลียวมอง","look_around"),
    ("signal","ส่งสัญญาณ","point_up"),
]:
    for mood, thai, look in [
        ("hopeful","อย่างมีหวัง",dict(mouth="smile",brow="up",eye=(.35,-.6))),
        ("doubtful","อย่างกังขา",dict(mouth="line",brow="worried",squint=.46,eye=(.8,.1))),
        ("flustered","อย่างประหม่า",dict(mouth="o",blush=.85,sweat=.6,dart=True)),
        ("weary","อย่างอ่อนล้า",dict(mouth="frown",brow="sad",squint=.64)),
        ("delighted","ด้วยความยินดี",dict(mouth="grin",squint=.62,blush=.55)),
        ("vigilant","อย่างระวังตัว",dict(mouth="line",brow="angry",pupil=.72,scan=True)),
        ("tearful","ทั้งน้ำตา",dict(tear=.9,brow="sad",mouth="tremble")),
        ("amazed","อย่างทึ่ง",dict(brow="up",mouth="o",mouth_amt=.85,pupil=.68)),
        ("embarrassed","อย่างเขินอาย",dict(eye=(-.8,.6),blush=1,mouth="smile")),
        ("resolute","อย่างมุ่งมั่น",dict(brow="angry",mouth="teeth",squint=.18)),
    ]:
        _a(f"{action}_{mood}",f"{label}{thai}",[action,mood,"reaction"],gesture,**look)

_BEATS={
 "museum":("read ตรวจทะเบียน","pick_up เก็บชิ้นส่วน","chin_think เทียบหลักฐาน","point_forward ชี้รอยแตก","offer ส่งคืนวัตถุ"),
 "rail":("check_watch ตรวจเวลา","wave ให้สัญญาณ","carry_box ยกสัมภาระ","knock เคาะห้องโดยสาร","listen ฟังประกาศ"),
 "arena":("stretch ยืดกล้ามเนื้อ","squat เตรียมออกตัว","run วิ่งเข้าเส้นชัย","hands_up ชูมือฉลอง","clap ปรบมือให้ทีม"),
 "orbital":("reach_up เอื้อมแผงเหนือหัว","push ดันช่องประตู","point_up ชี้วัตถุบนฟ้า","guard ทรงตัว","phone ติดต่อยานแม่"),
 "reef":("look_around มองหาฝูงปลา","reach_forward เอื้อมหาเปลือกหอย","kneel คุกเข่าสำรวจ","beckon เรียกเพื่อนมาดู","shrug หาไม่พบ"),
 "bakery":("stir กวนส่วนผสม","eat ชิมขนม","carry_box ยกถาดอบ","offer เสิร์ฟขนม","check_watch จับเวลาอบ"),
 "theatre":("bow คำนับผู้ชม","whisper กระซิบบท","dance ซ้อมเต้น","cover_face เล่นฉากเศร้า","wave ทักทายผู้ชม"),
 "weather":("point_up ชี้เมฆฝน","read อ่านค่ามาตร","cover_ears ปิดหูเมื่อฟ้าร้อง","explain รายงานพยากรณ์","run วิ่งหลบฝน"),
 "print":("read พิสูจน์อักษร","push ดันแท่นพิมพ์","pick_up เก็บตัวพิมพ์","point_left ชี้คำผิด","offer ส่งต้นฉบับ"),
 "rescue":("look_around มองหาเส้นทาง","listen ฟังเสียงตอบ","reach_forward ยื่นมือช่วย","squat ย่อตรวจรอยเท้า","wave โบกเรียกทีม"),
}
for wi,(world,beats) in enumerate(_BEATS.items()):
    for j,beat in enumerate(beats):
        pose,label=beat.split(" ",1)
        for n,(variant,thai) in enumerate((("steady","อย่างตั้งใจ"),("urgent","อย่างเร่งด่วน"))):
            eye=((-.72 if wi%2 else .72)*(1-.09*j),-.88+wi*.177+j*.018)
            _a(f"{world}_{pose}_{variant}",label+thai,[world,variant],pose,eye=eye,
               mouth=("o" if n else "line"),mouth_amt=.35+.05*j,brow="worried" if n else "up",
               squint=.04*(j+1) if n else .025*(wi+1),sweat=.7 if n else 0)

for pose,beat in (
    ("wave","ส่งสัญญาณ"),("wai","ขอความร่วมมือ"),("bow","ขอบคุณทีม"),("walk","เดินตรวจพื้นที่"),
    ("run","เร่งไปที่จุดนัด"),("sit","นั่งเฝ้ายาม"),("sit_floor","นั่งรอเพื่อน"),("read","อ่านแผน"),
    ("offer","ส่งแกนพลัง"),("chin_think","ทบทวนเบาะแส"),("scratch_head","แก้ปริศนา"),
    ("hands_hips","ยืนประเมิน"),("jump_joy","กระโดดรับข่าว"),("clap","ปรบมือให้ทีม"),
    ("point_up","ชี้ไปบนฟ้า"),("salute","รายงานตัว"),("slump","พักหลังภารกิจ"),
    ("kneel","ย่อตรวจพื้น"),("reach_forward","ยื่นมือประสานพลัง"),("listen","ฟังสัญญาณ"),
    ("beckon","เรียกเพื่อน"),("shrug","ตอบคำถาม"),("guard","ตั้งหลัก"),("reach_up","เอื้อมรับแกน"),
    ("push","เปิดทาง"),("stretch","ยืดตัวเตรียมพร้อม"),("squat","ย่อตั้งท่า"),
    ("carry_box","ขนเสบียง"),("whisper","กระซิบแผน"),("look_around","สำรวจรอบตัว"),
):
    for mood,label,face in (
        ("decipher","ขณะถอดรหัส",dict(eye=(-.8,.65),squint=.55,mouth="o")),
        ("reunited","เมื่อพบเพื่อน",dict(eye=(.8,-.4),tear=.65,mouth="grin")),
        ("outnumbered","เมื่อเสียเปรียบ",dict(dart=True,sweat=.9,brow="worried",mouth="teeth")),
        ("uplift","เพื่อให้กำลังใจ",dict(brow="up",mouth="grin",blush=.6,eye=(.6,.4))),
        ("vow","ขณะให้คำมั่น",dict(brow="angry",eye=(0,-.8),mouth="talk",mouth_amt=.8)),
        ("dazzled","เมื่อแสงวาบ",dict(squint=.90,mouth="o",mouth_amt=.90)),
        ("eavesdrop","เมื่อได้ยินเสียงไกล",dict(eye=(-.95,-.55),brow="up",mouth="line")),
        ("chill","เมื่อพลังเย็นผ่าน",dict(mouth="tremble",squint=.3,eye=(.8,.8))),
        ("betrayed","เมื่อรู้ความลับ",dict(brow="sad",tear=1,mouth="wail",mouth_amt=.8)),
        ("wonder","เมื่อเห็นพลังใหม่",dict(brow="up",pupil=.57,eye=(.55,-.9),mouth="o")),
    ):
        score = f"mission_{pose}_{mood}"
        characters.POSES[score] = stage(characters.POSES[pose], pose, mood)
        _a(score,beat+label,["superhero",pose,mood],score,**face)

from . import vignette_motion
vignette_motion.install(_a,characters.POSES)
from . import exp_acting
exp_acting.install(_a, characters.POSES)
