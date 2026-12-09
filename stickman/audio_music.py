"""Compact scores: time is in pulses, pitch in semitones above the cue's tonic."""
from .audio_stage import Stage

# Cue, label, tonic Hz, pulse seconds, (entrance, degree) pairs, harmonic roots.
_THEMES = (
    ("lost_letter","จดหมายที่หาย",220,.39,((0,7),(2,3),(3,2),(5,0),(7,-2)),(0,-5,-2,0)),
    ("first_ferry","เรือเที่ยวแรก",196,.31,((0,0),(1,4),(2,7),(4,9),(6,7)),(0,5,9,7)),
    ("mirror_alibi","เงาในกระจก",233,.34,((0,0),(1,1),(3,6),(4,5),(7,1)),(0,1,-6,-5)),
    ("kitchen_waltz","วอลทซ์ในครัว",247,.28,((0,4),(1,7),(2,9),(3,5),(5,2)),(0,5,7,0)),
    ("winter_window","หน้าต่างฤดูหนาว",207.65,.49,((0,12),(3,9),(4,5),(6,7)),(0,-3,5,7)),
    ("clockmaker","ช่างนาฬิกา",261.63,.24,((0,0),(1,7),(3,3),(4,10),(5,7),(7,2)),(0,3,-2,7)),
    ("return_address","ที่อยู่ผู้ส่ง",174.61,.43,((0,2),(2,5),(4,4),(5,0),(7,-3)),(0,-3,5,0)),
    ("rooftop_vow","คำสัญญาบนดาดฟ้า",185,.37,((0,-5),(2,0),(3,7),(5,11),(6,9)),(0,4,9,7)),
    ("empty_platform","ชานชาลาว่าง",164.81,.46,((0,7),(3,6),(4,2),(7,0)),(0,-1,-5,-2)),
    ("folded_map","แผนที่พับ",293.66,.25,((0,2),(1,0),(2,5),(4,7),(5,4),(7,9)),(0,5,2,7)),
    ("lantern_launch","ปล่อยโคม",196,.4,((0,0),(2,2),(3,7),(5,12),(7,14)),(0,2,5,7)),
    ("wrong_floor","ผิดชั้น",220,.29,((0,3),(1,1),(2,0),(5,6),(6,1)),(0,6,1,-2)),
    ("home_movies","หนังเก่าของบ้าน",233,.42,((0,4),(2,2),(3,-3),(4,0),(6,7)),(0,-3,5,0)),
    ("sandbar","สันทราย",146.83,.38,((0,7),(2,10),(4,5),(6,3),(7,0)),(0,3,-5,0)),
    ("curtain_bow","โค้งปิดม่าน",261.63,.32,((0,7),(1,12),(3,9),(4,5),(6,4),(7,0)),(0,5,7,0)),
)

# Lead, underpinning, tempo multiplier and arrangement label.
_ARR = (
    ("duet","คู่ประสาน","bow","harp",1),
    ("round","ไล่ทำนอง","reed","pipe",.92),
    ("pedal","เสียงยืนพื้น","pipe","hum",1.17),
    ("broken_chords","คอร์ดกระจาย","tine","harp",.87),
    ("lullaby","กล่อมนอน","harp","choir",1.34),
    ("procession","ขบวนเดิน","reed","skin",.96),
    ("reflection","เสียงสะท้อนกลับ","bell","bow",1.12),
    ("suspension","ค้างเสียง","choir","tine",1.21),
    ("pizzicato","ดีดสลับมือ","harp","wood",.76),
    ("chorale","ประสานหมู่","bow","choir",1.27),
)


def _score(stage,d,theme,arr):
    _,_,hz,tick,notes,roots = theme
    form,_,lead,back,pace = arr
    meter = 6 if theme[0]=="kitchen_waltz" else 8
    beat = min(tick*pace,d/(meter*2))
    for bar in range(max(1,round(d/(meter*beat)) + 1)):
        base = bar*meter*beat
        if base >= d:
            break
        root = roots[bar%4]
        def note(v,b,k,span,g,p):
            stage.emit(v,base+b*beat,span*beat,hz*2**(k/12),g,p)
        for i,(b,k) in enumerate(notes):
            end = notes[i+1][0] if i+1<len(notes) else meter
            k += root
            if form=="reflection":
                k = root+notes[-1-i][1]
            note(lead,b,k,(end-b)*(.62 if form in ("pizzicato","procession") else 1),.68,
                 .38*(-1)**i if form=="pizzicato" else -.24)
            if form=="duet":
                note(back,b+.32,k-(3 if i%2 else 7),end-b,.51,.5)
            elif form=="round":
                note(back,b+1.5,k-7,end-b,.53,.52)
            elif form=="reflection":
                note(back,b+.63,root+notes[i][1]-12,end-b,.46,.39)
            elif form=="suspension" and i%2==0:
                note(back,b+.45,k+7,2,.61,.46)
        if form=="broken_chords":
            for b in range(meter*2):
                note(back,b/2,root+(-12,-5,0,4)[b%4],1.3,.51,.36)
        elif form=="procession":
            for b in range(meter):
                note(back,b,root-24+(5 if b%2 else 0),.7,.74 if b%2==0 else .44,.23)
        elif form=="pizzicato":
            for b in range(0,meter,2):
                note(back,b+.65,root-12+(7 if b%4 else 0),.66,.56,.17)
        elif form in ("pedal","lullaby","chorale","suspension"):
            degrees = {"pedal":(-19,), "lullaby":(-12,-5), "chorale":(-12,-5,4), "suspension":(-7,)}[form]
            for j,k in enumerate(degrees):
                note("bow" if form=="suspension" else back,j*.31,k+(0 if form=="pedal" else root),
                     meter-j*.31,.47,.42-j*.23)


