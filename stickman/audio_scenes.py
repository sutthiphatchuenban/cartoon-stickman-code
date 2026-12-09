"""Layered sound perspectives and hand-performed material gestures."""
import math
from .audio_stage import Stage

# Three independent sources per place: room tone, nearby activity, distant answer.
# A source has a timbre, register, event length, recurrence and a pitch contour.
_PLACES = (
    ("ferry_slip","ท่าข้ามฟาก",("motor",72,1.8,2.4,(1,.93)),("wheel",118,.58,1.3,(1,1.35)),("pipe",218,.95,3,(1,.75))),
    ("print_room","ห้องพิมพ์",("wheel",86,1.1,1.5,(1,1.02)),("ratchet",417,.34,.81,(1,.8,1.1)),("paper",670,.43,2.1,(1,.82))),
    ("rice_terrace","นาขั้นบันได",("pipe",125,2.3,3.2,(1,1.12)),("call",1190,.32,1.25,(1,1.33,1.15)),("bubble",370,.17,1.9,(1,.71,1.4))),
    ("cold_store","ห้องเย็น",("hum",88,2.6,3,(1,.98)),("motor",164,.83,2.2,(1,1.13)),("snap",540,.08,1.65,(1,.67))),
    ("canal_lock","ประตูคลอง",("wheel",60,1.5,2.7,(1,1.12)),("bubble",249,.3,.89,(1,1.6,.7)),("rub",192,.76,3.4,(1,.9))),
    ("aviary","กรงนกใหญ่",("pipe",230,1.65,2.5,(1,1.06)),("call",1520,.3,.86,(1,.8,1.18)),("call",775,.54,1.9,(1,1.33))),
    ("night_ward","หอพักผู้ป่วย",("hum",108,2.8,3.5,(1,1.008)),("tine",620,.19,1.6,(1,1)),("wheel",136,.72,3,(1,1.28))),
    ("upstairs_flat","ห้องชั้นบน",("bow",72,2.1,3.1,(1,1.04)),("skin",82,.18,.79,(1,.83,1.2)),("rub",280,.48,2.6,(1,1.2))),
    ("teahouse","โรงน้ำชา",("hum",134,2.3,3.2,(1,.97)),("bell",744,.27,1.45,(1,1.5,.9)),("bubble",316,.19,.91,(1,1.27))),
    ("tram_shelter","ที่พักรถราง",("motor",65,2.2,2.94,(1,1.3)),("bell",825,.51,2.3,(1,.82)),("wheel",187,.93,1.75,(1,.77))),
    ("rope_bridge","สะพานเชือก",("rub",97,1.38,2.9,(1,.86)),("wood",176,.21,1.1,(1,.78,1.12)),("call",910,.49,2.3,(1,1.24))),
    ("cave_pool","แอ่งน้ำในถ้ำ",("choir",92,2.5,3.7,(1,1.05)),("bubble",522,.31,1.43,(1,.74,1.17)),("pipe",172,.82,2.8,(1,1.49))),
    ("projection_booth","ห้องฉายหนัง",("motor",90,2,2.24,(1,.995)),("ratchet",613,.38,.72,(1,1.08)),("spring",227,.34,2.7,(1,.76))),
    ("boatyard","อู่เรือ",("wheel",106,1.41,2.4,(1,.81)),("wood",224,.22,.93,(1,1.2,.95)),("brush",565,.59,2.1,(1,.85))),
    ("greenhouse","เรือนกระจก",("hum",151,1.94,3,(1,1.016)),("bubble",411,.18,1.16,(1,.76,1.3)),("call",1150,.38,2.2,(1,1.4))),
)

