---
name: cartoon-stickman-code
description: Make Thai narrated stickman cartoon videos (1920x1080 60fps, cinema bars, Thai subtitles, PyThaiTTS with Edge TTS fallback, procedural sound) entirely with code from a story, a synopsis or just a title. Includes 12,428 selectable assets and presets across eight categories plus 24 cinematic camera presets, universal multi-angle staging (12 angles on every scene), handheld drift, and rack-focus DoF. Use when the user asks for a cartoon/animation/การ์ตูน/คลิปเล่าเรื่อง/เรื่องผี/นิทาน in the stickman style, or invokes this skill.
metadata:
  example-prompt: ทำการ์ตูนเรื่องกระสือ 3 นาที แบบเล่าเรื่องสยองขวัญ
---

# Cartoon Stickman Code

**เจ้าของสกิล: Title Sutthiphat (NISIO)**  
[เพจ Facebook: NISIO](https://web.facebook.com/profile.php?id=100090477260333) · [YouTube: Title Sutthiphat](https://www.youtube.com/@ttSutthiphat)

Everything is drawn by Python code (pycairo). No AI images, no stock footage, no logo.
The look: round white heads with big black eyes, stick arms/legs, clothes as simple shapes,
dark-outlined props, layered parallax backgrounds, fog/dust, film grain, black cinema bars
(picture 1920x800 inside 1920x1080), Thai subtitles in the bottom bar, first-person narrator.

**Skill folder (`<SKILL>`):** the directory containing this file (normally `$HOME\.agents\skills\cartoon-stickman-code` on Windows).
**Python to use for EVERYTHING:** `<SKILL>\.venv\Scripts\python.exe`  (below: `PY`)
If that python does not exist, run `<SKILL>\setup.ps1` first.

## HARD RULES (read twice)

1. **For a new film, ask first.** Catalog edits, readiness checks and repairs do not need a story intake. For a film, ask the user with the `ask_user` tool (one form):
   - เรื่อง/ชื่อเรื่อง (title or topic)
   - รายละเอียด: เรื่องย่อ หรือ เรื่องเต็ม (synopsis or full story; may be empty = you invent it)
   - ความยาว (length): suggest 1, 3, 5, 10 minutes; default 3
   - แนวเรื่อง (genre): สยองขวัญ / ลึกลับ / ดราม่า / ตลก / นิทานสอนใจ / อื่นๆ
   - เสียงพากย์: confirm the voice source before starting; tone or gender alone does not select a source.
   Do not ask anything else unless truly blocked. Then work autonomously to the finished MP4.
   Copy this form exactly (`requestedSchema`):
   ```json
   {"properties": {
     "title":   {"type": "string", "title": "ชื่อเรื่อง / หัวข้อ", "description": "เช่น กระสือ, บ้านร้างท้ายซอย"},
     "details": {"type": "string", "title": "รายละเอียดเรื่อง", "description": "เรื่องย่อ หรือ เรื่องเต็ม (เว้นว่างได้ = ให้ AI แต่งเอง)"},
     "minutes": {"type": "string", "title": "ความยาว (นาที)", "enum": ["1", "3", "5", "10"], "default": "3"},
     "genre":   {"type": "string", "title": "แนวเรื่อง", "enum": ["สยองขวัญ", "ลึกลับ", "ดราม่า", "ตลก", "นิทานสอนใจ"], "default": "สยองขวัญ"},
     "voice_source": {"type": "string", "title": "ต้องการใช้เสียงพากย์แบบไหนครับ?", "enum": ["ใช้เสียงฟรี (PyThaiTTS ก่อน ถ้าใช้ไม่ได้จึงใช้ Edge TTS ออนไลน์)", "ใช้เสียงที่มีอยู่แล้ว (ไฟล์เสียงหรือบริการ API)"]}
   }}
   ```
   If the user already gave some of these in the request, ask only for the missing ones (or none).
   If only the voice source is missing, show only `voice_source` and wait for an explicit choice; never assume Edge TTS.
   If the user chose their own voice, request only the missing file or provider/voice ID. Never request API keys in chat.
   If import or provider support is missing, explain what's needed; do not substitute another source without approval.
2. **Original content only.** Write your own story and wording. Never copy a story/script from a video,
   book or the user's reference clip. **Never use tigers/big cats or the "เสือสมิง" story** (someone else's copyrighted work).
