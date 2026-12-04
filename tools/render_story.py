"""Stories de Instagram Reseñalo Agency -> JPG 1080x1920 (mismo estilo que los carruseles).
Uso: PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 tools/render_story.py stories/2026-12-04.json img/stories/2026-12-04
Formato del JSON: {"date": "...", "stories": [ {campos de diapositiva de render.py + "sticker": "..."} ]}
- Mismas herramientas que render.py: title, text, kicker, list (+list_style), prices, big, note, kind browser|plate, button, wa, theme.
- "sticker": deja un hueco vacío para el sticker que se pone a mano en Instagram (encuesta, pregunta, enlace…).
  El texto NO se pinta: es la instrucción para Jacobo.
Zonas seguras: nada importante en los 250 px de arriba ni en los 330 px de abajo (ahí van los controles de Instagram).
"""
import json, sys, os, asyncio
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import CSS as BASE, fmt, ROOT

CSS = BASE + """
body{width:1080px;height:1920px}
.s{width:1080px;height:1920px;padding:250px 96px 330px}
.s:before{background:
 radial-gradient(1000px 700px at 50% 112%,rgba(46,107,255,.42),transparent 70%),
 repeating-linear-gradient(90deg,transparent 0 46px,rgba(255,255,255,.028) 46px 92px)}
.s.blue:before{background:repeating-linear-gradient(90deg,transparent 0 46px,rgba(255,255,255,.06) 46px 92px)}
.top{position:absolute;left:96px;right:96px;top:170px}
h1{font-size:92px} h2{font-size:76px}
p{font-size:42px}
.list div{font-size:38px;padding:30px 32px}
.slot{margin-top:56px;height:300px}
.foot{bottom:250px;left:96px;right:96px}
"""

def story(s):
    k = s.get("kind", "text")
    out = ""
    if s.get("kicker"): out += f'<div class="kicker">{fmt(s["kicker"])}</div>'
    if s.get("big"): out += f'<div class="big">{fmt(s["big"])}</div>'
    if s.get("title"):
        tag = "h1" if k == "cover" else "h2"
        out += f"<{tag}>{fmt(s['title'])}</{tag}>"
    if s.get("text"): out += f"<p>{fmt(s['text'])}</p>"
    if s.get("list"):
        cls = s.get("list_style", "")
        mark = {"x": "✕", "ok": "✓"}.get(cls)
        out += f'<div class="list {cls}">' + "".join(
            f"<div><i>{mark or j+1}</i><span>{fmt(x)}</span></div>" for j, x in enumerate(s["list"])) + "</div>"
    if s.get("prices"):
        out += '<div class="price">' + "".join(
            f'<div class="{"hl" if p.get("hl") else ""}"><small>{fmt(p["name"])}</small><strong>{fmt(p["price"])}</strong><span>{fmt(p["desc"])}</span></div>'
            for p in s["prices"]) + "</div>"
    if s.get("note"): out += f'<div class="note">{fmt(s["note"])}</div>'
    if k == "browser":
        b = s.get("browser", {})
        out += f'<div class="browser"><div class="bar"><i></i><i></i><i></i><span>{fmt(b.get("url","tunegocio.com"))}</span></div><div class="pg"><b>{fmt(b.get("h","Tu negocio, a un clic"))}</b><small>{fmt(b.get("sub",""))}</small><div class="r"><u>{fmt(b.get("cta","Reservar"))}</u><u>WhatsApp</u></div></div></div>'
    if k == "plate":
        out += '<div class="plate"><div class="st">★★★★★</div><div class="t">¿Te ha gustado?<br>Déjanos tu reseña</div><div class="w">((•)) Acerca tu móvil</div></div>'
    if s.get("sticker"): out += '<div class="slot"></div>'
    if s.get("button"): out += f'<div class="btn{" wa" if s.get("wa") else ""}">{fmt(s["button"])}</div>'
    pill = s.get("pill", "Agencia digital en Tenerife")
    return f"""<div class="s {s.get('theme','')}">
<div class="top"><span class="pill">{fmt(pill)}</span><span class="handle">@resenalo.eu</span></div>
<div class="body">{out}</div>
<div class="foot"><span class="logo"><span class="r">R</span><span class="w">RESEÑALO<small>AGENCY</small></span></span></div></div>"""

async def main(src, outdir):
    data = json.load(open(src))
    os.makedirs(outdir, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        tmp = f"{ROOT}/_tmp.html"
        for i, s in enumerate(data["stories"], 1):
            open(tmp, "w").write(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{story(s)}</body></html>")
            await pg.goto(f"file://{tmp}", wait_until="networkidle")
            await pg.evaluate("document.fonts.ready")
            over = await pg.evaluate("[...document.querySelectorAll('.body *')].some(e=>{const r=e.getBoundingClientRect();return r.top<250||r.bottom>1560||r.right>990})")
            if over: print(f"AVISO: desbordamiento o fuera de zona segura en {src} story {i}")
            await pg.screenshot(path=f"{outdir}/{i:02d}.jpg", type="jpeg", quality=92)
        await b.close()
        os.remove(tmp)
    print("ok", src, len(data["stories"]))

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2]))
