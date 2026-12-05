"""LinkWin daily carousel, 5 Dec 2026 — China's services trade, Jan-Oct 2026 (MOFCOM).

CREATIVE BRIEF
Concept name: "Open Reach" — a pale, open-water editorial: a real containership
  on a silver roadstead, then a light typographic ledger of today's official
  services-trade figures. Bright and airy, after mid-dark coke/rust staff
  (4 Dec), dark note-green certificate (2 Dec) and mid-warm slag docket (1 Dec).
Palette: paper #F3F0E8, ink #1B2A30, sea #1A6B54, mist #D7DEE2, haze #5E6B70,
  chalk #F7F5F0, seal red on the seal only.
Type: Cormorant Garamond 700 (headlines and the 36.9 figure, EN/RU) + Manrope
  500/600 (EN body); Manrope 500/700 (RU body); Vazirmatn 800/500 (FA);
  IBM Plex Sans Arabic 700/400 (AR).
Imagery: photos/ever-genius-cuxhaven-2024.jpg — Ever Genius, Elbe mouth off
  Cuxhaven, 29 Oct 2024, Dietmar Rabich, CC BY-SA 4.0. Cropped to drop the
  grassy foreshore and a distant cyclist. Illustrative of ocean transport,
  not a Chinese port. Credited on-slide.
Logo: "Seal signature + echo" — sea-green seal + ink wordmarks in the footer;
  5% ink echo cropped at the lower-end corner of the paper field.
Carousel order (random first = FA, ≠ RU of 4 Dec):
  FA → EN → AR → RU.
PRC compliance: official MOFCOM services-trade statistics, carried by Xinhua
  (3 Dec 2026) and China News Service (4 Dec 2026). Strictly commercial and
  neutral. No maps, flags, territorial issues, sanctions or trade-war framing,
  no leaders, religion, ethnic issues, no Five-Year Plan language on the slide.
  "Travel services" is named only as the official first-ranked category, as
  MOFCOM stated. Photo is credited as Cuxhaven / Elbe, illustrative.

FACTS (fetched 5 Dec 2026)
- MOFCOM Department of Trade in Services, 3 Dec 2026 16:16 GMT+8:
  https://www.mofcom.gov.cn/xwfb/sjfzrfb/art/2026/art_7c028d8e3fd349d6b1a8d91ca3cfc0d5.html
  Same figures on MOFCOM Trade in Services portal:
  https://tradeinservices.mofcom.gov.cn/article/xwdt/fmrd/202612/202146.html
- Xinhua English, 3 Dec 2026 20:02 GMT+8:
  https://english.news.cn/20261203/c70cf0ac46614cbe848a8d325a9607ee/c.html
  (rounds the total to 6.4 trillion yuan, about US$954 billion)
- China News Service / CCTV, 4 Dec 2026 21:36 GMT+8:
  https://www.chinanews.com.cn/cj/2026/12-04/10743058.shtml
- Jan-Oct 2026 services imports and exports: RMB 63,993.9 billion, +8.7% y/y.
- Exports: 25,217.7 billion yuan, +14%. Imports: 38,776.2 billion yuan, +5.5%.
- Services-trade deficit: 13,558.5 billion yuan, narrowed 1,086.6 billion y/y.
- Transport services: 14,531.1 billion yuan, +36.9%, now the second-largest
  services line, after travel. Transport exports 5,419.3 billion, +31.5%;
  imports 9,111.8 billion, +40.3%. (Slide uses the combined 36.9% / 1.45 tn.)
- Knowledge-intensive services: 27,944.1 billion yuan, +7.2%, 43.7% of the
  total. (Exports +10.9% / 53.5% of services exports reserved for the caption.)
- Tip: freight, insurance and other transport charges sit in the services
  account, not in the goods-trade figures most traders watch.
- Solar Hijri: 5 Dec 2026 = 14 Azar 1405; MOFCOM release 3 Dec = 12 Azar 1405.
"""
import os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-12-05", "services-trade"
ORDER = ["fa", "en", "ar", "ru"]
PHOTO = "../photos/ever-genius-cuxhaven-2024.jpg"