3. **Cast for the story, not for the catalog.** For each shot, identify who or what must be
   recognizable and what action the viewer must understand. Search `catalog/index.md` by Thai name,
   English ID and tags; open the closest plate. Reuse an asset if it reads correctly in the shot.
   If a required character, object, location, creature, gesture, effect or sound is missing, **create
   the original asset inside the film project**. Do not rewrite the story to fit the stock, pass off a
   recolour as a missing subject, or wait for separate approval. Follow `references/05-new-assets.md`;
   compare the result beside an older approved asset at shot size before moving on.
4. **No hiss.** Never add continuous white noise. Ambience comes from `sounds.py` (tonal, filtered). QA checks it.
5. **Verify by looking.** After `stills` and after `render`, open the contact sheets / frames with the `view`
   tool and fix what looks wrong (faces cut off, characters hidden behind objects, empty frames).
   Check ground contacts too: paths and roads must not cut across buildings, shrines or feet.
   Location/time labels are film-style captions (no boxes); pick a `pos` with clear sky/wall, away from faces and story details.
   Follow [the location depth checklist](references/04-assets.md#4-depth-who-covers-whom)
   before approving a new set or camera move.
6. **Finish with QA = ALL PASS**, then give the user the MP4 path. Do not stop at a preview.

## The workflow (do these steps in order)

| # | Step | Command / action | Reference |
|---|---|---|---|
| 1 | Collect missing story details and confirm the voice source | `ask_user` form | above |
| 2 | Plan the story: logline, beats, shot list sized to the length | write in your head / session notes | `references/02-story-writing.md` |
| 3 | Create the project folder | `& PY "<SKILL>\new_project.py" "<folder>" --title <ascii_name> --seconds <N>` | `references/01-quickstart.md` |
| 4 | Match assets to shot requirements; design, register and proof what is missing | open the index + plates; put originals in the project's `story.py` | `references/04-assets.md`, `references/05-new-assets.md` |
| 5 | Write `<folder>\story.py` (VOICES, LINES, SHOTS, MUSIC) | edit the file | `references/03-story-py-format.md` + `examples/krasue_3min/story.py` |
| 6 | Validate | `cd <folder>; & PY make.py check` -> fix every ERROR, consider WARNs | `references/07-qa-troubleshooting.md` |
| 7 | Voices + timeline + mix + subtitles | `& PY make.py tts` (cached; internet for first MakHam download or Edge fallback) | `references/06-sound-and-voice.md` |
| 8 | Look at stills | `& PY make.py stills` then `view` `build\stills\sheet_*.jpg` | `references/07-qa-troubleshooting.md` |
| 9 | Fix staging/camera, re-run 8 (and 7 only if text changed) | edit `story.py` | `references/04-assets.md` §staging |
| 10 | Optional timing check, then final render (1080p60, ~3 min for a 3-min film on 6 cores; single-pass GPU encoder + auto session probe) | `& PY make.py preview` (720p30; add shot ids for one scene), then `& PY make.py render` (runs QA at the end) | `references/01-quickstart.md` |
| 11 | Check 3-4 frames of the final MP4 with `view`, confirm QA = ALL PASS | `ffmpeg -ss T -i file.mp4 -frames:v 1 x.png` | — |
| 12 | Report: MP4 path, length, what is in it, anything you could not do | final message | — |

Long renders: run `make.py render` with `mode="async"` and wait for the notification. By default it starts at most six workers and no more than the number of outstanding parts. It resumes
finished parts if interrupted (parts are cached in `build\parts_100`).

## What is in the box

| Category | Count | Module | Sheets |
|---|---|---|---|
| Characters, including nisio (`chibi_blazer_host`), 38 Thai jobs, 300 expansion cast (`exp_characters.py`), plus 50 Thai & foreign ghosts (`exp_ghosts.py` + `horror_face.py`) | 1592 | `stickman/characters.py` | `catalog/characters_*.png` |
| Acting presets (body gesture plus facial reaction), including 300 custom animated poses (`exp_acting.py`) | 1500 | `stickman/acting.py` | `catalog/acting_*.png` |
| Creatures: ghosts, animals, groups, field birds, folklore, fantasy beasts, mechs & aliens (`exp_creatures.py`) | 1500 | `stickman/creatures.py` | `catalog/creatures_*.png` |
| Props: objects, arrangements, story clues, modern vehicles, appliances & 300 expansion items (`exp_props.py`) | 1543 | `stickman/props.py` | `catalog/props_*.png` |
| Scenery: pieces, grounded combinations, workstations & 300 architectural landmarks (`exp_scenery.py`) | 1500 | `stickman/scenery.py` | `catalog/scenery_*.png` |
| Locations: 177 layouts x 10 moods (`@N` dressing, universal `#angle`/`angle=` 12-angle rig, 30 expansion sets `exp_locations.py` + 10 dedicated multi-angle sets `exp_angles.py`) | 1770 | `stickman/locations.py` | `catalog/locations_*.png` |
| Effects: weather, particles, transitions, story markers, shot framings & 300 expansion FX (`exp_effects.py`) | 1523 | `stickman/effects.py` | `catalog/effects_*.png` |
| Sounds: ambience, score, event, rhythmic foley & 300 anti-hiss expansion cues (`exp_sounds.py`) | 1500 | `stickman/sounds.py` | `catalog/sounds_all_preview.mp3` |
| Film engine & Cinematic Camera Rig (TTS, timeline, render, 24 cam presets, multi-curve easing, handheld, Rack-Focus DoF, 12 universal angles) | — | `stickman/engine.py`, `stickman/camera_cinema.py` | — |

**Keep films visually varied.** The [Thai life pack](catalog/gallery/thai_life.md) adds 17 distinct sets (one-point soi, canal,
platform, temple hall; shop, bus, office and dorm interiors), modern props, 38 Thai jobs, `random_cast(seed, n)` for
extras that never repeat, `@N` dressing variants (`soi_alley_night@3`) and `frame_*` foreground framings. Between shots
in one place, change the camera size or side, a framing, the mood or the variant; `make.py check` warns about repeats.
See `references/04-assets.md` (Thai life pack, recipes, camera grammar).

## Reference files (load the one you need)

- `references/01-quickstart.md`: setup, the commands, project folder layout, timings.
- `references/02-story-writing.md`: **the storytelling style** (analysed from the user's approved reference): structure per length, hook, reveal, flashback, cliff-hanger, Thai narration rules, line counts.
- `references/03-story-py-format.md`: every key of `story.py` with examples (time references, keyframes, actors, things, fx, sfx, music, title, camera focus).
- `references/04-assets.md`: how to choose and place assets, sizes, depth order, camera framing, staging recipes.
- `references/05-new-assets.md`: how to draw a NEW asset in the same style (Pen API, unit space, checklist).
- `references/06-sound-and-voice.md`: voices, styles, female-voice fallback, ambience/sfx/music mixing, anti-hiss.
- `references/07-qa-troubleshooting.md`: what to look for in stills, QA checks, common errors and fixes.
- `examples/krasue_3min/story.py`: a complete, rendered 3-minute horror story. **Copy its patterns.**
- `template/story.py`: the 40-second demo every new project starts with.
