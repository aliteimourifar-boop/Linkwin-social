# Archived-post reuse backlog (@linkwinco)

First audit: **Sunday 13 Dec 2026, about 12:20 PM Asia/Shanghai**.
Ali said on 13 Dec 2026 that he has archived some earlier @linkwinco posts, will archive more later today and tomorrow, and wants the archived topics reused later in both Persian (@linkwinco) and English (@linkwinco_en).

## How this audit was done
- `git pull`, then Windsor `instagram` read (`media_id, timestamp, media_product_type, media_type, media_permalink, media_shortcode, media_caption`) for account `17841478603045856`, `date_from 2026-11-13` to `2026-12-13`. Rows were fetched by Windsor at 12:20 PM Asia/Shanghai on 13 Dec 2026.
- **Windsor Free only returns the last 30 days**, so posts published 6–12 Nov 2026 are outside its range (a request from 6 Nov is refused).
- Cross-check: the public profile embed `https://www.instagram.com/linkwinco_fa/embed/` shows **posts_count 58**. The account now appears publicly as **@linkwinco_fa** (same Windsor account id 17841478603045856).
- Stories are excluded (they expire after 24 h).

## Counts
| Item | Count |
|---|---|
| Feed posts recorded as published in posted-log.md (6 Nov–12 Dec; includes 4 later deleted by Ali) | 88 |
| Currently live feed posts on the profile (posts_count) | **58** |
| Live feed posts returned by Windsor, 13 Nov–12 Dec | 34 |
| Live feed posts dated 6–12 Nov (58 − 34) | 24 |
| Logged feed posts still live (32 in Windsor + 24 older) | 56 |
| Live posts not logged under that id (re-published copies, see notes) | 2 |

Reconciliation of the 88 logged feed posts: 56 still live + 4 deleted earlier by Ali + 1 duplicate carousel copy removed + 23 archived (identified) + 4 no longer live from 6–12 Nov (not identifiable) = 88.
Check: 28 posts were published on 6–12 Nov and 24 are still live, so **4 of those 28 are no longer on the profile**. Windsor cannot show which ones, and archived cannot be told apart from deleted. Ask Ali, or check again if the plan changes.

## Archived posts identified (logged as published, not live now, not previously deleted by Ali)

| Date | Format | Language | Media ID | Topic | Evergreen reuse? |
|---|---|---|---|---|---|
| 2026-11-13 | Single image | EN | 18120632980780259 | Shenzhen temporary truck restrictions for APEC week (16–20 Nov) | No — time-limited event news |
| 2026-11-13 | Single image | RU | 18115804561875014 | same | No |
| 2026-11-13 | Single image | AR | 17947533822380159 | same | No |
| 2026-11-14 | Single image | EN | 18114978232890716 | Settling trade with China in RMB gets easier (Indonesia RMB clearing bank; Guangdong cross-border RMB settlement) | Yes, as an evergreen "paying Chinese suppliers in RMB" explainer with fresh figures |
| 2026-11-14 | Single image | RU | 17974028526190756 | same | Yes (as above) |
| 2026-11-14 | Single image | AR | 18112914938181337 | same | Yes (as above) |
| 2026-11-15 | Single image | EN | 18081078461663363 | Silicomanganese: Yunnan dry season splits China's supply | Partly — ferroalloy explainers yes; dated prices must be refreshed |
| 2026-11-15 | Single image | RU | 17922819066242908 | same | Partly |
| 2026-11-15 | Single image | AR | 18144622369618289 | same | Partly |
| 2026-11-16 | Single image | EN | 17877257793637957 | 9th CIIE closes with record US$85.45 bn intended deals | Low — event news |
| 2026-11-16 | Single image | RU | 17919514611497644 | same | Low |
| 2026-11-16 | Single image | AR | 17997680262028652 | same | Low |
| 2026-11-30 | Reel (EN) | EN | 18390795847226534 | "That FTA tariff isn't automatic" — certificate of origin | **Strong** |
| 2026-12-02 | Reel (EN) | EN | 17916474645475125 | "Three cut-offs that miss the ship" (CY / SI / VGM) | **Strong** |
| 2026-12-04 | Reel (EN) | EN | 18086549771737578 | "How bulk cargo is actually weighed" (draft survey) | **Strong** |
| 2026-12-05 | Reel (EN) | EN | 17909448135655795 | "A shared box isn't always cheaper" (FCL vs LCL) | **Strong** |
| 2026-12-06 | Reel (EN) | EN | 18115545938250890 | "How is the cargo actually released?" (original B/L vs telex release vs sea waybill) | **Strong** |
| 2026-12-07 | Reel (EN) | EN | 18107423387544927 | "Bolt Witness" — container seal check vs B/L | **Strong** |
| 2026-12-08 | Reel (EN) | EN | 18062694116649069 | Freight-rates "Free Slot" remake (why the same 40ft box cost ~$1,400 vs >$10,000) | Medium — refresh rate figures |
| 2026-12-09 | Reel (EN) | EN | 18080180060466708 | "Heat Code" — how to read FeMn65Si17 (GB/T 4008-2024) | **Strong** (ferroalloys flagship) |
| 2026-12-10 | Reel (EN) | EN | 18454930912131930 | "Route Sheet" — ship to gate in four moves | **Strong** |
| 2026-12-11 | Reel (EN) | EN | 18348666499261374 | "Dock Scale" — chargeable weight (air ÷ 6,000; LCL 1 m³ ≈ 1,000 kg) | **Strong** |
| 2026-12-12 | Reel (EN) | EN | 17916192705579585 | "Sample Pull" — AQL sampling (ISO 2859-1) | **Strong** |

