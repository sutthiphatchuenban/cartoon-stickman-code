# AGENTS.md — Cartoon Stickman Code

Operating guide for AI agents working **in** or **with** the `cartoon-stickman-code` skill repository (`C:\Users\<user>\.agents\skills\cartoon-stickman-code`).

## 1. Two Operating Modes

1. **Film Production Mode** (user asks to make a cartoon/story/video):
   - Follow [SKILL.md](SKILL.md) strictly, including the `ask_user` intake form (missing title/details/length/genre/voice source) and the 12-step film workflow.
   - Never assume Edge TTS without explicit user approval. Never request or store API keys in chat, `story.py`, or Git.
   - Original content only. Never use tigers/big cats or the "เสือสมิง" story.
2. **Skill Maintenance / Development Mode** (catalog edits, asset additions, bug fixes, engine/camera/QA/doc updates):
   - Do **not** run the film story intake form.
   - Respect all library invariants below and finish with the relevant `tools/check_*.py` checks passing.

---

## 2. Environment & Windows Rules

- **Always use the skill venv Python:** `.\.venv\Scripts\python.exe` (referred to below as `$PY`). Never rely on global `python`.
- If `.venv\Scripts\python.exe` does not exist, run `.\setup.ps1` (installs `uv`, Python 3.12 venv, `pycairo`, `numpy`, `pillow`, `scipy`, `pythaitts==1.0.0`, `edge-tts`, and verifies `ffmpeg`/`ffprobe` with `libass` + `librubberband`).
- **PowerShell gotchas:**
  - Variable names are case-insensitive (`$S` and `$s` collide). Use distinct names like `$SK`, `$PY`, `$txt`.
  - No bash heredocs; pipe `@' ... '@ | & $PY -` and set `$env:PYTHONIOENCODING='utf-8'` when printing Thai text.
  - Always invoke the render engine via a `.py` file (`make.py`) with `if __name__ == "__main__":` — Windows multiprocessing re-imports `__main__` and fails on `<stdin>`.

---

## 3. Repository Structure

```text
cartoon-stickman-code/
├── SKILL.md                  # Agent skill entry point, hard rules, 12-step film workflow
├── AGENTS.md                 # This file (repo & maintenance guide)
├── README.md                 # Public overview (EN/TH) — keep counts synced with catalog
├── setup.ps1                 # Venv + FFmpeg readiness setup
├── new_project.py            # Scaffolds a new film folder (story.py + make.py)
├── template/                 # Starter story.py (40s demo) and make.py runner
├── examples/                 # Complete reference films (krasue_3min, folio_rescue)
├── references/               # Step-by-step manuals (01-quickstart .. 08-location-design)
├── fonts/                    # Bundled Prompt-*.ttf (OFL) for libass captions/cards
├── docs/readme/              # README hero, frames, demo.webp, card_*.jpg
├── catalog/
│   ├── index.md              # Short AI hub (~40 lines): categories, packs, modifiers
│   ├── assets.jsonl          # 15,658 JSON lines (cat, n, id, pack, th, tags, plate/layout/mood/dur/loop)
│   ├── index/<cat>.md        # Per-category tables with pack & plate columns (locations = 500 layouts)
│   ├── gallery/              # Visual contact-sheet pages (README, thai_life, atlas, <cat>.md)
│   ├── <cat>_<n>.png         # 633 illustrated plates (25 cells/plate; 20 for locations/effects)
│   └── *.mp3 / *.jpg         # sounds_all_preview.mp3, location_scout.jpg, sampler previews
├── tools/
│   ├── search_catalog.py     # Fast zero-cairo asset search over catalog/assets.jsonl (+ plate cell row/col)
│   ├── view_asset.py         # Crops one catalog cell to .cache/view/<id>.png so agents LOOK before choosing
│   ├── staging_review.py     # 4-angle location blocking sheets + annotated project shot sheets
│   ├── check_staging.py      # Audits baked hazards vs named spots; project shot staging report
│   ├── check_catalog.py      # Verifies JSONL, index/*.md, 633 PNG plates, all MD links, MP3s
│   ├── check_faces.py        # Verifies neutral face distinctness, outline, blink, speech
│   ├── check_vignettes.py    # Verifies Story Atlas ensemble/vignette silhouette & foot contact
│   └── readme_art.py         # Rebuilds docs/readme/card_*.jpg (--cards) and hero/frames/demo
└── stickman/                 # Python drawing & film engine package
    ├── core.py               # Coordinate system (1920x800), Pen API, Look, Registry (draw capture), libass text
    ├── engine.py             # Film compiler: check/staging, tts, timeline, stills, preview, render, mix, qa
    ├── staging.py            # NOMINAL real-world ratios, wall/ceiling mounts, solid-width measurement, boxes
    ├── camera_cinema.py      # 24 camera presets, easing, handheld drift, Rack-Focus DoF, 12 angles
    ├── catalog.py            # Builds plates, catalog/index.md, index/*.md, assets.jsonl, galleries
    ├── characters.py, acting.py, creatures.py, props.py, scenery.py, locations.py, effects.py, sounds.py
    └── Pack modules:
        ├── Thai life:    thai_life_sets.py, cast_thai.py, city_life_props.py, framing_fx.py
        ├── Hero/Workshop:hero_pack.py, hero_sounds.py, workshop_sets.py, guardian_*.py
        ├── Story Atlas:  story_atlas.py, fauna_atlas.py, atlas_paint.py, ensemble_*.py, vignette_motion.py, audio_*.py, visual_scores.py
        ├── Folio/World:  folio_*.py, story_worlds.py, world_art.py, built_scenery.py, set_dressings.py, set_paint.py, field_instruments.py
        └── Expansions:   exp_characters.py, exp_ghosts.py, horror_face.py, exp_acting.py, exp_creatures.py, exp_props.py, exp_scenery.py, exp_locations.py, exp_angles.py, exp_effects.py, exp_sounds.py
```

