#!/usr/bin/env python3
"""2027-01-02 — Pre-Shipment Quality Inspection & AQL 2.5.
Art direction: QC Studio Dark-Room & Inspection Pass.
"""
import os, sys, json
from pathlib import Path
from urllib.parse import quote
from playwright.sync_api import sync_playwright

ROOT = "/workspace/Linkwin-social"
BASE = os.path.join(ROOT, "posts/2027-01-02")
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")

def uri(p):
    return Path(p).as_uri()

PCB = uri(BASE + "/assets/inspection-motherboard-101085.jpg")
SEW = uri(BASE + "/assets/manufacturing-sewing-51013.jpg")
BOX = uri(BASE + "/assets/carton-packing-42131.jpg")
SHOP = uri(BASE + "/assets/inspection-workshop-29995.jpg")

FONT_CSS = ""
for wt, name in [(400,"Regular"),(500,"Medium"),(600,"SemiBold"),(700,"Bold"),(800,"ExtraBold"),(900,"Black")]:
    FONT_CSS += f"@font-face{{font-family:'Vazirmatn';src:url('{uri('/home/box/.local/share/fonts/vazirmatn/Vazirmatn-'+name+'.ttf')}');font-weight:{wt};}}"
for fam, p in [
    ("Space Grotesk","/usr/share/fonts/truetype/sand-box/google/Space Grotesk/SpaceGrotesk-VariableFont_wght.ttf"),
    ("Plus Jakarta Sans","/usr/share/fonts/truetype/sand-box/google/Plus Jakarta Sans/PlusJakartaSans-VariableFont_wght.ttf"),
    ("JetBrains Mono","/usr/share/fonts/truetype/sand-box/google/JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf")]:
    FONT_CSS += f"@font-face{{font-family:'{fam}';src:url('{uri(p)}');font-weight:100 900;}}"
FONT_CSS += MARK_CSS

DIG = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
def num(v, lang):
    s = str(v)
    if lang == "fa":
        s = s.translate(DIG).replace(",", "٬").replace(".", "٫")
    return f'<bdi class="num" dir="ltr">{s}</bdi>'

def rng(a, b, lang):
    s = f"{a}–{b}"
    if lang == "fa":
        s = f"{a.translate(DIG).replace(',', '٬')} تا {b.translate(DIG).replace(',', '٬')}"
        return f'<span class="num">{s}</span>'
    return f'<bdi class="num" dir="ltr">{s}</bdi>'

ROWS = [
 ("151","280","G",32,2,3),
 ("281","500","H",50,3,5),
 ("501","1,200","J",80,5,7),
 ("1,201","3,200","K",125,7,10),
 ("3,201","10,000","L",200,10,14),
 ("10,001","35,000","M",315,14,21),
]

def T(lang, en, fa):
    return fa if lang == "fa" else en