# Rates (period multipliers), entrances in seconds and camera movement.
_PERSPECTIVES = (
    ("establish","เปิดฉาก",(1,1,1),(0,.66,1.53),"wide"),
    ("doorway","ฟังจากประตู",(1.3,1.52,.88),(.53,1.1,0),"threshold"),
    ("near_work","ใกล้กิจกรรม",(1.6,.61,2.1),(.48,0,1.9),"near"),
    ("after_hours","นอกเวลา",(1.22,3.1,2.35),(0,2.2,1.3),"still"),
    ("crossing","เดินผ่าน",(1.1,.83,1.27),(.26,0,.92),"cross"),
    ("far_reply","เสียงไกลขานรับ",(1.7,1.25,.78),(.88,.52,0),"far"),
    ("stirring","เริ่มคึกคัก",(1.19,.86,.92),(0,1.3,2.1),"wake"),
    ("dying_away","ค่อยสงบ",(1.2,1.09,1.62),(.1,0,.45),"wane"),
    ("interruption","ช่วงชะงัก",(1,1.04,1.14),(.32,0,.73),"gap"),
    ("alternating","เสียงผลัดกัน",(1.43,.95,.97),(.65,0,1.16),"relay"),
)


def _scene(stage,d,place,perspective):
    _,_,rates,starts,move = perspective
    scale = min(1,d/5)
    for lane,(v,hz,span,period,pitches) in enumerate(place[2:]):
        at = starts[lane]*scale
        i = 0
        while at < d:
            pos = at/d
            pan = (-.13,-.54,.59)[lane]
            weight = (.46,.94,.58)[lane]
            if move=="cross":
                pan = .84*math.sin(5.1*pos-.9+lane)
                weight *= .44+.72*(1-abs(pan))
            elif move=="threshold":
                weight *= (.52,.56,1.28)[lane]
                pan = .5+.26*pan
            elif move=="near":
                weight *= (.62,1.4,.51)[lane]
            elif move=="far":
                weight *= (.56,.55,1.35)[lane]
            elif move=="wake":
                weight *= .22+1.12*pos if lane else .8
            elif move=="wane":
                weight *= 1.3-pos if lane else .64
            elif move=="gap" and .33<pos<.65:
                weight *= .23 if not lane else 0
            elif move=="relay" and lane and (int(pos*6)+lane)%2==0:
                weight *= .12
            elif move=="still":
                weight *= (.78,.46,.74)[lane]
            f = hz*pitches[i%len(pitches)]*stage.rng.uniform(.984,1.016)
            stage.emit(v,at,span*scale,f,weight,pan)
            if move in ("far","threshold") and lane==2:
                stage.emit(v,at+.135*scale,span*scale*.86,f*.998,weight*.32,-pan)
            at += period*rates[lane]*scale*stage.rng.uniform(.86,1.18)
            i += 1


