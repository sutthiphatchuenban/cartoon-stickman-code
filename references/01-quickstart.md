# 01: Quickstart (commands, folders and timings)

All commands are PowerShell. Replace `<SKILL>` with the directory containing `SKILL.md`.

```powershell
$SK = "$HOME\.agents\skills\cartoon-stickman-code"
$PY = "$SK\.venv\Scripts\python.exe"
```

> PowerShell variable names are NOT case-sensitive. `$S` and `$s` are the SAME variable.
> Use distinct names such as `$SK`, `$PY`, `$txt`.

## 0. One-time setup (only if `$PY` does not exist)

```powershell
& "$SK\setup.ps1"
```
It creates `<SKILL>\.venv` with: pycairo, numpy, pillow, scipy, PyThaiTTS and edge-tts. FFmpeg must already be on PATH
(check with `ffmpeg -version`; it must list `--enable-libass` and `--enable-librubberband`).

## 1. New project

```powershell
& $PY "$SK\new_project.py" "E:\films\krasue2" --title krasue2 --seconds 180
cd E:\films\krasue2
```
`--title` must be ASCII (it becomes the file name). A visible Thai title is optional. Follow [scene direction](09-scene-direction.md).

The project folder:
```
E:\films\krasue2\
  story.py        <- the ONLY file you write (starts as a 40 s demo; replace it completely)
  make.py         <- runner, do not edit
  build\          <- everything generated
     voice\        L01.mp3 / L01.wav ... + meta.json (cache, keyed by text+voice)
     timeline.json shot and line times after TTS
     mix.wav       final soundtrack
     subs.ass      subtitles
     stills\       sheet_*.jpg contact sheets + single stills
     parts_100\    cached final render chunks (safe to delete)
     parts_720p30\ cached preview chunks (safe to delete)
  <title>_<seconds>s_1080p60.mp4   <- FINAL VIDEO
```

## 2. Commands (`& $PY make.py <command>`)

| command | what it does | time (3-min film, 6 CPU cores) |
|---|---|---|
| `check` | validates ids, time refs, speakers, estimates length vs TARGET, plus a staging summary | 2-5 s |
| `staging` | placement audit only (overlaps, scale, mounts, baked hazards, clutter) and `build\staging_report.txt` | 2-5 s |
| `tts` | PyThaiTTS first, online Edge fallback; cached voices, timeline.json, mix.wav, subs.ass | depends on CPU; first MakHam use downloads weights |
| `stills` | 3 stills per shot + `build\stills\sheet_*.jpg` | 20-60 s |
| `frame 12.5 30` | full-size PNG frames at those absolute seconds | 2 s each |
| `preview [720\|540\|1080] [S05 [S08]]` | quick 30 fps check of timing, voice, subtitles and motion with sound+subs. Default 720p, whole film (`preview_720p.mp4`); give one or two shot ids to render only those shots (`preview_720p_S05-S08.mp4`) | 36 s of film in ~40 s; whole film ~3-4 min |
| `render` | final 1920x1080 60 fps MP4 (single-pass GPU/CPU + lossless stream-copy mux), then `qa` | ~3 min (render ~177 s + mux ~13 s on 6 cores + GPU) |
| `mix` | rebuild mix.wav + subs.ass only (after changing sfx/music/amb) | 20 s |
| `qa` | checks the final MP4 again | 20 s |
| `all` | tts + stills + render + qa | — |

Rules:
- If you change **text or voices** in LINES, run `tts` again (only changed lines are re-generated).
- Before `stills`, run `staging` and open the annotated frames from
  `& $PY tools\staging_review.py --project .`; every ERROR/WARN must be fixed or deliberately marked
  `allow_overlap=True`. This catches vehicles/carts crossing bodies before you spend time on beauty frames.
- If you change only **SHOTS** visuals, `stills`/`render` are enough (render detects the change and redoes parts).
- If you edit any library file in `<SKILL>\stickman\` (e.g. you added an asset), `render` also redoes all parts.
- If you change **sfx / amb / MUSIC**, run `mix` (render also re-mixes automatically).
- Long commands (`render`, sometimes `tts`): run them with `mode="async"` and wait for the notification.
- Before `render`, run `make.py preview` without shot IDs. Play the full MP4 and inspect every decoded sheet and each shot’s native frames in `build/preview_review/`. Record issues by shot and time, fix them, then regenerate and review the full preview. A shot range is useful for retesting, not final approval. See [the manual review checklist](07-qa-troubleshooting.md#review-the-decoded-preview-before-final-render). Preview chunks are cached separately in `build\parts_<height>p30`.
- **Single-Pass GPU Encoder:** `render` and `preview` test-encode with NVIDIA NVENC, Intel QSV and AMD AMF,
  auto-probe how many concurrent hardware encode sessions the GPU supports, and encode each part directly in a
  **single pass** (burning `subs.ass`, padding 1920×800→1080, and applying color grades in FFmpeg) before a
  ~10–15 s `-c:v copy` concat + `loudnorm` audio mux. No second-pass video re-encode, no generation loss.
  Force one with `$env:STICKMAN_ENCODER = "cpu"` (or `amf`, `nvenc`, `qsv`) or `ENCODER = "cpu"` in `story.py`.
  A failed GPU encode automatically retries on CPU (`libx264`). Measured on a 3-min 1080p60 film (10,800 frames):
  dropped from **1,423 s (~24 min)** down to **190 s (3 min 10 s: 177 s single-pass render + 13 s mux)** at 161 MB
  with identical sharpness and QA ALL PASS.
- Run the engine through `make.py` (or a real `.py` file with `if __name__ == "__main__":`). On Windows the render
  workers re-import the main script, so code piped to Python on stdin loops on `OSError ... <stdin>`.

## 3. When something fails

Read the last 30 lines of output. Then `references/07-qa-troubleshooting.md`. Common:
- `unknown ... 'xyz'` means a wrong id. Search `catalog/index.md`.
- edge-tts `ConnectionClosedBeforeAudio` is handled automatically (retry, phrase chunks, then a fallback voice).
  If everything fails, the internet is down. Wait and run `tts` again (finished lines are cached).
- `bad time reference` means the line id is not in LINES, or it is misspelled.
