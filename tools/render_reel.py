"""Reels animados Reseñalo Agency -> MP4 1080x1920, 30 fps (misma marca que carruseles y stories).
Uso: PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 tools/render_reel.py reels/001.json video/001
     (añade --frames para sacar solo fotogramas de control en video/001/check/, sin vídeo)
Formato del JSON: {"service", "caption", "scenes": [ {...}, ... ]}. Cada escena: "kind", "dur" (segundos) y sus campos.
Escenas:
- hook:   kicker, title (el [texto] entre corchetes salta después), text
- flow:   title, steps: ["...", ...] (3-5)  -> diagrama vertical que se dibuja paso a paso con un punto que lo recorre
- list:   title, list_style x|ok, list: [...] (2-4) -> aparecen uno a uno y se marcan
- versus: title, left {label, items}, right {label, items} -> comparación mal / bien
- big:    big (p. ej. "48 h"), title, text -> cifra grande que entra con golpe
- phone:  title, phone {url, h, cta} -> móvil con web, toque en WhatsApp y se abre el chat
- plate:  title -> placa NFC, el móvil se acerca y aparece la ficha de Google
- cta:    title, text, button, wa (true = botón verde de WhatsApp) -> fondo azul, botón que late
Marcado de texto igual que en render.py: [caja azul] · *cursiva azul cielo* · **negrita**.
Zonas seguras de reels: contenido entre y=250 y y=1480 (abajo van el texto y los botones de Instagram).
Sin música: el audio va mudo; si se sube a mano, Jacobo puede añadir un audio de Instagram.
"""
import json, sys, os, asyncio, subprocess, shutil
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import CSS as BASE, fmt, ROOT

W, H, FPS = 1080, 1920, 30
EASE = "cubic-bezier(.2,.8,.2,1)"

