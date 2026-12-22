"""Reels «gancho»: clip real/IA de 2-3 s que se corta justo antes del desenlace + rótulos secos -> MP4 1080x1920, 30 fps.
Uso: PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 tools/render_gancho.py ganchos/001.json video/g001 [--frames]
JSON: {"service","topic","caption","clip":"clips/x.mp4","in":0.0,"out":2.4,
       "cards":[{"text":"web\\nlenta.","dur":0.7,"theme":"dark|blue|white","small":"línea pequeña","logo":true}]}
El texto se ajusta solo al ancho. El sonido del clip se corta en seco y cada rótulo entra con un golpe grave."""
import json, sys, os, asyncio, subprocess, shutil, wave, struct, math, random
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import CSS as BASE, fmt, ROOT
W, H, FPS, SR = 1080, 1920, 30, 44100
CSS = BASE + """
body{width:1080px;height:1920px}
.g{width:1080px;height:1920px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;background:var(--bg);color:var(--text)}
.g.blue{background:var(--accent);color:#fff}.g.white{background:#EEF3FF;color:#05080F}
.g .t{font-family:U;font-weight:700;letter-spacing:-.04em;line-height:1.06;white-space:pre;transform-origin:center}
.g small{font-size:46px;font-weight:600;margin-top:56px;opacity:.9}
.g .lg{position:absolute;bottom:470px;left:0;right:0;font-family:U;font-weight:700;font-size:34px;letter-spacing:.02em}
"""
FIT = "()=>{const e=document.querySelector('.t');let s=190;do{e.style.fontSize=s+'px';s-=2}while(e.getBoundingClientRect().width>900&&s>50)}"
ENC = ["-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-r",str(FPS),"-video_track_timescale","15360"]
def run(*a): subprocess.run(["ffmpeg","-y","-loglevel","error",*a], check=True)

def hits(times, total, path):
    buf=[0.0]*int(total*SR); rnd=random.Random(1)
    for t in times:
        o=int(t*SR); ph=0
        for i in range(int(.32*SR)):
            if o+i>=len(buf): break
            x=i/SR; ph+=2*math.pi*(48+110*math.exp(-x*38))/SR
            buf[o+i]+=.8*math.sin(ph)*math.exp(-x*13)+.22*rnd.uniform(-1,1)*math.exp(-x*160)
    with wave.open(path,"wb") as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h",int(max(-1,min(1,v))*30000)) for v in buf))

async def main(src,out,frames):
    d=json.load(open(src)); tmp=f"{out}/_parts"; os.makedirs(tmp,exist_ok=True)
    nclip=round((d["out"]-d["in"])*FPS); clip=nclip/FPS; parts=[]
    if not frames:
        run("-ss",str(d["in"]),"-i",f"{ROOT}/{d['clip']}","-frames:v",str(nclip),"-an","-vf",f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1",*ENC,f"{tmp}/00.mp4"); parts.append("00.mp4")
    html=f"{ROOT}/_g.html"; t=clip; times=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":W,"height":H})
        for i,c in enumerate(d["cards"],1):
            extra=(f"<small>{fmt(c['small'])}</small>" if c.get("small") else "")+("<div class=lg>reseñalo</div>" if c.get("logo") else "")
            open(html,"w").write(f"<html><meta charset=utf-8><style>{CSS}</style><body><div class='g {c.get('theme','dark')}'><div class=t>{c['text']}</div>{extra}</div></body></html>")
            await pg.goto(f"file://{html}"); await pg.evaluate("document.fonts.ready"); await pg.evaluate(FIT)
            if frames: await pg.screenshot(path=f"{out}/check_{i}.jpg",type="jpeg",quality=80); continue
            n=round(c["dur"]*FPS); pop=[1.09,1.045,1.018,1.006,1.0]
            for f,s in enumerate(pop):
                await pg.evaluate(f"document.querySelector('.t').style.transform='scale({s})'")
                await pg.screenshot(path=f"{tmp}/c{f}.png")
            run("-framerate",str(FPS),"-i",f"{tmp}/c%d.png","-vf",f"tpad=stop_mode=clone:stop_duration={c['dur']+1}","-frames:v",str(n),*ENC,f"{tmp}/{i:02d}.mp4")
            parts.append(f"{i:02d}.mp4"); times.append(t); t+=n/FPS
        await b.close(); os.remove(html)
    if frames: shutil.rmtree(tmp); return
    hits(times,t,f"{tmp}/h.wav"); open(f"{tmp}/l.txt","w").write("".join(f"file '{x}'\n" for x in parts))
    run("-f","concat","-safe","0","-i",f"{tmp}/l.txt","-i",f"{ROOT}/{d['clip']}","-i",f"{tmp}/h.wav","-filter_complex",
        f"[1:a]atrim={d['in']}:{d['in']+clip},asetpts=PTS-STARTPTS,aformat=sample_rates={SR}:channel_layouts=stereo,apad=whole_dur={t}[a];[2:a]aformat=sample_rates={SR}:channel_layouts=stereo[b];[a][b]amix=inputs=2:normalize=0:duration=first,alimiter=limit=.8[m]",
        "-map","0:v","-map","[m]","-c:v","copy","-c:a","aac","-b:a","160k","-t",f"{t:.3f}","-movflags","+faststart",f"{out}/reel.mp4")
    shutil.rmtree(tmp); run("-ss",f"{clip-.15:.2f}","-i",f"{out}/reel.mp4","-frames:v","1","-q:v","2",f"{out}/cover.jpg"); print("ok",f"{t:.2f}s")
asyncio.run(main(sys.argv[1],sys.argv[2],"--frames" in sys.argv))
