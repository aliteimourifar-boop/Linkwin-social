# QC — LinkWin content package, Sunday 13 Dec 2026 (Asia/Shanghai)

Nothing was published to Instagram or Buffer. No create_* or publish tool was called.
OVERRIDES.md: no unused section for 13 Dec 2026 (latest dated override is 2026-12-08, already used). Confirmed.

## Summary
| Asset | Result |
|---|---|
| @linkwinco Persian carousel — proforma invoice (5 slides) | PASS — ready for approval |
| @linkwinco Persian Reel — FOB vs CIF risk vs cost (30.0 s) | **PASS** (updated ~21:45 Asia/Shanghai) — Persian voiceover generated with ElevenLabs Behdad, subtitles re-synced, music ducked. See section 2 update. |
| @linkwinco_en English carousel — certificate of origin (5 slides, manual delivery) | PASS — ready for manual delivery to Ali |

## 1. Persian carousel — پیش‌فاکتور
- Topic: proforma invoice, what to check before paying a deposit. Not used in the last 14 days (posted-log 29 Nov–12 Dec checked). Avoided RMB payments to suppliers (payment-channel topic risks sanctions framing; yuan payments covered 2 Dec) and certificate of origin on the Persian page (30 Nov Reel is within 14 days).
- Format: 5 × JPEG 1080×1350 RGB. Render checks (tools/render.py) OK on all slides: no overflow, fonts loaded, images loaded.
- Persian typography: Vazirmatn throughout, dir=rtl, ZWNJ forms correct (پیش‌فاکتور، خط‌به‌خط، می‌شود، نمی‌گیرد), Persian digits, Solar Hijri date ۲۲ آذر ۱۴۰۵. Latin terms (Proforma Invoice, FOB/CFR/CIF) are bidi-isolated.
- Visual inspection of all 5 rendered slides: no clipping, no footer collisions, no orphan words, RTL order correct. Slide 1 photo credit now uses Persian digits (CC BY ۲.۰).
- Slide 1 hook: «قبل از واریز پیش‌پرداخت، پیش‌فاکتور فروشنده چینی را خط‌به‌خط چک کرده‌اید؟»
- Slide 5: Save / Send / DM in Persian + linkwinco.com + integrated LinkWin signature (tools/linkwin_mark.py, seal in brass-ivory on dark, in the footer grid, not a pasted badge).
- Facts vs saved sources (posts/2026-12-13/sources/, fetched 13 Dec 2026):
  - PI is not a formal invoice, cannot be used for collection/negotiation, prices are estimates, CI is issued again after deal and shipment; uses include import licence, FX permit, payment/L/C application — textbook 《外贸单证实务》 (cmpedu PDF), Alibaba seller FAQ, Zoho Books CN. PASS
  - Seven PI items (commodity, quantity, price term, shipment period, transport mode, payment terms, full bank details); L/C opened on the PI should match the PI — textbook. PASS
  - PI often lacks quality/quantity objection clauses and claim time limit; offer vs invitation depends on wording; validity period shows intent to be bound; signed PI is not a complete sales contract — 上海翰策律师事务所. PASS
  - Delivery term with named place and Incoterms version — CargoMerger glossary. PASS
- Photo: "Legal Contract & Signature - Warm Tones", Blogtrepreneur, CC BY 2.0, Wikimedia Commons. Credited on slide 1 and in the caption. No AI imagery.
- Caption: 1822 characters (≤2200), plain text, no markdown, no flag emojis, 6 hashtags ending #LinkWinTrading, same-day sources, CTA + linkwinco.com.
- PRC compliance: commercial document guidance only; no political, territorial, sanctions or trade-war content; no Taiwan/Hong Kong/Israel mention. PASS

