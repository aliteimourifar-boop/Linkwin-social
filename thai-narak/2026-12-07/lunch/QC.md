# QC — Thai Narak Story, Monday 2026-12-07 LUNCH

Art direction: **Sunlit Limestone Plate**
Slot: Monday 2026-12-07 LUNCH (Asia/Shanghai)
Format: Instagram Story still, 1080×1920 JPEG
Final: `/workspace/thai-narak-out/2026-12-07/lunch/story-2026-12-07-lunch-v1.jpg`
Not published. No Windsor / social API call. No git commit/push. `content-log.md` not edited.

## Verdict

PASS. One plate, one typography pass (support ink/size tightened once on the same plate). Stop.

## PRC

- Food still-life + lunch hours / metro only.
- No politics, maps, flags, religion, royalty, temples, sensitive dates, national colours, or anthems.
- No orchid, no cutlery-as-gold, no interior, no people, no logo.
- No superlatives, no prices, no health claims.

PASS.

## Facts

- Official dish name only: Thai Durian Spring Rolls / 泰式榴莲春卷.
- Hours: LUNCH 11:00–15:00 午市 (en dash U+2013, not a hyphen).
- Metro: 地铁1号线 西门口站 (Metro Line 1, Ximenkou).
- Garnish limited to what appears in the official photo (pineapple, calamansi / tiny limes, parsley). No invented ingredients.
- No prices, no health claims.
- The still is a generated photoreal plate, not presented as a real photograph of a Thai Narak dish, the room, or staff. No on-image AI label.

PASS.

## Specs

- 1080×1920 JPEG, RGB, 473,932 bytes, quality=90, subsampling=0, optimize=True.
- Source plate: 1536×2736 PNG, cropped to exact 9:16 window `(3, 0, 1533, 2720)` = 1530×2720, Lanczos to 1080×1920, mild UnsharpMask (radius 0.9, percent 32, threshold 2). Downscale, not an upscale.
- Safe zones asserted in `story.py`:
  - All ink starts at y=268 ≥ 250.
  - All ink ends at y=657 ≤ 1570, and ≤ plate-clear y=680 (rim ~713).
  - Main type (headline + 今日推荐 + dish) ends at y=570 ≤ 1450.
- Three text groups, left-aligned, no boxes, no collage, no thick borders, no stacked cards, no logo, no gold type.

### Text ink bboxes (x0, y0, x1, y1)

| Group / line | bbox | y-range |
|---|---|---|
| all lockup | (92, 268, 527, 657) | 268–657 |
| 1. "Durian," | (95, 268, 466, 366) | 268–366 |
| 1. "spring rolls." | (92, 370, 527, 456) | 370–456 |
| 2. 今日推荐 | (92, 492, 229, 522) | 492–522 |
| 2. 泰式榴莲春卷 | (93, 534, 308, 570) | 534–570 |
| 3. LUNCH 11:00–15:00 | (94, 598, 338, 615) | 598–615 |
| 3. 午市 | (356, 598, 402, 622) | 598–622 |
| 3. 地铁1号线 西门口站 | (92, 633, 303, 657) | 633–657 |

PASS.

## Typefaces / weights actually used

- **Playfair Display** roman, instanced `wght=600`, 108 px — "Durian,"
- **Playfair Display** italic, instanced `wght=500`, 86 px — "spring rolls."
- **Noto Serif CJK SC** Regular, `index=2`, 30 px (tracking 6) — 今日推荐
- **Noto Serif CJK SC** Bold, `index=2`, 36 px — 泰式榴莲春卷
- **Nunito** instanced `wght=600`, 24 px, tracking 1.2 — LUNCH 11:00–15:00
- **Noto Sans CJK SC** Regular, `index=2`, 24 px — 午市 and 地铁1号线 西门口站

Not used: Cormorant + Montserrat; Playfair + Manrope (12-03 pairing). Playfair + Nunito is free of the last-4 pairing cap.

## Ink

- Headline + dish group: deep teak `#2A1F18` / (42, 31, 24)
- Hours + metro: slightly quieter teak `#34261E` / (52, 38, 30)
- No gold, no gold foil, no cream-on-light.
- Upper limestone is naturally light (mean luma ~197–211 in the type field). No feathered darkening band was added. A 1 px, 40-alpha teak impression sits under the glyphs only (not a drop shadow, not a box).

Visual check at full Story size: all three groups are clearly legible. At the 216×384 thumb the headline is strong; 今日推荐 / 泰式榴莲春卷 remain readable; hours and metro are small but hold. A crude luma-split contrast ratio is pessimistic because anti-aliased edges and limestone grain contaminate the samples; the 2× crops confirm solid dark ink on pale stone.