Pattern: on 13–16 Nov the Persian versions are still live and the EN/RU/AR versions are gone. From 30 Nov to 12 Dec every daily Reel is gone, while every carousel from 20 Nov onward is still live. This fits Ali archiving the non-Persian and English-Reel posts as the page moves to 100% Persian.

## Not counted as archived (notes)
- **Deleted earlier by Ali, do not republish:** 27 Nov Persian China–Iran Reel 18133082314848407 (reposted 29 Nov as 18356095153265627, still live); 1 Dec first ship Reel 18048655889827710 (re-posted with the approved caption as 18129972809309583, still live); 6 Dec Harbour Plates Reel 17991689099878154; 6 Dec ship-deck v1 Reel 17997655497061370.
- **6 Dec carousel:** logged id 18206032954391360 is not live, but the same Pier Plate carousel (route map) is live as **18104064959451698**, published 9:12 PM Asia/Shanghai on 6 Dec, before the logged copy. Windsor action history shows two carousel publishes that evening. Treated as a removed duplicate copy, not an archived topic.
- Reels still live: 17 Nov quiz, 20–24 Nov, 28 Nov, 29 Nov, 1 Dec ship Reel (repost), 6 Dec ship-deck v2.

## Reuse rules
- Rebuild fresh; never re-upload the old files. Follow the current format: Persian for @linkwinco, English for @linkwinco_en.
- Refresh every figure from a source fetched that day. Evergreen explainers (Incoterms-type how-tos, documents, containers, inspection) age best.
- Keep the PRC hard rule, no Israel content, no repeated topics within 14 days, and unique Reel identity (no repeated templates, typography or music).
- Mark a row as used (date + new media id) when it is rebuilt.

## Re-sync
Ali plans to archive more posts on 13 and 14 Dec 2026. On later runs, pull the live @linkwinco media from Windsor again, compare it with posted-log.md, and add any newly missing feed posts to the table above with the audit date. Posts from 6–12 Nov stay unverifiable through Windsor Free.

## Evening re-sync — 13 Dec 2026 evening
- Windsor instagram read for account 17841478603045856 succeeded again (evening, Asia/Shanghai). It returned 34 live media items dated 13 Nov–12 Dec 2026 (24 FEED, 10 REELS), the same set and count as the noon audit. No 13 Dec media exists yet.
- Live IDs not listed under the same ID in posted-log.md: 18104064959451698 (6 Dec duplicate carousel copy) and 18129972809309583 (1 Dec ship Reel repost). Both were already explained in the notes above.
- Every logged feed post from 13 Nov to 12 Dec that is missing from the live list is already in the table above. No newly archived feed posts were found, so no rows were added. Posts from 6–12 Nov remain unverifiable through Windsor Free.

