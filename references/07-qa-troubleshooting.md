# 07: QA and troubleshooting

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

- [ ] `make.py check` has no ERROR
- [ ] All stills sheets viewed and fixed
- [ ] `make.py render` finished with **QA: ALL PASS**
- [ ] 3-4 frames of the final MP4 viewed
- [ ] Report: path of the MP4, length, short summary of the story, voices used (mention any fallback voice), anything not done
