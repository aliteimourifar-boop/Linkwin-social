# QC — 2026-12-08 (Tue), @linkwinco daily run

## Carousel “Customs Tally” — China’s imports outpace exports (GACC Jan–Nov 2026)
Order FA → EN → RU → AR + sources slide (random first = FA, ≠ EN of 7 Dec). Script: scripts/2026-12-08-imports-outpace.py.

### PRC compliance (per language) — PASS
- FA: official GACC data via Xinhua; commercial/neutral; no politics, sanctions, map, flag, leaders, religion, ethnicity, Israel. PASS
- EN: same facts; partner-country breakdown (incl. US), trade-surplus and tariff/friction commentary from Reuters/CNBC deliberately omitted. PASS
- RU: same, neutral wording. PASS
- AR: same, neutral wording. PASS
- Sources slide / caption: Xinhua CN + EN URLs only; photo credit. PASS
- Photo: Tianjin Port container terminals (Arrorro 2011, CC BY-SA 3.0), illustrative, no map. PASS

### Facts vs sources (fetched 8 Dec 2026; copies in posts/2026-12-08/sources/)
- 49.8 trn yuan, +20.8% (Jan–Nov) — Xinhua CN + EN ✔
- Imports 20.93 trn, +24.6%; exports 28.87 trn, +18.1% — Xinhua CN ✔
- 6.5 points = 24.6 − 18.1 (arithmetic; CFi.cn same figure) ✔
- Mechanical & electrical imports 9.08 trn, +35.8%, 43.4% of imports — Xinhua CN ✔
- November 4.99 trn, +27.8% — Xinhua CN ✔
- Double-digit import growth: metal ores, copper products (铜材), durian, salmon — Xinhua CN ✔
- Tip (HS codes/documents) is general advice, no figure.
- Dates: 8 Dec 2026 = ۱۷ آذر ۱۴۰۵ (7 Dec was 16 Azar per log) ✔

### Rendering — PASS (viewed every slide)
- tools/render.py strict: all 5 slides OK (no overflow, fonts loaded, image loaded) after fixing a big-number overflow on AR/EN in the first pass.
- FA: Vazirmatn, ZWNJ (ماشین‌آلات، می‌فروشید، شین‌هوا، ارائهٔ), Persian digits, Solar Hijri date, RTL; bars fill from the right.
- AR: IBM Plex Sans Arabic, letter-spacing 0 on Arabic, RTL, numerals isolated with <bdi>.
- RU: Unbounded + Inter Cyrillic render correctly; NBSP before %.
- Logo: tools/linkwin_mark.py signature (seal #AC3E33 + paper wordmarks) in the footer + 4.5% echo; no badge/box.
- Sizes: 5 × JPEG 1080×1350, 214–246 KB each (< 8 MB).

### Caption — PASS
- posts/2026-12-08/caption.txt: 2025 chars (≤ 2200); sections FA 420 / EN 474 / RU 465 / AR 438 in slide order; labels FA/EN/RU/AR, no flags, no markdown; CTA + linkwinco.com; 5 hashtags ending #LinkWinTrading.

### Design vs recent (design-log) — PASS
Dark harbour-navy + copper duotone band and tally bars; Unbounded/Inter. Differs from Inland Counterfoil (7 Dec, tea ticket), Pier Plate (6 Dec, limestone), Open Reach (5 Dec, pale horizon), Yard Staff (4 Dec).

## Reel + Story — reserved “Free Slot” remake (OVERRIDES 2026-12-08)
- `git diff 1f6388f -- posts/reserved-freight-rates-free-slot` is empty: mp4, story mp4, cover and caption.txt unchanged since the override commit 1f6388f. ✔
- No new Reel/Story made. Harbour Plates, ship-deck v1/v2 and WeChat Story not used.
- Reel file 70.0 s / 50.3 MB; Story file 55.07 s / 43.5 MB (under 60 s, no split).

## Published (Windsor, @linkwinco 17841478603045856; commit-pinned URLs at 61545eb, all HTTP 200)
- carousel 18102878630233706 · reel 18062694116649069 · story 17907246537370715