CSS = """
:root{--d:#11191E;--d2:#18232A;--w:#F8F9FA;--white:#fff;--a:#E5A00D;--m:#1F9D68;--line:#D5DDE0;}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:var(--cw);height:var(--ch);overflow:hidden;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision}
body{font-family:'Plus Jakarta Sans',sans-serif;background:var(--d);color:var(--d)}
.canvas{position:relative;width:var(--cw);height:var(--ch);overflow:hidden;display:flex;flex-direction:column;padding:44px 52px 36px;background:var(--d);color:var(--w)}
.canvas.light{background:var(--w);color:var(--d)}
h1,h2,h3,.display{font-family:'Space Grotesk',sans-serif;font-weight:700;letter-spacing:-.035em}
.mono,.num{font-family:'JetBrains Mono',monospace;font-variant-numeric:tabular-nums}
[dir=rtl],[dir=rtl] *{font-family:'Vazirmatn',sans-serif!important;letter-spacing:0!important}
[dir=rtl] .lw-sig,[dir=rtl] .lw-sig *{font-family:inherit}
h1{line-height:1.02} h2{font-size:66px;line-height:1.04}
[dir=rtl] h1,[dir=rtl] h2,[dir=rtl] h3{font-weight:800;line-height:1.4}
p{line-height:1.4} [dir=rtl] p{line-height:1.7}
.top{display:flex;justify-content:space-between;align-items:center;gap:16px;padding-bottom:20px;border-bottom:1px solid rgba(255,255,255,.22);font-size:19px;font-weight:700;flex:none;position:relative;z-index:2}
.light .top{border-color:#CCD5D8}
.top .label{display:flex;align-items:center;gap:12px}
.top .label:before{content:"";width:13px;height:13px;background:var(--a);display:inline-block}
.idx{font-size:19px;font-weight:600}
.footer{margin-top:auto;padding-top:19px;border-top:1px solid rgba(255,255,255,.22);display:flex;align-items:center;justify-content:space-between;gap:20px;flex:none;position:relative;z-index:3}
.light .footer{border-color:#CCD5D8}
.footer .note{font-size:18px;font-weight:600;text-align:end;line-height:1.35}
.mark{display:flex;align-items:center;--lw-sig-h:46px;--lw-seal:#E5A00D;--lw-ink:rgba(248,249,250,.92)}
.light .mark,.mark.darkink{--lw-seal:#11191E;--lw-ink:#11191E}
.url{direction:ltr;unicode-bidi:isolate;white-space:nowrap}
.content{flex:1;min-height:0;display:flex;flex-direction:column;position:relative;z-index:2}
.kicker{font-family:'JetBrains Mono',monospace;font-size:19px;font-weight:600;letter-spacing:.04em;text-transform:uppercase}
.amber{color:var(--a)}
.badge{display:inline-flex;align-items:center;gap:8px;background:var(--m);color:#091A13;font-size:18px;font-weight:800;padding:8px 13px;line-height:1.2}
img.photo{display:block;width:100%;height:100%;object-fit:cover}
.photowrap{position:relative;overflow:hidden;background:var(--d2)}

/* SLIDE 1 */
.s1 h1{font-size:112px;margin:36px 0 22px;line-height:.94}
.s1 h1 .amber{display:block}
[dir=rtl] .s1 h1{font-size:82px;line-height:1.32;margin-top:30px}
.s1 .intro{font-size:29px;color:#E1E7E9;max-width:950px;margin-bottom:28px;font-weight:500}
.hero-split{display:grid;grid-template-columns:1.08fr .92fr;gap:8px;flex:1;min-height:0;margin-bottom:8px}
.hero-split .photowrap img{object-position:48% center}
.photo-label{position:absolute;bottom:0;inset-inline-start:0;background:var(--d);color:#fff;padding:12px 18px;font-size:18px;font-weight:700}
.sample{background:var(--a);color:var(--d);padding:24px 30px;display:flex;flex-direction:column;justify-content:space-between}
.sample .from{font-size:25px;font-weight:700;border-bottom:2px solid rgba(17,25,30,.3);padding-bottom:13px}
.sample .big{font-family:'Space Grotesk',sans-serif;font-size:205px;font-weight:700;line-height:.85;letter-spacing:-.07em}
[dir=rtl] .sample .big{line-height:1.25;font-weight:900}
.sample .check{font-size:30px;font-weight:800;line-height:1.15}
[dir=rtl] .sample .check{line-height:1.5}
.s1-strip{display:grid;grid-template-columns:1.25fr repeat(3,.65fr);background:var(--w);color:var(--d);margin-bottom:30px}
.s1-strip>div{padding:17px 18px;display:flex;align-items:center;gap:10px;border-inline-end:1px solid #D5DDE0;font-size:21px;font-weight:700}
.s1-strip>div:last-child{border:0}
.s1-strip .v{flex-direction:column;align-items:flex-start;justify-content:center;gap:2px;font-size:17px}
.s1-strip .v b{font-size:35px;line-height:1.1;font-family:'Space Grotesk',sans-serif}
[dir=rtl] .s1-strip{font-size:18px}
[dir=rtl] .s1-strip>div{padding:14px 12px}

/* SLIDE 2 */
.s2 h2,.s4 h2,.s3 h2{margin:34px 0 16px}
.lead{font-size:25px;line-height:1.4;color:#3D4C53;margin-bottom:28px}
.defects{display:flex;flex-direction:column;gap:10px}
.def{display:grid;grid-template-columns:230px 1fr;min-height:190px;background:#fff;border:1px solid #D5DDE0}
.def .score{background:var(--d);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:18px}
.def .score .big{font-family:'Space Grotesk',sans-serif;font-size:100px;line-height:1;font-weight:700;letter-spacing:-.05em}
[dir=rtl] .def .score .big{line-height:1.3}
.def .score small{font-size:18px;font-weight:700;margin-top:8px}
.def .detail{padding:25px 30px;display:flex;flex-direction:column;justify-content:center}
.def h3{font-size:39px;margin-bottom:10px;line-height:1.1}
.def p{font-size:24px;color:#34434A}
.def.major .score{background:var(--a);color:var(--d)}
.def.minor .score{background:var(--m);color:#091A13}
.example{margin:22px 0 28px;background:var(--d);color:#fff;display:grid;grid-template-columns:250px 1fr;flex:1;min-height:220px}
.example .extext{padding:24px 28px}
.example h3{font-size:32px;margin-bottom:14px}
.exgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.exgrid div{border-top:3px solid var(--a);padding-top:10px;font-size:18px;line-height:1.35;color:#E3E9EB}
.exgrid b{display:block;font-size:40px;color:#fff;font-family:'Space Grotesk',sans-serif;line-height:1.15}
.exgrid .c b{color:#fff}

/* TABLES */
table{width:100%;border-collapse:collapse;table-layout:fixed;background:#fff;color:var(--d);text-align:center}
th{background:var(--d2);color:#fff;font-size:18px;font-weight:700;line-height:1.25;padding:15px 6px;vertical-align:middle}
th.major{background:var(--a);color:var(--d)}
th.minor{background:var(--m);color:#091A13}
th small{display:block;font-size:16px;font-weight:600;margin-top:5px}
td{border-bottom:1px solid #D5DDE0;padding:10px 5px;font-size:27px;vertical-align:middle;line-height:1.1}
td.lot{font-weight:700;font-size:24px;white-space:nowrap}
td.samplecell{background:#F0F3F4}
td.samplecell b{font-family:'Space Grotesk',sans-serif;font-size:39px;line-height:1;display:block}
td small{display:block;font-size:16px;color:#45555C;margin-top:6px;font-weight:500}
td .ac{font-family:'JetBrains Mono',monospace;font-weight:700;font-size:31px}
td.mc{background:#FFF8E6}
tr.highlight td{background:#FFF0C2;box-shadow:inset 0 2px 0 #E5A00D,inset 0 -2px 0 #E5A00D}
tr.highlight td.samplecell{background:var(--a)}
tr.highlight td small{color:#26343A}
[dir=rtl] td .ac,[dir=rtl] td.samplecell b{font-weight:800}
.s3{ }
.tablebox{margin-top:6px}
.s3 td{height:112px}
.s3 th{height:102px}
.legend{display:flex;gap:12px;margin:18px 0 16px}
.legend div{flex:1;padding:15px 18px;background:var(--d2);font-size:21px;line-height:1.35}
.legend b{color:var(--a)}
.fine{font-size:19px;line-height:1.5;color:#CBD5D8;margin-bottom:26px}
.light .fine{color:#3D4C53}

/* SLIDE 4 */
.s4-head{display:grid;grid-template-columns:1fr 340px;gap:22px;margin:30px 0 22px;align-items:stretch}
.s4-head h2{margin:10px 0 14px;font-size:61px}
.s4-head p{font-size:22px;color:#3D4C53}
.s4-head .photowrap{min-height:250px}
.steps{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:10px;flex:1;margin-bottom:26px;min-height:0}
.step{background:var(--d);color:#fff;padding:26px 28px;display:flex;flex-direction:column;border-top:7px solid var(--a)}
.step:nth-child(2),.step:nth-child(3){background:#fff;color:var(--d);border:1px solid #CDD6D9;border-top:7px solid var(--d2)}
.step:nth-child(4){border-top-color:var(--m)}
.step .sn{font-family:'JetBrains Mono',monospace;font-size:42px;font-weight:700;color:var(--a);line-height:1;margin-bottom:17px}
.step:nth-child(2) .sn,.step:nth-child(3) .sn{color:var(--d)}
.step:nth-child(4) .sn{color:#63D6A6}
.step h3{font-size:36px;line-height:1.08;margin-bottom:14px}
.step p{font-size:23px;line-height:1.42}
[dir=rtl] .step{padding:22px 25px}
[dir=rtl] .step p{font-size:22px;line-height:1.75}

/* SLIDE 5 */
.s5-photo{height:310px;margin:28px 0 0;flex:none}
.s5 h1{font-size:84px;margin:32px 0 26px;line-height:.99}
[dir=rtl] .s5 h1{font-size:64px;line-height:1.38;margin-top:26px}
.actions{display:flex;flex-direction:column;gap:8px}
.action{display:grid;grid-template-columns:210px 1fr;background:var(--d2);min-height:88px;align-items:stretch}
.action .verb{background:var(--w);color:var(--d);display:flex;align-items:center;padding:16px 24px;font-family:'Space Grotesk',sans-serif;font-size:31px;font-weight:700}
.action .desc{display:flex;align-items:center;padding:16px 24px;font-size:24px;line-height:1.3}
.action:nth-child(2) .verb{background:var(--a)}
.action:nth-child(3) .verb{background:var(--m);color:#091A13}
.cta-url{margin:22px 0 28px;background:var(--w);color:var(--d);padding:22px 28px;display:flex;align-items:center;justify-content:space-between;gap:15px;margin-top:auto}
.cta-url .display{font-size:53px;line-height:1.1;direction:ltr}
.cta-url span.small{font-size:20px;font-weight:700;max-width:300px;line-height:1.3}
"""

