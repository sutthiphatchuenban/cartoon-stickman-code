"""Review shot intent without silently replacing the author's explicit cues."""
from . import locations

SOFT = {"romance","romantic","love","รัก","โรแมนติก","เรื่องรัก","รักโรแมนติก",
        "อบอุ่น","ครอบครัว","family","tender","warm","gentle","comedy","ตลก",
        "slice of life","ชีวิตประจำวัน","heartbreak","เศร้า","reunion","quiet","calm"}
SCARE = {"horror","scare","terror","สยองขวัญ","ผี","หลอน","ตกใจ","สยอง"}
HITS = {"title_hit","braam","drone_low","drone_rise","heartbeat","music_mystery",
        "amb_night_dead_silence","ghost_wail","evil_laugh_echo","sub_drop","music_box_creepy"}
DARK = {"flash_red","flash_white","heartbeat_vignette","jumpscare_zoom","fog_green",
        "fog_red","dark_portal","screen_crack","blood_drip","eyes_glow_dark"}

def tone(story,shot):
    return str(shot.get("tone") or getattr(story,"GENRE","")).strip().casefold()

def ambience(story,shot):
    requested=shot.get("amb","auto")
    if requested!="auto":return requested
    loc=locations.get(shot["loc"]) if shot.get("loc") else None
    if not loc:return "none"
    sound=loc.ambience
    if tone(story,shot) in SOFT and (sound=="amb_night_dead_silence" or str(sound).startswith("sfx_hor_")):
        return "none"
    return sound

def review(story):
    warnings=[]
    music=list(getattr(story,"MUSIC",[]))
    order={s["id"]:i for i,s in enumerate(story.SHOTS)}
    def anchor(value):
        if not isinstance(value,str):return None
        return value.split(".")[0].split("+")[0].split("-")[0]
    for i,s in enumerate(story.SHOTS):
        mood=tone(story,s)
        if not mood or mood in SCARE:continue
        sid=s["id"]
        flags=[]
        fx={cue[0] for cue in s.get("fx",[]) if cue}
        if s.get("title") and not s.get("loc") and 0<i<len(order)-1:
            flags.append("mid-story title interrupts action")
        if mood in SOFT:
            if s.get("title") and (s["title"].get("flicker") or s["title"].get("glow")):
                flags.append("glowing or flickering title")
            if "_horror" in str(s.get("loc")):flags.append("horror lighting")
            flags.extend(sorted(fx & DARK))
            sounds=[cue[0] for cue in s.get("sfx",[]) if cue]
            amb=ambience(story,s)
            if s.get("amb","auto")=="auto" and s.get("loc") and amb=="none":
                flags.append("check room tone: automatic ambience is off")
            sounds.append(amb)
            for cue in music:
                lo=order.get(anchor(cue[1]))
                hi=order.get(anchor(cue[2]))
                if lo is None or hi is None:continue
                if cue[2] in order:hi-=1
                if lo<=i<=hi:sounds.append(cue[0])
            flags.extend(sorted({x for x in sounds if x and (x in HITS or x.startswith(("sting_","sfx_hor_")))}))
        if flags and not s.get("tone_reason"):
            warnings.append(f"shot {sid} [{mood}] review picture/sound: "+", ".join(flags))
    return warnings