CSS = BASE + """
body{width:1080px;height:1920px}
.s{width:1080px;height:1920px;padding:250px 90px 440px}
.s:before{background:
 radial-gradient(1000px 760px at 50% 108%,rgba(46,107,255,.45),transparent 70%),
 repeating-linear-gradient(90deg,transparent 0 46px,rgba(255,255,255,.028) 46px 92px)}
.s.blue:before{background:repeating-linear-gradient(90deg,transparent 0 46px,rgba(255,255,255,.06) 46px 92px)}
.top{position:absolute;left:90px;right:90px;top:150px}
.foot{position:absolute;bottom:330px;left:90px;right:90px}
.glow{position:absolute;width:900px;height:900px;left:90px;top:500px;border-radius:50%;
 background:radial-gradient(circle,rgba(46,107,255,.28),transparent 65%);animation:drift 9s ease-in-out infinite alternate}
.blue .glow{background:radial-gradient(circle,rgba(255,255,255,.18),transparent 65%)}
h1{font-size:96px} h2{font-size:78px}
p{font-size:42px}
.body{justify-content:center}
@keyframes up{from{opacity:0;transform:translateY(70px)}to{opacity:1;transform:none}}
@keyframes left{from{opacity:0;transform:translateX(-80px)}to{opacity:1;transform:none}}
@keyframes right{from{opacity:0;transform:translateX(80px)}to{opacity:1;transform:none}}
@keyframes pop{0%{opacity:0;transform:scale(.4) rotate(-2deg)}60%{opacity:1;transform:scale(1.12) rotate(-2deg)}100%{opacity:1;transform:scale(1) rotate(-2deg)}}
@keyframes popn{0%{opacity:0;transform:scale(.3)}60%{opacity:1;transform:scale(1.15)}100%{opacity:1;transform:scale(1)}}
@keyframes slam{0%{opacity:0;transform:scale(2.4)}55%{opacity:1;transform:scale(.94)}100%{opacity:1;transform:scale(1)}}
@keyframes draw{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes drawx{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes travel{0%{top:0;opacity:0}15%{opacity:1}85%{opacity:1}100%{top:100%;opacity:0}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.07)}}
@keyframes ring{0%{opacity:.9;transform:scale(.3)}100%{opacity:0;transform:scale(2.2)}}
@keyframes fadeout{to{opacity:0;transform:translateY(-30px)}}
@keyframes fadein{from{opacity:0}to{opacity:1}}
@keyframes drift{from{transform:translate(-80px,-40px)}to{transform:translate(80px,60px)}}
@keyframes strike{from{width:0}to{width:100%}}
@keyframes dim{to{opacity:.45}}
@keyframes lift{from{transform:translateY(260px) rotate(-12deg)}to{transform:translateY(0) rotate(-6deg)}}
/* diagrama */
.flow{margin-top:60px;display:flex;flex-direction:column}
.node{display:flex;align-items:center;gap:30px;padding:30px 34px;border:1px solid var(--line2);border-radius:30px;background:rgba(12,19,34,.9);font-size:40px;font-weight:600;line-height:1.2}
.node i{flex:none;display:grid;place-items:center;width:76px;height:76px;border-radius:22px;background:var(--accent);font-style:normal;font-family:U;font-weight:700;font-size:34px;color:#fff;box-shadow:0 0 0 8px rgba(46,107,255,.18)}
.node.last{border-color:var(--wa);background:linear-gradient(90deg,rgba(31,175,90,.22),rgba(12,19,34,.9))}
.node.last i{background:var(--wa);box-shadow:0 0 0 8px rgba(31,175,90,.2)}
.link{position:relative;height:64px;margin-left:72px;width:6px}
.link b{position:absolute;inset:0;background:linear-gradient(var(--accent2),var(--accent));border-radius:3px;transform-origin:top}
.link u{position:absolute;left:-9px;width:24px;height:24px;border-radius:50%;background:#fff;box-shadow:0 0 24px 8px rgba(141,184,255,.8)}
/* listas */
.list div{font-size:40px;padding:32px 34px}
.list i{width:68px;height:68px;font-size:32px}
/* versus */
.vs{margin-top:60px;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.vs .col{padding:34px 30px;border-radius:30px;border:1px solid var(--line2);background:rgba(12,19,34,.88)}
.vs .col.good{border-color:var(--wa);background:linear-gradient(180deg,rgba(31,175,90,.2),rgba(12,19,34,.9))}
.vs h3{font-family:U;font-weight:700;font-size:30px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:26px;color:#FF8A8A}
.vs .good h3{color:#5EE08F}
.vs .it{position:relative;font-size:33px;font-weight:600;line-height:1.25;padding:18px 0;border-top:1px solid var(--line)}
.vs .bad .it s{position:absolute;left:0;top:50%;height:4px;background:#FF8A8A;border-radius:2px}
/* cifra */
.bignum{font-family:U;font-weight:800;font-size:300px;line-height:.9;letter-spacing:-.05em;color:var(--accent2);text-shadow:0 30px 80px rgba(46,107,255,.45)}
/* móvil */
.phone{margin:56px auto 0;width:470px;height:840px;border-radius:70px;padding:18px;background:#1B2438;box-shadow:0 0 0 2px rgba(255,255,255,.16),0 60px 120px rgba(0,0,0,.6);position:relative}
.scr{position:relative;width:100%;height:100%;border-radius:54px;overflow:hidden;background:linear-gradient(180deg,#0E1830,#05080F)}
.notch{position:absolute;top:16px;left:50%;margin-left:-60px;width:120px;height:34px;border-radius:20px;background:#000;z-index:3}
.url{margin:70px 26px 0;padding:14px 20px;border-radius:999px;background:rgba(255,255,255,.07);font-size:22px;color:var(--muted);text-align:center}
.hero{padding:60px 34px 0}
.hero b{display:block;font-family:U;font-weight:700;font-size:44px;line-height:1.12}
.hero small{display:block;margin-top:18px;font-size:24px;color:var(--soft)}
.ph-img{margin:36px 34px 0;height:180px;border-radius:24px;background:linear-gradient(135deg,rgba(46,107,255,.5),rgba(141,184,255,.15))}
.btns{display:flex;gap:14px;padding:34px 34px 0}
.btns u{position:relative;flex:1;text-align:center;text-decoration:none;padding:22px 0;border-radius:999px;background:var(--accent);font-family:U;font-size:22px;font-weight:700}
.btns u.w{background:var(--wa)}
.tap{position:absolute;left:50%;top:50%;width:110px;height:110px;margin:-55px 0 0 -55px;border-radius:50%;border:5px solid #fff;opacity:0}
.chat{position:absolute;inset:0;background:#0B141A;z-index:2;padding:80px 22px 0;opacity:0}
.chat .hd{display:flex;align-items:center;gap:16px;padding:0 10px 24px;border-bottom:1px solid rgba(255,255,255,.08);font-weight:700;font-size:26px}
.chat .hd i{width:54px;height:54px;border-radius:50%;background:var(--accent);display:grid;place-items:center;font-style:normal;font-family:U;font-size:22px}
.bub{margin-top:30px;margin-left:auto;max-width:330px;padding:20px 24px;border-radius:26px 26px 6px 26px;background:#005C4B;font-size:26px;line-height:1.3}
.bub.in{margin-left:0;border-radius:26px 26px 26px 6px;background:#202C33}
/* placa NFC */
.nfc{position:relative;margin:70px auto 0;width:820px;height:760px}
.nfc .plate{position:absolute;left:40px;top:120px;width:480px;margin:0;transform:rotate(-3deg)}
.nfc .mob{position:absolute;right:20px;top:40px;width:330px;height:620px;border-radius:52px;padding:14px;background:#1B2438;box-shadow:0 0 0 2px rgba(255,255,255,.16),0 50px 100px rgba(0,0,0,.6)}
.nfc .mob .scr{border-radius:40px;background:#fff;color:#202124;padding:70px 24px 0}
.gname{font-family:U;font-weight:700;font-size:28px}
.gstars{margin-top:12px;font-size:34px;color:#FBBC04;letter-spacing:4px}
.gbtn{margin-top:30px;padding:18px;border-radius:999px;background:#1A73E8;color:#fff;text-align:center;font-weight:700;font-size:24px}
.wave{position:absolute;left:470px;top:300px;width:120px;height:120px;border-radius:50%;border:5px solid var(--sky);opacity:0}
/* cta */
.btn{font-size:34px;padding:34px 56px}
"""

