# QC — 2026-12-06

## Carousel — "Pier Plate" (China’s “on-time, lower-cost” shipping route map is now public)

- Slide order (random first from {EN, RU, AR} after yesterday FA): RU → EN → AR → FA. Logged in `/tmp/2026-12-06-lang-order.txt` (SystemRandom). 4 Dec also started RU; the rule is versus yesterday only.
- Format: five 1080×1350 JPEGs (four language slides + sources/CTA), all well under 8 MB (about 308–374 KB)
- Combined caption: 2,168 characters, under the 2,200 limit; native sections follow slide order (RU 499, EN 479, AR 473, FA 477), then shared CTA, source line and hashtags (tail 220). Labels are EN/FA/RU/AR, no flag emojis, no markdown.
- Hashtags (5, ending #LinkWinTrading): #SeaFreight #ContainerShipping #NingboZhoushan #MaritimeLogistics #LinkWinTrading
- Facts re-checked against the primary Xinhua report fetched 6 Dec 2026 (Asia/Shanghai):
  - https://www.news.cn/20261204/88815e6d84804621a9a1d26428546972/c.html
  - also https://www.xinhuanet.com/20261204/88815e6d84804621a9a1d26428546972/c.html
  - At the 2nd China–ASEAN trunk-line container vessel traffic-organization integration seminar in Ningbo, a “准点降本” (punctuality and cost-reduction) route panorama map was officially released.
  - Under a green and digital shipping-corridor MoU framework, Zhejiang MSA and Singapore’s MPA established a ship-voyage information-sharing mechanism.
  - The container-shipping punctuality and cost-reduction plan began as a pilot at Ningbo-Zhoushan in December 2023. Tighter schedule control, better ship–port hook-up and multi-party coordination cut waiting time at berth and shorten cargo turnover.
  - Coverage now: 24 ports at home and abroad, 36 shipping companies, 143 routes, 792 vessels.
  - The panorama map brings port production and liner-schedule / berthing data from port, carrier and maritime systems into “one map”, publicly queryable via the 海事通 app.
  - Voyage-info sharing lets arrival/departure forecasts and berth plans be shared across the border so parties can organise operations in advance.
- Editorial: leads with the useful shipper facts (public one-map of 143 routes / 24 ports / 792 ships, and berth-plan sharing with Singapore). The seminar is context only, not a China–ASEAN FTA story (that was 30 Nov). Does not overclaim: covers 143 routes, not every service. Tip: if you ship on a loop in the programme, check the public map or your forwarder for the actual berth plan.
- MAP SAFETY: no geographic or political map of Asia or sea lanes is drawn. The “one map” is represented as a public index of counts on a berth-notice plate over a licensed terminal photograph. Sources slide states this explicitly.
- Imagery: photos/beilun-phase4-dock-2015.jpg — Siyuwj, “Phase 4 Dock of Beilun Port, 2015-04-11 01.jpg”, CC BY-SA 4.0, Wikimedia Commons. https://commons.wikimedia.org/wiki/File:Phase_4_Dock_of_Beilun_Port,_2015-04-11_01.jpg. Resized 5472×3648 → 3000×2000. Not a reuse of photos/ningbo-zhenhai-port-dusk.jpg (20 Nov). No AI photos. Credited on-slide, in the caption and in photos/CREDITS.md.
- Solar Hijri: 4 Dec 2026 (Xinhua date) = ۱۳ آذر ۱۴۰۵; today 6 Dec 2026 = ۱۵ آذر ۱۴۰۵ (used as the FA slide date). Persian digits and ZWNJ in the FA caption (8 ZWNJ; 17 Persian digits; no ASCII digits in the FA section).
- RU: date 6 декабря 2026 / source 4 декабря 2026; noun forms 24 порта, 36 судоходных компаний, 143 маршрута, 792 судна.
- AR: IBM Plex Sans Arabic, Western digits, Latin/digits in `<bdi>`, no letter-spacing on Arabic script. RTL confirmed (خريطة starts on the right).
- FA: Vazirmatn, no letter-spacing, RTL confirmed (نقشهٔ starts on the right).
- Render: tools/render.py, 1080×1350 JPEG, no clipping after the plate was compacted so the berthed ship remains visible between the crane groups.
- Logo: tools/linkwin_mark.py “Seal signature + echo”, seal red #AC3E33, not a pasted badge or white box. Mirrored lockup on RTL slides.
- Design concept “Pier Plate”: bolted limestone berth-notice over a full-bleed Beilun photo. Palette limestone #E6DCCB, ink #1A1612, bronze #7A4E2C, chalk #F3EEE4, mute #5C564E, rivet #8F7349, seal #AC3E33. Type: Space Grotesk 700 + IBM Plex Sans (EN), IBM Plex Sans 700 + Golos Text (RU), Vazirmatn (FA), IBM Plex Sans Arabic (AR). Distinct from 5 Dec “Open Reach” (pale horizon editorial), 4 Dec “Yard Staff” (mid-dark coke/rust stockyard), 2 Dec “Minted Thirty” (guilloché mint-certificate). Does not revive “Harbour Chart” (10 Nov cobalt nautical chart).
- ZIM / ZX3 / Israel content was not used.

### PRC compliance (HARD RULE) — checked per language
- EN: Commercial, neutral restatement of a Xinhua report on a public route-panorama map and voyage-info sharing. No criticism of Chinese government or policy, no territorial or sovereignty issues, no Taiwan, no Hong Kong-as-country, no maps that differ from China’s official position, no sanctions or trade-war framing, no leaders, religion or ethnic issues, no Israel. Passed.
- FA: Same facts in natural Persian business prose. No political or territorial language, no Israel, no flags. Solar Hijri dates only. Passed.
- RU: Same facts in Russian business prose. Neutral commercial wording. No political or territorial language, no flags. Passed.
- AR: Same facts in Arabic business prose. Western digits, no political or territorial language, no Israel, no flags. Passed.

## Reel + Story — "Surrender Desk" (original B/L vs telex release vs sea waybill)

- Subject (different from the carousel): “Original bill of lading vs telex release vs sea waybill — how the cargo is actually released.” Educational how-it-works for traders. English only.
- Art direction “Surrender Desk”: tabletop shipping-agency desk film. Real oak-desk photograph with composited documents that travel, fan, receive a rubber stamp, take a telex instruction slip, then yield to a sea waybill and an end plate. Not a typographic grid, not primitive geometric or clip-art animation, not cinematic still plates with Ken Burns. Compared QC frames with 5 Dec Harbour Wayfinding (graphite typographic signage), 4 Dec Six Marks (coal typographic plate / draught ladders), 2 Dec Sail Board (dark split-flap board) and today’s ship-deck v2 one-off (live deck footage): not a variation of any of them.
- 1080×1920, about 24.24 s (15–30 s), 30 fps (rendered 60 fps, 2-frame tmix), H.264 yuv420p High, AAC 44.1 kHz stereo, +faststart (moov before mdat). Story re-encoded yuv420p, about 5 Mbps / maxrate 6M / bufsize 10M, g=30, AAC 128k 44.1 kHz, +faststart, as *-story.mp4.
- Hook in the first second: the question “How is the cargo actually released?” with an ORIGINAL stamp falling onto a bill of lading already on the desk.
- On-screen typography is new (Newsreader + Source Sans 3). Does not repeat the retired 1 Dec lines “LinkWin ships your cargo / from anywhere in China” and “To any destination / worldwide,” nor the 6 Dec v2 lines “Sea freight from China / to destinations worldwide” and “Containers, door to door. / Handled by LinkWin.” End card: “Documents, handled with the cargo.” + linkwinco.com. No VO subtitles. Caption windows have 0.25–0.30 s gaps, no overlapping captions.
- Safe zones: captions sit at top 280 px (cream type measured from y 310), below the ~220 px Instagram chrome and the y≈262 guideline, and well above the bottom ~320 px (y 1600). Right-side button column is clear (`right: 160px` on captions).
- Logo: official signature from tools/linkwin_mark.py only. All-white highlighted mark: seal and wordmark both #F6F3EC, 66% opacity, drop-shadow only, no red seal and no red glow. 1 December lower-left grid: left 88 px, top 1478 px, `--lw-sig-h:50px`. Fades in 1.0–2.2 s. Measured pale-logo bbox after fade: L≈90 T≈1479, seal-plus-wordmark height ≈64 px including shadow, bottom ≈1542, clear of the caption zone. No mark under the account name / “Original audio” UI.
- Music: Diego Nava, “Swing is the Answer”, Mixkit Stock Music Free License, https://assets.mixkit.co/music/526/526.mp3, catalogue https://mixkit.co/free-stock-music/jazz/, licence https://mixkit.co/license/#musicFree (commercial social-media video use allowed; attribution not required, credited anyway). Human-produced Mixkit artist recording, datePublished 2020-01-28. Up-tempo swing jazz, felt ~89.105 BPM (librosa eighth-pulses 178.21). Segment from 0.035 s, 9 bars ≈ 24.24 s, 0.30 s fade-in, 1.6 s fade-out. Distinct from the last 7 and from today’s one-offs (not Michael Ramir C. “Close Up”, not Scott Buckley “Race The Sun” / “Vanguard” / “With These Hands” / “Chronicle” / “Origami”, not Andrew Ev “Vastness”, not Lily J “New Bass 01”, not Eugenio Mininni “Focus on Yourself”, not Alejandro Magaña “See Line Funk”, not Ketsa “Black Screen”). Licence page saved at posts/2026-12-06/audio/mixkit-license.html. Credited in the Reel caption and photos/CREDITS.md.
- Loudness on the finished Reel (measured on the muxed file): integrated −14.09 LUFS, true peak −4.75 dBTP (under −1 dBTP; no clipping). Two-pass loudnorm I=-14 TP=-1.0 with a 0.30 s fade-in and 1.6 s fade-out. Start is faded; end is faded to near silence; no click at the loop point. (The first-pass print_format JSON reported a predicted −13.13 / −2.26; the finished file is the measurement above.)
- Facts, fetched 6 Dec 2026, not invented:
  - ITIC, “Guidelines for the Release of Cargoes” (original B/L usually a set of three originals; cargo released against surrender of an original, properly endorsed if an order bill).
  - TT Club, TT Talk, “Telex release by email”, 2 July 2009 (Peregrine Storrs-Fox): telex release is a process, not a new document; it always concerns bills of lading, never sea waybills; the full set of originals is surrendered, usually at origin, and the destination agent is instructed to release without collecting a paper bill.
  - CMI Uniform Rules for Sea Waybills, Rule 7: the carrier delivers to the named consignee on proper identification; a sea waybill is not a document of title; no original is surrendered.
- Imagery: photos/reel-oak-desk-warby.jpg — William Warby, Oak Texture, CC BY 2.0, https://commons.wikimedia.org/wiki/File:Oak_Texture_-_5106733699_c1d5b0df29_b.jpg, graded darker/contrasty, resized 3000×2250. Documents and stamps are typographic props, not photographs passed off as real bills. No AI-generated imagery.
- Stamp placement QC: the first full render landed the ORIGINAL ring on the Consignee / “To order” field (dirty overlap). Fixed before publish: smaller 152 px stamp, lower-right corner of Original 1, transform-locked to that bill so it travels with the fan/stack; SURRENDERED is a diagonal rectangular stamp across the lower band, not over the title or “To order”. Hook frames show the stamp clearly in the air in the first second, then a clean strike.
- Cover: title-beat frame (about bar 1 + 0.8 s), 1080×1920 JPEG.
- Reel caption: 1,196 characters, under 2,200. Credits ITIC, TT Club, CMI Rule 7, the desk photo and the music track.

### PRC compliance (HARD RULE) — Reel (English)
- Strictly commercial educational content on standard shipping-document practice. No politics, no maps, no flags, no Taiwan, no sovereignty issues, no sanctions or trade-war framing, no leaders, religion or ethnic issues, no Israel. Passed.

## Files
- Carousel: `posts/2026-12-06/2026-12-06-on-time-map-{1-ru,2-en,3-ar,4-fa,5-src}.jpg`, `captions.md`, `posts.json`, `scripts/2026-12-06-on-time-map.py`, `templates/2026-12-06-on-time-map-*.html`
- Reel: `posts/2026-12-06/2026-12-06-release-desk-en.mp4`, `-cover.jpg`, `-story.mp4`, `reel-caption.txt`, `scripts/2026-12-06-reel.py`, `posts/2026-12-06/reel/scene.html`
- Audio: `posts/2026-12-06/audio/diego-nava-swing-is-the-answer.mp3`, `TRACK.md`, `mixkit-license.html`
