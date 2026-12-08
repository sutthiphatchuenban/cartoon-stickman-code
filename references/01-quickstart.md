# 01: Quickstart (commands, folders and timings)

All commands are PowerShell. Replace `<SKILL>` with `C:\Users\gta12\.agents\skills\cartoon-stickman-code`.

```powershell
$SK = "C:\Users\gta12\.agents\skills\cartoon-stickman-code"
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
`--title` must be ASCII (it becomes the file name). The Thai title goes in the title card (`title=dict(text=...)`).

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
     parts_100\    cached render chunks (safe to delete)
  <title>_<seconds>s_1080p60.mp4   <- FINAL VIDEO
```

## 2. Commands (`& $PY make.py <command>`)

| command | what it does | time (3-min film, 6 CPU cores) |
|---|---|---|
| `check` | validates ids, time refs, speakers, estimates length vs TARGET | 2 s |
| `tts` | PyThaiTTS first, online Edge fallback; cached voices, timeline.json, mix.wav, subs.ass | depends on CPU; first MakHam use downloads weights |
| `stills` | 3 stills per shot + `build\stills\sheet_*.jpg` | 20-60 s |
| `frame 12.5 30` | full-size PNG frames at those absolute seconds | 2 s each |
| `preview` | 960x540 30 fps MP4 with sound+subs (`preview_540p.mp4`) | ~2 min |
| `render` | final 1920x1080 60 fps MP4, then `qa` | ~12-15 min |
| `mix` | rebuild mix.wav + subs.ass only (after changing sfx/music/amb) | 20 s |
| `qa` | checks the final MP4 again | 20 s |
| `all` | tts + stills + render + qa | — |

Rules:
- If you change **text or voices** in LINES, run `tts` again (only changed lines are re-generated).
- If you change only **SHOTS** visuals, `stills`/`render` are enough (render detects the change and redoes parts).
- If you edit any library file in `<SKILL>\stickman\` (e.g. you added an asset), `render` also redoes all parts.
- If you change **sfx / amb / MUSIC**, run `mix` (render also re-mixes automatically).
- Long commands (`render`, sometimes `tts`): run them with `mode="async"` and wait for the notification.

## 3. When something fails

Read the last 30 lines of output. Then `references/07-qa-troubleshooting.md`. Common:
- `unknown ... 'xyz'` means a wrong id. Search `catalog/index.md`.
- edge-tts `ConnectionClosedBeforeAudio` is handled automatically (retry, phrase chunks, then a fallback voice).
  If everything fails, the internet is down. Wait and run `tts` again (finished lines are cached).
- `bad time reference` means the line id is not in LINES, or it is misspelled.
