# LinkWin daily Instagram run — RUNBOOK (Grok Bot pipeline, from 13 Nov 2026)

This is the end-to-end procedure for one daily run. **PLAYBOOK.md is the creative and editorial standard; this file is the
mechanics.** If they disagree on mechanics (paths, tools, commands), this file wins.

Account: Instagram @linkwinco · Windsor connector `instagram` · account id `17841478603045856`.
Repo: `aliteimourifar-boop/Linkwin-social` (public; raw URLs are what Instagram fetches).
**Output per publishing day (from 13 Dec 2026, per Ali's 12 Dec 2026 pivot — see the next section):** ONE 100% Persian carousel
(4–5 slides, 1080×1350 JPEG) + ONE 100% Persian Reel (15–30 s, 1080×1920 MP4, Persian voiceover + burned-in Persian subtitles),
plus the same Reel as a Story (`*-story.mp4`). Publishing days: Saturday, Sunday, Monday, Tuesday, Thursday.
The older lines in this file ("4 feed posts + 4 Stories", "four-language carousel + English Reel") are history only.

## CURRENT FORMAT — 100% PERSIAN @linkwinco (Ali, 12 Dec 2026; effective Sunday 13 Dec 2026)
This section overrides every older format, language, schedule and subtitle rule in this file, PLAYBOOK.md and HANDOFF.md where they conflict.
All Hard Rules stay in force (PRC compliance, no Israel content, no invented facts, no editing/deleting/settings changes without Ali).

### Accounts and languages
- `@linkwinco` (Windsor connector `instagram`, account `17841478603045856`) is now **100% Persian**: every slide, on-screen text, voiceover, subtitle and caption is native Persian. The 18 Nov format (four-language carousel + English Reel) is retired.
- A separate, clean **English** page will be launched later by Ali. When it exists, publish it through **Buffer Free** (up to 3 channels; Thai Narak uses one). **Never add it to Windsor**: the Windsor free plan holds only 1 Instagram account, and reconnecting can drop the other account. Do not create, connect or publish to the English page until Ali asks.

### Schedule (from Sunday 13 Dec 2026)
- **5 publishing days per week: Saturday, Sunday, Monday, Tuesday, Thursday.** Content live around 9:00 PM Asia/Shanghai (4:30 PM Tehran); the job starts about 8:15–8:30 PM.
- **Wednesday and Friday are planned rest days**: no run, no post, nothing logged, and nothing backfilled later.
- On a publishing day: if `posted-log.md` already has today's date, skip and send no message. A missed publishing day is logged `SKIPPED` and not backfilled.
- Mondays still pull 7- and 30-day Windsor analytics (section 8), judged on organic health (see below).

### 1. Persian carousel (1080×1350, 4–5 slides)
- Native Persian only: **Vazirmatn**, `dir="rtl"`, correct ZWNJ (می‌شود، بسته‌بندی), Persian digits (۰–۹), Solar Hijri dates (13 Dec 2026 = ۲۲ آذر ۱۴۰۵), no letter-spacing.
- **Slide 1**: a sharp buyer question or practical pain-point hook (e.g. «هزینه ارسال یک پالت از گوانگژو چقدر است؟»).
- **Slides 2–4**: verified commercial facts / practical steps; every figure from a source fetched that day.
- **Final slide**: a high-intent **Save / Send / Comment / DM** call to action (e.g. «ذخیره کنید برای سفارش بعدی»، «برای همکار یا ترخیص‌کارتان بفرستید»، «نام بندر مقصد را در دایرکت بنویسید») together with `linkwinco.com` and the subtle `tools/linkwin_mark.py` mark.
- Caption (Persian, ≤ 2,200 characters, no markdown, no flag emojis): hook → facts → tip → natural Persian buyer search keywords worked into the prose (e.g. واردات از چین، باربری از چین، تأمین کالا از گوانگژو، حمل کانتینری; hashtags no longer drive reach) → Save/Send/DM CTA → `linkwinco.com` → sources fetched the same day → music/footage credits where relevant → 4–6 hashtags ending `#LinkWinTrading`.
- Publish with `create_carousel_post` (`image_urls`, `caption`).

### 2. Persian Reel (15–30 s, 1080×1920) + Story
- **Picture**: live-action commercial-use footage (Pexels License, or Mixkit clips verified as Stock Video Free License — never "Personal Use only" clips) with crisp animated Persian data/card overlays. Never Ken Burns still plates, never primitive geometric or typographic grids. Each video must be visually unique: vary from the last 7 entries in `video-log.md` and never repeat on-screen typography or lines from a previous Reel. Credit footage in `photos/CREDITS.md`.
- **3-second hook**: the first three seconds open on a sharp Persian buyer question or pain point, spoken and shown.
- **Persian voiceover** via **ElevenLabs** (professional, natural Persian delivery). Save the script in `posts/YYYY-MM-DD/reel/vo-fa.txt`.
- **Burned-in Persian subtitles** in Vazirmatn, RTL-correct, synced to the voiceover, kept clear of the Reels safe zones: below the top 220 px, above the bottom 320 px, and clear of the right-side UI column (keep subtitle text roughly within x 88–940). Subtitles are now required (this replaces the 6 Dec "no VO subtitles unless Ali asks" line).

### Reel text safe zones (Ali, 13 Dec 2026 — standing)
After the 13 Dec Persian FOB/CIF Reel, Ali required every on-screen line (designed overlays, faint background words, and burned-in subtitles) to stay fully inside the 1080×1920 frame with a clear margin, remain readable in the Instagram not-fully-open / feed crop (centered 4:5 of 9:16 ≈ y 285–1635), and stay clear of the full-screen top UI (~220 px), the right-side heart/comment/share rail (~x 900–1080), and the bottom caption/username zone (~below y 1600). Practical margins that passed QC on the v2 fix: overlays right edge ≤ 880, subtitles right edge ≤ 860, left ≥ 100; wrap long Persian lines rather than shrinking past legibility; do not put a second CTA/URL in the end-card subtitle when the end card already shows them. Logo stays lower-left (left 88, top 1478, seal 50, all-white #F6F3EC ~66%).

- **Music**: a real, professionally produced commercial-use track (Mixkit, FMA CC BY/CC0, or Scott Buckley CC BY — Pixabay returns 403). Never AI-generated or synthesized, never a sad track (rejected: Ketsa "Black Screen", Scott Buckley "Chronicle"), never a track already used or rejected. Duck it cleanly under the voiceover; overall about −14 LUFS, true peak under −1 dBTP; cut on musical phrases. Credit the track in the caption and `photos/CREDITS.md`. If no suitable track can be obtained, post the carousel only and tell Ali.
- **Logo**: all-white `#F6F3EC` (seal and wordmark), about 66% opacity, drop-shadow only, no red seal and no red glow, via `tools/linkwin_mark.py`, lower-left: left 88 px, top 1478 px, seal height 50 px.
- Publish with `create_video_post` (`video_url`, `cover_url`, Persian `caption`, `share_to_feed: true`), then `create_story` with the `*-story.mp4` encode (same Story encode settings as before).
- When eligible, Trial Reels (shown to non-followers first) may be used to test Reels; that is an in-app step for Ali, not something Windsor publishes.

### 3. Analytics context
- About 1,000 of the existing `@linkwinco` followers came from a November 2026 SMM package (followers + automatic likes/shares), now stopped. Judge organic health on **organic, non-panel reach, comments, saves, sends/shares, profile visits and real follower change**, not on raw likes or the follower count. Report panel-inflated figures separately.

### 4. Report to Ali (publishing days)
Carousel topic and hook, Reel subject and art direction, voiceover voice, music track and artist, the three media ids, and any problem. Mondays add a short analytics note.

## OPERATING MODE — @linkwinco_en INTERIM MANUAL DELIVERY + ARCHIVED-TOPIC REUSE (Ali, 13 Dec 2026)
This section adds to the 12 Dec 2026 Persian format above; it does not replace it. All Hard Rules stay in force.
- **@linkwinco (100% Persian)** auto-publishes on **5 days a week: Saturday, Sunday, Monday, Tuesday, Thursday**, around 8:30–9:00 PM Asia/Shanghai, through Windsor (`instagram`, account `17841478603045856`): Persian carousel + Persian Reel + Story.
- **@linkwinco_en (100% English):** the page exists, but Buffer Free OAuth is currently blocked by Instagram's restriction on new accounts (the Instagram Allow page returns "Sorry, something went wrong"). Until Buffer connects, **each scheduled publishing run also prepares the English post package** and **delivers it directly to Ali in chat** so he can upload it manually:
  1. the finished media: 1080×1350 carousel slides (PNG/JPEG, in order) or the 1080×1920 Reel MP4;
  2. the ready-to-paste English caption (plain text, ≤ 2,200 characters, no markdown, no flag emojis, hook → facts → tip → CTA with `linkwinco.com` → same-day sources → credits → 4–6 hashtags ending `#LinkWinTrading`);
  3. a short manual-upload note (carousel or Reel, slide order, suggested time).
  English content follows the same Hard Rules, QC and evergreen/educational mix. Never add @linkwinco_en to Windsor.
- **Once Buffer connects** @linkwinco_en, switch @linkwinco_en to automated Buffer publishing and stop the manual chat delivery (confirm the switch with Ali first).
- **Archived-topic reuse:** see `archived-reuse-backlog.md`. On each run, re-check the live @linkwinco media (Windsor `instagram` media read; Windsor Free covers only the last 30 days) against `posted-log.md`, because Ali is archiving more old posts on 13–14 Dec 2026. Add newly missing feed posts to the backlog with the audit date. Evergreen archived topics may be rebuilt fresh (never re-upload old files, refresh all figures) for both @linkwinco (Persian) and @linkwinco_en (English).

## DAILY FORMAT (from 18 Nov 2026, set by Ali on 17 Nov; overrides any older "4 feed posts + 4 Stories" wording below) — SUPERSEDED on 12 Dec 2026 by the Persian format above; kept for history

## VIDEO CREATIVE DIRECTION (Ali, 23 Nov 2026), overrides "in the style approved on 17 Nov"
"Your videos are starting to look too similar. Be much more creative and experimental with each new video. Avoid repeating the same templates, animations, transitions, music and visual styles. Explore fresh, modern graphic designs, diverse visual concepts, premium-quality animations and professional background music that matches the topic and mood. Give every video its own unique identity while maintaining a consistent, high-end corporate image for LinkWin."
- Read video-log.md first; today's video must differ from the last 7 on art direction, layout, palette, fonts, animation, transitions, music and structure. Write the renderer fresh each day.
- Commit to one named art direction per video (Swiss grid, kinetic type, editorial, isometric/3D-style, data-viz, blueprint, documentary photo/footage, duotone, cinematic letterbox, market terminal, macro material textures and so on).
- Premium motion: proper easing, motion blur, clean grids, quality fonts, no jitter or banding.
- Music (UPDATED by Ali, 28 Nov 2026: self-made music sounded artificial): NEVER compose/synthesize music (no FluidSynth, SoundFont, MIDI, script or AI music). Use only a real, professionally produced, human-recorded track licensed for commercial social use (Pixabay Music, FMA CC BY/CC0), licence saved and credited, different genre/artist/tempo from the last 7, cut on musical phrases, beat-synced, -14 LUFS, TP < -1 dBTP. No suitable track = carousel only, tell Ali.
- Real licensed imagery or footage only, credited. Constant brand layer: subtle LinkWin mark + linkwinco.com end card styled to the concept.
- QC: compare 6-8 frames against the previous 3 videos; redesign if it reads as a variation. Log the entry in video-log.md.

## REEL VISUAL BAR AND LOGO (Ali, 6 Dec 2026) — retain and apply on every future Reel
Ali deleted a published one-off (Harbour Plates) the same afternoon and asked that we hold onto the experience from making these posts.

- A feed Reel must be a proper motion video or animation befitting a professional trading company: objects, spaces and type actually move and are staged over time. If that bar cannot be met, do not post.
- Rejected as unprofessional (do not use as the main treatment): typographic grids, primitive geometric or clip-art animation, and cinematic still plates with Ken Burns (stringing photos or stills together).
- One-offs always preview with Ali before publish. A QC-passed daily Reel may still go out when the daily routine is running, but only if it meets this bar.
- Do not repeat on-screen typography from a previous Reel. The 1 Dec lines “LinkWin ships your cargo / from anywhere in China” and “To any destination / worldwide.” are retired.
- Logo on Reels: official signature from `tools/linkwin_mark.py` only; never a pasted badge or white box. For footage and motion films, use an all-white highlighted mark (seal and wordmark both `#F6F3EC`, about 66% opacity, subtle drop-shadow, no red seal and no red glow). Place it on the 1 Dec lower-left grid: left 88 px, top 1478 px, `--lw-sig-h:50px`, clear of the 220 px Instagram Reels top chrome and the bottom caption zone. Do not put a red or any mark under the account name / “Original audio” UI (Ali deleted the 6 Dec ship-deck v1 for that). Seal red `#AC3E33` may be a restrained design accent, not a top-corner badge on live footage.
- Music: still only a real professionally produced licensed track (Mixkit, FMA CC BY/CC0, or Scott Buckley CC BY — Pixabay returns 403 from the box). Never reuse a track already used or rejected. Cut on phrases, about −14 LUFS, true peak under −1 dBTP.
- Keep on-screen text below the 220 px top zone (about y 262). No overlapping captions or dirty typography dissolves.
- Subtitles (updated 12 Dec 2026): Persian Reels now carry a Persian voiceover with burned-in Vazirmatn subtitles, clear of the top 220 px, bottom 320 px and right-side UI (see CURRENT FORMAT above). The earlier "no VO subtitles unless Ali asks" line applied to the English Reels.


Each day published (18 Nov – 12 Dec 2026; superseded by the Persian format above):
1. **ONE carousel post** (`create_carousel_post`, params `image_urls` [2–10 JPEG URLs, 4:5, under 8 MB each] + `caption`) holding the day's topic in all four languages: one 1080x1350 slide per language (EN, FA, RU, AR), plus an optional sources/CTA slide.
   - The **first slide's language rotates at random** each day. Pick a random order with the first language differing from yesterday's first language (check posted-log.md), and log the order.
   - **One combined caption**, at most 2200 characters total: a short, native section per language in the same order as the slides (about 400–480 characters each, each with a 1–2 line hook, key facts and source names), then the shared hashtags, CTA and linkwinco.com. Write each section natively; FA and AR are RTL.
2. **ONE short English video** (Reel) in the style Ali approved on 17 Nov (posts/2026-11-17/reel/, scripts/2026-11-17-reel.py): 1080x1920, about 15–30 s, motion graphics, real licensed photos, original or license-clear music, fast hook, the subtle integrated LinkWin mark at the end, and loop-friendly. Content should be an engaging, educational trade, shipping or sourcing format (quiz, "X vs Y", top-N, how-it-works, key numbers); it may follow the carousel topic or be its own. Publish it with `create_video_post` (`video_url`, `cover_url`, `caption` in EN, `share_to_feed: true`).
3. **The same video as a Story**: `create_story` with `video_url` pointing at a Story encode (`ffmpeg ... -c:v libx264 -pix_fmt yuv420p -b:v 5M -maxrate 6M -bufsize 10M -g 30 -c:a aac -b:a 128k -ar 44100 -movflags +faststart`, saved as `*-story.mp4`). The full-bitrate reel file failed as a Story on 17 Nov.
No separate per-language feed posts and no image Stories any more.

## PRC legal & political compliance (HARD RULE, set by Ali 15 Nov 2026)

Every topic, caption (in any language), image, map, hashtag and source must strictly comply with the laws, regulations and government policies of the People's Republic of China.
- Never publish anything that is or could be read as anti-China, hostile toward China, or politically sensitive: no criticism of Chinese government or policy, no territorial/sovereignty issues, no maps that differ from China's official position, no hostile sanctions/trade-war framing, no protests, sensitive historical/political events, leaders, religion or ethnic issues.
- Keep content strictly commercial, neutral and factual. Prefer Chinese official and mainstream sources (Xinhua, PBOC, MOFCOM, GACC, China Daily, recognised trade press).
- Extreme caution: if in any doubt about a topic, wording, image or map, drop it and pick a safer topic.
- QC.md must include an explicit compliance check line for every language before anything is published (from 13 Dec 2026: for the Persian content).
- Also avoid content about Israel, which is sensitive for Persian and Arabic audiences.

## 0. Setup (once per box; skip if already done)
```bash
pip install --user --break-system-packages playwright pillow   # uses system Chrome, no browser download
# optional: system Vazirmatn as a fallback (templates load the woff2 from fonts/ anyway)
curl -sL -o /tmp/vaz.zip https://github.com/rastikerdar/vazirmatn/releases/download/v33.003/vazirmatn-v33.003.zip \
  && unzip -oq /tmp/vaz.zip 'fonts/ttf/*' -d /tmp/vaz && mkdir -p ~/.local/share/fonts && cp /tmp/vaz/fonts/ttf/*.ttf ~/.local/share/fonts/ && fc-cache -f
```
Clone / update (token is in env var `GITHUB_LINKWIN_TOKEN`, fine-grained, Contents read/write on this repo only).
**Never print the token, never put it in a remote URL, git config or any file.** Pass it per command:
```bash
gitw() { git -c http.extraHeader="Authorization: Basic $(printf 'x-access-token:%s' "$GITHUB_LINKWIN_TOKEN" | base64 -w0)" "$@"; }
[ -d /workspace/Linkwin-social ] || gitw clone https://github.com/aliteimourifar-boop/Linkwin-social.git /workspace/Linkwin-social
cd /workspace/Linkwin-social && gitw pull --ff-only
```
(`Authorization: Bearer` does not work for git-over-HTTPS; use the Basic `x-access-token` form above.)

## 1. Research (pick ONE topic)
1. Read `posted-log.md` (last 14 days) and `design-log.md`. Do not repeat a topic, headline or angle.
2. WebSearch/WebFetch, last ~48 h, credible sources only (government/official, Xinhua, Reuters, major business press,
   industry bodies such as Drewry, SMM, Mysteel). Rotate categories per PLAYBOOK.md (ferroalloys/metals are the flagship).
   If a site blocks WebFetch, `curl -sL -A "Mozilla/5.0"` the same public page.
3. Write down every figure/date with its source URL and publication date. **Nothing goes on an image or in a caption
   that is not in a source fetched today.** If nothing verifiable and useful turned up, do an evergreen how-to instead.

## 2. Write
- From 13 Dec 2026 everything is written in native Persian (see CURRENT FORMAT). The per-language notes below are kept for reference.
- Per language: headline (≤10 words), ≤45 words of on-image text, caption (hook → bullets → why it matters → practical tip
  → CTA with linkwinco.com → source line → 4–6 hashtags ending `#LinkWinTrading`), ≤2,200 characters, no markdown.
- FA: natural Persian business prose, Persian digits, Solar Hijri dates (check: 9 Nov 2026 = 18 Aban 1405).
  AR: Western digits, wrap Latin/digits in `<bdi>` on images. RU: thin/no-break space before %, dd.mm.yyyy.
- Store captions in `posts/YYYY-MM-DD/posts.json` (`[{lang, image_url, caption}]`) and `posts/YYYY-MM-DD/captions.md`.

## 3. Design + render
1. Photo (preferred): search Wikimedia Commons via the API (no key needed), keep only commercial-use licences
   (CC0, CC BY, CC BY-SA, PD) with ≥2,400 px on the long side, avoid identifiable people:
   `https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrnamespace=6&gsrsearch=<terms>&prop=imageinfo&iiprop=url|size|extmetadata|mime&iiurlwidth=400`
   (send a User-Agent). Download the original, resize to ≤3000 px, save in `photos/`, add a line to `photos/CREDITS.md`,
   credit photographer + licence on the image and in the caption. Never use AI imagery for photos; if an AI background is
   ever unavoidable, it must contain no text, and all text is set in HTML.
2. Write `scripts/YYYY-MM-DD-<slug>.py` (creative brief + facts in the docstring, see `scripts/2026-11-13-apec-trucks.py`
   as the reference). It writes `templates/YYYY-MM-DD-<slug>-<lang>.html` and renders each one:
   ```bash
   python3 tools/render.py templates/<file>.html posts/YYYY-MM-DD/<file>.jpg feed           # 1080x1350
   python3 tools/render.py templates/<file>.html posts/YYYY-MM-DD/<file>-story.jpg story    # 1080x1920
   ```
   Day scripts should render both modes (see `scripts/2026-11-13-apec-trucks.py`: `python3 scripts/YYYY-MM-DD-<slug>.py` does feed + story; pass `story` or `feed` to do one).
   `tools/render.py` adds `class="story"` to `<html>` in story mode; style `html.story` for a true 9:16 recomposition
   (same photo, headline, graphic and seal signature, re-laid-out for vertical — not a letterboxed 4:5). Keep all text
   and the logo out of the top 200 px and the bottom 250 px (content between y=200 and y=1670).
   `tools/render.py` waits for fonts and images, and reports (exit 2 unless `--no-strict`) any text element outside the
   canvas, horizontally clipped text, a web font that failed to load or a broken image.
   Fonts: `brand/fonts.css` (Playfair, Cormorant, Manrope, Oswald, IBM Plex Sans/Arabic, Space Grotesk, Noto Naskh/Kufi
   Arabic, Lalezar, **Vazirmatn**). Arabic-script faces have no Latin: stack a Latin face after them. RTL: `dir="rtl"` on `<html>`.
3. Logo — **default treatment "Seal signature + echo" (Ali, 13 Nov 2026: integrated, never pasted on; no white box/tab)**.
   Use `tools/linkwin_mark.py` in every day script:
   ```python
   sys.path.insert(0, os.path.join(ROOT, "tools")); from linkwin_mark import MARK_CSS, signature, echo
   # put MARK_CSS in the <style>, signature() on the layout grid (footer cell or masthead), and optionally
   # echo("right"|"left", bottom, inset) inside a position:relative; overflow:hidden panel/section
   ```
   - signature = official seal as a single-colour vector in seal red `#AC3E33` (`--lw-seal`), a hairline rule, and the
     official 链赢贸易 / LinkWin Trading wordmarks in the design's text tint (`--lw-ink`); seal height `--lw-sig-h` (≈60–70 px feed).
     On light designs set `--lw-ink` to the ink colour; the seal may also go tone-on-tone (e.g. paper tint) if red clashes.
   - echo = the same seal very large and faint (`--lw-echo-op` 4–7 %, `--lw-echo-size`), cropped by an edge, behind content.
   - RTL: `dir="rtl"` mirrors the signature automatically; pass `echo("left")` for FA/AR.
   - Vectors live in `brand/mark/` (`linkwin-seal.svg`, `linkwin-logo-full.svg`, `linkwin-wordmark-cn.svg`, `linkwin-wordmark-en.svg`),
     traced 1:1 from the official transparent files `brand/mark/source-*.png` (linkwinco.com/assets/img/seal-light.png,
     logo-full-light.png) by `tools/trace_logo.py`. Never redraw, distort or re-letter them; vary placement, size and tint only.
   - QC: crop the logo area at 100 % and check edges are crisp, the wordmark is legible, nothing sits on a box.

## 4. QC (all must pass before anything is published; includes the PRC compliance check above)
Open every JPEG with the Read tool (also a 100 % crop of the RTL text) and tick:
- [ ] Facts: every number/date/name on image and caption matches a source fetched today; source line present.
- [ ] Language: reads natively; no literal translation; FA digits/Solar Hijri; AR digits; RU typography.
- [ ] RTL: FA/AR right-aligned, letters joined, ZWNJ correct (e.g. می‌شود), Latin/digits in correct order, no letter-spacing.
- [ ] No clipping/overflow/fallback glyphs (`tools/render.py` printed OK).
- [ ] Logo: `linkwin_mark` signature (traced official mark), crisp at 100 % crop, wordmark legible, no box/tab, integrated in the grid.
- [ ] Design: differs from the last 3 days (tone, palette, layout, headline face, logo treatment) per design-log.md.
- [ ] Photo licence recorded in photos/CREDITS.md and credited.
- [ ] Caption ≤2,200 chars, 4–6 hashtags ending #LinkWinTrading, linkwinco.com included.
- [ ] JPEG, 1080×1350, < 8 MB.
- [ ] Stories: JPEG, exactly 1080×1920, < 8 MB; text and logo clear of the top 200 px and bottom 250 px; same RTL / type / logo checks as the feed; 9:16 recomposition, not a letterboxed feed.

## 5. Push + verify URLs
```bash
git add -A && git -c user.name="Mika (Grok Bot)" -c user.email="bot@linkwinco.com" commit -m "YYYY-MM-DD: <topic> (FA carousel + FA reel + story)"
gitw push origin main
for kind in "" "-story"; do
  for l in en fa ru ar; do u="https://raw.githubusercontent.com/aliteimourifar-boop/Linkwin-social/main/posts/YYYY-MM-DD/YYYY-MM-DD-<slug>-$l$kind.jpg"
    curl -s -o /dev/null -w "$l$kind %{http_code} %{content_type} %{size_download}\n" "$u"; done
done
```
Every URL must return 200 with the right content type (carousel JPEGs `image/jpeg`; Reel, cover and Story files likewise). The 4-feed + 4-story loop above is the old format; from 13 Dec 2026 check the Persian carousel slides, the Reel MP4, its cover and the `*-story.mp4`. raw.githubusercontent.com can lag ~1–5 min after a push (CDN); retry, do not publish
until every file for the day passes.

## 6. Publish (only when Ali has approved the run or has switched on unattended publishing)
**From 13 Dec 2026:** on @linkwinco (`17841478603045856`) call `create_carousel_post` (Persian carousel), then `create_video_post` (Persian Reel, `share_to_feed: true`), then `create_story` (`*-story.mp4`). Count each as live only when a media id comes back. The per-language steps below are the old format, kept for reference.

Old format: Windsor MCP tool `execute_action`, one call per language, in order EN → FA → RU → AR.
First the four feed posts:
```json
{"connector": "instagram", "account": "17841478603045856", "action": "create_image_post",
 "params": {"image_url": "<raw URL>", "caption": "<caption from posts.json>"}}
```
Then, immediately after the four feed posts succeed, the four Stories (`create_story` has no caption):
```json
{"connector": "instagram", "account": "17841478603045856", "action": "create_story",
 "params": {"image_url": "<raw story URL>"}}
```
- Check each response for the new media id. Only count a post or Story as published if a media id is returned. If a call errors (permissions, Windsor plan/trial, Instagram rejection of
  the image), stop, do not retry in a loop until you have checked whether it went live, and report the exact error to Ali. A permissions error usually means reconnecting
  Instagram in Windsor.
- Windsor has no scheduling and no draft state: a successful call is live immediately.
- Verify: Windsor `get_data`, connector `instagram`, accounts `["17841478603045856"]`, fields
  `media_id, timestamp, media_product_type, media_permalink, media_caption`, `date_preset: last_7dT`; confirm 4 new FEED items (Stories expire in 24 h and may appear as STORY).

## 7. Log (so tomorrow does not repeat)
From 13 Dec 2026 log: `- YYYY-MM-DD · CAROUSEL (FA) · <topic, slide-1 hook> · <layout> · <sources with dates> · carousel <id> · REEL (FA) <art direction> · voice <voice> · music <track, artist, licence> · reel <id> · story <id>`.
Old format line:
Append one line to `posted-log.md`:
`- YYYY-MM-DD · <topic with key facts> · <layout> · <sources with dates> · feed EN <id>, FA <id>, RU <id>, AR <id> · stories EN <id>, FA <id>, RU <id>, AR <id>`
and one line to `design-log.md` (format at its top; replace "DRAFT" with the media ids once published). Commit + push.

## 8. Weekly analytics (Mondays)
From 13 Dec 2026 also pull the 30-day window, and judge organic health on organic non-panel reach, comments, saves, sends/shares, profile visits and real follower change (about 1,000 followers came from the stopped Nov 2026 SMM package; see CURRENT FORMAT › 3).
Windsor `get_data`, connector `instagram`, account `17841478603045856`, `date_preset: last_7dT`, fields such as
`media_id, timestamp, media_caption, media_reach, media_likes, media_saved, media_shares, media_comments` (post level) and
`reach, follower_count` (account level; follower growth only reports above 100 followers). Summarise best/worst post,
language and topic, and suggest one change. Save the summary to `analytics/YYYY-Www.md`.
