# QC Report — 2026-12-28 (LCL vs. FCL — When Sharing a Container Costs More)

Visual identity: **Nordic Slate & Burnished Brass**

## Voiceovers
- Engine: **Google AI Studio (`gemini-3.8-flash-tts`, voice `Orus`)**
- Persian VO (`/workspace/lw-1228/vo/vo-fa.wav`): 44.81 s raw → 0.25 s lead-in + 0.50 s tail + 2.24 s closing end card = **47.80 s** total
- English VO (`/workspace/lw-1228/vo/vo-en.wav`): 40.19 s raw → 0.25 s lead-in + 0.50 s tail + 2.26 s closing end card = **43.20 s** total

## Music & Loudness
- Track: **Ahjay Stelino — "Driving Ambition"** (Mixkit 32, Mixkit Stock Music Free License), ducked under VO, swelling into closing end card, 0.85 s fade-out.
- Persian Reel (`posts/2026-12-28/reels/2026-12-28-lcl-vs-fcl-fa.mp4`): 1080×1920, 30 fps, H.264 `yuv420p` +faststart, AAC 48 kHz stereo, 26.58 MB, **−14.0 LUFS**, **−1.5 dBTP** (PASS).
- English Reel (`posts/2026-12-28/reels/2026-12-28-lcl-vs-fcl-en.mp4`): 1080×1920, 30 fps, H.264 `yuv420p` +faststart, AAC 48 kHz stereo, 23.57 MB, **−14.0 LUFS**, **−1.4 dBTP** (PASS).

## Visual & Safe-Zone QC
- Footage check: inspected all 4 staged Mixkit clips; excluded `mixkit-31346.mp4` (residential porch parcel delivery) and built both Reels exclusively from industrial port/container footage (`mixkit-4450.mp4`, `mixkit-30398.mp4`, `mixkit-31024.mp4`).
- Safe zones: automated Playwright DOM bounding-box verification + manual visual inspection of 6-frame QC strips for both FA and EN confirmed all badges and subtitles stay strictly inside `x = 100..860` and `y = 298..1425` (zero overlap with IG top 220 px chrome, right-side icons, or bottom caption bar).
- Persian typography: Vazirmatn RTL, zero letter-spacing, clean ZWNJ and Persian numerals, zero clipped glyphs.
- LinkWin mark: official `tools/linkwin_mark.py` all-white `#F6F3EC`, 66% opacity, drop-shadow only (no red seal, no red glow), placed at `(88, 1478)`, seal height 50 px.

## Published Placements (Asia/Shanghai, UTC+8)
- `@linkwinco_fa` Persian Carousel: Windsor media id `18098189723292910` (https://www.instagram.com/p/DhflVydjR-W/)
- `@linkwinco_en` English Carousel: https://www.instagram.com/p/Dhflj7VJFQ2/
- `@linkwinco_fa` Persian Reel: Windsor media id `17902084770417097`
- `@linkwinco_fa` Persian Story: Windsor media id `18036291512916257`
- `@linkwinco_en` English Reel: Buffer post `6b326434f82cc30c8f2f577b` (https://www.instagram.com/reel/DhfnLIRu0C9/)