## 2. Persian Reel — FOB / CIF ریسک در برابر هزینه
- STATUS: **NOT PUBLISHABLE.** The brief requires a Persian ElevenLabs voiceover. The ElevenLabs generation failed with: "This request exceeds your quota of 10000. You have 16 credits remaining, while 404 credits are required." No substitute TTS was used. Burned-in subtitles are timed to the planned narration beats (reel/vo-fa.txt), not to a real voice track, and the music is not ducked because there is no VO. Do not publish until the VO is generated, subtitles are re-synced to it, and the mix is ducked and re-measured.
- Format: 1080×1920, H.264 High, yuv420p, 30 fps, 26.0 s (within 15–30 s), AAC. Story: H.264 yuv420p ~4.7 Mbps, AAC 44.1 kHz, +faststart. Cover JPG 1080×1920 at 2.6 s.
- Hook (first 3 s): «قیمت CIF گرفته‌اید؟ ریسک تا مقصد با فروشنده است؟»
- Footage: 5 real live-action aerial port clips, Pexels License (pages show "License: Free"); see reel/licences/pexels-footage.md. Mixkit port clips checked were Restricted / Personal Use only and were not used. Real motion footage, not Ken Burns stills, not typographic grids, not primitive geometric animation.
- Visual inspection of extracted frames (reel/qc-frames/, 17 frames across all scenes and cuts): Persian shaping and RTL correct, no tofu (a missing ← glyph was replaced by a drawn arrow), container rows read RTL (FOB/CIF on the right, arrow pointing left to FCA/CIP). Hook headline contrast over sun glare was fixed with a soft scrim. Text stays within x ≈ 88–940; subtitles sit in the band ending at y ≈ 1430, clear of the top 220 px, bottom 320 px and right UI. Logo: all-white #F6F3EC, ~66% opacity, drop shadow only, no red, left 88 px, top 1478 px.
- Facts vs saved sources (sources/, fetched 13 Dec 2026):
  - FOB and CIF: risk passes when goods are on board the vessel at the port of shipment — DHL China Incoterms page; ICC Incoterms 2020 text. PASS
  - CIF: seller pays freight and insurance to destination; risk still passes on board — DHL China; ICC. PASS
  - CIF minimum insurance Institute Cargo Clauses (C); parties may agree wider cover such as (A); at least 110% — ICC Academy; Trade Finance Global; ICC text. PASS
  - Container handover at a terminal: use FCA rather than FOB, CIP rather than CIF — ICC Incoterms 2020 text. PASS
- Music: Michael Ramir C., "Turn This Up a Little Louder!" (pop, ~120 BPM), Mixkit 1048, Mixkit Stock Music Free License. Real produced track, not reused or rejected (checked video-log.md and photos/CREDITS.md). Scene cuts at 4/8/12/16/20 s are on 2.0 s bar lines.
- Loudness (decoded final audio): Reel −14.8 LUFS integrated, true peak −1.7 dBTP. Story −14.8 LUFS, true peak −1.6 dBTP. Target ~−14 LUFS and TP < −1 dBTP: met for the music-only mix.
- Distinctness vs last 7 Reels (Surrender Desk, Bolt Witness, Free Slot, Heat Code, Route Sheet, Dock Scale, Sample Pull): new petrol/sea-glass aerial grade, horizon-line motif, petrol glass cards, diagonal brass sweep, Vazirmatn-only type, pop track not used before. No on-screen line repeats a previous Reel. PASS
- Caption: 1410 characters, plain text, no flag emojis, music and footage credits, 6 hashtags ending #LinkWinTrading.
- PRC compliance: neutral Incoterms explainer; no political or territorial content. PASS
- Voiceover voice planned (not generated): Behdad (ElevenLabs voice VRh7JKjRinXloWyY9m6H).

