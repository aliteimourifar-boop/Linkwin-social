"""LinkWin daily carousel, 8 Dec 2026 — China customs Jan–Nov 2026: imports grow faster than exports.

CREATIVE BRIEF
Concept name: "Customs Tally" — dark harbour-navy editorial. A duotone (navy/copper) panoramic band
  of Tianjin Port container cranes fades into a deep navy page; below the headline a two-row
  "tally" bar module compares import vs export growth (bars scaled to the growth rate), then three
  ruled chips, a copper-ruled tip and a footer signature. No ticket/counterfoil (7 Dec), no bolted
  plate (6 Dec), no pale horizon (5 Dec), no measuring staff (4 Dec).
Palette: navy #0E1A26, deep #0A131C, paper #EEF0EC, steel #9FB0BE, copper #C8844B, slate #2A3A4A,
  seal red #AC3E33 on the seal only.
Type: Unbounded 700/500 (EN/RU headlines + numerals) + Inter 400/600 (EN/RU body); Vazirmatn 800/400 (FA);
  IBM Plex Sans Arabic 700/400 (AR). No letter-spacing on Arabic script.
Imagery: photos/tianjin-port-container-terminal-2011-band.jpg (crop of
  photos/tianjin-port-container-terminal-2011.jpg; Arrorro, 13 May 2011, CC BY-SA 3.0; illustrative).
Logo: "Seal signature + echo" — seal red + paper wordmarks in the footer; 5% paper echo cropped at the
  lower-end corner.
Order (random first = FA, drawn from {FA, RU, AR} after EN of 7 Dec): FA → EN → RU → AR, + sources slide.
PRC compliance: official GACC data reported by Xinhua (Chinese + English), 8 Dec 2026. Commercial and
  neutral. Trade-surplus, partner-country (incl. US) and tariff/friction commentary from other outlets
  deliberately omitted. No map, flags, politics, leaders, religion, ethnic issues, Israel.

FACTS (fetched 8 Dec 2026; saved in posts/2026-12-08/sources/)
- Xinhua (CN), 8 Dec 2026 14:08, reporter Pan Jie, citing GACC:
  https://www.news.cn/20261208/9c10a20045fb4281bae394b733e90068/c.html
  Jan–Nov goods trade 49.8 trn yuan, +20.8% y/y; November 4.99 trn yuan, +27.8%.
  Exports 28.87 trn yuan, +18.1%. Imports 20.93 trn yuan, +24.6%, clearly faster than exports.
  Mechanical & electrical product imports 9.08 trn yuan, +35.8%, 43.4% of imports. Metal ores and
  concentrates, copper products (铜材) and agri-food such as durian and salmon: double-digit import growth.
- Xinhua (EN), 8 Dec 2026 13:00: https://english.news.cn/20261208/23f420c5789d4b58891776daaedd5d35/c.html
  49.8 trn yuan (about US$7.43 trn), +20.8%, accelerating from 20% in Jan–Oct; imports +24.6%, exports +18.1%.
- 6.5 ppt = 24.6 − 18.1 (arithmetic; also stated by CFi.cn 8 Dec 2026).
- Solar Hijri: 8 Dec 2026 = 17 Azar 1405.
"""
import os, re, subprocess, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-12-08", "imports-outpace"
ORDER = ["fa", "en", "ru", "ar"]
PHOTO = "../photos/tianjin-port-container-terminal-2011-band.jpg"
Z = "\u200c"

