# -*- coding: utf-8 -*-
"""Thai everyday cast: occupations and silhouettes the older packs do not cover, plus a seeded
crowd generator so extras never look copied.

    from stickman.cast_thai import random_cast
    extras = random_cast(7, n=5, age="adult")      # five distinct spec dicts (stable for seed 7)
    actors = [dict(who=s, x=300 + i * 280, y=720) for i, s in enumerate(extras)]
"""
import random

CAST = [
    # id, Thai name, tags, spec
    ("kid_chubby_tank", "เด็กชายจ้ำม่ำเสื้อกล้าม", ["child", "boy", "comic"],
     dict(age="child", build="chubby", hair="crew", top="tank", top_col="yellow", bottom="shorts", bottom_col="red", shoes="sandal", blush=True)),
    ("kid_thin_glasses_girl", "เด็กหญิงผอมใส่แว่นผมยาว", ["child", "girl", "nerd"],
     dict(age="child", build="thin", hair="long", hair_len=1.5, glasses="round", top="dress", top_col="lilac", bottom="none", shoes="white")),
    ("kid_market_helper", "เด็กช่วยแม่ขายของ ผ้ากันเปื้อน", ["child", "girl", "market"],
     dict(age="child", hair="twin_buns", top="tee", top_col="mint", apron="rose", bottom="shorts", bottom_col="navy", shoes="sandal")),
    ("teen_vocational", "นักเรียนอาชีวะ เสื้อช็อป", ["teen", "boy", "school", "worker"],
     dict(age="teen", hair="short", top="jacket", top_col="navy", inner_col="white", bottom="pants", bottom_col="black", belt=True, shoes="black")),
    ("teen_gamer", "วัยรุ่นติดเกม ฮู้ดม่วง แว่น", ["teen", "boy", "modern", "comic"],
     dict(age="teen", build="thin", hair="undercut", glasses="square", top="hoodie", top_col="purple", bottom="shorts", bottom_col="grey", shoes="white")),
    ("teen_girl_bun_hoodie", "วัยรุ่นหญิงมวยผม ฮู้ดสีมิ้นต์", ["teen", "girl", "modern"],
     dict(age="teen", hair="bun", top="hoodie", top_col="mint", bottom="pants", bottom_col="denim", shoes="white", earrings=True)),
    ("teen_rider_boy", "วัยรุ่นขี่มอไซค์ หมวกกันน็อกในมือ", ["teen", "boy", "city"],
     dict(age="teen", hair="spiky", top="jacket", top_col="black", inner_col="red", bottom="pants", bottom_col="denim", shoes="black")),
    ("man_postman", "บุรุษไปรษณีย์", ["adult", "man", "city", "worker"],
     dict(hair="short", hat="cap", hat_col="navy", top="shirt", top_col="orange", bottom="pants", bottom_col="navy", strap="brown", badge="red", shoes="black")),
    ("man_rescue_volunteer", "อาสากู้ภัย เสื้อกั๊กสะท้อนแสง", ["adult", "man", "rescue", "city"],
     dict(hair="crew", hat="cap", hat_col="black", top="jacket", top_col="orange", inner_col="black", bottom="pants", bottom_col="black", badge="yellow", stubble=True, shoes="black")),
    ("man_firefighter", "นักดับเพลิง", ["adult", "man", "rescue"],
     dict(build="big", hair="crew", hat="helmet", hat_col="red", top="coat", top_col="navy", inner_col="yellow", bottom="pants", bottom_col="navy", belt=True, shoes="black")),
    ("man_street_sweeper", "พนักงานกวาดถนน", ["adult", "man", "city", "worker"],
     dict(build="thin", hair="short", hat="conical", top="jacket", top_col="orange", inner_col="grey", bottom="pants", bottom_col="navy", shoes="black", stubble=True)),
    ("woman_lottery_seller", "แม่ค้าลอตเตอรี่ สะพายแผง", ["adult", "woman", "market", "street"],
     dict(build="chubby", hair="bun", hat="straw", top="blouse", top_col="green", bottom="pants", bottom_col="black", strap="brown", apron="brick", shoes="sandal")),
    ("woman_flight_attendant", "พนักงานต้อนรับบนเครื่องบิน", ["adult", "woman", "travel", "work"],
     dict(hair="bun", top="jacket", top_col="purple", inner_col="cream", bottom="skirt", bottom_col="purple", scarf="yellow", shoes="black", lips=(180, 50, 70))),
    ("woman_reporter", "นักข่าวภาคสนาม", ["adult", "woman", "news", "city"],
     dict(hair="pixie", top="jacket", top_col="red", inner_col="white", bottom="pants", bottom_col="black", badge="sky", shoes="black")),
    ("woman_office_boss", "ผู้จัดการหญิง สูทดำ", ["adult", "woman", "office", "rich"],
     dict(hair="bob", hair_col="dark", glasses="square", top="suit", top_col="black", inner_col="white", bottom="skirt", bottom_col="black", necklace=True, shoes="black")),
    ("man_office_boss", "หัวหน้าแผนก ตัวใหญ่ หนวด", ["adult", "man", "office", "comic"],
     dict(build="big", hair="side", hair_col="grey", glasses="round", mustache=True, top="suit", top_col="navy", inner_col="white", tie_col="red", bottom="pants", bottom_col="navy", belt=True)),
    ("man_programmer", "โปรแกรมเมอร์ ฮู้ดเทา เป้", ["adult", "man", "office", "modern"],
     dict(build="thin", hair="messy", glasses="square", stubble=True, top="hoodie", top_col="grey", bottom="pants", bottom_col="black", backpack="navy", shoes="white")),
    ("woman_influencer", "สาวสายรีวิว ถือมือถือ", ["adult", "woman", "modern", "city"],
     dict(hair="half_up", hair_col="brown", top="tank", top_col="pink", bottom="shorts", bottom_col="denim", earrings=True, necklace=True, shoes="white", blush=True)),
    ("man_youtuber", "ยูทูบเบอร์หมวกแก๊ป", ["adult", "man", "modern", "comic"],
     dict(hair="short", hat="cap", hat_col="red", top="tee", top_col="black", bottom="shorts", bottom_col="khaki", glasses="round", shoes="white")),
    ("man_tuk_tuk_driver", "คนขับตุ๊กตุ๊ก", ["adult", "man", "city", "transport"],
     dict(build="thin", hair="short", hat="cap", hat_col="green", top="shirt", top_col="teal", bottom="shorts", bottom_col="brown", shoes="sandal", stubble=True, mustache=True)),
    ("man_rubber_tapper", "คนกรีดยาง ไฟฉายคาดหัว", ["adult", "man", "south", "farm", "night"],
     dict(hair="short", hat="headlamp", top="shirt", top_col="slate", bottom="pants", bottom_col="brown", strap="brown", shoes="black")),
    ("man_forest_ranger", "เจ้าหน้าที่ป่าไม้", ["adult", "man", "forest", "explorer"],
     dict(hair="crew", hat="cap", hat_col="army", top="shirt", top_col="olive", bottom="pants", bottom_col="olive", backpack="army", belt=True, badge="mustard", shoes="black")),
    ("man_construction_boss", "หัวหน้าคนงาน หมวกนิรภัยขาว", ["adult", "man", "worker"],
     dict(build="big", hair="short", hat="hardhat_white", top="shirt", top_col="khaki", bottom="pants", bottom_col="denim", mustache=True, shoes="black")),
    ("man_barista", "บาริสต้า ผ้ากันเปื้อน", ["adult", "man", "cafe", "city"],
     dict(hair="side", hat="beret", hat_col="brown", top="tee", top_col="cream", apron="brown", bottom="pants", bottom_col="black", beard=True, shoes="white")),
    ("woman_hairdresser", "ช่างทำผม ผมสีแดง", ["adult", "woman", "shop"],
     dict(hair="bob", hair_col="red", top="tee", top_col="black", apron="black", bottom="pants", bottom_col="black", earrings=True)),
    ("woman_jogger", "สาวนักวิ่งยามเช้า", ["adult", "woman", "sport"],
     dict(build="thin", hair="ponytail", hat="headband", hat_col="pink", top="tank", top_col="sky", bottom="shorts", bottom_col="navy", shoes="white")),
    ("man_jogger_uncle", "ลุงวิ่งออกกำลังกาย", ["adult", "man", "sport", "comic"],
     dict(build="chubby", hair="bald", hair_col="grey", hat="headband", hat_col="red", top="tank", top_col="white", bottom="shorts", bottom_col="red", shoes="white")),
    ("man_morlam_singer", "นักร้องหมอลำ ชุดวิบวับ", ["adult", "man", "music", "isan", "festival"],
     dict(hair="side", top="suit", top_col="yellow", inner_col="red", bottom="pants", bottom_col="black", necklace=True, earrings=True)),
    ("woman_morlam_singer", "นักร้องหมอลำหญิง", ["adult", "woman", "music", "isan", "festival"],
     dict(hair="wavy", hair_len=2.0, top="dress", top_col="red", bottom="none", earrings=True, necklace=True, lips=(190, 40, 60), shoes="white")),
    ("man_likay", "พระเอกลิเก มงกุฎ", ["adult", "man", "traditional", "performer"],
     dict(hair="side", hat="crown", top="sabai", top_col="purple", sash_col="yellow", bottom="pants", bottom_col="maroon", necklace=True, earrings=True, shoes="bare")),
    ("woman_nun", "แม่ชีชุดขาว", ["adult", "woman", "temple", "spiritual"],
     dict(hair="shaved", top="robe", top_col="white", bottom="longskirt", bottom_col="white", shoes="bare")),
    ("elder_brahmin", "พราหมณ์ผมมวยเครายาว", ["elder", "man", "spiritual", "ritual"],
     dict(age="elder", hair="topknot", hair_col="white", beard=True, beard_col="white", top="robe", top_col="white", bottom="none", beads=True, shoes="bare")),
    ("elder_fortune_teller", "หมอดูแก่ แว่นกลม", ["elder", "man", "mystery", "spiritual"],
     dict(age="elder", build="thin", hair="bald", hair_col="grey", hat="fedora", glasses="round", beard=True, beard_col="grey", top="shirt", top_col="cream", bottom="pants", bottom_col="brown", beads=True)),
    ("elder_agong", "อากงเสื้อกล้าม กางเกงขาสั้น", ["elder", "man", "chinese", "shop", "comic"],
     dict(age="elder", build="chubby", hair="bald", hair_col="grey", glasses="square", top="singlet", top_col="white", bottom="shorts", bottom_col="navy", shoes="sandal")),
    ("elder_ama", "อาม่าผมดัด เสื้อลายดอก", ["elder", "woman", "chinese", "grandma"],
     dict(age="elder", hair="curly", hair_col="grey", top="blouse", top_col="sky", pattern_col="pink", bottom="pants", bottom_col="black", earrings=True, shoes="sandal")),
    ("elder_herbal_healer", "ยายหมอยาสมุนไพร", ["elder", "woman", "village", "spiritual"],
     dict(age="elder", build="thin", hair="grey_bun", hair_col="white", top="blouse", top_col="indigo", bottom="sarong", bottom_col="brown", beads=True, pakoma="red", shoes="bare")),
    ("elder_village_drunk_grandpa", "ตาเมาเหล้าขาว ผ้าขาวม้าคาดหัว", ["elder", "man", "village", "comic"],
     dict(age="elder", build="thin", hair="crew", hair_col="grey", hat="bandana", hat_col="red", top="singlet", top_col="cream", bottom="sarong", bottom_col="green", redface=True, stubble=True, shoes="bare")),
    ("elder_retired_teacher", "ครูเกษียณผมขาว", ["elder", "woman", "school"],
     dict(age="elder", hair="bob", hair_col="white", glasses="round", top="cardigan", top_col="maroon", inner_col="cream", bottom="longskirt", bottom_col="navy", necklace=True, shoes="black")),
]

