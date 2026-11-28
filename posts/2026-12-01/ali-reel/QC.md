# QC: Ali ship Reel, 1 Dec 2026 (v2, redo after Ali's 29 Nov 02:11 feedback)

Not published. Scheduled for the 1 Dec 2026 daily run (see OVERRIDES.md).

## Files
- Reel: `2026-12-01-ships-your-cargo-en.mp4` (1080x1920, H.264 High 4.1, 30 fps, 71.700 s, ~88 MB, ~9.8 Mb/s video, AAC-LC 192k 44.1 kHz)
- Story: `2026-12-01-ships-your-cargo-en-story.mp4` (same recipe, 58.900 s, ~68 MB, 1.2 s fade-out of picture and sound)
- Cover: `2026-12-01-ships-your-cargo-en-cover.jpg` (1080x1920, frame at 9.5 s with the full message)
- Caption: `caption.txt` (shipping / freight only; no music credit needed, track is CC0)
- Build: `scripts/render_2026-12-01_ali_reel_v2.py` (text + logo layers, Chrome) and `scripts/build_2026-12-01_ali_reel_v2.sh` (ffmpeg)

## What changed vs v1 (rejected by Ali)
- Text: everything removed except the logo and ONE shipping message plus the URL.
- Fonts / placement: one family (Inter Tight 500, 68 px, tracking -0.012 em, off-white #F6F3EC) shaped in Chrome (v1 used PIL, which mis-picked the variable font weights). Left-aligned on one 88 px margin grid, top of the sky at y 262 (below the 220 px Reels top zone, clear of the right button column and bottom caption zone). The logo (official seal + wordmark, from tools/linkwin_mark.py) sits on the same 88 px margin, small, 66% opacity.
- Footage quality: no grain, no vignette, no colour grade. Only one Lanczos upscale 720x1280 -> 1080x1920 and one x264 encode at CRF 18 (preset slow, tune film), VBV 18 Mb/s.
- Music: replaced with a track much closer to the original (see below).

## Text and timing (video seconds, on the music's beat grid, bar = 1.765 s)
| time | text |
|---|---|
| 1.0-2.2 | logo fades in (stays to the end) |
| 5.341 (the drop) | "LinkWin ships your cargo" |
| 7.117 (next bar) | "from anywhere in China" (both lines fade out 16.0-16.8) |
| 48.008 | "To any destination" |
| 49.784 | "worldwide." (both fade out 55.1-55.9) |
| 65.783 | "linkwinco.com" (to the end; not in the Story, which ends at 58.9 s) |
Reveals are 0.9 s fades with an 18 px quad ease-out slide up. No other motion.

## Quality measurements
- Footage region (x 0-1080, y 560-1360, free of text) vs the original upscaled with the same Lanczos filter: SSIM 0.9925 (Y 0.9911), PSNR avg 45.3 dB (min 40.7 dB) over all 2151 frames.
- Source bitrate was ~1.1 Mb/s (720p HEVC); the Reel carries ~9.8 Mb/s so the encode does not add visible loss.
- Audio of the finished MP4: -14.0 LUFS integrated, true peak -1.5 dBTP, LRA 2.0 LU. Story: -13.9 LUFS, -1.5 dBTP.
- Video and audio both 71.700 s (Story 58.900 s). Fade-in 0.3 s, fade-out 2.0 s on the music.

## Placement checks (frames in the chat QC set, 10 frames from 2.5 s to 71.2 s)
- Text never touches the ship, mast or crane: nearest approach is the bridge-wing mast at ~16 s, 147 px right of the end of line 2, and the text has faded out by 16.8 s. At 53 s the funnel smoke is ~180 px below "worldwide."
- "worldwide." overlaps the distant dark headland haze at ~50-55 s; the shadow keeps it legible.
- Logo sits on the dark hull for most of the clip. At ~16 s a painted hull arrow passes beside "Trading" for a moment; it is part of the footage.
- End URL is left-aligned at x 88, well clear of the tug mast (x ~540).

## Music
"Shiva's blossom" by Koi-discovery (album Hypercube, 24 May 2022), Free Music Archive, licence CC0 1.0 (public domain dedication, no credit required, commercial use allowed), "AI generated: No". https://freemusicarchive.org/music/koi-discovery/hypercube/shiva-s-blossom/
- Human-made Bollywood / Indian-tinged house with Hindi vocal hooks; 136 BPM, F# minor. The original clip is ~139.6 BPM (about 70 BPM half-time), key F / D minor, with a chopped vocal; same syllabic modulation and spectral profile (centroid ~2 kHz).
- Cut: starts at 141.618 s of the track, 71.700 s, on a phrase; the drop lands at 5.341 s in the video and the ending is a 2 s fade.
- The title contains a religious name; it is NOT used in any public text (CC0 needs no credit).
- Page evidence saved in `audio/koi-shiva-fma-page.html`; beat grid in `audio/koi-beats.json`.
- Alternatives (also CC0, human-made): Play House "Deep House Soul" https://freemusicarchive.org/music/play-house/single/deep-house-soul/ (123 BPM, afrobeat/house, wordless vocals); Play House "Near Me" https://freemusicarchive.org/music/play-house/songs-1/near-me/ (123 BPM, minimal house, essentially instrumental).

## Compliance
Strictly commercial and neutral: shipping and freight only; no politics, religion, sanctions, unsupported claims, emojis or prices.