def A(name, delay, dur, ease=EASE, extra="both"):
    return f"animation:{name} {dur}s {ease} {delay:.2f}s {extra}"

def title(s, d=0.15, tag="h2"):
    if not s.get("title"): return ""
    t = fmt(s["title"]).replace("<mark>", f'<mark style="{A("pop", d+0.45, .55)}">')
    return f'<{tag} style="{A("up", d, .6)}">{t}</{tag}>'

def scene_body(s):
    k = s.get("kind", "hook"); out = ""; d = 0.15
    if s.get("kicker"):
        out += f'<div class="kicker" style="{A("left", 0.05, .5)}">{fmt(s["kicker"])}</div>'
    if k == "hook":
        out += title(s, d, "h1")
        if s.get("text"): out += f'<p style="{A("up", 1.0, .6)}">{fmt(s["text"])}</p>'
    elif k == "flow":
        out += title(s, d)
        steps = s["steps"]; t = 0.7; step = (s["dur"] - 1.6) / len(steps)
        out += '<div class="flow">'
        for j, x in enumerate(steps):
            last = " last" if j == len(steps) - 1 else ""
            out += f'<div class="node{last}" style="{A("right", t, .5)}"><i style="{A("popn", t+.1, .5)}">{j+1}</i><span>{fmt(x)}</span></div>'
            if j < len(steps) - 1:
                out += f'<div class="link"><b style="{A("draw", t+.45, .4)}"></b><u style="{A("travel", t+.5, .6, "linear")}"></u></div>'
            t += step
        out += '</div>'
    elif k == "list":
        out += title(s, d)
        cls = s.get("list_style", "ok"); mark = {"x": "✕", "ok": "✓"}.get(cls, "")
        t = 0.8; step = min(0.75, (s["dur"] - 1.8) / len(s["list"]))
        out += f'<div class="list {cls}">'
        for j, x in enumerate(s["list"]):
            out += f'<div style="{A("right", t, .5)}"><i style="{A("popn", t+.25, .45)}">{mark or j+1}</i><span>{fmt(x)}</span></div>'
            t += step
        out += '</div>'
    elif k == "versus":
        out += title(s, d)
        L, R = s["left"], s["right"]; n = max(len(L["items"]), len(R["items"]))
        t0 = 0.8; t1 = t0 + 0.35 * n + 0.6
        bad = "".join(f'<div class="it" style="{A("up", t0+.35*j, .45)}">{fmt(x)}<s style="{A("strike", t1+.25*j, .35)}"></s></div>' for j, x in enumerate(L["items"]))
        good = "".join(f'<div class="it" style="{A("up", t1+.6+.35*j, .45)}">{fmt(x)}</div>' for j, x in enumerate(R["items"]))
        out += f'<div class="vs"><div class="col bad" style="animation:left .5s {EASE} .6s both, dim .5s ease {t1+.9:.2f}s forwards"><h3>✕ {fmt(L["label"])}</h3>{bad}</div>'
        out += f'<div class="col good" style="{A("right", t1+.4, .5)}"><h3>✓ {fmt(R["label"])}</h3>{good}</div></div>'
    elif k == "big":
        out += f'<div class="bignum" style="{A("slam", .2, .6)}">{fmt(s["big"])}</div>'
        out += title(s, .9)
        if s.get("text"): out += f'<p style="{A("up", 1.4, .6)}">{fmt(s["text"])}</p>'
    elif k == "phone":
        out += title(s, d)
        p = s.get("phone", {}); tap = 1.9
        out += f'''<div class="phone" style="{A("up", .5, .8)}"><div class="notch"></div><div class="scr">
<div class="url">{fmt(p.get("url","tunegocio.com"))}</div>
<div class="hero"><b>{fmt(p.get("h","Tu negocio, a un clic"))}</b><small>{fmt(p.get("sub","Reserva o escríbenos en segundos"))}</small></div>
<div class="ph-img"></div>
<div class="btns"><u>{fmt(p.get("cta","Reservar"))}</u><u class="w" style="animation:pulse .5s ease {tap-.6:.2f}s 2">WhatsApp<span class="tap" style="{A("ring", tap, .7, "ease-out", "none")}"></span></u></div>
<div class="chat" style="{A("fadein", tap+.55, .35)}"><div class="hd"><i>R</i>Tu negocio</div>
<div class="bub" style="{A("up", tap+1.0, .45)}">Hola, quería información</div>
<div class="bub in" style="{A("up", tap+1.7, .45)}">¡Hola! Cuéntame</div></div>
</div></div>'''
    elif k == "plate":
        out += title(s, d)
        out += f'''<div class="nfc"><div class="plate" style="{A("left", .5, .6)}"><div class="st">★★★★★</div><div class="t">¿Te ha gustado?<br>Déjanos tu reseña</div><div class="w">((•)) Acerca tu móvil</div></div>
<div class="wave" style="{A("ring", 1.7, .8, "ease-out", "none")}"></div><div class="wave" style="{A("ring", 2.0, .8, "ease-out", "none")}"></div>
<div class="mob" style="{A("lift", .6, 1.0)}"><div class="scr"><div style="{A("fadein", 2.2, .4)}">
<div class="gname">Tu negocio</div><div class="gstars">★★★★★</div><div class="gbtn">Escribir una reseña</div></div></div></div></div>'''
    elif k == "cta":
        out += title(s, d)
        if s.get("text"): out += f'<p style="{A("up", .6, .6)}">{fmt(s["text"])}</p>'
        if s.get("button"):
            out += f'<div style="{A("popn", 1.1, .55)};align-self:flex-start"><div class="btn{" wa" if s.get("wa") else ""}" style="margin-top:56px;animation:pulse 1.2s ease 1.8s infinite">{fmt(s["button"])}</div></div>'
    return out

