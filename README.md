<div align="center">

# Cartoon Stickman Code

**An original Thai animation toolkit by Title Sutthiphat (NISIO).**  
**สกิลสร้างการ์ตูนเล่าเรื่องต้นฉบับ โดย Title Sutthiphat (NISIO)**

[English](#english) · [ภาษาไทย](#ภาษาไทย) · [Browse the visual catalog / ดูแคตตาล็อกภาพ](catalog/gallery/README.md)

</div>

![NISIO mascot and four original story worlds, drawn with the production code](catalog/readme-showcase.png)

<details>
<summary>More visual previews · ดูตัวอย่างภาพหมวดอื่น</summary>

<p align="center">
  <a href="catalog/gallery/characters.md"><img src="catalog/characters_1.png" alt="Character catalog" width="32%"></a>
  <a href="catalog/gallery/props.md"><img src="catalog/props_1.png" alt="Hand-drawn story props" width="32%"></a>
  <a href="catalog/gallery/effects.md"><img src="catalog/effects_1.png" alt="Story-specific animated effects" width="32%"></a>
</p>

[Open every plate by category / เปิดดูภาพทุกแผ่นแยกตามหมวด](catalog/gallery/README.md) · [See the 30-location overview / ดูภาพรวมสถานที่ 30 แบบ](catalog/gallery/locations.md)

</details>

<a id="english"></a>
## English

Build original, narrated cartoons using **code-drawn characters, sets and animation**—not stock footage or generated image plates. The included **nisio** mascot can host or narrate your story.

| Output | Creative library | Voice |
|---|---|---|
| 1920 × 1080 · 60 fps | 2,401 assets in 8 categories | Local PyThaiTTS first; Edge TTS fallback |

### What is inside

| Category | Assets | Preview |
|---|---:|---|
| Characters, including nisio | 301 | [Character plates](catalog/gallery/characters.md) |
| Acting and expressions | 300 | [Acting plates](catalog/gallery/acting.md) |
| Creatures and animals | 300 | [Creature plates](catalog/gallery/creatures.md) |
| Story props | 300 | [Prop plates](catalog/gallery/props.md) |
| Scenery and set pieces | 300 | [Scenery plates](catalog/gallery/scenery.md) |
| Locations and lighting moods | 300 | [All 30 locations](catalog/gallery/locations.md) |
| Animated visual effects | 300 | [Effect plates](catalog/gallery/effects.md) |
| Procedural sounds and music | 300 | [Listen to the sound catalog](catalog/gallery/sounds.md) |

Explore the [illustrated catalog with IDs and selection examples](catalog/index.md), or open the [story-world starter guide](references/04-assets.md#story-starters).

### Quick start · Windows

**Requirements:** Windows and FFmpeg with `libass` and `librubberband`. `setup.ps1` installs `uv` if needed, creates an isolated Python environment and installs the dependencies.

```powershell
git clone https://github.com/sutthiphatchuenban/cartoon-stickman-code.git "$HOME\.agents\skills\cartoon-stickman-code"
cd "$HOME\.agents\skills\cartoon-stickman-code"
.\setup.ps1
```

In VS Code Copilot Chat, ask it to use **cartoon-stickman-code** and include your premise, synopsis (or “invent the story”), length, genre and preferred voice source. If you have not chosen a voice source, the skill asks first.

**Example prompt**

> Make an original 3-minute mystery called “The Ticket for Tomorrow.” Nisio finds a train ticket dated one day in the future. Invent the rest of the story. Use the free PyThaiTTS voice; only use Edge TTS if local speech generation fails.

### From idea to finished film

1. **Shape the story:** goal, obstacle, reveals and ending.
2. **Choose the world:** select locations, cast, actions, props, effects and sound from the catalog.
3. **Build the shots:** stage clear actions, camera framing, narration and Thai subtitles.
4. **Generate and review:** make the narration and still previews; fix anything that looks unclear.
5. **Render and verify:** create the 1080p60 MP4 and check final frames and quality checks.

The [skill guide](SKILL.md) contains the full production workflow. See [story structure](references/02-story-writing.md), [shot and asset staging](references/04-assets.md), [voice and sound](references/06-sound-and-voice.md), and [visual and render QA](references/07-qa-troubleshooting.md).

### Voice and privacy

PyThaiTTS runs locally and needs **no API key**. Its MakHam model is downloaded the first time it is used. If local generation fails, the skill reports the problem and can fall back to Edge TTS; that fallback sends the text to an online service. Generated narration is cached in the film project.

<a id="ภาษาไทย"></a>
## ภาษาไทย

สร้างการ์ตูนเล่าเรื่องต้นฉบับด้วย **ตัวละคร ฉาก และแอนิเมชันที่วาดด้วยโค้ด** ไม่ใช้ภาพพื้นหลังสำเร็จรูปหรือวิดีโอสต็อก มีมาสคอต **nisio** สำหรับเป็นพิธีกรหรือตัวละครในเรื่อง

| ผลงาน | คลังสร้างสรรค์ | เสียงพากย์ |
|---|---|---|
| วิดีโอ 1920 × 1080 · 60 fps | 2,401 รายการ · 8 หมวด | PyThaiTTS ในเครื่องก่อน; ใช้ Edge TTS สำรอง |

### มีอะไรให้ใช้บ้าง

| หมวด | จำนวน | ตัวอย่าง |
|---|---:|---|
| ตัวละคร รวมมาสคอต nisio | 301 | [ภาพตัวอย่างตัวละคร](catalog/gallery/characters.md) |
| ท่าทางและสีหน้า | 300 | [ภาพตัวอย่างท่าทาง](catalog/gallery/acting.md) |
| สิ่งมีชีวิตและสัตว์ | 300 | [ภาพตัวอย่างสิ่งมีชีวิต](catalog/gallery/creatures.md) |
| ของประกอบเรื่อง | 300 | [ภาพตัวอย่าง props](catalog/gallery/props.md) |
| ต้นไม้ ฉาก และองค์ประกอบสถานที่ | 300 | [ภาพตัวอย่างฉาก](catalog/gallery/scenery.md) |
| สถานที่และบรรยากาศแสง | 300 | [ดูสถานที่ทั้ง 30 แบบ](catalog/gallery/locations.md) |
| เอฟเฟกต์ภาพเคลื่อนไหว | 300 | [ภาพตัวอย่างเอฟเฟกต์](catalog/gallery/effects.md) |
| เสียงประกอบและดนตรีสังเคราะห์ | 300 | [ฟังคลังเสียง](catalog/gallery/sounds.md) |

เปิด [แคตตาล็อกพร้อมรหัสและภาพทุกหมวด](catalog/index.md) หรือดู [แนวทางเลือกชุดตามพล็อตเรื่อง](references/04-assets.md#story-starters)

### เริ่มใช้งาน · Windows

**สิ่งที่ต้องมี:** Windows และ FFmpeg ที่มี `libass` กับ `librubberband` สคริปต์ `setup.ps1` จะติดตั้ง `uv` หากยังไม่มี สร้าง Python environment แยก และลง dependency ให้

```powershell
git clone https://github.com/sutthiphatchuenban/cartoon-stickman-code.git "$HOME\.agents\skills\cartoon-stickman-code"
cd "$HOME\.agents\skills\cartoon-stickman-code"
.\setup.ps1
```

เปิด Copilot Chat ใน VS Code แล้วขอให้ใช้ **cartoon-stickman-code** พร้อมบอกพล็อตหรือเรื่องย่อ (หรือบอกให้แต่งเรื่อง) ความยาว แนว และแหล่งเสียงที่ต้องการ ถ้ายังไม่ได้เลือกแหล่งเสียง สกิลจะถามก่อนเริ่ม

**ตัวอย่างข้อความสั่งงาน**

> ใช้สกิล cartoon-stickman-code ทำเรื่องลึกลับ 3 นาที ชื่อ “ตั๋วของวันพรุ่งนี้” nisio เจอตั๋วรถไฟที่ลงวันที่พรุ่งนี้ ช่วยแต่งเรื่องต่อให้จบ ใช้เสียงฟรีจาก PyThaiTTS; ถ้าสร้างเสียงในเครื่องไม่สำเร็จ ค่อยใช้ Edge TTS

### จากพล็อตเป็นวิดีโอ

1. **วางเรื่อง:** เป้าหมาย อุปสรรค เบาะแส จุดเฉลย และตอนจบ
2. **เลือกชุด:** เลือกสถานที่ ตัวละคร ท่าทาง ของประกอบ เอฟเฟกต์ และเสียงจากแคตตาล็อก
3. **จัดช็อต:** ทำให้เห็นการกระทำชัด กำหนดมุมกล้อง คำบรรยาย และซับไทย
4. **ทำเสียงและตรวจภาพ:** สร้างเสียงพากย์กับภาพตัวอย่าง แล้วแก้ช็อตที่ยังอ่านไม่ชัด
5. **เรนเดอร์และตรวจ:** สร้าง MP4 1080p60 แล้วเช็กเฟรมจริงกับผล QA

อ่าน [คู่มือวิธีทำทั้งหมด](SKILL.md), [วิธีวางโครงเรื่อง](references/02-story-writing.md), [การจัดวางฉากและตัวละคร](references/04-assets.md), [เสียงพากย์และเสียงประกอบ](references/06-sound-and-voice.md) และ [วิธีตรวจงาน](references/07-qa-troubleshooting.md)

### เสียงพากย์และข้อมูลส่วนตัว

PyThaiTTS สร้างเสียงในเครื่อง **ไม่ต้องใช้ API key** โดยจะดาวน์โหลดโมเดล MakHam เมื่อใช้งานครั้งแรก หากสร้างเสียงในเครื่องไม่สำเร็จ สกิลจะแจ้งปัญหาและใช้ Edge TTS สำรองได้ ซึ่งจะส่งข้อความไปยังบริการออนไลน์ เสียงที่สร้างแล้วจะเก็บไว้ในโฟลเดอร์โปรเจกต์ภาพยนตร์

## Credits and license · เครดิตและสิทธิ์การใช้งาน

Created by [Title Sutthiphat (NISIO)](https://www.youtube.com/@ttSutthiphat) · [Facebook: NISIO](https://web.facebook.com/profile.php?id=100090477260333)

No license has been assigned to this repository. It is publicly viewable; public visibility alone does not grant permission to reuse, modify, or redistribute its contents.

ยังไม่ได้กำหนดสัญญาอนุญาตให้ repository นี้ บุคคลทั่วไปดูได้ แต่การเปิดเป็น public ไม่ได้แปลว่าอนุญาตให้นำเนื้อหาไปใช้ ดัดแปลง หรือแจกจ่ายต่อ
