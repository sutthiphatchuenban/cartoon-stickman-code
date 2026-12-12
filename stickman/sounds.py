# -*- coding: utf-8 -*-
"""Procedural sounds (no samples, no downloads). 48 kHz stereo float32 numpy arrays.

    from stickman import sounds
    x = sounds.make("door_creak")                 # default length
    x = sounds.make("amb_crickets_night", dur=30) # beds/ambience accept any length
    sounds.save("door_creak", "door.wav")
    py -m stickman.sounds --list | --play ID | --all-mp3 out.mp3

RULES (learned the hard way - the user hates hiss):
* Ambience beds contain NO continuous white noise. They are made of tonal/filtered events (insects, birds, hum).
* Any noise is low-passed and short (impacts, rustles). Wind is a low rumble, not hiss.
* Everything is peak-normalised to ~0.5 here; the mixer sets the real level.
"""
import math, os, sys, wave
from . import material_audio as materials
import numpy as np

SR = 48000
TAU = 2 * math.pi
_rng = np.random.default_rng

# ================================================================ DSP helpers
def T(d):
    return np.arange(int(d * SR)) / SR

def lp(x, cutoff):
    """1-pole low-pass at cutoff Hz (applied twice = 12 dB/oct)."""
    from scipy.signal import lfilter
    a = math.exp(-TAU * cutoff / SR)
    y = lfilter([1 - a], [1, -a], x)
    return lfilter([1 - a], [1, -a], y)

def hp(x, cutoff):
    return x - lp(x, cutoff)

def bp(x, lo, hi):
    return lp(hp(x, lo), hi)

def env(n, a=.01, d=None, r=.05, curve=1.0):
    e = np.ones(n)
    ai, ri = int(a * SR), int(r * SR)
    if ai:
        e[:ai] = np.linspace(0, 1, ai) ** curve
    if ri:
        e[-ri:] = np.minimum(e[-ri:], np.linspace(1, 0, ri) ** curve)
    if d:
        e *= np.exp(-np.arange(n) / SR / d)
    return e

def expd(n, d):
    return np.exp(-np.arange(n) / SR / d)

def noise(n, seed=0):
    return _rng(seed).standard_normal(n)

def sine(f, d, ph=0.0):
    if callable(f):
        t = T(d); return np.sin(TAU * np.cumsum(f(t)) / SR + ph)
    return np.sin(TAU * f * T(d) + ph)

def tone(f, d, harm=((1, 1),), vib=0.0, vibf=5.0):
    t = T(d)
    fr = f * (1 + vib * np.sin(TAU * vibf * t))
    ph = TAU * np.cumsum(fr) / SR
    return sum(a * np.sin(m * ph) for m, a in harm)

def place(dst, src, t0, g=1.0):
    i = int(t0 * SR)
    if i >= len(dst) or i + len(src) <= 0:
        return
    s0 = max(0, -i); i = max(0, i)
    n = min(len(src) - s0, len(dst) - i)
    dst[i:i + n] += src[s0:s0 + n] * g

def stereo(x, pan=0.0, width=0.0, delay_ms=0.0):
    L = x * math.sqrt(.5 * (1 - pan)); R = x * math.sqrt(.5 * (1 + pan))
    if delay_ms:
        dly = int(delay_ms * SR / 1000); R = np.concatenate([np.zeros(dly), R[:-dly]]) if dly else R
    return np.stack([L, R], 1)

def reverb(x, size=.4, mix=.25):
    """Cheap comb reverb (mono in -> mono out)."""
    y = np.copy(x)
    for d, g in ((.0297, .78), (.0371, .76), (.0411, .74), (.0437, .72)):
        dd = int(d * SR * (1 + size))
        buf = np.zeros(len(x) + dd * 8)
        buf[:len(x)] += x
        for k in range(1, 8):
            buf[dd * k: dd * k + len(x)] += x * (g * (.6 + size * .4)) ** k
        y += buf[:len(x)] * mix / 4
    return y

def norm(x, peak=.5):
    if not x.size:
        return x
    m = np.max(np.abs(x)) or 1
    return x / m * peak

def to_st(x, pan=0.0):
    return x if x.ndim == 2 else stereo(x, pan)

# ================================================================ registry
class Snd:
    def __init__(self, id, th, tags, fn, dur, loop):
        self.id, self.th, self.tags, self.fn, self.dur, self.loop = id, th, tags, fn, dur, loop

REG = {}

def sound(id, th, tags, dur=2.0, loop=False):
    def deco(fn):
        REG[id] = Snd(id, th, tags, fn, dur, loop)
        return fn
    return deco

def make(id, dur=None, seed=0, **kw):
    if id not in REG:
        raise KeyError(f"unknown sound '{id}'. See catalog/index.md (sounds)")
    s = REG[id]
    d = dur or s.dur
    x = s.fn(d, seed, **kw)
    x = to_st(np.asarray(x, np.float64))
    n = int(d * SR)
    if len(x) < n:
        x = np.concatenate([x, np.zeros((n - len(x), 2))])
    x = x[:n] if s.loop else x
    if s.loop:
        f = min(int(.4 * SR), len(x) // 4)
        if f:
            x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]
    return norm(materials.room(x,s.tags,s.loop)).astype(np.float32)

def save(id_or_arr, path, **kw):
    x = make(id_or_arr, **kw) if isinstance(id_or_arr, str) else id_or_arr
    with wave.open(path, "w") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())

# ================================================================ AMBIENCE beds (16) - loopable, no hiss
def _events(d, rate, fn, seed, spread=1.0):
    out = np.zeros((int(d * SR), 2)); r = _rng(seed)
    t = r.uniform(0, 1 / rate)
    while t < d:
        ev = fn(r)
        place(out, to_st(ev, r.uniform(-spread, spread)) if ev.ndim == 1 else ev, t)
        t += r.exponential(1 / rate)
    return out

def cricket(r, f=None):
    f = f or r.uniform(3800, 4900); n = r.integers(3, 7)
    d = .045
    one = np.sin(TAU * f * T(d)) * np.sin(np.pi * np.linspace(0, 1, int(d * SR))) * (np.sin(TAU * 32 * T(d)) > 0)
    seq = np.concatenate([np.concatenate([one, np.zeros(int(.03 * SR))]) for _ in range(n)])
    return seq * r.uniform(.15, .35)

@sound("amb_crickets_night", "จิ้งหรีดกลางคืน (เบาๆ)", ["ambience", "night"], 20, True)
def _(d, seed, **_):
    x = _events(d, 6, cricket, seed) * .5
    x += to_st(lp(tone(60, d), 200) * .02)
    return x
@sound("amb_evening_insects", "แมลงยามเย็น + จักจั่น", ["ambience", "dusk"], 20, True)
def _(d, seed, **_):
    t = T(d)
    cic = np.sin(TAU * 5200 * t) * (.5 + .5 * np.sin(TAU * 7 * t)) * (.5 + .5 * np.sin(TAU * .05 * t)) * .05
    return _events(d, 3, cricket, seed) * .4 + to_st(lp(cic, 6000))