## 3. @linkwinco_en English carousel — certificate of origin
- Format: 5 × JPEG 1080×1350. Render checks OK. Chosen because it is the first English daily run and a carousel could be made to an executive standard with licensed still photography; drafts/linkwinco_en_launch holds only the launch intro carousel, not a daily post.
- Topic differs from today's Persian topics. The hook avoids the 30 Nov archived Reel line "That FTA tariff isn't automatic".
- Visual inspection of all 5 slides: clean layout, no clipping, no collisions. Official linkwin_mark signature in the footer, seal in copper; faint echo on the CTA slide. CTA Save / Share / DM + linkwinco.com.
- Facts vs en/sources/ (fetched 13 Dec 2026): preferential COO definition — Dongguan CCPIT. Three conditions (concession list; preferential certificate declared with the goods; direct transport with transit conditions), issuing bodies (local customs, CCPIT and local branches), electronic application, approved-exporter declaration for China–Iceland and China–Switzerland — MOFCOM China Trade Remedy Information. PASS. The Dongguan page lists a cross-strait agreement; that line was not used.
- Photo: "Desk with Documents and Stamps", Ylanite Koppens, Pexels License. Credited on slide 1 and in the caption. No AI imagery.
- Caption: 2179 characters, plain text, no markdown, no flag emojis, no Hong Kong/Taiwan mention, credits, 6 hashtags ending #LinkWinTrading.
- PRC compliance: commercial, neutral; official Chinese sources; no sovereignty wording. PASS
- Buffer (read-only): org 6b16c1c834c72edd08b09bd4 lists only thai.narak.restaurant. @linkwinco_en is not connected. Nothing connected or published.

## 4. Archived sync
- Windsor evening read succeeded: 34 live media (13 Nov–12 Dec), same as the noon audit. No newly archived feed posts; evening re-sync note appended to archived-reuse-backlog.md. Nothing disconnected or reconnected.


## 2b. Update — Persian Reel finished with voiceover (13 Dec 2026, ~21:45 Asia/Shanghai)
- ElevenLabs reconnected. account_get_usage before generation: tier free, 0 of 10,000 used. Voiceover generated successfully: voice **Behdad** (VRh7JKjRinXloWyY9m6H, Persian, warm/authoritative), model eleven_v3, one take, 404 credits. Usage after: 404 of 10,000 used → 9,596 credits remaining. Script vo-fa.txt unchanged.
- Duration: raw VO 36.64 s > 26 s cut and > 30 s Reel limit. VO time-stretched 1.26x (rubberband, pitch preserved) to 29.08 s; Reel extended to 30.0 s (15 bars). Cuts remain on 2.0 s bar lines at 4/8/12/16/20 s; end card 20–30 s continues the same Pexels aerial (px30262129) from the original file, still moving. Renderer: scripts/2026-12-13-reel-vo.py.
- Subtitles re-synced to the stretched VO using the ElevenLabs word alignment: 0.00–3.84 hook · 3.85–9.22 «نه…» · 9.23–14.82 CIF cost vs risk · 14.83–21.59 clause C / A · 21.60–25.09 FCA / CIP · 25.10–29.60 CTA.
- Subtitle clipping found and fixed: at the original 50 px, three lines were wider than the 852 px safe width (x 88–940) and ran off the left edge (e.g. «فکر می‌کنید ریسک هم تا مقصد با فروشنده است؟», «پوشش بیشتر می‌خواهید؟ کلوز A را در قرارداد شرط کنید.»). Subtitles now Vazirmatn SemiBold 42 px; the clause A sentence is split onto its own line (3-line block). All lines now fully inside the frame, above y 1430 and below the top area; logo unaffected. Cover re-exported from the new render (same fix).
- Visual QC on 18 extracted frames (reel/qc-frames/): Persian shaping, RTL and ZWNJ correct, no clipping, subtitles clear of top 220 px, bottom 320 px and right UI. Logo all-white #F6F3EC, ~66 % opacity, drop shadow only, lower-left at left 88 / top 1478, unchanged.
- Audio: music ducked under the voice (about −12 dB during speech, recovers in pauses); speech clearly dominant. Reel −14.1 LUFS integrated, true peak −1.6 dBTP. Story (H.264 yuv420p ~4.9 Mbps, AAC 44.1 kHz, +faststart) −14.2 LUFS, true peak −1.5 dBTP.
- PRC compliance: script unchanged, neutral Incoterms explainer. PASS.
- Result: **PASS** — ready to publish Reel + Story.
- Published ~21:48 Asia/Shanghai: Reel 18079371137481483 (https://www.instagram.com/reel/Dg5BUxihCsp/), Story 17971850883233730. Carousel 18142850668679144 was not re-published.
