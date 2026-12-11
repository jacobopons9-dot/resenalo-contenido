"""Plantilla de carruseles Reseñalo Agency (estilo reseñalo.eu) -> PNG 1080x1350.
Uso: PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 tools/render.py posts/001.json img/001
Marcado de texto: [palabra] = caja azul destacada · *palabra* = serif cursiva azul cielo · \n = salto
"""
import json, sys, os, html, asyncio, re
from playwright.async_api import async_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = f"file://{ROOT}/node_modules/@fontsource"

def ff(fam, file, w, style="normal"):
    return f"@font-face{{font-family:{fam};font-weight:{w};font-style:{style};src:url({F}/{file})}}"

CSS = "".join([
    ff("U", "unbounded/files/unbounded-latin-500-normal.woff2", 500),
    ff("U", "unbounded/files/unbounded-latin-700-normal.woff2", 700),
    ff("U", "unbounded/files/unbounded-latin-800-normal.woff2", 800),
    ff("I", "inter/files/inter-latin-400-normal.woff2", 400),
    ff("I", "inter/files/inter-latin-600-normal.woff2", 600),
    ff("I", "inter/files/inter-latin-700-normal.woff2", 700),
    ff("S", "instrument-serif/files/instrument-serif-latin-400-italic.woff2", 400, "italic"),
]) + """
*{margin:0;padding:0;box-sizing:border-box}
:root{--bg:#05080F;--bg2:#08101F;--surface:#0C1322;--surface2:#13203D;--line:rgba(255,255,255,.08);--line2:rgba(255,255,255,.14);
--text:#EEF3FF;--soft:#C3D0EA;--muted:#A9B7D3;--accent:#2E6BFF;--accent2:#5C8DFF;--sky:#8DB8FF;--star:#FFC83D;--wa:#1FAF5A}
body{width:1080px;height:1350px;font-family:I;overflow:hidden;background:var(--bg)}
.s{position:relative;width:1080px;height:1350px;padding:120px 104px 150px;display:flex;flex-direction:column;color:var(--text);overflow:hidden;background:var(--bg)}
.s:before{content:"";position:absolute;inset:0;background:
 radial-gradient(900px 520px at 50% 108%,rgba(46,107,255,.42),transparent 70%),
 repeating-linear-gradient(90deg,transparent 0 46px,rgba(255,255,255,.028) 46px 92px);
 -webkit-mask:linear-gradient(180deg,transparent,#000 30%,#000);pointer-events:none}
.s.surface{background:var(--bg2)} .s.surface:before{background:radial-gradient(700px 500px at 100% 0%,rgba(46,107,255,.22),transparent 70%)}
.s.blue{background:var(--accent)} .s.blue:before{background:repeating-linear-gradient(90deg,transparent 0 46px,rgba(255,255,255,.06) 46px 92px)}
.s>*{position:relative}
.top{display:flex;justify-content:space-between;align-items:center}
.pill{display:inline-flex;align-items:center;gap:14px;padding:14px 24px;border:1px solid var(--line2);border-radius:999px;background:rgba(12,19,34,.72);font-size:24px;font-weight:600;color:var(--soft)}
.pill:before{content:"";width:12px;height:12px;border-radius:50%;background:var(--wa);box-shadow:0 0 0 5px rgba(31,175,90,.18)}
.blue .pill{background:rgba(255,255,255,.12);border-color:rgba(255,255,255,.3);color:#fff}
.count{font-family:U;font-weight:500;font-size:22px;color:var(--muted);letter-spacing:.04em}
.blue .count{color:rgba(255,255,255,.8)}
.body{flex:1;display:flex;flex-direction:column;justify-content:center}
.kicker{font-family:U;font-weight:700;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:var(--star);margin-bottom:34px}
h1{font-family:U;font-weight:700;font-size:86px;line-height:1.08;letter-spacing:-.025em}
h2{font-family:U;font-weight:700;font-size:66px;line-height:1.12;letter-spacing:-.02em}
mark{background:var(--accent);color:#fff;padding:2px 20px 8px;border-radius:14px;display:inline-block;transform:rotate(-2deg);box-shadow:0 18px 40px rgba(46,107,255,.35)}
.blue mark{background:#fff;color:var(--accent)}
em{font-family:S;font-style:italic;font-weight:400;color:var(--sky);font-size:1.08em;letter-spacing:0}
.blue em{color:var(--star)}
p{font-size:38px;line-height:1.4;margin-top:40px;color:var(--soft);max-width:860px}
p b{color:var(--text);font-weight:700}
.blue p{color:rgba(255,255,255,.9)}
.list{margin-top:48px;display:flex;flex-direction:column;gap:20px}
.list div{display:flex;gap:26px;align-items:center;padding:26px 30px;border:1px solid var(--line2);border-radius:26px;background:rgba(12,19,34,.8);font-size:34px;font-weight:600;line-height:1.25}
.list i{flex:none;display:grid;place-items:center;width:58px;height:58px;border-radius:16px;background:var(--accent);font-style:normal;font-family:U;font-weight:700;font-size:26px;color:#fff}
.list.x i{background:rgba(255,90,90,.16);color:#FF8A8A}
.list.ok i{background:rgba(31,175,90,.18);color:#5EE08F}
.price{margin-top:48px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.price div{padding:30px;border:1px solid var(--line2);border-radius:26px;background:rgba(12,19,34,.8)}
.price div.hl{border-color:var(--accent);background:linear-gradient(180deg,rgba(46,107,255,.22),rgba(12,19,34,.85))}
.price small{display:block;font-family:U;font-weight:500;font-size:22px;color:var(--muted);letter-spacing:.06em;text-transform:uppercase}
.price strong{display:block;font-family:U;font-weight:700;font-size:50px;margin:14px 0 10px}
.price span{font-size:25px;line-height:1.35;color:var(--soft)}
.note{margin-top:28px;font-size:24px;color:var(--muted)}
.big{font-family:U;font-weight:800;font-size:230px;line-height:.9;letter-spacing:-.04em;color:var(--accent2)}
.btn{align-self:flex-start;margin-top:56px;display:inline-flex;gap:14px;align-items:center;background:var(--accent);color:#fff;font-family:U;font-weight:700;font-size:30px;letter-spacing:.04em;text-transform:uppercase;padding:30px 44px;border-radius:999px;box-shadow:0 20px 50px rgba(46,107,255,.45)}
.blue .btn{background:#fff;color:var(--accent);box-shadow:none}
.btn.wa{background:var(--wa);box-shadow:0 20px 50px rgba(31,175,90,.35)}
.blue .btn.wa{background:#fff;color:#128A45;box-shadow:none}
.browser{margin-top:52px;border-radius:24px;overflow:hidden;border:1px solid var(--line2);background:var(--surface);box-shadow:0 40px 80px rgba(0,0,0,.45)}
.browser .bar{display:flex;gap:10px;align-items:center;padding:18px 22px;border-bottom:1px solid var(--line)}
.browser .bar i{width:14px;height:14px;border-radius:50%;background:var(--line2)}
.browser .bar span{margin-left:16px;flex:1;padding:8px 18px;border-radius:999px;background:var(--bg);font-size:20px;color:var(--muted)}
.browser .pg{padding:44px 40px;background:radial-gradient(500px 260px at 50% 120%,rgba(46,107,255,.35),transparent)}
.browser .pg b{display:block;font-family:U;font-weight:700;font-size:40px;line-height:1.15}
.browser .pg small{display:block;margin-top:14px;font-size:22px;color:var(--soft)}
.browser .pg .r{display:flex;gap:14px;margin-top:26px}
.browser .pg .r u{text-decoration:none;padding:14px 22px;border-radius:999px;background:var(--accent);font-family:U;font-size:18px;font-weight:700}
.browser .pg .r u+u{background:var(--wa)}
.plate{align-self:center;margin-top:56px;width:470px;padding:40px;border-radius:30px;background:#fff;color:#0C1322;box-shadow:0 40px 90px rgba(46,107,255,.35);transform:rotate(-3deg)}
.plate .st{color:var(--star);font-size:46px;letter-spacing:8px}
.plate .t{font-family:U;font-weight:700;font-size:36px;line-height:1.15;margin:16px 0 22px}
.plate .w{display:inline-flex;gap:12px;align-items:center;padding:12px 20px;border-radius:999px;background:#0C1322;color:#fff;font-weight:700;font-size:22px}
.foot{position:absolute;left:104px;right:104px;bottom:76px;display:flex;justify-content:space-between;align-items:center}
.logo{display:flex;align-items:center;gap:14px}
.logo .r{position:relative;font-family:U;font-weight:800;font-size:46px;line-height:1;color:var(--text);font-style:italic}
.logo .r:after{content:"★";position:absolute;right:-16px;bottom:-4px;font-size:22px;color:var(--accent2);font-style:normal}
.blue .logo .r:after{color:var(--star)}
.logo .w{margin-left:10px;font-family:U;font-weight:700;font-size:20px;line-height:1.05;letter-spacing:.03em}
.logo .w small{display:block;font-weight:500;color:var(--accent2);letter-spacing:.2em}
.blue .logo .w small{color:#fff;opacity:.8}
.handle{font-family:U;font-weight:500;font-size:22px;color:var(--soft)}
.blue .handle{color:#fff}
.swipe{font-family:U;font-weight:700;font-size:22px;letter-spacing:.06em;text-transform:uppercase;color:var(--text)}
"""

