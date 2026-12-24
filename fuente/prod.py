import re,os,shutil,subprocess
from PIL import Image
R='/home/claude/web/';BIN='/home/claude/fonts/node_modules/.bin/'
# ---- css extra
css=open(R+'out/assets/css/web.css').read()
css=re.sub(r'@font-face\{font-family:"(Unbounded";font-weight:(500|700)|Inter";font-weight:500).*?\n','',css)
css=css.replace('font-family:"Unbounded";font-weight:600','font-family:"Unbounded";font-weight:500 700')
css=re.sub(r'font:700 ','font:600 ',css)
css=css.replace('@media(min-width:900px){.ck{max-width:296px;font-size:14.5px;padding:16px}}','')
css+='''
@media(max-width:899px){.js .arcos path{animation:none}}
.ck{position:fixed;z-index:70;left:16px;bottom:16px;max-width:430px;padding:18px 20px;border-radius:22px;background:#0f1a36;box-shadow:inset 0 0 0 1px rgb(141 184 255/.34),0 24px 60px rgb(0 0 0/.6);font-size:15px;line-height:1.5;color:#d3def5;animation:sube 420ms var(--ease) both}
.ck div{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:14px}.ck button{min-height:46px;border:0;border-radius:99px;background:#24418a;color:#fff;font-weight:600;cursor:pointer}
@media(hover:hover){.ck button:hover{background:#2e55b4}}
@media(max-width:520px){.ck{left:10px;right:10px;bottom:10px;max-width:none;padding:15px 16px}.ck div{margin-top:11px}}
@media(min-width:900px){.ck{max-width:296px;font-size:14.5px;padding:16px}}
.footer .ck-b{all:unset;cursor:pointer;padding-block:4px}.footer .ck-b:hover{color:#fff;text-decoration:underline}.footer .ck-b:focus-visible{outline:3px solid var(--sky)}
.legal{padding-top:64px}.legal table{width:100%;border-collapse:collapse;margin-top:14px;font-size:16px}.legal td,.legal th{text-align:left;padding:10px 12px 10px 0;border-bottom:1px solid var(--line);color:#c3d0ea}
'''
css=css.replace('../fonts/','/assets/fonts/').replace('../img/','/assets/img/')
open('/tmp/p.css','w').write(css)
subprocess.run([BIN+'lightningcss','--minify','--targets','>= 0.5% and last 3 versions','/tmp/p.css','-o','/tmp/p.min.css'],check=True)
subprocess.run([BIN+'purgecss','--css','/tmp/p.min.css','--content',R+'out/*.html',R+'out/assets/js/web.js',R+'prod.py',R+'dist0/*.html','--safelist','js','--output','/tmp/pu.css'],check=True,stdout=subprocess.DEVNULL)
mc=open('/tmp/pu.css').read()
# ---- js
js=open(R+'out/assets/js/web.js').read()
i=js.rindex('})();')
js=js[:i]+'''
  /* ===== Analítica: GA4 solo con consentimiento ===== */
  var GA = 'G-R1SQCYVZQG', CK = 'rz-cookies', activa = false;
  var lee = function () { try { return localStorage.getItem(CK); } catch (e) { return null; } };
  var guarda = function (v) { try { localStorage.setItem(CK, v); } catch (e) {} };
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  var arranca = function () {
    if (activa) return; activa = true; window['ga-disable-' + GA] = false;
    gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'granted' });
    gtag('js', new Date()); gtag('config', GA);
    var s = d.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA; d.head.appendChild(s);
  };
  var para2 = function () {
    window['ga-disable-' + GA] = true; activa = false;
    d.cookie.split(';').forEach(function (c) { var n = c.split('=')[0].trim(); if (/^_ga/.test(n)) [location.hostname, '.' + location.hostname].forEach(function (h) { d.cookie = n + '=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/;domain=' + h; }); });
  };
  var mide = function (n, p) { if (activa) gtag('event', n, p || {}); };
  var aviso = function () {
    if ($('.ck')) return;
    var b = d.createElement('div'); b.className = 'ck'; b.setAttribute('role', 'region'); b.setAttribute('aria-label', 'Aviso de cookies');
    b.innerHTML = '<p>¿Me dejas medir las visitas con cookies de Google Analytics? <a class="tlink" href="/cookies.html">Política de cookies</a></p><div><button type="button" data-c="no">Rechazar</button><button type="button" data-c="si">Aceptar</button></div>';
    d.body.appendChild(b);
    b.addEventListener('click', function (e) { var c = e.target.getAttribute('data-c'); if (!c) return; guarda(c); b.remove(); if (c === 'si') arranca(); else para2(); });
  };
  var listo = function () { var v = lee(); if (v === 'si') arranca(); else if (v !== 'no') aviso(); };
  if (d.readyState === 'complete') setTimeout(listo, 900); else addEventListener('load', function () { setTimeout(listo, 900); });
  $$('.ck-b').forEach(function (b) { b.addEventListener('click', aviso); });

  /* Eventos. Nunca se envían nombres, empresas ni mensajes */
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a,button'); if (!a) return;
    var h = a.getAttribute('href') || '', z = a.closest('section,header,footer'), donde = (z && z.id) || (z && z.tagName.toLowerCase()) || 'flotante';
    if (/wa\\.me/.test(h)) mide('clic_whatsapp', { zona: donde });
    else if (/^tel:/.test(h)) mide('clic_telefono', { zona: donde });
    else if (/^mailto:/.test(h)) mide('clic_email', { zona: donde });
    if (a.dataset.need) mide('elige_servicio', { servicio: a.dataset.need });
    if (a.dataset.pago) mide('cambia_forma_pago', { forma: a.dataset.pago });
  });
  d.addEventListener('lead', function (e) { mide('generate_lead', { formulario: e.detail.f, servicio: e.detail.s }); });
  d.addEventListener('muestra', function () { mide('ver_muestra'); });
'''+js[i:]
a="      open(wa('Hola Jacobo, quiero ver la muestra"; assert a in js
js=js.replace(a,"      d.dispatchEvent(new CustomEvent('lead', { detail: { f: 'muestra', s: elegido() } }));\n"+a)
a="    open(wa(m), '_blank', 'noopener');"; assert a in js
js=js.replace(a,"    d.dispatchEvent(new CustomEvent('lead', { detail: { f: 'contacto', s: el.necesidad.value } }));\n"+a)
a="    nom.addEventListener('change', function () {"; assert a in js
js=js.replace(a,"    nom.addEventListener('change', function () { if (nom.value.trim()) d.dispatchEvent(new CustomEvent('muestra')); });\n"+a,1)
open('/tmp/p.js','w').write(js)
D=R+'dist/';shutil.rmtree(D,ignore_errors=True);os.makedirs(D+'assets/js');os.makedirs(D+'assets/img')
subprocess.run([BIN+'terser','/tmp/p.js','-c','-m','-o',D+'assets/js/web.js'],check=True)
# ---- imagen pesada -> webp
im=Image.open(R+'out/assets/img/arte-persa.png').convert('RGB')
im.resize((1023,720)).save(D+'assets/img/arte-persa-1100.webp',quality=80,method=6);im.resize((640,450)).save(D+'assets/img/arte-persa-640.webp',quality=80,method=6)
# ---- html
def mini(h):
    h=re.sub(r'<link rel="stylesheet"[^>]*>',lambda m:'<style>'+mc+'</style>',h)
    h=h.replace('web.js?v=5','web.js?v=8').replace('<a href="/cookies.html">Cookies</a></nav>','<a href="/cookies.html">Cookies</a><button type="button" class="ck-b">Configurar cookies</button></nav>')
    h=re.sub(r'<img src="/assets/img/arte-persa.png" width="1252" height="881"','<img src="/assets/img/arte-persa-640.webp" srcset="/assets/img/arte-persa-640.webp 640w, /assets/img/arte-persa-1100.webp 1023w" sizes="(max-width:620px) 72vw, (max-width:1020px) 42vw, 380px" width="1023" height="720"',h)
    return re.sub(r'>\n+<','><',h)
