# QC — Thai Narak Instagram Story, 2026-12-01 dinner (v2)

Tuesday 1 Dec 2026 dinner Story, Asia/Shanghai. Kinetic Type motion piece —
lime-leaf cooking tip (general Thai cooking knowledge, not “our recipe”).
**v2 motion revision.** Agency QC failed the MOTION of v1, not the still design.
One revision only. Not published. No git push. Windsor / GitHub / social accounts
not touched. content-log.md not edited.

## Deliverables

- Script: `/workspace/thai-narak-out/2026-12-01/dinner/story.py`
- Master movie: `/workspace/thai-narak-out/2026-12-01/dinner/story-2026-12-01-dinner-v2.mp4`
- Stories publish candidate (5–6 Mbps): `/workspace/thai-narak-out/2026-12-01/dinner/story-2026-12-01-dinner-v2-story.mp4`
- Poster / hero frame: `/workspace/thai-narak-out/2026-12-01/dinner/story-2026-12-01-dinner-v2.jpg`
- This note: `/workspace/thai-narak-out/2026-12-01/dinner/QC.md`
- QC folder `/workspace/thai-narak-out/2026-12-01/dinner/qc/`: review frames (hook, tear-whole, tear-mid, tear-torn, chinese, hours, end), CJK crops, contact sheet
- v1 kept: `story-2026-12-01-dinner-v1.mp4` / `.jpg`; script backup in `work/story-v1.py`

## Medium and art direction

- Medium: **motion** / animation / motion graphics. Not a still, not a Ken Burns still,
  not a typographic poster with a slight zoom, not an authentic photo.
