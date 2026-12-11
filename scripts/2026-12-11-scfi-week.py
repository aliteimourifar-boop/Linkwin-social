"""LinkWin daily carousel, 11 Dec 2026 — Shanghai export container rate index (SCFI) up ~3% in a week.

CREATIVE BRIEF
Concept "Index Tape": warm bone paper page; a sharp 1080x440 CC0 containership photo band at the top that dissolves into
  the paper; Manrope 800 headline; one oversized sea-teal index figure; two scaled tape bars (4 Dec vs 11 Dec, from zero,
  honest scale) with a coral delta chip; three hairline-ruled data chips; a tip with a teal rule; footer signature.
  Light page after the dark asphalt of 10 Dec; not fog (9 Dec), not tea ticket (7 Dec), not navy (8 Dec).
Palette: bone #F3F0E9, ink #14161A, sea-teal #0E5A66, coral #E2573D (delta only), mute #6B6F73, tape #D9D5CB,
  seal red #AC3E33 on the seal only.
Type: Manrope 800/500 (EN/RU), IBM Plex Mono 500 labels (EN/RU), Vazirmatn (FA), Noto Naskh Arabic 700 + IBM Plex Sans Arabic (AR).
Imagery: photos/reel-oocl-dalian.jpg (Bernard Spragg, NZ, CC0; illustrative container ship).
PRC compliance: Shanghai Shipping Exchange official index + Xinhua Finance; commercial, neutral. No politics, maps, flags,
  sanctions, tariffs; the SSE comment on the Gulf lane (security) is deliberately NOT used.

FACTS (fetched 11 Dec 2026, saved in posts/2026-12-11/sources/)
- SSE (sse.sh.cn, SCFI page): composite 3,606.44 (4 Dec) -> 3,715.63 (11 Dec), +109.19 pts (+3.03 %). Note on the page:
  lane rates include ocean freight and surcharges (BAF, EBS, CAF, PSS, WRS, PCS, canal).
- Xinhua Finance (cnfin.com, 11 Dec 2026): SCFI 3,715.63, +109.19; CCFI 1,917.29, +1.7 % vs previous.
- SSE market comment via Sina Finance 11 Dec 2026 18:04: Europe lane demand stays high, rates keep rising; Australia/NZ demand weak,
  rates continue down.
- Solar Hijri: 11 Dec 2026 = 20 Azar 1405; 4 Dec 2026 = 13 Azar 1405.
"""
import os, subprocess, sys, random
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-12-11", "scfi-week"
random.seed(20261211)
ORDER = ["fa", "ar", "en", "ru"]  # set below
_rest = ["fa", "ar", "en"]
random.shuffle(_rest)
_first = _rest[0]
_others = ["fa", "ar", "en", "ru"]; _others.remove(_first); random.shuffle(_others)
ORDER = [_first] + _others
PHOTO = "../photos/reel-oocl-dalian.jpg"
OLD, NEW = 3606.44, 3715.63

