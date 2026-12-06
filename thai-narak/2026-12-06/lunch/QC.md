# QC — Thai Narak Instagram Story, 2026-12-06 lunch (v1)

Sunday 6 December 2026 lunch Story, Asia/Shanghai (CST), hours 11:00–15:00. Art direction **Lime Woodcut Bowl**. Painterly woodcut / linocut plate, typography composited after. **Not published. No git commit or push. No Windsor, GitHub, or social API. content-log.md not edited.**

## Deliverables

All under `/workspace/thai-narak-out/2026-12-06/lunch/`:

- Script: `story.py` (reproducible; builds the final JPEG from the typography-free plate)
- Final: `story-2026-12-06-lunch-v1.jpg` (1080×1920 RGB JPEG, quality 90, subsampling 0, optimize; 1,069,792 bytes)
- This note: `qc/QC.md`
- `work/plate-A-source.jpg` — typography-free composition A (720×1280)
- `work/plate-B-alt-unused.jpg` — unused composition B, kept in work/ only, no type
- `work/plate-1080x1920.jpg` — cropped, LANCZOS-upscaled plate without type
- `work/Oswald-500.ttf` — instanced Oswald Medium
- Official QC under `qc/`:
  - `full-1080x1920.jpg`, `plate-no-type.jpg`, `thumb-216x384.jpg`, `thumb-216x270.jpg`
  - `contact-sheet-last6.jpg` (last 6 published + this draft, labeled, newest first)
  - `safe-zone-guide.jpg`
  - Tight 1× / 2× CJK crops: `cjk-eye-*` (今日推荐), `cjk-dish-*` (青咖喱鸡), `cjk-hours-zh-*` (午市), plus tighter pads
  - 1× / 2× English crops: `en-headline-*`, `en-h1-*`, `en-h2-*`, `hours-*`

## Slot / concept

Sunday lunch recommendation. Exact copy only: “Green curry,” / “for Sunday.” / 今日推荐 / 青咖喱鸡 / LUNCH 11:00–15:00 午市. Typographic en-dash in the hours. No prices, no emoji, no logo, no address (hours only), no gold, no AI label on the image.

## Medium

**Painterly / fine art (woodcut / linocut).** Not an authentic photograph, not photoreal, not presented as a real Thai Narak dish, room, or staff. Original generated art, upscaled with LANCZOS.

The last several stills (12-02 lunch gouache, 12-03 photoreal, 12-05 lunch film) placed editorial type in the open upper field. This lockup is bottom-heavy, on the quieter hatched table, so that pattern is not repeated.

## Art direction

**Lime Woodcut Bowl** — composition A: large bowl upper, quieter hatched table below. The bowl is the hero. Typography is a quiet left-spine lockup in deep teak ink on the table. No logo, no gold, no cream-on-dark upper lockup, no box, card, capsule, or panel behind type.

## Logo treatment

**None.** No wordmark, dancer mark, seal, or Thai SELECT mark.

## Typefaces

| Role | Face | Weight / file | Size | Colour |
|---|---|---|---|---|
| “Green curry,” | DM Serif Display | Regular (`DMSerifDisplay-Regular.ttf`) | 74 | teak `#1C1810` `(28, 24, 16)` |
| “for Sunday.” only | DM Serif Display | Italic (`DMSerifDisplay-Italic.ttf`) | 62 | same |
| 今日推荐 | Noto Serif CJK SC | Regular, TTC index=2 | 32, tracking 5 | same |
| 青咖喱鸡 | Noto Serif CJK SC | Regular, TTC index=2 | 34 | same |
| Hours English | Oswald | Medium, instanced `wght=500` (`work/Oswald-500.ttf`) | 22, tracking 1.2 | quieter teak `(40, 36, 28)` |
| 午市 | Noto Sans CJK SC | Regular, TTC index=2 | 22 | same quieter teak |

Faint letterpress impression only (offset 1,2; blur 2.4; alpha 48). A very soft, almost invisible local warm dodge (16% of `(236, 220, 186)`, Gaussian blur 28) hugs the ink box so darker hatch strokes open slightly — not a box, pill, stroke, or bar. No gold type.

Layout: 今日推荐 sits in the open left table wedge beside the bowl. The English couplet starts just under the wooden bowl’s lowest point so “Green curry,” stays on the hatch, not on the bowl wall. 青咖喱鸡 follows; hours rest on the lighter hatch in the info zone. Left spine x=96. Italic “for Sunday.” is optically ink-left-aligned with “Green curry,” (the italic *f* has a negative left bearing).

