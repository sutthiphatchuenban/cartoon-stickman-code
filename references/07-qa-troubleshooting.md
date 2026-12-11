# 07: QA and troubleshooting

## 0. Staging audit first (after `make.py check` / before stills)

```powershell
& $PY make.py staging
& $PY tools\staging_review.py --project .
& $PY tools\staging_review.py --layout soi_alley --mood night   # location blocking sheet
& $PY tools\check_staging.py --layout <name> --mood day,night --angles all
```
Read `build\staging_report.txt` and open every `build\staging\*_sheet.jpg`: green = actor body,
cyan = head, magenta = thing (`z=` in the label), orange = baked vehicle. Fix **every ERROR and every
WARN** before looking at beauty stills:

- `actor-collision` — two actors share a body space; move one to another spot.
- `thing-covers-face` / `thing-covers-body` — a prop is in front of the face/torso; move it sideways or
  set a smaller `z=` (behind) unless it is a deliberate foreground gag (`allow_overlap=True`).
- `wide-prop-behind` — a vehicle/cart is wide and behind the actor; its wheels read through the body.
  Move it ≥40 px clear or place it fully in front with occlusion intent.
- `thing-scale` — explicit `h=` is far from the nominal real-world ratio; delete `h=` for auto-size.
- `mount-anchor` — a wall/ceiling piece is anchored on the floor line; anchor it at the wall/ceiling.
- `baked-prop` — the set paints a vehicle where an actor stands; fix the layout/spot, not the actor.
- `clutter` — four or more loose ground props in one small patch; spread or cut one.
- `actor-crossing` / `thing-overlap` — walk paths or props collide; stagger timing/depth or set `z=`.

A clean text report is not enough: the annotated frame must read cleanly at early/middle/late times.
`make.py stills` prints the same audit and `make.py render` refuses to start while any staging ERROR
remains (WARNs are still your responsibility to fix or document).

## 1. Look at the stills (after `make.py stills`), with the `view` tool, every sheet

Each sheet shows 3 frames per shot, the shot id, the time and the subtitle at that moment.
Check every row:

| problem you see | fix in story.py |
|---|---|
| Face cut off / too low or high in a close-up | use `cam={"face": i, "zoom": 2.4}` instead of fixed numbers |
| Character hidden behind a building/sala/net | bigger `y` for the actor, or `z=0` on the thing, or `front=True` on the actor |
| Character floating / sinking | feet `y` must be between `floor_y` and `floor_y+120` (see `locations.get(id).floor_y`) |
| Character "sits" but stands in front of the bench / its bottom floats | add `legs="sit"` and move `y` so the bottom touches the seat (03 §4a "Sitting on furniture") |
| Object floats above a table/bench | put its `y` (bottom) on the furniture top: `bench y - 0.44*bench h` |
| Lying character overlaps someone | for lying acts `x` is the body CENTRE; the body is about `h` wide |
| Character too small/large | `scale=1.2` or explicit `h=` |
| Nothing interesting in frame (empty background) | add `things` (props/scenery) near the action, or push the camera in |
| Shot does not show what the narration says | change the shot (see recipes in 04-assets.md) |
| Thing invisible in a `peek_floor_gap` shot | keep it between screen y 250-560 (world y ≈ 420-560 at zoom 1) |
| Too dark | use the `night` mood instead of `horror`, or add a light (`oil_lamp`, `candle_glow_screen`) |
| Same composition 3 shots in a row | change zoom/angle: wide → medium → close, add a `frame_*` fx, or use an `@N` dressing variant |
| Every shot looks like the same flat stage | cut to a one-point set (`soi_alley`, `train_platform`, `canal_houses`, `temple_hall_inside`) or an insert place (`bus_interior`, `rooftop`) |
| A crowd of identical people | build extras with `random_cast(seed, n)` (04 §2, Thai life pack) |
| Text overlaps / unreadable | subtitles are in the bottom bar automatically; long lines need spaces |

Single frame check: `& $PY make.py frame 58.0` → `build/frame_0058.00.png`.

### Review the decoded preview before final render

Run `& $PY make.py preview` from the film folder after staging edits. For a fast retest use `& $PY make.py preview 540 S05 S08` (inclusive); review the whole film before delivery. The command decodes the muxed MP4 with FFmpeg and prints a fresh directory under `build/preview_review/`. To review an existing engine preview without re-rendering, use the matching timeline and the **same span** (omit `--span` for a whole film):