T = {
"en": dict(
    kicker="China customs data · Xinhua", date="8 December 2026",
    h="China’s imports are<br>outpacing its exports",
    deck="Customs figures released today: January–November goods trade reached 49.8 trillion yuan, up 20.8% year on year. Imports grew 6.5 points faster than exports.",
    cap="Growth, Jan–Nov 2026, year on year",
    il="Imports", iv="20.93 trn yuan", ig="+24.6%",
    el="Exports", ev="28.87 trn yuan", eg="+18.1%",
    c1="9.08", c1u="trn yuan of mechanical & electrical imports", c1l="+35.8% · 43.4% of all imports",
    c2="4.99", c2u="trn yuan traded in November", c2l="+27.8% year on year",
    c3="2-digit", c3u="import growth", c3l="metal ores, copper products, durian, salmon",
    tip="Selling into China? Imports of machinery, metal ores and copper are growing fast — have HS codes and documents ready before you quote.",
    src="Source: General Administration of Customs via Xinhua, 8 Dec 2026. Photo: Arrorro, Tianjin Port container terminals, 2011, <span style='white-space:nowrap'>CC BY-SA 3.0</span> (illustrative).",
),
"fa": dict(
    kicker="دادهٔ گمرک چین · شین‌هوا", date="۱۷ آذر ۱۴۰۵",
    h="رشد واردات چین<br>از صادرات پیشی گرفت",
    deck="گمرک چین امروز اعلام کرد: تجارت کالایی در یازده ماه نخست ۲۰۲۶ به ۴۹٫۸ هزار میلیارد یوان رسید؛ ۲۰٫۸٪ بیشتر از سال قبل. رشد واردات ۶٫۵ واحد درصد از صادرات سریع‌تر بود.",
    cap="رشد ژانویه تا نوامبر ۲۰۲۶ نسبت به سال قبل",
    il="واردات", iv="۲۰٫۹۳ هزار میلیارد یوان", ig="+۲۴٫۶٪",
    el="صادرات", ev="۲۸٫۸۷ هزار میلیارد یوان", eg="+۱۸٫۱٪",
    c1="۹٫۰۸", c1u="هزار میلیارد یوان واردات ماشین‌آلات و کالای برقی", c1l="رشد ۳۵٫۸٪ · ۴۳٫۴٪ کل واردات",
    c2="۴٫۹۹", c2u="هزار میلیارد یوان تجارت در ماه نوامبر", c2l="رشد ۲۷٫۸٪ نسبت به سال قبل",
    c3="دورقمی", c3u="رشد واردات", c3l="سنگ‌های فلزی، محصولات مسی، دوریان، ماهی سالمون",
    tip="به چین می‌فروشید؟ واردات ماشین‌آلات، سنگ فلزی و مس به‌سرعت رشد می‌کند؛ کد HS و مدارک را پیش از ارائهٔ قیمت آماده کنید.",
    src="منبع: گمرک چین به نقل از شین‌هوا، ۱۷ آذر ۱۴۰۵. عکس: Arrorro، پایانه‌های کانتینری بندر تیانجین، ۲۰۱۱، <span dir='ltr' style='white-space:nowrap'>CC BY-SA 3.0</span> (تصویر توضیحی).",
),
"ru": dict(
    kicker="Таможня КНР · Синьхуа", date="8 декабря 2026",
    h="Импорт Китая растёт<br>быстрее экспорта",
    deck="Таможня сообщила сегодня: за январь–ноябрь товарооборот достиг 49,8 трлн юаней, +20,8\u00a0% к прошлому году. Импорт рос на 6,5 п.\u00a0п. быстрее экспорта.",
    cap="Рост за январь–ноябрь 2026 г. к прошлому году",
    il="Импорт", iv="20,93 трлн юаней", ig="+24,6\u00a0%",
    el="Экспорт", ev="28,87 трлн юаней", eg="+18,1\u00a0%",
    c1="9,08", c1u="трлн юаней — импорт машин и электротехники", c1l="+35,8\u00a0% · 43,4\u00a0% всего импорта",
    c2="4,99", c2u="трлн юаней — оборот за ноябрь", c2l="+27,8\u00a0% к прошлому году",
    c3="Двузначный", c3u="рост импорта", c3l="руды металлов, медный прокат, дуриан, лосось",
    tip="Продаёте в Китай? Импорт машин, металлических руд и меди быстро растёт — подготовьте коды HS и документы до коммерческого предложения.",
    src="Источник: Главное таможенное управление КНР, по данным Синьхуа, 8 декабря 2026 г. Фото: Arrorro, контейнерные терминалы порта Тяньцзинь, 2011, <span style='white-space:nowrap'>CC BY-SA 3.0</span> (иллюстрация).",
),
"ar": dict(
    kicker="بيانات الجمارك الصينية · شينخوا", date="8 ديسمبر 2026",
    h="واردات الصين تنمو<br>أسرع من صادراتها",
    deck="أعلنت الجمارك اليوم: بلغت تجارة السلع في الأشهر الأحد عشر الأولى 49.8 تريليون يوان، بزيادة 20.8% على أساس سنوي. ونمت الواردات أسرع من الصادرات بـ6.5 نقطة مئوية.",
    cap="النمو من يناير إلى نوفمبر 2026 على أساس سنوي",
    il="الواردات", iv="20.93 تريليون يوان", ig="+24.6%",
    el="الصادرات", ev="28.87 تريليون يوان", eg="+18.1%",
    c1="9.08", c1u="تريليون يوان واردات المنتجات الميكانيكية والكهربائية", c1l="نمو 35.8% · 43.4% من إجمالي الواردات",
    c2="4.99", c2u="تريليون يوان تجارة شهر نوفمبر", c2l="نمو 27.8% على أساس سنوي",
    c3="برقمين", c3u="نمو الواردات", c3l="خامات المعادن، منتجات النحاس، الدوريان، السلمون",
    tip="تبيعون إلى الصين؟ واردات الآلات وخامات المعادن والنحاس تنمو بسرعة — جهّزوا رموز HS والمستندات قبل تقديم العروض.",
    src="المصدر: الإدارة العامة للجمارك الصينية عبر شينخوا، 8 ديسمبر 2026. الصورة: Arrorro، محطات حاويات ميناء تيانجين، 2011، <span dir='ltr' style='white-space:nowrap'>CC BY-SA 3.0</span> (توضيحية).",
),
}