CSS += "\n/* Layout refinements */\n.content>*{flex-shrink:0}\n.content>.hero-split,.content>.example,.content>.steps,.content>.wc-steps{flex-shrink:1}\ntd .ac,.sample .big,.s1-strip .v b{font-family:'Space Grotesk',sans-serif}\n.s3 h2{font-size:60px;margin:28px 0 12px;line-height:1.04}\n[dir=rtl] .s3 h2{font-size:54px;line-height:1.3;margin-top:24px}\n.s3 .lead{font-size:23px;margin-bottom:20px}\n.s3 td{height:99px}\n.s3 th{height:88px;padding:12px 6px}\n.s3 .legend{margin:14px 0 12px}\n.s3 .fine{margin-bottom:22px}\n[dir=rtl] .s3 td{height:96px}\n[dir=rtl] .s3 h2{font-size:52px}\n[dir=rtl] .s3 .lead{line-height:1.5;margin-bottom:16px}\n[dir=rtl] td small{font-size:17px;line-height:1.4}\n\n[dir=rtl] .s2 h2{font-size:56px;line-height:1.35;margin:25px 0 10px}\n[dir=rtl] .s2 .lead{margin-bottom:20px;line-height:1.5}\n[dir=rtl] .def{min-height:155px;padding:0}\n[dir=rtl] .def .detail{padding:16px 28px}\n[dir=rtl] .def h3{font-size:35px;line-height:1.35;margin-bottom:5px}\n[dir=rtl] .def p{font-size:22px;line-height:1.65}\n[dir=rtl] .def .score .big{font-size:76px;line-height:1.2}\n[dir=rtl] .def .score small{margin-top:0}\n.defects,.def{flex-shrink:0}\n.example{min-height:210px}\n[dir=rtl] .example{margin:16px 0 22px;min-height:220px}\n[dir=rtl] .example .extext{padding:16px 24px}\n[dir=rtl] .example h3{font-size:28px;line-height:1.4;margin-bottom:8px}\n[dir=rtl] .example p{margin-top:8px!important;line-height:1.5!important}\n\n.s5-photo{height:auto;flex:1;min-height:310px}\n.s5 .content>.s5-photo{flex-shrink:1}\n.cta-url.cta-url{margin-top:22px}\n.footer .note{display:block}\n.top .label{white-space:nowrap}\n.xl h1{font-size:70px;line-height:1.02}\n.xl{grid-column:1}\n.xp{grid-template-columns:600px 1fr}\n\n.wc-head{height:270px}\n.wc-head h1{font-size:78px}\n.wc td{height:70px}\n.wc-steps div{padding:18px 16px}\n.wc-steps p{font-size:18px}\n[dir=rtl] .s1 h1{font-size:76px}\n"

