# 02 Story writing by genre

Start with [scene direction](09-scene-direction.md). Sections A and B describe a horror example only. Even horror needs no fixed title break. Other genres use their own structure.

This style was analysed from the user's reference clip, a 42-minute Thai narrated horror cartoon.
Use individual techniques only where appropriate. The measurements below come from that analysis.

## A. What the reference does (and what we copy)

| Technique | What it looks like | Why it works |
|---|---|---|
| **Direct question to the viewer** as the first line | "คุณเคยได้ยิน... ไหมครับ" | Pulls the viewer in during the first 5 s |
| **First-person survivor narrator** | "ผมเคย... และผมยังจำได้ทุกคำ" | The viewer knows he survived but not how. That creates trust and suspense |
| **Cold open = the scariest moment first** (flash-forward) | The film opens near the climax, then cuts away | Strong hook. The rest of the film explains how it happened |
| **Sensory silence** | insects stop, frogs stop, wind stops, only the heartbeat | Builds dread cheaply. Pair it with near-silent audio |
| **A rule / warning** set up before it is tested | a notebook of rules, an elder's warning | Gives the viewer a rule to fear breaking |
| **The temptation** | a familiar voice / loved one calls | Emotional conflict |
| **Three-beat reveal** | "แต่สิ่งที่... ไม่ใช่ X" / "มันคือ Y" / "เพราะนั่น ไม่ใช่... แต่เป็น..." | The pauses between beats create the shiver |
| **Title card right after the reveal** (at ~3-5% of runtime in long films; ~50% of a 3-min cold open) | dark screen, glowing title, sting sound | Ends the hook and starts the story |
| **"เรื่องทั้งหมด เริ่มต้นที่..." flashback** in warm/sepia | village life, family, the backstory | Gives the emotional stakes |
| **Return to the night → twist → cliff-hanger ending** | the last line reveals something worse | Makes viewers want part 2 |

Measured pacing in the reference: average shot ~7.8 s (median 5 s); action/climax minutes have 14-17 cuts
per minute; calm minutes have 2-5 cuts per minute; there is NO silence in the soundtrack (an ambience bed is
always present, but quiet). Narration is continuous with short breaths.

## B. Structure templates (fill these in, sized by length)

Narration speed with our voice ≈ **16.5 Thai characters per second** (rate -12%). With pauses, a film carries
about **700-750 Thai characters of narration per minute** (≈ 13-15 lines). `make.py check` estimates the length.

### 1 minute (≈ 12 lines, 5-6 shots)
1. Hook question + "it happened to me" (2 lines)
2. The night / place / silence (3 lines)
3. The thing appears (3 lines)
4. Reveal in three beats (3 lines)
5. One-line twist ending (1 line)

### 3 minutes (≈ 40 lines, 12-15 shots), the default
| Part | % of time | Shots | Content |
|---|---|---|---|
| Cold open: hook | 0-10% | 1 | Question to viewer, "ผมเคย...", promise of what is not human |
| Build-up | 10-30% | 2-3 | The night, the silence, the sound, the narrator hides/peeks |
| Reaction | 30-35% | 1 | Close-up on the narrator's face (sweat, tears, held breath) |
| Appearance | 35-45% | 1-2 | The creature in full, slow, glowing |
| Reveal | 45-50% | 1 | Three-beat reveal (who it really is) |
| Title card | ~50% | 1 (silent, `dur=6..8`) | Title + sting |
| Flashback | 55-90% | 4-5 | Place, family, daily life, small odd clues (each shot = 1 clue) |
| Warning | 85-90% | 1 | An elder or rule warns about exactly what happens next |
| Return + twist | 90-100% | 1 | Back to the night, worse discovery, cliff-hanger line, fade out |

### 5 minutes (≈ 65 lines, 20-25 shots)
3-minute structure, plus: a second rule/clue scene, a false-safety moment (it seems to be over), and the
narrator's choice (does he obey the rule?) before the twist.

### 10 minutes (≈ 130 lines, 40-50 shots)
Split it into chapters with `chapter_card` fx: 1) hook + title, 2) life before, 3) first strange events (3 clues),
4) the warning, 5) the night (long build-up), 6) confrontation, 7) aftermath + twist.

### Other genres (independent structures and optional examples)
- **โรแมนติก**: let a small action change the relationship. Hold a look or a reply. Keep a confession in its actual setting, without cutting to a graphic.
- **ลึกลับ/สืบสวน**: hook = a question about a mystery object. Clues = objects (`old_photo`, `letter`, `key_old`). Twist = who did it.
- **ดราม่า**: hook = "ถ้าย้อนเวลาได้...". Flashback-heavy. Ending = bittersweet line + `music_sad`.
- **ตลก**: hook = an absurd premise. Fast shots (6-8 s), comic fx (`exclamation`, `sweat_marks`, `impact_burst`), `comic_*` sounds. The twist is a punchline.
- **นิทานสอนใจ**: narrator is not first person ("กาลครั้งหนึ่ง..."). Rule = a moral that is broken. End with a moral line.

## C. Writing the Thai lines (for TTS + subtitles)

1. **One line = one breath.** 15-45 characters is ideal; 60 maximum. Long sentences go into 2 lines.
2. **Put a space between phrases** ("ผมกลั้นหายใจ มือเย็นเฉียบ"). Subtitles wrap ONLY at spaces. `check` warns if a line has no space.
3. **Numbers as Thai words** ("สามปี", "สี่เมตร"), not digits. No English words. No emoji, no quotes inside text.
4. **Short, concrete, sensory.** Sound, smell, cold, darkness. Avoid abstract adjectives.
5. **Use "ครับ" rarely** (hook lines only). The narrator says "ผม", the viewer is "คุณ".
6. **Dialogue lines** get their own speaker id (another voice). Keep them short (≤ 40 characters).
7. **Pause after a line** (5th field) = dramatic weight: 0.3 normal, 0.6-0.9 after a key line, 1.2-2.0 before a reveal/title or at the end.
8. **Line ids:** a letter plus a number, unique (`L01`, `K23`, `Y01`). Shots: `S01`, `S02`, `S02b` ...
9. **Every shot must show what is being said.** If the narration says "ผมคลานไปแนบตากับร่องกระดาน", the shot is a
   floor-gap POV (`peek_floor_gap` fx). Use `references/04-assets.md` §recipes.

## D. Planning checklist (do this BEFORE writing story.py)

- [ ] Logline (1 sentence): who, wants what, what changes, and why it matters.
- [ ] What does the character want, and how does the relationship or situation change?
- [ ] Choose a closing action or line that fits the story. Twists and cliff-hangers are optional.
- [ ] Shot list: for each shot: location id + mood, who is in it, what visibly changes, camera move, key sound.
- [ ] For a location you must draw, inspect a real photograph or plan first. Note the source, where the actor can walk and which landmark stays fixed across cuts ([location design](08-location-design.md)).
- [ ] Time the actual lines and actions. Leave space for reactions.
- [ ] Every location/character/creature exists in the catalog, or you plan to create it (`05-new-assets.md`).
