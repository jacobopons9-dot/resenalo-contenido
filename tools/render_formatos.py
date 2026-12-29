"""Carruseles por formatos (1080x1350): cada publicación es un objeto del día a día de un negocio.
Uso: PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 tools/render_formatos.py ARCHIVO.json CARPETA
JSON: {"format":"chat|comanda|visor|resena|notas|cartel","slides":[...]}. Con --story sale a 1080x1920. Falla si no cargan las tipografías."""
import json,sys,os,asyncio
from playwright.async_api import async_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));F=f"file://{R}/node_modules/@fontsource"
ff=lambda n,f,w:f"@font-face{{font-family:{n};font-weight:{w};src:url({F}/{f}.woff2)}}"
CSS="".join([ff("U","unbounded/files/unbounded-latin-700-normal",700),ff("I","inter/files/inter-latin-400-normal",400),ff("I","inter/files/inter-latin-600-normal",600),ff("I","inter/files/inter-latin-700-normal",700),ff("C","caveat/files/caveat-latin-700-normal",700),ff("P","courier-prime/files/courier-prime-latin-400-normal",400),ff("P","courier-prime/files/courier-prime-latin-700-normal",700)])+"""
*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:I;color:#0A1230}
h1{font:700 78px/1.08 U;letter-spacing:-.04em;text-wrap:balance}
.f{position:absolute;left:72px;bottom:56px;font:700 30px U;letter-spacing:-.03em}
.btn{display:inline-block;font:700 40px U;letter-spacing:-.03em;padding:34px 48px;border-radius:22px;background:#0A1230;color:#fff}
/* chat */
.chat{background:#CFE0FF;display:flex;flex-direction:column}
.bar{height:150px;background:#2E6BFF;color:#fff;display:flex;align-items:center;gap:28px;padding:0 60px;font-size:40px;font-weight:700}
.bar i{width:88px;height:88px;border-radius:50%;background:#FFC83D;display:grid;place-items:center;font:700 38px U;color:#0A1230}.bar small{display:block;font-weight:400;font-size:28px;opacity:.85}
.chat .hd{padding:64px 60px 10px}.ms{padding:36px 60px;display:flex;flex-direction:column;gap:26px;flex:1}
.day{align-self:center;background:#fff9;border-radius:14px;padding:12px 26px;font-size:28px;font-weight:600;color:#33457a}
.b{max-width:800px;padding:30px 36px 24px;border-radius:12px 40px 40px 40px;background:#fff;font-size:48px;line-height:1.24}
.b.o{align-self:flex-end;background:#FFC83D;border-radius:40px 12px 40px 40px}.b small{display:block;text-align:right;font-size:26px;opacity:.6;margin-top:8px}
.inp{margin:0 60px 130px;background:#fff;border-radius:60px;padding:34px 44px;font-size:38px;color:#7a86a8;display:flex;justify-content:space-between}
.inp b{width:5px;height:46px;background:#2E6BFF}
.chat h1{font-size:86px}.ms{justify-content:flex-end;padding-bottom:140px}.ms.in{padding-bottom:36px}.b{font-size:54px;max-width:860px}
/* comanda */
.com{background:#FFC83D}.pap{position:absolute;left:110px;right:110px;top:70px;bottom:150px;background:#fff;padding:70px 64px;transform:rotate(-1.6deg);box-shadow:0 30px 0 -10px #d99c14;
 clip-path:polygon(0 0,100% 0,100% 98%,97% 100%,94% 98%,91% 100%,88% 98%,85% 100%,82% 98%,79% 100%,76% 98%,73% 100%,70% 98%,67% 100%,64% 98%,61% 100%,58% 98%,55% 100%,52% 98%,49% 100%,46% 98%,43% 100%,40% 98%,37% 100%,34% 98%,31% 100%,28% 98%,25% 100%,22% 98%,19% 100%,16% 98%,13% 100%,10% 98%,7% 100%,4% 98%,0 100%)}
.pt{font:700 40px P;display:flex;justify-content:space-between;border-bottom:4px dashed #0A1230;padding-bottom:26px;margin-bottom:44px}
.hand{font:700 150px/0.92 C;color:#1D4FD8}.li{font:700 78px/1.05 C;color:#1D4FD8;display:flex;gap:28px;padding:20px 0;border-bottom:3px solid #dfe5f4}.li b{font:700 46px P;color:#0A1230;padding-top:14px}
.pn{font:400 40px/1.4 P;margin-top:44px}.tot{font:700 46px P;display:flex;justify-content:space-between;padding:20px 0}
.circ{border:7px solid #E5402F;border-radius:50%/60%;padding:0 34px 8px;margin:-6px -34px;transform:rotate(-2deg);display:inline-block}
.hand.xl{font-size:188px;line-height:.86;margin-top:70px}.li{font-size:88px;padding:26px 0}.pn{font-size:46px}.tot{font-size:52px}
/* visor */
.vis{background:#8FB4FF}.vis svg{position:absolute;inset:0}.k{position:absolute;width:110px;height:110px;border:9px solid #fff}
.rec{position:absolute;top:92px;left:0;right:0;text-align:center;font:700 40px P;color:#fff}.rec i{display:inline-block;width:30px;height:30px;border-radius:50%;background:#FF3B30;margin-right:18px}
.cap{position:absolute;left:0;right:0;bottom:0;background:#0A1230;color:#fff;padding:54px 72px 130px}.cap p{font-size:42px;line-height:1.35;margin-top:22px;color:#cdd9f7}.vis .f,.res .f{color:#fff}.cap h1{font-size:66px}
/* reseña */
.res{background:#2E6BFF;color:#fff;padding:84px 72px}.card{background:#fff;color:#0A1230;border-radius:28px;padding:50px 52px;margin-top:56px}
.who{display:flex;align-items:center;gap:26px;font-size:40px;font-weight:700}.who i{width:92px;height:92px;border-radius:50%;background:#0A1230;color:#fff;display:grid;place-items:center;font:700 40px U}
.st{font-size:66px;letter-spacing:6px;color:#FFC83D;margin:22px 0 10px;line-height:1}.st u{color:#d5dcec;text-decoration:none}.card p{font-size:46px;line-height:1.32}
.rp{border-left:9px solid #2E6BFF;margin-top:38px;padding:6px 0 6px 34px;font-size:42px;line-height:1.34}.rp b{display:block;font-size:32px;color:#5a678c;margin-bottom:10px}.bad{text-decoration:line-through;text-decoration-color:#E5402F;text-decoration-thickness:7px}
.res{display:flex;flex-direction:column;justify-content:center;padding-bottom:150px}.res h1{font-size:92px}.card p{font-size:54px}.rp{font-size:50px}.res .btn{align-self:flex-start;background:#FFC83D;color:#0A1230;margin-top:56px}.res .big{font-size:46px;line-height:1.38;margin-top:40px}

/* chat de noche */
.noche{background:#17245A}.noche h1{color:#fff}.noche .bar{background:#0A1230}.noche .f{color:#fff}.noche .day{background:#ffffff26;color:#fff}
/* notas */
.not{background:#0E7C4A;color:#fff}.not h1{position:absolute;left:72px;top:96px;right:72px;font-size:90px}
.n{position:absolute;padding:44px 40px;font:700 76px/.98 C;color:#0A1230;background:#FFD84D;box-shadow:0 18px 0 -8px #085a35}.n.a{background:#A9C8FF}.n.r{background:#FF9C86}.n.w{background:#fff}.n s{text-decoration-color:#E5402F;text-decoration-thickness:8px}.n b{color:#1D4FD8}
/* cartel */
.cart{background:#BFD4FF}.hoja{position:absolute;left:60px;right:60px;top:-20px;bottom:-20px;border:44px solid #0A1230;background:#DDE8FF}
.cart svg{position:absolute;left:0;top:0}.sg{position:absolute;left:170px;width:740px;top:300px;height:400px;border-radius:34px;display:grid;place-items:center;text-align:center;font:700 96px/1.04 U;letter-spacing:-.045em;color:#fff;transform:rotate(-3deg);box-shadow:0 22px 0 -6px #0A123033;padding:30px}
.ct{position:absolute;left:150px;right:150px;top:790px}.ct h1{font-size:66px}.ct p{font-size:44px;line-height:1.34;margin-top:26px}.cart .f{left:150px}.cart .btn{margin-top:36px}
.hu{padding:0 72px;display:flex;flex-direction:column}.hu h1{font-size:104px}.hu p{font-size:52px;line-height:1.35;margin-top:40px}
"""
SC={
"banco":'<rect width="1080" height="1350" fill="#c9cfdd"/><g id="p"><path d="M330 1010q0-330 210-330t210 330z" fill="#8f98ad"/><circle cx="540" cy="520" r="150" fill="#e3e7f0"/><path d="M385 520q-10-190 155-190t155 190q-60-110-155-110t-155 110" fill="#767f95"/><path d="M380 500q0-190 160-190t160 190" stroke="#4d566c" stroke-width="20" fill="none"/><rect x="355" y="480" width="50" height="95" rx="22" fill="#4d566c"/><path d="M380 575q10 70 95 66" stroke="#4d566c" stroke-width="14" fill="none"/><circle cx="490" cy="520" r="12" fill="#4d566c"/><circle cx="590" cy="520" r="12" fill="#4d566c"/><path d="M480 575q60 55 120 0" stroke="#4d566c" stroke-width="12" fill="none"/></g><g transform="rotate(-28 540 500)" font-family="U" font-weight="700" font-size="74" fill="#fff" opacity=".75"><text x="-60" y="330">foto de banco  foto de banco</text><text x="-60" y="560">foto de banco  foto de banco</text><text x="-60" y="790">foto de banco  foto de banco</text></g>',
"oscura":'<rect width="1080" height="1350" fill="#141a2e"/><rect y="640" width="1080" height="710" fill="#2c1c1c"/><g opacity=".55"><ellipse cx="500" cy="760" rx="330" ry="120" fill="#4a5068"/><ellipse cx="580" cy="745" rx="330" ry="120" fill="#4a5068" opacity=".6"/><path d="M330 735q170-190 340 0q-170 70-340 0M420 725q170-190 340 0q-170 70-340 0" fill="#6b5a2a"/></g>',
"persona":'<rect width="1080" height="1350" fill="#FFC83D"/><rect x="0" y="120" width="1080" height="150" fill="#E5402F"/><path d="M0 270h180v40a90 60 0 0 1-180 0zM360 270h180v40a90 60 0 0 1-180 0zM720 270h180v40a90 60 0 0 1-180 0z" fill="#E5402F"/><path d="M180 270h180v40a90 60 0 0 1-180 0zM540 270h180v40a90 60 0 0 1-180 0zM900 270h180v40a90 60 0 0 1-180 0z" fill="#fff"/><path d="M290 1010q0-310 250-310t250 310z" fill="#2E6BFF"/><path d="M400 800h280v220H400z" fill="#fff"/><circle cx="540" cy="560" r="140" fill="#C98A5E"/><path d="M395 540q0-160 145-160t145 160q-40-80-145-80t-145 80" fill="#2a1710"/><circle cx="684" cy="470" r="52" fill="#2a1710"/><circle cx="493" cy="565" r="13"/><circle cx="587" cy="565" r="13"/><path d="M485 618q55 52 110 0" stroke="#0A1230" stroke-width="12" fill="none" stroke-linecap="round"/>',
"sonido":'<rect width="1080" height="1350" fill="#A9C8FF"/><rect x="90" y="470" width="330" height="400" rx="26" fill="#0A1230"/><rect x="130" y="520" width="250" height="90" rx="12" fill="#E5402F"/><rect x="225" y="650" width="60" height="50" fill="#fff"/><path d="M195 760h120v50a60 50 0 0 1-120 0z" fill="#fff"/><path d="M470 380q80 270 0 560M560 300q120 360 0 720M660 220q170 440 0 880" stroke="#E5402F" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="930" cy="640" r="70" fill="#C98A5E"/><path d="M820 900q0-170 110-170t110 170z" fill="#2E6BFF"/>',
"primer":'<rect width="1080" height="1350" fill="#FFC83D"/><text x="540" y="520" font-family="U" font-weight="700" font-size="330" letter-spacing="-16" text-anchor="middle" fill="#0A1230">0:01</text><rect x="70" y="680" width="940" height="150" rx="20" fill="#fff"/><rect x="70" y="680" width="130" height="150" rx="20" fill="#E5402F"/><path d="M200 640v230" stroke="#0A1230" stroke-width="14" stroke-linecap="round"/>', # ilustraciones del visor
"cama":'<rect width="1080" height="1350" fill="#A9C8FF"/><rect y="860" width="1080" height="490" fill="#FFC83D"/><rect x="600" y="190" width="380" height="320" fill="#dfe8ff" stroke="#fff" stroke-width="20"/><rect x="610" y="360" width="360" height="140" fill="#2E6BFF"/><circle cx="880" cy="300" r="44" fill="#FFC83D"/><path d="M790 190v320" stroke="#fff" stroke-width="14"/><rect x="110" y="470" width="580" height="280" rx="34" fill="#0A1230"/><rect x="90" y="650" width="620" height="230" rx="26" fill="#fff"/><ellipse cx="250" cy="655" rx="110" ry="46" fill="#dfe8ff"/><ellipse cx="530" cy="655" rx="110" ry="46" fill="#dfe8ff"/><rect x="90" y="730" width="620" height="150" rx="26" fill="#E5402F"/><path d="M90 770h620" stroke="#fff" stroke-width="12"/><rect x="120" y="880" width="26" height="50" fill="#0A1230"/><rect x="654" y="880" width="26" height="50" fill="#0A1230"/>',
"plato":'<rect width="1080" height="1350" fill="#8FB4FF"/><rect y="640" width="1080" height="710" fill="#E8593B"/><ellipse cx="540" cy="760" rx="330" ry="120" fill="#fff"/><ellipse cx="540" cy="745" rx="235" ry="78" fill="#dfe8ff"/><path d="M370 735q170-190 340 0q-170 70-340 0" fill="#FFC83D"/><circle cx="470" cy="700" r="26" fill="#E5402F"/><circle cx="600" cy="690" r="26" fill="#1FAF5A"/><path d="M480 560q-40-50 0-100t0-100M600 560q-40-50 0-100t0-100" stroke="#fff" stroke-width="14" fill="none" stroke-linecap="round"/>',
"horizontal":'<rect width="1080" height="1350" fill="#000"/><g transform="translate(0,250) scale(1,.45)"><rect width="1080" height="1000" fill="#8FB4FF"/><rect y="640" width="1080" height="360" fill="#E8593B"/></g><ellipse cx="540" cy="590" rx="120" ry="38" fill="#fff"/><path d="M475 580q65-74 130 0q-65 26-130 0" fill="#FFC83D"/>',
"luz":'<rect width="540" height="1350" fill="#FFF3C9"/><rect x="540" width="540" height="1350" fill="#8FB4FF"/><rect x="90" y="190" width="360" height="430" fill="#fff"/><path d="M270 190v430M90 405h360" stroke="#FFE28A" stroke-width="14"/><g fill="#0A1230"><circle cx="270" cy="560" r="105"/><path d="M80 1000q0-300 190-300t190 300z"/></g><circle cx="810" cy="560" r="105" fill="#F2B48C"/><path d="M700 540q10-120 110-120t110 120q-110-70-220 0" fill="#5B2E12"/><circle cx="775" cy="565" r="10"/><circle cx="845" cy="565" r="10"/><path d="M775 605q35 32 70 0" stroke="#0A1230" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M620 1000q0-300 190-300t190 300z" fill="#E5402F"/><text x="270" y="140" font-family="U" font-weight="700" font-size="44" text-anchor="middle" fill="#0A1230">de espaldas</text><text x="810" y="140" font-family="U" font-weight="700" font-size="44" text-anchor="middle" fill="#0A1230">de cara</text>'}
def esc(t):return t.replace(" €","\u00a0€").replace("\n","<br>")
def slide(f,s):
    if s.get("hueco"):
        h=s["hueco"];return f"<div class='s hu' style='background:{h.get('bg','#2E6BFF')};color:{h.get('color','#fff')}'><h1>{esc(h['title'])}</h1><p>{esc(h.get('text',''))}</p></div>"
    if f=="cartel":
        c=s.get("cta")or s;st=s["sign"];bt=f"<span class=btn>{c['btn']}</span>" if c.get("btn") else ""
        return f"<div class='s cart'><div class=hoja></div><svg width=1080 height=420><circle cx=540 cy=110 r=22 fill='#0A1230'/><path d='M540 110L250 335M540 110L830 305' stroke='#0A1230' stroke-width=9 /></svg><div class=sg style='background:{st.get('bg','#E5402F')};color:{st.get('color','#fff')};font-size:{st.get('size',96)}px'>{esc(st['t'])}</div><div class=ct><h1>{esc(c['title'])}</h1>{'<p>'+esc(c['text'])+'</p>' if c.get('text') else ''}{bt}</div><div class=f>reseñalo</div></div>"
    if f=="notas" and not s.get("cta"):
        ns="".join(f"<div class='n {n.get('c','')}' style='left:{n['x']}px;top:{n['y']}px;width:{n['w']}px;min-height:{n.get('h',250)}px;font-size:{n.get('fs',76)}px;transform:rotate({n.get('r',0)}deg)'>{esc(n['t'])}</div>" for n in s["notes"])
        return f"<div class='s not'><h1>{esc(s['title'])}</h1>{ns}<div class=f>reseñalo</div></div>"
    ft="<div class=f>reseñalo</div>"
    if s.get("cta"):
        c=s["cta"]
        if f=="comanda":return f"<div class='s com'><div class=pap><div class=pt><span>LA CUENTA</span><span>{c.get('tag','')}</span></div>"+"".join(f"<div class=tot><span>{a}</span><span>{b}</span></div>" for a,b in c["rows"])+f"<div class=hand style='margin:70px 0 50px'>{esc(c['title'])}</div><span class=btn>{c['btn']}</span></div>{ft}</div>"
        if f=="chat":return f"<div class='s chat' style='background:#FFC83D'><div class=hd style='padding-top:150px'><h1 style='font-size:96px'>{esc(c['title'])}</h1></div><div class=ms><div class=b>{esc(c['text'])}</div><div><span class=btn>{c['btn']}</span></div></div>{ft}</div>"
        if f=="visor":return f"<div class='s' style='background:#E5402F;color:#fff;padding:0 72px 100px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start'><h1 style='font-size:100px'>{esc(c['title'])}</h1><p style='font-size:48px;line-height:1.36;margin:50px 0 64px'>{esc(c['text'])}</p><span class=btn>{c['btn']}</span>{ft}</div>"
        return f"<div class='s res' style='background:{'#0E7C4A' if f=='notas' else '#2E6BFF'}'><h1 style='font-size:92px'>{esc(c['title'])}</h1><p class=big>{esc(c['text'])}</p><span class=btn>{c['btn']}</span>{ft}</div>"
    if f=="chat":
        m="".join(f"<div class=day>{x['day']}</div>" if "day" in x else f"<div class='b {'o' if x.get('me') else ''}'>{esc(x['t'])}<small>{x.get('h','')}</small></div>" for x in s["msgs"])
        return f"<div class='s chat {s.get('tema','')}'><div class=bar><i>{s.get('name','Laura')[0]}</i><div>{s.get('name','Laura')}<small>{s.get('status','en línea')}</small></div></div><div class=hd><h1>{esc(s['title'])}</h1></div><div class='ms {'in' if s.get('input') else ''}'>{m}</div>"+("<div class=inp><span>Escribe un mensaje</span><b></b></div>" if s.get("input") else "")+ft+"</div>"
    if f=="comanda":
        b=f"<div class='hand{'' if s.get('note') else ' xl'}'>{esc(s['hand'])}</div>" if s.get("hand") else ""
        b+="".join(f"<div class=li><b>{q}</b><span>{'<span class=circ>'+t[1:]+'</span>' if t[0]=='!' else t}</span></div>" for q,t in s.get("items",[]))
        b+=f"<div class=pn>{esc(s['note'])}</div>" if s.get("note") else ""
        return f"<div class='s com'><div class=pap><div class=pt><span>COMANDA</span><span>{s.get('tag','')}</span></div>{b}</div>{ft}</div>"
    if f=="visor":
        k="".join(f"<div class=k style='{p}'></div>" for p in ("top:70px;left:70px;border-right:0;border-bottom:0","top:70px;right:70px;border-left:0;border-bottom:0"))
        return f"<div class='s vis'><svg viewBox='0 0 1080 1350'>{SC[s['scene']]}</svg>{k if s['scene']!='luz' else ''}{'<div class=rec><i></i>'+s['rec']+'</div>' if s.get('rec') else ''}<div class=cap><h1>{esc(s['title'])}</h1>{'<p>'+esc(s['text'])+'</p>' if s.get('text') else ''}</div>{ft}</div>"
    r=s["review"];st="★"*r["n"]+"<u>"+"★"*(5-r["n"])+"</u>"
    rp=f"<div class=rp><b>Respuesta del propietario</b><span class='{'bad' if s.get('bad') else ''}'>{esc(s['reply'])}</span></div>" if s.get("reply") else ""
    return f"<div class='s res'><h1>{esc(s['title'])}</h1><div class=card><div class=who><i>{r['name'][0]}</i>{r['name']}</div><div class=st>{st}</div><p>{esc(r['text'])}</p>{rp}</div>{'<p class=big>'+esc(s['text'])+'</p>' if s.get('text') else ''}{ft}</div>"