def ltr(s):  # isolate numbers / Latin runs inside RTL text
    parts = re.split(r"(<[^>]+>)", s); out = []
    for p in parts:
        out.append(p if p.startswith("<") else re.sub(r"([+\-]?[A-Za-z0-9۰-۹.,٫%٪+]+(?:[ .][A-Za-z0-9۰-۹.,٫%٪]+)*)", r"<bdi>\1</bdi>", p))
    return "".join(out)

FONTS = {
 "en": ("'Unbounded','Inter',sans-serif", "'Inter',sans-serif", "'Unbounded','Inter',sans-serif", "50px", "1.12"),
 "ru": ("'Unbounded','Inter',sans-serif", "'Inter',sans-serif", "'Unbounded','Inter',sans-serif", "46px", "1.14"),
 "fa": ("'Vazirmatn',sans-serif", "'Vazirmatn','Inter',sans-serif", "'Vazirmatn','Unbounded',sans-serif", "54px", "1.28"),
 "ar": ("'IBM Plex Sans Arabic',sans-serif", "'IBM Plex Sans Arabic','Inter',sans-serif", "'IBM Plex Sans Arabic','Unbounded',sans-serif", "52px", "1.3"),
}

BASE_CSS = """
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;background:#0E1A26;color:#EEF0EC;overflow:hidden}}
body{{font-family:{bf};position:relative}}
.band{{position:absolute;left:0;right:0;top:0;height:446px;overflow:hidden;background:#0E1A26}}
.band img{{width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.25) brightness(.95);mix-blend-mode:luminosity;opacity:.9}}
.band .tone{{position:absolute;inset:0;background:linear-gradient(100deg,rgba(14,26,38,.15),rgba(200,132,75,.28));mix-blend-mode:color}}
.band .fade{{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(14,26,38,.55) 0%,rgba(14,26,38,0) 30%,rgba(14,26,38,.15) 62%,#0E1A26 100%)}}
.mast{{position:absolute;top:58px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;z-index:3}}
.k{{font:600 17px/1 {bf};letter-spacing:.14em;text-transform:uppercase;color:#EEF0EC}}
.k:before{{content:"";display:inline-block;width:28px;height:2px;background:#C8844B;vertical-align:middle;margin-inline-end:14px}}
[dir=rtl] .k{{letter-spacing:0;text-transform:none;font-size:20px}}
.date{{font:400 17px/1 {bf};color:#C9D3DB}}
[dir=rtl] .date{{font-size:19px}}
.main{{position:absolute;left:72px;right:72px;top:326px;z-index:2}}
.echo-wrap{{position:absolute;inset:0;overflow:hidden;z-index:1}}
h1{{font:700 {hs}/{hlh} {hf};color:#EEF0EC;letter-spacing:-0.015em}}
[dir=rtl] h1{{letter-spacing:0;font-weight:800}}
"""

