# QC — Thai Narak Instagram Story, 2026-12-05 dinner (v2)

Saturday 5 December 2026 dinner Story, Asia/Shanghai (CST), hours 17:00–22:00. Art direction **Set Table Portrait**. Ordinary Saturday restaurant invitation. **Not published. No git commit or push. No Windsor, GitHub, or social API. content-log.md not edited.**

v1 was the first production pass. v2 is the single allowed revision: the English couplet was lifted 9 px so “at the table.” clears the small rattan disc beneath it, and the ink was darkened one step for a firmer contrast on the warm cream wall.

## Deliverables

All under `/workspace/thai-narak-out/2026-12-05/dinner/`:

- Script: `story.py` (reproducible; builds the final JPEG from the owner photo)
- Final: `story-2026-12-05-dinner-v2.jpg` (1080×1920 RGB JPEG, quality 94, subsampling 0, optimize; 976,484 bytes)
- First pass kept: `story-2026-12-05-dinner-v1.jpg`
- This note: `QC.md`
- `work/graded-no-type.jpg` — typography-free graded still
- Official QC under `qc/`:
  - `full-1080x1920.jpg`, `graded-no-type.jpg`, `thumb-216x384.jpg`, `thumb-216x270.jpg`
  - `contact-sheet-last6.jpg` (last 6 published + 11-30 dinner photo comparison + this v2)
  - `safe-zone-guide.jpg`
  - CJK 1× and 2× crops, plus tighter pads: `cjk-invite-*`, `cjk-hours-zh-*`, `cjk-metro-*` (and `*-tight-*`)

## Slot / concept

Weekend dinner invitation. English + short Chinese only. No prices, no menu items, no awards, no extra claims. “Saturday” is used only as a weekday, as in the approved line. No “Dec 5”, no “12-05”, no “today is special”, no holiday greeting.

## Medium

**Authentic photograph** — Ali’s real high-quality owner photo, with designed typography and layout. First-class, not a last resort. No motion, no photoreal generated visual, no illustrated paper-cut (the weekly plan’s Saturday dinner “Paper-cut Layers” / Fraunces + Nunito is overridden; photo quota and medium rotation come first).

The previous two published pieces are 12-05 lunch MOTION and 12-03 lunch PHOTOREAL. Over the last 6 published Stories there were zero authentic photos; the last photo-led Story was 11-30 dinner. This restores the photo rotation.

Never invented or faked as a restaurant photograph. The file is the real interior.

## Art direction

**Set Table Portrait** — full-bleed authentic interior photograph; intimate vertical crop of a dressed table (wood, brass bowls, chopsticks) against the green leather booth, rattan-disc wall, ceramic-plate shelves and hanging lamps. Warm dinner / dusk grade. Typography as a quiet place-card / invitation lockup in dark teak on the cream wall. No logo, no gold.

The table is the hero, not the brand typography and not the neon dancer wall.

## Logo treatment

**None.** No wordmark, dancer mark, seal, or Thai SELECT mark. The crop also contains no in-situ “THAI” / “NARAK” wall lettering.

## Typefaces

Fresh pairing, not used in the last 4 published pieces.

| Role | Face | Weight / file | Size | Colour |
|---|---|---|---|---|
| Headline line 1 “Saturday,” | Instrument Serif | Regular (`InstrumentSerif-Regular.ttf`) | 58 | dark teak `(28, 20, 16)` |
| Headline line 2 “at the table.” | Instrument Serif | Italic (`InstrumentSerif-Italic.ttf`) | 54 | same |
| Chinese invitation | Noto Serif CJK SC | Regular, TTC index=2 | 28 | same |
| Hours English | Space Grotesk | Medium, instanced `wght=500` | 16 | same |
| 晚市 / metro | Noto Sans CJK SC | Regular, TTC index=2 | 16 | same |

Soft natural shadow only (offset 1,2; blur 6; alpha 58). No text box, pill, stroke outline, or bar. No gold type.