import glob
for f in glob.glob(R+'out/*.html'): open(D+os.path.basename(f),'w').write(mini(open(f).read()))
shutil.copy(R+'out/sitemap.xml',D);shutil.copy(R+'out/llms.txt',D)
# ---- legales
src=open(R+'src/build.py').read()
os.chdir(R);ns={}
exec(src[:src.index('# ---------------- PORTADA')],ns)
M='<a href="mailto:contacto@xn--resealo-7za.eu">contacto@reseñalo.eu</a>'
ck=f'''<h1>Política de cookies</h1><p class="updated">Última actualización: 23 de diciembre de 2026</p>
<h2>1. ¿Qué son las cookies?</h2><p>Son pequeños archivos que un sitio web guarda en tu navegador para recordar información sobre tu visita.</p>
<h2>2. Cookies que usa esta web</h2><p>Esta web usa Google Analytics 4 para medir cuántas visitas recibe, de dónde vienen y qué páginas y botones se usan. <strong>Estas cookies solo se instalan si las aceptas.</strong> Si las rechazas, Google Analytics no se carga. No usamos cookies publicitarias.</p>
<table><thead><tr><th>Cookie</th><th>Titular</th><th>Para qué sirve</th><th>Duración</th></tr></thead><tbody><tr><td>_ga</td><td>Google</td><td>Distinguir visitantes</td><td>Hasta 2 años</td></tr><tr><td>_ga_R1SQCYVZQG</td><td>Google</td><td>Mantener el estado de la sesión</td><td>Hasta 2 años</td></tr></tbody></table>
<p style="margin-top:14px">Tu elección se guarda en el almacenamiento local de tu navegador (rz-cookies) para no volver a preguntarte.</p>
<h2>3. Cambiar tu decisión</h2><p>Puedes aceptar o rechazar las cookies cuando quieras desde el enlace «Configurar cookies», al final de cada página principal, o borrarlas desde la configuración de tu navegador (Chrome, Safari, Firefox o Edge).</p>
<h2>4. Servicios de terceros</h2><p>Google Ireland Limited presta el servicio de Google Analytics y puede tratar datos fuera del Espacio Económico Europeo. Tienes más información en la <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">política de privacidad de Google</a>. Al pulsar los botones de WhatsApp o Instagram sales de esta web, y esos servicios aplican sus propias políticas.</p>
<h2>5. Contacto</h2><p>Para cualquier duda, escríbenos a {M}.</p>'''
pv=f'''<h1>Política de privacidad</h1><p class="updated">Última actualización: 23 de diciembre de 2026</p>
<p style="margin-top:32px">En cumplimiento del Reglamento (UE) 2016/679 (RGPD) y de la Ley Orgánica 3/2018 (LOPDGDD), te informamos de cómo tratamos tus datos personales.</p>
<h2>1. Responsable del tratamiento</h2><ul><li><strong>Responsable:</strong> Jacobo Pons Bencomo (Reseñalo Agency)</li><li><strong>NIF:</strong> 79235288N</li><li><strong>Domicilio:</strong> Calle de Numancia 41, 38004 Santa Cruz de Tenerife, España</li><li><strong>Email:</strong> {M} · <strong>Teléfono:</strong> <a href="tel:+34619408877">+34 619 40 88 77</a></li></ul>
<h2>2. Qué datos tratamos</h2><p>Los que nos facilitas a través de los formularios o por WhatsApp, teléfono o email: nombre, nombre y tipo de negocio, ciudad, teléfono y el contenido de tu mensaje. Si aceptas las cookies de analítica, también datos de navegación: páginas visitadas, botones pulsados, tipo de dispositivo, ubicación aproximada y procedencia de la visita. A Google Analytics no le enviamos lo que escribes en los formularios.</p>
<h2>3. Finalidad</h2><p>Responder a tu solicitud, enviarte información o un presupuesto y, si nos contratas, gestionar la relación comercial. Con los datos de navegación, conocer el uso de la web y mejorarla. No tomamos decisiones automatizadas ni elaboramos perfiles.</p>
<h2>4. Legitimación</h2><p>Tu consentimiento al enviar el formulario, escribirnos o aceptar las cookies de analítica (art. 6.1.a RGPD) y, en su caso, la ejecución de un contrato o de medidas precontractuales a petición tuya (art. 6.1.b RGPD).</p>
<h2>5. Conservación</h2><p>Conservamos tus datos mientras sean necesarios para atender tu solicitud. Si no llegamos a trabajar juntos, los suprimimos en un plazo máximo de 12 meses. Si eres cliente, durante la relación comercial y los plazos que exige la ley (por ejemplo, las obligaciones fiscales).</p>
<h2>6. Destinatarios</h2><p>No cedemos tus datos a terceros salvo obligación legal. Para prestar el servicio usamos proveedores que tratan datos:</p><ul><li><strong>WhatsApp (Meta Platforms Ireland Ltd.):</strong> los formularios abren WhatsApp en tu dispositivo con tu mensaje ya escrito, y eres tú quien decide enviarlo. Puede implicar transferencias internacionales de datos amparadas en el Marco de Privacidad de Datos UE-EE. UU.</li><li><strong>Hostinger International Ltd. (Unión Europea):</strong> alojamiento de la web y servicio de correo electrónico.</li><li><strong>Google Ireland Ltd. (Google Analytics):</strong> medición de visitas, solo si la aceptas. Puede implicar transferencias internacionales de datos amparadas en el Marco de Privacidad de Datos UE-EE. UU. Más detalles en la <a href="/cookies.html">política de cookies</a>.</li></ul>
<h2>7. Tus derechos</h2><p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación del tratamiento y portabilidad, y retirar tu consentimiento en cualquier momento, escribiendo a {M}. Si consideras que no hemos atendido correctamente tus derechos, puedes presentar una reclamación ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" target="_blank" rel="noopener">www.aepd.es</a>).</p>
<h2>8. Seguridad</h2><p>Aplicamos medidas técnicas y organizativas adecuadas para proteger tus datos frente a pérdida, uso indebido o acceso no autorizado. La web funciona siempre con conexión cifrada (HTTPS).</p>'''
for f,t,x,b in (('cookies.html','Política de cookies | Reseñalo Agency','Qué cookies usa la web de Reseñalo Agency y cómo aceptarlas, rechazarlas o cambiar tu decisión.',ck),('privacidad.html','Política de privacidad | Reseñalo Agency','Política de privacidad de Reseñalo Agency: cómo tratamos tus datos y cómo ejercer tus derechos.',pv)):
    foot=re.sub(r'<script src="/assets/js/opiniones.*?</script>\n','',ns['FOOT'])
    h=ns['head'](t,x,f,[ns['NEG']])+ns['ARCOS']+ns['nav']('/').replace('href="#inicio"','href="/#inicio"')+'<main id="main" class="wrap legal">'+b+'</main>'+foot
    h=h.replace('href="#contacto"','href="/#contacto"')
    open(D+f,'w').write(mini(h))
import hashlib
KEY=hashlib.md5(b'resenalo-indexnow').hexdigest()
open(D+KEY+'.txt','w').write(KEY)
os.rename(D+'assets/js/web.js',D+'assets/js/web8.js')
for f in glob.glob(D+'*.html'):
    s=open(f).read().replace('/assets/js/web.js?v=8','/assets/js/web8.js');open(f,'w').write(s)