# A/B/C are three physically different contacts. Upper case accents; '-' holds
# the preceding gesture, '.' leaves a rest. Each named action has its own take.
_FOLEY = (
    ("zipper","ซิป",(("ratchet",740),("cloth",510),("snap",890)),
     "open:bA--c close:B.a-aC snag:a.a.Bc free:b..AAc pocket:cBa cuff:b-ac bag:B--A-C tug:c.aB test:a..a.c stow:A-bbC"),
    ("ceramic_lid","ฝาเซรามิก",(("bell",714),("rub",234),("wood",361)),
     "lift:Ba..c seat:c..Ab turn:b--bA wobble:a.ca.C peek:ba..ac stack:C.aA slide:B--ca misalign:c.acA catch:A.cB settle:Cac.a"),
    ("paper_map","แผนที่กระดาษ",(("paper",941),("cloth",545),("snap",787)),
     "unfold:bA-a crease:a.B--c refold:A.baC flatten:C.b--b fan:a-a-aA tear:cA--c flutter:a.a.aa unroll:b--aaA tuck:aCb pocket:Bac.b"),
    ("desk_drawer","ลิ้นชักโต๊ะ",(("wheel",117),("wood",183),("rub",342)),
     "open:bA--c close:c-aB jam:a.c.b loose:b.baC ease:C--a.b shove:aAB search:a-b.bA halfway:B.a-c rattle:bcb.ba release:C.ba-"),
    ("keyring","พวงกุญแจ",(("bell",1115),("snap",678),("ratchet",408)),
     "select:a.ba.c insert:b.cA turn:C--b unlock:bCa.b remove:c.ba swing:A..a.A drop:Baaba pocket:aac.B sort:a.ba.ab handoff:ba..Ab"),
    ("roller_blind","ม่านม้วน",(("wheel",181),("cloth",631),("spring",390)),
     "lower:cA--b raise:Ba-aC tug:b.Ca latch:a.bC slip:Caa--b billow:b--b.a stop:a--C fold:Bba.b reset:c.cAB release:Cb.a-"),
    ("stapler","เครื่องเย็บกระดาษ",(("snap",612),("spring",284),("paper",717)),
     "press:cA.b reload:B-c.a jam:a.b.a clear:bB.ca crimp:caA. slide:c--aB double:aB.aB open:B--ca shut:c.Ba test:b.a..A"),
    ("bicycle_pump","ที่สูบลม",(("rub",174),("cloth",860),("skin",107)),
     "extend:cA--b compress:b-aC prime:aB.aC unhook:c.bA attach:B.c.c pump:aBcaBC leak:b--.ac stow:a.cC full_stroke:A--B-C short_stroke:ac.ac"),
    ("tape_reel","ม้วนเทป",(("wheel",213),("paper",795),("snap",621)),
     "spool:cA--b peel:bB--a cut:b--C mount:C.ac rewind:A-a-ac thread:b.c.a stall:a..ca splice:c.bC press:B-c.b unseat:c..BA"),
    ("lunchbox","กล่องข้าว",(("snap",804),("skin",143),("bell",523)),
     "unclip:a.aC lift:c.b.A lid_on:B.ca close:b.Aa shake:cabcab pack:b..cA nudge:b-a.c set_down:Bc..a clasp:c.baA rattle:aca.ca"),
    ("wicker_basket","ตะกร้าหวาย",(("rub",258),("grit",646),("wood",187)),
     "lift:bA-c shift:a--bc drag:cB--a set_down:b.Ca flex:aA.a catch:Ca.b load:c.bcB tip:A-ccb scrape:B--ac handle:b.a-c"),
    ("suitcase","กระเป๋าเดินทาง",(("wheel",139),("ratchet",576),("skin",89)),
     "roll:C.a--a park:a--C unzip:cB--a latch:b.cC tip:a.c.c lift:c-bC corner:aA..c bump:a.caC unpack:Bc.c zip_up:a-bBC"),
    ("glass_bottle","ขวดแก้ว",(("bell",834),("bubble",329),("rub",380)),
     "uncork:C-a.b pour:ab-bbB drain:b..b.a fill:ba.bbA cap:c--aC swirl:b-b.ac clink:A..aa place:a.Ca tilt:c.b-a empty:Bb..a"),
    ("file_cabinet","ตู้เก็บแฟ้ม",(("wheel",95),("paper",760),("spring",262)),
     "open:cA--b rummage:b.bBba extract:b--cA refile:a.B-b close:b-aC lock:C..ca stuck:a.ca.a pull:C.a--a index:bbb.ab release:c.Ca-"),
    ("shoe_on_gravel","รองเท้าบนกรวด",(("grit",632),("skin",86),("rub",195)),
     "plant:Ba.c pivot:bC--a shuffle:a-ba-b scuff:A--.b skid:baA--c hop:b..Ba creep:a..b-a stumble:ba.Bac toe_drag:cA--b heel_turn:B.c-a"),
)
_ACTIONS = dict(item.split(":") for item in (
    "open:เปิด close:ปิด snag:ติดขัด free:แกะออก pocket:ใส่กระเป๋า cuff:รูดปลายแขน bag:รูดกระเป๋า tug:กระตุก test:ลองใช้ stow:เก็บ "
    "lift:ยก seat:วางลงร่อง turn:หมุน wobble:โยก peek:แง้มดู stack:ซ้อน slide:เลื่อน misalign:วางไม่ตรง catch:รับไว้ settle:วางนิ่ง "
    "unfold:คลี่ crease:กรีดรอยพับ refold:พับกลับ flatten:รีดเรียบ fan:พัด tear:ฉีก flutter:สะบัด unroll:คลายม้วน tuck:สอดเก็บ "
    "jam:ค้าง loose:หลวม ease:ขยับเบาๆ shove:ผลัก search:ค้น halfway:ค้างครึ่งทาง rattle:เขย่า release:ปล่อย "
    "select:เลือก insert:เสียบ unlock:ปลดล็อก remove:ดึงออก swing:แกว่ง drop:หล่น sort:คัด handoff:ส่งต่อ "
    "lower:ดึงลง raise:ยกขึ้น latch:ลงสลัก slip:ลื่นหลุด billow:พองลม stop:หยุด fold:พับ reset:จัดใหม่ "
    "press:กด reload:เติม clear:แก้ติด crimp:หนีบ double:กดสองครั้ง shut:งับปิด extend:ชักออก compress:กดลง prime:สูบไล่ลม unhook:ปลด "
    "attach:ต่อหัว pump:สูบ leak:รั่ว full_stroke:ชักยาว short_stroke:ชักสั้น spool:กรอม้วน peel:ลอก cut:ตัด mount:ใส่แกน rewind:กรอกลับ "
    "thread:ร้อย stall:ฝืดหยุด splice:ต่อเทป unseat:ถอดแกน unclip:ปลดคลิป lid_on:ครอบฝา shake:เขย่า pack:จัดใส่ nudge:ดัน "
    "set_down:วางลง clasp:กดตัวล็อก shift:ขยับ drag:ลาก flex:บิดให้ตัว load:ใส่ของ tip:เอียง scrape:ครูด handle:ขยับหูหิ้ว "
    "roll:เข็น park:จอด unzip:รูดเปิด corner:เลี้ยวมุม bump:กระแทก unpack:รื้อของ zip_up:รูดปิด uncork:เปิดจุก pour:ริน drain:ไหลออก "
    "fill:เติมน้ำ cap:ปิดฝา swirl:แกว่งน้ำ clink:กระทบแก้ว place:วาง tilt:ตะแคง empty:เทหมด rummage:รื้อค้น "
    "extract:หยิบแฟ้ม refile:เก็บแฟ้ม lock:ล็อก stuck:ติดราง pull:ดึง index:พลิกดัชนี plant:ลงเท้า pivot:หมุนตัว shuffle:ซอยเท้า "
    "scuff:เตะครูด skid:ไถล hop:กระโดด creep:ย่อง stumble:สะดุด toe_drag:ลากปลายเท้า heel_turn:หมุนส้น").split())