Layout: a split place-card designed for this photograph. The English couplet sits in the open cream above the rattan discs, just to the right of the left pendant (not a left editorial stack in the upper band, not a centred magazine title). The Chinese invitation plus hours and metro rest on the cove-light ledge below the discs, on the same left spine. The wall ornament is the pause between the two groups.

All text is inside y=250–1450 (union ink ends at y=827). Side origin x=176. Generous margins from lamps, tableware and chair backs.

## Assets and crop

Source: `interior-dining-room-wide-01.jpg` (6000×4000), unused in published posts, Ali’s owner photo.

**Exact crop box (left, top, right, bottom) = (480, 672, 2352, 4000)** — 1872×3328, exact 9:16, LANCZOS to 1080×1920, then grade, then mild unsharp (radius 1.1, percent 70, threshold 2). No upscale, no stretch, no borders. Typography is drawn after the grade so letterforms stay sharp.

This is a tighter window than a full-height 2250×4000 crop, because a full-height 9:16 cannot fit between the two dancer plaques (usable clean width is roughly x 420–2380). Relative to the brief’s starting suggestion (480, 500, 2360, 3842), the window is shifted down and made exact 9:16: the plate-shelf rail stays intact, the messy thatch clip at the very top is dropped, and foreground chair legs are as complete as the source file allows.

**Excluded by crop (no retouch of dancers):**

- Far-left arched dancer plaque (right edge ≈ source x 410)
- Mid-wall arched dancer plaque (left edge ≈ source x 2430)
- “THAI” / dancer neon / “NARAK” wall typography (from ≈ x 3000)
- Green EXIT / running-man sign (≈ x 4800)
- Wall fans, AC units, fire plaques, and other shop signage on the right-hand wall
- Upper thatch / beam fragment (source y < 672)

The left / plate-wall side of this photo is clean once cropped this way. No clone or inpaint was required. Sensor-dust scan of the typography fields showed only natural wall texture and disc/shelf edges.

Not used: Tongcheng / TripAdvisor / OpenRice diner photos; `neon-sign-thai-narak-dancer-02`; `shopfront-entrance-03`; `interior-neon-sign-dining-area.jpg` (11-30 dinner hero); any previously used hero photo.

## Grade

`dlib.grade`: exposure=0.98, lift=6, contrast=0.26, sat=1.00, warm=1.18, vignette=0.10, grain=3.0, seed=5, gamma=1.03. Slightly warmer dinner / dusk (tungsten, inviting evening). Photographic and natural. Not Night Lacquer, not black-and-gold, not a heavy Instagram orange filter, not a colour-field overlay, not a honey-wood plank field, not a fade into a paper panel. No gold grade on type.

Distinct from 11-30 dinner’s grade and from 11-28 lunch’s green colour-field.

## Facts

On-screen copy, exact:

- Saturday,
- at the table.
- 周六晚市，来坐一坐
- DINNER 17:00–22:00 晚市   (en dash U+2013, verified in script and cmap)
- 地铁1号线 西门口站

Dinner hours 17:00–22:00 and Metro Line 1 Ximenkou only. No street address line (not required for this slot). No prices, menu inventions, services or awards. No caption was written (Stories have no caption field).

## PRC / 5 Dec caution

Extreme caution. No politics, maps, borders, flags, national or government symbols, Taiwan/HK/Tibet/Xinjiang references, religion, temples, Buddha, monks, royal imagery, sensitive dates, protest or news. No absolute superlatives. No Father’s Day, no family-day angle, no baby chairs, no royalty, no national symbols, no “today is special”, no holiday greeting, no “Dec 5” / 12-05 mention. The traditional dancer wall plaques are fully cropped out (not retouched). No AI label on the image.

## CJK

cmap check passed, TTC index=2 (Simplified):

- Noto Serif CJK SC Regular: 周六晚市，来坐一坐 (Chinese comma U+FF0C)
- Noto Sans CJK SC Regular: 晚市 and 地铁1号线 西门口站

Tight 1× and 2× crops of every Chinese line show real glyphs, no tofu.