T = {
"en": dict(
    kicker="Services trade · MOFCOM",
    date="5 December 2026",
    h="Transport jumps to No. 2<br>in China's services trade",
    deck="In January–October 2026, China's services imports and exports reached 6.40 trillion yuan (about US$954 billion), up 8.7% year on year. Transport rose 36.9% to 1.45 trillion yuan — second only to travel.",
    key="36.9%",
    key_u="transport services",
    key_l="Jan–Oct, to 1.45 trillion yuan",
    d1="6.40",
    d1u="trillion yuan",
    d1l="total services trade, +8.7%",
    d2="+14%",
    d2u="services exports",
    d2l="to 2.52 trillion yuan",
    d3="43.7%",
    d3u="knowledge-intensive",
    d3l="share of services trade",
    tip="Freight, insurance and other transport charges sit in the services account — not in the goods-trade figures most traders watch.",
    src="Source: MOFCOM, 3 December 2026, via Xinhua. Photo: Dietmar Rabich, Ever Genius off Cuxhaven, CC BY-SA 4.0 (illustrative).",
),
"fa": dict(
    kicker="تجارت خدمات · وزارت بازرگانی چین",
    date="۱۴ آذر ۱۴۰۵",
    h="حمل‌ونقل به رتبهٔ دوم<br>تجارت خدمات چین رسید",
    deck="از ژانویه تا اکتبر ۲۰۲۶، صادرات و واردات خدمات چین به <span style='white-space:nowrap'>۶٫۴۰ تریلیون یوان</span> (حدود <span style='white-space:nowrap'>۹۵۴ میلیارد دلار</span>) رسید؛ <span style='white-space:nowrap'>۸٫۷ درصد</span> بیشتر از سال قبل. حمل‌ونقل با رشد <span style='white-space:nowrap'>۳۶٫۹ درصد</span> به <span style='white-space:nowrap'>۱٫۴۵ تریلیون یوان</span> رسید و پس از سفر، دومین حوزه شد.",
    key="۳۶٫۹٪",
    key_u="خدمات حمل‌ونقل",
    key_l="ژانویه تا اکتبر، ۱٫۴۵ تریلیون یوان",
    d1="۶٫۴۰",
    d1u="تریلیون یوان",
    d1l="کل تجارت خدمات، ۸٫۷٪+",
    d2="+۱۴٪",
    d2u="صادرات خدمات",
    d2l="تا ۲٫۵۲ تریلیون یوان",
    d3="۴۳٫۷٪",
    d3u="خدمات دانش‌محور",
    d3l="سهم از تجارت خدمات",
    tip="کرایه، بیمه و سایر هزینه‌های حمل در حساب خدمات ثبت می‌شود — نه در ارقام تجارت کالا که معمولاً دنبال می‌کنید.",
    src="منبع: وزارت بازرگانی چین، ۱۲ آذر ۱۴۰۵، شین‌هوا. عکس: رابیخ (تزیینی)، <span dir='ltr'>CC BY-SA 4.0</span>.",
),
"ru": dict(
    kicker="Торговля услугами · Минкоммерции КНР",
    date="5 декабря 2026",
    h="Транспорт вышел на второе<br>место в торговле услугами Китая",
    deck="За январь–октябрь 2026 года оборот услуг Китая составил 6,40 трлн юаней (около 954 млрд долл. США), +8,7 % к прошлому году. Транспорт вырос на 36,9 % до 1,45 трлн юаней и занял второе место после поездок.",
    key="36,9 %",
    key_u="транспортные услуги",
    key_l="январь–октябрь, до 1,45 трлн юаней",
    d1="6,40",
    d1u="трлн юаней",
    d1l="весь оборот услуг, +8,7 %",
    d2="+14 %",
    d2u="экспорт услуг",
    d2l="до 2,52 трлн юаней",
    d3="43,7 %",
    d3u="наукоёмкие услуги",
    d3l="доля в обороте услуг",
    tip="Фрахт, страхование и прочие транспортные расходы учитываются в услугах — а не в цифрах торговли товарами, за которыми обычно следят.",
    src="Источник: Минкоммерции КНР, 3 декабря 2026 г., по сообщению Синьхуа. Фото: Дитмар Рабих, судно Ever Genius у Куксхафена, CC BY-SA 4.0 (иллюстрация).",
),
"ar": dict(
    kicker="تجارة الخدمات · وزارة التجارة الصينية",
    date="5 ديسمبر 2026",
    h="النقل يصعد إلى المرتبة الثانية<br>في تجارة الخدمات الصينية",
    deck="من يناير إلى أكتوبر 2026 بلغت صادرات وواردات الخدمات في الصين 6.40 تريليون يوان (نحو 954 مليار دولار)، بزيادة 8.7% عن السنة السابقة. وارتفعت خدمات النقل 36.9% إلى 1.45 تريليون يوان، لتحتل المرتبة الثانية بعد السفر.",
    key="36.9%",
    key_u="خدمات النقل",
    key_l="يناير–أكتوبر، إلى 1.45 تريليون يوان",
    d1="6.40",
    d1u="تريليون يوان",
    d1l="إجمالي تجارة الخدمات، +8.7%",
    d2="+14%",
    d2u="صادرات الخدمات",
    d2l="إلى 2.52 تريليون يوان",
    d3="43.7%",
    d3u="الخدمات كثيفة المعرفة",
    d3l="حصتها من تجارة الخدمات",
    tip="أجور الشحن والتأمين وسائر تكاليف النقل تُحتسب في حساب الخدمات، لا في أرقام تجارة السلع التي يتابعها معظم التجار.",
    src="المصدر: وزارة التجارة الصينية، 3 ديسمبر 2026، شينخوا. الصورة: رابيش (للتوضيح)، <span dir='ltr'>CC BY-SA 4.0</span>.",
),
}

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