def _gesture(stage,d,kit,score):
    unit = min(d,2.2)/len(score)
    for i,c in enumerate(score):
        if c in ".-":
            continue
        lane = "abc".index(c.lower())
        v,hz = kit[lane]
        accent = c.isupper()
        held = len(score[i+1:])-len(score[i+1:].lstrip("-"))
        length = (1+held)*unit*(1.12 if accent else .79)
        if v in ("snap","skin","wood"):
            length = min(length,.19)
        stage.emit(v,i*unit,length,hz*stage.rng.uniform(.95,1.05)*(.88 if accent else 1.04),
                   .98 if accent else .6, -.38+.21*lane+.18*i/len(score))


def register(sound,sr):
    for place in _PLACES:
        for perspective in _PERSPECTIVES:
            @sound(f"audio_scene_{place[0]}_{perspective[0]}",f"{place[1]} — {perspective[1]}",
                   ["ambience",place[0],perspective[0]],7.5,True)
            def play(d,seed,_p=place,_view=perspective,**_):
                stage = Stage(d,sr,seed)
                _scene(stage,d,_p,_view)
                return stage.finish()
    for name,label,kit,actions in _FOLEY:
        for item in actions.split():
            action,score = item.split(":")
            @sound(f"audio_foley_{name}_{action}",f"{label} — {_ACTIONS[action]}",["foley",name,action],
                   .22*len(score))
            def play(d,seed,_kit=kit,_score=score,**_):
                stage = Stage(d,sr,seed)
                _gesture(stage,d,_kit,_score)
                return stage.finish()
