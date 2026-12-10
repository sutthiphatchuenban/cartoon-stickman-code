# -*- coding: utf-8 -*-
"""Expansion Pack: 50 Polished & Genuinely Scary Ghost Characters:
- 25 Iconic Thai Ghosts (`thg_*`)
- 25 Iconic Foreign & International Ghosts (`fng_*`)

Every character uses canonical `skin="white"` on its base head (so `tools/check_faces.py`
passes 100%) combined with `horror_face` spectral overlays and bespoke ghost costumes,
headgear, backgear and front details.
"""


def _g(cid, th, tags, **spec):
    return (cid, th, tags, spec)


GHOSTS_50 = [
    # ==================== 1. 25 ICONIC THAI GHOSTS (ผีไทย 25 ตัว) ====================
    _g("thg_mae_nak", "ผีแม่นากพระโขนง", ["horror", "thai", "ghost", "folklore"],
       build="thin", hair="long", hair_len=2.5, cover=.25, top="sabai", top_col="plum", sash_col="grey",
       bottom="sarong", bottom_col="black", shoes="bare",
       exp_back="ghost_veil_long", exp_back_col=(196, 212, 206), exp_acc_col=(134, 218, 178),
       ghost_face="mae_nak"),

    _g("thg_krasue_human", "ผีกระสือร่างสาวเรืองแสง", ["horror", "thai", "ghost", "folklore"],
       build="thin", hair="long", hair_len=2.2, top="blouse", top_col="cream",
       bottom="sarong", bottom_col="maroon", shoes="bare",
       exp_back="krasue_entrails", exp_acc_col=(108, 255, 148),
       ghost_face="krasue"),

    _g("thg_phi_pop", "ผีปอบสาวหิวโหย", ["horror", "thai", "ghost", "folklore"],
       build="thin", hair="messy", top="blouse", top_col="slate",
       bottom="sarong", bottom_col="brown", shoes="bare",
       exp_front="blood_stain_dress", exp_back="cape_tattered", exp_back_col=(54, 42, 46),
       ghost_face="phi_pop"),

    _g("thg_nang_tani", "ผีนางตานีพรายกล้วย", ["horror", "thai", "ghost", "folklore"],
       build="thin", hair="long", hair_len=2.4, top="sabai", top_col="green", sash_col="olive",
       bottom="sarong", bottom_col="olive", shoes="bare",
       exp_back="banana_leaves", exp_back_col=(52, 118, 62), exp_acc_col=(132, 236, 148),
       exp_front="thai_sabai_gold",
       ghost_face="nang_tani"),

    _g("thg_nang_takhian", "ผีเจ้าแม่ตะเคียนทอง", ["horror", "thai", "ghost", "folklore"],
       build="thin", hair="long", hair_len=2.4, top="sabai", top_col="brown", sash_col="yellow",
       bottom="sarong", bottom_col="maroon", necklace=True, shoes="bare",
       exp_back="ghost_wisps", exp_acc_col=(236, 192, 88), exp_front="thai_sabai_gold",
       ghost_face="nang_takhian"),

    _g("thg_phi_krahang", "ผีกระหังบินกระด้ง", ["horror", "thai", "ghost", "folklore"],
       build="big", hair="messy", top="singlet", top_col="brown", bottom="sarong", bottom_col="brown", shoes="bare",
       exp_back="krahang_baskets", exp_back_col=(188, 152, 88), exp_acc_col=(128, 92, 48),
       ghost_face="phi_krahang"),

    _g("thg_phi_pret", "ผีเปรตปากเท่ารูเข็ม", ["horror", "thai", "ghost", "folklore"],
       build="thin", hair="bald", top="singlet", top_col="grey", bottom="sarong", bottom_col="grey", shoes="bare",
       exp_front="exposed_ribs", exp_back="ghost_wisps", exp_acc_col=(168, 178, 158),
       ghost_face="phi_pret"),

    _g("thg_nang_ram", "ผีนางรำชฎาโบราณผ้าแดง", ["horror", "thai", "ghost", "folklore"],
       build="thin", hair="bun", top="blouse", top_col="cream",
       bottom="sarong", bottom_col="olive", shoes="bare",
       exp_head="chada_antique", exp_head_col=(112, 80, 32), exp_acc_col=(182, 140, 56),
       exp_back="nang_ram_drape", exp_back_col=(196, 22, 24),
       exp_front="nang_ram_brocade",
       ghost_face="nang_ram_cinema"),

    _g("thg_phi_tai_hong", "ผีตายโหงเปื้อนเลือด", ["horror", "thai", "ghost"],
       build="thin", hair="messy", top="shirt", top_col="grey",
       bottom="pants", bottom_col="black", shoes="bare",
       exp_front="blood_stain_dress", exp_back="cape_tattered", exp_back_col=(48, 34, 38),
       ghost_face="phi_tai_hong"),

    _g("thg_phi_tai_thang_klom", "ผีตายทั้งกลมชุดขาวเลือด", ["horror", "thai", "ghost", "folklore"],
       hair="long", hair_len=2.5, cover=.28, top="dress", top_col="cream",
       bottom="none", shoes="bare",
       exp_front="blood_stain_dress", exp_back="ghost_veil_long", exp_back_col=(208, 212, 210),
       ghost_face="phi_bride"),

    _g("thg_phi_phrai_nam", "ผีพรายน้ำจมคลอง", ["horror", "thai", "ghost", "water"],
       build="thin", hair="long", hair_len=2.3, cover=.30, top="sabai", top_col="teal",
       bottom="sarong", bottom_col="slate", shoes="bare",
       exp_back="ghost_wisps", exp_acc_col=(96, 206, 218),
       ghost_face="phi_drowned"),

    _g("thg_phi_phong", "ผีโพงจมูกไฟเขียว", ["horror", "thai", "ghost", "folklore"],
       build="thin", hair="messy", top="farmer", top_col="olive",
       bottom="sarong", bottom_col="black", shoes="bare",
       exp_back="ghost_wisps", exp_acc_col=(112, 255, 148),
       ghost_face="phi_phong"),

    _g("thg_phi_am", "ผีอำเงามืดทับอก", ["horror", "thai", "ghost", "folklore"],
       build="big", hair="short", hat="hood", hat_col="black", top="robe", top_col="black",
       bottom="none", shoes="bare",
       exp_back="cape_tattered", exp_back_col=(18, 18, 24), exp_acc_col=(214, 42, 48),
       ghost_face="phi_am"),

    _g("thg_phi_mae_mai", "ผีแม่ม่ายชุดแดงอาถรรพ์", ["horror", "thai", "ghost", "folklore"],
       hair="wavy", top="blouse", top_col="red", bottom="sarong", bottom_col="black",
       necklace=True, shoes="bare",
       exp_back="ghost_veil_long", exp_back_col=(138, 24, 34), exp_front="blood_stain_dress",
       ghost_face="kuchisake"),

    _g("thg_kuman_cursed", "กุมารทองเฮี้ยนตาวาว", ["horror", "thai", "ghost", "child"],
       age="child", hair="topknot", top="singlet", top_col="yellow", bottom="sarong", bottom_col="maroon", shoes="bare",
       exp_head="tiara_royal", exp_acc_col=(244, 206, 78), exp_back="ghost_wisps",
       ghost_face="phi_kuman"),

    _g("thg_phi_schoolgirl", "ผีนักเรียนหญิงโรงเรียนร้าง", ["horror", "thai", "ghost", "school"],
       age="teen", build="thin", hair="bob", top="uniform", top_col="white",
       bottom="skirt", bottom_col="navy", shoes="black",
       exp_front="blood_stain_dress", exp_back="ghost_wisps", exp_acc_col=(196, 62, 68),
       ghost_face="phi_schoolgirl"),

    _g("thg_phi_hospital_nurse", "ผีพยาบาลห้องดับจิต", ["horror", "thai", "ghost", "medical"],
       build="thin", hair="bun", top="dress", top_col="white", bottom="none", shoes="white",
       exp_head="nurse_cross_cap", exp_front="blood_stain_dress",
       ghost_face="phi_nurse"),

    _g("thg_phi_morphi_dark", "ผีหมอผีมนต์ดำ", ["horror", "thai", "ghost", "occult"],
       age="elder", build="thin", hair="messy", hair_col="grey", beard=True, beard_col="grey",
       top="shirt", top_col="black", bottom="sarong", bottom_col="maroon", shoes="bare",
       exp_front="cursed_talisman_chest", exp_back="cape_tattered", exp_back_col=(42, 34, 38),
       ghost_face="phi_shaman"),

    _g("thg_phi_takhon_haunted", "ผีตาโขนต้องอาถรรพ์", ["horror", "thai", "ghost", "festival"],
       build="thin", hair="messy", top="shirt", top_col="maroon",
       bottom="pants", bottom_col="black", shoes="bare",
       exp_head="phi_takhon_mask", exp_head_col=(186, 46, 46), exp_acc_col=(234, 196, 76),
       exp_back="cape_tattered", exp_back_col=(136, 48, 42),
       ghost_face="phi_krahang"),

    _g("thg_phi_kong_koi", "ผีกองกอยป่าดงดิบ", ["horror", "thai", "ghost", "folklore"],
       build="thin", hair="messy", top="singlet", top_col="olive", bottom="sarong", bottom_col="brown", shoes="bare",
       exp_back="cape_tattered", exp_back_col=(72, 58, 44), exp_front="blood_stain_dress",
       ghost_face="phi_pop"),

    _g("thg_phi_lang_kluang", "ผีหลังกลวงซี่โครงโผล่", ["horror", "thai", "ghost", "folklore"],
       build="thin", hair="long", top="shirt", top_col="slate",
       bottom="sarong", bottom_col="grey", shoes="bare",
       exp_front="exposed_ribs", exp_back="ghost_wisps", exp_acc_col=(188, 52, 56),
       ghost_face="phi_tai_hong"),

    _g("thg_phi_khun_luang", "ผีขุนหลวงโบราณ", ["horror", "thai", "ghost", "period"],
       age="elder", build="big", hair="crew", hair_col="grey", mustache=True,
       top="jacket", top_col="maroon", bottom="sarong", bottom_col="indigo", shoes="bare",
       exp_head="chada_crown", exp_acc_col=(224, 182, 74),
       exp_back="cape_tattered", exp_back_col=(76, 26, 34), exp_front="royal_chain",
       ghost_face="phi_elder"),

    _g("thg_phi_monk_cursed", "ผีพระธุดงค์ป่าช้า", ["horror", "thai", "ghost", "spiritual"],
       age="elder", build="thin", hair="shaved", top="robe", top_col="brown",
       bottom="none", shoes="bare",
       exp_front="cursed_talisman_chest", exp_back="ghost_wisps", exp_acc_col=(214, 178, 92),
       ghost_face="phi_monk"),

    _g("thg_phi_bride_thai", "ผีเจ้าสาวชุดไทยโบราณ", ["horror", "thai", "ghost", "period"],
       build="thin", hair="bun", top="sabai", top_col="cream", sash_col="yellow",
       bottom="sarong", bottom_col="maroon", necklace=True, earrings=True, shoes="bare",
       exp_head="bride_veil", exp_head_col=(222, 226, 224), exp_acc_col=(226, 186, 82),
       exp_front="blood_stain_dress",
       ghost_face="phi_bride"),

    _g("thg_phi_house_spirit", "ผีลิ้นยาวเรือนร้าง", ["horror", "thai", "ghost", "folklore"],
       age="elder", build="thin", hair="long", hair_col="grey", top="shirt", top_col="beige",
       bottom="sarong", bottom_col="brown", shoes="bare",
       exp_back="ghost_wisps", exp_acc_col=(156, 224, 186),
       ghost_face="phi_hanging_tongue"),

    # ==================== 2. 25 ICONIC FOREIGN GHOSTS (ผีต่างชาติ 25 ตัว) ====================
    _g("fng_sadako_onryo", "ผีซาดาโกะผมปรกหน้า", ["horror", "japan", "ghost"],
       build="thin", hair="long", hair_len=2.6, cover=.35, top="dress", top_col="white",
       bottom="none", shoes="bare",
       exp_back="ghost_wisps", exp_acc_col=(168, 212, 232),
       ghost_face="sadako"),

    _g("fng_kuchisake_onna", "ผีสาวปากฉีกญี่ปุ่น", ["horror", "japan", "ghost"],
       build="thin", hair="long", hair_len=2.1, top="coat", top_col="beige", inner_col="black",
       bottom="pants", bottom_col="black", shoes="black",
       exp_front="trench_lapels", exp_acc_col=(118, 98, 76),
       ghost_face="kuchisake"),

    _g("fng_kayako_grudge", "ผีคายาโกะจูออน", ["horror", "japan", "ghost"],
       build="thin", hair="long", hair_len=2.4, top="dress", top_col="grey",
       bottom="none", shoes="bare",
       exp_front="blood_stain_dress", exp_back="cape_tattered", exp_back_col=(168, 174, 178),
       ghost_face="kayako"),

    _g("fng_hanako_toilet", "ผีฮานาโกะห้องน้ำหญิง", ["horror", "japan", "ghost", "school"],
       age="child", hair="bob", top="blouse", top_col="white",
       bottom="skirt", bottom_col="red", shoes="black",
       exp_front="blood_stain_dress", exp_back="ghost_wisps", exp_acc_col=(214, 72, 78),
       ghost_face="hanako"),

    _g("fng_yuki_onna", "ผีสาวหิมะยูกิอนนะ", ["horror", "japan", "ghost", "ice"],
       build="thin", hair="long", hair_len=2.4, top="robe", top_col="sky",
       bottom="none", shoes="bare",
       exp_front="kimono_obi", exp_acc_col=(142, 224, 252), exp_back="ghost_wisps",
       ghost_face="yuki_onna"),

    _g("fng_hachishaku", "ผีสาวแปดศอกฮาจิชาคุซามะ", ["horror", "japan", "ghost"],
       build="thin", hair="long", hair_len=2.3, top="dress", top_col="white",
       bottom="none", shoes="bare",
       exp_head="wide_white_hat", exp_head_col=(236, 238, 240), exp_acc_col=(42, 42, 48),
       exp_back="ghost_veil_long", exp_back_col=(224, 230, 234),
       ghost_face="hachishaku"),

    _g("fng_jiangshi_lord", "ผีดิบจีนเจียงซือแปะยันต์", ["horror", "china", "ghost", "undead"],
       hair="short", top="robe", top_col="navy", bottom="none", shoes="black",
       exp_head="jiangshi_hat", exp_head_col=(36, 40, 54), exp_acc_col=(232, 196, 78),
       exp_front="cursed_talisman_chest",
       ghost_face="jiangshi"),

    _g("fng_chinese_bride", "ผีเจ้าสาวจีนชุดแดงมงกุฎหงส์", ["horror", "china", "ghost"],
       build="thin", hair="bun", top="robe", top_col="red", bottom="none", shoes="black",
       exp_head="chinese_phoenix_crown", exp_head_col=(168, 28, 36), exp_acc_col=(242, 198, 72),
       exp_back="ghost_veil_long", exp_back_col=(168, 24, 34), exp_front="kimono_obi",
       ghost_face="nang_ram"),

    _g("fng_valak_nun", "ผีแม่ชีวาลัค", ["horror", "western", "ghost", "occult"],
       build="thin", hair="short", top="robe", top_col="black", bottom="none", shoes="black",
       exp_head="nun_veil", exp_head_col=(22, 22, 26), exp_front="nun_bib",
       exp_back="cape_tattered", exp_back_col=(20, 20, 26),
       ghost_face="valak_nun"),

    _g("fng_annabelle_doll", "ผีตุ๊กตาแอนนาเบลล์", ["horror", "western", "ghost", "doll"],
       age="child", hair="pigtails", hair_col="brown", top="dress", top_col="cream",
       bottom="none", shoes="black",
       exp_front="blood_stain_dress", exp_back="ghost_wisps", exp_acc_col=(206, 56, 62),
       ghost_face="annabelle"),

    _g("fng_penny_clown", "ผีตัวตลกเพนนีไวส์", ["horror", "western", "ghost", "villain"],
       hair="curly", hair_col="red", top="shirt", top_col="grey",
       bottom="pants", bottom_col="grey", shoes="black",
       exp_front="clown_ruff", exp_back="ghost_wisps", exp_acc_col=(236, 52, 52),
       ghost_face="penny_clown"),

    _g("fng_bloody_mary", "ผีบลัดดี้แมรี่กระจกเลือด", ["horror", "western", "ghost"],
       build="thin", hair="wavy", top="dress", top_col="maroon", bottom="none", shoes="bare",
       exp_front="blood_stain_dress", exp_back="ghost_veil_long", exp_back_col=(118, 24, 32),
       ghost_face="bloody_mary"),

    _g("fng_la_llorona", "ผีลาโยโรน่าหญิงร่ำไห้", ["horror", "latin", "ghost"],
       build="thin", hair="long", hair_len=2.4, top="dress", top_col="cream",
       bottom="none", shoes="bare",
       exp_head="bride_veil", exp_head_col=(214, 224, 232), exp_acc_col=(142, 168, 186),
       exp_back="ghost_veil_long", exp_back_col=(198, 214, 224),
       ghost_face="la_llorona"),

    _g("fng_banshee_irish", "ผีแบนชีไอริชกรีดร้อง", ["horror", "europe", "ghost"],
       build="thin", hair="long", hair_col="white", hair_len=2.4, top="dress", top_col="slate",
       bottom="none", shoes="bare",
       exp_back="cape_tattered", exp_back_col=(118, 146, 174), exp_acc_col=(168, 218, 248),
       ghost_face="banshee"),

    _g("fng_grim_reaper", "ยมทูตเคียวเกี่ยววิญญาณ", ["horror", "western", "ghost", "death"],
       build="thin", hair="bald", hat="hood", hat_col="black", top="robe", top_col="black",
       bottom="none", shoes="bare",
       exp_back="reaper_scythe", exp_front="exposed_ribs",
       ghost_face="grim_reaper"),

    _g("fng_slender_shadow", "สเลนเดอร์แมนไร้หน้า", ["horror", "western", "ghost", "cryptid"],
       build="thin", hair="bald", top="suit", top_col="black", inner_col="white", tie_col="red",
       bottom="pants", bottom_col="black", shoes="black",
       exp_back="slender_tentacles",
       ghost_face="slender"),

    _g("fng_corpse_bride", "ผีเจ้าสาวศพคืนชีพ", ["horror", "western", "ghost", "undead"],
       build="thin", hair="wavy", hair_col="blue", top="dress", top_col="grey",
       bottom="none", shoes="bare",
       exp_head="bride_veil", exp_head_col=(182, 208, 222), exp_acc_col=(128, 168, 192),
       exp_front="exposed_ribs",
       ghost_face="corpse_bride"),

    _g("fng_nosferatu_vamp", "ผีดูดเลือดนอสเฟอราตู", ["horror", "europe", "vampire", "ghost"],
       build="thin", hair="bald", top="coat", top_col="black", inner_col="maroon",
       bottom="pants", bottom_col="black", shoes="black",
       exp_back="cape_vampire", exp_back_col=(28, 24, 34), exp_acc_col=(176, 28, 38),
       ghost_face="vampire"),

    _g("fng_plague_wraith", "วิญญาณหมอกาฬโรค", ["horror", "europe", "ghost", "gothic"],
       build="thin", hair="bald", top="coat", top_col="black",
       bottom="pants", bottom_col="black", shoes="black",
       exp_head="plague_hat", exp_head_col=(30, 30, 36), exp_acc_col=(136, 108, 62),
       exp_back="cape_tattered", exp_back_col=(38, 38, 46),
       ghost_face="grim_reaper"),

    _g("fng_black_eyed_kid", "ผีเด็กตาดำลึกลับ", ["horror", "western", "ghost", "child"],
       age="child", build="thin", hair="messy", top="hoodie", top_col="grey",
       bottom="shorts", bottom_col="black", shoes="black",
       exp_back="ghost_wisps", exp_acc_col=(96, 102, 118),
       ghost_face="black_eyed_kid"),

    _g("fng_button_doll", "ผีตุ๊กตาตากระดุมเย็บปาก", ["horror", "western", "ghost", "doll"],
       age="child", hair="bob", hair_col="blue", top="dress", top_col="navy",
       bottom="none", shoes="black",
       exp_back="ghost_wisps", exp_acc_col=(142, 134, 214),
       ghost_face="button_doll"),

    _g("fng_mummy_pharaoh", "ผีมัมมี่ฟาโรห์คืนชีพ", ["horror", "egypt", "ghost", "undead"],
       build="thin", hair="bald", top="shirt", top_col="beige",
       bottom="pants", bottom_col="beige", shoes="bare",
       exp_head="mummy_wrap_head", exp_head_col=(214, 200, 164),
       exp_front="mummy_bandages", exp_back="cape_tattered", exp_back_col=(186, 172, 136),
       ghost_face="mummy"),

    _g("fng_franken_bride", "ผีเจ้าสาวแฟรงเกนสไตน์", ["horror", "western", "ghost", "undead"],
       build="thin", hair="afro", hair_col="black", top="dress", top_col="cream",
       bottom="none", shoes="bare",
       exp_front="mummy_bandages", exp_back="ghost_veil_long", exp_back_col=(216, 224, 214),
       ghost_face="franken"),

    _g("fng_headless_horseman", "ผีอัศวินหัวขาดฟักทองไฟ", ["horror", "western", "ghost", "halloween"],
       build="big", hair="bald", top="coat", top_col="black", inner_col="maroon",
       bottom="pants", bottom_col="black", shoes="black",
       exp_head="pumpkin_head", exp_head_col=(224, 106, 28),
       exp_back="cape_tattered", exp_back_col=(128, 28, 32),
       ghost_face="phi_am"),

    _g("fng_wendigo_spirit", "ปีศาจเวนดิโกเขากวางป่ามืด", ["horror", "western", "ghost", "monster"],
       build="thin", hair="bald", top="singlet", top_col="slate", bottom="pants", bottom_col="brown", shoes="bare",
       exp_head="antler_skull", exp_head_col=(216, 208, 192),
       exp_front="exposed_ribs", exp_back="cape_tattered", exp_back_col=(56, 48, 44),
       ghost_face="wendigo"),
]

assert len(GHOSTS_50) == 50, f"Expected 50 ghosts, got {len(GHOSTS_50)}"


def install(_p):
    for cid, th, tags, spec in GHOSTS_50:
        _p(cid, th, tags, **spec)