CSS += '\n[dir=rtl] .def{min-height:190px}\n.example .extext{display:flex;flex-direction:column;justify-content:center}\n[dir=rtl] .s3 td{height:106px}\n'

CSS += '.xr th,.xr td:not(.lot){white-space:nowrap} .xr td small{margin-inline-start:4px} .xr td .ac{font-size:26px}'

def mark(darkink=False):
    return f'<div class="mark {"darkink" if darkink else ""}">{signature()}</div>'

def wrap(lang, w, h, cls, body, extra=""):
    return f"""<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='fa' else 'ltr'}"><head><meta charset="utf-8"><style>
{FONT_CSS}
:root{{--cw:{w}px;--ch:{h}px;}}
{CSS}{extra}</style></head><body><main class="canvas {cls}">{body}</main></body></html>"""

def top(lang, i):
    date = T(lang,"2 JAN 2027","۱۲ دی ۱۴۰۵")
    return f'<header class="top"><div class="label">{T(lang,"PRE-SHIPMENT INSPECTION GUIDE","راهنمای بازرسی پیش از حمل")} <span style="opacity:.55">/ {date}</span></div><div class="idx mono">{f"صفحهٔ {num(i,lang)} از {num(5,lang)}" if lang=="fa" else f"{num(i,lang)} / {num(5,lang)}"}</div></header>'

def footer(lang, note=None, darkink=False):
    note = note or '<span class="url">linkwinco.com</span>'
    return f'<footer class="footer">{mark(darkink)}<div class="note">{note}</div></footer>'

def table(lang, cls=""):
    t=lambda en,fa:T(lang,en,fa)
    out=f"""<table class="{cls}"><colgroup><col style="width:25%"><col style="width:15%"><col style="width:18%"><col style="width:21%"><col style="width:21%"></colgroup>
    <thead><tr>
    <th>{t('Lot size','تعداد کالا')}</th>
    <th>{t('Sample','نمونه')}</th>
    <th>{t('Critical','بحرانی')}<small>{num('0',lang)}</small></th>
    <th class="major">{t('Major','عمده')}<small>{t('AQL','AQL')} {num('2.5',lang)}</small></th>
    <th class="minor">{t('Minor','جزئی')}<small>{t('AQL','AQL')} {num('4.0',lang)}</small></th>
    </tr></thead><tbody>"""
    for a,b,code,n,ma,mi in ROWS:
        hi=' class="highlight"' if code=="J" else ""
        out += f'<tr{hi}><td class="lot">{rng(a,b,lang)}</td><td class="samplecell"><b class="num">{num(n,lang)}</b><small>{t("Code","کد")} {code}</small></td>'
        for v in (0,ma,mi):
            out += f'<td><span class="ac">{num(v,lang)}</span><small>{t("Reject at","رد از")} {num(v+1,lang)}</small></td>'
        out += "</tr>"
    return out+"</tbody></table>"

