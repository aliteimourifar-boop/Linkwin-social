"""LinkWin daily carousel, 2 Dec 2026 — 30 years of yuan current-account convertibility.

CREATIVE BRIEF
Concept name: "Minted Thirty" — a dark forest-green banknote / intaglio plate,
  guilloché rosettes and an engraved '30', no photograph. Typographic currency
  engraving, not a docket, folio, rate board or route diagram.
Background tone: dark (note green), after mid-warm slag docket (1 Dec), mid-light
  ivory folio (30 Nov), light sea-fog analyst page (29 Nov) and midnight-indigo
  diagram (28 Nov).
Palette: plate #0B2C26, inset #0E332C, cream #F4EFE3, gold #D4B56A, mint #9EC9B6,
  hairline gold at ~40% opacity.
Type: DM Serif Display (headline + engraved 30) + Outfit (kicker, figures, body)
  for EN/RU; Vazirmatn 900/500 (FA); IBM Plex Sans Arabic 700/400 (AR).
Imagery: none (SVG guilloché). Avoid banknote photographs (reproduction risk).
Logo: "Seal signature + echo" — gold seal + cream wordmarks in the footer;
  6% cream echo cropped at the lower-start corner, sitting in the plate.
Carousel order (random first = AR, ≠ FA of 1 Dec): AR → EN → FA → RU.
PRC compliance: commercial payments / settlement anniversary from official
  Xinhua (1–2 Dec 2026). No US trade-war framing, no financial-crisis narrative,
  no leaders, no capital-account politics, no maps, no flags, no sanctions.
  Scope stated as IMF Article VIII: payments for goods, services and income.

FACTS (fetched 2 Dec 2026)
- Xinhua English, 2 Dec 2026 09:29 Beijing, "China stands by enduring pledge to
  keep yuan convertible for trade":
  https://english.news.cn/20261202/3cdfc57ee2a54119a2b4ac495df73e72/c.html
- Xinhua Chinese, 1 Dec 2026 16:05, same story:
  https://www.xinhuanet.com/fortune/20261201/8b50cd3620b5487b9e0d748c0b3c1e01/c.html
- 1 Dec 1996: China formally accepted IMF Article VIII obligations, removing
  remaining restrictions on payments and transfers for current international
  transactions (goods, services, investment income).
- 1 Dec 2026: 30th anniversary. China continues to uphold the commitment.
- Current-account transactions: from roughly US$300 billion to more than
  US$8 trillion over 30 years (both language versions).
- November 2026 example: TCL paid about US$40 million for a shipment of display
  panels; the overseas supplier received the funds around two hours after TCL
  submitted the payment online (automatic verification). In the 1990s a similar
  payment took TCL four to five working days with foreign-exchange authority
  checks and bank paperwork.
- Tip (practical advice from the bank-verification practice described, not a
  guaranteed SLA): have the contract, invoice and customs declaration ready.
- Solar Hijri: 1 Dec 1996 = 10 Azar 1375; 1 Dec 2026 = 10 Azar 1405;
  2 Dec 2026 = 11 Azar 1405; November 2026 spans 10 Aban–9 Azar 1405.
"""
import os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-12-02", "yuan-30"
ORDER = ["ar", "en", "fa", "ru"]

FONT_FACE = """
@font-face{font-family:'DM Serif Display';src:url('../fonts/dm-serif-display/DMSerifDisplay-Regular.ttf') format('truetype');font-weight:400;font-style:normal;font-display:block}
@font-face{font-family:'DM Serif Display';src:url('../fonts/dm-serif-display/DMSerifDisplay-Italic.ttf') format('truetype');font-weight:400;font-style:italic;font-display:block}
@font-face{font-family:'Outfit';src:url('../fonts/outfit/Outfit-VariableFont_wght.ttf') format('truetype');font-weight:100 900;font-style:normal;font-display:block}
"""

def rosette_svg():
    rings = []
    cx, cy = 540, 700
    for i, r in enumerate(range(40, 420, 14)):
        dash = "none" if i % 3 else f"{3 + (i % 5)} {5 + (i % 4)}"
        rings.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#D4B56A" '
            f'stroke-width="{0.6 if i % 2 else 0.9}" stroke-dasharray="{dash}" opacity="{0.22 if i % 2 else 0.16}"/>'
        )
    petals = []
    for n, rx, ry, op in ((18, 260, 90, 0.14), (24, 180, 50, 0.18), (12, 320, 70, 0.10)):
        for k in range(n):
            a = k * (360 / n)
            petals.append(
                f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#D4B56A" '
                f'stroke-width="0.8" opacity="{op}" transform="rotate({a} {cx} {cy})"/>'
            )
    corners = []
    for x, y in ((90, 90), (990, 90), (90, 1260), (990, 1260)):
        corners.append(
            f'<circle cx="{x}" cy="{y}" r="36" fill="none" stroke="#D4B56A" stroke-width="1.1" opacity=".35"/>'
            f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="#D4B56A" stroke-width="0.7" opacity=".28"/>'
        )
    return (
        '<svg class="guilloche" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        '<rect x="36" y="36" width="1008" height="1278" fill="none" stroke="#D4B56A" stroke-width="1.2" opacity=".45"/>'
        '<rect x="48" y="48" width="984" height="1254" fill="none" stroke="#D4B56A" stroke-width="0.6" opacity=".28"/>'
        + "".join(rings) + "".join(petals) + "".join(corners) +
        "</svg>"
    )

