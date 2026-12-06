"""LinkWin daily carousel, 6 Dec 2026 — China's public 'on-time, lower-cost' route map (Xinhua).

CREATIVE BRIEF
Concept name: "Pier Plate" — a bolted limestone berth-notice affixed over a
  full-bleed daylight photograph of Beilun Phase 4, Ningbo-Zhoushan. The
  "one map" is represented as a public index of counts, not a geographic map.
  Mid-warm stone and bronze, after pale-horizon editorial (5 Dec), mid-dark
  coke/rust staff (4 Dec) and dark note-green guilloché certificate (2 Dec).
  Not a revival of "Harbour Chart" (10 Nov cobalt nautical chart).
Palette: limestone #E6DCCB, ink #1A1612, bronze #7A4E2C, chalk #F3EEE4,
  mute #5C564E, slate #2C3336, rivet #8F7349, seal red #AC3E33 on the seal only.
Type: Space Grotesk 700 (EN headlines and figures) + IBM Plex Sans 400/500
  (EN body); IBM Plex Sans 700 + Golos Text 400/600 (RU); Vazirmatn 800/500
  (FA); IBM Plex Sans Arabic 700/400 (AR).
Imagery: photos/beilun-phase4-dock-2015.jpg — Phase 4 dock, Beilun, Ningbo-Zhoushan,
  11 April 2015, Siyuwj, CC BY-SA 4.0. Full-bleed, object-positioned to keep
  the berthed ship between crane groups. Credited on-slide. Not a map.
  Not photos/ningbo-zhenhai-port-dusk.jpg (used 20 Nov).
Logo: "Seal signature + echo" — seal red + ink wordmarks in the plate footer;
  5.5% ink echo cropped at the lower-end corner of the plate.
Carousel order (random first = RU, from {EN, RU, AR} after FA of 5 Dec):
  RU → EN → AR → FA, plus an optional sources/CTA slide.
PRC compliance: official Xinhua report, 4 Dec 2026, on a commercial shipping
  programme. Strictly commercial and neutral. No geographic or political map,
  no flags, no territorial or sovereignty issues, no sanctions or trade-war
  framing, no leaders, religion or ethnic issues, no Israel-related content,
  no China–ASEAN FTA framing (that was the 30 Nov carousel). Hong Kong is not
  mentioned. The programme is described as covering 143 routes, not every service.

FACTS (fetched 6 Dec 2026 from the Xinhua page)
- Primary: https://www.news.cn/20261204/88815e6d84804621a9a1d26428546972/c.html
  also https://www.xinhuanet.com/20261204/88815e6d84804621a9a1d26428546972/c.html
  Xinhua, 4 Dec 2026 21:41:03, Hangzhou dateline, reporters Wei Yijun, Ye Haoming.
- At the 2nd China–ASEAN trunk-line container vessel traffic-organization
  integration seminar in Ningbo, a "准点降本" (punctuality and cost-reduction)
  route panorama map was officially released.
- Under a green and digital shipping-corridor MoU framework, Zhejiang MSA and
  Singapore's MPA established a ship-voyage information-sharing mechanism.
- The container-shipping punctuality and cost-reduction plan began as a pilot
  at Ningbo-Zhoushan in December 2023. It uses tighter schedule control, better
  ship–port operational hook-up and multi-party coordination to cut waiting
  time at berth and shorten cargo turnover, aiming for punctual, reliable,
  cost-efficient sea freight.
- Coverage now: 24 ports at home and abroad, 36 shipping companies, 143 routes,
  792 vessels.
- The panorama map brings port production and liner-schedule / berthing data
  from port, carrier and maritime systems into "one map", publicly queryable
  via the 海事通 (Haishitong) app.
- Voyage-info sharing lets arrival/departure forecasts and berth plans be
  shared across the border so parties can organise operations in advance.
- Tip: if you ship on a loop in the programme, check the public map or your
  forwarder for the actual berth plan. The programme covers 143 routes, not
  every service.
- Solar Hijri: 4 Dec 2026 = 13 Azar 1405; today 6 Dec 2026 = 15 Azar 1405.
- Language order logged: first language RU, then EN → AR → FA
  (uniform draw from {EN, RU, AR}; remaining three shuffled).
"""
import os, re, subprocess, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-12-06", "on-time-map"
ORDER = ["ru", "en", "ar", "fa"]
PHOTO = "../photos/beilun-phase4-dock-2015.jpg"

