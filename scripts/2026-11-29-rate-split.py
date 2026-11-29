"""LinkWin daily carousel, 29 Nov 2026 — Freight rates split: US lanes down, Europe/Med up.

CREATIVE BRIEF
Concept "Rate Split": light sea-fog analyst page (FT/terminal-report hybrid). Centre-axis diverging bar chart of four
  Shanghai spot lanes (bar length = weekly % change, falling bars steel blue to the left, rising bar vermilion to the
  right, flat = a dot on the axis), mono figures; an ink-navy "1 December" ticket strip with three surcharge/FAK tiles;
  SCFI one-liner; vermilion-ruled tip. No photo, no map, no flags.
Palette: fog #E8EDF1, card #F7F9FB, ink navy #0F1E33, steel blue #2F6FDB (down), vermilion #E4572E (up), grey #7A8796, rule #C9D3DC.
Type: Manrope 800 + IBM Plex Sans (EN/RU), IBM Plex Mono figures; Vazirmatn 800/500 (FA); IBM Plex Sans Arabic 600/400 (AR).
Logo: seal signature (seal red, navy wordmarks) in the footer + 5 % navy echo cropped by the chart card.
Order (random, first != AR of 28 Nov): RU, FA, EN, AR.
FACTS (fetched 29 Nov 2026)
- Drewry WCI 26 Nov 2026 (drewry.co.uk; Daily Cargo News 27 Nov 2026 thedcn.com.au/news/world-container-index-26-november-2026):
  composite -3% to $4,032/40ft, fifth consecutive weekly fall; Shanghai-New York -7% to $7,615; Shanghai-Los Angeles -8%
  to $6,437; Transpacific down 8th straight week; Shanghai-Genoa +8% to $4,802; Shanghai-Rotterdam unchanged (2nd week)
  at $3,485; carriers announced Asia-Europe PSS $1,000-1,500/40ft and FAK $4,500-4,600 Asia-N. Europe, $6,400-6,800
  Asia-Med effective 1 Dec; Drewry expects Transpacific to fall further next week, Asia-Europe to rise in coming weeks.
- Shanghai Shipping Exchange SCFI 27 Nov 2026 (sse.sh.cn; Xinhua Finance cnfin.com/kx/detail/20261127/4501188_1.html):
  composite 3,569.54, +65.76 vs 3,503.78 on 20 Nov.
"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
from linkwin_mark import MARK_CSS, signature, echo
DATE, SLUG = "2026-11-29", "rate-split"
ORDER = ["ru", "fa", "en", "ar"]
PCT = [-8, -7, 0, 8]
T = {
"en": dict(k="Container freight · Drewry WCI", d="29 Nov 2026",
 h="Freight rates split: US down, Europe up",
 sub="Drewry’s World Container Index fell 3% to $4,032 per 40ft on 26 Nov, a fifth weekly drop. Not every lane is falling.",
 ct="Spot rate from Shanghai · US$ per 40ft · week to 26 Nov", down="Lower", up="Higher",
 rows=[("Los Angeles","$6,437","−8%"),("New York","$7,615","−7%"),("Rotterdam","$3,485","0%"),("Genoa","$4,802","+8%")],
 bt="Announced from 1 December",
 tiles=[("PSS","$1,000–1,500","peak season surcharge, Asia–Europe"),("FAK","$4,500–4,600","Asia–North Europe"),("FAK","$6,400–6,800","Asia–Mediterranean")],
 scfi="Shanghai Shipping Exchange SCFI, 27 Nov: 3,569.54 points, up 65.76 on the week.",
 tip="Shipping to Europe in December? Ask whether your quote includes the 1 Dec surcharge, and how long it is valid.",
 src="Sources: Drewry World Container Index, 26 Nov 2026 (via Daily Cargo News, 27 Nov); Shanghai Shipping Exchange SCFI, 27 Nov 2026 (Xinhua Finance)."),
"ru": dict(k="Контейнерные ставки · Drewry WCI", d="29.11.2026",
 h="Ставки разошлись: США вниз, Европа вверх",
 sub="Индекс Drewry WCI 26.11 снизился на 3 % — до $4032 за 40‑футовый контейнер, пятую неделю подряд. Но дешевеют не все направления.",
 ct="Спот из Шанхая · $ за 40 футов · неделя до 26.11", down="Ниже", up="Выше",
 rows=[("Лос‑Анджелес","$6437","−8 %"),("Нью‑Йорк","$7615","−7 %"),("Роттердам","$3485","0 %"),("Генуя","$4802","+8 %")],
 bt="Объявлено с 1 декабря",
 tiles=[("PSS","$1000–1500","надбавка пикового сезона, Азия — Европа"),("FAK","$4500–4600","Азия — Северная Европа"),("FAK","$6400–6800","Азия — Средиземноморье")],
 scfi="Индекс SCFI Шанхайской биржи судоходства, 27.11: 3569,54 пункта, +65,76 за неделю.",
 tip="Везёте груз в Европу в декабре? Уточните, входит ли в ставку надбавка с 1 декабря и до какой даты действует предложение.",
 src="Источники: Drewry World Container Index, 26.11.2026 (Daily Cargo News, 27.11); Шанхайская биржа судоходства, SCFI, 27.11.2026 (Синьхуа Финанс)."),
"fa": dict(k="کرایه حمل کانتینر · شاخص دروری", d="۸ آذر ۱۴۰۵ · ۲۹ نوامبر ۲۰۲۶",
 h="کرایه‌ها دوشاخه شد: آمریکا پایین، اروپا بالا",
 sub="شاخص جهانی کانتینر دروری در ۲۶ نوامبر با ۳٪ کاهش به ۴٬۰۳۲ دلار برای هر کانتینر ۴۰ فوتی رسید؛ پنجمین هفته پیاپی افت. اما همه مسیرها ارزان نشده‌اند.",
 ct="نرخ اسپات از شانگهای · دلار برای هر ۴۰ فوت · هفته منتهی به ۲۶ نوامبر", down="کاهش", up="افزایش",
 rows=[("لس‌آنجلس","۶٬۴۳۷ دلار","−۸٪"),("نیویورک","۷٬۶۱۵ دلار","−۷٪"),("روتردام","۳٬۴۸۵ دلار","۰٪"),("جنوا","۴٬۸۰۲ دلار","+۸٪")],
 bt="اعلام‌شده از ۱ دسامبر",
 tiles=[("PSS","۱٬۰۰۰ تا ۱٬۵۰۰ دلار","اضافه‌بهای فصل اوج، آسیا–اروپا"),("FAK","۴٬۵۰۰ تا ۴٬۶۰۰ دلار","آسیا–شمال اروپا"),("FAK","۶٬۴۰۰ تا ۶٬۸۰۰ دلار","آسیا–مدیترانه")],
 scfi="شاخص SCFI بورس کشتیرانی شانگهای، ۲۷ نوامبر: ۳٬۵۶۹٫۵۴ واحد، ۶۵٫۷۶ واحد بیشتر از هفته قبل.",
 tip="برای ارسال به اروپا در دسامبر بپرسید آیا اضافه‌بهای ۱ دسامبر در قیمت شما لحاظ شده و اعتبار قیمت تا چه تاریخی است.",
 src="منابع: شاخص جهانی کانتینر دروری، ۲۶ نوامبر ۲۰۲۶ (به نقل از Daily Cargo News، ۲۷ نوامبر)؛ بورس کشتیرانی شانگهای، SCFI، ۲۷ نوامبر ۲۰۲۶ (شین‌هوا فایننس)."),
"ar": dict(k="شحن الحاويات · مؤشر درويري", d="29 نوفمبر 2026",
 h="أسعار الشحن تفترق:<br>أمريكا تنخفض وأوروبا ترتفع",
 sub="تراجع مؤشر درويري العالمي للحاويات 3% إلى 4,032 دولارًا لكل حاوية 40 قدمًا في 26 نوفمبر، للأسبوع الخامس على التوالي. لكن ليست كل الخطوط في هبوط.",
 ct="السعر الفوري من شنغهاي · دولار لكل 40 قدمًا · أسبوع حتى 26 نوفمبر", down="انخفاض", up="ارتفاع",
 rows=[("لوس أنجلوس","$6,437","−8%"),("نيويورك","$7,615","−7%"),("روتردام","$3,485","0%"),("جنوة","$4,802","+8%")],
 bt="أُعلن اعتبارًا من 1 ديسمبر",
 tiles=[("PSS","$1,000–1,500","رسم موسم الذروة، آسيا–أوروبا"),("FAK","$4,500–4,600","آسيا–شمال أوروبا"),("FAK","$6,400–6,800","آسيا–البحر المتوسط")],
 scfi="مؤشر SCFI لبورصة شنغهاي للشحن، 27 نوفمبر: 3,569.54 نقطة، بزيادة 65.76 نقطة خلال أسبوع.",
 tip="تشحن إلى أوروبا في ديسمبر؟ اسأل هل يشمل عرض السعر رسم 1 ديسمبر، وحتى متى يبقى ساريًا.",
 src="المصادر: مؤشر درويري العالمي للحاويات، 26 نوفمبر 2026 (عبر Daily Cargo News، 27 نوفمبر)؛ بورصة شنغهاي للشحن SCFI، 27 نوفمبر 2026 (شينخوا للمعلومات المالية)."),
}
def html(lang):
    t = T[lang]; rtl = lang in ("fa", "ar")
    if lang == "fa": hf, bf, hw, hs, lh = "'Vazirmatn'", "'Vazirmatn'", 800, 72, 1.32
    elif lang == "ar": hf, bf, hw, hs, lh = "'IBM Plex Sans Arabic','IBM Plex Sans'", "'IBM Plex Sans Arabic','IBM Plex Sans'", 600, 66, 1.38
    else: hf, bf, hw, hs, lh = "'Manrope'", "'IBM Plex Sans'", 800, 66 if lang == "en" else 58, 1.08
    bl = 1.6 if rtl else 1.38
    mono = "'IBM Plex Mono','IBM Plex Sans'," + bf
    up = "" if rtl else "text-transform:uppercase;letter-spacing:.14em;"
    rows = ""
    for (name, val, pct), p in zip(t["rows"], PCT):
        w = abs(p) / 8 * 100
        cls = "dn" if p < 0 else "up" if p > 0 else "fl"
        bar = f'<i class="bar {cls}" style="width:{w/2:.1f}%"></i>' if p else '<i class="dot"></i>'
        rows += f'<div class="row"><div class="nm">{name}</div><div class="trk">{bar}</div><div class="pc {cls}"><bdi dir="ltr">{pct}</bdi></div><div class="vl"><bdi>{val}</bdi></div></div>'
    tiles = "".join(f'<div class="tile"><span class="tg">{a}</span><b><bdi>{b}</bdi></b><small>{c}</small></div>' for a, b, c in t["tiles"])
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css"><style>
:root{{--bg:#E8EDF1;--cd:#F7F9FB;--ink:#0F1E33;--dn:#2F6FDB;--up:#E4572E;--gr:#7A8796;--ru:#C9D3DC}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:var(--bg);color:var(--ink);font-family:{bf},sans-serif;position:relative}}
body:before{{content:"";position:absolute;inset:0;background-image:linear-gradient(var(--ru) 1px,transparent 1px);background-size:100% 54px;opacity:.28}}
.main{{position:absolute;left:70px;right:70px;top:58px;bottom:54px;display:flex;flex-direction:column}}
.mast{{display:flex;justify-content:space-between;align-items:center;font:600 {'19px' if rtl else '15px'}/1.3 {bf};{up}padding-bottom:14px;border-bottom:2px solid var(--ink)}}
.mast span:first-child:before{{content:"";display:inline-block;width:10px;height:10px;background:var(--up);margin-inline-end:12px;vertical-align:middle}}
.mast span:last-child{{color:var(--gr)}}
h1{{margin-top:30px;font:{hw} {hs}px/{lh} {hf},sans-serif;letter-spacing:{'0' if rtl else '-.025em'};text-wrap:balance}}
.sub{{margin-top:18px;font:400 {'24px' if rtl else '23px'}/{bl} {bf};color:#33445A;max-width:900px}}
.card{{margin-top:34px;position:relative;overflow:hidden;background:var(--cd);border:1px solid var(--ru);border-radius:6px;padding:26px 30px 22px}}
.ct{{position:relative;z-index:1;display:flex;justify-content:space-between;font:500 {'17px' if rtl else '15px'}/1.4 {bf};color:var(--gr);margin-bottom:8px}}
.lg{{display:flex;gap:18px}} .lg i{{display:inline-block;width:12px;height:12px;border-radius:2px;margin-inline-end:6px;vertical-align:-1px}}
.row{{position:relative;z-index:1;display:grid;grid-template-columns:{'190px' if rtl else '180px'} 1fr 92px 120px;align-items:center;gap:0 16px;height:88px;border-top:1px solid #E1E7EC}}
.row:first-of-type{{border-top:0}}
.nm{{font:600 {'24px' if rtl else '22px'}/1.2 {bf}}}
.trk{{direction:ltr;position:relative;height:30px}}
.trk:before{{content:"";position:absolute;left:50%;top:-22px;bottom:-22px;width:2px;background:var(--ink);opacity:.8}}
.bar{{position:absolute;top:0;height:30px;border-radius:2px}}
.bar.dn{{right:50%;background:var(--dn)}} .bar.up{{left:50%;background:var(--up)}}
.dot{{position:absolute;left:50%;top:50%;width:16px;height:16px;margin:-8px 0 0 -7px;border-radius:50%;background:var(--cd);border:3px solid var(--gr)}}
.pc{{font:600 24px/1 {bf if lang in ('ru','fa') else mono};text-align:end}} .pc.dn{{color:var(--dn)}} .pc.up{{color:var(--up)}} .pc.fl{{color:var(--gr)}}
.vl{{font:500 {'21px' if lang=='fa' else '22px'}/1 {mono if lang!='fa' else bf};text-align:end;color:#33445A}}
.tix{{margin-top:30px;background:var(--ink);color:#F2F5F8;border-radius:6px;padding:24px 26px 26px;position:relative;overflow:hidden}}
.tix h3,.tiles{{position:relative;z-index:1}}
.tix h3{{font:600 {'20px' if rtl else '15px'}/1.3 {bf};{up}color:#FFB59E;margin-bottom:16px}}
.tiles{{display:grid;grid-template-columns:repeat(3,1fr);gap:0}}
.tile{{padding:0 20px;border-inline-start:1px solid rgba(255,255,255,.18);display:flex;flex-direction:column;gap:6px}}
.tile:first-child{{border-inline-start:0;padding-inline-start:0}}
.tg{{font:600 14px/1 'IBM Plex Mono',monospace;letter-spacing:.12em;color:#9FB3CC}}
.tile b{{font:700 {'25px' if lang=='fa' else '27px'}/1.25 {mono if lang!='fa' else bf};white-space:nowrap}}
.tile small{{font:400 {'17px' if rtl else '16px'}/1.4 {bf};color:#C3CFDC}}
.scfi{{margin-top:26px;font:500 {'20px' if rtl else '19px'}/{bl} {bf};color:#33445A}}
.scfi:before{{content:"SCFI";font:600 13px/1 'IBM Plex Mono',monospace;letter-spacing:.1em;background:var(--ink);color:#fff;padding:5px 8px;border-radius:3px;margin-inline-end:12px;vertical-align:3px}}
.tip{{margin-top:24px;padding-inline-start:18px;border-inline-start:5px solid var(--up);font:600 {'22px' if rtl else '21px'}/{bl} {bf}}}
.foot{{margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:26px;padding-top:14px;border-top:1px solid var(--ru)}}
.foot .src{{font:400 {'14px' if rtl else '13.5px'}/{1.6 if rtl else 1.45} {bf};color:var(--gr);max-width:560px}}
.foot .end{{display:flex;align-items:center;gap:22px}} .foot .url{{font:800 20px/1 'Manrope',sans-serif;letter-spacing:.01em}}
.lw-sig{{--lw-sig-h:52px;--lw-ink:#0F1E33;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#FFFFFF;--lw-echo-op:.06;--lw-echo-size:360px}}
__MARKCSS__
</style></head><body><div class="main">
 <div class="mast"><span>{t['k']}</span><span>{t['d']}</span></div>
 <h1>{t['h']}</h1><div class="sub">{t['sub']}</div>
 <div class="card">
  <div class="ct"><span>{t['ct']}</span><span class="lg"><span><i style="background:var(--dn)"></i>{t['down']}</span><span><i style="background:var(--up)"></i>{t['up']}</span></span></div>
  {rows}</div>
 <div class="tix">{echo('left' if rtl else 'right','-200px','-90px')}<h3>{t['bt']}</h3><div class="tiles">{tiles}</div></div>
 <div class="scfi">{t['scfi']}</div>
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
