"""LinkWin daily carousel, 12 Dec 2026 — China's chrome ore port stocks fall 187,000 t in a week (Mysteel, 11 Dec).

CREATIVE BRIEF
Concept "Reclaimer Strata": warm stone page; oversized Syne hero figure; a full-width 100% "strata" bar splitting port
  stocks by port (Tianjin / Qinzhou-Fangchenggang / other) in chrome-oxide greens; three chips with short green
  top-ticks; tip with a chrome-oxide rule; the bottom third is a full-bleed photo of a green ore reclaimer on a stockyard
  that rises out of the page, footer signature set on the photo. Photo at the BOTTOM (recent days used top bands).
Palette: stone #E9E6DE, ink #151916, chrome-oxide green #3E5E39, sage #8FA27E, pale sage #C9D1BC, slate #66695F,
  seal red #AC3E33 on the seal only.
Type: Syne 800 hero figures + Syne 700 EN headline; Golos Text 700 RU headline; Inter body (EN/RU); Inter Tight labels;
  Vazirmatn (FA); Noto Naskh Arabic 700 + IBM Plex Sans Arabic (AR). No letter-spacing on Arabic script.
Imagery: photos/fos-sur-mer-ore-reclaimer-2016.jpg (Borvan53, CC BY-SA 4.0; illustrative ore yard, not a Chinese port).
PRC compliance: Mysteel market survey data only; commercial, neutral; no politics, maps, flags, sanctions or tariffs.

FACTS (Mysteel, published 11 Dec 2026 17:13/17:15, pages fetched 12 Dec 2026, saved in posts/2026-12-12/sources/)
- National chrome ore port stocks 523.5万t (5.235 Mt) as of 11 Dec, -18.7万t (-187 kt) w/w.
- Tianjin 485.3万t (-20.3万t); 4 Dec Tianjin 505.6万t; Tianjin inflow this week 17.1万t (prior week 63.3万t).
- Qinzhou/Fangchenggang 23.4万t (+3.6). Other = 523.5-485.3-23.4 = 14.8万t (derived). Tianjin share 485.3/523.5 = 92.7 % (derived).
- South African ore 439.6万t = 84 % of total, unchanged w/w.
- Solar Hijri: 11 Dec 2026 = 20 Azar 1405; 4 Dec 2026 = 13 Azar 1405.
"""
import os, subprocess, sys, random
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-12-12", "chrome-ore-ports"
random.seed(20261212)
_first = random.choice(["fa", "ru", "ar"])        # yesterday's first = EN
_others = ["en", "fa", "ru", "ar"]; _others.remove(_first); random.shuffle(_others)
ORDER = [_first] + _others
PHOTO = "../photos/fos-sur-mer-ore-reclaimer-2016.jpg"
TJ, QZ, OT = 485.3, 23.4, 14.8

