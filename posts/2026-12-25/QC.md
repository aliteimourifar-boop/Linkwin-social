# QC Report — 2026-12-25 (۴ دی ۱۴۰۵)

## 1. @linkwinco_fa — Persian Carousel (5 slides, 1080×1350)
- **Topic**: ۶ هفته تا سال نو چینی ۲۰۲۷ (۱۶ تا ۲۴ بهمن ۱۴۰۵ / ۵ تا ۱۳ فوریه ۲۰۲۷) — تاریخ‌های رسمی و چک‌لیست خرید و حمل از چین
- **Art direction**: "Jade & Warm Ivory" (#14362E / #F7F3EA / #B84A39 / #C6923A) over Tianjin Port Container Terminal photo (Arrorro, Wikimedia Commons, CC BY-SA 3.0) — distinct from 24 Dec "Maritime Paper & Deep Cobalt" and 14 Dec blue-grey.
- **PRC compliance**: PASS — purely commercial logistics timeline citing official General Office of the State Council of China Notice No. 10 (5 Nov 2026, gov.cn); neutral, factual, zero sensitive content.
- **Typography & RTL**: PASS — Vazirmatn (LWVazir) loaded with zero font errors, proper RTL shaping, ZWNJ, Persian digits, Solar Hijri dates, zero letter-spacing on Persian script, zero clipping/overflow across all 5 slides.
- **Brand layer**: PASS — official `tools/linkwin_mark.py` signature on all 5 slides + seal echo on slide 5.
- **Caption**: PASS — 1,609 chars (≤ 2,200), plain text, no markdown, no flag emojis, natural Persian buyer keywords, Save/Send/DM CTA + linkwinco.com, same-day verified source & photo credit, 6 hashtags ending `#LinkWinTrading`.

## 2. @linkwinco_fa — Persian Reel + Story
- **Status**: **HELD** — First attempt on MCP ElevenLabs workspace returned `upgrade_required: "out_of_credits"` (291 chars remaining). Follow-up attempt at ~22:08 Asia/Shanghai using the newly onboarded ElevenLabs CLI key ending `8367` (`tools/elevenlabs_tts.py`, Free tier, 0/10,000 chars used) also failed at ElevenLabs API:
  1. Behdad (`VRh7JKjRinXloWyY9m6H`, Voice Library / `professional`) returned HTTP `402 payment_required` (`paid_plan_required`: Free users cannot use library voices via the API).
  2. Premade voice Daniel (`onwK4e9ZLuTAKqWW03F9`, `eleven_v3`, `language_code="fa"`) returned HTTP `401 detected_unusual_activity` (Free Tier access disabled on this account due to VPN/proxy/cloud IP or multiple free accounts; requires a paid subscription).
  Per standing rules, did not substitute an unapproved voice tool and did not publish without voiceover. Prepared 6 fresh Mixkit clips (`36337`, `14631`, `23406`, `45848`, `39462`, `11937`), Mixkit corporate track `623` ("Deep Urban" by Eugenio Mininni), and Persian CNY 2027 VO script in `/workspace/lw-1225/reelwork/` so the Reel can be rendered immediately once a paid ElevenLabs plan is active (or if Ali authorizes a music-only Reel).

## 3. @linkwinco_en — English Carousel (5 slides, 1080×1350, Buffer)
- **Topic**: Before You Wire the 70% Balance: How AQL 2.5 Pre-Shipment Inspection Protects Your China Order (ISO 2859-1 / ANSI/ASQ Z1.4)
- **Note on format**: Alternating slot would have been an English Reel, but ElevenLabs is out of credits for voiceover generation; prepared and published an executive-grade 5-slide English Carousel so @linkwinco_en stays on daily schedule.
- **Art direction**: "Precision Blueprint" (#0F172A / #F4F7FA / #0F766E / #14B8A6 / #C27803 / #AC3E33) over Shangrao Railway Container Yard photo (N509FZ, Wikimedia Commons, CC BY-SA 4.0) — distinct from 24 Dec "Crimson Seal & Graphite Timeline".
- **PRC compliance**: PASS — neutral, factual quality-control standard (ISO 2859-1 / ANSI/ASQ Z1.4).
- **Facts verified same-day (25 Dec 2026)**: Lot 501–1,200 at General Inspection Level II → Code Letter J → Sample size 80 → Critical AQL 0 (0 allowed), Major AQL 2.5 (Ac 5 / Re 6), Minor AQL 4.0 (Ac 7 / Re 8).
- **Typography & layout**: PASS — Playfair Display + LWInter loaded cleanly, zero clipping/overflow across all 5 slides, official `linkwin_mark` signature + echo.
- **Caption**: PASS — 1,617 chars (≤ 2,200), plain text, no markdown, no flag emojis, Save/Share/DM CTA + linkwinco.com, source & photo credits, 6 hashtags ending `#LinkWinTrading`.


### Post-publish verification (~22:04 Asia/Shanghai)
- **Buffer EN carousel (`6b2e62519150bd720a3cb483`)**: Confirmed **LIVE** (`status: "sent"`, `sentAt: "2026-12-25T12:34:54.832Z"` / 20:34 Asia/Shanghai, `https://www.instagram.com/p/DhXygMNm-Zf/`).
- **ElevenLabs TTS Helper**: Added `tools/elevenlabs_tts.py` (loads `.env` via `python-dotenv`, defaults to Behdad + `eleven_v3`); `npx -y @elevenlabs/cli@latest onboard check --written --env-path .env` passed (`key_last4: "8367"`).

## Persian Reel & Story (@linkwinco_fa) — PUBLISHED 2026-12-25 22:48–22:51 Asia/Shanghai
- Voiceover: Google AI Studio `gemini-3.8-flash-tts`, voice `Orus` (v2, 56.36 s, approved by Ali with corrected `linkwinco.com` pronunciation).
- Music: Eugenio Mininni — "Deep Urban" (Mixkit 623, Mixkit Stock Music Free License), beat-32 phrase 16.974–74.574 s, sidechain-ducked under VO.
- Loudness verified on final MP4: **−14.04 LUFS** integrated, **−2.08 dBTP** true peak, 57.600 s, 1080×1920 H.264/AAC 30fps.
- Footage: 6 fresh Mixkit clips (`36337`, `14631`, `23406`, `39462`, `45848`, `11937`).
- Visual QC: 6 key frames (`qc_04.50`, `qc_11.50`, `qc_24.50`, `qc_31.00`, `qc_47.50`, `qc_54.50`) visually inspected — Vazirmatn RTL shaping verified, all overlays inside `x 100..880` and subtitles inside `x 100..860`, all-white `linkwin_mark` at lower-left `88/1478` (66% opacity, drop-shadow only).
- Live IDs: Feed Reel `18113661389321584`; Story confirmed `succeeded: true` in Windsor action history at `2026-12-25T14:51:07Z` (22:51:07 Asia/Shanghai).
