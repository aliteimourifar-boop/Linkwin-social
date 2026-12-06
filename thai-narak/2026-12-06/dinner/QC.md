# QC — Thai Narak Instagram Story, 2026-12-06 dinner (v1)

Sunday 6 December 2026 dinner Story, Asia/Shanghai (CST), hours 17:00–22:00. Art direction **Cyanotype Wrap Plate**. Line / botanical / diagrammatic illustration: a full-bleed 19th-century cyanotype botanical plate, typography composited after. **Not published. No git commit or push. No Windsor, GitHub, or social API. content-log.md not edited.**

## Deliverables

All under `/workspace/thai-narak-out/2026-12-06/dinner/`:

- Script: `story.py` (reproducible; builds the final JPEG from the typography-free plate)
- Final: `story-2026-12-06-dinner-v1.jpg` (1080×1920 RGB JPEG, quality 90, subsampling 0, optimize; 940,180 bytes)
- This note: `QC.md`
- `work/plate-gen-v1.png` — typography-free generated source (1536×2736)
- `work/plate-1080x1920.jpg` — cropped, graded, typography-free plate
- `work/prompt-v1.txt` — generation method and prompt
- `work/BodoniModa-opsz96-wght400.ttf`, `work/BodoniModa-Italic-opsz96-wght400.ttf`, `work/Comfortaa-500.ttf` — instanced fonts
- Official QC under `qc/`:
  - `full-1080x1920.jpg`, `plate-no-type.jpg`, `thumb-216x384.jpg`, `thumb-216x270.jpg`
  - `contact-sheet-last6.jpg` (last 6 published + 11-30 ivory botanical sibling to avoid + this draft)
  - `safe-zone-guide.jpg`
  - Tight 1× / 2× CJK crops: `cjk-dish-*` (甲抛肉碎（生菜包）), `cjk-hours-zh-*` (晚市)
  - 1× / 2× English crops: `en-headline-*`, `en-h1-*`, `en-h2-*`, `hours-*`, `hours-en-*`, `lockup-*`

## Slot / concept

Sunday dinner recommendation. Exact copy only: “Minced pork,” / “lettuce wraps.” / 甲抛肉碎（生菜包） / DINNER 17:00–22:00 晚市. Typographic en dash in the hours. Official menu name only (brand-kit row 5). No spice level, fried egg, rice, or price (menu has ¥42 — never shown). Not called the same dish as Golden Curry Fried Beef 金不换炒牛肉. No 今日推荐 (hours + dish name already complete the lockup). No address or metro. No emoji, no hashtags, no logo, no gold, no AI label on the image. The words holy/Holy basil, temple, religion, and royalty do not appear; a small unlabelled basil-shaped herb leaf sits in the mince as part of the specimen only.

## Medium

**Line / botanical / diagrammatic illustration (cyanotype print).** Not an authentic photograph, not photoreal, not a painting, not a woodcut, not a photograph of food with a blue filter, not presented as a real Thai Narak dish, room, or staff. Original generated art, cropped and graded in `story.py`.

This is not a sibling of the 11-30 lunch ivory field-guide plate (Instrument Serif + Manrope, graphite/leaf-green on cream paper, centred lockup). It is the opposite colour world: deep Prussian blue, white-to-pale-cyan line and tone. No leader-line “what’s inside” annotations (that was 11-29 lunch). Type is a quiet upper museum-plate caption, not the bottom-heavy lockup used on this morning’s 12-06 lunch woodcut (type at y 1188–1526), and not a place-card lockup on a wall (12-05 dinner).

## Art direction

**Cyanotype Wrap Plate** — one specimen on a full-bleed Prussian / cyanotype-blue ground: pale wrap leaves with white veining, a central mound of granular minced pork as a denser mid-cyan tonal mass, and two leaves folded into wraps. Quiet empty wash in the upper band for type. No ceramic plate, no plate rim, no orchid, no chili, no table setting. No logo, no gold, no cream/ivory ground, no box, card, frame, or panel behind type.

## Logo treatment

**None.** No wordmark, dancer mark, seal, or Thai SELECT mark.

## Typefaces

| Role | Face | Weight / file | Size | Colour |
|---|---|---|---|---|
| “Minced pork,” | Bodoni Moda | Roman, instanced `opsz=96, wght=400` | 86 | pale cyan `#E8F4F8` `(232, 244, 248)` |
| “lettuce wraps.” only | Bodoni Moda | Italic, instanced `opsz=96, wght=400` | 74 | same |
| 甲抛肉碎（生菜包） | Noto Serif CJK SC | Regular, TTC index=2 | 32 | same |
| Hours English | Comfortaa | Medium, instanced `wght=500` | 21, tracking 1.8 | softer mid-cyan `(214, 230, 236)` |
| 晚市 | Noto Sans CJK SC | Regular, TTC index=2 | 21 | same softer mid-cyan |

The brief asked for headline opsz ~144. This Bodoni Moda file’s `opsz` axis is 6–96; **96 (the display end) was used**. No DM Serif Display, Oswald, Instrument Serif, Space Grotesk, Fraunces, IBM Plex Mono, Playfair Display, Manrope, or Cormorant Garamond + Montserrat.

Faint printed-in impression only (offset 0,1; blur 1.6; Prussian `(8, 36, 64)` alpha 56) — not a drop shadow, not a box. No gold type.

Layout: left-aligned quiet museum-plate caption in the upper safe band, spine x=96. Italic “lettuce wraps.” is optically ink-left-aligned with “Minced pork,”. 今日推荐 was not used. The specimen occupies mid-to-lower frame; type stays above the leaf tip (~y=554).

## Assets and crop

Source plate (typography-free, 1536×2736 RGB PNG):

`work/plate-gen-v1.png`