## Assets and crop

Source plate A (typography-free, 720×1280 RGB):

`/cursor/stores/user/grok-bot/agents/cd81fcca-0380-4d70-a1d2-9bd9219327c5/assets/0505a6d129e7d3cf095f2d6caf131fe4c2e0e9da837dc9d2b91901b5a21460e5.jpg`

(also copied to `work/plate-A-source.jpg`).

**Exact crop box (left, top, right, bottom) = (13, 48, 706, 1280)** — 693×1232, exact 9:16 (`693 * 16 == 1232 * 9`), LANCZOS to 1080×1920 (scale ≈ 1.558), then mild unsharp (radius 1.1, percent 48, threshold 2). A little is taken off the top (steam curls are expendable) and a matching sliver from both sides so the window stays 9:16 and the table field is slightly more generous. The wooden bowl rim is not clipped. No borders, no stretch.

Composition B is copied to `work/plate-B-alt-unused.jpg` only. No type was composited on it.

## Text ink bbox and safe zone

Union ink bbox: **(96, 1188, 505, 1526)** (w=409, h=338).

| Line | Ink bbox | y |
|---|---|---|
| 今日推荐 | (96, 1188, 238, 1220) | 1188–1220 |
| Green curry, | (97, 1296, 505, 1366) | 1296–1366 |
| for Sunday. | (96, 1372, 410, 1432) | 1372–1432 |
| 青咖喱鸡 | (97, 1446, 231, 1479) | 1446–1479 |
| LUNCH 11:00–15:00 | (97, 1505, 283, 1523) | 1505–1523 |
| 午市 | (302, 1504, 344, 1526) | 1504–1526 |

Hard safe zone **PASS**: all ink is inside y=250–1570 (and clear of the side edges). Headline and 今日推荐 are inside the preferred main band (y ≤ 1450). Hours are in the 1450–1570 info zone, ending at y=1526.

**Note:** 青咖喱鸡 ends at y=1479, 29 px into the preferred main-typography floor (1450). This is deliberate: the English couplet had to start at y=1296 to clear the wooden bowl wall (the outer bowl hangs well below the curry surface). The hard 1570 limit is met. Hours use a typographic en dash (U+2013), not a hyphen.

## Cmap check

All asserted glyphs are present:

- Noto Serif CJK SC Regular, index=2: 今日推荐, 青咖喱鸡 — OK
- Noto Sans CJK SC Regular, index=2: 午市 — OK
- DM Serif Display Regular: Green curry, — OK
- DM Serif Display Italic: for Sunday. — OK
- Oswald variable (and the wght=500 instance): LUNCH 11:00–15:00 including U+2013 — OK

Tight 1× / 2× crops confirm correct Simplified Chinese forms (荐, 喱, 鸡, 午, 市). No tofu, no Traditional variants.

## Contrast / layout note

Mean type-to-background contrast on the hatch is healthy (headline ≈ 4.1–4.5:1, 今日推荐 / 青咖喱鸡 ≈ 4.3–4.5:1, hours ≈ 3.4–3.5:1). Worst-case ratios fall to about 2.1–2.5 where dark woodcut hatch strokes cross a letterform. A very soft local dodge and a faint letterpress impression were used instead of a box. The right end of “Green curry,” sits on mid-hatch at the edge of the bowl’s cast shadow, not on the bowl itself, and remains readable. No collision with the bowl wall.

File size is 1.07 MB: high-frequency hatch does not compress as tightly as a flatter graphic still. Quality 90 with 4:4:4 (subsampling 0) was kept so the type, especially CJK, stays sharp.

## Confirmations

- No logo
- No gold
- No prices
- No emoji
- No AI label on the image
- No address (hours only)
- No cream-on-dark upper lockup
- No collage, box, card, thick border, capsule, or background panel behind type
- PRC-safe subject: a stylised woodcut of green curry chicken and Sunday lunch hours. Not a real-restaurant photograph, not staff, not a political or sensitive subject.

## Contact sheet

Last 6 published, newest first, then this draft: 12-05 D photo, 12-05 L film, 12-03 L photoreal, 12-02 D graphic, 12-02 L gouache, 12-01 D motion, 12-06 L DRAFT.