# Pools for the crowd generator, split so a "woman" extra never gets a beard and so on.
_HAIR_F = ["long", "long_fringe", "wavy", "bob", "ponytail", "bun", "braid", "curly", "pigtails",
           "twin_buns", "side_ponytail", "half_up", "pixie"]
_HAIR_M = ["spiky", "short", "messy", "crew", "side", "mohawk", "shaved", "curly", "bald", "undercut"]
_HAIR_ELDER_F = ["grey_bun", "bob", "curly", "bun"]
_HAIR_ELDER_M = ["bald", "short", "side", "crew"]
_TOPS_F = ["blouse", "tee", "dress", "cardigan", "hoodie", "jacket", "tank", "shirt"]
_TOPS_M = ["shirt", "tee", "jacket", "hoodie", "singlet", "tank", "coat", "farmer"]
_MAIN = ["olive", "slate", "brick", "mustard", "teal", "plum", "navy", "maroon", "khaki", "indigo", "saffron", "pink",
         "green", "sky", "red", "orange", "purple", "denim", "mint", "yellow", "lilac", "rose"]
_NEUTRAL = ["black", "grey", "navy", "denim", "khaki", "brown", "cream", "beige"]
_HATS = [None] * 8 + ["cap", "straw", "conical", "beanie", "headband", "bandana", "helmet", "bucket", "beret", "fedora"]