T = {
"en": dict(
    kicker="Container shipping · Xinhua",
    date="6 December 2026",
    h="China's on-time, lower-cost<br>route map is now public",
    deck="Berth and schedule data from ports, carriers and maritime authorities are now on one map, queryable in the Haishitong app. Zhejiang MSA and Singapore's MPA share arrival forecasts and berth plans.",
    d1="143", d1u="routes", d1l="on the public panorama",
    d2="24", d2u="ports", d2l="at home and abroad",
    d3="792", d3u="vessels", d3l="covered by the plan",
    d4="36", d4u="shipping companies", d4l="now in the programme",
    tip="If you ship on a loop in the programme, check the public map or your forwarder for the actual berth plan. It covers 143 routes, not every service.",
    src="Source: Xinhua, 4 December 2026. Photo: Siyuwj, Beilun Phase 4, 2015, <span style='white-space:nowrap'>CC BY-SA 4.0</span>.",
),
"ru": dict(
    kicker="Контейнерные перевозки · Синьхуа",
    date="6 декабря 2026",
    h="Карта «точно и дешевле»<br>теперь в открытом доступе",
    deck="Данные портов, перевозчиков и морских служб о расписании и швартовке сведены в одну карту — в приложении «海事通». Морская администрация Чжэцзяна и MPA Сингапура обмениваются прогнозами подхода и планами швартовки.",
    d1="143", d1u="маршрута", d1l="на публичной панораме",
    d2="24", d2u="порта", d2l="в стране и за рубежом",
    d3="792", d3u="судна", d3l="охвачены программой",
    d4="36", d4u="судоходных компаний", d4l="участвуют в плане",
    tip="Если ваш сервис входит в программу, уточните фактический план швартовки по публичной карте или у экспедитора. Это 143 маршрута, не все линии.",
    src="Источник: Синьхуа, 4 декабря 2026 г. Фото: Siyuwj, Бэйлунь, 2015, <span style='white-space:nowrap'>CC BY-SA 4.0</span>.",
),
"ar": dict(
    kicker="الشحن بالحاويات · شينخوا",
    date="6 ديسمبر 2026",
    h="خريطة المسارات «في الموعد وبتكلفة أقل»<br>أصبحت عامة",
    deck="بيانات الأرصفة والجداول من الموانئ وشركات الشحن والسلطات البحرية باتت في خريطة واحدة، يمكن الاستعلام عنها عبر تطبيق هايشيتونغ. إدارة السلامة البحرية في تشجيانغ وهيئة الموانئ في سنغافورة تتبادلان توقعات الوصول وخطط الرسو.",
    d1="143", d1u="مساراً", d1l="على المشهد العام",
    d2="24", d2u="ميناء", d2l="داخل الصين وخارجها",
    d3="792", d3u="سفينة", d3l="ضمن البرنامج",
    d4="36", d4u="شركة شحن", d4l="مشاركة في الخطة",
    tip="إذا كان خطك ضمن البرنامج، تحقق من خطة الرسو الفعلية عبر الخريطة العامة أو وكيل الشحن. التغطية 143 مساراً، وليست كل الخدمات.",
    src="المصدر: شينخوا، 4 ديسمبر 2026. الصورة: سيووج، بيلون، 2015، <span dir='ltr' style='white-space:nowrap'>CC BY-SA 4.0</span>.",
),
"fa": dict(
    kicker="حمل کانتینری · شین‌هوا",
    date="۱۵ آذر ۱۴۰۵",
    h="نقشهٔ مسیرهای «به‌موقع و کم‌هزینه»<br>حالا عمومی است",
    deck="داده‌های پهلوگیری و برنامه از بندر، حمل‌کننده و مرجع دریایی در «یک نقشه» جمع شده و در برنامهٔ هایشی‌تونگ قابل استعلام است. ادارهٔ ایمنی دریایی ژجیانگ و سازمان دریایی سنگاپور پیش‌بینی ورود و برنامهٔ پهلوگیری را به اشتراک می‌گذارند.",
    d1="۱۴۳", d1u="مسیر", d1l="روی چشم‌انداز عمومی",
    d2="۲۴", d2u="بندر", d2l="در داخل و خارج",
    d3="۷۹۲", d3u="کشتی", d3l="تحت پوشش طرح",
    d4="۳۶", d4u="شرکت کشتیرانی", d4l="در برنامه حضور دارند",
    tip="اگر روی یکی از مسیرهای برنامه حمل می‌کنید، برنامهٔ واقعی پهلوگیری را در نقشهٔ عمومی یا از فورواردر بپرسید. پوشش ۱۴۳ مسیر است، نه همهٔ سرویس‌ها.",
    src="منبع: شین‌هوا، ۱۳ آذر ۱۴۰۵. عکس: سیووج، بیلون، ۲۰۱۵، <span dir='ltr' style='white-space:nowrap'>CC BY-SA 4.0</span>.",
),
}