@sound("amb_night_dead_silence", "เงียบสงัด (มีเสียงต่ำๆ ตึงๆ)", ["ambience", "horror"], 20, True)
def _(d, seed, **_):
    t = T(d)
    x = lp(tone(41, d, ((1, 1), (2, .3))), 160) * (.6 + .4 * np.sin(TAU * .07 * t)) * .15
    x += np.sin(TAU * 7800 * t) * .002
    return to_st(x)
def bird_chirp(r):
    f0 = r.uniform(2200, 4200); n = r.integers(2, 6); parts = []
    for i in range(n):
        d = r.uniform(.05, .12); t = T(d)
        f = f0 * (1 + .3 * np.sin(TAU * r.uniform(8, 20) * t)) * (1 + r.uniform(-.2, .3) * t / d)
        parts.append(np.sin(TAU * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2)
        parts.append(np.zeros(int(r.uniform(.03, .09) * SR)))
    return np.concatenate(parts) * r.uniform(.1, .3)
@sound("amb_birds_day", "นกร้องกลางวัน", ["ambience", "day"], 20, True)
def _(d, seed, **_): return _events(d, 1.3, bird_chirp, seed)
@sound("amb_forest_day", "ป่ากลางวัน (นก+ลมเบา)", ["ambience", "day", "forest"], 20, True)
def _(d, seed, **_):
    t = T(d)
    wind = lp(noise(len(t), seed), 220) * (.5 + .5 * np.sin(TAU * .09 * t)) * .5
    return _events(d, .9, bird_chirp, seed) + to_st(wind * .3)
@sound("amb_wind_soft", "ลมพัดเบาๆ (ไม่ซ่า)", ["ambience", "wind"], 20, True)
def _(d, seed, **_):
    t = T(d)
    w = lp(noise(len(t), seed), 260) * (.4 + .6 * (.5 + .5 * np.sin(TAU * .11 * t)) ** 2)
    return stereo(w, 0, delay_ms=12) * .9
@sound("amb_room_day", "ห้องกลางวัน (พัดลม เสียงไกลๆ)", ["ambience", "interior"], 20, True)
def _(d, seed, **_):
    t = T(d)
    fan = lp(tone(48, d, ((1, 1), (2, .5), (3, .2))), 400) * .08
    return to_st(fan) + _events(d, .4, bird_chirp, seed) * .4
@sound("amb_room_night", "ห้องกลางคืน (จิ้งหรีดนอกบ้าน)", ["ambience", "interior", "night"], 20, True)
def _(d, seed, **_):
    x = _events(d, 4, cricket, seed) * .25
    for ch in range(2):
        x[:, ch] = lp(x[:, ch], 2500)
    return x + to_st(lp(tone(50, d), 150) * .03)
@sound("amb_temple_day", "วัด (ระฆังลมไกลๆ)", ["ambience", "temple"], 20, True)
def _(d, seed, **_):
    def chime(r):
        f = r.choice([1320, 1480, 1760, 1975]); dd = 2.0
        return tone(f, dd, ((1, 1), (2.76, .3), (5.4, .1))) * expd(int(dd * SR), .5) * .2
    return _events(d, .5, chime, seed) + _events(d, .6, bird_chirp, seed + 1) * .6
@sound("amb_river_day", "แม่น้ำไหล (น้ำกระเพื่อม)", ["ambience", "water"], 20, True)
def _(d, seed, **_):
    def plop(r):
        dd = .08; t = T(dd)
        return np.sin(TAU * (r.uniform(500, 1100) * (1 + 3 * t))) * np.exp(-t * 50) * r.uniform(.1, .3)
    t = T(d)
    flow = lp(noise(len(t), seed), 300) * .25
    return _events(d, 9, plop, seed) + to_st(flow)
@sound("amb_river_night", "แม่น้ำกลางคืน + กบ", ["ambience", "water", "night"], 20, True)
def _(d, seed, **_):
    return make("amb_river_day", d, seed) * .7 + make("frog_croak_loop", d, seed) * .6
@sound("amb_waves", "คลื่นทะเล (นุ่ม)", ["ambience", "sea"], 20, True)
def _(d, seed, **_):
    t = T(d)
    swell = (.5 + .5 * np.sin(TAU * t / 6.5)) ** 3
    return stereo(lp(noise(len(t), seed), 500) * swell, 0, delay_ms=20) * .8
@sound("amb_market", "ตลาด (เสียงคนไกลๆ แบบเสียงพึมพำ)", ["ambience", "city"], 20, True)
def _(d, seed, **_):
    def murmur(r):
        dd = r.uniform(.4, 1.1); t = T(dd)
        f = r.uniform(120, 260) * (1 + .15 * np.sin(TAU * r.uniform(3, 6) * t))
        v = tone(1, dd) * 0
        v = np.sin(TAU * np.cumsum(f) / SR) + .4 * np.sin(2 * TAU * np.cumsum(f) / SR)
        return lp(v, 900) * np.sin(np.pi * t / dd) * r.uniform(.05, .15)
    return _events(d, 9, murmur, seed)
@sound("amb_city_day", "เมือง (รถวิ่งไกลๆ)", ["ambience", "city"], 20, True)
def _(d, seed, **_):
    def car(r):
        dd = r.uniform(2, 4); t = T(dd)
        e = np.sin(np.pi * t / dd) ** 2
        return lp(noise(len(t), int(r.integers(1e6))), 180) * e * r.uniform(.3, .6) + tone(r.uniform(60, 90), dd) * e * .05
    return _events(d, .6, car, seed)
@sound("amb_city_night", "เมืองกลางคืน (เงียบกว่า)", ["ambience", "city", "night"], 20, True)
def _(d, seed, **_): return make("amb_city_day", d, seed) * .5 + make("amb_crickets_night", d, seed) * .3
@sound("amb_hospital", "โรงพยาบาล (เครื่องวัดชีพจรไกลๆ)", ["ambience", "hospital"], 20, True)
def _(d, seed, **_):
    out = np.zeros(int(d * SR)); t = 0.0
    while t < d:
        place(out, tone(1000, .08) * env(int(.08 * SR), .005, None, .02) * .15, t); t += 1.0
    return to_st(out) + to_st(lp(tone(60, d, ((1, 1), (3, .3))), 200) * .04)


# ================================================================ ANIMALS (16)
@sound("frog_croak_loop", "กบร้อง (วนได้)", ["animal", "night", "loop"], 10, True)
def _(d, seed, **_):
    def croak(r):
        dd = r.uniform(.15, .3); t = T(dd)
        f = r.uniform(180, 320)
        return np.sin(TAU * f * t) * (np.sin(TAU * r.uniform(30, 60) * t) > 0) * np.sin(np.pi * t / dd) * .4
    return _events(d, 3, croak, seed)
@sound("dog_bark", "หมาเห่า", ["animal", "dog"], 1.2)
def _(d, seed, n=2, **_):
    out = np.zeros(int(d * SR))
    for i in range(n):
        dd = .18; t = T(dd); f = 420 * (1 - .4 * t / dd)
        v = np.sin(TAU * np.cumsum(f) / SR) + .5 * np.sin(2 * TAU * np.cumsum(f) / SR) + .3 * lp(noise(len(t), seed + i), 2000)
        place(out, v * env(len(t), .005, None, .08), i * .32)
    return reverb(out, .3, .3)
@sound("dog_howl", "หมาหอน", ["animal", "dog", "night", "omen"], 3.0)
def _(d, seed, f0=520, **_):
    t = T(d)
    f = f0 * (1 + .25 * np.sin(np.pi * t / d) - .1 * t / d) * (1 + .01 * np.sin(TAU * 5 * t))
    ph = TAU * np.cumsum(f) / SR
    x = (np.sin(ph) + .3 * np.sin(2 * ph) + .1 * np.sin(3 * ph)) * np.sin(np.pi * t / d) ** 1.5
    return reverb(lp(x, 2500), .8, .4)
@sound("cat_meow", "แมวร้อง", ["animal", "cat"], 1.0)
def _(d, seed, **_):
    t = T(.7); f = 600 + 300 * np.sin(np.pi * t / .7)
    ph = TAU * np.cumsum(f) / SR
    return (np.sin(ph) + .4 * np.sin(2 * ph)) * np.sin(np.pi * t / .7) * lp(np.ones(len(t)), 50)
@sound("cat_hiss", "แมวขู่ฟ่อ", ["animal", "cat", "horror"], 1.0)
def _(d, seed, **_):
    t = T(.8); return bp(noise(len(t), seed), 1500, 5000) * env(len(t), .02, None, .3) * .5
@sound("owl_hoot", "นกฮูกร้อง", ["animal", "bird", "night", "omen"], 2.0)
def _(d, seed, **_):
    out = np.zeros(int(d * SR))
    for i, (st, dd) in enumerate(((0, .25), (.45, .5))):
        t = T(dd); place(out, np.sin(TAU * 380 * t * (1 - .05 * t)) * np.sin(np.pi * t / dd), st)
    return reverb(lp(out, 1200), .8, .4)
@sound("crow_caw", "อีการ้อง", ["animal", "bird", "omen"], 1.5)
def _(d, seed, **_):
    out = np.zeros(int(d * SR))
    for i in range(2):
        t = T(.3); f = 700 * (1 - .2 * t / .3)
        v = np.sign(np.sin(TAU * np.cumsum(f) / SR)) * .5 + lp(noise(len(t), seed + i), 3000) * .4
        place(out, lp(v, 3000) * np.sin(np.pi * t / .3), i * .45)
    return reverb(out, .5, .3)
@sound("rooster_crow", "ไก่ขัน", ["animal", "morning", "farm"], 2.2)
def _(d, seed, **_):
    t = T(1.8)
    f = 520 + 380 * np.clip(np.sin(np.pi * t / 1.8 * 1.3), 0, 1) - 150 * (t > 1.3)
    ph = TAU * np.cumsum(f) / SR
    return lp(np.sign(np.sin(ph)) * .3 + np.sin(2 * ph) * .5, 3500) * env(len(t), .05, None, .3)
@sound("chicken_cluck", "ไก่กุ๊กๆ", ["animal", "farm"], 1.5)
def _(d, seed, **_):
    def cl(r):
        t = T(.07); return np.sin(TAU * r.uniform(500, 800) * t) * np.exp(-t * 40)
    return _events(d, 5, cl, seed, .3)
@sound("buffalo_moo", "ควายร้อง", ["animal", "farm"], 2.0)
def _(d, seed, **_):
    t = T(1.6); f = 110 + 30 * np.sin(np.pi * t / 1.6)
    ph = TAU * np.cumsum(f) / SR
    return lp(sum(np.sin(m * ph) / m for m in range(1, 8)), 900) * np.sin(np.pi * t / 1.6)
@sound("gecko_call", "ตุ๊กแกร้อง (ตุ๊กแก...)", ["animal", "house", "night", "thai"], 4.0)
def _(d, seed, n=5, **_):
    out = np.zeros(int(d * SR))
    for i in range(n):
        for j, f in enumerate((900, 650)):
            t = T(.13); place(out, np.sin(TAU * f * t) * (np.sin(TAU * 60 * t) > 0) * np.sin(np.pi * t / .13), i * .55 + j * .17)
    return lp(out, 2500)
@sound("bat_squeak", "ค้างคาวร้อง", ["animal", "night"], 1.0)
def _(d, seed, **_):
    def sq(r):
        t = T(.03); return np.sin(TAU * r.uniform(6000, 8000) * t * (1 - t * 8)) * np.sin(np.pi * t / .03)
    return _events(d, 8, sq, seed) * .4
@sound("horse_neigh", "ม้าร้อง", ["animal"], 1.6)
def _(d, seed, **_):
    t = T(1.3); f = 800 * (1 - .5 * t / 1.3) * (1 + .08 * np.sin(TAU * 18 * t))
    ph = TAU * np.cumsum(f) / SR
    return lp(np.sin(ph) + .4 * np.sin(2 * ph), 3000) * env(len(t), .05, None, .4)
@sound("elephant_trumpet", "ช้างร้อง", ["animal", "thai"], 2.0)
def _(d, seed, **_):
    t = T(1.4); f = 420 + 200 * np.sin(np.pi * t / 1.4)
    ph = TAU * np.cumsum(f) / SR
    return lp(np.sign(np.sin(ph)) * .4 + np.sin(ph) * .6, 2500) * env(len(t), .08, None, .3)
@sound("monkey_chatter", "ลิงร้อง", ["animal"], 1.5)
def _(d, seed, **_):
    def ch(r):
        t = T(.08); return np.sin(TAU * r.uniform(900, 1500) * t * (1 + 4 * t)) * np.sin(np.pi * t / .08)
    return _events(d, 9, ch, seed, .4)
@sound("snake_hiss", "งูขู่", ["animal", "danger"], 1.5)
def _(d, seed, **_):
    t = T(1.2); return bp(noise(len(t), seed), 2500, 6000) * env(len(t), .1, None, .4) * .35

# ================================================================ FOLEY (26)
def thump(f=70, d=.25, g=1.0, seed=0, click=.3):
    t = T(d)
    x = np.sin(TAU * f * t * (1 - .4 * t / d)) * np.exp(-t * 18)
    x += lp(noise(len(t), seed), 900) * np.exp(-t * 60) * click
    return x * g

@sound("footstep_wood", "เดินบนพื้นไม้ (ก้าวเดียว)", ["foley", "footstep"], .4)
def _(d, seed, **kw): return materials.take("footstep_wood",d,seed,**kw)
@sound("footsteps_wood_walk", "เดินบนพื้นไม้ (หลายก้าว)", ["foley", "footstep"], 4.0)
def _(d, seed, **kw): return materials.take("footsteps_wood_walk",d,seed,**kw)
@sound("footsteps_dirt", "เดินบนดิน/ใบไม้แห้ง", ["foley", "footstep", "outdoor"], 4.0)
def _(d, seed, **kw): return materials.take("footsteps_dirt",d,seed,**kw)
@sound("footsteps_run", "วิ่ง", ["foley", "footstep", "action"], 3.0)
def _(d, seed, **kw): return materials.take("footsteps_run",d,seed,**kw)
@sound("door_creak", "ประตูเอี๊ยด", ["foley", "door", "horror"], 2.2)
def _(d, seed, **_):
    t = T(d)
    f = 380 + 160 * np.sin(TAU * .4 * t) + 40 * np.sin(TAU * 3 * t)
    pulses = (np.sin(TAU * np.cumsum(f) / SR) > .97).astype(float)
    x = lp(pulses, 2400) * 3 + np.sin(TAU * np.cumsum(f * 2) / SR) * .05
    return reverb(x * env(len(t), .1, None, .4), .5, .35)
@sound("door_slam", "ประตูปิดปัง", ["foley", "door", "impact"], 1.2)
def _(d, seed, **kw): return materials.take("door_slam",d,seed,**kw)
@sound("door_knock", "เคาะประตู 3 ครั้ง", ["foley", "door"], 1.6)
def _(d, seed, **kw): return materials.take("door_knock",d,seed,**kw)
@sound("door_open_wood", "เปิดประตูไม้", ["foley", "door"], 1.2)
def _(d, seed, **_):
    out = make("door_creak", d, seed).astype(np.float64) * .6
    place(out, to_st(thump(140, .2, .6, seed, .6)), 0)
    return out
@sound("wood_creak", "ไม้ลั่นเอี๊ยด (พื้น/ฝา)", ["foley", "house", "horror"], 1.2)
def _(d, seed, **_):
    t = T(.9); f = 220 + 80 * np.sin(TAU * .9 * t)
    return lp((np.sin(TAU * np.cumsum(f) / SR) > .95).astype(float), 1500) * 2 * env(len(t), .1, None, .3)
@sound("cloth_rustle", "ผ้าเสียดสี", ["foley", "cloth"], .8)
def _(d, seed, **_):
    n_ = int(.6 * SR); return lp(noise(n_, seed), 2500) * env(n_, .05, None, .25) * (.5 + .5 * np.abs(np.sin(TAU * 3 * T(.6)))) * .4
@sound("leaves_rustle", "ใบไม้/ใบตองเสียดสี", ["foley", "nature", "horror"], 2.0)
def _(d, seed, **_):
    t = T(d)
    crack = (_rng(seed).random(len(t)) > .9985) * _rng(seed + 1).uniform(.3, 1, len(t))
    body = lp(noise(len(t), seed), 1400) * (.4 + .6 * np.abs(np.sin(TAU * .6 * t))) * .25
    return lp(crack, 2500) * 3 + body * env(len(t), .3, None, .5)
@sound("dragging", "เสียงลากของบนพื้น", ["foley", "horror"], 3.0)
def _(d, seed, **_):
    t = T(d); return lp(noise(len(t), seed), 500) * (.5 + .5 * np.sin(TAU * .5 * t)) * env(len(t), .5, None, .6) * .8
@sound("water_splash", "น้ำกระเซ็น", ["foley", "water"], 1.0)
def _(d, seed, **kw): return materials.take("water_splash",d,seed,**kw)
@sound("water_drip", "น้ำหยด (ติ๋ง)", ["foley", "water", "horror"], .6)
def _(d, seed, **kw): return materials.take("water_drip",d,seed,**kw)
@sound("water_drips_loop", "น้ำหยดเป็นจังหวะ", ["foley", "water", "loop"], 10, True)
def _(d, seed, **kw): return materials.take("water_drips_loop",d,seed,**kw)
@sound("glass_break", "แก้วแตก", ["foley", "impact"], 1.5)
def _(d, seed, **_):
    t = T(1.2); x = np.zeros(len(t)); r = _rng(seed)
    for i in range(30):
        place(x, np.sin(TAU * r.uniform(2500, 7000) * T(.15)) * np.exp(-T(.15) * 30) * r.uniform(.2, .6), r.uniform(0, .5))
    return x + hp(noise(len(t), seed), 3000) * np.exp(-t * 20) * .5
@sound("body_fall", "คนล้มตึง", ["foley", "impact"], 1.0)
def _(d, seed, **kw): return materials.take("body_fall",d,seed,**kw)
@sound("thud", "ของตกตุ้บ", ["foley", "impact"], .6)
def _(d, seed, **kw): return materials.take("thud",d,seed,**kw)
@sound("paper_flip", "พลิกหน้ากระดาษ", ["foley", "paper"], .6)
def _(d, seed, **_):
    n_ = int(.35 * SR); return bp(noise(n_, seed), 800, 4000) * env(n_, .02, None, .15) * .5
@sound("keys_jingle", "พวงกุญแจ", ["foley"], 1.0)
def _(d, seed, **_):
    out = np.zeros(int(d * SR)); r = _rng(seed)
    for i in range(10):
        place(out, np.sin(TAU * r.uniform(3000, 5500) * T(.2)) * np.exp(-T(.2) * 25) * .3, r.uniform(0, .5))
    return out
@sound("phone_ring", "โทรศัพท์ดัง", ["foley", "modern"], 3.0)
def _(d, seed, **_):
    out = np.zeros(int(d * SR))
    for i in range(int(d / 1.2)):
        tt = T(.8); place(out, (np.sin(TAU * 880 * tt) + np.sin(TAU * 1320 * tt)) * (np.sin(TAU * 20 * tt) > 0) * .3, i * 1.2)
    return out
@sound("phone_vibrate", "มือถือสั่น", ["foley", "modern"], 2.0)
def _(d, seed, **_):
    t = T(d); return lp(np.sign(np.sin(TAU * 150 * t)), 400) * (np.sin(TAU * 1.2 * t) > 0) * .4
@sound("switch_click", "กดสวิตช์ไฟ", ["foley", "house"], .3)
def _(d, seed, **_):
    t = T(.05); return hp(noise(len(t), seed), 1500) * np.exp(-t * 200)
@sound("match_strike", "จุดไม้ขีด", ["foley", "fire"], 1.5)
def _(d, seed, **_):
    t = T(1.2); x = bp(noise(len(t), seed), 1000, 5000) * np.exp(-t * 8) * .6
    return x + lp(noise(len(t), seed + 1), 900) * env(len(t), .2, None, .4) * .2
@sound("fire_crackle", "ไฟปะทุ (วนได้)", ["foley", "fire", "loop"], 10, True)
def _(d, seed, **_):
    def cr(r):
        n_ = int(r.uniform(.004, .02) * SR); return lp(noise(n_, int(r.integers(1e6))), 3000) * np.hanning(n_) * r.uniform(.2, .8)
    return _events(d, 14, cr, seed, .4) + to_st(lp(noise(int(d * SR), seed), 200) * .15)
@sound("motorbike_pass", "มอเตอร์ไซค์ขับผ่าน", ["foley", "vehicle"], 4.0)
def _(d, seed, **_):
    t = T(d); e = np.exp(-((t - d / 2) / (d / 5)) ** 2)
    f = 90 * (1 + .1 * np.tanh((d / 2 - t) * 2))
    x = lp(np.sign(np.sin(TAU * np.cumsum(f) / SR)), 1200) * e
    pan = np.tanh((t - d / 2) * 1.5)
    return np.stack([x * np.sqrt(.5 * (1 - pan)), x * np.sqrt(.5 * (1 + pan))], 1)

# ================================================================ HORROR / TENSION (20)
@sound("heartbeat", "หัวใจเต้น (ปรับ bpm)", ["horror", "tension", "loop"], 8, True)
def _(d, seed, bpm=80, bpm_end=None, **_):
    out = np.zeros(int(d * SR)); t = 0.0
    bpm_end = bpm_end or bpm
    while t < d - .3:
        b = bpm + (bpm_end - bpm) * t / d
        for dt, a in ((0, 1), (.22, .7)):
            tt = T(.18); place(out, np.sin(TAU * 52 * tt * (1 - tt * 2)) * np.exp(-tt * 28) * a, t + dt)
        t += 60 / b
    return out
@sound("breath_fast", "หายใจหอบ", ["horror", "human"], 4.0)
def _(d, seed, **_):
    out = np.zeros(int(d * SR)); t = 0.0; i = 0
    while t < d - .3:
        n_ = int(.28 * SR); place(out, bp(noise(n_, seed + i), 400, 1800) * np.sin(np.pi * np.linspace(0, 1, n_)) * (.6 if i % 2 else .4), t); t += .33; i += 1
    return out
@sound("breath_hold", "กลั้นหายใจ (สูดเฮือก)", ["horror", "human"], 1.2)
def _(d, seed, **_):
    n_ = int(.6 * SR); return bp(noise(n_, seed), 500, 2200) * np.linspace(0, 1, n_) ** 2 * env(n_, .01, None, .05)
@sound("whisper", "เสียงกระซิบ (ไม่มีคำ)", ["horror", "voice"], 3.0)
def _(d, seed, **_):
    t = T(d); r = _rng(seed)
    am = np.zeros(len(t))
    for i in range(int(d * 5)):
        place(am, np.sin(np.pi * np.linspace(0, 1, int(.15 * SR))), r.uniform(0, d))
    x = bp(noise(len(t), seed), 1200, 3500) * np.clip(am, 0, 1) * .5
    return stereo(reverb(x, .6, .4), r.uniform(-.6, .6), delay_ms=15)
@sound("drone_low", "เสียงต่ำกดดัน (ยาว)", ["horror", "tension", "music", "loop"], 15, True)
def _(d, seed, f=49, **_):
    t = T(d)
    x = sum(a * np.sin(TAU * f * m * t + k) for k, (m, a) in enumerate(((1, 1), (1.5, .4), (2.01, .3), (.5, .6), (2.99, .12))))
    x *= (.7 + .3 * np.sin(TAU * .13 * t))
    return stereo(x, 0, delay_ms=18) * .5
@sound("drone_rise", "เสียงต่ำค่อยๆ สูงขึ้น (บิลด์)", ["horror", "tension", "music"], 8)
def _(d, seed, f=46, **_):
    t = T(d); fr = f * (1 + .5 * (t / d) ** 2)
    ph = TAU * np.cumsum(fr) / SR
    x = (np.sin(ph) + .5 * np.sin(1.5 * ph) + .3 * np.sin(2.01 * ph)) * (t / d) ** 1.2
    return stereo(x, 0, delay_ms=15)
@sound("sting_boom", "ตุ้ม! (ตกใจ)", ["horror", "sting", "impact"], 5.0)
def _(d, seed, low=36, **_):
    t = T(d)
    boom = np.sin(TAU * low * t * (1 - .3 * t / d)) * np.exp(-t * 1.2)
    cl = sum(np.sin(TAU * f * t + k) for k, f in enumerate((1244, 1318, 1864, 2489))) * np.exp(-t * .9) * .08 * np.minimum(1, t * 20)
    hit = lp(noise(len(t), seed), 300) * np.exp(-t * 8) * .4
    return stereo(boom + cl + hit, 0, delay_ms=12)
@sound("sting_reveal", "ตึ่ง (เฉลย/พลิกเรื่อง)", ["horror", "sting", "music"], 4.0)
def _(d, seed, **_):
    t = T(d)
    x = sum(np.sin(TAU * f * t) for f in (110, 116.5, 164.8)) * np.exp(-t * .8)
    return stereo(x + np.sin(TAU * 55 * t) * np.exp(-t * 1.5), 0, delay_ms=10)
@sound("braam", "แบรม (ฮอลลีวูดหนักๆ)", ["horror", "sting", "trailer"], 4.0)
def _(d, seed, **_):
    t = T(d); f = 55
    ph = TAU * f * t
    x = sum(np.sign(np.sin(ph * m + m)) / m for m in (1, 1.01, 2, 3))
    return stereo(lp(x, 900) * env(len(t), .03, 1.2, .8), 0, delay_ms=20)
@sound("riser", "ไรเซอร์ (เร่งก่อนตกใจ)", ["horror", "tension", "transition"], 3.0)
def _(d, seed, **_):
    t = T(d); fr = 200 + 1800 * (t / d) ** 2
    x = np.sin(TAU * np.cumsum(fr) / SR) * (t / d) ** 2 * .6
    return stereo(x, 0, delay_ms=8)
@sound("reverse_swell", "เสียงดูดย้อน (ก่อนเปลี่ยนฉาก)", ["transition", "tension"], 2.0)
def _(d, seed, **_):
    x = make("sting_reveal", d, seed)[::-1, 0] * np.linspace(0, 1, int(d * SR)) ** 2
    return x
@sound("sub_drop", "ซับดิ่ง (ตุ้มต่ำ)", ["impact", "transition"], 2.0)
def _(d, seed, **_):
    t = T(d); return np.sin(TAU * np.cumsum(80 * np.exp(-t * 2)) / SR) * np.exp(-t * 1.5)
@sound("ghost_wail", "เสียงผีโหยหวน", ["horror", "voice", "ghost"], 3.5)
def _(d, seed, **_):
    t = T(d); f = 600 + 200 * np.sin(TAU * .5 * t) + 30 * np.sin(TAU * 6 * t)
    x = np.sin(TAU * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2
    return stereo(reverb(lp(x, 2500), 1.0, .6), 0, delay_ms=25)
@sound("evil_laugh_echo", "หัวเราะหลอนก้อง (สังเคราะห์)", ["horror", "voice"], 3.0)
def _(d, seed, **_):
    out = np.zeros(int(d * SR))
    for i in range(6):
        tt = T(.16); f = 240 - i * 12
        v = (np.sin(TAU * f * tt) + .5 * np.sign(np.sin(TAU * f * 2 * tt))) * np.sin(np.pi * tt / .16)
        place(out, lp(v, 2200) * (1 - i * .1), i * .22)
    return stereo(reverb(out, 1.0, .6), 0, delay_ms=30)
@sound("music_box_creepy", "กล่องดนตรีหลอน", ["horror", "music"], 8.0)
def _(d, seed, **_):
    notes = [1047, 1175, 1319, 1047, 988, 880, 988, 1047, 0, 784, 880, 988, 880, 784, 740, 784]
    out = np.zeros(int(d * SR)); t = 0.0; i = 0
    while t < d - .5:
        f = notes[i % len(notes)] * (1 - .002 * t)
        if f:
            tt = T(1.0); place(out, (np.sin(TAU * f * tt) + .3 * np.sin(TAU * f * 3.01 * tt)) * np.exp(-tt * 4) * .4, t)
        t += .38 * (1 + .02 * t); i += 1
    return stereo(reverb(out, .7, .4), 0, delay_ms=10)
@sound("bell_toll", "ระฆังตีช้าๆ (วัด/ลางร้าย)", ["horror", "temple"], 8.0)
def _(d, seed, n=3, **_):
    out = np.zeros(int(d * SR))
    for i in range(n):
        tt = T(4.0); place(out, sum(a * np.sin(TAU * f * tt) for f, a in ((220, 1), (440.6, .5), (603, .35), (881, .2))) * np.exp(-tt * .8), i * 2.6)
    return stereo(reverb(out, .9, .3), 0, delay_ms=12)
@sound("gong", "ฆ้อง/โหม่ง", ["thai", "temple", "music"], 5.0)
def _(d, seed, **_):
    t = T(d); x = sum(a * np.sin(TAU * f * t * (1 + .002 * np.sin(TAU * 4 * t))) for f, a in ((98, 1), (196.5, .5), (294, .3), (523, .15)))
    return stereo(x * np.exp(-t * .7) * np.minimum(1, t * 80), 0, delay_ms=10)
@sound("chains_rattle", "โซ่สั่น", ["horror", "metal"], 2.0)
def _(d, seed, **_):
    out = np.zeros(int(d * SR)); r = _rng(seed)
    for i in range(24):
        place(out, np.sin(TAU * r.uniform(1800, 4200) * T(.12)) * np.exp(-T(.12) * 35) * r.uniform(.2, .5), r.uniform(0, d - .2))
    return reverb(out, .5, .3)
@sound("metal_screech", "เหล็กขูดแหลม", ["horror", "metal"], 2.0)
def _(d, seed, **_):
    t = T(d); f = 2200 + 400 * np.sin(TAU * 1.3 * t)
    return np.sin(TAU * np.cumsum(f) / SR) * (.5 + .5 * np.sin(TAU * 17 * t)) * env(len(t), .05, None, .4) * .4
@sound("tinnitus", "หูอื้อ (หลังเสียงดัง)", ["horror", "shock"], 4.0)
def _(d, seed, **_):
    t = T(d); return np.sin(TAU * 6000 * t) * np.exp(-t * .8) * .25

# ================================================================ MUSIC beds & cues (14) - all tonal
def pluck(f, d, g=1.0, bright=1.0):
    t = T(d); return sum(a * np.sin(TAU * f * m * t) for m, a in ((1, 1), (2, .35 * bright), (3, .15 * bright), (4.02, .06 * bright))) * np.exp(-t * 2.4) * np.minimum(1, t * 200) * g

NOTE = {n: 440 * 2 ** ((i - 9) / 12 + o - 4) for o in range(2, 7) for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]) for n in [f"{n}{o}"]}

