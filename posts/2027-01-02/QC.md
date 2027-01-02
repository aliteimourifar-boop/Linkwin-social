# QC Report — 2027-01-02

Overall: PASS — ready to publish.

- Topic (Shared FA/EN/WeChat/X): Pre-shipment quality inspection and AQL sampling under ISO 2859-1.
- Art direction: "QC Studio Dark-Room & Inspection Pass"; charcoal, white, amber and mint with square inspection panels. Distinct from 2027-01-01 "Royal Indigo & Burnished Copper on Crisp Porcelain".
- FA Carousel (@linkwinco_fa): PASS. Five slides, 1080×1350, Persian RTL, readable and without visible clipping.
- EN Carousel (@linkwinco_en): PASS. Five matching slides, 1080×1350, English, readable and without visible clipping.
- WeChat Moments EN: PASS. `wechat/wechat-moments-en.png`, 1080×1440, with English caption.
- X EN: PASS. `x/x-post-en.png`, 1600×900.
- Same-Day Sources: PASS. ISO, Asia Quality Focus, QIMA, ANSI Webstore and supporting sources checked on 2 January 2027 (۱۲ دی ۱۴۰۵); see `sources/SOURCES.md`.
- PRC Compliance (Hard Rule 15 Nov 2026): PASS. Strictly commercial, neutral and factual guidance on quality inspection before payment and early booking before Chinese New Year. No political, geopolitical or hostile framing. Stock media are illustrative and are not presented as LinkWin inspection records.

## Audio and video

Both Reels use Google AI Studio Gemini 3.8 Flash TTS (voice Orus), with Ahjay Stelino "Stylz" (Mixkit 102).

| File | Duration | Integrated loudness | True peak |
|---|---:|---:|---:|
| FA Reel | 34.87 s | -14.14 LUFS | -1.23 dBTP |
| EN Reel | 26.63 s | -14.05 LUFS | -1.89 dBTP |
| FA Story | 34.87 s | -14.14 LUFS | -1.23 dBTP |
| EN Story | 26.63 s | -14.05 LUFS | -1.89 dBTP |

- All four videos: PASS. 1080×1920, 30 fps, H.264 yuv420p, AAC 44.1 kHz stereo, fast start (moov before mdat).
- Stories: PASS. Video bitrate approximately 5 Mbps (FA 4.99 Mbps, EN 5.00 Mbps).
- Fixes before publishing:
  - Persian scene changes initially lagged behind the voiceover by up to about 1.4 seconds. Corrected Persian timings are saved in `reels/timing-fa.json`, aligned to the voiceover pauses, and the Persian Reel and Story were rebuilt. English scene changes match the English voiceover pauses.
  - Re-encoding the initial Persian Story audio raised its true peak to about -0.9 dBTP. Both Stories now copy the verified AAC audio from their Reels.
- Covers: PASS. FA and EN 1080×1920 JPG covers.

## Visual QC

- Visually inspected `reels/overlays/qc-{fa,en}-{early,mid,end}.jpg`: FA at 1.00, 18.15 and 32.75 s; EN at 1.00, 13.88 and 24.99 s.
- PASS. Cards and subtitles span x=162..918 (width 756 px, center x=540, equal 162 px margins), within y=300..1406, clear of the top 220 px, bottom caption zone and right-side icons.
- PASS. Official all-white #F6F3EC linkwin_mark at left 88 px, top 1478 px, seal height 50 px, 66% opacity, drop-shadow only.
- PASS. Sharp typography, correct Persian RTL and Latin URL rendering, no visible clipping.

## Captions

All four Instagram captions: PASS. Within 2,200 characters, plain text, no Markdown, no flag emojis, include linkwinco.com and same-day sources, and end with #LinkWinTrading.

| Caption | Characters | Hashtags |
|---|---:|---:|
| FA carousel | 1,621 | 6 |
| EN carousel | 1,515 | 6 |
| FA Reel | 887 | 5 |
| EN Reel | 822 | 5 |

Both Reel captions credit Mixkit footage and music. Both carousel captions credit Mixkit photos; the carousels contain no music. Additional credits are in `photos/CREDITS.md`.

## Viral Algorithm Playbook — 60-second audit

1. Clear in 2 seconds? PASS. FA and EN opening slides and Reel frames state the hook immediately: hold the 70% balance and inspect first. The carousels also show the 80-unit sample for a 1,000-unit order.
2. Worth saving or quoting? PASS. Reference Monograph with a six-row sampling table, critical/major/minor defect definitions and rejection counts, and a four-step pre-payment checklist. Timely reminder to book inspections before Chinese New Year on 6 February 2027.
3. Zero cheap bait? PASS. The content delivers the promised inspection guidance. Captions describe 30/70 payments as a common agreement, explain AQL, and tie withholding payment to agreed contract terms. No personal attacks or misleading claims.
4. Readable outside your bubble? PASS. Each language explains the practical sequence in plain terms, gives numerical examples, and invites buyers to save the guide and forward it to a purchasing colleague. Suitable for DM and purchasing group chats; the carousel tables and 26.6–34.9 second Reels support viewing time.
