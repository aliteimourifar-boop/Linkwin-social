# QC — 2026-11-30 LinkWin Instagram (carousel + Reel + Story)

## Topic
China–ASEAN FTA 3.0 Upgrade Protocol takes effect 1 December 2026. Official Xinhua, MOFCOM (16 Nov), CNR (30 Nov) and GACC Jan–Oct trade figures (via China News, 10 Nov). Commercial and neutral only.

## PRC compliance (HARD RULE)
- [x] EN: commercial, factual, no leaders, no maps, no flags, no US/EU contrast, no sanctions or trade-war framing.
- [x] FA: same; Solar Hijri date ۱۰ آذر ۱۴۰۵ for 1 Dec 2026; no political wording.
- [x] AR: same; Western digits; no political wording.
- [x] RU: same; typography (thin space before %, comma decimals).
- [x] Photo is a railway bridge in Jinghong, Yunnan (inside China), no border imagery, no maps, no flags.
- [x] Reel: certificate-of-origin literacy; does not imitate an official customs form; no flags/maps/leaders.
- [x] Israel, Taiwan, religion, ethnic issues, protests: not present.
- [x] Prefer official Chinese sources (Xinhua, MOFCOM, CNR, GACC).

## Carousel (1080x1350 JPEG, order EN → FA → AR → RU)
- [x] Facts on the image match sources fetched today.
- [x] Native copy; FA Persian digits and Hijri date; AR Western digits; RU typography.
- [x] RTL: FA/AR right-aligned, joined letters, Latin/digits in bdi where needed; render.py OK (no clipping).
- [x] Logo: seal signature + echo (copper seal, teal wordmarks), no box/tab; 100% crop crisp.
- [x] Design "Lancang Crossing" differs from 29 Nov Rate Split (sea-fog analyst), 28 Nov Fork Diagram (midnight indigo), 27 Nov Turquoise Caravan Ledger.
- [x] Photo credited in photos/CREDITS.md, on-image source line, and caption (Yumeto, CC BY-SA 4.0).
- [x] Combined caption 2197 characters (≤2200), 5 hashtags ending #LinkWinTrading, linkwinco.com included.
- [x] JPEGs 1080x1350, each under 8 MB (about 280–302 KB). First-slide language EN ≠ RU of 29 Nov.

## Reel + Story (1080x1920, 24.00 s, EN)
- [x] Art direction "Fibre Proof" differs from the last 7 on concept, layout, palette, fonts (Fraunces + IBM Plex Mono), animation, transitions, music and structure.
- [x] Music: Scott Buckley "With These Hands", CC BY 4.0, real human-produced recording; licence saved; credited in caption. Genre/artist/tempo differ from the last 7 (not funk, electro-jazz, lo-fi trip-hop, or trailer orchestral).
- [x] Audio: −14.1 LUFS integrated, true peak −1.1 dBTP; 0.35 s fade-in, 1.8 s fade-out; no click at the end.
- [x] 30 fps, H.264 yuv420p, no jitter/banding noticed on 8 extracted frames. Story re-encode ~5.2 Mbps, AAC 44.1 k, +faststart.
- [x] Safe zones respected (kicker y≈250, text clear of bottom ~320 px and right-side buttons).
- [x] End card: subtle integrated seal signature + linkwinco.com, styled to the folio concept.
- [x] Compared 8 frames with recent reels (Dial & Gate, Saffron Route, Glass Ledger): not a variation.

## Publish checklist
- [x] Commit + push (7fdd381); raw.githubusercontent.com URLs return 200.
- [x] Windsor: carousel 18148506694509654, Reel 18390795847226534 (share_to_feed true), Story 18082017137427131.
- [x] posted-log, design-log, video-log updated.
- [x] Monday analytics note in analytics/2026-W49.md.