T = {
"en": dict(
    kicker="Payments · Xinhua",
    date="2 December 2026",
    h="Thirty years of<br>yuan for trade",
    mark="30",
    sub="1 December 1996 — IMF Article VIII: the yuan became convertible for payments on goods, services and investment income.",
    from_n="$300 bn",
    to_n="$8 tn+",
    flow="Current-account transactions, 30 years",
    old="4–5 days",
    new="~2 hours",
    time_l="TCL, November 2026, about $40 million",
    tip="Have the contract, invoice and customs declaration ready for your bank — trade payments can clear the same day once the transaction is verified.",
    src="Source: Xinhua, 1–2 December 2026.",
),
"fa": dict(
    kicker="پرداخت‌ها · شین‌هوا",
    date="۱۱ آذر ۱۴۰۵",
    h="سی سال یوان<br>برای تجارت",
    mark="۳۰",
    sub="۱۰ آذر ۱۳۷۵ — ماده ۸ موافقت‌نامه صندوق بین‌المللی پول: یوان برای پرداخت کالا، خدمات و درآمد سرمایه‌گذاری قابل تبدیل شد.",
    from_n="۳۰۰ میلیارد دلار",
    to_n="بیش از ۸ تریلیون",
    flow="معاملات حساب جاری، در سی سال",
    old="۴–۵ روز کاری",
    new="حدود ۲ ساعت",
    time_l="پرداخت تی‌سی‌ال، آبان–آذر ۱۴۰۵، حدود ۴۰ میلیون دلار",
    tip="قرارداد، فاکتور و اظهارنامه گمرکی را برای بانک آماده کنید — پس از تأیید معامله، پرداخت تجاری ممکن است همان روز تسویه شود.",
    src="منبع: شین‌هوا، ۱۰ و ۱۱ آذر ۱۴۰۵.",
),
"ru": dict(
    kicker="Платежи · Синьхуа",
    date="2 декабря 2026",
    h="30 лет юаня<br>для торговли",
    mark="30",
    sub="1 декабря 1996 года — статья VIII Статей соглашения МВФ: юань стал конвертируемым для платежей по товарам, услугам и инвестиционным доходам.",
    from_n="$300 млрд",
    to_n="более $8 трлн",
    flow="Операции по текущему счёту за 30 лет",
    old="4–5 дней",
    new="около 2 часов",
    time_l="Платёж TCL, ноябрь 2026, около $40 млн",
    tip="Держите договор, счёт-фактуру и таможенную декларацию готовыми для банка — после проверки сделки торговый платёж может пройти в тот же день.",
    src="Источник: Синьхуа, 1–2 декабря 2026 г.",
),
"ar": dict(
    kicker="المدفوعات · شينخوا",
    date="2 ديسمبر 2026",
    h="ثلاثون عاماً من<br>اليوان للتجارة",
    mark="30",
    sub="1 ديسمبر 1996 — المادة الثامنة من اتفاقية صندوق النقد الدولي: أصبح اليوان قابلاً للتحويل لمدفوعات السلع والخدمات ودخل الاستثمار.",
    from_n="300 مليار دولار",
    to_n="أكثر من 8 تريليونات",
    flow="معاملات الحساب الجاري خلال 30 عاماً",
    old="4–5 أيام عمل",
    new="نحو ساعتين",
    time_l="دفعة TCL، نوفمبر 2026، نحو 40 مليون دولار",
    tip="أبقوا العقد والفاتورة والبيان الجمركي جاهزين للمصرف — بعد التحقق من الصفقة قد تُسوّى المدفوعات التجارية في اليوم نفسه.",
    src="المصدر: شينخوا، 1 و 2 ديسمبر 2026.",
),
}