def wrap(f,s,story):
    h=slide(f,s)
    if not story:return h
    a=b=s["hueco"].get("bg","#2E6BFF") if s.get("hueco") else {"chat":"#2E6BFF","visor":"#0A1230"}.get(f,TOP[f])
    if f=="chat" and not s.get("hueco"):b="#FFC83D" if s.get("cta") else "#CFE0FF";a="#FFC83D" if s.get("cta") else a
    if f=="visor" and s.get("cta"):a=b="#E5402F"
    return f"<style>body{{height:1920px;background:linear-gradient({a} 0 50%,{b} 50%)}}.w{{position:absolute;top:250px}}</style><div class=w>{h}</div>"
TOP={'chat':'#2E6BFF','comanda':'#FFC83D','resena':'#2E6BFF','notas':'#0E7C4A','cartel':'#BFD4FF','visor':'#0A1230'}
async def main(src,out,story=False):
    H=1920 if story else 1350
    d=json.load(open(src));os.makedirs(out,exist_ok=True);tmp=f"{R}/_f.html"
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={"width":1080,"height":H})
        for i,s in enumerate(d["slides"],1):
            open(tmp,"w").write(f"<meta charset=utf-8><style>{CSS}</style>{wrap(d['format'],s,story)}");await pg.goto("file://"+tmp)
            await pg.evaluate("document.fonts.ready")
            bad=await pg.evaluate("[...document.fonts].filter(f=>f.status=='error').map(f=>f.family)")
            if bad or not await pg.evaluate("document.fonts.check('700 40px U')"):sys.exit(f"ERROR: no cargan las tipografías {bad}. Ejecuta npm i y repite.")
            o=await pg.evaluate("[...document.querySelectorAll('.s *:not(svg *)')].filter(e=>{const r=e.getBoundingClientRect();return r.right>1082||(e.matches('.b,.card,.pap *,.btn,.rp,.big,.n,.ct *')&&r.bottom>1262+(document.querySelector('.w')?250:0))}).map(e=>e.className||e.tagName)")
            if o:print("AVISO desborda",src,i,o[:4])
            await pg.screenshot(path=f"{out}/{i:02d}.jpg",type="jpeg",quality=93)
        await b.close();os.remove(tmp)
asyncio.run(main(sys.argv[1],sys.argv[2],'--story' in sys.argv))