def seq(d, notes, beat, inst, g=1.0, bass=None, bass_every=2):
    out = np.zeros(int(d * SR)); t = 0.0; i = 0
    while t < d - .2:
        n = notes[i % len(notes)]
        if n:
            place(out, inst(NOTE[n], 1.8) * g, t)
        if bass and i % bass_every == 0:
            b = bass[(i // bass_every) % len(bass)]
            place(out, inst(NOTE[b] / 2, 2.6) * g * .9, t)
        t += beat; i += 1
    return out

@sound("music_memory_pluck", "เพลงย้อนอดีต (ดีดเบาๆ)", ["music", "memory", "loop"], 30, True)
def _(d, seed, **_):
    m = ["E4", "G4", "A4", "C5", "A4", "G4", "E4", "D4", "E4", "G4", "A4", "G4", "E4", "D4", "C4", "D4"]
    x = seq(d, m, .62, pluck, .5, ["A3", "A3", "G3", "G3", "E3", "E3", "D3", "D3"])
    pad = lp(sum(np.sin(TAU * f * T(d)) for f in (110, 164.8, 220.5)), 600) * .05
    return stereo(reverb(x + pad, .6, .3), 0, delay_ms=8)
@sound("music_sad", "เพลงเศร้า (เปียโนจำลอง)", ["music", "sad", "loop"], 30, True)
def _(d, seed, **_):
    m = ["A4", 0, "C5", "B4", "A4", 0, "E4", 0, "F4", 0, "A4", "G4", "E4", 0, 0, 0]
    return stereo(reverb(seq(d, m, .7, lambda f, dd: pluck(f, dd, 1, .5), .5, ["A2", "F2", "C3", "E2"], 4), .8, .4), 0, delay_ms=10)
@sound("music_happy", "เพลงสดใส (ชีวิตประจำวัน)", ["music", "happy", "loop"], 30, True)
def _(d, seed, **_):
    m = ["C5", "E5", "G5", "E5", "D5", "F5", "A5", "F5", "E5", "G5", "C6", "G5", "D5", "G5", "B5", "G5"]
    return stereo(seq(d, m, .25, pluck, .35, ["C3", "F3", "C3", "G3"], 4), 0, delay_ms=6)
@sound("music_thai_khim", "เพลงไทยพื้นบ้าน (ขิม/ระนาดจำลอง เพนทาโทนิก)", ["music", "thai", "loop"], 30, True)
def _(d, seed, **_):
    scale = ["C5", "D5", "E5", "G5", "A5", "C6"]
    r = _rng(seed); m = [scale[i] for i in r.integers(0, 6, 32)]
    x = seq(d, m, .22, lambda f, dd: pluck(f, dd, 1, 1.4), .3)
    x += seq(d, ["C4", "G3"], .88, pluck, .3)
    return stereo(reverb(x, .4, .25), 0, delay_ms=6)
@sound("music_khaen_drone", "แคน/หมอลำ (โดรนพื้นบ้าน)", ["music", "thai", "isan", "loop"], 30, True)
def _(d, seed, **_):
    t = T(d)
    reed = lambda f: lp(np.sign(np.sin(TAU * f * t)) * .5 + np.sin(TAU * f * t), 2500)
    x = (reed(220) + reed(330) * .6 + reed(440) * .4) * (.7 + .3 * np.sin(TAU * 1.6 * t)) * .15
    x += seq(d, ["A4", "C5", "D5", "E5", "D5", "C5", "A4", "G4"], .45, pluck, .35)
    return stereo(x, 0, delay_ms=10)
@sound("music_tension_pulse", "จังหวะตึงเครียด (ชีพจร)", ["music", "tension", "loop"], 30, True)
def _(d, seed, bpm=96, **_):
    out = np.zeros(int(d * SR)); t = 0.0; i = 0
    while t < d:
        place(out, np.sin(TAU * 55 * T(.3)) * np.exp(-T(.3) * 12) * (1 if i % 4 == 0 else .5), t); t += 60 / bpm / 2; i += 1
    return stereo(out + make("drone_low", d, seed)[:, 0] * .4, 0, delay_ms=10)
@sound("music_chase", "เพลงไล่ล่า (กลองเร็ว)", ["music", "action", "loop"], 30, True)
def _(d, seed, **_):
    out = np.zeros(int(d * SR)); t = 0.0; i = 0
    while t < d:
        place(out, thump(60 if i % 4 == 0 else 110, .2, 1 if i % 4 == 0 else .5, seed + i, .3), t); t += .16; i += 1
    out += seq(d, ["D3", "D3", "F3", "D3", "G3", "F3", "D3", "C3"], .32, lambda f, dd: pluck(f, dd, 1, 1.5), .4)
    return stereo(out, 0, delay_ms=6)
@sound("music_lullaby", "เพลงกล่อมเด็ก", ["music", "child", "loop"], 30, True)
def _(d, seed, **_):
    m = ["G4", "E4", "G4", "E4", "A4", "G4", "E4", 0, "D4", "E4", "G4", "E4", "D4", "C4", 0, 0]
    return stereo(reverb(seq(d, m, .55, lambda f, dd: pluck(f, dd, 1, .6), .5), .6, .3), 0, delay_ms=8)
@sound("music_mystery", "เพลงลึกลับ (สืบสวน)", ["music", "mystery", "loop"], 30, True)
def _(d, seed, **_):
    m = ["E4", 0, "G4", "F#4", 0, "D#4", "E4", 0, "B3", 0, "C4", "B3", 0, 0, 0, 0]
    return stereo(reverb(seq(d, m, .45, pluck, .5, ["E2", "C2"], 8), .7, .35) + make("drone_low", d, seed, f=41.2)[:, 0] * .3, 0, delay_ms=12)
@sound("music_ending", "คอร์ดจบเรื่อง", ["music", "ending"], 6.0)
def _(d, seed, **_):
    x = sum(pluck(NOTE[n], 5.5, .5, .6) for n in ("A3", "C4", "E4", "A4"))
    return stereo(reverb(x, .8, .4), 0, delay_ms=12)
@sound("title_hit", "เสียงขึ้นชื่อเรื่อง", ["music", "title", "sting"], 6.0)
def _(d, seed, **_): return make("sting_boom", d, seed, low=33) + make("gong", d, seed) * .4
@sound("comic_boing", "ตึ๋ง (ตลก)", ["comic"], 1.0)
def _(d, seed, **_):
    t = T(.7); f = 300 + 200 * np.sin(TAU * 8 * t) * np.exp(-t * 4)
    return np.sin(TAU * np.cumsum(f) / SR) * np.exp(-t * 4)
@sound("comic_slide_whistle", "หวีดสไลด์ (ตลก ตกลงมา)", ["comic"], 1.2)
def _(d, seed, **_):
    t = T(1.0); f = 1600 - 1200 * t
    return np.sin(TAU * np.cumsum(f) / SR) * env(len(t), .02, None, .1) * .6
@sound("comic_tada", "ทาดา!", ["comic", "happy"], 1.5)
def _(d, seed, **_):
    out = np.zeros(int(d * SR))
    place(out, pluck(NOTE["C5"], .3, .5) + pluck(NOTE["E5"], .3, .4), 0)
    place(out, sum(pluck(NOTE[n], 1.2, .4) for n in ("C5", "E5", "G5", "C6")), .18)
    return out

# ================================================================ UI / transitions (8)
@sound("whoosh", "วู้ช (ปัด/เปลี่ยนฉาก)", ["transition", "ui"], 1.2)
def _(d, seed, **_):
    n_ = int(.9 * SR); e = np.sin(np.pi * np.linspace(0, 1, n_)) ** 2
    return stereo(lp(noise(n_, seed), 900) * e * .7, 0, delay_ms=10)
@sound("swoosh_fast", "ฟึ่บ (เร็ว)", ["transition", "ui", "action"], .5)
def _(d, seed, **_):
    n_ = int(.3 * SR); return lp(noise(n_, seed), 1600) * np.sin(np.pi * np.linspace(0, 1, n_)) ** 3
@sound("pop", "ป๊อป", ["ui", "comic"], .3)
def _(d, seed, **_):
    t = T(.12); return np.sin(TAU * 600 * t * (1 + 5 * t)) * np.exp(-t * 40)
@sound("ding", "ติ๊ง", ["ui"], 1.5)
def _(d, seed, **_):
    t = T(1.2); return (np.sin(TAU * 1760 * t) + .3 * np.sin(TAU * 3520 * t)) * np.exp(-t * 3)
@sound("click_ui", "คลิก", ["ui"], .2)
def _(d, seed, **_):
    t = T(.03); return np.sin(TAU * 2500 * t) * np.exp(-t * 300)
@sound("typewriter", "พิมพ์ดีด (วนได้)", ["ui", "text", "loop"], 4.0, True)
def _(d, seed, **_):
    out = np.zeros(int(d * SR)); r = _rng(seed); t = .05
    while t < d:
        place(out, hp(noise(int(.04 * SR), int(r.integers(1e6))), 1200) * np.exp(-T(.04) * 200) * .6 + thump(200, .04, .3, 1, 0), t); t += r.uniform(.07, .16)
    return out
@sound("camera_shutter", "ชัตเตอร์กล้อง", ["ui", "camera"], .5)
def _(d, seed, **_):
    out = np.zeros(int(d * SR)); place(out, hp(noise(int(.03 * SR), seed), 1000) * .6, 0); place(out, hp(noise(int(.04 * SR), seed + 1), 800) * .5, .09)
    return out
@sound("magic_shimmer", "ประกายวิเศษ", ["magic"], 2.0)
def _(d, seed, **_):
    out = np.zeros(int(d * SR)); r = _rng(seed)
    for i in range(18):
        f = r.choice([1568, 1760, 2093, 2349, 2637]); place(out, np.sin(TAU * f * T(.6)) * np.exp(-T(.6) * 6) * .25, i * .08)
    return stereo(reverb(out, .6, .4), 0, delay_ms=15)

def _score_cue(inst,thai,harm,decay,attack,motif,label,notes,beats):
    @sound(f"cue_{inst}_{motif}",f"{thai} — {label}",["music","cue",inst,motif],dur=2.8)
    def play(d,seed,**kw):
        out=np.zeros((int(d*SR),2))
        for i,(note,beat) in enumerate(zip(notes,beats)):
            length=min(.90,decay*4);freq=261.63*2**(note/12)
            wave=tone(freq,length,harm)*env(int(length*SR),a=attack,d=decay,r=.055)
            place(out,stereo(wave,.28*math.sin(i*2)),beat*d,.83**(i%3))
        return out

for inst,thai,harm,decay,attack in [
    ("woodbar","ระนาดไม้",((1,1),(3.97,.22),(9.2,.07)),.14,.003),
    ("glass","แก้วกังวาน",((1,1),(2.72,.32),(5.3,.11)),.35,.005),
    ("reed","ปี่นุ่ม",((1,1),(3,.27),(5,.13)),.46,.07),
    ("flute","ขลุ่ย",((1,1),(2,.12),(3,.05)),.43,.09),
    ("plucked","สายดีด",((1,1),(2,.48),(3,.25),(4,.1)),.21,.006),
    ("bell","กระดิ่ง",((1,1),(2.4,.52),(4.2,.24)),.44,.004),
    ("kalimba","ลิ้นโลหะ",((1,1),(4.8,.24),(7.1,.1)),.25,.005),
    ("organ","ออร์แกน",((1,1),(2,.58),(4,.30)),.51,.085),
    ("felt","คีย์สักหลาด",((1,1),(2,.31),(3,.10)),.28,.022),
    ("gong","ฆ้องเล็ก",((.5,.89),(1,.63),(1.57,.30),(2.18,.14)),.55,.018),
]:
    for motif,label,notes,beats in [
        ("arrival","มาถึง",(0,4,7),(.06,.23,.47)),("question","ตั้งคำถาม",(0,3,2,7),(.04,.17,.44,.67)),
        ("answer","ได้คำตอบ",(7,4,0),(.05,.28,.50)),("warning","สัญญาณเตือน",(0,1,0,-5),(.04,.18,.31,.60)),
        ("search","ออกตามหา",(-5,0,2,3,2),(.02,.16,.31,.50,.71)),("relief","โล่งใจ",(7,9,7,4),(.04,.22,.46,.61)),
        ("secret","พบเบาะแส",(0,6,7),(.09,.37,.68)),("farewell","อำลา",(4,2,0,-5),(.03,.27,.48,.73)),
        ("wonder","ตื่นตา",(0,7,12,16),(.05,.18,.33,.56)),("tiptoe","ย่องเบา",(-5,-2,0,-2),(.07,.20,.48,.74)),
    ]:
        _score_cue(inst,thai,harm,decay,attack,motif,label,notes,beats)
def _foley_bank(name,label,freq,harm,decay,glide,grain):
    for action,thai,times in [
        ("single","หนึ่งครั้ง",(.09,)),("double","สองครั้ง",(.09,.33)),("triple","สามครั้ง",(.07,.26,.48)),
        ("approach","ใกล้เข้ามา",(.05,.33,.55,.71,.83)),("depart","ห่างออกไป",(.05,.18,.34,.57,.85)),
        ("hesitate","เว้นลังเล",(.07,.19,.61)),("answer","รับส่ง",(.06,.21,.66,.80)),
        ("steady","จังหวะสม่ำเสมอ",(.06,.24,.42,.60,.78)),("urgent","จังหวะเร่ง",(.03,.27,.45,.59,.69,.77,.83)),
        ("finish","จังหวะจบ",(.05,.19,.33,.63)),
    ]:
        @sound(f"{name}_{action}",f"{label} — {thai}",["foley",name,action],dur=1.65)
        def play(d,seed,_times=times,_act=action,**kw):
            out=np.zeros((int(d*SR),2));rng=_rng(seed+23)
            for j,at in enumerate(_times):
                material={"display_latch":"latch","rail_clack":"rail","track_step":"shoe",
                          "baking_tray":"tray","stage_block":"block","rain_on_tin":"tin","press_stamp":"door"}.get(name)
                if material:
                    gain=(.24+.76*at) if _act=="approach" else (1-.81*at) if _act=="depart" else rng.uniform(.69,1)
                    place(out,stereo(materials.hit(material,rng),.6*(at-.45)),at*d,gain)
                    if name in ("press_stamp","display_latch","rail_clack","track_step"):
                        second="shoe" if name=="track_step" else "latch"
                        place(out,stereo(materials.hit(second,rng)),at*d+.058,.37*gain)
                    continue
                n=int(SR*min(.7,decay*6));t=np.arange(n)/SR
                f=freq*(1+rng.uniform(-.027,.027));phase=TAU*f*(t+glide*.035*(1-np.exp(-t/.035)))
                wave=sum(g*np.sin(m*phase) for m,g in harm)*np.exp(-t/decay)
                if grain:wave+=grain*lp(rng.standard_normal(n),1300)*np.exp(-t/.019)
                wave*=np.minimum(1,t/.003)*np.minimum(1,(n/SR-t)/.014)
                gain=(.24+.76*at) if _act=="approach" else (1-.81*at) if _act=="depart" else .8+.18*math.cos(j*2)
                place(out,stereo(wave,.6*(at-.45)),at*d,gain)
            return out

for spec in [
 ("display_latch","สลักตู้จัดแสดง",740,((1,1),(2.31,.25)),.041,-.25,.27),
 ("rail_clack","ล้อผ่านรอยต่อราง",132,((1,1),(2.7,.54),(5.1,.24)),.082,.45,.72),
 ("track_step","รองเท้าลงลู่วิ่ง",83,((1,1),(1.6,.24)),.048,.8,.91),
 ("panel_ping","แผงยานตอบรับ",831,((1,1),(1.5,.28)),.18,-.22,0),
 ("sonar_return","เสียงสะท้อนโซนาร์",1120,((1,1),(2,.07)),.145,.16,0),
 ("baking_tray","ถาดอบแตะโต๊ะ",339,((1,1),(2.73,.44),(4.28,.31)),.19,.06,.19),
 ("stage_block","เคาะไม้ให้คิวเวที",494,((1,1),(3.8,.38)),.074,.13,.24),
 ("rain_on_tin","หยดฝนกระทบสังกะสี",618,((1,1),(3.12,.48),(5.31,.19)),.105,.62,.23),
 ("press_stamp","แท่นพิมพ์กดกระดาษ",103,((1,1),(2.13,.54)),.063,.33,.61),
 ("trail_chime","กระดิ่งบอกทาง",1254,((1,1),(2.52,.47),(4.04,.18)),.32,.005,0),
]:_foley_bank(*spec)
from .hero_pack import TEAMS
from .hero_sounds import register as _register_hero_calls

_register_hero_calls(sound, TEAMS, SR)
from .audio_music import register as _register_audio_music
from .audio_scenes import register as _register_audio_scenes

_register_audio_music(sound, SR)
_register_audio_scenes(sound, SR)
from .exp_sounds import register as _register_exp_sounds
_register_exp_sounds(sound, SR)
REG_COUNT = len(REG)

# ================================================================ CLI
if __name__ == "__main__":
    import subprocess, argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true"); ap.add_argument("--play"); ap.add_argument("--all-mp3")
    a = ap.parse_args()
    if a.list:
        for s in REG.values():
            print(f"{s.id:28s} {s.dur:5.1f}s {'loop' if s.loop else '    '} {s.th}")
    if a.play:
        save(a.play, a.play + ".wav"); print("wrote", a.play + ".wav")
    if a.all_mp3:
        with subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","f32le","-ar",str(SR),"-ac","2",
                               "-i","pipe:0","-b:a","128k",a.all_mp3],stdin=subprocess.PIPE) as encoder:
            with encoder.stdin as stream:
                for s in REG.values():
                    clip=make(s.id,dur=min(s.dur,6))[:int(SR*min(s.dur,6))]
                    if not np.isfinite(clip).all() or not np.any(clip):
                        raise ValueError("Invalid preview: "+s.id)
                    stream.write(clip.astype("<f4",copy=False).tobytes())
                    stream.write(bytes(int(.6*SR)*8))
            if encoder.wait():
                raise RuntimeError("Sound preview encoder failed")
        print("wrote", a.all_mp3)