## Re-sync — Monday 14 Dec 2026 (preparation run, about 9:00 PM Asia/Shanghai)
- Windsor `instagram` read for account 17841478603045856, `date_from 2026-11-14` to `2026-12-14` (read only). It returned **25 live media items** (21 FEED, 4 REELS). The 13 Dec evening re-sync had 34, so 11 items that were live on 13 Dec evening are gone, while the two 13 Dec posts (carousel 18142850668679144 and Reel v2 18120118094180262) are live.
- Public profile embed `https://www.instagram.com/linkwinco_fa/embed/` shows **posts_count 51** (58 at the 13 Dec noon audit).
- `date_from 2026-11-13` is refused by Windsor Free (older than 30 days), so the 13 Nov posts can no longer be checked. The 13 Nov FA Shenzhen APEC image 18134788525703793 is **not** claimed as archived from this read.

### Newly archived feed posts (live at the 13 Dec evening audit, not live on 14 Dec, logged as published, not previously deleted by Ali) — audit date 14 Dec 2026

| Date | Format | Language | Media ID | Topic | Evergreen reuse? | Audit date |
|---|---|---|---|---|---|---|
| 2026-11-17 | Reel | EN | 18197860372394937 | "Where are the world's top container lines from?" quiz | Partly — keep country-of-origin facts neutral | 14 Dec 2026 |
| 2026-11-20 | Carousel | RU/EN/AR/FA | 18110133617303826 | Two Chinese ports, two new milestones (Ningbo-Zhoushan, Guangzhou Nansha) | Low — dated milestone news | 14 Dec 2026 |
| 2026-11-20 | Reel | EN | 18117801137614845 | "China: then vs now" city/port comparisons | Partly — visual history piece | 14 Dec 2026 |
| 2026-11-21 | Reel | EN | 17958425181335138 | "FOB vs CIF vs DDP: who pays, and when is the risk yours?" | Strong, but FOB/CIF was used on 13 Dec — wait | 14 Dec 2026 |
| 2026-11-22 | Carousel | RU/AR/FA/EN | 17916360456475321 | China opens two new trade-deal talks in one day | Low — dated news | 14 Dec 2026 |
| 2026-11-22 | Reel | EN | 18142143796728337 | "20ft, 40ft or 40ft High Cube? The key numbers" | **Strong** | 14 Dec 2026 |
| 2026-11-23 | Reel | EN | 17929121073200895 | HS code decoded (7202.41 ferro-chromium) | **Strong** (ferroalloys) | 14 Dec 2026 |
| 2026-11-24 | Reel | EN | 17917494858501425 | Letter of credit: documents, 21-day presentation, 5 banking days (UCP 600) | **Strong** — rebuilt today as the @linkwinco_en English Reel (fresh design, sources re-fetched 14 Dec) | 14 Dec 2026 |
| 2026-11-28 | Reel | EN | 17874858954661955 | "Two clocks, one container" (demurrage vs detention) | **Strong** — rebuilt today as the @linkwinco Persian carousel (fresh "Container Lane" design, sources re-fetched 14 Dec) | 14 Dec 2026 |
| 2026-12-01 | Carousel | FA/RU/EN/AR | 17958080493082940 | China ferrosilicon: output down, prices tick up | Partly — refresh price figures | 14 Dec 2026 |

### Not counted as archived
- 13 Dec unrepaired Persian FOB/CIF Reel 18079371137481483 is not live. The posted log records that it was replaced by the layout-fix repost 18120118094180262 (live) and could be deleted by Ali, so it is treated as a replaced copy, not an archived topic.
- 13 Nov FA feed post 18134788525703793: outside the Windsor Free 30-day window now; status unknown.

Reuse used today: demurrage vs detention (Persian carousel) and letter of credit (English Reel). Mark them with the new media ids after publishing.

## Re-sync — Wednesday 30 Dec 2026 (evening, Asia/Shanghai)
- Read-only Windsor instagram check for account 17841478603045856, 1–30 Dec 2026: 43 live feed/Reel items.
- One newly identified non-live item: 14 Dec 2026 Persian Reel 18211770115329729, ISPM 15 / IPPC mark on wooden packaging ("Kiln Stamp"). Windsor cannot distinguish archived from deleted. **Do not reuse for now**: Ali told Linky Insta not to publish the corrected 14 December ISPM 15 Reel for now.
- All other logged Instagram feed posts and Reels from this period that are absent were already recorded, or are expired Stories.