def bdi(s, lang):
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
    t = {k: (bdi(v, lang) if isinstance(v, str) else v) for k, v in T[lang].items()}
    rtl = lang in ("fa", "ar")
    dire = "rtl" if rtl else "ltr"
    if lang == "fa":
        hf = "'Vazirmatn','DM Serif Display',serif"
        bf = "'Vazirmatn','Outfit',sans-serif"
        hsize, hlh, marksize, subsize, tipsize = "58px", "1.18", "380px", "24px", "22px"
    elif lang == "ar":
        hf = "'IBM Plex Sans Arabic','DM Serif Display',serif"
        bf = "'IBM Plex Sans Arabic','Outfit',sans-serif"
        hsize, hlh, marksize, subsize, tipsize = "56px", "1.22", "380px", "24px", "22px"
    else:
        hf = "'DM Serif Display',serif"
        bf = "'Outfit',sans-serif"
        hsize, hlh, marksize, subsize, tipsize = "72px", "1.04", "400px", "25px", "22px"
    start, end = ("right", "left") if rtl else ("left", "right")
    arrow = "↓" if rtl else "→"
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{dire}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css">
<style>
{FONT_FACE}
html,body{{margin:0;padding:0;width:1080px;height:1350px;overflow:hidden;background:#0B2C26;color:#F4EFE3}}
body{{font-family:{bf};-webkit-font-smoothing:antialiased;position:relative}}
.guilloche{{position:absolute;inset:0;width:1080px;height:1350px;pointer-events:none;opacity:.95}}
.mark{{position:absolute;top:280px;{end}:48px;font:400 {marksize}/.8 {hf};color:#D4B56A;
  opacity:.13;letter-spacing:-0.04em;pointer-events:none;user-select:none;white-space:nowrap;max-width:520px;overflow:hidden}}
[dir=rtl] .mark{{letter-spacing:0}}
.frame{{position:absolute;inset:0;padding:78px 80px 56px;display:flex;flex-direction:column;z-index:1}}
.mast{{display:flex;justify-content:space-between;align-items:baseline;gap:24px;
  font:500 18px/1 {bf};letter-spacing:.12em;text-transform:uppercase;color:#D4B56A}}
[dir=rtl] .mast{{letter-spacing:0;text-transform:none;font-weight:600}}
.mast .date{{opacity:.9;letter-spacing:.08em}}
[dir=rtl] .mast .date{{letter-spacing:0}}
h1{{margin:36px 0 0;font:400 {hsize}/{hlh} {hf};letter-spacing:-0.02em;max-width:820px;color:#F4EFE3}}
[dir=rtl] h1{{letter-spacing:0;font-weight:800}}
.sub{{margin-top:22px;max-width:840px;font:400 {subsize}/1.4 {bf};color:#C9D9D3}}
.cells{{margin-top:44px;display:grid;grid-template-columns:1fr 1fr;gap:22px}}
.cell{{background:rgba(244,239,227,.04);border:1px solid rgba(212,181,106,.28);padding:28px 28px 24px;
  min-height:210px;display:flex;flex-direction:column}}
.pair{{display:flex;align-items:baseline;flex-wrap:wrap;gap:8px 12px}}
[dir=rtl] .pair{{flex-direction:column;align-items:flex-start;gap:6px;flex-wrap:nowrap}}
.n{{font:500 40px/1 {bf};color:#F4EFE3;letter-spacing:-0.02em;white-space:nowrap}}
[dir=rtl] .n{{letter-spacing:0;font-weight:700;white-space:normal;font-size:34px;line-height:1.15}}
.arrow{{font:400 28px/1 {hf};color:#D4B56A}}
[dir=rtl] .arrow{{line-height:1;padding:2px 0}}
.n.to{{color:#D4B56A}}
.lab{{margin-top:14px;font:500 18px/1.35 {bf};color:#9EC9B6}}
.tip{{margin-top:32px;padding-{start}:20px;border-{start}:3px solid #D4B56A;font:400 {tipsize}/1.45 {bf};color:#F4EFE3;max-width:860px}}
.foot{{margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:24px;padding-top:20px;
  border-top:1px solid rgba(212,181,106,.28)}}
.foot .src{{font:400 15px/1.45 {bf};color:#9EC9B6;max-width:560px}}
.foot .end{{display:flex;align-items:center;gap:18px;flex:none}}
.foot .url{{font:600 20px/1 'Outfit',sans-serif;letter-spacing:.04em;color:#F4EFE3}}
.lw-sig{{--lw-sig-h:52px;--lw-ink:#F4EFE3;--lw-seal:#D4B56A}}
.lw-echo{{--lw-echo:#F4EFE3;--lw-echo-op:.06;--lw-echo-size:420px}}
{MARK_CSS}
</style></head>
<body>
{rosette_svg()}
<div class="mark">{t['mark']}</div>
{echo("left" if rtl else "right", "70px", "-150px")}
<div class="frame">
  <div class="mast"><span class="k">{t['kicker']}</span><span class="date">{t['date']}</span></div>
  <h1>{t['h']}</h1>
  <div class="sub">{t['sub']}</div>
  <div class="cells">
    <div class="cell">
      <div class="pair"><span class="n">{t['from_n']}</span><span class="arrow">{arrow}</span><span class="n to">{t['to_n']}</span></div>
      <div class="lab">{t['flow']}</div>
    </div>
    <div class="cell">
      <div class="pair"><span class="n">{t['old']}</span><span class="arrow">{arrow}</span><span class="n to">{t['new']}</span></div>
      <div class="lab">{t['time_l']}</div>
    </div>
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