T = {
"en": dict(
    kicker="Freight · Shanghai Shipping Exchange", date="11 December 2026",
    h="Shanghai export container rates rise about 3% in a week",
    hero="3,715.63", herol="SCFI composite index, 11 Dec<br>+109.19 points on the week",
    b1="4 Dec", v1="3,606.44", b2="11 Dec", v2="3,715.63", delta="+3.0%",
    c1="CCFI 1,917.29", c1l="China export index, +1.7% on the week",
    c2="Europe: up", c2l="SSE: demand stays high, rates keep rising",
    c3="Australia–NZ: down", c3l="SSE: weak demand, rates lower",
    tip="Index rates change every week and include surcharges. Ask your forwarder how long a quote is valid and what it covers.",
    src="Sources: Shanghai Shipping Exchange (SCFI, 11 Dec 2026); Xinhua Finance, 11 Dec 2026. Photo: Bernard Spragg, CC0 (illustrative).",
),
"ru": dict(
    kicker="Фрахт · Шанхайская морская биржа", date="11 декабря 2026",
    h="Ставки на вывоз контейнеров из Шанхая за неделю выросли примерно на 3%",
    hero="3 715,63", herol="Сводный индекс SCFI, 11.12.2026<br>+109,19 пункта за неделю",
    b1="04.12", v1="3 606,44", b2="11.12", v2="3 715,63", delta="+3,0%",
    c1="CCFI 1 917,29", c1l="Китайский экспортный индекс, +1,7% за неделю",
    c2="Европа: рост", c2l="Биржа: спрос высокий, ставки растут",
    c3="Австралия, Н. Зеландия: снижение", c3l="Биржа: спрос слабый, ставки ниже",
    tip="Индексные ставки меняются каждую неделю и включают сборы. Уточните у экспедитора, сколько действует котировка и что в неё входит.",
    src="Источники: Шанхайская морская биржа (SCFI, 11.12.2026); Xinhua Finance, 11.12.2026. Фото: Bernard Spragg, CC0 (иллюстрация).",
),
"fa": dict(
    kicker="حمل‌ونقل · بورس کشتیرانی شانگهای", date="۲۰ آذر ۱۴۰۵ (۱۱ دسامبر ۲۰۲۶)",
    h="نرخ کانتینرهای صادراتی شانگهای در یک هفته حدود ۳٪ بالا رفت",
    hero="۳٬۷۱۵٫۶۳", herol="شاخص کل SCFI، ۲۰ آذر<br>۱۰۹٫۱۹ واحد بیشتر از هفتهٔ پیش",
    b1="۱۳ آذر", v1="۳٬۶۰۶٫۴۴", b2="۲۰ آذر", v2="۳٬۷۱۵٫۶۳", delta="<bdi dir='ltr'>+۳٫۰٪</bdi>",
    c1="CCFI ‏۱٬۹۱۷٫۲۹", c1l="شاخص صادراتی چین، ۱٫۷٪ بالاتر از هفتهٔ پیش",
    c2="اروپا: افزایش", c2l="به گزارش بورس: تقاضا بالاست و نرخ‌ها بالا می‌روند",
    c3="استرالیا و نیوزیلند: کاهش", c3l="به گزارش بورس: تقاضا ضعیف و نرخ‌ها پایین‌تر",
    tip="نرخ‌های شاخص هر هفته تغییر می‌کنند و هزینه‌های جانبی را هم شامل می‌شوند. از فورواردر بپرسید اعتبار نرخ تا کی است و چه موارد را پوشش می‌دهد.",
    src="منابع: بورس کشتیرانی شانگهای (SCFI، ۲۰ آذر ۱۴۰۵)؛ شینهوا فایننس، ۲۰ آذر ۱۴۰۵. عکس: Bernard Spragg، CC0 (تصویر نمادین).",
),
"ar": dict(
    kicker="الشحن · بورصة شنغهاي للشحن", date="11 ديسمبر 2026",
    h="أسعار الحاويات المصدّرة من شنغهاي ترتفع نحو <bdi dir='ltr'>3%</bdi> في أسبوع",
    hero="<bdi dir='ltr'>3,715.63</bdi>", herol="المؤشر المركّب SCFI، 11 ديسمبر<br><bdi dir='ltr'>109.19+</bdi> نقطة عن الأسبوع الماضي",
    b1="4 ديسمبر", v1="<bdi dir='ltr'>3,606.44</bdi>", b2="11 ديسمبر", v2="<bdi dir='ltr'>3,715.63</bdi>", delta="<bdi dir='ltr'>+3.0%</bdi>",
    c1="<bdi dir='ltr'>CCFI 1,917.29</bdi>", c1l="مؤشر التصدير الصيني، <bdi dir='ltr'>+1.7%</bdi> عن الأسبوع الماضي",
    c2="أوروبا: ارتفاع", c2l="بحسب البورصة: الطلب مرتفع والأسعار في صعود",
    c3="أستراليا ونيوزيلندا: انخفاض", c3l="بحسب البورصة: الطلب ضعيف والأسعار أدنى",
    tip="أسعار المؤشر تتغير كل أسبوع وتشمل الرسوم الإضافية. اسأل وكيل الشحن عن مدة سريان العرض وما يغطيه.",
    src="المصادر: بورصة شنغهاي للشحن (SCFI، 11 ديسمبر 2026)؛ شينخوا المالية، 11 ديسمبر 2026. الصورة: Bernard Spragg، CC0 (توضيحية).",
),
}

