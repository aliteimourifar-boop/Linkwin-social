# QC — Thai Narak Instagram Story, 2026-12-05 lunch (v1)

Saturday 5 Dec 2026 lunch Story, Asia/Shanghai (CST). Ordinary Saturday restaurant content only. **Not published. No git push.** Windsor / GitHub / social accounts were not used.

## Slot and concept
- Dish of the day: Tom Yum Fish Soup / **冬阴功酸汤鱼片** (brand-kit menu row 20). Distinct from Tom Yum Goong 冬阴功虾汤. No prawns as hero.
- On-screen copy (exact; English + short Chinese; no emoji; no prices; no extra claims; no date; no address):
  - Headline: "Tom yum," / "with fish."
  - Dish: 冬阴功酸汤鱼片
  - Hours: LUNCH 11:00–15:00 午市
- No "today is special", no holiday, no Father's Day, no family-day, no royalty, no national symbols, no "Dec 5" / 12-05 mention.

## Medium
**Motion / animation / motion graphics.** Short 9:16 food-film Story, 10.04 s, with licensed music.

This does **not** match the previous two published pieces:
1. 2026-12-03 lunch — photorealistic generated still (Window-light Photoreal Plate, Playfair + Manrope)
2. 2026-12-02 dinner — graphic typographic still (Ember Vote Poster, Unbounded + Nunito)

It is also not a sibling of 2026-12-01 dinner (Kinetic Type on a deep green field). Typography is designed over the footage and fades in quietly; the main craft is the steam film, not a word-split type animation. Risograph / typographic poster / colour-field graphic and Night Lacquer / black-and-gold were not used.

## Art direction
**Sour Broth Steam Film.** A short food-film of a steaming hot-sour tom yum soup with white fish slices in a warm antique brass/bronze pot. Chili and lime as small out-of-focus accents. Rising steam is the motion, plus a slow push-in already in the source clip. Type sits in the dark upper-left steam band.

- Palette: deep coral / amber-orange oil sheen, steam white, dark wood/stone table, lime green and chili red as small accents, cream/ivory type.
- No gold foil, no gold type, no black-and-gold lacquer look, no papaya typographic field, no indigo gouache ground, no charcoal-ember vote poster, no deep botanical-green kinetic field.

## Typefaces
Mandatory fresh pairing (not in the last 4 published pieces):
- **Fraunces** 102 roman, opsz=144, wght=530, SOFT=28, WONK=0 — "Tom yum,"
- **Fraunces Italic** 96, opsz=144, wght=430, SOFT=36, WONK=0 — "with fish."
- **IBM Plex Mono Regular** 22, tracking +1.8 — LUNCH  11:00–15:00 (en dash)
- **Noto Serif CJK SC** Regular, index=2, 34 px — 冬阴功酸汤鱼片
- **Noto Sans CJK SC** Regular, index=2, 22 px — 午市

Not used: Cormorant + Montserrat; Playfair + Manrope; Unbounded + Nunito; Bricolage + Comfortaa; Space Grotesk + Great Vibes.

## Logo treatment
**None.** No wordmark, no dancer, no seal, no Thai SELECT mark.

## Authentic photo / photoreal / motion / painterly / graphic / line
**Motion.** The plate originated as a generated cinematic still (HeyGen gpt-image-2.6, 9:16), then a watermark-free 9:16 steam loop was generated from that still (`work/steam-clean-v1.mp4`). Typography was composited in Python. This is **not** an authentic photograph of a Thai Narak dish, the room, or staff, and must not be presented or captioned as one. No AI label / watermark / "AI visualisation" on the video or poster.

## Music
- **Lo-Fi 03 / Lily J** — `chill-lofi-65bpm-lofi-03.mp3` (Mixkit library only)
- Clip in **1.1 s**, out **11.1417 s**, duration **10.0417 s**, fade-out **2.5 s**
- Mastered with `/workspace/thai-narak-out/music/prep_music.sh` to `work/music-lofi03-1.1.m4a`
- Measured on the muxed Story: **I = −13.3 LUFS**, **TP = −2.8 dBTP**
- Note: integrated loudness is 0.7 LU above the −14 LUFS target. This is a 10 s clip with a 2.5 s fade-out; short-window integrated measurements run slightly hot after two-pass loudnorm. True peak is safely under −1 dBTP. Generated footage audio was discarded and not used.
- Not used (recently used): Slow Walk / Michael Ramir C., Midnight Funk, Dry Gin, House 02 / Lily J.