# Fix typo in FA source: بیlun should be بیلون
T["fa"]["src"] = "منبع: شین‌هوا، ۱۳ آذر ۱۴۰۵. عکس: سیووج، بیلون، ۲۰۱۵، <span dir='ltr' style='white-space:nowrap'>CC BY-SA 4.0</span>."

# Russian noun forms: 24 порта (actually 24 порта is wrong; 24 порта for 2-4, but 24 ends in 4 so "24 порта"? 
# Russian: 24 ends with 4, but 11-14 and then teens... 24 is 4 so genitive singular for 2-4 except 12-14.
# 21-24: 21 маршрут, 22-24 маршрута. For 24 ports: 24 порта. Yes.
# 36 компаний: 36 is 6, so genitive plural: 36 судоходных компаний. Yes.
# 143 маршрута: 143 ends in 3, so маршрута. Yes (not 13).
# 792 судна: 792 ends in 2, so судна. Yes.
# Good.

def bdi(s, lang, field=""):
    if field == "src":
        return s
    if lang != "ar":
        return s
    parts = re.split(r"(<[^>]+>)", s)
    out = []
    for part in parts:
        if part.startswith("<"):
            out.append(part)
        else:
            out.append(re.sub(r"([A-Za-z0-9$.,–+%—\-]+)", r"<bdi>\1</bdi>", part))
    return "".join(out)

def html(lang, kind="slide"):
    t = {k: (bdi(v, lang, k) if isinstance(v, str) else v) for k, v in T[lang].items()}
    rtl = lang in ("fa", "ar")
    dire = "rtl" if rtl else "ltr"
    if lang == "fa":
        hf = "'Vazirmatn','Space Grotesk',sans-serif"
        bf = "'Vazirmatn','IBM Plex Sans',sans-serif"
        nf = "'Vazirmatn','Space Grotesk',sans-serif"
        hsize, hlh, decksize, tipsize, nsize = "44px", "1.20", "20px", "19px", "58px"
    elif lang == "ar":
        hf = "'IBM Plex Sans Arabic','Space Grotesk',sans-serif"
        bf = "'IBM Plex Sans Arabic','IBM Plex Sans',sans-serif"
        nf = "'IBM Plex Sans Arabic','Space Grotesk',sans-serif"
        hsize, hlh, decksize, tipsize, nsize = "40px", "1.26", "20px", "19px", "56px"
    elif lang == "ru":
        hf = "'IBM Plex Sans','Golos Text',sans-serif"
        bf = "'Golos Text','IBM Plex Sans',sans-serif"
        nf = "'IBM Plex Sans','Golos Text',sans-serif"
        hsize, hlh, decksize, tipsize, nsize = "44px", "1.14", "20px", "19px", "60px"
    else:
        hf = "'Space Grotesk','IBM Plex Sans',sans-serif"
        bf = "'IBM Plex Sans',sans-serif"
        nf = "'Space Grotesk','IBM Plex Sans',sans-serif"
        hsize, hlh, decksize, tipsize, nsize = "46px", "1.08", "20px", "19px", "62px"
    start, end = ("right", "left") if rtl else ("left", "right")
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{dire}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;background:#2C3336;color:#1A1612;overflow:hidden}}
body{{font-family:{bf};position:relative}}
.photo{{position:absolute;inset:0;overflow:hidden}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:50% 48%;
  filter:contrast(1.06) saturate(1.05)}}
