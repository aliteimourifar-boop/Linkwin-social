# QC — 2026-12-05

## Carousel — "Open Reach" (China services trade, Jan–Oct 2026)

- Slide order (random first ≠ RU of 4 Dec): FA → EN → AR → RU
- Format: four 1080×1350 JPEGs, no fifth sources slide (sources sit in each footer)
- Combined caption: 2,064 characters, under the 2,200 limit; native sections follow slide order (FA 400, EN 474, AR 411, RU 436), then shared CTA, sources and hashtags
- Facts checked against sources fetched 5 Dec 2026:
  - MOFCOM Department of Trade in Services, 3 Dec 2026 16:16 GMT+8
    https://www.mofcom.gov.cn/xwfb/sjfzrfb/art/2026/art_7c028d8e3fd349d6b1a8d91ca3cfc0d5.html
    Same figures: https://tradeinservices.mofcom.gov.cn/article/xwdt/fmrd/202612/202146.html
  - Xinhua English, 3 Dec 2026 20:02 GMT+8 (rounds the total to 6.4 trillion yuan, about US$954 billion)
    https://english.news.cn/20261203/c70cf0ac46614cbe848a8d325a9607ee/c.html
  - China News Service / CCTV, 4 Dec 2026 21:36 GMT+8
    https://www.chinanews.com.cn/cj/2026/12-04/10743058.shtml
  - Jan–Oct 2026 services imports and exports: RMB 63,993.9 billion, +8.7% y/y (slide/caption use the official rounded 6.40 trillion yuan / about US$954 billion).
  - Exports 25,217.7 billion yuan, +14% (2.52 trillion); imports 38,776.2 billion, +5.5% (3.88 trillion). Deficit 13,558.5 billion, narrowed 1,086.6 billion y/y (108.66 billion; in the longer caption draft, trimmed from the posted caption for length).
  - Transport services 14,531.1 billion yuan, +36.9%, now the second-largest services line after travel (slide: 36.9% / 1.45 trillion yuan).
  - Knowledge-intensive services 27,944.1 billion yuan, +7.2%, 43.7% of the total.
- Tip is a factual account-classification note (freight and insurance sit in the services account), not a forecast or policy claim.
- Solar Hijri: 5 Dec 2026 = 14 Azar 1405; MOFCOM release 3 Dec = 12 Azar 1405.
- Render: tools/render.py reported OK on all four slides (no overflow, required fonts loaded)
- RTL: FA and AR use dir=rtl, Vazirmatn / IBM Plex Sans Arabic, no letter-spacing on Arabic script; Latin licence string isolated with dir=ltr; AR Latin/digits in the deck wrapped in bdi; Persian digits and ZWNJ checked (حمل‌ونقل, می‌شود, می‌کنید)
- RU: narrow no-break-style spacing before % (8,7 % / 36,9 %); date 5 декабря 2026
- Imagery: photos/ever-genius-cuxhaven-2024.jpg (Dietmar Rabich, CC BY-SA 4.0), cropped to drop the grassy foreshore and a distant cyclist, credited on-slide (FA/AR: short credit; full credit in the caption and photos/CREDITS.md). Illustrative of ocean transport, not a Chinese port.
- Logo: “Seal signature + echo”, seal red + ink wordmarks, 5% ink echo, not a pasted badge
- File sizes all well under 8 MB (about 242–280 KB)
- Design differs from 4 Dec “Yard Staff” (mid-dark coke/rust staff), 2 Dec “Minted Thirty” (dark guilloché certificate) and 1 Dec “Ember Docket” (warm slag docket): this is a pale, open-water editorial with Cormorant Garamond + Manrope and a sea-green accent

### PRC compliance (HARD RULE) — checked per language
- EN, FA, RU, AR: official MOFCOM services-trade statistics, carried by Xinhua and China News Service. Strictly commercial and neutral. No criticism of Chinese policy, no territorial or sovereignty issues, no maps or flags, no Taiwan, no Hong Kong-as-country, no sanctions or trade-war framing, no leaders, no religion or ethnic issues, no Israel, no Five-Year Plan or negative-list language on the slide or in the caption. “Travel” is named only as the official first-ranked services category, as MOFCOM stated. Photo clearly credited as Cuxhaven / Elbe and not as a Chinese port. Passed.

## Reel + Story — "Harbour Wayfinding" (FCL vs LCL)

- 1080×1920, 24.52 s, 30 fps (rendered 60 fps, 2-frame tmix), H.264 yuv420p, AAC 44.1 kHz, +faststart
- Story file re-encoded (yuv420p, about 5 Mbps / maxrate 6M, g=30, AAC 128k 44.1k, +faststart) as *-story.mp4
- Art direction “Harbour Wayfinding” differs from each of the last 7 on art direction, layout, palette, fonts, animation, transitions, music (artist/genre/tempo) and structure. Compared preview/QC frames with Six Marks (dry-dock plate, Outfit + IBM Plex, coal/oxide), Sail Board (dark split-flap, Big Shoulders + Sora) and the 1 Dec ship-drone reel (continuous footage, Inter Tight): not a variation. Bold condensed signage on graphite with a signal-yellow safety stripe; no photograph, no flap, no draught ladder, no certificate folio.
- Music: Andrew Ev, “Vastness”, Mixkit Stock Music Free License (social-media video + commercial use allowed). Human-produced Mixkit artist recording, 256 kbps / 44.1 kHz stereo, datePublished 2020-01-28. Ambient, ~58.73 BPM — not Lily J underscore 123, not Eugenio Mininni electronica 115, not Scott Buckley (orchestral 133 / cinematic western 81 / electro-jazz 100), not Alejandro Magaña funk 100, not Ketsa lo-fi 90. Licence page saved under posts/2026-12-05/audio/mixkit-license.html. Credited in the Reel caption and photos/CREDITS.md
- Loudness on the finished Reel: integrated −14.19 LUFS, true peak −1.40 dBTP. 0.30 s fade-in, 1.6 s fade-out, start at 16.834 s (first clear pulse). Start samples are zero; end is faded to near silence; no click at the loop point
- Safe zones: hook/title/FCL/LCL/twist/tip/end-card type sits below the top ~220 px and above the bottom ~320 px; right-side button column is clear (generous left-weighted signage)
- Facts: Maersk, “FCL vs LCL shipping”, updated 8 May 2025 (FCL = one shipper, exclusive container, flat rate, sealed origin to destination even if not full; LCL = shared, pay by CBM, consolidation/deconsolidation; typically price FCL from about 15 CBM); Maersk CFS/CY explainer, 2 July 2024 (LCL packed at a CFS); MSC LCL guide, 13 August 2025 (consolidation can add days; a hold if another shipper’s cargo is delayed at customs). No invented rates or guarantees.
- Logo: seal signature on the end card, yellow seal + ice wordmarks, styled to the signage system, not a pasted badge
- Cover: title card (FCL vs LCL) at about bar 1 + 1 s
