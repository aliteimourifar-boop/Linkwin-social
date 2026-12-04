# QC — 2026-12-04

## Carousel — "Yard Staff" (iron ore port inventory)

- Slide order (random first ≠ AR of 2 Dec; 3 Dec was skipped): RU → EN → FA → AR
- Format: four 1080×1350 JPEGs, no fifth sources slide (sources sit in each footer)
- Combined caption: 1,948 characters, under the 2,200 limit; sections follow slide order; CTA and hashtags shared
- Facts checked against sources fetched 4 Dec 2026:
  - SMM English, 4 Dec 2026 11:03 GMT+8, “Iron Ore Port Inventory and Port Pick-up Volume on December 4, 2026”, Liu Yongquan
    https://news.metal.com/newscontent/SI6GT5BZRGKYGDSXS6PKDTVX2AJ7MYWHAWDZHJA-iron-ore-port-inventory-and-port-pick-up-volume-on-december-4-2026
  - SMM English, 4 Dec 2026 17:36 GMT+8, daily review (same inventory and pick-up figures)
    https://news.metal.com/newscontent/4YSIEYEI4QZGKZYE5T636ROW6AQBHRK7N6HEXSA-smm-iron-ore-daily-review-ports-shift-to-inventory-buildup-of-261-million-mt-iron-ore-consolidates-at-highs
  - As of 4 December 2026: inventory at 35 main ports in China 156.06 million mt, up 2.61 million mt week on week; daily average port pick-up 2.995 million mt, down 30,000 mt. Arrivals of imported ore pulled back, but pick-up weakened in tandem, so stocks were still accumulating.
  - Same-day futures/spot figures in the daily review were fetched but not used on the slides, to keep the piece to inventory and pick-up and avoid price-outlook language.
- Tip is a practical reading of those same flows, not a forecast.
- Solar Hijri: 4 Dec 2026 = 13 Azar 1405.
- Render: tools/render.py reported OK on all four slides (no overflow, required fonts loaded)
- RTL: FA and AR use dir=rtl, Vazirmatn / IBM Plex Sans Arabic; AR Latin licence string isolated with dir=ltr; Latin/digits in the deck wrapped in bdi
- Imagery: photos/sishen-mine-stockyard-2008.jpg (Graeme Williams, CC BY-SA 2.0), credited on-slide as illustrative (Sishen Mine, South Africa — not a Chinese port)
- Logo: “Seal signature + echo”, seal red + chalk wordmarks, not a pasted badge
- File sizes all well under 8 MB
- Design differs from 2 Dec “Minted Thirty” (dark guilloché certificate), 1 Dec “Ember Docket” (warm slag docket) and 30 Nov “Lancang Crossing” (mid-light photo folio)

### PRC compliance (HARD RULE) — checked per language
- EN, FA, RU, AR: commercial commodity inventory from recognised trade press (SMM). No criticism of Chinese policy, no territorial or sovereignty issues, no maps or flags, no Taiwan, no Hong Kong-as-country, no sanctions or trade-war framing, no leaders, no religion or ethnic issues, no Israel, no price forecasts or “policy stimulus” language. Photo clearly credited as illustrative and not as one of the 35 Chinese ports. Passed.

## Reel + Story — "Six Marks" (draft survey)

- 1080×1920, 23.40 s, 30 fps (rendered 60 fps, 2-frame tmix), H.264 yuv420p, AAC 44.1 kHz, +faststart
- Story file re-encoded (yuv420p, maxrate 6M, g=30, AAC 128k 44.1k, +faststart) as *-story.mp4
- Art direction “Six Marks” differs from each of the last 7 on art direction, layout, palette, fonts, animation, transitions, music (artist/genre/tempo) and structure. Compared encoded frames with Sail Board (split-flap), the ship-drone reel, and Fibre Proof (paper folio): not a variation.
- Music: Lily J, “New Bass 01”, Mixkit Stock Music Free License (social-media video + commercial use allowed). Human-produced Mixkit artist recording, 320 kbps stereo. ~123.05 BPM underscore — not Eugenio Mininni electronica, not Scott Buckley, not Alejandro Magaña funk, not lo-fi, not electro-jazz, not trailer orchestral. Licence page saved under posts/2026-12-04/audio/. Credited in the Reel caption and photos/CREDITS.md
- Loudness on the finished Reel: integrated −14.8 LUFS (about −14, with headroom after AAC), true peak −1.14 dBTP. 0.30 s fade-in, 1.6 s fade-out on the last bar, start at 7.221 s (energy lift). Start and end are low-level; no click at the loop point
- Safe zones: hook/title/formula/tip type sit below the top ~220 px and above the bottom ~320 px; copy is centred, clear of the right-side buttons
- Facts from UK P&I Club, Carefully to Carry Consolidated Edition 2023, Chapter 16 (Draught Surveys): six marks (forward, amidships, aft, both sides); cargo as the difference in net displacements after changeable ballast, fuel and fresh water; corrections for trim, water density, hog and sag; do not use the remote draught gauge. No invented accuracy percentages.
- PRC compliance: commercial shipping education; no politics, maps, flags, sanctions or territorial issues. Passed
- Cover: frame at the title moment. Photo: Bahnfrend, Alpha Millennium departing Port Hedland, 2012, CC BY-SA 3.0. No AI imagery

## Publish checklist
- Commit and push, then confirm raw.githubusercontent.com URLs return 200 before calling Windsor
- Publish carousel first (create_carousel_post), then Reel (create_video_post, share_to_feed true), then Story (create_story with the -story.mp4 URL)
- Count as published only when a media id is returned