def html(lang):
    t = {k: (bdi(v, lang, k) if isinstance(v, str) else v) for k, v in T[lang].items()}
    rtl = lang in ("fa", "ar")
    dire = "rtl" if rtl else "ltr"
    if lang == "fa":
        hf = "'Vazirmatn','Cormorant Garamond',sans-serif"
        bf = "'Vazirmatn','Manrope',sans-serif"
        nf = "'Vazirmatn','Cormorant Garamond',sans-serif"
        hsize, hlh, decksize, tipsize, keysize = "52px", "1.22", "22px", "21px", "108px"
    elif lang == "ar":
        hf = "'IBM Plex Sans Arabic','Cormorant Garamond',sans-serif"
        bf = "'IBM Plex Sans Arabic','Manrope',sans-serif"
        nf = "'IBM Plex Sans Arabic','Cormorant Garamond',sans-serif"
        hsize, hlh, decksize, tipsize, keysize = "48px", "1.28", "22px", "21px", "100px"
    elif lang == "ru":
        hf = "'Cormorant Garamond','Manrope',serif"
        bf = "'Manrope','Golos Text',sans-serif"
        nf = "'Cormorant Garamond','Manrope',serif"
        hsize, hlh, decksize, tipsize, keysize = "54px", "1.12", "22px", "21px", "118px"
    else:
        hf = "'Cormorant Garamond','Manrope',serif"
        bf = "'Manrope',sans-serif"
        nf = "'Cormorant Garamond','Manrope',serif"
        hsize, hlh, decksize, tipsize, keysize = "58px", "1.08", "22px", "21px", "124px"
    start, end = ("right", "left") if rtl else ("left", "right")
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{dire}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;background:#F3F0E8;color:#1B2A30;overflow:hidden}}
body{{font-family:{bf};position:relative}}
.photo{{position:absolute;top:0;left:0;right:0;height:468px;overflow:hidden}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:center 46%}}
.photo .shade{{position:absolute;left:0;right:0;bottom:0;height:120px;
  background:linear-gradient(to bottom,rgba(243,240,232,0),#F3F0E8)}}
.rule{{position:absolute;top:468px;left:0;right:0;height:3px;background:#1A6B54;z-index:2}}
.frame{{position:absolute;inset:0;padding:500px 64px 36px;display:flex;flex-direction:column}}
.mast{{display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin-bottom:18px}}
.k{{font:600 16px/1 {bf};letter-spacing:.12em;text-transform:uppercase;color:#1A6B54}}
[dir=rtl] .k{{letter-spacing:0;text-transform:none}}
.date{{font:500 16px/1 {bf};color:#5E6B70}}
h1{{font:700 {hsize}/{hlh} {hf};color:#1B2A30;letter-spacing:-0.02em;max-width:960px}}
[dir=rtl] h1{{letter-spacing:0}}
.deck{{margin-top:16px;font:500 {decksize}/1.45 {bf};color:#1B2A30;max-width:960px}}
.hero{{margin-top:28px;display:flex;align-items:flex-end;gap:28px}}
.keyn{{font:700 {keysize}/.85 {nf};color:#1A6B54;letter-spacing:-0.03em}}
[dir=rtl] .keyn{{letter-spacing:0}}
.keymeta{{padding-bottom:8px}}
.keyu{{font:600 22px/1.2 {bf};color:#1B2A30}}
.keyl{{margin-top:4px;font:400 18px/1.3 {bf};color:#5E6B70}}
.chips{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-top:26px}}
.chip{{background:#EAE6DC;padding:16px 16px 14px;border-top:3px solid #1A6B54}}
.chip .n{{font:700 34px/1 {nf};color:#1B2A30;letter-spacing:-0.02em}}
[dir=rtl] .chip .n{{letter-spacing:0}}
.chip .u{{font:600 15px/1.25 {bf};color:#1A6B54;margin-top:4px}}
.chip .l{{font:400 15px/1.35 {bf};color:#5E6B70;margin-top:5px}}
.tip{{margin-top:24px;padding-{start}:16px;border-{start}:3px solid #1A6B54;font:400 {tipsize}/1.45 {bf};color:#1B2A30;max-width:920px}}
.foot{{margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:20px;padding-top:16px;
  border-top:1px solid rgba(27,42,48,.16)}}
.foot .src{{font:400 13px/1.45 {bf};color:#5E6B70;max-width:660px}}
.foot .end{{display:flex;align-items:center;gap:16px;flex:none}}
.foot .url{{font:600 18px/1 {bf};letter-spacing:.04em;color:#1B2A30}}
[dir=rtl] .foot .url{{letter-spacing:0}}
.lw-sig{{--lw-sig-h:52px;--lw-ink:#1B2A30;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#1B2A30;--lw-echo-op:.05;--lw-echo-size:430px}}
{MARK_CSS}
</style></head>
<body>
<div class="photo"><img src="{PHOTO}" alt=""><div class="shade"></div></div>
<div class="rule"></div>
{echo("left" if rtl else "right", "40px", "-160px")}
<div class="frame">
  <div class="mast"><span class="k">{t['kicker']}</span><span class="date">{t['date']}</span></div>
  <h1>{t['h']}</h1>
  <div class="deck">{t['deck']}</div>
  <div class="hero">
    <div class="keyn">{t['key']}</div>
    <div class="keymeta">
      <div class="keyu">{t['key_u']}</div>
      <div class="keyl">{t['key_l']}</div>
    </div>
  </div>
  <div class="chips">
    <div class="chip"><div class="n">{t['d1']}</div><div class="u">{t['d1u']}</div><div class="l">{t['d1l']}</div></div>
    <div class="chip"><div class="n">{t['d2']}</div><div class="u">{t['d2u']}</div><div class="l">{t['d2l']}</div></div>
    <div class="chip"><div class="n">{t['d3']}</div><div class="u">{t['d3u']}</div><div class="l">{t['d3l']}</div></div>
  </div>
  <div class="tip">{t['tip']}</div>
  <div class="foot"><div class="src">{t['src']}</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</div>
</body></html>
"""

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "posts", DATE), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "templates"), exist_ok=True)
    langs = sys.argv[1:] or ORDER
    rc = 0
    for lang in langs:
        tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-{lang}.html")
        open(tpl, "w", encoding="utf-8").write(html(lang))
        n = ORDER.index(lang) + 1
        out = os.path.join(ROOT, "posts", DATE, f"{DATE}-{SLUG}-{n}-{lang}.jpg")
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl, out, "feed"])
        print(lang, "->", out, "rc", r.returncode)
        rc = rc or r.returncode
    sys.exit(rc)
