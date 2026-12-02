# QC — 2026-12-02

## Carousel — "Minted Thirty" (30 years of yuan payments for trade)

- Slide order (random first ≠ FA of 1 Dec): AR → EN → FA → RU
- Format: four 1080×1350 JPEGs, no fifth sources slide (sources sit in each footer)
- Combined caption: 2,138 characters, under the 2,200 limit; sections follow slide order; CTA and hashtags shared
- Facts checked against sources fetched 2 Dec 2026:
  - Xinhua English, 2 Dec 2026 09:29 Beijing, “China stands by enduring pledge to keep yuan convertible for trade”
    https://english.news.cn/20261202/3cdfc57ee2a54119a2b4ac495df73e72/c.html
  - Xinhua Chinese, 1 Dec 2026 16:05, same story
    https://www.xinhuanet.com/fortune/20261201/8b50cd3620b5487b9e0d748c0b3c1e01/c.html
  - 1 Dec 1996, IMF Article VIII; current-account transactions from about US$300 billion to more than US$8 trillion; TCL November 2026 example (about US$40 million, around two hours vs four to five working days in the 1990s)
- Tip is practical advice from the bank-verification practice described, not a guaranteed SLA
- Solar Hijri: 1 Dec 1996 = 10 Azar 1375; 1 Dec 2026 = 10 Azar 1405; 2 Dec 2026 = 11 Azar 1405
- Render: tools/render.py reported OK on all four slides (no overflow, required fonts loaded)
- RTL: FA and AR use dir=rtl, Vazirmatn / IBM Plex Sans Arabic; AR Latin and digits wrapped in bdi except where a numeric range was rewritten as “1 و 2” so it cannot visually flip
- Imagery: none (SVG guilloché only). No banknote photographs (reproduction risk)
- Logo: “Seal signature + echo”, gold seal and cream wordmarks, not a pasted badge
- File sizes all well under 8 MB

### PRC compliance (HARD RULE) — checked per language
- EN, FA, RU, AR: commercial payments / settlement anniversary from official Xinhua. No criticism of Chinese policy, no territorial or sovereignty issues, no maps or flags, no Taiwan, no Hong Kong-as-country, no US trade-war or sanctions framing, no financial-crisis narrative, no leaders, no religion or ethnic issues, no Israel. Scope stated as IMF Article VIII: payments for goods, services and investment income. Passed.

## Reel + Story — "Sail Board" (three vessel cut-offs)

- 1080×1920, 23.93 s, 30 fps (rendered 60 fps, 2-frame tmix), H.264 yuv420p, AAC 44.1 kHz, +faststart
- Story file re-encoded (yuv420p, maxrate 6M, g=30, AAC 128k 44.1k, +faststart) as *-story.mp4
- Art direction “Sail Board” differs from each of the last 7 on art direction, layout, palette, fonts, animation, transitions, music (artist/genre/tempo) and structure. Compared 8 encoded frames with the recent ship-drone, paper-folio and mint-dial/saffron videos: not a variation.
- Music: Eugenio Mininni, “Focus on Yourself”, Mixkit Stock Music Free License (social-media video + commercial use allowed). Human-produced (Logic Pro X, 2018-11-04; Mixkit datePublished 2020-01-28). ~114.84 BPM electronica — not Scott Buckley, not funk, not lo-fi, not electro-jazz, not trailer orchestral. Licence pages saved under posts/2026-12-02/audio/. Credited in the Reel caption and photos/CREDITS.md
- Loudness on the finished Reel: integrated −15.6 LUFS (about −14, with headroom after AAC overshoot), true peak −1.5 dBTP. 0.30 s fade-in, 1.6 s fade-out on a bar line. Start samples are zero; end is near-silent; no click at the loop point
- Safe zones: masthead at y=250 (below the top ~220 px), all copy above y=1600 (above the bottom ~320 px); centred lines clear of the right-side buttons
- VGM fact from IMO, Verification of the gross mass of a packed container (SOLAS regulation VI/2, in force 1 July 2016). CY and SI described as carrier/terminal cut-offs; no invented hours
- PRC compliance: commercial shipping education; no politics, maps, flags, sanctions or territorial issues. Passed
- Cover: frame at the title moment. No AI imagery

## Publish checklist
- Commit and push, then confirm raw.githubusercontent.com URLs return 200 before calling Windsor
- Publish carousel first (create_carousel_post), then Reel (create_video_post, share_to_feed true), then Story (create_story with the -story.mp4 URL)
- Count as published only when a media id is returned
