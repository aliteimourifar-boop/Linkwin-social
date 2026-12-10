"""LinkWin daily carousel, 10 Dec 2026 — Yangshan adds a new automated terminal (Xiaoyangshan North, West Section I).

CREATIVE BRIEF
Concept name: "Quay Ruler" — mid-dark asphalt page under a full-bleed photograph of Yangshan's container lanes
  (graded, fading into the asphalt), wide Unbounded headline, one lane-amber hero figure, and a to-scale quay
  ruler: the 6,100 m Xiaoyangshan North quay plan with the 843 m West I section lit in amber (13.8 %), then three
  hairline chips, a tip with an amber lane-marking rule, footer signature. Not fog paper (9 Dec), not navy
  duotone band (8 Dec), no ticket (7 Dec), no bolted plate (6 Dec).
Palette: asphalt #232527, deep #17191A, chalk #F2F0EA, lane amber #E9B44C, concrete #8E9091, track #3C3F42,
  seal red #AC3E33 on the seal only.
Type: Unbounded 700 (EN/RU headline + figures) + Golos Text 400/600 (EN/RU body); Vazirmatn 900/400 (FA);
  Noto Naskh Arabic 700 headline + IBM Plex Sans Arabic 400/600 body (AR). No letter-spacing on Arabic script.
Imagery: photos/reel-yangshan-container-lanes.jpg (Reb42, "Yangshan-Port-Containers.jpg", CC BY 3.0;
  existing Yangshan terminal, illustrative — not West I).
Logo: "Seal signature" in the footer (seal red + chalk wordmarks) + faint amber echo cropped by the right edge.
Order (random first = RU, drawn from {FA, RU, AR} after EN of 9 Dec): RU → AR → FA → EN.
PRC compliance: Chinese port infrastructure from Xinhua / China News Service / SIPG. Commercial and neutral;
  no policy critique, politics, map, flags, leaders, religion, ethnic issues, Israel.

FACTS (fetched 10 Dec 2026; saved in posts/2026-12-10/sources/)
- Xinhua 10 Dec 2026 16:55: West I of Xiaoyangshan North at Yangshan began operations on 10 Dec, +1.5M TEU/yr;
  whole North area 11.6M TEU design, 7x70,000-t + 15x20,000-t berths (22), 6,100 m quay; West I ~840 m, four
  20,000-t berths, fully automated, all Chinese-made, all-electric zero-emission; full build-out around 2032;
  north side mainly feeder business, south side ocean mainline; Shanghai port 55.06M TEU in 2025.
- China News Service 10 Dec 2026 16:31: 843 m quay, four 20,000-t berths, +1.5M TEU; Shanghai port's third
  automated terminal; West I fills the shortage of small/medium container berths and lifts river-sea service.
- SIPG 3 Dec 2026: West I container quay 843 m, design capacity 1.5M TEU; North area 6,100 m, 11.6M TEU.
- Solar Hijri: 10 Dec 2026 = 19 Azar 1405; 3 Dec 2026 = 12 Azar 1405.
"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-12-10", "yangshan-west-one"
ORDER = ["ru", "ar", "fa", "en"]
PHOTO = "../photos/reel-yangshan-container-lanes.jpg"
FRAC = 843 / 6100

T = {
"en": dict(
    kicker="Ports · Shanghai · Yangshan", date="10 December 2026",
    h="Yangshan adds a new automated terminal",
    deck="Xiaoyangshan North’s West Section I opened today at Shanghai’s Yangshan Deep-Water Port: 843 m of quay and four 20,000-tonne-class berths. It is Shanghai port’s third automated terminal.",
    hero="+1.5 million TEU", herol="new yearly capacity, from 10 Dec",
    cap="Xiaoyangshan North quay plan, 6,100 m (to scale)",
    seg="West I · 843 m · open today", rest="Remaining sections · around 2032",
    c1="11.6M TEU", c1l="design capacity when complete",
    c2="22 berths", c2l="planned for the whole area",
    c3="All-electric", c3l="Chinese-made automated kit, zero-emission drive",
    tip="Shipping from the Yangtze by river–sea feeder? West I is built for smaller feeder ships, so ask your forwarder which Yangshan terminal your feeder will use.",
    src="Sources: Xinhua and China News Service, 10 Dec 2026; SIPG, 3 Dec 2026. Photo: Reb42, Yangshan Port, <span style='white-space:nowrap'>CC BY 3.0</span> (illustrative).",
),
"ru": dict(
    kicker="Порты · Шанхай · Яншань", date="10 декабря 2026",
    h="В Яншане заработал новый автоматизированный терминал",
    deck="Сегодня в глубоководном порту Яншань (Шанхай) открылся участок West I района Сяояншань-Север: 843 м причального фронта и четыре причала для судов класса 20 000 т. Это третий автоматизированный терминал порта Шанхай.",
    hero="+1,5 млн TEU", herol="новой мощности в год с 10 декабря",
    cap="План причального фронта Сяояншань-Север, 6100 м (в масштабе)",
    seg="West I · 843 м · открыт сегодня", rest="Остальные участки · около 2032 г.",
    c1="11,6 млн TEU", c1l="проектная мощность после завершения",
    c2="22 причала", c2l="в плане всего района",
    c3="Электро", c3l="китайское оборудование, электропривод без выбросов",
    tip="Везёте груз с Янцзы фидером «река–море»? West I рассчитан на небольшие фидерные суда — уточните у экспедитора, к какому терминалу Яншаня зайдёт ваш фидер.",
    src="Источники: Синьхуа и China News Service, 10.12.2026; SIPG, 03.12.2026. Фото: Reb42, порт Яншань, <span style='white-space:nowrap'>CC BY 3.0</span> (иллюстрация).",
),
"fa": dict(
    kicker="بندرها · شانگهای · یانگشان", date="۱۹ آذر ۱۴۰۵",
    h="یانگشان پایانهٔ خودکار تازه‌ای گرفت",
    deck="بخش غربی ۱ منطقهٔ شمالی شیائویانگشان در بندر آب‌های عمیق یانگشان شانگهای امروز به بهره‌برداری رسید: ۸۴۳ متر اسکله و چهار پهلوگاه برای کشتی‌های ۲۰ هزار تنی. این سومین پایانهٔ خودکار بندر شانگهای است.",
    hero="<bdi dir='ltr'>+۱٫۵</bdi> میلیون <bdi dir='ltr'>TEU</bdi>", herol="ظرفیت سالانهٔ تازه از ۱۹ آذر",
    cap="طرح اسکلهٔ شیائویانگشان شمالی، ۶٬۱۰۰ متر (به مقیاس)",
    seg="غربی ۱ · ۸۴۳ متر · از امروز فعال", rest="بخش‌های دیگر · حدود ۲۰۳۲ میلادی",
    c1="۱۱٫۶ میلیون", c1l="TEU ظرفیت طراحی پس از تکمیل",
    c2="۲۲ پهلوگاه", c2l="در طرح کل منطقه",
    c3="تمام‌برقی", c3l="تجهیزات خودکار ساخت چین، بدون آلایندگی",
    tip="بار شما با فیدر رودخانه–دریا از یانگ‌تسه می‌آید؟ غربی ۱ برای کشتی‌های فیدر کوچک‌تر ساخته شده؛ از فورواردر بپرسید فیدر شما در کدام پایانهٔ یانگشان پهلو می‌گیرد.",
    src="منابع: شین‌هوا و خبرگزاری چین، ۱۹ آذر ۱۴۰۵؛ <bdi>SIPG</bdi>، ۱۲ آذر ۱۴۰۵. عکس: <bdi>Reb42</bdi>، بندر یانگشان، <span dir='ltr' style='white-space:nowrap'>CC BY 3.0</span> (تصویر توضیحی).",
),
"ar": dict(
    kicker="الموانئ · شنغهاي · يانغشان", date="10 ديسمبر 2026",
    h="يانغشان تضيف محطة حاويات آلية جديدة",
    deck="بدأ اليوم تشغيل القسم الغربي الأول من منطقة شياويانغشان الشمالية في ميناء يانغشان للمياه العميقة في شنغهاي: رصيف بطول <bdi>843</bdi> مترًا وأربعة مراسٍ لسفن فئة <bdi>20</bdi> ألف طن. وهي ثالث محطة آلية في ميناء شنغهاي.",
    hero="<bdi dir='ltr'>+1.5</bdi> مليون <bdi dir='ltr'>TEU</bdi>", herol="طاقة سنوية جديدة منذ 10 ديسمبر",
    cap="مخطط رصيف شياويانغشان الشمالية، <bdi>6,100</bdi> متر (بمقياس الرسم)",
    seg="الغربي الأول · <bdi>843</bdi> م · يعمل اليوم", rest="الأقسام الباقية · نحو <bdi>2032</bdi>",
    c1="<bdi>11.6</bdi> مليون", c1l="حاوية نمطية: الطاقة التصميمية عند الاكتمال",
    c2="<bdi>22</bdi> مرسى", c2l="في مخطط المنطقة كلها",
    c3="كهربائية بالكامل", c3l="معدات آلية صينية الصنع، بلا انبعاثات",
    tip="تشحن من نهر اليانغتسي عبر سفن التغذية النهرية-البحرية؟ صُمّم القسم الغربي الأول لسفن التغذية الأصغر، فاسأل وكيل الشحن عن محطة يانغشان التي ستتوقف فيها سفينتك.",
    src="المصادر: شينخوا ووكالة أنباء الصين، 10 ديسمبر 2026؛ <bdi>SIPG</bdi>، 3 ديسمبر 2026. الصورة: <bdi>Reb42</bdi>، ميناء يانغشان، <bdi style='white-space:nowrap'>CC BY 3.0</bdi> (توضيحية).",
),
}

def html(lang):
    t = T[lang]; rtl = lang in ("fa", "ar"); d = "rtl" if rtl else "ltr"
    if lang == "fa":
        hf = "'Vazirmatn',sans-serif"; bf = "'Vazirmatn',sans-serif"; hw = 900; hs = "56px/1.25"; bs = "23px/1.7"
    elif lang == "ar":
        hf = "'Noto Naskh Arabic',serif"; bf = "'IBM Plex Sans Arabic',sans-serif"; hw = 700; hs = "58px/1.3"; bs = "23px/1.65"
    else:
        hf = "'Unbounded',sans-serif"; bf = "'Golos Text',sans-serif"; hw = 700; hs = ("50px/1.12" if lang == "en" else "44px/1.14"); bs = "22px/1.5"
    ls = "letter-spacing:.14em;text-transform:uppercase;" if not rtl else ""
    side = "right" if rtl else "left"
    css = f"""
