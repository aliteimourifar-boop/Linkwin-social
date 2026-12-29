# Visual, Audio & Safe-Zone QC Report — 2026-12-29 (۸ دی ۱۴۰۵)

**Topic:** China Customs (GACC) Announcement No. 167/2026 — Mandatory Pre-Filing Reasonable Review (Effective 1 Jan 2027 / ۱۱ دی ۱۴۰۵)
**Art Direction:** Cobalt Blueprint & Silver Glass (`#071A36`, `#0E3B75`, `#FFFFFF`, `#EEF4FB`, `#38BDF8`, `#EAB308`) — zero cream backgrounds, zero red-and-black palettes.

## Reels Technical & Audio Mastering
| Asset | Resolution / FPS | Duration | File Size | Integrated Loudness | True Peak |
|---|---|---|---|---|---|
| `2026-12-29-gacc-167-fa.mp4` | 1080×1920, 30 fps, H.264 yuv420p +faststart | 49.05 s | 11.46 MB | **−14.0 LUFS** | **−1.5 dBTP** |
| `2026-12-29-gacc-167-fa-story.mp4` | 1080×1920, 30 fps, H.264 yuv420p ~4.5–5 Mbps +faststart | 49.06 s | 24.42 MB | **−14.0 LUFS** | **−1.5 dBTP** |
| `2026-12-29-gacc-167-en.mp4` | 1080×1920, 30 fps, H.264 yuv420p +faststart | 46.19 s | 10.49 MB | **−14.0 LUFS** | **−1.5 dBTP** |

- **Voiceover:** Google AI Studio `gemini-3.8-flash-tts`, voice `Orus` (FA `atempo=1.12`, EN `atempo=1.08`, clean lead-in + sidechain-ducked music).
- **Music:** Ahjay Stelino — "Raising Me Higher" (Mixkit 34, Mixkit Stock Music Free License), cut on musical phrase with 0.45 s fade-in and 2.2 s fade-out.
- **Footage:** Mixkit 4705, 308, 4809, 4380 (Mixkit Stock Video Free License), 0.45 s crossfades, cool Cobalt Blueprint color grade + subtle vignette.

## Safe-Zone & Strict Horizontal Centering Verification (Ali's 28 Dec Rule)
- **Every on-screen card (Hook, 6-Point Checklist, Buyer Tip, Closing CTA, Cover card) and burned-in subtitle pill:**
  - `left: 162 px`, `width: 756 px`, `right: 918 px` → exact horizontal center **`x = 540 px`**, equal `162 px` left/right margins, completely clear of Instagram's right-side action rail (`x > 920`).
  - Vertical placement: editorial cards `y = 295..950`, subtitle pill `y = 1140..1330`, CTA card `y = 430..1320` — strictly inside `y = 285..1580` (clear of top 220 px Reels chrome and bottom 320 px caption zone).
- **Brand Mark:** Official `tools/linkwin_mark.py` all-white `#F6F3EC`, 66% opacity, subtle drop-shadow only (no red seal, no red glow), positioned at lower-left grid `(left: 88px, top: 1478px, seal height: 50px)`.
- **Visual Frame Inspection:** Inspected 5 extracted frames + cover for FA (`fa-01-hook` through `fa-05-cta`, `fa-cover.jpg`) and 5 extracted frames + cover for EN (`en-01-hook` through `en-05-cta`, `en-cover.jpg`). Caught and fixed transparent card background-image override + base64 cover photo embedding on pass 1; pass 2 verified crisp contrast, zero clipping, exact Vazirmatn RTL/ZWNJ/Persian digits, and strict horizontal symmetry.

## Editorial & Compliance Check
- Neutral, commercial, factual summary of official GACC Announcement No. 167/2026 (strict PRC compliance).
- Caption lengths: FA 1398 chars (≤2200), EN 1594 chars (≤2200), plain text, no markdown, no flag emojis, 6 hashtags ending `#LinkWinTrading`.