## Specs

1080×1920, 9:16, RGB JPEG, quality 94, subsampling 0, optimize=True. Python 3 via `/workspace/tn-venv/bin/python`.

## Text inventory (ink bboxes, v2)

Union ink: `(176, 414, 536, 827)` — all inside y=250–1450 (and well above 1570).

| Line | Font / size | Text | ink bbox (x0,y0,x1,y1) | ink y-range |
|---|---|---|---|---|
| H1 | Instrument Serif Regular 58 | Saturday, | (178, 414, 361, 469) | 414–469 |
| H2 | Instrument Serif Italic 54 | at the table. | (176, 471, 396, 511) | 471–511 |
| CN | Noto Serif CJK SC Regular 28, index=2 | 周六晚市，来坐一坐 | (177, 774, 427, 805) | 774–805 |
| Hours EN | Space Grotesk Medium 16 | DINNER 17:00–22:00 | (176, 809, 329, 820) | 809–820 |
| Hours ZH | Noto Sans CJK SC Regular 16, index=2 | 晚市 | (341, 810, 372, 826) | 810–826 |
| Metro | Noto Sans CJK SC Regular 16, index=2 | 地铁1号线 西门口站 | (396, 810, 536, 827) | 810–827 |

Headline contrast on the mid-warm cream is about 3.1–3.7:1 after the v2 ink darkening; meta on the brighter cove band is about 3.9–4.5:1. Readable at Story size. “Saturday, / at the table.” still reads at a 216×384 thumbnail; hours/metro are intentionally quiet and are not thumbnail-critical.

## Self-critique vs last 6 (and 11-30 photo)

Contact sheet compared side by side:

1. 12-05 lunch — MOTION steam film, coral/amber broth, left Fraunces + IBM Plex Mono cream lockup
2. 12-03 lunch — PHOTOREAL generated plate, dark stone, centred Playfair + Manrope cream type
3. 12-02 dinner — GRAPHIC typographic ember vote, Unbounded + Nunito, charcoal + chili red
4. 12-02 lunch — PAINTERLY indigo gouache, Bricolage + Comfortaa, left cream type
5. 12-01 dinner — MOTION kinetic type, Space Grotesk + Great Vibes, deep botanical green
6. 12-01 lunch — GRAPHIC typographic poster, Bebas Neue + IBM Plex Mono, papaya field

Plus 11-30 dinner — full-bleed photo, `interior-neon-sign-dining-area.jpg`, Oswald + Manrope, cream type, neon dancer as logo in situ.

This piece is not a sibling of any of those. Different medium from the previous two and from all of the last 6. Different type pairing (Instrument Serif + Space Grotesk + Noto Serif/Sans CJK). Dark ink on a light wall, against a run of cream-on-dark lockups. No logo, against 11-30’s in-situ neon wordmark. Crop, subject, grade and typographic idea are all different from 11-30 (intimate set table + rattan-disc wall, not a wide neon-room establishing shot). No colour-field over the photo (unlike 11-28 lunch). Does not echo the unpublished 12-03 dinner draft (shopfront + Fraunces + IBM Plex Mono).

## Leftovers / reservations

- The large rattan pendant at the top-right is clipped through its body. A complete lamp would require entering the mid dancer plaque’s x-range; the crop stays in the clean zone.
- Foreground chair legs at the bottom-right are cut by the source photograph itself (the 4000 px bottom edge). The crop uses that edge so the cut is as close to the floor as the file allows, not mid-leg.
- A narrow sliver of the far-left place setting sits on the left frame edge.
- Small red table cards remain on the tables — not readable as type at Story size (same judgement as 11-30 dinner).
- Hours/metro at 16 px are quiet on a phone thumbnail; they are readable at Story size.

None of these read as errors at normal Story viewing size.

## Publish-ready

**Yes — v2 is publish-ready**, with the reservations above. The medium, crop, 5 Dec exclusions, copy, type pairing and layout meet the brief.

**Not published. No git push.**