def fmt(t):
    t = html.escape(t)
    t = re.sub(r"\[(.+?)\]", r"<mark>\1</mark>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    return t.replace("\n", "<br>")

def slide(s, i, n):
    k = s.get("kind", "text")
    out = ""
    if s.get("kicker"): out += f'<div class="kicker">{fmt(s["kicker"])}</div>'
    if s.get("big"):
        # cifras largas (p. ej. "1.300 €"): fuente menor para que quepan en una línea
        bst = ' style="font-size:170px;white-space:nowrap"' if len(s["big"]) > 6 else ''
        out += f'<div class="big"{bst}>{fmt(s["big"])}</div>'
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
    if s.get("button"): out += f'<div class="btn{" wa" if s.get("wa") else ""}">{fmt(s["button"])}</div>'
    pill = s.get("pill", "Agencia digital en Tenerife")
    right = '<span class="swipe">Desliza →</span>' if (k == "cover" and n > 1) else '<span class="handle">@resenalo.eu</span>'
    return f"""<div class="s {s.get('theme','')}">
<div class="top"><span class="pill">{fmt(pill)}</span><span class="count">{i:02d}/{n:02d}</span></div>
<div class="body">{out}</div>
<div class="foot"><span class="logo"><span class="r">R</span><span class="w">RESEÑALO<small>AGENCY</small></span></span>{right}</div></div>"""

async def main(src, outdir):
    data = json.load(open(src))
    os.makedirs(outdir, exist_ok=True)
    n = len(data["slides"])
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        tmp = f"{ROOT}/_tmp.html"
        for i, s in enumerate(data["slides"], 1):
            open(tmp, "w").write(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{slide(s, i, n)}</body></html>")
            await pg.goto(f"file://{tmp}", wait_until="networkidle")
            await pg.evaluate("document.fonts.ready")
            # aviso si algo se sale del lienzo
            over = await pg.evaluate("[...document.querySelectorAll('.body *')].some(e=>e.getBoundingClientRect().bottom>1215||e.getBoundingClientRect().right>990)")
            if over: print(f"AVISO: desbordamiento en {src} diapositiva {i}")
            await pg.screenshot(path=f"{outdir}/{i:02d}.jpg", type="jpeg", quality=92)
        await b.close()
    print("ok", src, n)

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2]))