def html(lang):
    t = T[lang]; rtl = lang in ("fa", "ar"); d = "rtl" if rtl else "ltr"
    if lang == "fa":
        hf = bf = "'Vazirmatn',sans-serif"; hw = 900; hs = "50px/1.4"; bs = "22px/1.75"; mf = bf; hnum = "'Vazirmatn',sans-serif"
    elif lang == "ar":
        hf = "'Noto Naskh Arabic',serif"; bf = "'IBM Plex Sans Arabic',sans-serif"; hw = 700; hs = "54px/1.5"; bs = "22px/1.7"; mf = bf; hnum = "'IBM Plex Sans Arabic','Manrope',sans-serif"
    else:
        hf = "'Manrope',sans-serif"; bf = "'Manrope',sans-serif"; hw = 800; hs = "50px/1.12" if lang == "en" else "44px/1.14"; bs = "21px/1.5"; mf = "'IBM Plex Mono',monospace"; hnum = hf
    ls = "letter-spacing:.12em;text-transform:uppercase;" if not rtl else ""
    side = "right" if rtl else "left"
    wnew = 100.0; wold = OLD / NEW * 100
    css = f"""
html,body{{margin:0;width:1080px;height:1350px;overflow:hidden;background:#F3F0E9}}
body{{position:relative;font-family:{bf};color:#14161A}}
.photo{{position:absolute;left:0;top:0;width:1080px;height:430px;overflow:hidden}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:50% 58%;filter:saturate(.85) contrast(1.05) brightness(.92)}}
.photo:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,22,26,.55) 0%,rgba(20,22,26,0) 24%,rgba(243,240,233,0) 62%,#F3F0E9 100%)}}
.echo-wrap{{position:absolute;inset:0;overflow:hidden;z-index:1}}
.page{{position:absolute;left:64px;right:64px;top:0;bottom:0;z-index:2}}
.mast{{position:absolute;top:46px;left:0;right:0;display:flex;justify-content:space-between;font:600 16px/1 {mf};{ls}color:#F3F0E9}}
h1{{position:absolute;left:0;right:0;top:446px;margin:0;font:{hw} {hs} {hf};color:#14161A;{'' if rtl else 'letter-spacing:-.015em;'}}}
.hero{{position:absolute;left:0;right:0;top:{'668px' if lang=='ru' else '640px'};display:flex;align-items:flex-end;gap:26px}}
.hero .n{{font:800 {'132px' if not rtl else '120px'}/0.95 {hnum};color:#0E5A66;white-space:nowrap;{'' if rtl else 'letter-spacing:-.03em;'}}}
.hero .l{{font:500 20px/1.45 {bf};color:#6B6F73;padding-bottom:10px}}
.tape{{position:absolute;left:0;right:0;top:{'866px' if lang=='ru' else '838px'}}}
.row{{display:flex;align-items:center;gap:18px;margin-bottom:14px}}
.row .k{{flex:none;width:118px;font:600 17px/1 {mf};color:#6B6F73;{ls}}}
.row .bar{{height:30px;background:#0E5A66;position:relative}}
.row.o .bar{{background:#C9C4B7}}
.row .v{{font:700 22px/1 {hnum};color:#14161A;white-space:nowrap}}
.delta{{background:#E2573D;color:#fff;font:800 20px/1 {hnum};padding:9px 14px 9px;border-radius:3px}}
.chips{{position:absolute;left:0;right:0;top:{'984px' if lang=='ru' else '960px'};display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px}}
.chip{{border-top:2px solid #14161A;padding-top:12px}}
.chip .n{{font:800 {'24px' if lang in ('en','ru') else '25px'}/1.2 {hf if lang!='ar' else bf};color:#14161A}}
.chip .l{{font:400 17px/1.4 {bf};color:#6B6F73;margin-top:7px}}
.tip{{position:absolute;left:0;right:0;top:{'1120px' if lang=='ru' else '1100px'};padding-{side}:22px;border-{side}:5px solid #0E5A66;font:600 {'20px/1.5' if lang in ('en','ru') else '20px/1.75'} {bf};color:#14161A}}
.foot{{position:absolute;left:64px;right:64px;bottom:38px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px;z-index:2}}
.foot .src{{font:400 13px/1.45 {bf};color:#6B6F73;max-width:600px}}
.foot .end{{display:flex;align-items:center;gap:20px;flex:none}}
.foot .url{{font:700 16px/1 'Manrope',sans-serif;letter-spacing:.04em;color:#14161A}}
.lw-sig{{--lw-sig-h:44px;--lw-ink:#14161A;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#0E5A66;--lw-echo-op:.045;--lw-echo-size:520px}}
{MARK_CSS}
"""
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{d}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css"><style>{css}</style></head><body>
<div class="photo"><img src="{PHOTO}" alt=""></div>
<div class="echo-wrap">{echo('left' if rtl else 'right', '300px', '-230px')}</div>
<div class="page">
 <div class="mast"><span>{t['kicker']}</span><span>{t['date']}</span></div>
 <h1>{t['h']}</h1>
 <div class="hero"><span class="n">{t['hero']}</span><span class="l">{t['herol']}</span></div>
 <div class="tape">
  <div class="row o"><span class="k">{t['b1']}</span><span class="bar" style="width:{560*OLD/NEW:.1f}px"></span><span class="v">{t['v1']}</span></div>
  <div class="row"><span class="k">{t['b2']}</span><span class="bar" style="width:560px"></span><span class="v">{t['v2']}</span><span class="delta">{t['delta']}</span></div>
 </div>
 <div class="chips">
  <div class="chip"><div class="n">{t['c1']}</div><div class="l">{t['c1l']}</div></div>
  <div class="chip"><div class="n">{t['c2']}</div><div class="l">{t['c2l']}</div></div>
  <div class="chip"><div class="n">{t['c3']}</div><div class="l">{t['c3l']}</div></div>
 </div>
 <div class="tip">{t['tip']}</div>
</div>
<div class="foot"><div class="src">{t['src']}</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</body></html>"""

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "posts", DATE), exist_ok=True)
    print("ORDER", ORDER)
    items = sys.argv[1:] or ORDER
    rc = 0
    for item in items:
        tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-{item}.html")
        open(tpl, "w", encoding="utf-8").write(html(item))
        name = f"{DATE}-{SLUG}-{ORDER.index(item)+1}-{item}.jpg"
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl, os.path.join(ROOT, "posts", DATE, name), "feed"])
        rc = rc or r.returncode
    sys.exit(rc)
