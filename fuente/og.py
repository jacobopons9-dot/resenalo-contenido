import sys,re;sys.path.insert(0,'src')
src=open('src/build.py').read();ns={};exec(src[:src.index('# ---------------- PORTADA')],ns)
i=src.index("H1={");exec(src[i:src.index('\n',i)],ns)
from playwright.sync_api import sync_playwright as P
css=open('out/assets/css/web.css').read().replace('../fonts/','http://localhost:8765/assets/fonts/').replace('../img/','http://localhost:8765/assets/img/')
N=ns['N']
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1200,'height':630})
    for k in ['inicio']+list(N):
        n='reformas' if k=='inicio' else N[k][3];sd='construccion' if n=='noche' else n
        t='Webs que llenan tu agenda de <span class="mark">obras</span>' if k=='inicio' else ns['H1'][k]
        L=len(re.sub('<.*?>','',t));fs=50 if L<32 else 45 if L<40 else 38
        open('out/_og.html','w').write(f'''<!doctype html><meta charset=utf-8><style>{css}.x{{position:absolute;inset:0;overflow:hidden;background:radial-gradient(60% 80% at 60% 110%,rgb(46 107 255/.6),transparent 70%)}}.x h1{{position:absolute;left:58px;top:150px;width:590px;font-size:{fs}px;line-height:1.16;text-align:left;text-wrap:balance}}.x .v{{position:absolute;left:676px;top:66px;width:600px;height:498px;border-radius:28px 0 0 28px;overflow:hidden;box-shadow:0 0 0 1px rgb(141 184 255/.4),0 40px 90px -20px rgb(46 107 255/.9)}}.x .v svg{{width:100%;height:100%}}.x .u{{position:absolute;left:58px;bottom:62px;font:600 24px Inter;color:#c3d0ea}}.x .g{{position:absolute;left:58px;top:58px;display:flex;gap:14px;font:600 21px/1.08 Unbounded;color:#fff}}.x .g b{{color:#8db8ff;font-weight:600}}.arcos::after{{display:none}}</style>{ns['symbols']([sd])}{ns['ARCOS']}<div class="x"><div class="g"><img src="http://localhost:8765/assets/img/logo-r.png" width="56" height="48"><span>RESEÑALO<br><b>AGENCY</b></span></div><h1>{t}</h1><div class="v" data-scene="{n}"><svg class="obra"><use href="#sc-{sd}"/></svg></div><p class="u">Mira la tuya gratis en reseñalo.eu</p></div>''');g.goto('http://localhost:8765/_og.html')
        g.wait_for_timeout(1700);g.screenshot(path=f'out/assets/img/og-{k}.jpg',type='jpeg',quality=82)
    b.close()
from PIL import Image
S=Image.new('RGB',(1640,900))
for i,k in enumerate(['inicio']+list(N)):S.paste(Image.open(f'out/assets/img/og-{k}.jpg').resize((405,213)),((i%4)*411,(i//4)*220))
S.save('/tmp/og.png')