---

## 4. Searching Assets & Controlling Visual Style

Never scan raw PNGs blindly or read huge tables end-to-end. Use [tools/search_catalog.py](tools/search_catalog.py) first (reads [catalog/assets.jsonl](catalog/assets.jsonl) without importing `cairo`):

```powershell
& $PY tools\search_catalog.py --stats
& $PY tools\search_catalog.py ผี --cat creatures,characters --limit 20
& $PY tools\search_catalog.py --cat loc --pack core,thai_life ตลาด กลางคืน
& $PY tools\search_catalog.py --pack ghosts --limit 25
& $PY tools\search_catalog.py --plate teen_boy_spiky
& $PY tools\search_catalog.py --cat sounds --tag rain --json
& $PY tools\view_asset.py motorbike            # crop the exact plate cell to .cache/view/motorbike.png
& $PY tools\view_asset.py soi_alley_night      # scenes too; LOOK before writing the shot
& $PY tools\staging_review.py --layout soi_alley --mood night
```

**Catalog-first rule:** the search row now prints the sheet cell (`cell r2c1`). Running
`view_asset.py <id>` writes a single-cell PNG; open it and judge the actual drawing. Never select an
asset or a set from its name alone — that habit caused props/vehicles to be placed through characters.
For locations, `staging_review.py --layout ... --mood ...` renders the four real angles with named
spots (white) and baked hazards (orange). Do this before writing shots in that set.

**Visual style packs (`--pack`):**
- `core` (2,401) + `thai_life` (274): **Best default for grounded Thai stories** (consistent silhouettes, modern Thai streets/shops/jobs, `@N` dressing, `frame_*` framings).
- `ghosts` (50): Thai & international horror spirits (`thg_*`, `fng_*`) with horror face overlays.
- `mapped` (3,230): 323 ground plans × 10 moods. All use `eye`, `reverse`, `side_track` and `high`; keep named actor spots such as `approach` and `workside` across cuts so they follow the active angle.
- `angles` (100 = 10 layouts × 10 moods): Dedicated perspective camera sets (`ang_*`).
- `exp` (2,400): Genre expansion packs (modern, horror, period, fantasy, sci-fi).
- `hero` (2,401): Workshop/adventure teams (`tide_*`, `ember_*`, `grove_*`, `echo_*`, `dune_*`, `frost_*`, `chibi_blazer_host`).
- `atlas` (4,802): Stylized Story Atlas worldbuilding (`ensemble_`, `vignette_`, `fauna_`, `object_`, `setpiece_`, `atlas_`, `visual_`, `audio_`).

Always open the returned `catalog/<plate>.png` with the `view` tool before casting key subjects. If no existing asset fits the script, create a project-local original asset following [references/05-new-assets.md](references/05-new-assets.md) rather than rewriting the story.

---

## 5. Technical Invariants (Do Not Break)

1. **Coordinate System ([stickman/core.py](stickman/core.py)):**
   - World picture area is `1920×800` centered in `1920×1080` (`140px` black cinema bars top and bottom).
   - Every asset uses `draw(ctx, x, y, h, t=0, k=(1,1,1), flip=False, **params)` where `(x, y)` is **bottom-center ground contact** and unit-space `y` goes **up as negative** (`0` = ground, `-1` = top).
