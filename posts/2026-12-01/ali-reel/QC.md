# QC: Ali ship Reel, 1 Dec 2026 (v3: v2 picture, new Western music)

Not published. Scheduled for the 1 Dec 2026 daily run (see OVERRIDES.md).

## Files
- Reel: `2026-12-01-ships-your-cargo-en.mp4` (1080x1920, H.264 High 4.1, 30 fps, 71.700 s, ~88 MB, ~9.8 Mb/s video, AAC-LC 192k 44.1 kHz)
- Story: `2026-12-01-ships-your-cargo-en-story.mp4` (same recipe, 58.900 s, ~68 MB, 1.2 s fade-out of picture and sound)
- Cover: `2026-12-01-ships-your-cargo-en-cover.jpg` (1080x1920, frame at 9.5 s with the full message)
- Caption: `caption.txt` (shipping / freight only; ends with the required CC BY credit line for the music)
- Build: picture = `scripts/render_2026-12-01_ali_reel_v2.py` (text + logo layers, Chrome) + `scripts/build_2026-12-01_ali_reel_v2.sh` (ffmpeg, v2 commit 988ddcf). v3 audio swap = `scripts/remix_2026-12-01_ali_reel_v3.sh` (video stream copied from v2, no re-encode: video-stream MD5 identical to v2 for both Reel and Story)

## What changed vs v1 (rejected by Ali)
- Text: everything removed except the logo and ONE shipping message plus the URL.
- Fonts / placement: one family (Inter Tight 500, 68 px, tracking -0.012 em, off-white #F6F3EC) shaped in Chrome (v1 used PIL, which mis-picked the variable font weights). Left-aligned on one 88 px margin grid, top of the sky at y 262 (below the 220 px Reels top zone, clear of the right button column and bottom caption zone). The logo (official seal + wordmark, from tools/linkwin_mark.py) sits on the same 88 px margin, small, 66% opacity.
- Footage quality: no grain, no vignette, no colour grade. Only one Lanczos upscale 720x1280 -> 1080x1920 and one x264 encode at CRF 18 (preset slow, tune film), VBV 18 Mb/s.
- Music (v3): Ali (29 Nov, t43u) liked everything except the music: "Don't use an Indian track; use a Western one, European or American, that conveys the grandeur and majesty of the sea and the ship." Koi-discovery "Shiva's blossom" dropped; replaced by Scott Buckley "Vanguard" (below). Picture, text, timing, cover unchanged.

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
- Audio of the finished MP4 (v3): -14.0 LUFS integrated, true peak -1.7 dBTP, LRA 2.6 LU. Story: -14.1 LUFS, -1.5 dBTP, LRA 2.8 LU.
- Video and audio both 71.700 s (Story 58.900 s). Fade-in 0.3 s, fade-out 2.6 s on the Reel music (1.2 s on the Story, matching its picture fade).

## Placement checks (frames in the chat QC set, 10 frames from 2.5 s to 71.2 s)
- Text never touches the ship, mast or crane: nearest approach is the bridge-wing mast at ~16 s, 147 px right of the end of line 2, and the text has faded out by 16.8 s. At 53 s the funnel smoke is ~180 px below "worldwide."
- "worldwide." overlaps the distant dark headland haze at ~50-55 s; the shadow keeps it legible.
- Logo sits on the dark hull for most of the clip. At ~16 s a painted hull arrow passes beside "Trading" for a moment; it is part of the footage.
- End URL is left-aligned at x 88, well clear of the tug mast (x ~540).

## Music
"Vanguard" by Scott Buckley (released 8 Jul 2023), https://www.scottbuckley.com.au/library/vanguard/ , licence CC BY 4.0 (free incl. commercial use, credit required): `'Vanguard' by Scott Buckley - released under CC-BY 4.0. www.scottbuckley.com.au` (added to caption.txt). Source file Vanguard.mp3, 320 kbps / 44.1 kHz, real human-composed studio hybrid-orchestral recording; artist is based in Sweden. Page, licence text and "using this music" terms saved in `audio/`.
- Style: driving, epic hybrid orchestral in film-trailer style (artist's description): steady 4/4 pulse, brass/strings/synth, percussive drive. No vocals, no lyrics, no religious or political content.
- Tempo: measured 133.34 BPM (bar 1.800 s), extremely steady (max beat deviation 42 ms over the whole track). Time-stretched +1.25 % (rubberband, pitch preserved) to 135.0 BPM (bar 1.778 s) so the music lands on the existing text cues without touching the picture. The original clip is ~136-140 BPM.
- Cut: from 66.342 s of the track (bar 28, on the downbeat), 71.700 s. Structure in the video: groove 0-2.7 s, one-bar break, the DROP (full impact) at 5.3 s = the "LinkWin ships your cargo" cue (5.341 s); the section change into the lighter melodic middle part falls on 48.0 s ("To any destination", exactly 24 bars after the drop); build back to full power ~58.7 s and a climax at ~67.5 s; 2.6 s fade-out. Measured RMS jump at 5.29 s (within 50 ms of the cue).
- Colour of the music: mostly B minor / heroic trailer mood with major lifts, high energy (RMS stays 10-16 % throughout, no sad slow passage), centroid ~1.45 kHz.
- Alternatives (all Scott Buckley, CC BY 4.0, Western/European-based): "Race The Sun" https://www.scottbuckley.com.au/library/race-the-sun/ (123 BPM, E major, adventurous, optimistic); "Discovery" https://www.scottbuckley.com.au/library/discovery/ (driving optimistic hybrid orchestral, arpeggiated synth, G major/minor, ~120/160 BPM feel); also "Rites of Passage" https://www.scottbuckley.com.au/library/rites-of-passage/ (sweeping hybrid with driving kick and bass line).
- Rejected earlier: Koi-discovery "Shiva's blossom" (Indian-tinged, Ali 29 Nov t43u), Mixkit "Deep Urban" (wrong style).

## Compliance
Strictly commercial and neutral: shipping and freight only; no politics, religion, sanctions, unsupported claims, emojis or prices.
