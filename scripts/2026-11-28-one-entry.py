"""LinkWin daily carousel, 28 Nov 2026 — One entry, two customs systems (Huangpu Customs "one declaration, two filings").

CREATIVE BRIEF
Concept "Fork Diagram": midnight-indigo flow diagram. One mint entry node (Single Window) splits into two lanes
  (Mainland China customs / Hong Kong, China customs) joined by a data-conversion strip; a big "≈30 min" number;
  a second panel of four chips for Yiwu Customs' 16 measures. No photo, no flags, no map.
Palette: midnight #0E1B2E, panel #15294A, line #2A4470, mint #5FD8B0, soft white #EEF3F8, periwinkle #8FA9E8, muted #93A5C0.
Type: Unbounded 700 + Golos Text (EN/RU); Vazirmatn 800/500 (FA); Noto Kufi Arabic 700 + IBM Plex Sans Arabic (AR).
Logo: seal signature in white tone + echo cropped by the diagram panel.
Order (random, first != RU of 27 Nov): AR, EN, FA, RU.
FACTS (fetched 28 Nov 2026)
- China News Service (chinanews.com.cn/dwq/2026/11-27/10738850.shtml), 27 Nov 2026 17:06: Huangpu Customs said first
  consignment (paper products for Hong Kong, via Dongguan customs) cleared under "one declaration, two filings" in its
  district; data entered once in the International Trade Single Window, converted automatically to mainland and Hong Kong
  customs formats and pushed to both systems; entry time saved about half an hour; part of Guangdong-HK-Macao Greater Bay Area rules alignment.
- NBD / Meijing (nbd.com.cn/articles/2026-11-27/4660763.html), 27 Nov 2026: Yiwu Customs issued 16 measures to facilitate
  cross-border trade: optimise trade structure, raise clearance efficiency, strengthen hub function, improve support mechanisms;
  incl. multimodal supervision, rail hub function, TIR transport support.
"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from linkwin_mark import MARK_CSS, signature, echo
DATE, SLUG = "2026-11-28", "one-entry"
ORDER = ["ar", "en", "fa", "ru"]
T = {
"en": dict(k="Customs · Guangdong–Hong Kong", d="28 Nov 2026",
 h="One entry, two customs systems",
 sub="Huangpu Customs (Dongguan) has cleared its first shipment with “one declaration, two filings”.",
 n1="Enter once", n1s="International Trade Single Window",
 cv="Converted automatically to each side’s format",
 l1="Mainland China customs", l2="Hong Kong, China customs",
 big="≈30 min", bigl="less data entry per shipment, as reported by Huangpu Customs",
 first="First consignment: paper products from Dongguan to Hong Kong, China",
 p2="Same day · Yiwu Customs: 16 measures", chips=["Trade mix","Faster clearance","Rail & multimodal hub","TIR transport"],
 tip="Ask your forwarder whether your customs district already offers the new mode.",
 src="Sources: China News Service (Huangpu Customs), 27 Nov 2026; National Business Daily (Yiwu Customs), 27 Nov 2026."),
"ru": dict(k="Таможня · Гуандун — Гонконг", d="28.11.2026",
 h="Один ввод — две таможенные системы",
 sub="Таможня Хуанпу (Дунгуань) оформила первую партию по модели «одна декларация, два уведомления».",
 n1="Ввод один раз", n1s="«Единое окно» внешней торговли",
 cv="Данные автоматически преобразуются в формат каждой стороны",
 l1="Таможня материкового Китая", l2="Таможня Гонконга (Китай)",
 big="≈30 мин", bigl="экономии на вводе данных по одной партии — по данным таможни Хуанпу",
 first="Первая партия: бумажная продукция из Дунгуаня в Гонконг (Китай)",
 p2="В тот же день · таможня Иу: 16 мер", chips=["Структура торговли","Быстрее оформление","Ж/д и мультимодальный узел","Перевозки TIR"],
 tip="Уточните у экспедитора, действует ли новый режим в вашем таможенном округе.",
 src="Источники: China News Service (таможня Хуанпу), 27.11.2026; «Мейцзин» NBD (таможня Иу), 27.11.2026."),
"fa": dict(k="گمرک · گوانگدونگ ـ هنگ‌کنگ", d="۷ آذر ۱۴۰۵ · ۲۸ نوامبر ۲۰۲۶",
 h="یک بار ثبت، دو سامانه گمرکی",
 sub="گمرک هوانگپو (دونگوان) نخستین محموله را با الگوی «یک اظهار، دو ثبت» ترخیص کرد.",
 n1="یک بار ثبت", n1s="«پنجره واحد» تجارت بین‌المللی",
 cv="تبدیل خودکار به قالب هر دو طرف",
 l1="گمرک سرزمین اصلی چین", l2="گمرک هنگ‌کنگ، چین",
 big="حدود ۳۰ دقیقه", bigl="صرفه‌جویی در ثبت اطلاعات هر محموله، به گفته گمرک هوانگپو",
 first="نخستین محموله: محصولات کاغذی از دونگوان به هنگ‌کنگ، چین",
 p2="همان روز · گمرک ییوو: ۱۶ اقدام", chips=["ترکیب تجارت","ترخیص سریع‌تر","هاب ریلی و ترکیبی","حمل TIR"],
 tip="از فورواردر خود بپرسید آیا حوزه گمرکی شما از این الگو استفاده می‌کند.",
 src="منابع: خدمات خبری چین (گمرک هوانگپو)، ۲۷ نوامبر ۲۰۲۶؛ روزنامه ملی کسب‌وکار (گمرک ییوو)، ۲۷ نوامبر ۲۰۲۶."),
"ar": dict(k="الجمارك · قوانغدونغ – هونغ كونغ", d="28 نوفمبر 2026",
 h="إدخال واحد لنظامين جمركيين",
 sub="أتمّت جمارك هوانغبو (دونغقوان) تخليص أول شحنة بنموذج «بيان واحد وتسجيلان».",
 n1="إدخال مرة واحدة", n1s="«النافذة الواحدة» للتجارة الدولية",
 cv="تحويل تلقائي إلى صيغة كل طرف",
 l1="جمارك البر الرئيسي للصين", l2="جمارك هونغ كونغ، الصين",
 big="نحو 30 دقيقة", bigl="توفير في إدخال بيانات كل شحنة، بحسب جمارك هوانغبو",
 first="أول شحنة: منتجات ورقية من دونغقوان إلى هونغ كونغ، الصين",
 p2="في اليوم نفسه · جمارك ييوو: 16 إجراءً", chips=["هيكل التجارة","تخليص أسرع","مركز سككي ومتعدد الوسائط","نقل TIR"],
 tip="اسأل شركة الشحن هل تطبّق دائرتك الجمركية النموذج الجديد.",
 src="المصادر: خدمة الأخبار الصينية (جمارك هوانغبو)، 27 نوفمبر 2026؛ صحيفة الأعمال الوطنية (جمارك ييوو)، 27 نوفمبر 2026."),
}
def html(lang):
    t = T[lang]; rtl = lang in ("fa", "ar")
    if lang == "fa": hf, bf, hw, hs, lh = "'Vazirmatn'", "'Vazirmatn'", 800, 80, 1.3
    elif lang == "ar": hf, bf, hw, hs, lh = "'Noto Kufi Arabic'", "'IBM Plex Sans Arabic'", 700, 74, 1.4
    else: hf, bf, hw, hs, lh = "'Unbounded'", "'Golos Text'", 700, 62 if lang == "en" else 52, 1.12
    bl = 1.65 if rtl else 1.35
    chips = "".join(f'<span class="chip">{c}</span>' for c in t["chips"])
    up = "" if rtl else "text-transform:uppercase;letter-spacing:.12em;"
    big_fs = 96 if lang == "en" else 88 if lang == "ru" else 62
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css"><style>
:root{{--bg:#0E1B2E;--pn:#15294A;--ln:#2A4470;--mi:#5FD8B0;--wh:#EEF3F8;--pe:#8FA9E8;--mu:#93A5C0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:radial-gradient(900px 600px at 85% 8%,#1B3560 0%,var(--bg) 70%);color:var(--wh);font-family:{bf},sans-serif;position:relative}}
.main{{position:absolute;left:72px;right:72px;top:60px;bottom:56px;display:flex;flex-direction:column}}
.mast{{display:flex;justify-content:space-between;font:600 {'19px' if rtl else '16px'}/1.3 {bf};{up}color:var(--mi)}}
.mast span:last-child{{color:var(--mu)}}
h1{{margin-top:34px;font:{hw} {hs}px/{lh} {hf},sans-serif;text-wrap:balance;letter-spacing:{'0' if rtl else '-.02em'}}}
.sub{{margin-top:20px;font:400 {'25px' if rtl else '24px'}/{bl} {bf};color:#C9D6E8;max-width:860px}}
.dia{{margin-top:46px;position:relative;overflow:hidden;background:var(--pn);border:1px solid var(--ln);border-radius:22px;padding:34px 36px 30px;display:grid;grid-template-columns:270px 1fr;gap:0 26px;align-items:center}}
.node{{position:relative;z-index:1;background:var(--mi);color:#08202A;border-radius:18px;padding:22px 20px;min-height:170px;display:flex;flex-direction:column;justify-content:center}}
.node b{{font:{hw} {'30px' if rtl else '27px'}/1.25 {hf},sans-serif}} .node small{{margin-top:8px;font:500 {'17px' if rtl else '16px'}/{bl} {bf}}}
.lanes{{position:relative;z-index:1;display:flex;flex-direction:column;gap:18px}}
.lane{{display:flex;align-items:center;gap:14px;border:1.5px solid var(--pe);border-radius:14px;padding:18px 20px;font:600 {'23px' if rtl else '22px'}/1.3 {bf}}}
.lane:before{{content:"";width:14px;height:14px;border-radius:50%;background:var(--pe);flex:none}}
.cv{{grid-column:1/-1;margin-top:22px;padding-top:16px;border-top:1px dashed var(--ln);font:500 {'19px' if rtl else '17px'}/{bl} {bf};color:var(--mi);position:relative;z-index:1;display:flex;gap:12px;align-items:center}}
.cv:before{{content:"⇄";font-size:26px}}
.key{{margin-top:46px;display:flex;align-items:center;gap:28px}}
.big{{font:{hw} {big_fs}px/1 {hf},sans-serif;color:var(--mi);white-space:nowrap}}
.bigl{{font:500 {'22px' if rtl else '20px'}/{bl} {bf};color:#C9D6E8;max-width:430px}}
.first{{margin-top:16px;font:400 {'20px' if rtl else '18px'}/{bl} {bf};color:var(--mu)}}
.p2{{margin-top:46px;border-top:1px solid var(--ln);padding-top:22px}}
.p2 h3{{font:600 {'21px' if rtl else '17px'}/1.3 {bf};{up}color:var(--pe);margin-bottom:14px}}
.chips{{display:flex;flex-wrap:wrap;gap:12px}}
.chip{{border:1.5px solid var(--ln);background:rgba(255,255,255,.04);border-radius:40px;padding:10px 22px;font:500 {'21px' if rtl else '19px'}/1.4 {bf}}}
.tip{{margin-top:44px;padding-{'right' if rtl else 'left'}:20px;border-{'right' if rtl else 'left'}:4px solid var(--mi);font:500 {'22px' if rtl else '20px'}/{bl} {bf}}}
.foot{{margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:28px;padding-top:14px;border-top:1px solid var(--ln)}}
.foot .src{{font:400 {'14px' if rtl else '13.5px'}/{1.6 if rtl else 1.45} {bf};color:var(--mu);max-width:560px}}
.foot .end{{display:flex;align-items:center;gap:22px}} .foot .url{{font:700 20px/1 'Unbounded',sans-serif;letter-spacing:.02em}}
.lw-sig{{--lw-sig-h:52px;--lw-ink:#EEF3F8;--lw-seal:#EEF3F8}}
.lw-echo{{--lw-echo:#EEF3F8;--lw-echo-op:.05;--lw-echo-size:380px}}
__MARKCSS__
</style></head><body><div class="main">
 <div class="mast"><span>{t['k']}</span><span>{t['d']}</span></div>
 <h1>{t['h']}</h1><div class="sub">{t['sub']}</div>
 <div class="dia">{echo('left' if rtl else 'right','-150px','-120px')}
  <div class="node"><b>{t['n1']}</b><small>{t['n1s']}</small></div>
  <div class="lanes"><div class="lane">{t['l1']}</div><div class="lane">{t['l2']}</div></div>
  <div class="cv">{t['cv']}</div></div>
 <div class="key"><div class="big"><bdi>{t['big']}</bdi></div><div class="bigl">{t['bigl']}</div></div>
 <div class="first">{t['first']}</div>
 <div class="p2"><h3>{t['p2']}</h3><div class="chips">{chips}</div></div>
 <div class="tip">{t['tip']}</div>
 <div class="foot"><div class="src">{t['src']}</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</div></body></html>""".replace('__MARKCSS__', MARK_CSS)

if __name__ == "__main__":
    for lang in (sys.argv[1:] or ORDER):
        tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-{lang}.html")
        open(tpl, "w", encoding="utf-8").write(html(lang))
        n = ORDER.index(lang) + 1
        out = os.path.join(ROOT, "posts", DATE, f"{DATE}-{SLUG}-{n}-{lang}.jpg")
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl, out, "feed"])