T = {
"en": dict(kicker="Chrome ore · Mysteel port survey", date="11 December 2026",
    h="China’s chrome ore port stocks fall 187,000 t in a week",
    hero="5.235", unit="million t", herol="Chrome ore at Chinese ports, 11 Dec<br>down 187,000 t on the week",
    s1="Tianjin 4.853 Mt · 92.7%", s2="Qinzhou / Fangchenggang 0.234", s3="Other 0.148",
    c1="Tianjin −203 kt", c1l="4.853 Mt left, from 5.056 Mt on 4 Dec",
    c2="Inflow 171 kt", c2l="Tianjin arrivals this week, vs 633 kt the week before",
    c3="84% South African", c3l="4.396 Mt of port stocks, flat on the week",
    tip="Buying from port stock? Fix the Cr<sub>2</sub>O<sub>3</sub> basis, moisture and the releasing warehouse in the contract.",
    src="Source: Mysteel chrome ore port stock survey, 11 Dec 2026. Shares and “other” derived from Mysteel figures. Photo: Borvan53, CC BY-SA 4.0 (illustrative ore yard)."),
"ru": dict(kicker="Хромовая руда · обзор Mysteel", date="11 декабря 2026",
    h="Запасы хромовой руды в портах Китая за неделю сократились на 187 тыс. т",
    hero="5,235", unit="млн т", herol="Хромовая руда в портах Китая, 11.12.2026<br>минус 187 тыс. т за неделю",
    s1="Тяньцзинь 4,853 млн т · 92,7 %", s2="Циньчжоу / Фанчэнган 0,234", s3="Прочие 0,148",
    c1="Тяньцзинь −203 тыс. т", c1l="Осталось 4,853 млн т против 5,056 млн т на 04.12",
    c2="Приход 171 тыс. т", c2l="Поступления в Тяньцзинь за неделю; неделей ранее 633 тыс. т",
    c3="84 % — из ЮАР", c3l="4,396 млн т портовых запасов, без изменений",
    tip="Покупаете со склада в порту? Зафиксируйте в контракте базис по Cr<sub>2</sub>O<sub>3</sub>, влажность и склад, который отгружает груз.",
    src="Источник: Mysteel, обзор портовых запасов хромовой руды, 11.12.2026. Доли и «прочие» рассчитаны по данным Mysteel. Фото: Borvan53, CC BY-SA 4.0 (иллюстрация)."),
"fa": dict(kicker="سنگ کروم · آمار انبار بنادر Mysteel", date="۲۰ آذر ۱۴۰۵ (۱۱ دسامبر ۲۰۲۶)",
    h="موجودی سنگ کروم در بنادر چین در یک هفته ۱۸۷ هزار تن کم شد",
    hero="۵٫۲۳۵", unit="میلیون تن", herol="سنگ کروم در بنادر چین، ۲۰ آذر<br>۱۸۷ هزار تن کمتر از هفتهٔ پیش",
    s1="تیانجین ۴٫۸۵۳ میلیون تن · ۹۲٫۷٪", s2="چین‌جو / فانگ‌چنگ‌گانگ ۰٫۲۳۴", s3="سایر ۰٫۱۴۸",
    c1="تیانجین: ۲۰۳ هزار تن کمتر", c1l="۴٫۸۵۳ میلیون تن، در برابر ۵٫۰۵۶ میلیون تن در ۱۳ آذر",
    c2="ورودی: ۱۷۱ هزار تن", c2l="ورود به تیانجین در این هفته؛ هفتهٔ قبل ۶۳۳ هزار تن",
    c3="۸۴٪ از آفریقای جنوبی", c3l="۴٫۳۹۶ میلیون تن از موجودی بنادر، بدون تغییر",
    tip="از انبار بندر می‌خرید؟ مبنای عیار <bdi dir='ltr'>Cr<sub>2</sub>O<sub>3</sub></bdi>، رطوبت و انبار تحویل‌دهنده را در قرارداد مشخص کنید.",
    src="منبع: Mysteel، آمار انبار سنگ کروم بنادر، ۲۰ آذر ۱۴۰۵. سهم‌ها و «سایر» از ارقام Mysteel محاسبه شده‌اند. عکس: Borvan53، CC BY-SA 4.0 (تصویر نمادین)."),
"ar": dict(kicker="خام الكروم · مسح Mysteel للموانئ", date="11 ديسمبر 2026",
    h="مخزونات خام الكروم في موانئ الصين تتراجع <bdi>187</bdi> ألف طن في أسبوع",
    hero="<bdi dir='ltr'>5.235</bdi>", unit="مليون طن", herol="خام الكروم في الموانئ الصينية، 11 ديسمبر<br>بانخفاض 187 ألف طن عن الأسبوع الماضي",
    s1="تيانجين 4.853 مليون طن · <bdi dir='ltr'>92.7%</bdi>", s2="تشينتشو / فانغتشنغقانغ 0.234", s3="أخرى 0.148",
    c1="تيانجين: أقل بـ203 ألف طن", c1l="4.853 مليون طن مقابل 5.056 مليون طن في 4 ديسمبر",
    c2="الوارد: 171 ألف طن", c2l="وصولات تيانجين هذا الأسبوع مقابل 633 ألف طن في الأسبوع السابق",
    c3="<bdi dir='ltr'>84%</bdi> من جنوب أفريقيا", c3l="4.396 مليون طن من مخزون الموانئ، دون تغيير",
    tip="تشتري من مخزون الميناء؟ حدّد في العقد أساس نسبة <bdi dir='ltr'>Cr<sub>2</sub>O<sub>3</sub></bdi> والرطوبة والمستودع المسؤول عن التسليم.",
    src="المصدر: Mysteel، مسح مخزون خام الكروم في الموانئ، 11 ديسمبر 2026. الحصص و«أخرى» محسوبة من أرقام Mysteel. الصورة: Borvan53، CC BY-SA 4.0 (توضيحية)."),
}

