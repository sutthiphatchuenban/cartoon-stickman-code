<div align="center">

<img src="docs/readme/hero.jpg" alt="Cartoon Stickman Code: a Thai village at dusk, drawn entirely with code" width="100%">

### Thai narrated cartoons, drawn entirely with code.
### การ์ตูนเล่าเรื่องภาษาไทย ที่วาดด้วยโค้ดทุกเฟรม

<p>
<img alt="Output 1920×1080 at 60 fps" src="https://img.shields.io/badge/output-1920%C3%971080%20%C2%B7%2060%20fps-e9c07c?style=flat-square&labelColor=11181c">
<img alt="15,658 assets" src="https://img.shields.io/badge/library-15%2C658%20assets-e9c07c?style=flat-square&labelColor=11181c">
<img alt="Voice: PyThaiTTS, no API key" src="https://img.shields.io/badge/voice-PyThaiTTS%20%C2%B7%20no%20API%20key-e9c07c?style=flat-square&labelColor=11181c">
<img alt="Platform: Windows" src="https://img.shields.io/badge/platform-Windows-e9c07c?style=flat-square&labelColor=11181c">
</p>

**[English](#english) · [ภาษาไทย](#ภาษาไทย) · [Gallery · แกลเลอรี](catalog/gallery/README.md) · [Credits · เครดิต](#credits)**

<sub>Created by <a href="https://www.youtube.com/@ttSutthiphat">Title Sutthiphat (NISIO)</a></sub>

</div>

<br>

## 🎬 See it move · ดูตัวอย่าง

<img src="docs/readme/demo.webp" alt="The krasue turns and reveals her face in green fog" width="100%">

<sub>From the 3-minute example film “กระสือ”. The ghost, fog, light and camera move are all drawn in Python, with no stock footage or generated images.<br>
จากเรื่องตัวอย่าง “กระสือ” ความยาว 3 นาที ผี หมอก แสง และการเคลื่อนกล้องวาดด้วย Python ทั้งหมด ไม่ใช้ฟุตเทจหรือภาพจาก AI</sub>

<img src="docs/readme/frames.jpg" alt="Six frames from the finished film, with Thai subtitles in the lower cinema bar" width="100%">

## 🧰 The library · คลังสำเร็จรูป 15,658 ชิ้น

Browse 633 illustrated plates by category. The `mapped` pack adds 323 layouts (3,230 mood IDs), each showing the same ground plan from `eye`, `reverse`, `side_track` and `high`. Every layout must have four painted views; other packs use kits suited to their settings. · กดการ์ดเพื่อดูภาพทุกแผ่นพร้อมรหัส

คลังนี้ไม่จำกัดเนื้อเรื่อง ถ้าตรวจทั้งรหัสและภาพแล้วไม่พบตัวละคร ฉาก หรือของที่ทำหน้าที่ตามบท
สกิลจะ[สร้างขึ้นใหม่ในโปรเจกต์หนัง](references/05-new-assets.md) โดยใช้ภาพชุดเก่าเทียบสไตล์ก่อนเรนเดอร์

[ชุดแต่งกายปัจจุบันของตัวละคร 6 ID ในท่าและแสงเดียวกัน (ภาพจากคลังล่าสุด)](catalog/wardrobe_comparison.jpg)

[![ตัวอย่างชุด Story Atlas ทั้งตัวละครใหม่ ท่าทาง สัตว์ ของใช้ ชิ้นฉาก สถานที่ และเอฟเฟกต์](catalog/atlas_sampler.jpg)](catalog/gallery/atlas.md)

[เปิดเฉพาะชุดใหม่: ตัวอย่าง ID ภาพ 60 สถานที่ และเสียงสั้น](catalog/gallery/atlas.md) · [ชุดชีวิตไทยร่วมสมัย: 17 สถานที่ 43 ของใช้ 38 อาชีพ และมุมกล้องผ่านกรอบ](catalog/gallery/thai_life.md)

[![หกฉากตัวอย่าง: ถ้ำสังข์ โรงหลอม สะพานยอดไม้ ช่องเขาระฆัง ท่าเรือทราย และโถงปริซึม](catalog/workshop_preview.jpg)](catalog/gallery/README.md)

[ฟังเสียงแต่ละฉากจากซ้ายไปขวา](catalog/workshop_calls.mp3) · [ดูตัวอย่างการจับคู่ ID](references/04-assets.md#story-starters)

<table>
<tr>
<td width="50%"><a href="catalog/gallery/characters.md"><img src="docs/readme/card_characters.jpg" alt="Characters: 1592"></a></td>
<td width="50%"><a href="catalog/gallery/acting.md"><img src="docs/readme/card_acting.jpg" alt="Acting and expressions: 1500"></a></td>
</tr>
<tr>
<td><a href="catalog/gallery/creatures.md"><img src="docs/readme/card_creatures.jpg" alt="Creatures and animals: 1500"></a></td>
<td><a href="catalog/gallery/props.md"><img src="docs/readme/card_props.jpg" alt="Story props: 1543"></a></td>
</tr>
<tr>
<td><a href="catalog/gallery/scenery.md"><img src="docs/readme/card_scenery.jpg" alt="Scenery and set pieces: 1500"></a></td>
<td><a href="catalog/gallery/locations.md"><img src="docs/readme/card_locations.jpg" alt="Locations: 5000"></a></td>
</tr>
<tr>
<td><a href="catalog/gallery/effects.md"><img src="docs/readme/card_effects.jpg" alt="Visual effects: 1523"></a></td>
<td><a href="catalog/gallery/sounds.md"><img src="docs/readme/card_sounds.jpg" alt="Sounds and music: 1500"></a></td>
</tr>
</table>

<a id="english"></a>

## English

Turn a premise into a finished, narrated short: a **1080p60 MP4** with cinema bars, Thai subtitles, voice, music and sound. Characters, sets, acting and effects are **drawn by code** (pycairo), and the **nisio** mascot can host or star.

| Feature | What you get |
|---|---|
| 🎭 **Readable acting** | 1,500 gesture and facial-expression presets, with eye-lines and contact with props |
| 🏡 **Layered worlds** | 500 layouts × 10 lighting moods, with parallax depth, fog, dust and film grain; one-point Thai streets, canals and platforms with `@N` dressing variants and 12 universal camera angles |
| 🎥 **Film-style editing** | 24 cinematic camera presets, handheld drift, rack-focus DoF, transitions, title cards, unboxed location captions, and doorway / over-the-shoulder / binocular framings |
| 🗣️ **Thai voice, no key** | PyThaiTTS on your machine first; Edge TTS only as a fallback |
| 🔊 **Balanced mix** | Tonal ambience without hiss; music and effects dip under narration |
| ✅ **Built-in QA** | Still sheets for review and automatic checks on the final render |

### Quick start · Windows

**Requirements:** Windows and FFmpeg with `libass` and `librubberband`. `setup.ps1` installs `uv` if needed, creates an isolated Python environment and installs the dependencies.

```powershell
git clone https://github.com/sutthiphatchuenban/cartoon-stickman-code.git "$HOME\.agents\skills\cartoon-stickman-code"
cd "$HOME\.agents\skills\cartoon-stickman-code"
.\setup.ps1
```

Then, in VS Code Copilot Chat, ask for **cartoon-stickman-code**, giving your premise or synopsis (or “invent the story”), length, genre and voice source. If you leave out the voice source, the skill asks before it starts.

> **Example:** Make an original 3-minute mystery called “The Ticket for Tomorrow.” Nisio finds a train ticket dated one day in the future. Invent the rest of the story. Use the free PyThaiTTS voice; only use Edge TTS if local speech generation fails.

### From idea to finished film

| Step | What happens |
|:---:|---|
| **1 · Story** | Goal, obstacle, clues, reveal and ending, paced for the requested length |
| **2 · World** | Match catalog assets to the shot; [create missing subjects in the film project](examples/folio_rescue/story.py) |
| **3 · Shots** | Each shot gets clear action, camera framing, narration and Thai subtitles |
| **4 · Review** | Inspect stills, then play the full encoded preview and inspect decoded frames from every shot. Fix problems and review the new preview before final render. |
| **5 · Render** | The 1080p60 MP4 is rendered, then the final frames and QA results are checked |

Before drawing a new location, inspect an actual site photo or plan and record what it establishes about the actor’s route; see [location design](references/08-location-design.md).

Read the [skill guide](SKILL.md) for the full workflow, plus [story structure](references/02-story-writing.md), [shot and asset staging](references/04-assets.md), [the story.py format](references/03-story-py-format.md), [voice and sound](references/06-sound-and-voice.md) and [visual and render QA](references/07-qa-troubleshooting.md).

### Voice and privacy

PyThaiTTS runs locally and needs **no API key**. Its MakHam model is downloaded the first time it is used. If local generation fails, the skill reports the problem and can fall back to Edge TTS, which sends the text to an online service. Generated narration is cached in the film project.

<a id="ภาษาไทย"></a>

## ภาษาไทย

เปลี่ยนพล็อตเป็นคลิปเล่าเรื่องพร้อมใช้: **MP4 1080p60** มีแถบดำแบบหนัง ซับไทย เสียงพากย์ ดนตรี และเสียงประกอบ ตัวละคร ฉาก ท่าทาง และเอฟเฟกต์ **วาดด้วยโค้ด** (pycairo) มีมาสคอต **nisio** เป็นพิธีกรหรือตัวเอกได้

| จุดเด่น | ได้อะไรบ้าง |
|---|---|
| 🎭 **การแสดงอ่านง่าย** | ท่าทางและสีหน้า 1,500 แบบ ทิศสายตา และการสัมผัสสิ่งของ |
| 🏡 **โลกที่มีมิติ** | 500 ผังสถานที่ × 10 บรรยากาศแสง มีพารัลแลกซ์ หมอก ฝุ่น และเกรนฟิล์ม ฉากมุมลึกอย่างซอย คลอง ชานชาลา สุ่มของตกแต่งด้วย `@N` และมุมกล้อง 12 มุมทุกฉาก |
| 🎥 **ตัดต่อแบบหนัง** | พรีเซ็ตกล้อง 24 แบบ กล้องถือมือ โฟกัสตื้น ทรานสิชัน การ์ดชื่อเรื่อง ไตเติลสถานที่แบบไม่มีกรอบ และมุมมองผ่านประตู ข้ามไหล่ กล้องส่องทางไกล |
| 🗣️ **เสียงไทย ไม่ต้องใช้คีย์** | ใช้ PyThaiTTS ในเครื่องก่อน และใช้ Edge TTS เมื่อจำเป็นเท่านั้น |
| 🔊 **มิกซ์เสียงสมดุล** | เสียงบรรยากาศไม่มีเสียงซ่า ดนตรีและเสียงประกอบลดลงเองเมื่อมีเสียงพากย์ |
| ✅ **ตรวจงานในตัว** | มีภาพรวมช็อตให้ตรวจ และระบบเช็กคลิปสุดท้ายอัตโนมัติ |

### เริ่มใช้งาน · Windows

**สิ่งที่ต้องมี:** Windows และ FFmpeg ที่มี `libass` กับ `librubberband` สคริปต์ `setup.ps1` จะติดตั้ง `uv` หากยังไม่มี สร้าง Python environment แยก และลง dependency ให้

```powershell
git clone https://github.com/sutthiphatchuenban/cartoon-stickman-code.git "$HOME\.agents\skills\cartoon-stickman-code"
cd "$HOME\.agents\skills\cartoon-stickman-code"
.\setup.ps1
```

จากนั้นเปิด Copilot Chat ใน VS Code แล้วขอให้ใช้ **cartoon-stickman-code** พร้อมบอกพล็อตหรือเรื่องย่อ (หรือให้แต่งเรื่องเอง) ความยาว แนว และแหล่งเสียง ถ้ายังไม่ได้เลือกแหล่งเสียง สกิลจะถามก่อนเริ่ม

> **ตัวอย่าง:** ใช้สกิล cartoon-stickman-code ทำเรื่องลึกลับ 3 นาที ชื่อ “ตั๋วของวันพรุ่งนี้” nisio เจอตั๋วรถไฟที่ลงวันที่พรุ่งนี้ ช่วยแต่งเรื่องต่อให้จบ ใช้เสียงฟรีจาก PyThaiTTS ถ้าสร้างเสียงในเครื่องไม่สำเร็จ ค่อยใช้ Edge TTS

### จากพล็อตเป็นวิดีโอ

| ขั้น | เกิดอะไรขึ้น |
|:---:|---|
| **1 · เรื่อง** | วางเป้าหมาย อุปสรรค เบาะแส จุดเฉลย และตอนจบ ให้พอดีกับความยาว |
| **2 · โลก** | เลือกของที่ตรงบท ถ้าคลังไม่มีก็[สร้างตัวละครหรือของเฉพาะเรื่อง](examples/folio_rescue/story.py)ในสไตล์เดิม |
| **3 · ช็อต** | ทุกช็อตมีการกระทำชัด มุมกล้อง คำบรรยาย และซับไทย |
| **4 · ตรวจ** | ดูภาพนิ่ง เล่นคลิปตัวอย่างทั้งเรื่อง และตรวจเฟรมที่ถอดจากคลิปทุกช็อต แก้ปัญหาแล้วตรวจคลิปใหม่ก่อนเรนเดอร์จริง |
| **5 · เรนเดอร์** | สร้าง MP4 1080p60 แล้วเช็กเฟรมจริงกับผล QA |

อ่าน [คู่มือวิธีทำทั้งหมด](SKILL.md), [วิธีวางโครงเรื่อง](references/02-story-writing.md), [การจัดวางฉากและตัวละคร](references/04-assets.md), [รูปแบบไฟล์ story.py](references/03-story-py-format.md), [เสียงพากย์และเสียงประกอบ](references/06-sound-and-voice.md) และ [วิธีตรวจงาน](references/07-qa-troubleshooting.md)

### เสียงพากย์และข้อมูลส่วนตัว

PyThaiTTS สร้างเสียงในเครื่อง **ไม่ต้องใช้ API key** โดยจะดาวน์โหลดโมเดล MakHam เมื่อใช้งานครั้งแรก หากสร้างเสียงในเครื่องไม่สำเร็จ สกิลจะแจ้งปัญหาและใช้ Edge TTS สำรองได้ ซึ่งจะส่งข้อความไปยังบริการออนไลน์ เสียงที่สร้างแล้วจะเก็บไว้ในโฟลเดอร์โปรเจกต์ภาพยนตร์

<a id="credits"></a>

## Credits and license · เครดิตและสิทธิ์การใช้งาน

Created by **[Title Sutthiphat (NISIO)](https://www.youtube.com/@ttSutthiphat)** · [Facebook: NISIO](https://web.facebook.com/profile.php?id=100090477260333)

The bundled [Prompt](fonts/OFL.txt) font family is licensed under the SIL Open Font License 1.1. README images are generated by [tools/readme_art.py](tools/readme_art.py).

No license has been assigned to the rest of this repository. It is publicly viewable; public visibility alone does not grant permission to reuse, modify, or redistribute its contents.

ฟอนต์ [Prompt](fonts/OFL.txt) ที่แนบมาใช้สัญญาอนุญาต SIL Open Font License 1.1 ส่วนเนื้อหาอื่นใน repository นี้ยังไม่ได้กำหนดสัญญาอนุญาต บุคคลทั่วไปดูได้ แต่การเปิดเป็น public ไม่ได้แปลว่าอนุญาตให้นำเนื้อหาไปใช้ ดัดแปลง หรือแจกจ่ายต่อ