html,body{{margin:0;width:1080px;height:1350px;overflow:hidden;background:#232527}}
body{{position:relative;font-family:{bf};color:#F2F0EA}}
.photo{{position:absolute;left:0;top:0;width:1080px;height:640px;overflow:hidden}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:50% 62%;filter:saturate(.78) contrast(1.06) brightness(.86)}}
.photo:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(23,25,26,.62) 0%,rgba(23,25,26,.05) 22%,rgba(35,37,39,0) 45%,rgba(35,37,39,.86) 80%,#232527 100%)}}
.echo-wrap{{position:absolute;inset:0;overflow:hidden;z-index:1}}
.page{{position:absolute;left:64px;right:64px;top:0;bottom:0;z-index:2}}
.mast{{position:absolute;top:52px;left:0;right:0;display:flex;justify-content:space-between;font:600 17px/1 {bf};{ls}color:#F2F0EA}}
.mast .date{{color:#E9B44C}}
h1{{position:absolute;left:0;right:0;bottom:772px;margin:0;font:{hw} {hs} {hf};color:#F2F0EA;{'' if rtl else 'letter-spacing:-.01em;'}text-shadow:0 2px 24px rgba(0,0,0,.35)}}
.deck{{position:absolute;left:0;right:0;top:600px;font:400 {bs} {bf};color:#D8D6D0}}
.hero{{position:absolute;left:0;right:0;top:772px;display:flex;align-items:baseline;gap:22px}}
.hero .n{{font:{'900' if lang=='fa' else '700'} {'60px' if lang in ('en','ru') else '62px'}/1 {hf if lang!='ar' else "'Unbounded','Noto Naskh Arabic',sans-serif"};color:#E9B44C;white-space:nowrap}}
.hero .l{{font:400 20px/1.3 {bf};color:#B9B8B3}}
.ruler{{position:absolute;left:0;right:0;top:870px}}
.ruler .cap{{font:600 16px/1 {bf};{ls}color:#8E9091;margin-bottom:14px}}
.bar{{position:relative;height:16px;background:#3C3F42}}
.bar .seg{{position:absolute;top:0;bottom:0;{side}:0;width:{FRAC*100:.2f}%;background:#E9B44C}}
.bar .tk{{position:absolute;top:-6px;bottom:-6px;width:2px;background:#F2F0EA}}
.lab{{display:flex;justify-content:space-between;margin-top:12px;font:400 18px/1.3 {bf}}}
.lab .a{{color:#E9B44C;font-weight:600}} .lab .b{{color:#B9B8B3}}
.chips{{position:absolute;left:0;right:0;top:1000px;display:grid;grid-template-columns:1fr 1fr 1.25fr;gap:26px}}
.chip{{border-top:1.5px solid #5A5D60;padding-top:12px}}
.chip .n{{font:{'900' if lang=='fa' else '700'} {'27px' if lang in ('en','ru') else '30px'}/1.15 {hf};color:#F2F0EA}}
.chip .l{{font:400 17px/1.35 {bf};color:#B9B8B3;margin-top:6px}}
.tip{{position:absolute;left:0;right:0;top:1118px;padding-{side}:22px;border-{side}:4px solid #E9B44C;font:600 {'19px/1.5' if lang in ('en','ru') else '19px/1.7'} {bf};color:#F2F0EA}}
.foot{{position:absolute;left:64px;right:64px;bottom:40px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px;z-index:2}}
.foot .src{{font:400 13.5px/1.4 {bf};color:#8E9091;max-width:600px}}
.foot .end{{display:flex;align-items:center;gap:20px;flex:none}}
.foot .url{{font:600 16px/1 'Golos Text',sans-serif;letter-spacing:.04em;color:#F2F0EA}}
.lw-sig{{--lw-sig-h:46px;--lw-ink:#F2F0EA;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#E9B44C;--lw-echo-op:.035;--lw-echo-size:560px}}
{MARK_CSS}
"""
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{d}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css"><style>{css}</style></head><body>
<div class="photo"><img src="{PHOTO}" alt=""></div>
<div class="echo-wrap">{echo('left' if rtl else 'right', '250px', '-230px')}</div>
<div class="page">
 <div class="mast"><span class="k">{t['kicker']}</span><span class="date">{t['date']}</span></div>
 <h1>{t['h']}</h1>
 <div class="deck">{t['deck']}</div>
 <div class="hero"><span class="n">{t['hero']}</span><span class="l">{t['herol']}</span></div>
 <div class="ruler"><div class="cap">{t['cap']}</div>
  <div class="bar"><div class="seg"></div></div>
  <div class="lab"><span class="a">{t['seg']}</span><span class="b">{t['rest']}</span></div></div>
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