```powershell
& $PY "$SK/tools/preview_review.py" preview_540p_S05-S08.mp4 build/timeline.json --span S05 S08
```

Open every `sheet_*.jpg` for shot order, then the labelled `frame_*.png` at native preview resolution for each shot. Each row samples early, middle and late frames where available; film and clip times differ for spans. Check the **encoded** subtitles, bars, crop and transitions, not just the renderer stills. Play the clip through cuts, walks and camera moves: samples cannot prove continuity.

- Trace the floor, road or waterline into depth. Do feet land on a walkable surface? Do seats support hips and do props rest on the intended plane?
- Compare bodies to doors, vehicles, steps and furniture at the same depth. Look for implausible scale jumps across angles, pasted-on figures, mismatched horizons or a reverse view that breaks screen geography.
- Follow foreground edges as subjects move. Rails, walls and doorframes should hide the correct body parts, not cut through faces or reveal a person through a solid wall. Check for exposed paint boundaries during pans.
- Record shot ID, film time, what reads wrong and the fix (or why an unusual composition is intentional). Rebuild the affected preview and inspect the new evidence. No image statistic or technical QA pass approves staging.

### Map proofs (skill root, no film or TTS needed)

```powershell
& $PY -m tools.map_review --offset 0 --limit 8
& $PY -m tools.map_review --offset 8 --limit 8
& $PY -m tools.map_review                     # all registered layouts in sorted order
```

Each `build/map_review/<layout>_<mood>.jpg` groups the four kit angles through the film camera, with the same teen as a scale reference (driver spot where available, otherwise floor-relative auto height). Use `--mood night` or `--out <folder>` as needed. Reruns replace only the selected proofs. Inspect each panel for believable landmarks, perspective, occlusion and actor scale; the fixed test position is a probe, not a recommended blocking mark for every set. These are not catalog thumbnails or an automatic verdict.

## 2. The QA report (end of `make.py render`)

```
PASS has video+audio
PASS resolution 1920x1080
PASS fps 60
PASS frame count
PASS duration matches TARGET (±1s)
PASS loudness -16..-12 LUFS
PASS no hiss in pauses (energy >5kHz < 8%)
PASS subtitle chunks <= 40 chars
QA: ALL PASS
```
Every line must PASS before you deliver. If duration fails, TARGET was not reachable (see the tts warnings).

## 3. After render: verify the real MP4

```powershell
foreach($t in 5,60,95,170){ ffmpeg -hide_banner -loglevel error -y -ss $t -i <final>.mp4 -frames:v 1 build\final_$t.png }
```
`view` them: subtitles in the bottom black bar, picture correct, no black frames.

## 4. Errors

| message | cause → fix |
|---|---|
| `ERROR shot S03: unknown loc 'villege_night'` | typo. Copy the id from catalog/index.md |
| `unknown act/pose 'scary'` | use an id from the acting table (e.g. `scared`) |
| `bad time reference 'K5'` | line ids must match exactly (`K05`) |
| `shot S07 has no lines and no dur=` | silent shots need `dur=6` |
| `speaker X not in VOICES` | add the speaker to VOICES |
| `TTS failed for L12` | internet/edge-tts down: wait, run `tts` again (cache keeps finished lines) |
| `No build/timeline.json yet` | run `tts` first |
| render very slow | close other apps; `render` resumes from cached parts if restarted |
| `duplicate asset id` | your new asset id collides with a catalog id. Rename it |
| PowerShell `Get-Content -Raw` weird errors | you reused `$S`/`$s` (same variable!). Use different names |

## 5. Before you tell the user it is done

- [ ] `make.py check` has no ERROR (including the staging summary)
- [ ] `make.py staging` clean or every WARN documented; annotated shot sheets opened
- [ ] All stills sheets viewed and fixed
- [ ] Decoded whole-preview sheets and native frames reviewed by shot; questionable movement checked in playback and fixes re-reviewed
- [ ] `make.py render` finished with **QA: ALL PASS**
- [ ] 3-4 frames of the final MP4 viewed
- [ ] Report: path of the MP4, length, short summary of the story, voices used (mention any fallback voice), anything not done