def html(lang):
    hf, bf, nf, hs, hlh = FONTS[lang]
    rtl = lang in ("fa", "ar")
    t = {k: (ltr(v) if rtl and k not in ("src","h") else v) for k, v in T[lang].items()}
    big = "46px"
    css = BASE_CSS.format(bf=bf, hf=hf, hs=hs, hlh=hlh) + f"""
.deck{{margin-top:20px;font:400 {'22px' if not rtl else '23px'}/1.5 {bf};color:#C9D3DB;max-width:920px}}
.tally{{margin-top:40px;padding:22px 0 8px;border-top:1px solid rgba(159,176,190,.28)}}
.cap{{font:600 14px/1 {bf};letter-spacing:.12em;text-transform:uppercase;color:#9FB0BE;margin-bottom:18px}}
[dir=rtl] .cap{{letter-spacing:0;text-transform:none;font-size:17px}}
.row{{display:grid;grid-template-columns:{'170px' if lang!='ru' else '170px'} 1fr 236px;align-items:center;gap:22px;margin-bottom:18px}}
.row .lab{{font:600 22px/1.1 {bf};color:#EEF0EC}}
.row .lab small{{display:block;font:400 15px/1.3 {bf};color:#9FB0BE;margin-top:6px}}
.track{{height:34px;background:rgba(42,58,74,.7);position:relative}}
.bar{{position:absolute;top:0;bottom:0;inset-inline-start:0}}
.imp .bar{{width:100%;background:linear-gradient(90deg,#A9652F,#C8844B 60%,#E0A472)}}
[dir=rtl] .imp .bar{{background:linear-gradient(270deg,#A9652F,#C8844B 60%,#E0A472)}}
.exp .bar{{width:73.6%;background:#9FB0BE}}
.row .g{{font:700 {big}/1 {nf};text-align:end;letter-spacing:-0.02em}}
[dir=rtl] .row .g{{letter-spacing:0}}
.imp .g{{color:#E0A472}} .exp .g{{color:#C9D3DB}}
.chips{{margin-top:34px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:26px}}
.chip{{border-top:2px solid #C8844B;padding-top:14px}}
.chip+.chip{{border-top-color:#566A7C}}
.chip .n{{font:700 {'36px' if lang!='ru' else '30px'}/1 {nf};color:#EEF0EC;letter-spacing:-0.02em}}
[dir=rtl] .chip .n{{letter-spacing:0;font-size:38px}}
.chip .u{{font:600 16px/1.3 {bf};color:#EEF0EC;margin-top:10px}}
.chip .l{{font:400 15px/1.35 {bf};color:#9FB0BE;margin-top:6px}}
[dir=rtl] .chip .u{{font-size:17px}} [dir=rtl] .chip .l{{font-size:16px}}
.tip{{margin-top:44px;padding-inline-start:20px;border-inline-start:3px solid #C8844B;font:400 {'21px' if not rtl else '21px'}/1.45 {bf};color:#EEF0EC;max-width:930px}}
.foot{{position:absolute;left:72px;right:72px;bottom:52px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;
  padding-top:18px;border-top:1px solid rgba(159,176,190,.28);z-index:2}}
.foot .src{{font:400 {'13px' if not rtl else '14px'}/1.45 {bf};color:#8FA0AE;max-width:560px}}
.foot .end{{display:flex;align-items:center;gap:20px;flex:none}}
.foot .url{{font:600 17px/1 'Inter',sans-serif;letter-spacing:.04em;color:#EEF0EC}}
.lw-sig{{--lw-sig-h:50px;--lw-ink:#EEF0EC;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#EEF0EC;--lw-echo-op:.045;--lw-echo-size:460px}}
{MARK_CSS}
"""
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css"><style>{css}</style></head><body>
<div class="echo-wrap">{echo("left" if rtl else "right", "-150px", "-150px")}</div>
<div class="band"><img src="{PHOTO}" alt=""><div class="tone"></div><div class="fade"></div></div>
<div class="mast"><span class="k">{t['kicker']}</span><span class="date">{t['date']}</span></div>
<div class="main">
  <h1>{t['h']}</h1>
  <div class="deck">{t['deck']}</div>
  <div class="tally">
    <div class="cap">{t['cap']}</div>
    <div class="row imp"><div class="lab">{t['il']}<small>{t['iv']}</small></div><div class="track"><div class="bar"></div></div><div class="g"><bdi dir="ltr">{T[lang]['ig']}</bdi></div></div>
    <div class="row exp"><div class="lab">{t['el']}<small>{t['ev']}</small></div><div class="track"><div class="bar"></div></div><div class="g"><bdi dir="ltr">{T[lang]['eg']}</bdi></div></div>
  </div>
  <div class="chips">
    <div class="chip"><div class="n">{t['c1']}</div><div class="u">{t['c1u']}</div><div class="l">{t['c1l']}</div></div>
    <div class="chip"><div class="n">{t['c2']}</div><div class="u">{t['c2u']}</div><div class="l">{t['c2l']}</div></div>
    <div class="chip"><div class="n">{t['c3']}</div><div class="u">{t['c3u']}</div><div class="l">{t['c3l']}</div></div>
  </div>
  <div class="tip">{t['tip']}</div>
