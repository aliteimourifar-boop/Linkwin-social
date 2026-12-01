"""LinkWin daily carousel, 1 Dec 2026 — China ferrosilicon: output down, prices tick up.

CREATIVE BRIEF
Concept name: "Ember Docket" — a mid-warm foundry ticket under a full-bleed macro of a
  ferrosilicon lump's vesicular surface, warm-graded to slag and brass. Industrial docket
  (ruled metric rows, mono price) not an editorial folio.
Background tone: mid (warm slag / ash paper), after mid-light ivory folio (30 Nov),
  light sea-fog analyst page (29 Nov) and midnight-indigo diagram (28 Nov).
Palette: ash #EDE4D6, soot #1C1714, ember #C45A28, brass #B8894A, stone #6B6258, slag photo.
Type: Inter Tight 800 headline + IBM Plex Sans figures and body (EN/RU);
  Vazirmatn 900/500 (FA); IBM Plex Sans Arabic 700/400 (AR).
Imagery: photos/fesi-lump-ember-2026-12-01.jpg — crop and warm grade of
  photos/reel-ferrosilicon-lump-focalpoint.jpg (FocalPoint, CC BY-SA 4.0, Wikimedia
  Commons File:Ferrosilicon.JPG). Tight texture crop, no studio backdrop; not the navy
  duotone used in the 23 Nov Reel.
Logo: "Seal signature + echo" — seal red + soot wordmarks in the docket footer;
  5.5% soot echo cropped at the end of the docket, not on the photo.
Carousel order (random first = FA, ≠ EN of 30 Nov): FA → RU → EN → AR.
PRC compliance: commercial ferroalloy market report; Mysteel figures only; no politics,
  no maps, no flags, no sanctions or trade-war framing. Photo is a material close-up.

FACTS (fetched 1 Dec 2026)
- Mysteel weekly (English), 1 Dec 2026 18:15: FeSi prices recovered 24–30 Nov;
  75% FeSi assessment 30 Nov Yuan 5,632/t ($846/t) incl. 13% VAT, +Yuan 59/t w/w.
  (Futures +150 weekly change left unused: baseline sentence was paywalled/cut.)
- Mysteel FeSi operating-rate & daily output, 27 Nov 2026 (week of 26 Nov):
  136 independent FeSi mills, operating rate 26.36% (−1.70 ppt w/w);
  average daily output 15,190 t (−475 t/d); weekly supply 106,300 t (10.63 万 t).
  FeS75-B index on that date 5,584.82 yuan/t (−1.19%) is earlier than the 30 Nov
  assessment and is not used on the slide.
- Mysteel FeSi producer inventories, 27 Nov 2026 (week of 26 Nov): 60 independent
  mills, stocks 78,740 t (−1.20% / −960 t w/w).
- Mysteel daily, 30 Nov 2026 17:14: ZCE Jan 2027 FeSi close 5,946 (−20 / −0.34% that day);
  72% FeSi natural lump cash incl. tax EXW 5,550–5,600 yuan/t; 75% FeSi offers
  6,000–6,100 yuan/t. Supply cuts supporting prices; off-season demand; winter stocking
  by mills not yet concentrated; short-term range-bound outlook.
"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-12-01", "fesi-up"
ORDER = ["fa", "ru", "en", "ar"]
PHOTO = "../photos/fesi-lump-ember-2026-12-01.jpg"
NB = "\u00a0"
THIN = "\u202f"

T = {
"en": dict(
    kicker="Ferrosilicon · Mysteel",
    date="1 December 2026",
    h="FeSi output drops,<br>prices tick up",
    grade="FeSi 75",
    num="5,632",
    unit="yuan/t",
    numl="Mysteel assessment, 30 November, incl. 13% VAT",
    numsub="+59 yuan on the week",
    rows=(
        ("26.36%", "Operating rate, week of 26 Nov", "−1.70 ppt"),
        ("15,190 t/d", "Daily output, same week", "−475 t"),
        ("78,740 t", "Producer stocks (60 mills)", "−960 t"),
    ),
    tip="An assessment is not an offer. Same-day producer quotes for 75% FeSi were 6,000–6,100 yuan/t — check grade, tax and delivery terms.",
    src="Sources: Mysteel weekly, 1 Dec 2026; Mysteel FeSi stats, 27 Nov 2026 (week of 26 Nov); Mysteel daily, 30 Nov 2026. Photo: FocalPoint, CC BY-SA 4.0 (cropped, colour-graded).",
),
"fa": dict(
    kicker="فروسیلیسیم · مای‌استیل",
    date="۱۰ آذر ۱۴۰۵",
    h="تولید فروسیلیسیم پایین آمد،<br>قیمت کمی بالا رفت",
    grade="FeSi ۷۵",
    num="۵٬۶۳۲",
    unit="یوان/تن",
    numl="ارزیابی مای‌استیل، ۹ آذر، با مالیات بر ارزش افزوده ۱۳٪",
    numsub="افزایش ۵۹ یوان در هفته",
    rows=(
        ("۲۶٫۳۶٪", "نرخ بهره‌برداری، هفته ۵ آذر", "۱٫۷۰− واحد"),
        ("۱۵٬۱۹۰ تن/روز", "تولید روزانه، همان هفته", "۴۷۵− تن"),
        ("۷۸٬۷۴۰ تن", "موجودی تولیدکنندگان (۶۰ کارخانه)", "۹۶۰− تن"),
    ),
    tip="ارزیابی با پیشنهاد فرق دارد. پیشنهاد تولیدکنندگان در همان روز برای فروسیلیسیم ۷۵٪ برابر ۶٬۰۰۰ تا ۶٬۱۰۰ یوان در تن بود؛ عیار، مالیات و شرایط تحویل را چک کنید.",
    src="منابع: مای‌استیل، گزارش هفتگی ۱ دسامبر ۲۰۲۶؛ آمار فروسیلیسیم، ۲۷ نوامبر ۲۰۲۶ (هفته ۵ آذر)؛ گزارش روزانه ۳۰ نوامبر ۲۰۲۶. عکس: <bdi dir=ltr>FocalPoint, CC BY-SA 4.0</bdi> (برش و اصلاح رنگ).",
),
"ru": dict(
    kicker="Ферросилиций · Mysteel",
    date="1 декабря 2026",
    h=f"Выпуск ферросилиция падает,<br>цены слегка растут",
    grade="FeSi 75",
    num=f"5{THIN}632",
    unit="юаней/т",
    numl=f"оценка Mysteel, 30 ноября, включая НДС 13{NB}%",
    numsub=f"+59{NB}юаней за неделю",
    rows=(
        ("26,36%", "Загрузка мощностей, неделя до 26 ноября", "−1,70 п.п."),
        (f"15{THIN}190{NB}т/сут", "Среднесуточный выпуск, та же неделя", "−475 т"),
        (f"78{THIN}740{NB}т", "Запасы производителей (60 заводов)", "−960 т"),
    ),
    tip="Оценка — не оферта. Предложения производителей в тот же день по FeSi 75 %: 6 000–6 100 юаней/т. Уточняйте марку, налог и базис поставки.",
    src="Источники: Mysteel, еженедельный обзор, 1.12.2026; статистика FeSi, 27.11.2026 (неделя до 26.11); дневной обзор, 30.11.2026. Фото: FocalPoint, CC BY-SA 4.0 (кадр и цветокоррекция).",
),
"ar": dict(
    kicker="فيروسيليكون · مايستيل",
    date="1 ديسمبر 2026",
    h="إنتاج الفيروسيليكون ينخفض<br>والأسعار ترتفع قليلاً",
    grade="FeSi 75",
    num="5,632",
    unit="يوان/طن",
    numl="تقييم مايستيل، 30 نوفمبر، شامل ضريبة القيمة المضافة 13%",
    numsub="<bdi dir=ltr>+59</bdi> يواناً خلال الأسبوع",
    rows=(
        ("26.36%", "معدل التشغيل، أسبوع 26 نوفمبر", "<bdi dir=ltr>−1.70</bdi> نقطة"),
        ("15,190 طن/يوم", "الإنتاج اليومي، في الأسبوع نفسه", "<bdi dir=ltr>−475</bdi> طناً"),
        ("78,740 طناً", "مخزون المنتجين (60 مصنعاً)", "<bdi dir=ltr>−960</bdi> طناً"),
    ),
    tip="التقييم ليس عرضاً. عروض المنتجين في اليوم نفسه لفيروسيليكون 75%: <bdi dir=ltr>6,000–6,100</bdi> يوان/طن. دققوا في العيار والضريبة وشروط التسليم.",
    src="المصادر: مايستيل، التقرير الأسبوعي، <bdi dir=ltr>1</bdi> ديسمبر <bdi dir=ltr>2026</bdi>؛ إحصاءات الفيروسيليكون، <bdi dir=ltr>27</bdi> نوفمبر (أسبوع <bdi dir=ltr>26</bdi> نوفمبر)؛ التقرير اليومي، <bdi dir=ltr>30</bdi> نوفمبر. الصورة: <bdi dir=ltr>FocalPoint, CC BY-SA 4.0</bdi> (قص وتعديل اللون).",
),
}


def html(lang):
    t = T[lang]
    rtl = lang in ("fa", "ar")
    dire = "rtl" if rtl else "ltr"
    if lang == "fa":
        hf = "'Vazirmatn','Inter Tight',sans-serif"
        bf = "'Vazirmatn','IBM Plex Sans',sans-serif"
        nf = bf
        mf = "'Vazirmatn','IBM Plex Sans',sans-serif"
        hsize, hlh, nsize, tsize = "52px", "1.28", "86px", "22px"
    elif lang == "ar":
        hf = "'IBM Plex Sans Arabic','Inter Tight',sans-serif"
        bf = "'IBM Plex Sans Arabic','IBM Plex Sans',sans-serif"
        nf = bf
        mf = bf
        hsize, hlh, nsize, tsize = "50px", "1.32", "86px", "22px"
    else:
        hf = "'Inter Tight',sans-serif"
        bf = "'IBM Plex Sans',sans-serif"
        nf = "'IBM Plex Sans',sans-serif"
        mf = nf
        hsize, hlh, nsize, tsize = "58px", "1.08", "92px", "21px"
    start, end = ("right", "left") if rtl else ("left", "right")
    rows_html = "".join(
        f'<div class="row"><span class="rv">{a}</span><span class="rl">{b}</span><span class="rd">{c}</span></div>'
        for a, b, c in t["rows"]
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{dire}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css">
<style>
html,body{{margin:0;padding:0;width:1080px;height:1350px;overflow:hidden;background:#EDE4D6;color:#1C1714}}
body{{font-family:{bf};-webkit-font-smoothing:antialiased}}
.photo{{position:absolute;top:0;left:0;right:0;height:430px;overflow:hidden;background:#2A1E16}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:center 40%;display:block;
  filter:contrast(1.04) saturate(.95)}}
.photo:after{{content:"";position:absolute;left:0;right:0;bottom:0;height:130px;
  background:linear-gradient(to top, #EDE4D6 0%, rgba(237,228,214,.88) 32%, rgba(237,228,214,0) 100%)}}
.grade{{position:absolute;bottom:110px;{start}:64px;z-index:2;font:800 18px/1 {hf};letter-spacing:.14em;
  text-transform:uppercase;color:#F3EBDD;background:rgba(28,23,20,.55);padding:10px 16px;
  backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}}
[dir=rtl] .grade{{letter-spacing:0;text-transform:none;font-weight:800}}
.mast{{position:absolute;top:0;left:0;right:0;z-index:2;display:flex;justify-content:space-between;
  align-items:center;padding:44px 64px 0;color:#F3EBDD;font:500 17px/1 {bf};
  letter-spacing:.08em;text-transform:uppercase;text-shadow:0 1px 14px rgba(28,23,20,.45)}}
[dir=rtl] .mast{{letter-spacing:0;text-transform:none;font-weight:600}}
.mast .k{{max-width:620px}}
.docket{{position:absolute;top:390px;left:0;right:0;bottom:0;padding:0 64px 44px;
  display:flex;flex-direction:column;z-index:1;overflow:hidden}}
h1{{margin:0;font:800 {hsize}/{hlh} {hf};letter-spacing:-0.03em;max-width:900px}}
[dir=rtl] h1{{letter-spacing:0;font-weight:900}}
.key{{display:flex;align-items:flex-end;gap:22px;margin-top:28px;padding-bottom:22px;
  border-bottom:1px solid rgba(28,23,20,.14)}}
.num{{font:700 {nsize}/0.9 {nf};letter-spacing:0;color:#C45A28;white-space:nowrap}}
[dir=rtl] .num{{letter-spacing:0}}
.kl{{font:500 20px/1.35 {bf};padding-bottom:8px}}
.kl .unit{{display:block;font:700 22px/1 {bf};margin-bottom:6px;color:#1C1714}}
.kl small{{display:block;margin-top:4px;font:500 17px/1.3 {bf};color:#C45A28}}
.rows{{margin-top:22px;display:flex;flex-direction:column}}
.row{{display:grid;grid-template-columns:220px 1fr auto;gap:16px;align-items:baseline;
  padding:13px 0;border-bottom:1px solid rgba(28,23,20,.10);font:400 20px/1.3 {bf}}}
[dir=rtl] .row{{grid-template-columns:220px 1fr auto}}
.rv{{font:700 24px/1 {mf};letter-spacing:0}}
[dir=rtl] .rv{{letter-spacing:0}}
.rl{{color:#3A332E}}
.rd{{font:600 18px/1 {bf};color:#C45A28;white-space:nowrap}}
.tip{{margin-top:22px;padding-{start}:18px;border-{start}:4px solid #C45A28;font:500 {tsize}/1.45 {bf}}}
.foot{{margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:24px;
  padding-top:16px;border-top:1px solid rgba(28,23,20,.12)}}
.foot .src{{font:400 13px/1.45 {bf};color:#6B6258;max-width:600px}}
.foot .end{{display:flex;align-items:center;gap:18px;flex:none}}
.foot .url{{font:600 20px/1 'IBM Plex Sans',sans-serif;letter-spacing:.02em;color:#1C1714}}
.lw-sig{{--lw-sig-h:52px;--lw-ink:#1C1714;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#1C1714;--lw-echo-op:.055;--lw-echo-size:400px}}
__MARKCSS__
</style></head>
<body>
<div class="photo"><img src="{PHOTO}" alt=""><div class="grade">{t['grade']}</div></div>
<div class="mast"><span class="k">{t['kicker']}</span><span>{t['date']}</span></div>
<div class="docket">
  {echo("left" if rtl else "right", "80px", "-160px")}
  <h1>{t['h']}</h1>
  <div class="key"><div class="num">{t['num']}</div><div class="kl"><span class="unit">{t['unit']}</span>{t['numl']}<small>{t['numsub']}</small></div></div>
  <div class="rows">{rows_html}</div>
  <div class="tip">{t['tip']}</div>
  <div class="foot"><div class="src">{t['src']}</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</div>
</body></html>""".replace("__MARKCSS__", MARK_CSS)


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "posts", DATE), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "templates"), exist_ok=True)
    langs = sys.argv[1:] or ORDER
    for lang in langs:
        tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-{lang}.html")
        open(tpl, "w", encoding="utf-8").write(html(lang))
        n = ORDER.index(lang) + 1
        out = os.path.join(ROOT, "posts", DATE, f"{DATE}-{SLUG}-{n}-{lang}.jpg")
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl, out, "feed"], check=False)