2. **Registry, Location Naming & Mandatory 4 Angles Per Map ([stickman/location_angles.py](stickman/location_angles.py)):**
   - Asset IDs must be unique within each category registry.
   - Every location ID follows `<layout>_<mood>` across all 10 moods: `day`, `dusk`, `night`, `horror`, `memory`, `firstlight`, `overcast`, `golden`, `bluehour`, `misty`.
   - **Mandatory 4-Angle Rule:** Every single location layout (all 500 existing layouts AND any newly created or edited map) MUST have **4 real, visually distinct painted camera angles** (`angle_kit` starting with `"eye"` plus 3 location-appropriate perspective angles: e.g. `reverse`, `doorway`, `high`, `low`, `side_track`, `top_down`, `3q_l`, `dash_rev`). Never rely on a flat 2D mirror flip for `#reverse`.
   - Before drawing a map, inspect an actual site photo or plan, record its source, and identify landmarks, walkable routes and boundaries ([location design](references/08-location-design.md)).
   - When adding or editing a map, provide bespoke angle painters via `@layout(..., angles=dict(...), angle_kit=(...))` or tailor `stickman/location_angles.py`, then verify all 4 angles with `& $PY -m tools.check_angles` and visual inspection (`catalog/location_angles_preview.jpg` or per-map 4-panel proof).
   - Every location also supports `@N` dressing suffixes and universal framing/tilt angles (`#ots_l`, `#ots_r`, `#dutch_l`, `#dutch_r`, `#3q_r`).
3. **Face & Character Anatomy ([tools/check_faces.py](tools/check_faces.py)):**
   - Daylight forehead must remain pure white (`255,255,255`), head outline & back view identical across cast, blink & speech mouth articulation active, and every neutral face visually distinct.
4. **Audio Anti-Hiss & Loudness ([references/06-sound-and-voice.md](references/06-sound-and-voice.md)):**
   - Never add continuous white/pink noise beds. Synthesize tonal sounds or short `lp(x, <=1500)` filtered bursts.
   - QA enforces pause energy `>5kHz < 8%` and final loudness `-16..-12 LUFS` (target `-14 LUFS`).
5. **Thai Text Rendering:**
   - Never draw Thai text in pictures via Pillow's default renderer (lacks raqm shaping). Always use `core.text_mask` / `core.text_surface` (`libass` + bundled `fonts/Prompt-*.ttf`).
6. **Pack Classification ([stickman/catalog.py](stickman/catalog.py)):**
   - Keep `_pack_classifier()` importing all 8 category registries **before** reading pack tables such as `thai_life_sets.NAMES` (which are populated when `stickman.locations` registers them).
   - Match Story Atlas prefixes per-category (`dict(zip(CATS, ATLAS_PREFIX))[cat]`), never across all categories (avoids collisions like `effects/vignette_strong`).
7. **Staging Geometry ([stickman/staging.py](stickman/staging.py)):**
   - Floor pieces carry a real-world `NOMINAL` ratio (adult = 1.0). Omit `h=` in `story.py`; the engine multiplies the ratio by the location's perspective adult height (or mapped spot height). Wall/ceiling pieces are in `WALL`/`CEILING` and are never floor-scaled.
   - Solid width comes from the actual ink extents (`RecordingSurface.ink_extents`), not the aspect hint, so wheel/handle overhang counts.
   - Depth is `(z or y, kind)`: at equal depth things draw before actors. Overlaps are checked in the engine (`SpecShot.staging_issues`).
   - **Never bake vehicles (motorbike/bicycle/car/truck/tuk-tuk/oxcart) into a mid layer where an actor spot stands.** A real vehicle spans several silhouettes; stage it as a `thing` instead. `location_angles.py` reverse/top-down painters and `thai_life_sets.py` are subject to the same rule.
   - `Location.ensure_obstacles()` records every prop drawn while a layer is built (`core.record_draws`); keep this mechanism working when editing layers. Reset obstacle caches in `Location.free()`.
   - After touching any location layer or spot, run `& $PY tools\check_staging.py --layout <name> --mood day,night --angles all` (must print ALL PASS).

---

## 6. Maintenance & Verification Commands

Run from the skill root (`$SK`) using `$PY = .\.venv\Scripts\python.exe`:

| Task | Command | When to run |
|---|---|---|
| Rebuild index, JSONL & galleries (fast, ~3s) | `& $PY -m stickman.catalog --index` | After changing catalog metadata, packs, or gallery formatting |
| Rebuild PNG plates + index (single category) | `& $PY -m stickman.catalog characters props` | After adding/editing assets in specific categories |
| Rebuild full catalog (all plates + MP3 + index) | `& $PY -m stickman.catalog` | Before publishing major library expansions |
| Rebuild Thai life pack plates only | `& $PY -m stickman.catalog --pack` | After editing `thai_life_sets`, `cast_thai`, `city_life_props`, `framing_fx` |
| Rebuild README category cards | `& $PY tools\readme_art.py --cards` | Whenever category asset counts or featured cells change |
| **Verify catalog, JSONL, plates, links & MP3s** | `& $PY -m tools.check_catalog` | **Required** after any catalog, index, doc, or gallery edit |
| **Verify all 500×4 real location angles** | `& $PY -m tools.check_angles` | **Required** after adding or editing any location layout or `location_angles.py` |
| **Audit baked hazards vs actor spots** | `& $PY tools\check_staging.py --layout <name> --mood day,night --angles all` | **Required** after editing any location layer/spot or `location_angles.py` |
| **Render blocking/annotated staging sheets** | `& $PY tools\staging_review.py --layout <name> --mood night` / `--project <folder>` | Before writing/approving shots; view the PNGs |
| **Crop a catalog cell for review** | `& $PY tools\view_asset.py <asset_id>` | Every time you shortlist a character/prop/scene |
| **Rebuild 4-angle visual showcase** | `& $PY -m stickman.catalog --angles-preview` | After updating perspective angle painters |
| **Verify character faces** | `& $PY -m tools.check_faces` | **Required** after editing `characters.py`, `portrait.py`, `exp_characters.py`, `exp_ghosts.py` |
| **Verify Story Atlas silhouettes & motion** | `& $PY -m tools.check_vignettes` | **Required** after editing `ensemble_*` or `vignette_*` |

**When adding new assets to the shipped library (not project-local):**
1. Register them in the target module and update `_pack_classifier()` / `_PACK_NOTES` in [stickman/catalog.py](stickman/catalog.py) if introducing a new pack.
2. Regenerate affected plates (`-m stickman.catalog <cat>`) and indexes (`-m stickman.catalog --index`).
3. Regenerate README cards (`tools\readme_art.py --cards`) and sync totals in [README.md](README.md) and [SKILL.md](SKILL.md).
4. Run `check_catalog` (plus `check_faces` / `check_vignettes` as applicable) and visually inspect the new plates with `view`.

---

## 7. Film Project Commands Quick Reference

From a film project folder created by [new_project.py](new_project.py):

```powershell
& $PY make.py check                     # Validate IDs, time refs, length vs TARGET + staging summary
& $PY make.py staging                   # Placement audit only -> build\staging_report.txt
& $PY tools\staging_review.py --project .   # Annotated frames: actor/thing/hazard boxes per shot
& $PY make.py tts                       # PyThaiTTS -> Edge fallback -> timeline.json + mix.wav + subs.ass
& $PY make.py stills                    # 3 stills/shot + build\stills\sheet_*.jpg (inspect EVERY sheet with view)
& $PY make.py frame 12.5 58.0           # Full-res PNG frames at exact seconds
& $PY make.py preview 720 S05 S08       # Quick 30fps preview with audio + subs
& $PY make.py mix                       # Rebuild mix.wav + subs.ass only (SFX/music/amb edits)
& $PY make.py preview                   # Whole film: inspect decoded frames and play through
& $PY make.py render                    # 1080p60 single-pass GPU/CPU render + automatic QA (run async!)
& $PY make.py qa                        # Re-run QA on the final MP4
```

- Set `$env:STICKMAN_ENCODER = "cpu"` (or `nvenc`, `qsv`, `amf`) if a GPU driver causes issues; GPU failures also auto-fallback to `libx264`.
- Parts cache in `build\parts_100` (final) and `build\parts_720p30` (preview) so interrupted renders resume cleanly.
- **Staging gate:** `make.py check`/`staging` must have no ERROR and every WARN must be fixed or explicitly documented (`allow_overlap=True` with a comment). `make.py render` refuses to start while a staging ERROR remains. Open `build\staging\*_sheet.jpg` for the shots you changed; actors are green/cyan, things magenta, baked hazards orange.
- Before final render, manually review the full decoded preview, fix defects and review the regenerated preview as described in [07](references/07-qa-troubleshooting.md#review-the-decoded-preview-before-final-render). A shot-range preview only retests a fix.
- Never deliver a film until `make.py render` finishes with **`QA: ALL PASS`** and 3–4 extracted frames from the final MP4 have been visually verified with `view`.

---

## 8. Detailed References

- [references/01-quickstart.md](references/01-quickstart.md) — setup, commands, timings, single-pass GPU encoder
- [references/02-story-writing.md](references/02-story-writing.md) — Thai storytelling structure, pacing, line budgets
- [references/03-story-py-format.md](references/03-story-py-format.md) — `story.py` schema (VOICES, LINES, SHOTS, MUSIC, camera)
- [references/04-assets.md](references/04-assets.md) — asset selection, depth checklist, camera grammar, staging recipes
- [references/05-new-assets.md](references/05-new-assets.md) — drawing new project-local assets with `Pen` API
- [references/06-sound-and-voice.md](references/06-sound-and-voice.md) — PyThaiTTS, Edge fallback, ElevenLabs (`eleven_v3`), anti-hiss mix
- [references/07-qa-troubleshooting.md](references/07-qa-troubleshooting.md) — stills checklist, QA gates, common error fixes