def slide1(l):
 t=lambda e,f:T(l,e,f)
 body=top(l,1)+f"""
 <div class="content">
 <h1>{t('Hold the 70%.<span class="amber">Inspect first.</span>','ماندهٔ ۷۰ درصدی را نگه دارید.<span class="amber">اول کالا را بازرسی کنید.</span>')}</h1>
 <p class="intro">{t('How many units should you check before paying the balance?','پیش از پرداخت ماندهٔ فاکتور، چند عدد از بار را باید بررسی کنید؟')}</p>
 <div class="hero-split">
   <div class="photowrap"><img class="photo" src="{PCB}" alt=""><div class="photo-label">{t('Random sampling across cartons','نمونه‌برداری تصادفی از کارتن‌ها')}</div></div>
   <div class="sample">
     <div class="from">{t('Order of','سفارش')} {num('1,000',l)} {t('units','عددی')}</div>
     <div class="big">{num(80,l) if l=='en' else '۸۰'}</div>
     <div class="check">{t('units to inspect<br>under General Level II','نمونه برای بازرسی<br>در سطح عمومی II')}</div>
   </div>
 </div>
 <div class="s1-strip">
   <div>{t('Agree your AQL limits before production','حدود AQL را پیش از تولید توافق کنید')}</div>
   <div class="v"><b class="num">{num(0,l)}</b>{t('Critical','بحرانی')}</div>
   <div class="v"><b class="num">{num('2.5',l)}</b>{t('Major','عمده')}</div>
   <div class="v"><b class="num">{num('4.0',l)}</b>{t('Minor','جزئی')}</div>
 </div>
 </div>"""+footer(l,t('Swipe for the sampling table →','جدول نمونه‌برداری را در صفحهٔ سوم ببینید'))
 return wrap(l,1080,1350,"s1",body)

def slide2(l):
 t=lambda e,f:T(l,e,f)
 defs=[
 ("critical","0",t("Critical defects","نقص بحرانی"),t("Safety or compliance failure, such as exposed live wiring.","نقص ایمنی یا عدم انطباق با الزامات؛ مانند سیم برقِ بدون پوشش."),t("Zero tolerance","عدم پذیرش")),
 ("major","2.5",t("Major defects","نقص عمده"),t("Affects function or significantly affects appearance; likely to cause a return.","بر عملکرد یا ظاهر اصلی کالا اثر می‌گذارد و احتمالاً باعث مرجوعی می‌شود."),t("AQL","AQL")),
 ("minor","4.0",t("Minor defects","نقص جزئی"),t("A small cosmetic flaw that does not affect function, such as a loose thread.","ایراد ظاهری کوچک که بر عملکرد اثر ندارد؛ مانند یک نخ اضافه در دوخت."),t("AQL","AQL")),
 ]
 ds="".join(f'<div class="def {c}"><div class="score"><div class="big">{num(v,l)}</div><small>{s}</small></div><div class="detail"><h3>{h}</h3><p>{p}</p></div></div>' for c,v,h,p,s in defs)
 body=top(l,2)+f"""<div class="content">
 <h2>{t('Define defects.<br>Then agree the limits.','اول نقص‌ها را تعریف کنید،<br>بعد حدود پذیرش را بنویسید.')}</h2>
 <p class="lead">{t('A common buyer–supplier agreement, to be written into your purchase order.','یک توافق رایج که بهتر است در سفارش خرید یا قرارداد نوشته شود.')}</p>
 <div class="defects">{ds}</div>
 <div class="example">
 <div class="photowrap"><img class="photo" src="{SEW}" style="object-position:72% center" alt=""></div>
 <div class="extext"><h3>{t('Reject the lot if 80 units show…','حد رد محموله در ۸۰ نمونه')}</h3>
 <div class="exgrid">
 <div class="c"><b>{num(1,l)}</b>{t('critical defect','نقص بحرانی')}</div>
 <div><b>{num(6,l)}</b>{t('major defects','نقص عمده')}</div>
 <div><b>{num(8,l)}</b>{t('minor defects','نقص جزئی')}</div>
 </div>
 <p style="font-size:18px;margin-top:16px;color:#D3DDE0">{t('Any one category reaching its limit fails the lot.','رسیدن هر دسته به حد رد، برای رد کل محموله کافی است.')}</p>
 </div></div>
 </div>"""+footer(l,'<span class="url">linkwinco.com</span>')
 return wrap(l,1080,1350,"s2 light",body)

def slide3(l):
 t=lambda e,f:T(l,e,f)
 body=top(l,3)+f"""<div class="content">
 <h2>{t('How many units<br>must you inspect?','چند عدد از محموله<br>باید بازرسی شود؟')}</h2>
 <p class="lead" style="color:#D5DEE1">{t('ISO 2859-1 · General Inspection Level II · Normal, single sampling','استاندارد ایزو ۲۸۵۹، بخش ۱ · سطح عمومی II · نمونه‌برداری عادی')}</p>
 {table(l)}
 <div class="legend">
 <div><b>{t('Large number','عدد بزرگ')}</b> = {t('maximum accepted (Ac)','حداکثر تعداد قابل قبول (Ac)')}</div>
 <div><b>{t('Reject at','عدد رد')}</b> = {t('first failing count (Re)','حد رد محموله (Re)')}</div>
 </div>
 <p class="fine">{t('Count each defect category separately. AQL is not a fixed percentage of the sample. Zero critical defects is a contractual limit. Source: ISO 2859-1; ANSI/ASQ Z1.4; Asia Quality Focus.','هر دسته جداگانه شمرده می‌شود. AQL درصد ثابت نمونه نیست و نقص بحرانی صفر، شرط قراردادی است.<br>منابع: <bdi>ISO</bdi>، <bdi>ANSI/ASQ</bdi> و <bdi>Asia Quality Focus</bdi>')}</p>
 </div>"""+footer(l,t('Save this table for your next order','این جدول را برای سفارش بعدی ذخیره کنید'))
 return wrap(l,1080,1350,"s3",body)

