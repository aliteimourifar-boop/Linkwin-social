# Music — 13 Dec 2026 Persian Reel
- Track: "Turn This Up a Little Louder!" — Michael Ramir C. — pop, ~120 BPM (bar 2.0 s)
- Source: Mixkit 1048, https://assets.mixkit.co/music/1048/1048.mp3
- Licence: Mixkit Stock Music Free License (https://mixkit.co/license/#musicFree)
- Segment: 2.020–28.020 s of the track (26.0 s), aligned so scene cuts at 4/8/12/16/20 s fall on bar lines.
- Mix: music only (Persian voiceover could not be generated — ElevenLabs quota exhausted), so no ducking was applied.
- Loudness (decoded AAC of final MP4): Reel −14.8 LUFS integrated, true peak −1.7 dBTP; Story −14.8 LUFS, true peak −1.6 dBTP.

## Update 13 Dec 2026 ~21:45 Asia/Shanghai — Persian voiceover added
- Voiceover: ElevenLabs voice Behdad (voice_id VRh7JKjRinXloWyY9m6H), model eleven_v3, script reel/vo-fa.txt unchanged (404 characters, 404 credits). Raw take audio/vo-fa-behdad.mp3 = 36.64 s; word alignment in audio/vo-fa-behdad-words.json.
- Timing: the raw VO (36.6 s) was longer than the 26 s cut, so it was time-stretched to 1.26x with ffmpeg rubberband (pitch preserved) → 29.08 s (audio/vo-fa-behdad-126.wav). The Reel was extended from 26.0 s to 30.0 s (15 bars of 2.0 s); scene cuts stay at 4/8/12/16/20 s on bar lines, and the end card (20–30 s) continues the same aerial shot from the original Pexels clip.
- Music segment: 2.020–32.020 s of Mixkit 1048 (30.0 s), 12 ms fade-in, 1.6 s fade-out from 28.4 s.
- Mix: music at 0.9 gain, sidechain-ducked by the VO (threshold 0.05, ratio 4, attack 20 ms, release 300 ms), about −12 dB under speech, recovering in pauses; VO high-passed at 75 Hz and loudness-normalised before the mix. Final loudnorm to −14 LUFS.
- Loudness (decoded AAC): Reel −14.1 LUFS integrated, true peak −1.6 dBTP; Story −14.2 LUFS, true peak −1.5 dBTP.