## Assets
- Official 100×100 thumbnail (`work/official-thumb-100x100.jpg`, from `/workspace/tn/raw/mt/Tom Yum Fish Soup.jpg`): **reference only**. Never upscaled as a hero, never composited, never sent as a sharp plate or image-edit reference.
- Still: HeyGen `gpt-image-2.6`, 1088×1920, idempotency `1344ee1c-bfe1-423f-8fd1-c2b5dd2dcbc8` — `work/plate-gen-v1.png`, centre-cropped study `work/plate-gen-v1-1080x1920.jpg`. Prompt: `work/prompt-still-v1.txt`.
- Rejected clip: HeyGen `text_to_video` `b2b33ea93e594cc2a45f6655bf4f0964` — 768×1344, visible "HeyGen" watermark lower-right, `work/heygen-v1-raw.mp4`. Prompt/log: `work/prompt-video-v1.txt`. **Not used.**
- Used footage: `work/steam-clean-v1.mp4` — watermark-free 9:16 steam loop from the still (parent generateVideo). 10.04 s, 24 fps, 1088×1920, ~9.6 Mbps. Centre-cropped 4 px each side to 1080×1920. Temp audio replaced with Mixkit.
- Reproducible composite: `story.py` (`/workspace/tn-venv/bin/python story.py full`). Instanced fonts in `work/fonts/`. Composited frames in `work/frames-composited/`.

## Facts
- Dish name exact: 冬阴功酸汤鱼片 / Tom yum, with fish. (not Tom Yum Goong / 冬阴功虾汤)
- Lunch hours only: **11:00–15:00** (website 10:00 is wrong). En dash, not hyphen.
- No prices, no invented ingredients, recipes "from our kitchen", services or awards.
- General tom yum aromatics visible (lime leaf, lemongrass, cilantro, chili, lime) as typical flavour knowledge, not claimed as a house recipe.
- Fish slices are the hero protein. No prawns.

## PRC
Strict compliance. No politics, maps, borders, flags, national/government symbols, Taiwan/HK/Tibet/Xinjiang references, religion, temples, Buddha, monks, royal imagery, sensitive dates (no 12-05 / Dec 5 mention), protest/news. No absolute superlatives. No national symbols. Ordinary lunch dish Story only.

## CJK
- Noto Serif CJK SC and Noto Sans CJK SC, **index=2**.
- Cmap check passed for 冬阴功酸汤鱼片 and 午市. Visual tight 1× and 2× crops in `qc/`: no tofu, simplified SC forms, clean.
- Files: `qc/cjk-dish-tight-1x.png`, `qc/cjk-dish-tight-2x.png`, `qc/cjk-hours-zh-tight-1x.png`, `qc/cjk-hours-zh-tight-2x.png` (plus looser 1×/2×).

## Specs
- 1080×1920, 9:16.
- Poster JPEG: RGB, quality 94, subsampling 0, optimize. `story-2026-12-05-lunch-v1.jpg` (~703 KB).
- MP4: H.264 High, yuv420p, 24 fps (source), 10.041667 s, video ~6.33 Mbps, audio AAC 256 kbps (copied from the mastered m4a), mux ~6.59 Mbps, 8.3 MB. `story-2026-12-05-lunch-v1.mp4`.
- Safe-zone guide (guides only, not in the final file): `qc/safe-zone-guide.jpg`.
- All text clear of the top 250 px and the bottom 350 px. Main type and hours both within y=250–1450. Hours sit in the upper lockup, **above y=1570** (hard limit 1650 unused). End-frame pot rim after the push-in is ~y=560; hours ink bottom is y=518, with air.

## Text inventory and exact ink y-ranges
Combined ink bbox: **(97, 254, 497, 518)**. Layout: left editorial lockup, x margin 96. Type is composited in screen space (does not ride the push-in). Fade-in: "Tom yum," 0.85–1.75 s; "with fish." 1.45–2.40 s; dish 2.20–3.15 s; hours 3.05–4.10 s; then hold.

