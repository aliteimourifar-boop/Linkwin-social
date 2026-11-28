# QC 2026-11-29 · Reel repost "Two clocks, one container" with new music (Scott Buckley "Origami")
Files (all in posts/2026-11-29/reel-repost/): 2026-11-29-reel-demurrage-detention-en-repost.mp4, 2026-11-29-reel-demurrage-detention-en-repost-story.mp4, 2026-11-29-reel-demurrage-detention-en-repost-cover.jpg (unchanged 28 Nov cover), caption.txt
Renderer: scripts/2026-11-29-reel-repost.py (same code as 28 Nov; only timing changed: beat 0.8 s, scene cuts on bar lines 2.8/8.4/14.0/19.6 s, length 25.2 s instead of 21.4 s).

## Technical (ffprobe / ebur128)
### 2026-11-29-reel-demurrage-detention-en-repost.mp4
```
stream|codec_name=h264|profile=High|width=1080|height=1920|pix_fmt=yuv420p|r_frame_rate=30/1|duration=25.200000|bit_rate=758796
stream|codec_name=aac|profile=LC|sample_rate=48000|channels=2|r_frame_rate=0/0|duration=25.200000|bit_rate=259859
size 3238333
    I:         -14.0 LUFS
    LRA:         3.8 LU
    Peak:       -1.2 dBFS
```
### 2026-11-29-reel-demurrage-detention-en-repost-story.mp4
```
stream|codec_name=h264|profile=High|width=1080|height=1920|pix_fmt=yuv420p|r_frame_rate=30/1|duration=25.200000|bit_rate=2369195
stream|codec_name=aac|profile=LC|sample_rate=44100|channels=2|r_frame_rate=0/0|duration=25.200000|bit_rate=131281
size 7905352
    I:         -14.0 LUFS
    LRA:         3.9 LU
    Peak:       -1.2 dBFS
```

Main file: H.264 High 1080x1920 yuv420p 30 fps, AAC-LC 48 kHz 256 kbps, +faststart. Story: ffmpeg recipe from AUTOMATION (5 Mbps, AAC 44.1 kHz 128 kbps, +faststart), audio encoded once from the lossless master (an earlier story encode made from the already-AAC file clipped to +2.7 dBFS, so it was redone from the master).
- [x] Integrated loudness -14.0 LUFS (both), true peak -1.2 dBTP (< -1), LRA 3.8 LU.
- [x] No click: 0.25 s quarter-sine fade-in, 1.8 s fade-out (23.4-25.2 s); first/last 5 ms amplitude < 0.002.
- [x] Start on a bar line (track 8.777 s), strong audio onsets on the cuts at 2.803 s and 14.006 s.
- [x] Frames checked at 0.5, 1.2, 2.7, 3.2, 6.0, 8.8, 12.0, 15.0, 17.5, 20.5, 24.5 s: visuals identical to 28 Nov (hook, dial, Demurrage, Detention, dark free-time scene, orange end card with linkwinco.com and seal signature); no clipping, safe zones respected.
- [x] Music: real, human-produced track (not synthesized); licence CC BY 4.0 saved in posts/2026-11-29/audio/; credit in caption.txt (artist's exact format) and photos/CREDITS.md.
- [x] Caption = 28 Nov caption with the music line replaced; hashtags end #LinkWinTrading; PRC compliance unchanged (generic shipping-terms education, vector graphics, no people/flags/maps/politics).
