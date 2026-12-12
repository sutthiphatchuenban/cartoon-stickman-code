# 06: Sound and voice

## 1. Voices (free route: PyThaiTTS first, Edge TTS on synthesis failure)

- Default narrator / nisio: local MakHam `newvoice_male`. Select `local_voice="newvoice_female"` or `"paradee"` for other roles. MakHam downloads weights once; Paradee ships with PyThaiTTS. No key required.
- The engine prints the local failure before sending that line to Edge online. The actual voice is logged in `build/voice/meta.json`. Use `provider="edge"` only for an explicit Edge request. A custom API or recording is a separate choice.
- **ElevenLabs (user's own account):** `dict(provider="elevenlabs", voice_id="<Voice ID>", style="narrator")`; optional `model` (default `eleven_v3`), `language` (ISO code, sent only if set) and `settings` (ElevenLabs voice settings). Never ask for or store the key in chat, `story.py` or Git: the user sets `$env:ELEVENLABS_API_KEY` in the shell that runs `make.py tts`. Use a native Thai voice. On a free plan the API refuses Voice Library voices and voice design (402/403); a paid plan can use Library voice IDs directly. In testing, Thai Library voices (e.g. Pikiir `wwlSjZ6z5ZVMXPlwGV6Q`, Nareerat `kaCz8AzxvIHdlX86sst4`, Hammy `MYZYcGOqrkYQcwDunXl7`) were transcribed word-for-word with `eleven_v3`, while `eleven_multilingual_v2` mispronounced the same lines. Before a full run, synthesise one line per voice and check it with ElevenLabs speech-to-text. When testing from PowerShell, put Thai text in a UTF-8 `.py` file: piping a script without `$OutputEncoding` sends `?` characters. The engine stops if a clip length is implausible for its text (6–30 Thai letters per second) rather than building it into the film.
- The `voice` setting selects the Edge voice when needed; the usual male fallback is **`th-TH-NiwatNeural`**. The following Edge-specific retries apply only on the online route.
- `th-TH-PremwadeeNeural` (female) is **often rejected** by the service for long sentences. The engine handles it:
  1) retry 5× → 2) split the line at spaces and join the phrases → 3) fall back to Niwat + `fallback_style`
  (`woman`, `old_woman`, `child`: pitch-shifted with rubberband). Always set `fallback_style` for non-narrator voices.
- Different characters = different `style` and `rate/pitch` even with the same base voice:

| role | voice settings |
|---|---|
| narrator (adult man telling the story) | `rate="-12%", pitch="-4Hz", style="narrator"` |
| young man / teen dialogue | `rate="-6%", style="normal"` |
| whisper / slip of the tongue | `rate="-30%", pitch="-6Hz", style="whisper"` |
| old woman | Premwadee `rate="-15%"` + `fallback_style="old_woman"` (or Niwat `style="old_woman"`) |
| woman | Premwadee + `fallback_style="woman"` (or Niwat `style="woman"`) |
| child | Niwat `rate="-5%", style="child"` |
| ghost / voice from below | `rate="-28%", pitch="-14Hz", style="ghost"` |
| memory voice (father in a flashback) | `style="memory"` |
| phone / radio | `style="phone"` |
| monster | `style="monster"` |

- Cache: `build/voice/meta.json`. Lines are only re-generated when their text or voice settings change.
- If the narration is too fast/slow overall, change the narrator `rate` (e.g. `-8%` faster, `-16%` slower), then run `tts` again.

## 2. Timeline fitting

`tts` measures every line, then scales all pauses/leads/tails (factor 0.5..3.0) so the film is exactly `TARGET`.
- `WARNING ... TOO SHORT` → extend meaningful action or reactions in the scene. Never add a title card as filler.
- `WARNING ... TOO LONG` → cut lines. Never speed the voice above `-6%`.
- A pause factor (printed `pause scale`) between 0.8 and 1.6 feels natural.

## 3. Ambience (bed under each shot)

`amb="auto"` uses the location's default (`amb_crickets_night`, `amb_room_day`, `amb_river_day`...).
Use `amb="none"` for actual silence. `amb_night_dead_silence` contains a low horror tone.
`amb_gain` default 0.3. Ambience crossfades between shots automatically.

## 4. Sound effects

Put them on the exact story moment: `sfx=[("door_creak", "K10+0.5", 0.8)]`.
Follow [scene direction](09-scene-direction.md). The following scare cues are optional horror examples only.
- Scare line = `sting_boom` (or `braam`) + `flash_white` + `shake`, all at the same time ref.
- Reveal = `sting_reveal` after the line ends (`"K23.end"`).
- Tension = `heartbeat` with `bpm` rising (`{"bpm": 72, "bpm_end": 110, "dur": 10}`), `breath_fast`, `drone_rise`.
- Footsteps under walking actors (`footsteps_wood_walk`, `footsteps_dirt`) with `{"dur": seconds}`.
- Keep the existing room tone under titles. A title does not require an impact.

### Overall loudness balance

Voice is the reference. The mixer lowers the SFX/ambience/music buses, ducks them more under speech,
and caps sudden loud moments: SFX stay about 4 dB below average speech, beds about 14 dB below.
If the whole film still sounds too loud, reduce all effects at once with
`MIX = dict(sfx=.45, ambience=.65, music=.65)` instead of editing every cue.

## 5. Music

`MUSIC = [(id, from, to, gain)]`. Typical horror film:
- cold open: `drone_low` (0.4-0.5)
- title: `title_hit` (as sfx)
- flashback: `music_memory_pluck` or `music_thai_khim` / `music_khaen_drone` (Isan) (0.35-0.45)
- back to horror: `drone_rise` → ending `sting_boom` + `music_ending` (optional)
Comedy: `music_happy`, `comic_*`. Drama: `music_sad`. Mystery: `music_mystery`. Chase: `music_chase`.

## 6. Anti-hiss rule (the user complained once; never again)

- No continuous white/pink noise beds. All sounds in `sounds.py` are tonal or low-passed noise bursts.
- The mixer low-passes beds at 9 kHz, and QA checks the energy above 5 kHz in the pauses (must be < 8%).
- If you write a new sound, build it from sines/tones or from noise filtered with `lp(x, <=1500)`, in short bursts.
- Final loudness is normalised to -14 LUFS (YouTube/Facebook) by the render step.