- Art direction: Kinetic Type (design-system.md §9.2 #7). Type *is* the image.
  Space Grotesk lockup “LIME LEAF:” lands on the opening downbeat with a readable
  settle; the Great Vibes word “tear” is held whole long enough to read, then
  physically splits with the leaf; a stylized hourglass double lime leaf eases
  apart along the midrib; oil-gland dots burst from the seam and drift;
  “don’t slice.” is the rejected action (lime strikethrough on “slice”); Chinese line
  then hours.
- Main visual = motion. No logo. No gold. No foil. No Night Lacquer.
- The leaf is illustrated / vector only — never presented as a photograph of a leaf,
  dish, room, or staff.

## Medium variety vs the last 6 published Stories

1. 12-01 lunch — graphic typographic STILL, papaya #EA6218, Bebas Neue + IBM Plex Mono.
2. 11-30 dinner — authentic photo, full-bleed interior, Oswald + Manrope.
3. 11-30 lunch — botanical line illustration on ivory, Instrument Serif + Manrope.
4. 11-29 dinner — teal screen-print coconut.
5. 11-29 lunch — pastel illustrated plate.
6. 11-28 dinner — risograph family table.

This piece is a deep botanical-green kinetic type *video*. Different medium (motion),
different palette (deep leaf green + palomino cream + electric lime), different type
pairing (Space Grotesk + Great Vibes + Noto Sans CJK SC). It does not read as a sibling
of today’s papaya typographic still, nor of the ivory botanical plate (this leaf is a
filled graphic on a dark field, torn in motion, with type as the hero — not a field-guide
line drawing on paper).

## Palette

- Field: deep botanical green `#16301C` with a soft `#1B3A22` lift (not near-black, not gold)
- Cream / palomino type: `#F3EFE4`
- Electric accent lime: `#C4E05A` (the word “tear”, oil glands, strikethrough)
- Leaf body: `#356240` / `#3D6B4F` (family of the brief’s `#2F5A3A` / `#3D6B4F`, slightly
  lifted so the leaf reads on a phone)
- No papaya, no ivory paper, no teal/terracotta, no gold.

## Typefaces

- Space Grotesk 600, 92 / tracking +6 — “LIME LEAF:”
- Great Vibes Regular, 460 — “tear” (kinetic hero; splits with the leaf)
- Space Grotesk 400, 54 — “don’t slice.”
- Noto Sans CJK SC Regular, TTC index=2, 46 — 柠檬叶撕开，香气才来
- Space Grotesk 500, 24 / tracking +1.2 + Noto Sans CJK SC Regular 24 — DINNER 17:00–22:00 晚市
- Not used: Bebas, Oswald, Instrument Serif, Manrope, Cormorant, Montserrat.

## Logo

None.

## Copy / facts

Exact plan wording (English casing styled for the Kinetic Type lockup):
“LIME LEAF:” / “tear” / “don’t slice.” · 柠檬叶撕开，香气才来 · DINNER 17:00–22:00 晚市.
The tip is general Thai cooking knowledge: tearing a lime leaf ruptures the oil glands
and releases the aroma; slicing does not do this as well. Not claimed as “our recipe”
or “from our kitchen.” Dinner hours 17:00–22:00 (the website’s 10:00 figure is wrong
and is not used). No address on this piece (it did not fit as cleanly as a small info
line under the hours). No prices, no menu inventions, no awards, no superlatives
(no best / No.1 / 最 / 第一), no emoji on the artwork.

## PRC compliance

Food-focused cultural tip only. No politics, maps, borders, flags, national or
government symbols, no Taiwan / Hong Kong / Tibet / Xinjiang references, no religion,
no royal imagery, no sensitive dates, no protest or news. No advertising superlatives.
No temple, Buddha, Garuda, or national-colour flag compositions. Pass.

## Text y-ranges (ink bounding boxes, 1080 space, poster frame)

Asserted in `story.py` across sampled frames. All text is clear of y 0–249 and of the
bottom 350 px (y ≥ 1570). Main typography within 250–1450; only the small hours line
sits in 1450–1570, and its ink bottom is ≤ 1570.

| Line | Face / size | Ink bbox (x0,y0,x1,y1) | y-range |
|---|---|---|---|
| LIME LEAF: | — | (286, 290, 794, 356)  y=290–356 | 290–356 |
| tear | — | (285, 655, 830, 908)  y=655–908 | 655–908 |
| don’t slice. | — | (394, 1098, 689, 1138)  y=1098–1138 | 1098–1138 |
| 柠檬叶撕开，香气才来 | — | (311, 1236, 769, 1281)  y=1236–1281 | 1236–1281 |
| DINNER 17:00–22:00 晚市 | — | (373, 1518, 706, 1543)  y=1518–1543 | 1518–1543 |

## CJK

- cmap check (Noto Sans CJK SC, index=2) on 柠檬叶撕开，香气才来 and 晚市: PASS
- Visual crops (1× and 2× nearest) in the QC folder: no tofu observed on the poster or
  review frames.

## Video specs

- Resolution: 1080×1920 (target 1080×1920)
- Duration: 10.533 s (target 8–12 s; designed 10.533 s, 316 frames at 30 fps)
- Master `story-2026-12-01-dinner-v2.mp4`: h264 profile High pix_fmt yuv420p, CRF 18 / maxrate 12M, bit_rate 12654593
- Audio codec: aac 48000 Hz, 2 ch, bit_rate 268084
- Container: MP4, H.264 + AAC 256k / 48 kHz, +faststart, avc1 tag.
- Stories candidate `story-2026-12-01-dinner-v2-story.mp4`: libx264 yuv420p, -b:v 5M -maxrate 6M -bufsize 10M -g 30, bit_rate 5082983; AAC 48000 Hz, bit_rate 268084, +faststart.
- The Stories file is the publish candidate (v1 was ~8.5 Mbps; IG Stories have failed on high-bitrate files).

## Music

- Track: `chill-lofi-91bpm-slow-walk.mp3` — Slow Walk / Michael Ramir C.
- Licence: Mixkit Stock Music Free License; no attribution required.
- Best use in LIBRARY.md: recipes, tips, ingredient facts. Unused in recent Reels.
- Clip: 20.7 s – 31.233 s of the source (duration 10.533 s).
- Fade-out: 2.2 s, so the music does not end before the picture.
- Mastered with `prep_music.sh` to −14 LUFS, true peak ≤ −1 dBTP.
- Measured on the muxed master (ffmpeg ebur128=peak=true): **I = -14.0 LUFS**, **TP = -2.2 dBTP**.
- Measured on the Stories candidate: **I = -14.0 LUFS**, **TP = -2.2 dBTP** (audio is a copy of the same m4a, so loudness should match).
- prep_music log: `I=-14.0 LUFS  TruePeak=-2.2 dBTP  -> /workspace/thai-narak-out/2026-12-01/dinner/work/music-20.7.m4a`
- Music is never synthesized. Same cut as v1: Slow Walk from 20.7 s.

## v2 motion changes (what failed in v1, what changed)

Verified by watching the v1 mp4, not just stills:

1. **Whole-word “tear” hold.** v1 entered at t=0.48 and ripped at t=0.659 — about 5 frames,
   and the word was composited from pre-split halves, so it often read as already cut into
   “te” / “ar”. v2 pastes the *intact* Great Vibes glyph from the moment it lands until the
   punch. It enters at t=0.42 s (as “LIME LEAF:” finishes settling) and holds
   whole until beat 2, t=1.319 s. Measured: **27 frames, 0.900 s**
   (frames 13–39). Target ≥0.50 s, ideally a beat.
2. **Real tear interpolation.** v1 used ease_out_back over a 1.10 s window, which did most of
   the travel in ~0.18 s and jumped from a hairline to a wide gap in a single frame. v2 rips
   over **0.85 s** (26 frames) with a mixed ease-out / ease-in-out
   cubic, snapping the *start* to beat 2 and easing the opening. Leaf halves move apart along
   the midrib every frame. Max waist-gap jump: **10.63 px** at frame
   53 (limit 12 px). Torn ragged edges are preserved.
3. **Word stays readable as “tear”.** v1 WORD_GAP was 62 px + 6.2° rotation, which orphaned
   “te” / “ar”. v2 uses 30 px + 2.8°, so the script splits with the leaf but still reads as
   one word when fully torn.
4. **Oil-gland BURST.** v1 only had slow upward drift (46 modest particles, staggered 0–0.16 s).
   v2 fires a tight punch burst (88 particles + 22 larger short-lived sparks, birth window
   0–0.05 s, higher speed) from the seam at the rip, then they drag into drift. Late motes
   keep rising from the open gap through the hold.
5. **Readable type entrances.** v1 “LIME LEAF:” used ease_out_expo at 12% overshoot and settled
   in 2–3 frames (invisible). “don’t slice.” popped; the 3 px strikethrough was already drawn
   or too thin after encode. v2: headline is on from frame 0 at 22% scale + 18 px y-overshoot,
   settling with ease_out_cubic over 0.50 s (asserted inside the top safe zone). “don’t slice.”
   eases in over 0.50 s after the tear; a 6 px lime rule *draws* through “slice.” over 0.45 s
   on beat 5, after the line has been readable.
6. **Living hold, not a frozen poster.** After ~0:05 v1 was a still with a few drifting dots.
   v2 keeps a tiny rest (≈2.4 px / 0.32°) on the torn halves, residual burst drift, late motes
   from the seam, ambient dots, and grain, through to the last frame. Hours land later
   (beat 9, t=5.93 s) so typography is still arriving in the second half.

## Hook / motion notes

- No silent intro and no slow fade-in of a title card. Frame 0 already has the deep green
  field, a hairline-cracked leaf, drifting ambient oil dots, and “LIME LEAF:” at a *visible*
  scale + y overshoot that settles over 0.50 s.
- The word “tear” enters whole at t=0.42 s (hook inside the first second) and is
  held readable until the punch at t=1.319 s (beat 2). Then leaf and word ease apart
  together over 0.85 s, with the oil-gland burst on the punch.
- Subsequent type (don’t slice / strikethrough / Chinese / hours) is scored to later beats.
- Hold is alive: grain, residual particle drift, late motes, tiny rest on the torn halves.
  Not a frozen poster under a slow zoom.

## Design critique

What works: the hourglass leaf is immediately readable as a lime leaf and the midrib tear
is the idea, not a decoration. Putting the Great Vibes “tear” on that seam — and letting
the script itself split — makes the tip typographic, not only visual. Deep green + cream
+ electric lime is high contrast and clearly not the papaya still, the ivory botanical,
or Night Lacquer. “don’t slice.” as a quieter Space Grotesk line with a lime strike on
“slice” is the right hierarchy. Motion is beat-cut, not Ken Burns.

Remaining risk vs the last 6: a paused mid-hold frame still contains a stylized leaf, so
a very quick scroll past a still thumbnail could vaguely recall “an illustrated botanical”
(11-30 lunch) — but the field, colour, type, and the ripped script word are all different,
and the published piece is a video. The first frame is a title slam on a cracked leaf,
not a finished poster, which should keep it from reading as today’s typographic still.

## v2 self-critique

The idea is now timed so a viewer can actually read “tear” before it rips, and the leaf
opening is a real interpolation rather than a cut. Residual rest + late motes should stop
the second half reading as a slideshow. Remaining risks: the 30 px script gap is a judgement
call — wide enough to feel torn, tight enough to stay one word; if it still reads shy, a
couple of extra pixels would be the next knob, not another rewrite of the idea. The burst
is much stronger than v1, but on a dark green field lime dots can still feel polite on a
phone; the sparks at the punch are there to make the hit unmistakable. Headline overshoot
was intentionally capped so the first frame stays inside the top safe zone.

## Checks

- CJK cmap: PASS
- CJK visual crops: see qc/cjk-*.png
- Text safe-zone asserts: PASS (sampled frames + poster)
- Loudness (master): I=-14.0 LUFS, TP=-2.2 dBTP (targets I≈−14, TP≤−1)
- Loudness (Stories candidate): I=-14.0 LUFS, TP=-2.2 dBTP
- Whole-word “tear” hold: 27 frames / 0.900s (PASS ≥0.50s)
- Tear interpolation: 26 frames / 0.867s (PASS 0.6–1.0s)
- Max leaf-gap jump: 10.63px at frame 53 (PASS ≤12px)
- Logo: none
- Word not used on screen, in filenames, or in this QC note: the deprecated common English name for this leaf.