def scene_html(s, last):
    exit_ = "" if last else f";animation:fadeout .3s ease-in {s['dur']-.3:.2f}s forwards"
    return f"""<div class="s {s.get('theme','')}"><div class="glow"></div>
<div class="top"><span class="pill">{fmt(s.get('pill','Agencia digital en Tenerife'))}</span><span class="handle">@resenalo.eu</span></div>
<div class="body" style="position:relative{exit_}">{scene_body(s)}</div>
<div class="foot"><span class="logo"><span class="r">R</span><span class="w">RESEÑALO<small>AGENCY</small></span></span></div></div>"""

SEEK = "t=>{for(const a of document.getAnimations()){a.pause();a.currentTime=t}}"

async def main(src, outdir, frames_only=False):
    data = json.load(open(src))
    scenes = data["scenes"]
    os.makedirs(outdir, exist_ok=True)
    tmpdir = f"{outdir}/_parts"; os.makedirs(tmpdir, exist_ok=True)
    parts = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": W, "height": H})
        tmp = f"{ROOT}/_reel.html"
        for i, s in enumerate(scenes, 1):
            last = i == len(scenes)
            open(tmp, "w").write(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{scene_html(s, last)}</body></html>")
            await pg.goto(f"file://{tmp}", wait_until="networkidle")
            await pg.evaluate("document.fonts.ready")
            await pg.evaluate(f"({SEEK})({int(s['dur']*1000)-400})")
            over = await pg.evaluate("[...document.querySelectorAll('.body *')].some(e=>{const r=e.getBoundingClientRect();return r.bottom>1490||r.right>1000||r.top<240})")
            if over: print(f"AVISO: desbordamiento en {src} escena {i}")
            if frames_only:
                os.makedirs(f"{outdir}/check", exist_ok=True)
                for t in (0.6, s["dur"] * 0.55, s["dur"] - 0.35):
                    await pg.evaluate(f"({SEEK})({int(t*1000)})")
                    await pg.screenshot(path=f"{outdir}/check/{i:02d}_{t:04.1f}.jpg", type="jpeg", quality=80)
                continue
            n = round(s["dur"] * FPS)
            part = f"{tmpdir}/{i:02d}.tmp.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), part], stdin=subprocess.PIPE)
            for f in range(n):
                await pg.evaluate(f"({SEEK})({f*1000/FPS:.1f})")
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            if ff.wait() != 0: sys.exit(f"ffmpeg falló en la escena {i}")
            os.rename(part, part.replace(".tmp", "")); parts.append(part.replace(".tmp", ""))
        await b.close()
        os.remove(tmp)
    if frames_only:
        print("ok fotogramas", src); return
    lst = f"{tmpdir}/list.txt"
    open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in parts))
    out = f"{outdir}/reel.mp4"
    # concatenar y añadir pista de audio muda (Instagram la prefiere)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-c:v", "copy", "-c:a", "aac", "-shortest",
                    "-movflags", "+faststart", out + ".tmp.mp4"], check=True)
    os.rename(out + ".tmp.mp4", out)
    shutil.rmtree(tmpdir)
    # portada: último fotograma de la primera escena
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(scenes[0]["dur"] - 0.5), "-i", out, "-frames:v", "1", "-q:v", "2", f"{outdir}/cover.jpg"], check=True)
    print("ok", src, f"{sum(s['dur'] for s in scenes):.1f}s")

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2], "--frames" in sys.argv))