.photo .veil{{position:absolute;inset:0;
  background:linear-gradient(to bottom,rgba(20,22,24,.08) 0%,rgba(20,22,24,0) 22%,rgba(20,22,24,0) 42%,rgba(16,14,12,.45) 100%)}}
.plate{{position:absolute;left:44px;right:44px;bottom:36px;background:#E6DCCB;
  padding:22px 34px 16px;z-index:2;
  box-shadow:0 22px 48px rgba(8,7,6,.42), 0 0 0 1px rgba(26,22,18,.14);
  overflow:hidden}}
.plate .inset{{position:absolute;inset:10px;border:1px solid rgba(26,22,18,.16);pointer-events:none}}
.rivet{{position:absolute;width:11px;height:11px;border-radius:50%;
  background:radial-gradient(circle at 35% 30%,#C4A56A,#8F7349 55%,#6A5434);
  box-shadow:inset 0 -1px 1px rgba(0,0,0,.35), 0 1px 0 rgba(255,255,240,.25);z-index:3}}
.rivet.nw{{top:8px;left:8px}}
.rivet.ne{{top:8px;right:8px}}
.rivet.sw{{bottom:8px;left:8px}}
.rivet.se{{bottom:8px;right:8px}}
.mast{{display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin-bottom:10px}}
.k{{font:600 15px/1 {bf};letter-spacing:.14em;text-transform:uppercase;color:#7A4E2C}}
[dir=rtl] .k{{letter-spacing:0;text-transform:none}}
.date{{font:500 15px/1 {bf};color:#5C564E}}
h1{{font:700 {hsize}/{hlh} {hf};color:#1A1612;letter-spacing:-0.03em;max-width:940px}}
[dir=rtl] h1{{letter-spacing:0}}
.deck{{margin-top:8px;font:400 {decksize}/1.38 {bf};color:#1A1612;max-width:940px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:8px 12px;margin-top:14px}}
.cell{{background:rgba(243,238,228,.55);padding:9px 14px 8px;border-{start}:3px solid #7A4E2C}}
.cell.feat{{background:#F3EEE4}}
.cell .n{{font:700 {nsize}/.9 {nf};color:#1A1612;letter-spacing:-0.03em}}
.cell.feat .n{{color:#7A4E2C}}
[dir=rtl] .cell .n{{letter-spacing:0}}
.cell .u{{font:600 15px/1.15 {bf};color:#7A4E2C;margin-top:2px}}
.cell .l{{font:400 13px/1.25 {bf};color:#5C564E;margin-top:1px}}
.tip{{margin-top:12px;padding-{start}:14px;border-{start}:3px solid #7A4E2C;font:400 {tipsize}/1.35 {bf};color:#1A1612}}
.foot{{margin-top:12px;display:flex;align-items:flex-end;justify-content:space-between;gap:16px;padding-top:12px;
  border-top:1px solid rgba(26,22,18,.16)}}
.foot .src{{font:400 12px/1.35 {bf};color:#5C564E;max-width:600px}}
.foot .end{{display:flex;align-items:center;gap:14px;flex:none}}
.foot .url{{font:600 16px/1 {bf};letter-spacing:.03em;color:#1A1612}}
[dir=rtl] .foot .url{{letter-spacing:0}}
.lw-sig{{--lw-sig-h:50px;--lw-ink:#1A1612;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#1A1612;--lw-echo-op:.055;--lw-echo-size:420px}}
{MARK_CSS}
</style></head>
<body>
<div class="photo"><img src="{PHOTO}" alt=""><div class="veil"></div></div>
<div class="plate">
  {echo("left" if rtl else "right", "-80px", "-140px")}
  <div class="inset"></div>
  <div class="rivet nw"></div><div class="rivet ne"></div>
  <div class="rivet sw"></div><div class="rivet se"></div>
  <div class="mast"><span class="k">{t['kicker']}</span><span class="date">{t['date']}</span></div>
  <h1>{t['h']}</h1>
  <div class="deck">{t['deck']}</div>
  <div class="grid">
    <div class="cell feat"><div class="n">{t['d1']}</div><div class="u">{t['d1u']}</div><div class="l">{t['d1l']}</div></div>
    <div class="cell"><div class="n">{t['d2']}</div><div class="u">{t['d2u']}</div><div class="l">{t['d2l']}</div></div>
    <div class="cell"><div class="n">{t['d3']}</div><div class="u">{t['d3u']}</div><div class="l">{t['d3l']}</div></div>
    <div class="cell"><div class="n">{t['d4']}</div><div class="u">{t['d4u']}</div><div class="l">{t['d4l']}</div></div>
  </div>
  <div class="tip">{t['tip']}</div>
  <div class="foot"><div class="src">{t['src']}</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</div>
</body></html>
"""

def html_sources():
    """Optional fifth slide: sources and CTA, same Pier Plate system, English."""
    hf = "'Space Grotesk','IBM Plex Sans',sans-serif"
    bf = "'IBM Plex Sans',sans-serif"
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;background:#2C3336;color:#1A1612;overflow:hidden}}
body{{font-family:{bf};position:relative}}
.photo{{position:absolute;inset:0;overflow:hidden}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:50% 42%;
  filter:contrast(1.06) saturate(1.05)}}
.photo .veil{{position:absolute;inset:0;
  background:linear-gradient(to bottom,rgba(20,22,24,.08) 0%,rgba(20,22,24,0) 22%,rgba(20,22,24,0) 42%,rgba(16,14,12,.45) 100%)}}
.plate{{position:absolute;left:44px;right:44px;bottom:36px;background:#E6DCCB;
  padding:40px 40px 24px;z-index:2;
  box-shadow:0 22px 48px rgba(8,7,6,.42), 0 0 0 1px rgba(26,22,18,.14);
  overflow:hidden}}
.plate .inset{{position:absolute;inset:10px;border:1px solid rgba(26,22,18,.16);pointer-events:none}}
.rivet{{position:absolute;width:11px;height:11px;border-radius:50%;
  background:radial-gradient(circle at 35% 30%,#C4A56A,#8F7349 55%,#6A5434);
  box-shadow:inset 0 -1px 1px rgba(0,0,0,.35), 0 1px 0 rgba(255,255,240,.25);z-index:3}}
.rivet.nw{{top:8px;left:8px}} .rivet.ne{{top:8px;right:8px}}
.rivet.sw{{bottom:8px;left:8px}} .rivet.se{{bottom:8px;right:8px}}
.k{{font:600 15px/1 {bf};letter-spacing:.14em;text-transform:uppercase;color:#7A4E2C;margin-bottom:16px}}
h1{{font:700 48px/1.12 {hf};color:#1A1612;letter-spacing:-0.03em;max-width:900px}}
.deck{{margin-top:18px;font:400 22px/1.45 {bf};color:#1A1612;max-width:900px}}
.line{{margin-top:20px;font:400 20px/1.45 {bf};color:#1A1612;max-width:900px}}
.tip{{margin-top:22px;padding-left:14px;border-left:3px solid #7A4E2C;font:400 20px/1.4 {bf};color:#1A1612}}
.foot{{margin-top:28px;display:flex;align-items:flex-end;justify-content:space-between;gap:18px;padding-top:16px;
  border-top:1px solid rgba(26,22,18,.16)}}
.foot .src{{font:400 14px/1.45 {bf};color:#5C564E;max-width:640px}}
.foot .end{{display:flex;align-items:center;gap:14px;flex:none}}
.foot .url{{font:600 18px/1 {bf};letter-spacing:.03em;color:#1A1612}}
.lw-sig{{--lw-sig-h:54px;--lw-ink:#1A1612;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#1A1612;--lw-echo-op:.055;--lw-echo-size:420px}}
{MARK_CSS}
</style></head>
<body>
<div class="photo"><img src="{PHOTO}" alt=""><div class="veil"></div></div>
<div class="plate">
  {echo("right", "-80px", "-140px")}
  <div class="inset"></div>
  <div class="rivet nw"></div><div class="rivet ne"></div>
  <div class="rivet sw"></div><div class="rivet se"></div>
  <div class="k">Sources · Photo credit</div>
  <h1>Xinhua, 4 December 2026</h1>
  <div class="deck">Two maritime results were released in Ningbo: a public “on-time, lower-cost” route panorama, and ship-voyage information sharing between Zhejiang MSA and Singapore’s MPA. Coverage: 24 ports, 36 shipping companies, 143 routes, 792 vessels.</div>
  <div class="line">Primary source: news.cn, 4 December 2026. The programme covers 143 routes, not every service.</div>
  <div class="tip">Talk to LinkWin about a freight plan from China.</div>
  <div class="foot"><div class="src">Photo: Siyuwj, Phase 4 dock, Beilun, Ningbo-Zhoushan, 11 April 2015, CC BY-SA 4.0. No geographic map is used on this carousel.</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</div>
</body></html>
"""

CAPTION = open(os.path.join(ROOT, "posts", DATE, "captions.md"), encoding="utf-8").read().strip()

def write_posts_json(image_names):
    base = f"https://raw.githubusercontent.com/aliteimourifar-boop/Linkwin-social/main/posts/{DATE}/"
    data = {
        "date": DATE,
        "slug": SLUG,
        "concept": "Pier Plate",
        "order": ORDER,
        "first": ORDER[0],
        "caption": CAPTION,
        "slides": [
            {"lang": lang, "file": name, "image_url": base + name}
            for lang, name in zip(ORDER + ["src"], image_names)
        ],
    }
    path = os.path.join(ROOT, "posts", DATE, "posts.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("posts.json", len(CAPTION), "chars")

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "posts", DATE), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "templates"), exist_ok=True)
    langs = [a for a in sys.argv[1:] if a in ("ru","en","ar","fa","src")] or (ORDER + ["src"])
    rc = 0
    names = []
    for item in langs:
        if item == "src":
            tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-5-src.html")
            open(tpl, "w", encoding="utf-8").write(html_sources())
            out_name = f"{DATE}-{SLUG}-5-src.jpg"
            out = os.path.join(ROOT, "posts", DATE, out_name)
        else:
            tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-{item}.html")
            open(tpl, "w", encoding="utf-8").write(html(item))
            n = ORDER.index(item) + 1
            out_name = f"{DATE}-{SLUG}-{n}-{item}.jpg"
            out = os.path.join(ROOT, "posts", DATE, out_name)
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl, out, "feed"])
        print(item, "->", out, "rc", r.returncode)
        rc = rc or r.returncode
        names.append(out_name)
    # always refresh posts.json for the canonical five
    if rc == 0 and set(langs) >= set(ORDER + ["src"]):
        write_posts_json([
            f"{DATE}-{SLUG}-1-ru.jpg",
            f"{DATE}-{SLUG}-2-en.jpg",
            f"{DATE}-{SLUG}-3-ar.jpg",
            f"{DATE}-{SLUG}-4-fa.jpg",
            f"{DATE}-{SLUG}-5-src.jpg",
        ])
    sys.exit(rc)
