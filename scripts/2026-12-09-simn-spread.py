"""LinkWin daily carousel, 9 Dec 2026 — China silicomanganese: the south firms, the north holds.

CREATIVE BRIEF
Concept name: "Assay Sheet" — light, cool overcast-paper metallurgical spec sheet. Masthead rule, Oswald
  condensed headline, a framed photo "plate" (Fig. 1) of a ferromanganese works, then a horizontal
  price-spread rule (regional FeMn65Si17 quotes plotted on a yuan/t scale, low→high; RTL mirrors), three
  violet-ruled figure chips, a tip line and a footer signature. No dark navy band (8 Dec), no ticket (7 Dec),
  no bolted plate (6 Dec), no pale horizon photo (5 Dec).
Palette: fog paper #ECEBE7, ink #17151C, manganese violet #5A3F6B, mist #CFCCD3, slate #6E6A72,
  seal red #AC3E33 on the seal only.
Type: Oswald 600 (EN/RU headline + numerals) + IBM Plex Sans 400/600 (EN/RU body); Vazirmatn 800/400 (FA);
  Noto Kufi Arabic 700 headline + IBM Plex Sans Arabic 400/600 body (AR). No letter-spacing on Arabic script.
Imagery: photos/kosaya-gora-ferromanganese-works-2021.jpg (Celest, "Производство ферромарганца на
  Косогорском металлургическом заводе", 2021, CC BY-SA 4.0; illustrative, not a Chinese mill).
Logo: "Seal signature + echo" — seal red + ink wordmarks in the footer; 4% violet echo behind the spread rule.
Order (random first = EN, drawn from {EN, RU, AR} after FA of 8 Dec): EN → RU → FA → AR.
PRC compliance: Chinese market price data (Mysteel, iFinD). Commercial and neutral; no policy, no
  politics, no map, flags, leaders, religion, ethnic issues, Israel.

FACTS (fetched 9 Dec 2026; saved in posts/2026-12-09/sources/)
- Mysteel daily ferroalloy price-index summary, 9 Dec 2026 17:15 (via oilchem.net):
  https://www.oilchem.net/26-1209-17-31be47947f283606.html
  Silicomanganese national average 5,745.56 yuan/t, +10.60; south +28.24 to 5,876.16; north flat.
  (Also: FeSi 72 −21.42 to 5,539.83; 75 flat; Tianjin Gabon lump Mn ore −0.1 to 39 yuan/dmtu — not used.)
- iFinD regional FeMn65Si17 spot table via 10jqka, 9 Dec 2026 17:05:
  https://news.10jqka.com.cn/20261209/c682707323.shtml
  Inner Mongolia 5,700 (0), Gansu 5,630 (0), Shanxi 5,720, Shaanxi 5,710, Tianjin 5,750, Liaoning 5,850,
  Henan 5,780, Sichuan 5,870 (+50), Guizhou 5,850 (+50), Guangxi 5,900 (0), Yunnan 5,850 (+50).
  Spread lowest→highest = 5,900 − 5,630 = 270 yuan/t (arithmetic).
- Mysteel Inner Mongolia SiMn market, 9 Dec 2026 09:27: https://thj.mysteel.com/m/26120909/20934F71ABFE8B92.html
  FeMn65Si17 5,700 flat d/d (5,730 a week earlier). Notes: actual weight; cash, tax-inclusive, ex-works pickup,
  freight excluded.
- Solar Hijri: 9 Dec 2026 = 18 Azar 1405.
"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-12-09", "simn-spread"
ORDER = ["en", "ru", "fa", "ar"]
PHOTO = "../photos/kosaya-gora-ferromanganese-works-2021.jpg"
LO, HI = 5600, 5930
PTS = [(5630, "gansu"), (5700, "nm"), (5870, "sc"), (5900, "gx")]

T = {
"en": dict(
    kicker="Ferroalloys · Mysteel price index", date="9 December 2026",
    h="Silicomanganese:<br>the south firms,<br>the north holds",
    deck="China’s national average silicomanganese price rose 10.60 yuan to <b style='white-space:nowrap'>5,745.56 yuan/t</b> today. Southern prices gained 28.24 yuan; the north was flat.",
    avg="National avg 5,745.56",
    fig="Fig. 1 — Ferromanganese works (illustrative)",
    cap="FeMn65Si17 spot by region, yuan/t, 9 Dec",
    reg=dict(gansu="Gansu", nm="Inner Mongolia", sc="Sichuan", gx="Guangxi"),
    num=lambda v: f"{v:,}",
    c1="5,876.16", c1l="Southern average, +28.24",
    c2="Flat", c2l="Northern average, day on day",
    c3="270", c3l="yuan/t between the lowest and highest regional quote",
    tip="Comparing offers? Check the basis first: Mysteel’s regional quotes are tax-inclusive, cash, ex-works and exclude freight.",
    src="Sources: Mysteel price index and Inner Mongolia market, 9 Dec 2026; iFinD regional spot via 10jqka. Photo: Celest, Kosaya Gora works, 2021, <span style='white-space:nowrap'>CC BY-SA 4.0</span>.",
),
"ru": dict(
    kicker="Ферросплавы · индекс Mysteel", date="9 декабря 2026",
    h="Силикомарганец:<br>юг дорожает,<br>север стоит",
    deck="Средняя цена силикомарганца в Китае выросла сегодня на 10,60 юаня — до <b style='white-space:nowrap'>5745,56 юаня/т</b>. На юге +28,24 юаня, на севере без изменений.",
    avg="Средняя 5745,56",
    fig="Рис. 1 — Ферросплавный завод (иллюстрация)",
    cap="Спот FeMn65Si17 по регионам, юаней/т, 09.12.2026",
    reg=dict(gansu="Ганьсу", nm="Внутр. Монголия", sc="Сычуань", gx="Гуанси"),
    num=lambda v: f"{v:,}".replace(",", "\u202f"),
    c1="5876,16", c1l="Средняя на юге, +28,24",
    c2="0", c2l="Изменение на севере за день",
    c3="270", c3l="юаней/т между самой низкой и самой высокой котировкой",
    tip="Сравниваете предложения? Сначала проверьте базис: котировки Mysteel — с НДС, за наличный расчёт, самовывоз, без доставки.",
    src="Источники: индекс Mysteel и рынок Внутренней Монголии, 09.12.2026; спот iFinD по регионам через 10jqka. Фото: Celest, завод в Косой Горе, 2021, <span style='white-space:nowrap'>CC BY-SA 4.0</span>.",
),
"fa": dict(
    kicker="فروآلیاژ · شاخص قیمت Mysteel", date="۱۸ آذر ۱۴۰۵",
    h="سیلیکومنگنز:<br>جنوب گران‌تر شد،<br>شمال ثابت ماند",
    deck="میانگین قیمت سیلیکومنگنز در چین امروز ۱۰٫۶۰ یوان بالا رفت و به <b>۵٬۷۴۵٫۵۶ یوان در هر تن</b> رسید. جنوب ۲۸٫۲۴ یوان افزایش داشت و شمال بدون تغییر بود.",
    avg="میانگین کشوری ۵٬۷۴۵٫۵۶",
    fig="تصویر ۱ — کارخانهٔ فرومنگنز (تصویر توضیحی)",
    cap="قیمت نقدی FeMn65Si17 به تفکیک منطقه، یوان/تن، ۱۸ آذر",
    reg=dict(gansu="گانسو", nm="مغولستان داخلی", sc="سیچوان", gx="گوانگشی"),
    num=lambda v: f"{v:,}".translate(str.maketrans("0123456789,", "۰۱۲۳۴۵۶۷۸۹٬")),
    c1="۵٬۸۷۶٫۱۶", c1l="میانگین جنوب، ۲۸٫۲۴ یوان افزایش",
    c2="ثابت", c2l="میانگین شمال نسبت به دیروز",
    c3="۲۷۰", c3l="یوان/تن فاصلهٔ کمترین و بیشترین قیمت منطقه‌ای",
    tip="پیشنهادها را مقایسه می‌کنید؟ اول مبنای قیمت را ببینید: قیمت‌های Mysteel با مالیات، نقدی، تحویل درب کارخانه و بدون کرایه است.",
    src="منابع: شاخص Mysteel و بازار مغولستان داخلی، ۱۸ آذر ۱۴۰۵؛ قیمت‌های منطقه‌ای iFinD از 10jqka. عکس: Celest، کارخانهٔ کوسایا گورا، ۲۰۲۱، <span dir='ltr' style='white-space:nowrap'>CC BY-SA 4.0</span>.",
),
"ar": dict(
    kicker="السبائك الحديدية · مؤشر Mysteel", date="9 ديسمبر 2026",
    h="السيليكومنغنيز:<br>الجنوب يرتفع<br>والشمال يستقر",
    deck="ارتفع متوسط سعر السيليكومنغنيز في الصين اليوم <bdi>10.60</bdi> يوان إلى <b><bdi>5,745.56</bdi> يوان للطن</b>. وزادت أسعار الجنوب <bdi>28.24</bdi> يوان، فيما استقر الشمال.",
    avg="المتوسط الوطني <bdi>5,745.56</bdi>",
    fig="الشكل 1 — مصنع للمنغنيز الحديدي (صورة توضيحية)",
    cap="السعر الفوري لـ <bdi>FeMn65Si17</bdi> حسب المنطقة، يوان/طن، 9 ديسمبر",
    reg=dict(gansu="قانسو", nm="منغوليا الداخلية", sc="سيتشوان", gx="قوانغشي"),
    num=lambda v: f"{v:,}",
    c1="5,876.16", c1l="متوسط الجنوب، بزيادة <bdi>28.24</bdi>",
    c2="مستقر", c2l="متوسط الشمال مقارنة بالأمس",
    c3="270", c3l="يوان/طن بين أدنى وأعلى سعر إقليمي",
    tip="تقارن العروض؟ تحقّق من أساس السعر أولًا: أسعار Mysteel الإقليمية شاملة الضريبة، نقدًا، تسليم أرض المصنع ومن دون الشحن.",
    src="المصادر: مؤشر Mysteel وسوق منغوليا الداخلية، 9 ديسمبر 2026؛ أسعار iFinD الإقليمية عبر 10jqka. الصورة: Celest، مصنع كوسايا غورا، 2021، <bdi>CC BY-SA 4.0</bdi>.",
),
}

FONTS = {
 "en": ("'Oswald',sans-serif", "'IBM Plex Sans',sans-serif", "0.005em"),
 "ru": ("'Oswald',sans-serif", "'IBM Plex Sans',sans-serif", "0.005em"),
 "fa": ("'Vazirmatn',sans-serif", "'Vazirmatn','IBM Plex Sans',sans-serif", "0"),
 "ar": ("'Noto Kufi Arabic','Oswald',sans-serif", "'IBM Plex Sans Arabic','IBM Plex Sans',sans-serif", "0"),
}

def html(lang):
    t = T[lang]; rtl = lang in ("fa", "ar"); d = "rtl" if rtl else "ltr"
    hf, bf, ls = FONTS[lang]
    hw = "800" if lang == "fa" else ("700" if lang == "ar" else "600")
    hsize = {"en": 84, "ru": 80, "fa": 74, "ar": 66}[lang]
    hlh = {"en": 1.0, "ru": 1.02, "fa": 1.35, "ar": 1.45}[lang]
    side = "right" if rtl else "left"
    # spread rule markers
    marks = ""
    for i, (v, k) in enumerate(PTS):
        x = (v - LO) / (HI - LO) * 100
        up = i % 2 == 0
        marks += (f'<div class="pt {"up" if up else "dn"}" style="{side}:{x:.2f}%"><i></i>'
                  f'<span class="lab"><b>{t["num"](v)}</b><em>{t["reg"][k]}</em></span></div>')
    avg_x = (5745.56 - LO) / (HI - LO) * 100
    css = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:#ECEBE7;color:#17151C;font-family:{bf};position:relative}}
.echo-wrap{{position:absolute;inset:0;overflow:hidden;z-index:0}}
.page{{position:absolute;inset:0;padding:60px 64px 0;display:flex;flex-direction:column;z-index:1}}
.mast{{display:flex;justify-content:space-between;align-items:baseline;border-top:3px solid #17151C;padding-top:14px}}
.mast .k{{font:600 21px/1.2 {bf};color:#5A3F6B;letter-spacing:{'.06em' if not rtl else '0'};{'text-transform:uppercase;' if not rtl else ''}}}
.mast .date{{font:400 21px/1.2 {bf};color:#6E6A72}}
h1{{font-family:{hf};font-weight:{hw};font-size:{hsize}px;line-height:{hlh};letter-spacing:{ls};margin-top:26px;{'text-transform:uppercase;' if lang in ('en','ru') else ''}}}
.deck{{font:400 27px/1.42 {bf};margin-top:18px;color:#2A2730;max-width:940px}}
.deck b{{font-weight:600;color:#5A3F6B}}
.plate{{margin-top:24px;position:relative;height:250px;border:1.5px solid #17151C;overflow:hidden}}
.plate img{{width:100%;height:100%;object-fit:cover;object-position:50% 62%;filter:grayscale(.55) contrast(1.06) brightness(.98);display:block}}
.plate .tint{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(90,63,107,.18),rgba(90,63,107,0) 60%)}}
.fig{{font:400 17px/1.3 {bf};color:#6E6A72;margin-top:8px}}
.spread{{margin-top:22px;position:relative}}
.spread .cap{{font:600 20px/1.3 {bf};color:#17151C}}
.rule{{position:relative;height:150px;margin:0 34px}}
.rule .axis{{position:absolute;left:0;right:0;top:75px;height:3px;background:#17151C}}
.rule .band{{position:absolute;top:69px;height:15px;background:#CFCCD3;{side}:{(5630-LO)/(HI-LO)*100:.2f}%;width:{(5900-5630)/(HI-LO)*100:.2f}%}}
.rule .avg{{position:absolute;top:56px;width:3px;height:41px;background:#5A3F6B;{side}:{avg_x:.2f}%}}
.rule .avglab{{position:absolute;top:34px;{side}:{avg_x:.2f}%;transform:translateX({'50%' if rtl else '-50%'});font:600 15px/1 {bf};color:#5A3F6B;white-space:nowrap}}
.pt{{position:absolute;top:0;height:150px;width:0}}
.pt i{{position:absolute;top:67px;left:-9px;width:18px;height:18px;border-radius:50%;background:#ECEBE7;border:4px solid #17151C}}
.pt .lab{{position:absolute;left:0;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;white-space:nowrap;gap:3px}}
.pt.up .lab{{top:0}} .pt.dn .lab{{top:94px;flex-direction:column-reverse}}
.pt.dn .lab{{top:96px}}
.pt .lab b{{font:600 22px/1.05 {'Oswald' if lang!='fa' else 'Vazirmatn'},sans-serif}}
.pt .lab em{{font:400 16px/1.1 {bf};font-style:normal;color:#6E6A72}}
.chips{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:26px;margin-top:20px}}
.chip{{border-{'right' if rtl else 'left'}:4px solid #5A3F6B;padding-{'right' if rtl else 'left'}:16px}}
.chip .n{{font:{'800' if lang=='fa' else ('700' if lang=='ar' else '600')} {'44px' if lang in ('en','ru') else '38px'}/1.1 {hf if lang!='ar' else "'Oswald','Noto Kufi Arabic',sans-serif"}}}
.chip .l{{font:400 18px/1.35 {bf};color:#2A2730;margin-top:6px}}
.tip{{margin-top:22px;border-top:1.5px solid #17151C;padding-top:14px;font:600 21px/1.45 {bf};color:#17151C}}
.foot{{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px;z-index:2}}
.foot .src{{font:400 14.5px/1.4 {bf};color:#6E6A72;max-width:620px}}
.foot .end{{display:flex;align-items:center;gap:20px;flex:none}}
.foot .url{{font:600 17px/1 'IBM Plex Sans',sans-serif;letter-spacing:.04em;color:#17151C}}
.lw-sig{{--lw-sig-h:48px;--lw-ink:#17151C;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#5A3F6B;--lw-echo-op:.032;--lw-echo-size:520px}}
{MARK_CSS}
"""
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{d}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css"><style>{css}</style></head><body>
<div class="echo-wrap">{echo('left' if rtl else 'right', '170px', '-170px')}</div>
<div class="page">
 <div class="mast"><span class="k">{t['kicker']}</span><span class="date">{t['date']}</span></div>
 <h1>{t['h']}</h1>
 <div class="deck">{t['deck']}</div>
 <div class="plate"><img src="{PHOTO}" alt=""><div class="tint"></div></div>
 <div class="fig">{t['fig']}</div>
 <div class="spread"><div class="cap">{t['cap']}</div>
  <div class="rule" dir="ltr"><div class="axis"></div><div class="band"></div><div class="avg"></div><div class="avglab">{t['avg']}</div>{marks}</div></div>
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
    items = sys.argv[1:] or ORDER
    rc = 0
    for item in items:
        tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-{item}.html")
        open(tpl, "w", encoding="utf-8").write(html(item))
        name = f"{DATE}-{SLUG}-{ORDER.index(item)+1}-{item}.jpg"
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl, os.path.join(ROOT, "posts", DATE, name), "feed"])
        rc = rc or r.returncode
    sys.exit(rc)
