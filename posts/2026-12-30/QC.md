# Visual, Audio & Safe-Zone QC Report — 2026-12-30 (۹ دی ۱۴۰۵)

**Topic:** China's 2027 Tariff Adjustment Plan — Customs Tariff Commission of the State Council Announcement No. 7 of 2026 (Effective 1 Jan 2027 / ۱۱ دی ۱۴۰۵)
**Art Direction:** Emerald Pavilion & Terracotta (`#0B3B2E`, `#1E7A5D`, `#F9FBFA`, `#EAF2EE`, `#C86D3B`, `#16201D`) — zero cream backgrounds, zero red-and-black palettes.

## Reels Technical & Audio Mastering
| Asset | Resolution / FPS | Duration | File Size | Integrated Loudness | True Peak |
|---|---|---|---|---|---|
| `2026-12-30-china-2027-tariffs-fa.mp4` | 1080×1920, 30 fps, H.264 yuv420p +faststart | 34.50 s | 10.08 MB | **−14.0 LUFS** | **−1.2 dBTP** |
| `2026-12-30-china-2027-tariffs-fa-story.mp4` | 1080×1920, 30 fps, H.264 yuv420p ~4.8 Mbps +faststart | 34.50 s | 20.07 MB | **−14.0 LUFS** | **−1.2 dBTP** |
| `2026-12-30-china-2027-tariffs-en.mp4` | 1080×1920, 30 fps, H.264 yuv420p +faststart | 34.20 s | 9.92 MB | **−14.0 LUFS** | **−1.3 dBTP** |

- **Voiceover:** Google AI Studio `gemini-3.8-flash-tts`, voice `Orus` (FA & EN), cleanly trimmed with 0.50 s lead-in and sidechain-ducked music.
- **Music:** Diego Nava — "What About Action?" (Mixkit 474, Mixkit Stock Music Free License), 0.35 s fade-in and 2.2 s smooth phrase fade-out.
- **Footage:** Mixkit 100338 (aerial freight bridge), Mixkit 2244 (industrial lathe), Mixkit 4750 (capsule packing factory line), Mixkit 307 (contract signing) — 0.45 s crossfades, emerald-balanced cinematic grade + subtle vignette, SAR 1:1.

## Safe-Zone & Strict Horizontal Centering Verification (Ali's 28 Dec Rule)
- **Every on-screen card (Hook, 107 Export Tariffs, 936 Interim Imports, 2027 Buyer Action Checklist, Closing CTA, Cover) and burned-in subtitle pill:**
  - `left: 162 px`, `width: 756 px`, `right: 918 px` → exact horizontal center **`x = 540 px`**, equal `162 px` left/right margins, completely clear of Instagram's right-side action rail (`x > 920`).
  - Vertical placement: editorial cards `y = 310..890`, subtitle pills `y = 1145..1310`, CTA card `y = 450..1210` — strictly inside `y = 285..1580`.
- **Brand Mark:** Official `tools/linkwin_mark.py` all-white `#F6F3EC`, 66% opacity, subtle drop-shadow only (no red seal, no red glow), positioned at lower-left grid (`left: 88px, top: 1478px, seal height: 50px`).
- **Visual Frame Inspection:** Inspected 5 extracted frames + cover for FA (`fa-01` through `fa-05`, `fa-cover.jpg`) and 5 extracted frames + cover for EN (`en-01` through `en-05`, `en-cover.jpg`). Caught and fixed `file://` cover background loading in Chromium (switched to embedded base64 data URI) and single-generation AAC audio copy on `fa-story.mp4` so true peak stays strictly `< -1.0 dBTP` (−1.2 dBTP). All 12 static PNGs (FA carousel, EN carousel, WeChat Moments EN, X EN) verified on disk.