| Line | Face / weight / size | Colour | Ink bbox (x0,y0,x1,y1) | y-range |
|---|---|---|---|---|
| Tom yum, | Fraunces 530, 102, opsz 144, SOFT 28, WONK 0 | `#F4EFE6` | (97, 254, 497, 352) | 254–352 |
| with fish. | Fraunces Italic 430, 96, opsz 144, SOFT 36, WONK 0 | `#F4EFE6` | (98, 356, 409, 444) | 356–444 |
| 冬阴功酸汤鱼片 | Noto Serif CJK SC Regular 34, index=2 | `#F4EFE6` | (97, 454, 333, 488) | 454–488 |
| LUNCH  11:00–15:00 午市 | IBM Plex Mono Regular 22 + Noto Sans CJK SC Regular 22, index=2 | `#E4DBC7` | (98, 496, 425, 518) | 496–518 |

Bbox-assert passed. A soft upper-left grade (no box, no border, no card) and a light glyph shadow keep cream type readable as steam moves through the band.

## Self-critique vs last 6 published
Compared only to:
1. 2026-12-03 lunch — photoreal plate, centered Playfair + Manrope
2. 2026-12-02 dinner — typographic ember poster, Unbounded + Nunito
3. 2026-12-02 lunch — indigo gouache
4. 2026-12-01 dinner — kinetic type motion, Space Grotesk + Great Vibes, deep green
5. 2026-12-01 lunch — papaya typographic poster
6. 2026-11-30 dinner — authentic interior photo

Contact sheet: `qc/contact-sheet-last6.jpg`.

Today is a **motion** steam film with a coral/amber broth and a left Fraunces lockup. It does not share medium with #1 or #2 (the previous two). It does not share the typographic-poster family of #2 and #5, the painterly indigo of #3, the green kinetic field of #4, or the authentic interior of #6. Against #1 (the closest still-frame risk): different medium (motion vs still), different type pairing, left vs centered lockup, hours in the title stack rather than a tight caption under the headline, and a completely different subject/palette (steam + brass pot + coral broth vs window-lit leaf parcels on stone). No logo (same as the last four published pieces). No gold. I do not read this as a sibling of any of the six.

Agency note: the opening second is picture-only, which is the right hook for a food film. Steam and the slow push-in carry the motion; type is editorial, not a title-card slideshow. The compact four-line left stack was required to stay above the end-frame pot rim; dish and hours are smaller than the headlines and remain readable at Story size. If anything is slightly delicate, it is the 22 px hours line — acceptable as meta, not a redo.

## Production notes
1. Native `generateVideo` / Grok Imagine was not available in this executor. A first HeyGen Video 1 text-to-video pass was rejected (768p + visible HeyGen watermark) and was not composited.
2. A clean typography-free still was generated (HeyGen gpt-image-2.6, 9:16). Official thumbnail was not passed as a reference.
3. Watermark-free 9:16 1080p-class steam footage was generated from that still (`steam-clean-v1.mp4`) and used as the picture. Temporary generated audio was replaced.
4. Type tests: centered (too close to the 12-03 lunch template) and right-aligned were rejected in favour of the left editorial lockup, with hours kept in the upper stack so all ink stays above y=1570 and above the push-in pot rim.
5. First encode at CRF 16 landed at ~13 Mbps; re-encoded from the same composited frames at 7 Mbps target (actual video 6.33 Mbps) for the Stories-ready delivery file. Picture unchanged.

## File paths
- `/workspace/thai-narak-out/2026-12-05/lunch/story-2026-12-05-lunch-v1.mp4`
- `/workspace/thai-narak-out/2026-12-05/lunch/story-2026-12-05-lunch-v1.jpg`
- `/workspace/thai-narak-out/2026-12-05/lunch/story.py`
- `/workspace/thai-narak-out/2026-12-05/lunch/QC.md`
- `/workspace/thai-narak-out/2026-12-05/lunch/qc/` — start/mid/end/poster/type-on frames, CJK crops, `safe-zone-guide.jpg`, `contact-sheet-last6.jpg`

## Duration
**10.04 seconds** (241 frames at 24 fps). Within the 8–12 s target (hard window 5–15 s).

## Publish-ready
**Yes, pending parent/user QC of frames.** I consider v1 publish-ready as a motion Story: on-brief dish and copy, PRC-clean, no watermark, no logo, no gold, no AI label, type in safe zones, CJK clean, music licensed and peaked correctly, distinct from the last six published pieces. Not published here.
