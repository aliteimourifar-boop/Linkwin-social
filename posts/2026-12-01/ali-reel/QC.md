# QC — 2026-12-01 Reel (Ali's ship video, edited)

## China compliance
- [x] EN only (this Reel). Strictly commercial: LinkWin's trade work (sourcing, OEM/ODM, ferroalloys, medical equipment, shipping from China). No politics, leaders, protests, sanctions, trade-war framing, religion, ethnic issues, or territorial language.
- [x] No maps. No invented statistics, ship names, ports, or route claims. "CHINA → WORLD" is a generic trade tag, not a claim about this vessel or a specific corridor.
- [x] "Guangzhou · China" is the company's actual base. "Hong Kong, China" is not used here (not mentioned).
- [x] Caption is commercial and factual. No misleading market claims.

## Footage and music (Ali, 29 Nov)
- [x] Original drone footage is intact: not cropped, retimed, cut, replaced, or heavily recoloured. Light polish only (lanczos upscale 720×1280 → 1080×1920, contrast 1.03 / brightness +0.006 / saturation 1.04, gentle vignette, fine film grain).
- [x] Original soundtrack removed and replaced (Ali, 29 Nov 01:46: the original song may be copyrighted). New track is licence-clear for commercial social use.

## Music
- Title: Deep Urban
- Artist: Eugenio Mininni
- Source: Mixkit, https://assets.mixkit.co/music/623/623.mp3 (listed at https://mixkit.co/free-stock-music/house/ and https://mixkit.co/free-stock-music/deep-house/)
- Licence: Mixkit Stock Music Free License — commercial and non-commercial use on social media video posts is allowed; attribution is not required, but the track is credited in caption.txt and photos/CREDITS.md. Licence pages saved in `audio/`. The full source MP3 is not stored in this public repo (the licence does not allow redistributing the item as a standalone music track). Trimming, a short fade and loudness normalisation for use inside this video are treated as permitted modification of a Music Item in a larger video work, not as a music-only remix.
- Production: human-produced in Logic Pro X (metadata: `encoded_by: Logic Pro X`, date 2019-02-09). Not synthesized or AI-generated.
- Edit: started on a downbeat at 115.914 s of the 288.7 s track (librosa 123.05 BPM), duration 71.700 s, 0.25 s fade in, 2.00 s fade out from 69.70 s (end card). Loudness-normalised to −14.00 LUFS, true peak −3.38 dBTP on the WAV; after AAC encode the Reel measures I = −14.05 LUFS, TP = −2.62 dBTP (target I = −14, TP < −1).
- Why this track: atmospheric, rhythmic deep house at 123 BPM with a driving sub/bass (spectral balance close to the original clip), a real arranged 4:49 production rather than an 8-bar loop, and a clean Mixkit social-commercial licence. Pixabay (which had closer “chopped vocal” / Arabian–Persian house candidates) was blocked by Cloudflare from this box, as on 28 Nov.

## Overlay timings (video time; snapped to Deep Urban downbeats, bar ≈ 1.9505 s)
| Window | In | Out | Text |
|---|---|---|---|
| Intro | 1.950 | 11.703 | LINKWIN TRADING / GUANGZHOU · CHINA |
| Title 1 | 13.653 | 19.505 | INTERNATIONAL TRADE / From factory to port / to your door |
| (no large text) | 19.5–42.9 |  | Crew close-up; side logo only |
| Title 2 | 42.911 | 50.712 | WHAT WE HANDLE / Sourcing · OEM/ODM / Ferroalloys · Medical equipment |
| Title 3 | 50.712 | 58.200 | LINKWIN TRADING / Shipping from China, handled end to end / CHINA → WORLD |
| End card | 64.366 | 71.700 | Seal signature + linkwinco.com |

## Logo
- Official seal + 链赢贸易 / LinkWin Trading wordmarks, single-tone off-white, "seal signature" treatment (no box or tab).
- Small lockup, lower left, x=56 y=1510 — inside Reels safe zones (below top 220 px, above bottom 320 px, left of the right-side button column). Present from ~0.4 s; fades out as the end card comes in.
- End card lockup is left-aligned in the upper water (y≈250), clear of the tug mast.

## Technical
| | Reel (feed) | Story |
|---|---|---|
| File | `2026-12-01-from-factory-to-port-en.mp4` | `2026-12-01-from-factory-to-port-en-story.mp4` |
| Picture | 1080×1920, 30 fps, H.264 High, yuv420p, bt709, 2151 frames | 1080×1920, 30 fps, H.264 High level 4.1, 1770 frames |
| Duration | 71.700 s (matches source) | 59.000 s (0.00–59.00, video+audio fade from 58.20) |
| Audio | AAC 44.1 kHz stereo, 71.700 s, −14.05 LUFS, TP −2.62 dBTP | AAC 44.1 kHz stereo 128k, 59.000 s, faded with picture |
| Cover | `2026-12-01-from-factory-to-port-en-cover.jpg` 1080×1920, frame at 16.20 s (title 1 + container stacks) | — |

- [x] Nothing clips; typography stays in the sky/water band; no overflow into Story/Reels unsafe zones.
- [x] Overlays look premium and restrained (no lens flares, no heavy glows). Soft warm sky glow only at title/end-card ins. Gentle late veil under the end card; footage remains visible.
- [x] Eight QC frames in `/workspace/ali-reel-frames/`.
- [x] Not published (Windsor/Instagram not called). For the 1 Dec 2026 daily run only.