def steps(l):
 t=lambda e,f:T(l,e,f)
 return [
 (t("Write it into the order","شرایط را در قرارداد بنویسید"),
  t("Specify the standard and edition, Level II, defect definitions, AQL limits and who pays for reinspection.","استاندارد و ویرایش آن، سطح II، تعریف نقص‌ها، حدود AQL و مسئول هزینهٔ بازرسی مجدد را مشخص کنید.")),
 (t("Book early in January","در دی‌ماه زودتر رزرو کنید"),
  t("Confirm the factory’s closure date before 6 February. Leave time for rework and reinspection.","تاریخ تعطیلی کارخانه را پیش از ۶ فوریه مشخص کنید و برای اصلاح کالا و بازرسی مجدد وقت بگذارید.")),
 (t("Take random samples","نمونه‌ها را تصادفی بگیرید"),
  t("Inspect when production is near completion. Draw units from different cartons; compare with the approved sample.","وقتی تولید رو به پایان است، از کارتن‌های مختلف نمونه بگیرید و کالا را با نمونهٔ تأییدشده تطبیق دهید.")),
 (t("Review, then release","اول گزارش، بعد پرداخت"),
  t("Check the report, quantities, labels and cartons. Release the 70% only under the agreed contract terms; hold failed lots for correction.","گزارش، تعداد، برچسب‌ها و کارتن‌ها را بررسی کنید. پس از تأیید، طبق قرارداد پرداخت کنید و محمولهٔ ردشده را برای اصلاح نگه دارید.")),
 ]

def slide4(l):
 t=lambda e,f:T(l,e,f)
 st="".join(f'<div class="step"><div class="sn">{num(i,l)}</div><h3>{h}</h3><p>{p}</p></div>' for i,(h,p) in enumerate(steps(l),1))
 body=top(l,4)+f"""<div class="content">
 <div class="s4-head"><div>
 <div class="kicker" style="color:#34434A">{t('January 2027 orders','سفارش‌های دی ۱۴۰۵')}</div>
 <h2>{t('4 checks before<br>the 70% balance','۴ قدم پیش از<br>پرداخت ماندهٔ ۷۰ درصدی')}</h2>
 <p>{t('Chinese New Year: Saturday, 6 February 2027.','سال نو چینی: شنبه ۱۷ بهمن ۱۴۰۵.')}</p>
 </div><div class="photowrap"><img class="photo" src="{BOX}" alt="" style="object-position:30% center;filter:brightness(1.15)"></div></div>
 <div class="steps">{st}</div>
 </div>"""+footer(l,t('Save and send to your purchasing team','ذخیره کنید و برای تیم خرید بفرستید'))
 return wrap(l,1080,1350,"s4 light",body)

def slide5(l):
 t=lambda e,f:T(l,e,f)
 acts=[
 (t("Save","ذخیره کنید"),t("Keep the sampling table ready for inspection day.","جدول نمونه‌برداری را برای روز بازرسی نگه دارید.")),
 (t("Send","بفرستید"),t("Share it with your supplier and purchasing partner.","برای تأمین‌کننده و همکار بازرگانی‌تان ارسال کنید.")),
 (t("DM us","پیام بدهید"),t("Send your product, quantity and ready date to discuss inspection in Guangzhou.","برای هماهنگی بازرسی در گوانگژو، نوع کالا، تعداد و تاریخ آماده‌شدن را بفرستید.")),
 ]
 ah="".join(f'<div class="action"><div class="verb">{a}</div><div class="desc">{b}</div></div>' for a,b in acts)
 body=top(l,5)+f"""<div class="content">
 <div class="photowrap s5-photo"><img class="photo" src="{SHOP}" alt=""><div class="badge" style="position:absolute;bottom:20px;inset-inline-start:20px;font-size:22px;padding:12px 18px">{t('✓ Approved report before payment','✓ ابتدا تأیید گزارش، سپس پرداخت')}</div></div>
 <h1>{t('Make inspection a<br>condition of payment.','بازرسی را شرط<br>پرداخت مانده قرار دهید.')}</h1>
 <div class="actions">{ah}</div>
 <div class="cta-url"><div class="display">linkwinco.com</div><span class="small">{t('Sourcing & quality inspection coordination','هماهنگی تأمین و کنترل کیفیت کالا')}</span></div>
 </div>"""+footer(l,t('Source checked 2 Jan 2027: ISO 2859-1 / QIMA','بررسی منبع: ۱۲ دی ۱۴۰۵ · ISO 2859-1 / QIMA'))
 return wrap(l,1080,1350,"s5",body)