def random_cast(seed, n=1, age=None, gender=None):
    """Return n distinct character spec dicts for background extras.

    age: child | teen | adult | elder | None (mixed); gender: "f" | "m" | None (mixed).
    The same seed always returns the same people, so re-renders stay consistent."""
    R = random.Random(9173 * seed + 11)
    out, used = [], set()
    while len(out) < n:
        a = age or R.choice(["child", "teen", "adult", "adult", "adult", "elder"])
        g = gender or R.choice("fm")
        if a == "elder":
            hair = R.choice(_HAIR_ELDER_F if g == "f" else _HAIR_ELDER_M)
        else:
            hair = R.choice(_HAIR_F if g == "f" else _HAIR_M)
        top = R.choice(_TOPS_F if g == "f" else _TOPS_M)
        main = R.choice(_MAIN)
        bottom = ("skirt" if R.random() < .3 else "longskirt" if R.random() < .3 else "pants") if g == "f" else R.choice(["pants", "pants", "shorts"])
        if top == "dress":
            bottom = "none"
        if a == "elder" and R.random() < .4:
            bottom = "sarong"
        key = (a, g, hair, top, main)
        if key in used:
            continue
        used.add(key)
        s = dict(face_id=f"extra_{seed}_{len(out)}", skin="white", age=a, hair=hair, top=top, top_col=main,
                 inner_col=R.choice(_NEUTRAL), bottom=bottom, bottom_col=R.choice(_NEUTRAL),
                 build=R.choice(["thin", "normal", "normal", "chubby", "big"] if a != "child" else ["thin", "normal", "chubby"]),
                 shoes=R.choice(["black", "white", "sandal", "sandal"]))
        if a == "elder":
            s["hair_col"] = R.choice(["grey", "white"])
        elif R.random() < .15:
            s["hair_col"] = R.choice(["brown", "dark"])
        hat = R.choice(_HATS)
        if hat and hair not in ("bun", "ponytail", "pigtails", "twin_buns", "side_ponytail", "half_up", "mohawk", "undercut"):
            s["hat"] = hat; s["hat_col"] = R.choice(_MAIN)
        if R.random() < .2:
            s["glasses"] = R.choice(["round", "square"])
        if g == "m" and a in ("adult", "elder"):
            extra = R.random()
            if extra < .15: s["mustache"] = True
            elif extra < .25: s["beard"] = True
            elif extra < .4: s["stubble"] = True
        if g == "f" and a in ("teen", "adult") and R.random() < .3:
            s["earrings"] = True
        if R.random() < .12:
            s["backpack"] = R.choice(_MAIN)
        if R.random() < .1:
            s["apron"] = R.choice(_NEUTRAL)
        out.append(s)
    return out


def install(_p):
    for cid, th, tags, spec in CAST:
        _p(cid, th, tags, **spec)