</div>
<div class="foot"><div class="src">{t['src']}</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</body></html>"""

def html_sources():
    bf, hf = "'Inter',sans-serif", "'Unbounded','Inter',sans-serif"
    css = BASE_CSS.format(bf=bf, hf=hf, hs="44px", hlh="1.15") + f"""
.main{{top:380px}}
.p{{margin-top:22px;font:400 21px/1.5 {bf};color:#C9D3DB;max-width:920px}}
.p b{{color:#EEF0EC;font-weight:600}}
.links{{margin-top:30px;font:400 16px/1.6 'Inter',sans-serif;color:#9FB0BE;word-break:break-all}}
.tip{{margin-top:34px;padding-inline-start:20px;border-inline-start:3px solid #C8844B;font:600 24px/1.4 {bf};color:#EEF0EC}}
.foot{{position:absolute;left:72px;right:72px;bottom:52px;display:flex;justify-content:space-between;align-items:flex-end;gap:24px;
  padding-top:18px;border-top:1px solid rgba(159,176,190,.28);z-index:2}}
.foot .src{{font:400 13px/1.45 {bf};color:#8FA0AE;max-width:560px}}
.foot .end{{display:flex;align-items:center;gap:20px;flex:none}}
.foot .url{{font:600 17px/1 'Inter',sans-serif;letter-spacing:.04em;color:#EEF0EC}}
.lw-sig{{--lw-sig-h:50px;--lw-ink:#EEF0EC;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#EEF0EC;--lw-echo-op:.045;--lw-echo-size:460px}}
{MARK_CSS}
"""
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css"><style>{css}</style></head><body>
<div class="echo-wrap">{echo("right", "-150px", "-150px")}</div>
<div class="band"><img src="{PHOTO}" alt=""><div class="tone"></div><div class="fade"></div></div>
<div class="mast"><span class="k">Sources · Photo credit</span><span class="date">8 December 2026</span></div>
<div class="main">
  <h1>General Administration<br>of Customs, via Xinhua</h1>
  <div class="p">January–November 2026: goods trade <b>49.8 trillion yuan, +20.8%</b>. Imports <b>20.93 trillion, +24.6%</b>; exports <b>28.87 trillion, +18.1%</b>. Mechanical and electrical imports <b>9.08 trillion, +35.8%</b> (43.4% of imports). November alone <b>4.99 trillion, +27.8%</b>. Metal ores, copper products, durian and salmon imports grew by double digits.</div>
  <div class="links">news.cn/20261208/9c10a20045fb4281bae394b733e90068/c.html<br>english.news.cn/20261208/23f420c5789d4b58891776daaedd5d35/c.html</div>
  <div class="tip">Sourcing from China or selling into it? Talk to LinkWin.</div>
</div>
<div class="foot"><div class="src">Photo: Arrorro, Tianjin Port container terminals (TCT, Orient and Five Continents), 13 May 2011, CC BY-SA 3.0, cropped and toned. Illustrative.</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</body></html>"""

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "posts", DATE), exist_ok=True)
    items = [a for a in sys.argv[1:]] or (ORDER + ["src"])
    rc = 0
    for item in items:
        if item == "src":
            tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-5-src.html"); doc = html_sources(); name = f"{DATE}-{SLUG}-5-src.jpg"
        else:
            tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-{item}.html"); doc = html(item); name = f"{DATE}-{SLUG}-{ORDER.index(item)+1}-{item}.jpg"
        open(tpl, "w", encoding="utf-8").write(doc)
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl, os.path.join(ROOT, "posts", DATE, name), "feed"])
        rc = rc or r.returncode
    sys.exit(rc)