def wechat():
 l="en"
 extra="""
 .wc{padding:38px 44px 30px}
 .wc-head{display:grid;grid-template-columns:1fr 300px;background:var(--d);gap:16px;margin:24px 0 12px;height:248px;flex:none}
 .wc-head h1{font-size:69px;align-self:center;line-height:.98}
 .wc-defs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-bottom:20px;flex:none}
 .wc-defs div{padding:15px 18px;background:var(--d2)}
 .wc-defs b{font-family:'Space Grotesk';font-size:42px;line-height:1;display:inline-block;margin-right:12px;vertical-align:middle}
 .wc-defs span{display:inline-block;vertical-align:middle;font-size:19px;font-weight:700}
 .wc-defs p{font-size:17px;margin-top:7px;line-height:1.3}
 .wc-defs .ma{background:var(--a);color:var(--d)}
 .wc-defs .mi{background:var(--m);color:#091A13}
 .wc .section{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;font-size:23px;flex:none}
 .wc .section small{font-family:'Plus Jakarta Sans';font-size:16px;letter-spacing:0;font-weight:500;color:#CFD8DB}
 .wc td{height:66px;padding:5px;font-size:23px}
 .wc th{padding:10px 5px;height:65px;font-size:17px}
 .wc th small{margin-top:3px;font-size:14px}
 .wc td.samplecell b{display:inline;font-size:28px}
 .wc td.samplecell small{display:inline;margin:0 0 0 5px;font-size:13px}
 .wc td small{display:inline;font-size:14px;margin:0 0 0 5px}
 .wc td .ac{font-size:25px}
 .wc td.lot{font-size:22px}
 .wc-note{font-size:16px;line-height:1.4;color:#CFD8DB;margin:10px 0 18px}
 .wc-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:24px;flex:1}
 .wc-steps div{background:#fff;color:var(--d);padding:15px 15px;border-top:5px solid var(--a)}
 .wc-steps h3{font-size:22px;line-height:1.1;margin-bottom:8px}
 .wc-steps p{font-size:16px;line-height:1.35;color:#34434A}
 """
 body=f"""<header class="top"><div class="label">BUYER'S INSPECTION PASS</div><div class="mono" style="font-size:18px">2 JAN 2027</div></header>
 <div class="content">
 <div class="wc-head"><h1>Hold the 70%.<br><span class="amber">Inspect first.</span></h1><div class="photowrap"><img class="photo" src="{PCB}" alt=""></div></div>
 <div class="wc-defs">
 <div><b>0</b><span>Critical</span><p>Safety or compliance failure.<br>Agreed zero tolerance.</p></div>
 <div class="ma"><b>2.5</b><span>Major AQL</span><p>Affects function or appearance;<br>likely to cause a return.</p></div>
 <div class="mi"><b>4.0</b><span>Minor AQL</span><p>Small cosmetic issue;<br>function is unaffected.</p></div>
 </div>
 <div class="section display">ISO 2859-1 · General Level II<small>Normal inspection · Single sampling</small></div>
 {table(l)}
 <p class="wc-note">Large number = maximum accepted. Check each category separately. AQL indexes the sampling plan; it is not a fixed percentage of the sample.</p>
 <div class="wc-steps">
 <div><h3>01 · Agree</h3><p>Write defect definitions and AQL limits into the purchase order.</p></div>
 <div><h3>02 · Book</h3><p>Reserve January dates before 6 Feb 2027; allow time for rework.</p></div>
 <div><h3>03 · Sample</h3><p>Select units randomly from different cartons near the end of production.</p></div>
 <div style="border-color:#1F9D68"><h3>04 · Release</h3><p>Review the report before paying 70%, according to your contract.</p></div>
 </div>
 </div>"""+footer(l,'<span class="url" style="font-size:27px;color:#fff">linkwinco.com</span>')
 return wrap(l,1080,1440,"wc",body,extra)