Native `generateImage` / bot/media was not available in this executor. HeyGen `create_image` (gpt-image-2.6, 9:16) failed with `insufficient_credit` (HTTP 402). The plate was generated with ElevenLabs FLUX 3 Image, aspect ratio 9:16, resolution 2K (flow `dwsEB05QGUjJJ5Bh7GQu`, generation `NTz5krxWvNPrID9LoSfc`). The official 100×100 thumbnail was not uploaded as a reference. Prompt: `work/prompt-v1.txt`. Reproducible composite: `story.py`.

**Exact crop box (left, top, right, bottom) = (65, 104, 1469, 2600)** — 1404×2496, exact 9:16 (`1404 * 16 == 2496 * 9`), LANCZOS to 1080×1920, mild unsharp (radius 1.1, percent 45, threshold 2), then a Prussian grade (strength 0.74, darken 0.80 toward `#0A3354` / `#123E6B`), soft edge burn (to remove leftover scanned-print lightening after the cream paper border was cropped off), and fine chemical grain. No borders, no stretch, no type in the source plate.

The generated file was a clearly cyanotype print (white-to-pale-cyan tonal specimen, chemical mottling), not a photoreal food photo and not a blue-filtered photograph. It arrived with a worn cream paper edge, which is why the crop and grade exist. No second generation was required on quality grounds.

## Text ink bbox and safe zone

Union ink bbox: **(97, 264, 604, 530)** (w=507, h=266).

| Line | Ink bbox | y |
|---|---|---|
| Minced pork, | (98, 264, 604, 352) | 264–352 |
| lettuce wraps. | (97, 358, 532, 433) | 358–433 |
| 甲抛肉碎（生菜包） | (100, 451, 364, 483) | 451–483 |
| DINNER 17:00–22:00 | (98, 503, 325, 520) | 503–520 |
| 晚市 | (343, 509, 383, 530) | 509–530 |

Hard safe zone **PASS**: all ink is inside y=250–1570, and inside the preferred main band (y ≤ 1450). Everything ends at y=530, well above the leaf tip (~y=554) and far above the 1450 floor. Clear of the side edges (x=97–604). Hours use a typographic en dash (U+2013), not a hyphen.

## Cmap check

All asserted glyphs are present:

- Noto Serif CJK SC Regular, index=2: 甲抛肉碎（生菜包） — OK
- Noto Sans CJK SC Regular, index=2: 晚市 — OK
- Bodoni Moda roman (opsz=96, wght=400): Minced pork, — OK
- Bodoni Moda italic (opsz=96, wght=400): lettuce wraps. — OK
- Comfortaa Medium (wght=500): DINNER 17:00–22:00 including U+2013 — OK

Tight 1× / 2× crops confirm correct Simplified Chinese forms (抛 not 拋, 碎, 菜, 包, 晚, 市, fullwidth parentheses). No tofu, no Traditional variants.

## Contrast / layout note

Pale type on Prussian wash. Mean type-to-background contrast: headline ≈ 3.5–3.6:1, italic ≈ 3.5:1, dish ≈ 3.3:1, hours ≈ 3.0–3.1:1. Worst-case ratios (mottled wash under a hairline or the softer hours ink) fall to about 2.3–3.3. Readable at Story size; hours are intentionally quieter than the couplet. No box or panel was added.

File size is 0.90 MB. Quality 90 with 4:4:4 (subsampling 0) was kept so the type, especially CJK and Bodoni hairlines, stays sharp.

## Confirmations

- No logo
- No gold
- No prices
- No emoji
- No hashtags on the artwork
- No AI label on the image
- No address or metro (hours only)
- No 今日推荐
- No collage, box, card, thick border, capsule, or background panel behind type
- No ivory/cream paper ground, no leader-line annotations
- PRC-safe subject: a stylised cyanotype of lettuce wraps with minced pork, plus Sunday dinner hours. Not a real-restaurant photograph, not staff, not a political, religious, royal, or sensitive subject. No flags, maps, temples, or national symbols.

## Contact sheet

Last 6 published, newest first, then the 11-30 ivory botanical sibling (to avoid), then this draft: 12-06 L woodcut, 12-05 D photo, 12-05 L film, 12-03 L photoreal, 12-02 D graphic, 12-02 L gouache, 11-30 L ivory (avoid), 12-06 D DRAFT.

The draft does not read as a cream-paper sibling of 11-30, nor as a repeat of today’s lunch woodcut (bottom type, DM Serif Display + Oswald), the 12-05 photo, the 12-05 film still, the 12-03 photoreal plate, the 12-02 typographic vote poster, or the 12-02 indigo gouache.

## Self-critique

The plate is a convincing historic cyanotype, not generic AI food and not a blue filter over a photograph. The two folded wraps make the dish readable even before the type; the upper lockup is quiet and museum-like, and Bodoni roman + italic is the right caption voice on this ground.

Reservations, none of which fail the piece:

- The open leaves are closer to blistered romaine/savoy wrap leaves than to round iceberg cups. The official thumb was a loose look reference only; the plating was invented, and the typography plus the two conical wraps hold the reading.
- The minced filling is a granular tonal mass, as a cyanotype would render mince — slightly seed- or roe-like until the headline names it. That is inherent to the medium.
- The raw generation included a worn cream paper edge (a photo-of-a-print feel). Cropping to a full-bleed 9:16 window and grading toward deeper Prussian removed it; a soft edge burn hides residual edge lightening. The delivered still is a full-bleed print, not a framed object on a table.
- Comfortaa’s en dash is short and can glance as a hyphen; it is U+2013 as required.
- Hours contrast is the softest line (~3:1). That is a deliberate caption hierarchy on a mottled wash, not a collision or a muddled ground.

**Verdict: PASS.** No v2. One production pass.