def html(lang):
    t = T[lang]; rtl = lang in ("fa", "ar"); d = "rtl" if rtl else "ltr"
    if lang == "fa":
        hf = bf = lf = "'Vazirmatn',sans-serif"; hw = 900; hs = "52px/1.42"; nf = "'Vazirmatn',sans-serif"
    elif lang == "ar":
        hf = "'Noto Naskh Arabic',serif"; bf = lf = "'IBM Plex Sans Arabic','Inter',sans-serif"; hw = 700; hs = "54px/1.5"; nf = "'Inter Tight','IBM Plex Sans Arabic',sans-serif"
    elif lang == "ru":
        hf = "'Golos Text',sans-serif"; bf = "'Inter',sans-serif"; lf = "'Inter',sans-serif"; hw = 700; hs = "50px/1.13"; nf = "'Inter Tight','Inter',sans-serif"
    else:
        hf = "'Syne',sans-serif"; bf = "'Inter',sans-serif"; lf = "'Inter Tight','Inter',sans-serif"; hw = 700; hs = "58px/1.06"; nf = "'Inter Tight','Inter',sans-serif"
    ls = "letter-spacing:.14em;text-transform:uppercase;" if not rtl else ""
    side = "right" if rtl else "left"
    tot = TJ + QZ + OT
    css = f"""
html,body{{margin:0;width:1080px;height:1350px;overflow:hidden;background:#E9E6DE}}
body{{position:relative;font-family:{bf};color:#151916}}
.photo{{position:absolute;left:0;right:0;bottom:0;height:450px;overflow:hidden}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:50% 40%;filter:saturate(.9) contrast(1.04) brightness(.9)}}
.photo:before{{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,#E9E6DE 0%,rgba(233,230,222,0) 34%,rgba(16,20,17,0) 58%,rgba(16,20,17,.78) 100%)}}
{"" if not rtl else ".photo img{transform:scaleX(-1)}"}
.echo-wrap{{position:absolute;left:0;right:0;top:0;height:950px;overflow:hidden;z-index:1}}
.page{{position:absolute;left:64px;right:64px;top:0;height:1000px;z-index:2}}
.mast{{position:absolute;top:54px;left:0;right:0;display:flex;justify-content:space-between;padding-bottom:16px;border-bottom:1.5px solid #151916;font:600 16px/1 {lf};{ls}color:#151916}}
.mast .k{{color:#3E5E39}}
h1{{position:absolute;left:0;right:0;top:112px;margin:0;font:{hw} {hs} {hf};color:#151916;{'' if rtl else 'letter-spacing:-.02em;'}}}
.hero{{position:absolute;left:0;right:0;top:{'322px' if lang=='ar' else '296px'};display:flex;align-items:flex-end;gap:22px}}
.hero .n{{font:800 {'150px' if lang!='fa' else '128px'}/0.9 {nf};color:#3E5E39;white-space:nowrap;{'' if rtl else 'letter-spacing:-.04em;'}}}
.hero .u{{font:700 {'34px' if not rtl else '32px'}/1 {hf if rtl else nf};color:#3E5E39;padding-bottom:14px;white-space:nowrap}}
.hero .l{{font:500 19px/1.45 {bf};color:#66695F;padding-bottom:10px;max-width:330px}}
.strata{{position:absolute;left:0;right:0;top:{'512px' if lang=='ar' else '486px'}}}
.strata .bar{{display:flex;height:58px;border-radius:2px;overflow:hidden}}
.strata .bar span{{display:block;height:100%}}
.strata .lab{{display:flex;justify-content:space-between;margin-top:14px;font:600 {'18px' if not rtl else '19px'}/1.3 {lf};color:#151916}}
.strata .lab .m{{color:#66695F;font-weight:500}}
.chips{{position:absolute;left:0;right:0;top:{'646px' if lang=='ar' else '620px'};display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px}}
.chip{{position:relative;padding-top:18px}}
.chip:before{{content:"";position:absolute;top:0;{side}:0;width:46px;height:4px;background:#3E5E39}}
.chip .n{{font:700 {'25px' if not rtl else '24px'}/1.2 {"'Inter Tight','Inter',sans-serif" if lang=='en' else (hf if lang!='ar' else bf)};color:#151916}}
.chip .l{{font:400 17px/1.45 {bf};color:#66695F;margin-top:8px}}
.tip{{position:absolute;left:0;right:0;top:{'812px' if lang=='ar' else '790px'};padding-{side}:22px;border-{side}:5px solid #3E5E39;font:600 {'20px/1.5' if not rtl else '20px/1.8'} {bf};color:#151916}}
.tip sub{{font-size:.68em;line-height:0}}
.foot{{position:absolute;left:64px;right:64px;bottom:40px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px;z-index:3}}
.foot .src{{font:400 13px/1.45 {bf};color:rgba(240,238,232,.86);max-width:610px}}
.foot .end{{display:flex;align-items:center;gap:20px;flex:none}}
.foot .url{{font:700 16px/1 'Inter',sans-serif;letter-spacing:.04em;color:#F0EEE8}}
.lw-sig{{--lw-sig-h:46px;--lw-ink:#F0EEE8;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#3E5E39;--lw-echo-op:.04;--lw-echo-size:560px}}
{MARK_CSS}
"""
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{d}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css"><style>{css}</style></head><body>
<div class="photo"><img src="{PHOTO}" alt=""></div>
<div class="echo-wrap">{echo('left' if rtl else 'right', '330px', '-250px')}</div>
<div class="page">
 <div class="mast"><span class="k">{t['kicker']}</span><span>{t['date']}</span></div>
 <h1>{t['h']}</h1>
 <div class="hero"><span class="n">{t['hero']}</span><span class="u">{t['unit']}</span><span class="l">{t['herol']}</span></div>
 <div class="strata">
  <div class="bar"><span style="width:{TJ/tot*100:.2f}%;background:#3E5E39"></span><span style="width:{QZ/tot*100:.2f}%;background:#8FA27E"></span><span style="width:{OT/tot*100:.2f}%;background:#C9D1BC"></span></div>
  <div class="lab"><span>{t['s1']}</span><span class="m">{t['s2']} &nbsp;·&nbsp; {t['s3']}</span></div>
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