def xpost():
 l="en"
 extra="""
 .xp{padding:0;display:grid;grid-template-columns:640px 1fr}
 .xl{padding:42px 42px 34px;display:flex;flex-direction:column;position:relative;overflow:hidden;background:var(--d)}
 .xr{padding:42px 42px 30px;background:var(--w);color:var(--d);display:flex;flex-direction:column}
 .xl h1{font-size:66px;line-height:1.02;margin:24px 0 18px;white-space:nowrap}
 .xl .sub{font-size:23px;color:#DCE4E6;margin-bottom:23px}
 .xphoto{flex:1;min-height:0;display:grid;grid-template-columns:1fr 190px;gap:6px;margin-bottom:28px}
 .xnum{background:var(--a);color:var(--d);padding:16px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}
 .xnum b{font-family:'Space Grotesk';font-size:104px;line-height:.9;letter-spacing:-.06em}
 .xnum span{font-size:20px;font-weight:800;line-height:1.15;margin-top:10px}
 .xr h2{font-size:38px;margin-bottom:8px}
 .xr .sub{font-size:18px;color:#3D4C53;margin-bottom:20px}
 .xr table{flex:0 0 auto}
 .xr th{padding:12px 5px;font-size:17px;height:72px}
 .xr th small{font-size:15px}
 .xr td{height:75px;padding:6px;border-color:#D5DDE0}
 .xr td.samplecell b{display:inline;font-size:32px}
 .xr td.samplecell small{display:inline;margin:0 0 0 5px;font-size:13px}
 .xr td .ac{font-size:28px}
 .xr td small{display:inline;margin:0 0 0 6px;font-size:14px}
 .xr td.lot{font-size:23px}
 .xbottom{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:18px 0 18px;flex:1}
 .xbottom div{background:var(--d);color:#fff;padding:17px 20px;font-size:19px;line-height:1.35}
 .xbottom div:last-child{background:var(--m);color:#091A13}
 .xbottom b{display:block;font-family:'Space Grotesk';font-size:23px;margin-bottom:5px}
 .xl .footer .note{font-size:21px;color:#fff}
 """
 body=f"""<section class="xl">
 <div class="kicker amber">PRE-SHIPMENT QC · 2 JAN 2027</div>
 <h1>Hold the 70%.<br><span class="amber">Inspect first.</span></h1>
 <p class="sub">Review the report before releasing payment<br>on your pre-Chinese New Year order.</p>
 <div class="xphoto"><div class="photowrap"><img class="photo" src="{PCB}" alt=""></div>
 <div class="xnum"><span style="margin:0 0 12px">1,000-unit lot</span><b>80</b><span>random units<br>to inspect</span></div></div>
 {footer(l,'<span class="url">linkwinco.com</span>')}
 </section>
 <section class="xr">
 <h2>ISO 2859-1 · General Level II</h2>
 <p class="sub">Normal, single sampling. Large numbers = maximum accepted defects.</p>
 {table(l)}
 <div class="xbottom">
 <div><b>Agree limits before production</b>Critical 0 is a buyer’s contractual rule. Count each defect category separately.</div>
 <div><b>✓ Book inspections early</b>Leave time for rework before 6&nbsp;Feb&nbsp;2027. Review the report before payment.</div>
 </div>
 <div style="font-size:15px;color:#45555C">Sources checked 2 Jan 2027: ISO 2859-1 · ANSI/ASQ Z1.4 · Asia Quality Focus · QIMA</div>
 </section>"""
 return wrap(l,1600,900,"xp",body,extra)

CHECK_JS = """() => {
 const issues=[];
 const c=document.querySelector('.canvas'); const W=innerWidth,H=innerHeight;
 for(const e of document.querySelectorAll('body *')){
   const r=e.getBoundingClientRect(); const s=getComputedStyle(e);
   if(s.display==='none'||r.width===0||r.height===0) continue;
   const own=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
   if(own){
     if(r.left<-1||r.top<-1||r.right>W+1||r.bottom>H+1) issues.push('Outside: '+e.textContent.trim().slice(0,80));
     if(e.scrollWidth>e.clientWidth+3 && s.overflow!=='visible') issues.push('Overflow: '+e.textContent.trim().slice(0,80));
     const p=e.parentElement;
     if(p){
       const pr=p.getBoundingClientRect();
       if(!['IMG','SVG'].includes(e.tagName) && (r.bottom>pr.bottom+3||r.right>pr.right+3||r.left<pr.left-3||r.top<pr.top-3))
         issues.push('Parent overflow: '+e.className+' / '+e.textContent.trim().slice(0,90));
     }
   }
 }
 for(const f of document.querySelectorAll('.footer')){
   const prev=f.previousElementSibling;
   if(prev && prev.getBoundingClientRect().bottom>f.getBoundingClientRect().top+2)
      issues.push('Footer overlap');
 }
 for(const im of document.images) if(!im.complete||!im.naturalWidth) issues.push('Broken image '+im.src);
 return issues;
}"""

def main():
 jobs=[]
 for l in ("fa","en"):
  for i,fn in enumerate([slide1,slide2,slide3,slide4,slide5],1):
   jobs.append((f"{l}/slide-{i:02d}",fn(l),1080,1350))
 jobs += [("wechat/wechat-moments-en",wechat(),1080,1440),("x/x-post-en",xpost(),1600,900)]
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=CHROME,headless=True,args=["--no-sandbox"])
  for name,html,w,h in jobs:
   hp=os.path.join(BASE,name+".html")
   os.makedirs(os.path.dirname(hp),exist_ok=True)
   Path(hp).write_text(html,encoding="utf-8")
   page=browser.new_page(viewport={"width":w,"height":h},device_scale_factor=1)
   page.goto(uri(hp),wait_until="load")
   page.evaluate("document.fonts.ready")
   page.screenshot(path=os.path.join(BASE,name+".png"))
   issues=page.evaluate(CHECK_JS)
   print(name,w,h,json.dumps(issues,ensure_ascii=False))
   page.close()
  browser.close()

if __name__=="__main__":
 main()
