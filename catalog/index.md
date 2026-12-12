# Stickman Asset Catalog (15,658 assets)

Every asset is drawn by Python code (`pycairo`). This hub replaces the single 13k-line index with
per-category tables (`catalog/index/<category>.md`) and a fast searchable index (`catalog/assets.jsonl`).

[Browse by category and tag](browse.html)

## Fast search (recommended for AI & scripts)

```powershell
python tools/search_catalog.py ผี --cat creatures,characters
python tools/search_catalog.py --cat locations --pack core,thai_life ตลาด กลางคืน
python tools/search_catalog.py --cat loc --pack mapped
python tools/search_catalog.py --plate teen_boy_spiky
```

- **Instant text/grep search:** search `catalog/assets.jsonl` (1 JSON object per line with `cat`, `id`, `pack`, `th`, `tags`, `plate`).
- **Visual inspection:** open `catalog/<plate>` with the `view` tool (IDs are printed under every cell).
- **Drawing API:** `REG.draw(ctx, id, x, y_ground, height_px, t=t, k=light)` — see [references/04-assets.md](../references/04-assets.md).

## Categories

| category | count | plates | index table | visual gallery | highlights |
|---|---:|---:|---|---|---|
| `characters` | 1,592 | 64 | [index/characters.md](index/characters.md) | [gallery/characters.md](gallery/characters.md) | base cast, `chibi_blazer_host`, 38 Thai jobs, `exp_*`, `ensemble_*`, 50 ghosts |
| `acting` | 1,500 | 60 | [index/acting.md](index/acting.md) | [gallery/acting.md](gallery/acting.md) | body gesture + facial reaction presets, `vignette_*`, `mission_*`, `exp_*` |
| `creatures` | 1,500 | 60 | [index/creatures.md](index/creatures.md) | [gallery/creatures.md](gallery/creatures.md) | ghosts, animals, folklore, fantasy beasts, `fauna_*`, `exp_*` |
| `props` | 1,543 | 62 | [index/props.md](index/props.md) | [gallery/props.md](gallery/props.md) | objects, story clues, modern Thai vehicles/appliances, `object_*`, `exp_*` |
| `scenery` | 1,500 | 60 | [index/scenery.md](index/scenery.md) | [gallery/scenery.md](gallery/scenery.md) | trees, buildings, grounded setpieces, landmarks, `setpiece_*`, `exp_*` |
| `locations` | 5,000 | 250 | [index/locations.md](index/locations.md) | [gallery/locations.md](gallery/locations.md) | 500 layouts × 10 moods (`@N` dressing, `atlas_*`, `ang_*`, `mapped_*`) |
| `effects` | 1,523 | 77 | [index/effects.md](index/effects.md) | [gallery/effects.md](gallery/effects.md) | weather, particles, transitions, `frame_*` framings, `visual_*`, `exp_*` |
| `sounds` | 1,500 | MP3 | [index/sounds.md](index/sounds.md) | [gallery/sounds.md](gallery/sounds.md) | tonal ambience, score, event & foley cues (`audio_*`, `exp_*`, no hiss) |

## Visual style packs (filter with `--pack`)

| pack | count | style & recommended use |
|---|---:|---|
| `core` | 2,401 | Original hand-crafted Thai stickman library (best baseline for Thai stories) |
| `thai_life` | 274 | Modern Thai everyday sets (`@N` dressing), 43 props, 38 jobs, `frame_*` framings |
| `hero` | 2,401 | Workshop / Hero teams (`tide_*`, `ember_*`, `grove_*`, `echo_*`, `dune_*`, `frost_*`, `chibi_blazer_host`) |
| `atlas` | 4,802 | Story Atlas stylized worldbuilding (`ensemble_`, `vignette_`, `fauna_`, `object_`, `setpiece_`, `atlas_`, `visual_`, `audio_`) |
| `exp` | 2,400 | Genre expansion packs (300/category: modern, horror, period, fantasy, sci-fi) |
| `ghosts` | 50 | 50 Thai & international ghosts with horror face overlays |
| `angles` | 100 | 10 dedicated multi-angle perspective sets (`ang_*`) |
| `mapped` | 3,230 | Mapped location layouts (`mapped_*`), with lighting moods and four painted views |

## Curated packs & shortcuts

- [Thai life pack · ชุดชีวิตไทยร่วมสมัย](gallery/thai_life.md) — 17 modern Thai locations, 43 props, 38 jobs, `frame_*` framings, `@N` dressing
- [Story Atlas · ชุดขยาย 8 หมวด](gallery/atlas.md) — prefixes `ensemble_`, `vignette_`, `fauna_`, `object_`, `setpiece_`, `atlas_`, `visual_`, `audio_`
- [Story starters · เลือกชุดจากพล็อตเรื่อง](../references/04-assets.md#story-starters)
- [Location scout overview · ภาพรวมสถานที่](location_scout.jpg) · [Sound preview MP3 · ตัวอย่างเสียงทั้งหมด](sounds_all_preview.mp3)

## Location modifiers

- **10 moods:** `day`, `dusk`, `night`, `horror`, `memory`, `firstlight`, `overcast`, `golden`, `bluehour`, `misty`
- **Dressing variants:** `<loc_id>@1`, `@2`, ... (e.g. `soi_alley_night@3`)
- **4 real painted angles per location (500 × 4 = 2,000 views):** see each layout's 4-angle kit in [index/locations.md](index/locations.md) (`#reverse`, `#doorway`, `#high`, `#low`, `#side_track`, `#top_down`, `#3q_l`, `#dash_rev`), plus `#ots_l`, `#ots_r`, `#dutch_l`, `#dutch_r`
- **4-angle visual showcase:** [location_angles_preview.jpg](location_angles_preview.jpg)
