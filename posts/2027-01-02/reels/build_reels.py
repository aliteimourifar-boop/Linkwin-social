#!/usr/bin/env python3
"""2027-01-02 reels — QC Studio Dark-Room & Inspection Pass.
Phase 1: python3 reels/build_reels.py --overlays-only
Phase 2: python3 reels/build_reels.py [--lang fa|en]
Voice: reels/vo-fa.wav or vo-fa.mp3; reels/vo-en.wav or vo-en.mp3.
"""
import os, sys, json, subprocess, argparse, tempfile, math, re, html
from pathlib import Path
from playwright.sync_api import sync_playwright

REELS = Path(__file__).resolve().parent
BASE = REELS.parent
sys.path.insert(0, str(BASE))
from build_all import FONT_CSS, CHROME, uri
from linkwin_mark import signature

RAW = REELS / "raw"
OV = REELS / "overlays"
MEDIA = json.loads((BASE / "sources/media.json").read_text(encoding="utf-8"))
CLIPS = [BASE / c["file"] for c in MEDIA["clips"]]
MUSIC = BASE / MEDIA["music"]["file"]
CROP_X = [0.48, 0.50, 0.35, 0.40]

# Each scene reads the corresponding line of script-{lang}.txt.
# Subtitles below are synchronized chunks of that same spoken script.
SUBS = {
"en": [
 ["Don't pay the seventy percent balance", "before inspecting your goods."],
 ["For a thousand units, inspect eighty random samples", "under ISO twenty-eight fifty-nine, General Level Two."],
 ["With agreed AQLs of zero, two point five, and four,", "reject the lot at one critical, six major, or eight minor defects."],
 ["Book your inspection now, well before Chinese New Year orders ship."],
 ["Save this video and share it with your buying team.", "Visit linkwinco.com."],
],
"fa": [
 ["قبل از بازرسی کالا،", "هفتاد درصد ماندهٔ فاکتور را پرداخت نکنید!"],
 ["برای یک محمولهٔ هزار عددی، طبق سطح بازرسی عمومی دو،", "هشتاد نمونه را به‌صورت تصادفی بررسی کنید."],
 ["با حدود پذیرش صفر، دو و نیم و چهار،", "یک نقص بحرانی، شش نقص عمده یا هشت نقص جزئی", "برای رد محموله کافی است."],
 ["قبل از تعطیلات سال نو چینی، زودتر وقت بازرسی بگیرید."],
 ["این ویدیو را ذخیره کنید، برای همکارتان بفرستید", "و به linkwinco.com سر بزنید."],
]}

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;background:transparent;overflow:hidden;position:relative;-webkit-font-smoothing:antialiased}
body{font-family:'Plus Jakarta Sans',sans-serif;color:#11191E}
.box{position:absolute;left:162px;width:756px;text-align:center;overflow:hidden}
.card{top:300px;box-shadow:0 16px 40px rgba(0,0,0,.30)}
.tag{background:#18232A;color:#F8F9FA;font-family:'JetBrains Mono',monospace;font-size:22px;font-weight:600;padding:17px 24px;border-bottom:1px solid rgba(255,255,255,.12)}
.title{font-family:'Space Grotesk',sans-serif;font-size:76px;font-weight:700;line-height:1.02;letter-spacing:-.035em;padding:34px 30px 32px;background:#F8F9FA}
.split{display:grid;grid-template-columns:1fr 1fr}
.cell{padding:26px 18px;background:#fff}
.cell+.cell{border-left:0}
.big{font-family:'Space Grotesk',sans-serif;font-size:100px;line-height:1;font-weight:700;letter-spacing:-.045em}
.small{font-size:26px;font-weight:700;line-height:1.3;margin-top:10px}
.amber{background:#E5A00D!important;color:#11191E}
.dark{background:#11191E!important;color:#F8F9FA}
.mint{background:#1F9D68!important;color:#091A13}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:3px;background:#11191E}
.three .cell{padding:26px 8px}
.three .big{font-size:100px}
.three .small{font-size:23px}
.sub{top:1250px;background:rgba(17,25,30,.95);color:#fff;border-top:6px solid #E5A00D;padding:22px 28px;font-size:35px;font-weight:700;line-height:1.3}
.note{background:#18232A;color:#F8F9FA;padding:20px 25px;font-size:28px;line-height:1.35;font-weight:600}
[dir=rtl],[dir=rtl] *{font-family:'Vazirmatn',sans-serif!important;letter-spacing:0!important}
[dir=rtl] .title{font-size:60px;line-height:1.45;font-weight:800}
[dir=rtl] .big{line-height:1.3;font-weight:800}
[dir=rtl] .sub{font-size:33px;line-height:1.6}
[dir=rtl] .small{line-height:1.6}
[dir=rtl] .note{line-height:1.6}
.url{direction:ltr;unicode-bidi:isolate;font-family:'Space Grotesk',sans-serif;font-size:62px;font-weight:700;letter-spacing:-.025em}
"""

def scene_html(l, i):
 t=lambda e,f:f if l=="fa" else e
 if i==1:
  return f"""<div class="box card">
  <div class="tag">{t('PRE-SHIPMENT INSPECTION · 2 JAN 2027','بازرسی پیش از حمل · ۱۲ دی ۱۴۰۵')}</div>
  <div class="title amber">{t('Hold the 70%.<br>Inspect first.','ماندهٔ ۷۰ درصدی را<br>قبل از بازرسی نپردازید.')}</div>
  <div class="note">{t('Check your shipment before paying the balance.','ابتدا کالا را بررسی کنید، سپس مانده را بپردازید.')}</div>
  </div>"""
 if i==2:
  return f"""<div class="box card">
  <div class="tag">{t('ISO 2859-1 · GENERAL LEVEL II','ایزو ۲۸۵۹، بخش ۱ · سطح عمومی II')}</div>
  <div class="split">
   <div class="cell"><div class="big" style="font-size:94px">{t('1,000','۱٬۰۰۰')}</div><div class="small">{t('units in the lot','کالا در محموله')}</div></div>
   <div class="cell amber"><div class="big">{t('80','۸۰')}</div><div class="small">{t('random units to inspect','نمونهٔ تصادفی برای بازرسی')}</div></div>
  </div>
  <div class="note">{t('Normal inspection · Single sampling','بازرسی عادی · نمونه‌برداری یک‌باره')}</div>
  </div>"""
 if i==3:
  return f"""<div class="box card">
  <div class="tag">{t('REJECT THE LOT AT THESE COUNTS','حد رد محموله در نمونهٔ ۸۰ عددی')}</div>
  <div class="three">
   <div class="cell dark"><div class="big">{t('1','۱')}</div><div class="small">{t('Critical<br>Limit 0','بحرانی<br>حد صفر')}</div></div>
   <div class="cell amber"><div class="big">{t('6','۶')}</div><div class="small">{t('Major<br>AQL 2.5','عمده<br>AQL ۲٫۵')}</div></div>
   <div class="cell mint"><div class="big">{t('8','۸')}</div><div class="small">{t('Minor<br>AQL 4.0','جزئی<br>AQL ۴٫۰')}</div></div>
  </div>
  <div class="note">{t('Count each defect category separately.','هر دسته از نقص‌ها جداگانه شمرده می‌شود.')}</div>
  </div>"""
 if i==4:
  return f"""<div class="box card">
  <div class="tag">{t('JANUARY 2027 ORDERS','سفارش‌های دی ۱۴۰۵')}</div>
  <div class="title dark">{t('Book your<br>inspection early.','زودتر وقت<br>بازرسی بگیرید.')}</div>
  <div class="split">
   <div class="cell amber"><div class="big" style="font-size:58px">{t('6 FEB','۱۷ بهمن')}</div><div class="small">{t('Chinese New Year 2027','سال نو چینی ۱۴۰۵')}</div></div>
   <div class="cell"><div class="big" style="font-size:58px">{t('Rework','اصلاح کالا')}</div><div class="small">{t('Allow time for reinspection','برای بازرسی مجدد وقت بگذارید')}</div></div>
  </div></div>"""
 return f"""<div class="box card" style="top:440px">
  <div class="tag mint" style="font-family:'Plus Jakarta Sans'">{t('✓ SAVE THIS INSPECTION GUIDE','✓ این راهنمای بازرسی را ذخیره کنید')}</div>
  <div class="title">{t('Save &amp; share<br>with your team.','ذخیره کنید و<br>برای همکارتان بفرستید.')}</div>
  <div class="dark" style="padding:34px 24px"><div class="url">linkwinco.com</div></div>
 </div>"""

def document(l, body):
 return f"""<!doctype html><html lang="{l}" dir="{'rtl' if l=='fa' else 'ltr'}"><head><meta charset="utf-8"><style>{FONT_CSS}{CSS}</style></head><body>{body}</body></html>"""

def run(args, capture=False):
 args=[str(a) for a in args]
 p=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 if p.returncode:
  raise RuntimeError("Command failed:\n"+" ".join(args)+"\n"+p.stderr[-6000:])
 return p.stdout if capture else p

def ff(args):
 return run(["ffmpeg","-hide_banner","-loglevel","error","-y"]+list(args))

def duration(p):
 return float(run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=nw=1:nk=1",p],True).strip())

def read_script(l):
 return [x.strip() for x in (REELS/f"script-{l}.txt").read_text(encoding="utf-8").splitlines() if x.strip()]

def render_overlays():
 OV.mkdir(parents=True,exist_ok=True)
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=CHROME,headless=True,args=["--no-sandbox"])
  page=browser.new_page(viewport={"width":1080,"height":1920},device_scale_factor=1)

  def shoot(content,path):
   hp=path.with_suffix(".html")
   hp.write_text(content,encoding="utf-8")
   page.goto(uri(hp),wait_until="load")
   page.evaluate("document.fonts.ready")
   boxes=page.evaluate("""() => [...document.querySelectorAll('.box')].map(e=>{
      const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,sw:e.scrollWidth,cw:e.clientWidth,sh:e.scrollHeight,ch:e.clientHeight}})""")
   for b in boxes:
    assert abs(b["x"]-162)<.5 and abs(b["w"]-756)<.5,b
    assert b["y"]>=285 and b["y"]+b["h"]<=1450,b
    assert b["sw"]<=b["cw"]+1 and b["sh"]<=b["ch"]+1,b
   page.screenshot(path=str(path),omit_background=True)
   hp.unlink()

  brand=f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONT_CSS}
  *{{margin:0;padding:0;box-sizing:border-box}}
  html,body{{width:1080px;height:1920px;background:transparent;overflow:hidden}}
  .lw-wrap{{position:absolute;left:88px;top:1478px;--lw-sig-h:50px;--lw-seal:#F6F3EC;--lw-ink:#F6F3EC;opacity:.66;filter:drop-shadow(0 2px 6px rgba(0,0,0,.55))}}
  .shade{{position:absolute;left:0;top:1380px;width:1080px;height:320px;background:linear-gradient(180deg,rgba(17,25,30,0) 0%,rgba(17,25,30,.48) 38%,rgba(17,25,30,.40) 70%,rgba(17,25,30,0) 100%)}}</style></head><body><div class="shade"></div><div class="lw-wrap">{signature()}</div></body></html>"""
  shoot(brand,OV/"brand-mark.png")
  for l in ("fa","en"):
   spoken=read_script(l)
   assert len(spoken)==5
   for i,chunks in enumerate(SUBS[l],1):
    assert " ".join(chunks)==spoken[i-1],(l,i," ".join(chunks),spoken[i-1])
    name=f"{l}-scene-{i}" if i<5 else f"{l}-endcard"
    shoot(document(l,scene_html(l,i)),OV/f"{name}.png")
    for j,chunk in enumerate(chunks,1):
     sub=html.escape(chunk).replace("linkwinco.com",'<bdi dir="ltr">linkwinco.com</bdi>')
     shoot(document(l,f'<div class="box sub">{sub}</div>'),OV/f"{l}-sub-{i}-{j}.png")
   make_cover(l)
  browser.close()
 print("Reel overlays and covers rendered.")

def make_cover(l):
 from PIL import Image
 still=BASE/MEDIA["clips"][0]["still"]
 im=Image.open(still).convert("RGB")
 scale=max(1080/im.width,1920/im.height)
 im=im.resize((math.ceil(im.width*scale),math.ceil(im.height*scale)),Image.Resampling.LANCZOS)
 x=int((im.width-1080)*CROP_X[0]); y=(im.height-1920)//2
 im=im.crop((x,y,x+1080,y+1920)).convert("RGBA")
 im=Image.alpha_composite(im,Image.open(OV/f"{l}-scene-1.png").convert("RGBA"))
 im=Image.alpha_composite(im,Image.open(OV/"brand-mark.png").convert("RGBA"))
 im.convert("RGB").save(REELS/f"2027-01-02-reel-aql-{l}-cover.jpg",quality=95,subsampling=0)

def voice_file(l):
 found=[REELS/f"vo-{l}.{ext}" for ext in ("wav","mp3") if (REELS/f"vo-{l}.{ext}").is_file()]
 if not found:
  raise FileNotFoundError(f"Missing reels/vo-{l}.wav or reels/vo-{l}.mp3")
 # If both formats exist, use the most recently supplied recording.
 return max(found,key=lambda p:p.stat().st_mtime)

def silence_points(vo):
 p=subprocess.run(["ffmpeg","-hide_banner","-i",str(vo),"-af","silencedetect=noise=-36dB:d=0.18","-f","null","-"],capture_output=True,text=True)
 starts=[float(x) for x in re.findall(r"silence_start:\s*([\d.]+)",p.stderr)]
 ends=[float(x) for x in re.findall(r"silence_end:\s*([\d.]+)",p.stderr)]
 return starts,ends

def timeline(l,vo,vd):
 starts,ends=silence_points(vo)
 begin=0.0; finish=vd
 if starts and starts[0]<.05 and ends:
  begin=min(ends[0],1.5)
 if starts and len(starts)>len(ends) and starts[-1]>vd*.7:
  finish=min(vd,starts[-1]+.12)
 pauses=[]
 for a,b in zip(starts,ends):
  if b>begin and a<finish:
   pauses.append((a+b)/2)

 chunks=[]
 for i,group in enumerate(SUBS[l],1):
  for j,ch in enumerate(group,1):
   words=ch.split()
   weight=sum(max(2,len(re.sub(r"[^\w]","",w))) for w in words)
   chunks.append(dict(scene=i,file=str(OV/f"{l}-sub-{i}-{j}.png"),text=ch,weight=weight))
 total=sum(c["weight"] for c in chunks)
 acc=0
 for k,c in enumerate(chunks):
  expected=begin+(finish-begin)*acc/total
  if k:
   candidates=[p for p in pauses if abs(p-expected)<.65 and p>chunks[k-1]["start"]+.45]
   if candidates:
    expected=min(candidates,key=lambda p:abs(p-expected))
  c["start"]=0.0 if k==0 else expected
  acc+=c["weight"]

 custom=REELS/f"timing-{l}.json"
 if custom.exists():
  vals=json.loads(custom.read_text(encoding="utf-8"))
  if not isinstance(vals,list) or len(vals)!=len(chunks):
   raise ValueError(f"{custom.name} must contain {len(chunks)} subtitle start times in seconds")
  vals=[float(v) for v in vals]
  if vals[0]!=0 or any(b<=a for a,b in zip(vals,vals[1:])) or vals[-1]>=vd:
   raise ValueError(f"Invalid subtitle timings in {custom}")
  for c,v in zip(chunks,vals):c["start"]=v

 end=vd+1.0
 end=math.ceil(end*30)/30
 for k,c in enumerate(chunks):
  c["end"]=chunks[k+1]["start"] if k+1<len(chunks) else end
 scenes=[]
 for i in range(1,6):
  cs=[c for c in chunks if c["scene"]==i]
  scenes.append(dict(start=round(cs[0]["start"]*30)/30,end=round(cs[-1]["end"]*30)/30))
 scenes[-1]["end"]=end
 return scenes,chunks,end

def loudness(path):
 p=subprocess.run(["ffmpeg","-hide_banner","-i",str(path),"-af","loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json","-f","null","-"],capture_output=True,text=True)
 if p.returncode:raise RuntimeError(p.stderr[-3000:])
 m=re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}",p.stderr,re.S)
 if not m:raise RuntimeError("Could not measure audio loudness")
 return json.loads(m[-1])

def assemble(l):
 vo=voice_file(l)
 vd=duration(vo)
 scenes,chunks,total=timeline(l,vo,vd)
 stem=f"2027-01-02-reel-aql-{l}"
 out=REELS/f"{stem}.mp4"
 story=REELS/f"{stem}-story.mp4"
 transition=.4

 with tempfile.TemporaryDirectory(prefix=f"aql-{l}-",dir=str(REELS)) as td:
  tmp=Path(td)
  segs=[]
  # Four footage clips for four information scenes; final CTA returns to the first clip.
  for i,sc in enumerate(scenes):
   ci=i if i<4 else 0
   clip=CLIPS[ci]
   length=sc["end"]-sc["start"]+(transition if i<4 else 0)
   length=math.ceil(length*30)/30
   cd=duration(clip)
   speed=max(1.0,length/max(.1,cd-.08))
   seg=tmp/f"seg-{i}.mp4"
   # Extend short footage smoothly rather than introducing an abrupt loop.
   vf=(f"setpts={speed:.6f}*(PTS-STARTPTS),"
       f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,"
       f"crop=1080:1920:(iw-ow)*{CROP_X[ci]}:(ih-oh)/2,"
       "fps=30,eq=contrast=1.04:saturation=.94:brightness=-0.025,"
       f"tpad=stop_mode=clone:stop_duration=1,trim=duration={length:.5f},setpts=PTS-STARTPTS,"
       "setsar=1,format=yuv420p")
   ff(["-i",clip,"-vf",vf,"-t",f"{length:.5f}","-an","-c:v","libx264","-preset","fast","-crf","18","-pix_fmt","yuv420p",seg])
   segs.append(seg)

  inputs=[]
  for s in segs:inputs += ["-i",s]
  filters=[]
  prev="0:v"
  for i in range(1,5):
   label=f"x{i}"
   filters.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={transition}:offset={scenes[i]['start']:.5f}[{label}]")
   prev=label
  bg=tmp/"background.mp4"
  ff(inputs+["-filter_complex",";".join(filters),"-map",f"[{prev}]","-t",f"{total:.5f}","-r","30","-c:v","libx264","-preset","fast","-crf","18","-pix_fmt","yuv420p",bg])

  layers=[]
  for i,sc in enumerate(scenes):
   name=f"{l}-scene-{i+1}" if i<4 else f"{l}-endcard"
   layers.append(dict(file=str(OV/f"{name}.png"),start=sc["start"],end=sc["end"],fade=True))
  for c in chunks:
   layers.append(dict(file=c["file"],start=c["start"],end=min(c["end"],vd+.25),fade=False))
  layers.append(dict(file=str(OV/"brand-mark.png"),start=0,end=total,fade=False))

  inputs=["-i",bg]
  filters=[]
  prev="0:v"
  for k,la in enumerate(layers,1):
   st,en=la["start"],la["end"]
   ln=max(.04,en-st)
   inputs += ["-loop","1","-framerate","30","-t",f"{ln:.5f}","-i",la["file"]]
   f=f"[{k}:v]format=rgba"
   if la["fade"]:
    if k>1:f+=",fade=t=in:st=0:d=0.22:alpha=1"
   f+=f",setpts=PTS-STARTPTS+{st:.5f}/TB[o{k}]"
   filters.append(f)
   filters.append(f"[{prev}][o{k}]overlay=0:0:eof_action=pass:repeatlast=0:enable='gte(t,{st:.5f})*lt(t,{en:.5f})'[v{k}]")
   prev=f"v{k}"
  video=tmp/"video.mp4"
  filters.append(f"[{prev}]format=yuv420p[vout]")
  ff(inputs+["-filter_complex",";".join(filters),"-map","[vout]","-t",f"{total:.5f}","-r","30","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p",video])

  mix=tmp/"mix.wav"
  af=(
   f"[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2:LRA=11,aresample=48000,apad,atrim=0:{total:.5f},asplit=2[vo][sc];"
   f"[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{total:.5f},asetpts=PTS-STARTPTS,"
   f"loudnorm=I=-25:TP=-5:LRA=11,aresample=48000,afade=t=in:st=0:d=0.5,afade=t=out:st={total-1.2:.5f}:d=1.2[m];"
   "[m][sc]sidechaincompress=threshold=0.025:ratio=6:attack=25:release=350:makeup=1[duck];"
   "[vo][duck]amix=inputs=2:duration=first:normalize=0:dropout_transition=0[a]"
  )
  ff(["-i",vo,"-stream_loop","-1","-i",MUSIC,"-filter_complex",af,"-map","[a]","-t",f"{total:.5f}","-ar","48000","-c:a","pcm_s16le",mix])
  m=loudness(mix)
  norm=(f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
        f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
  audio=tmp/"audio.wav"
  ff(["-i",mix,"-af",norm+",aresample=44100","-ar","44100","-ac","2","-c:a","pcm_s16le",audio])
  ff(["-i",video,"-i",audio,"-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","192k","-ar","44100","-t",f"{total:.5f}","-movflags","+faststart",out])

  # Verify encoded audio because AAC can introduce inter-sample peaks.
  for _ in range(2):
   measured=loudness(out)
   li=float(measured["input_i"]); tp=float(measured["input_tp"])
   if abs(li+14)<=.6 and tp<-1.0:break
   gain=-14-li
   fixed=tmp/"fixed.wav"
   ff(["-i",audio,"-af",f"volume={gain:.3f}dB,aresample=176400,alimiter=limit=0.79:level=false:attack=5:release=50,aresample=44100","-ar","44100","-c:a","pcm_s16le",fixed])
   fixed.replace(audio)
   remux=tmp/"remux.mp4"
   ff(["-i",video,"-i",audio,"-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","192k","-ar","44100","-t",f"{total:.5f}","-movflags","+faststart",remux])
   remux.replace(out)

  ff(["-i",out,"-map","0:v:0","-map","0:a:0","-c:v","libx264","-preset","medium","-profile:v","high",
      "-b:v","5M","-minrate","5M","-maxrate","5M","-bufsize","10M","-x264-params","nal-hrd=cbr",
      "-pix_fmt","yuv420p","-r","30","-c:a","copy","-movflags","+faststart",story])
  make_cover(l)
  final=loudness(out)
  (REELS/f"timeline-{l}.json").write_text(json.dumps(dict(voice=vo.name,duration=total,scenes=scenes,subtitles=chunks,loudness=final),ensure_ascii=False,indent=2),encoding="utf-8")
  if float(final["input_tp"])>=-1:
   raise RuntimeError(f"True peak exceeds limit: {final}")
  print(f"Built {out.name}, {story.name}; {total:.2f}s; {final['input_i']} LUFS; {final['input_tp']} dBTP")

def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--overlays-only",action="store_true")
 ap.add_argument("--lang",choices=["fa","en"])
 ap.add_argument("--reuse-overlays",action="store_true")
 args=ap.parse_args()
 if not args.reuse_overlays:render_overlays()
 if not args.overlays_only:
  langs=[args.lang] if args.lang else ["fa","en"]
  for l in langs:voice_file(l)
  for l in langs:assemble(l)

if __name__=="__main__":
 main()