## CJK

- cmap checks passed on Noto Serif CJK SC Regular (今日推荐), Noto Serif CJK SC Bold (泰式榴莲春卷), and Noto Sans CJK SC Regular (午市, 地铁1号线 西门口站), all `index=2`.
- Visual 1× and 2× tight crops of every Chinese line: no tofu, no missing strokes, no Latin stand-ins.
  今 日 推 荐 泰 式 榴 莲 春 卷 午 市 地 铁 1 号 线 西 门 口 站 — all present.

PASS.

## Sharpness

- 720×1280 composition study was rejected as a hero (blur-diff mean 1.63). Not upscaled, not composited.
- Generated plate at 1536×2736, food-region blur-diff 3.86 (source) / 4.028 on the 1080×1920 plate in y=700–1600.
- Upper field is intentionally softer (blur-diff 0.433) — out-of-focus lighter limestone for type.
- Pastry, crumbs, banana-leaf veins, pineapple flesh and the cut filling read sharp at full size. Not a mushy upscale.

PASS.

## Generator

- ElevenLabs creative flow, model **flux-3-image**, `aspect_ratio` 9:16, `resolution` 2K.
- flow_id: `QlhhZLQ1QWzmxElp9Zdm`
- node_id: `0NO9jQIv3n4AkA3HdNCH`
- session_id: `sbhP4C1OKYvux7Mz6bPA`
- generation_id: `wdQLScuEMo3S54IA3rE4`
- Estimate for 2 variations: 2908 credits / USD 0.29. The run produced one 1536×2736 PNG at 1454.4 credits / USD 0.145.
- Official gallery / portrait and the soft 720p study were **not** sent as API style-copy or edit references.
- Full prompt, ids and cost: `work/prompt-v1.txt`.
- Source: `work/plate-gen-v1.png` (6,221,960 bytes). No second generation.

## Side-by-side vs last 6 (newest first)

See `qc/contact-sheet-last6.jpg`.

| Piece | Medium / layout | vs this draft |
|---|---|---|
| 12-06 D Cyanotype Wrap Plate | line/cyanotype, pale type in a blue upper wash, Bodoni + Comfortaa | different medium, palette, type, layout |
| 12-06 L Lime Woodcut Bowl | painterly woodcut, bottom-heavy type | different medium and layout |
| 12-05 D Set Table Portrait | authentic interior photo, Instrument Serif place-card on a cream wall | different medium (real photo vs generated plate) |
| 12-05 L Sour Broth Steam Film | motion / film still, tom yum | different medium |
| 12-03 L Window-light Photoreal Plate | photoreal, **dark** honed stone, **centred ivory** type, Playfair + Manrope | same broad medium (photoreal is allowed after two non-photoreal pieces) but **not a sibling**: this is a light limestone table, left-aligned dark teak ink, Playfair + Nunito, sand plate on a banana leaf, open pale upper field |
| 12-02 D Ember Vote Poster | graphic typographic poster | different medium |

PASS — photoreal is allowed; 12-03 is not echoed.

## Art-direction critique

The plate does the job the brief asked for. Warm midday limestone, a quiet empty upper third, a matte sand-ceramic plate (not the official teal), banana leaf, one roll opened onto custard-yellow durian, modest pineapple / calamansi / parsley, no orchid, no logo, no text in the source. Typography is a left editorial lockup in deep teak — clearly another piece from the 12-03 dark-stone, centred-ivory story.

Minor notes, not blocking:

- Some of the *closed* rolls are a little mottled and slightly translucent rather than the official dish’s more even, blistered golden fry. The opened roll and the garnish carry the dish reading, and the pastry is not plastic-smooth.
- Hours and metro are correctly the quiet third group; they are the first lines to soften at grid-thumb size, which is expected for a Story lockup of this scale.

No AI label on the image. No logo. No second plate required.

## Output inventory

- `story.py`
- `story-2026-12-07-lunch-v1.jpg`
- `work/plate-gen-v1.png` (source), `work/plate-1080x1920.jpg`, instanced fonts, `work/prompt-v1.txt`
- `qc/QC.md`
- `qc/full-1080x1920.jpg`, `qc/thumb-216x384.jpg`, `qc/thumb-216x270.jpg`
- `qc/plate-no-type.jpg`, `qc/safe-zone-guide.jpg`, `qc/contact-sheet-last6.jpg`
- 1× / 2× crops of every text line (including tight CJK crops) and lockup / group crops