# Three independent drum parts; numbers are accent strengths, dots are rests.
_GROOVES = (
    ("dock_shuffle","จังหวะท่าเรือ",.17,("skin","wood","brush"),(77,385,830),("8...5.6.....","...7.....6..","4.35.24.45.2")),
    ("bamboo_steps","ก้าวไม้ไผ่",.145,("wood","pipe","snap"),(150,540,730),("8..4..6.","..5..7..","3.4.3.45")),
    ("tin_parade","ขบวนกระป๋อง",.14,("skin","bell","ratchet"),(90,470,610),("8...5.6.8...6...","..5...7...4...7.","5.3.4..34.2.4..2")),
    ("night_courier","คนส่งของยามค่ำ",.128,("motor","wood","grit"),(82,218,600),("8..6..5.","..4...7.","4.34.254")),
    ("pottery_circle","วงเครื่องปั้น",.19,("bubble","wood","brush"),(123,347,550),("8..6...","..4..7.","3.43.25")),
    ("rubber_soles","พื้นยาง",.16,("skin","rub","cloth"),(62,209,740),("8..4..6.8.5.....","....6.....3.7...","3.453..43.4.2..4")),
    ("odd_stair","บันไดคี่",.185,("wood","spring","snap"),(138,241,580),("8..5.","..6.4","3.425")),
    ("handcart","รถเข็น",.155,("wheel","skin","ratchet"),(85,180,634),("8...5.6.","..67..4.","3.453.25")),
    ("water_jars","โอ่งน้ำ",.205,("bubble","skin","bell"),(86,265,515),("8..4..5..","..5..6..7","3.4.2.435")),
    ("soft_shoes","รองเท้านุ่ม",.138,("cloth","wood","brush"),(330,320,840),("8..5..7.8..4....","....7.....56..4.","3.4..2433.4..245")),
    ("desk_drummer","กลองโต๊ะ",.124,("wood","snap","paper"),(121,386,935),("8...6..5","..5...7.","43.24.53")),
    ("stone_skip","หินกระเด้ง",.176,("skin","bubble","wood"),(73,440,525),("8....6....","...7....5.","4.343.4.24")),
    ("spoke_dance","ระบำซี่ล้อ",.134,("spring","wood","wheel"),(108,328,244),("8.5...6.","...6..7.","3.245.34")),
    ("loom_cycle","วงจรกี่ทอ",.17,("wood","ratchet","cloth"),(163,530,680),("8..5..6..5..","..7.....6...","4.354.234.35")),
    ("heel_toe","ส้นสลับปลาย",.148,("skin","snap","grit"),(89,395,620),("8.3....68.4..5..","....7.......7.4.","3.4.3.453.4.2..4")),
)
_FORMS = (("pocket","จังหวะหลัก"),("swing","โยกจังหวะ"),("crossbeat","จังหวะไขว้"),
          ("breaks","เว้นห้อง"),("flams","ตีเหลื่อม"),("halftime","ครึ่งจังหวะ"),
          ("relay","รับช่วง"),("rimfill","ส่งท้ายห้อง"),("mirror","จังหวะย้อน"),("offbeat","ยกจังหวะ"))


def _rhythm(stage,d,groove,form):
    _,_,tick,kit,pitch,parts = groove
    size = len(parts[0])
    tick = min(tick*(1.22 if form=="halftime" else 1),d/size)
    bar = 0
    while bar*size*tick < d:
        for lane,(v,f,part) in enumerate(zip(kit,pitch,parts)):
            for b in range(size):
                pos = (size-b-1 if form=="mirror" and lane else
                       b+lane+1 if form=="offbeat" and lane else b)
                val = part[pos%size]
                if form=="crossbeat" and lane==2:
                    val = "7" if (b+bar*size)%3==0 else "."
                if form=="breaks" and (b+2*lane)%size >= size//2+1:
                    continue
                if form=="halftime" and lane==1:
                    val = "8" if b==size//2 else "."
                if form=="relay" and lane!=(b*3//size+bar)%3:
                    continue
                if form=="rimfill" and b>=size-3 and lane==1:
                    val = "568"[b-size+3]
                if val==".":
                    continue
                at = (bar*size+b+(.30 if form=="swing" and b%2 else 0))*tick
                level = int(val)/8
                span = tick*(1.8,.92,.72)[lane]
                pan = (-.2,.35,-.53)[lane]
                stage.emit(v,at,span,f*(1+.06*level),level,pan)
                if (form=="flams" and lane!=2) or (form=="rimfill" and lane==1 and b>=size-3):
                    stage.emit(v,at+tick*(.24 if form=="flams" else .51),span*.72,f*1.12,.52,-pan)
        bar += 1


def register(sound,sr):
    for theme in _THEMES:
        for arr in _ARR:
            @sound(f"audio_score_{theme[0]}_{arr[0]}",f"{theme[1]} — {arr[1]}",["music","score",theme[0],arr[0]],
                   theme[3]*arr[4]*(6 if theme[0]=="kitchen_waltz" else 8)*2)
            def play(d,seed,_theme=theme,_arr=arr,**_):
                stage = Stage(d,sr,seed)
                _score(stage,d,_theme,_arr)
                return stage.finish()
    for groove in _GROOVES:
        for form,label in _FORMS:
            @sound(f"audio_rhythm_{groove[0]}_{form}",f"{groove[1]} — {label}",["rhythm","percussion",groove[0],form],
                   groove[2]*len(groove[-1][0])*2*(1.22 if form=="halftime" else 1),True)
            def play(d,seed,_groove=groove,_form=form,**_):
                stage = Stage(d,sr,seed)
                _rhythm(stage,d,_groove,_form)
                return stage.finish()
