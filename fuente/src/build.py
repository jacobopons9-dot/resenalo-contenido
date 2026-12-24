import sys,json,re;sys.path.insert(0,'src')
from scenes import symbol,S
from ventas import W
from guias import G,T
import html as _h
from urllib.parse import quote
B='https://xn--resealo-7za.eu'
def wa(t): return 'https://wa.me/34619408877?text='+quote(t)
MUESTRA=wa('Hola Jacobo, quiero ver una muestra de mi web. Mi empresa es: ')
X=' target="_blank" rel="noopener"'
N={ # clave:(archivo,nombre,frase de muestra,escena,texto corto)
'reformas':('web-empresas-reformas.html','Reformas','Reformas integrales','reformas','Integrales, baños y cocinas. Manda el antes y el después.'),
'construccion':('web-empresas-construccion.html','Construcción','Construimos tu casa','construccion','Obra nueva y rehabilitación. El cliente compara durante semanas.'),
'tejados':('web-empresas-tejados.html','Tejados e impermeabilización','Tejados sin goteras','tejados','Quien tiene una gotera llama al primero que responde.'),
'piscinas':('web-empresas-piscinas.html','Piscinas','Piscinas a medida','piscinas','La temporada se vende meses antes del verano.'),
'electricistas':('web-electricistas.html','Electricistas','Tu electricista','noche','Averías urgentes por un lado, instalaciones por otro.'),
'fontaneros':('web-fontaneros.html','Fontaneros','Tu fontanero','bano','Fugas y atascos: el teléfono, siempre a mano.'),
'climatizacion':('web-climatizacion.html','Climatización','Aire acondicionado','salon','Dos picos al año y mantenimientos entre medias.'),
'solar':('web-placas-solares.html','Placas solares','Placas solares','solar','Una venta larga que empieza con muchas preguntas.'),
'ventanas':('web-ventanas-aluminio.html','Ventanas y aluminio','Ventanas a medida','construccion','PVC, aluminio y cerramientos, explicados sin catálogo.'),
'pintores':('web-pintores.html','Pintores','Pintamos tu casa','pared','Presupuesto rápido con metros y dos fotos.')}
P={k:(v[0],v[1]) for k,v in N.items()}
ARCOS=open('src/arcos.html').read()
def baja(t): return t[0].lower()+t[1:]
def nb(s): return re.sub(r'(\d) (€|%)','\\1\u00a0\\2',s)
def foto(k,q,alt,sz,ws=(800,1600),cls='',lazy=True,wh=(1600,1000)):
    f=f'/assets/img/foto-{k}-{q}'
    return f'<img{" class="+chr(34)+cls+chr(34) if cls else ""} src="{f}-{ws[0]}.webp" srcset="'+', '.join(f'{f}-{w}.webp {w}w' for w in ws)+f'" sizes="{sz}" width="{wh[0]}" height="{wh[1]}" '+('loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"')+f' alt="{alt}">'
NEG={"@type":"ProfessionalService","@id":B+"/#negocio","name":"Reseñalo Agency","url":B+"/","image":B+"/assets/img/og-inicio.jpg","logo":B+"/assets/img/favicon-512.png","description":"Páginas web, SEO local y ficha de Google para empresas de reformas, construcción y servicios de toda España.","email":"contacto@xn--resealo-7za.eu","telephone":"+34619408877","priceRange":"€€","address":{"@type":"PostalAddress","streetAddress":"Calle de Numancia 41","postalCode":"38004","addressLocality":"Santa Cruz de Tenerife","addressRegion":"Islas Canarias","addressCountry":"ES"},"areaServed":{"@type":"Country","name":"España"},"alternateName":["Reseñalo","reseñalo.eu"],"knowsAbout":["Diseño web para empresas de reformas y construcción","SEO local","Google Business Profile","Google Ads","Placas NFC de reseñas"],"founder":{"@type":"Person","@id":B+"/sobre-resenalo.html#jacobo","name":"Jacobo Pons Bencomo","url":B+"/sobre-resenalo.html"},"sameAs":["https://www.instagram.com/resenalo.eu/"],"makesOffer":[{"@type":"Offer","name":n,"price":p,"priceCurrency":"EUR","itemOffered":{"@type":"Service","name":s}} for n,p,s in (("Pack Presencia",1490,"Web profesional con ficha de Google optimizada"),("Pack Captación",2490,"Web con SEO local por municipio, informe mensual y placas NFC de reseñas"),("Pack Dominio Local",4490,"Web, SEO local y gestión de Google Ads"))]}
def faqld(q): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}} for a,b in q]}
def det(a,b,g='',ab=False): return f'<details{g}{" open" if ab else ""}><summary>{a}<i class="mas" aria-hidden="true"></i></summary><div class="det"><p>{b}</p></div></details>'
def faqh(tit,q,grupos=None):
    j=f'<div class="pq-j"><img src="/assets/img/jacobo-pons-480.webp" width="104" height="150" loading="lazy" alt=""><div><b>¿Tienes otra duda?</b><a href="{wa("Hola Jacobo, tengo una duda sobre la web: ")}"{X}>Pregúntame por WhatsApp</a></div></div>'
    t=''; l=''
    if grupos:
        t='<div class="pq-t" role="group" aria-label="Temas" hidden>'+''.join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}" data-g="{i}">{g}<span aria-hidden="true">{len(n)}</span></button>' for i,(g,n) in enumerate(grupos))+'</div>'
        l=''.join(det(*q[k],f' data-g="{i}"',x==0) for i,(g,n) in enumerate(grupos) for x,k in enumerate(n))
    else: l=''.join(det(*x,ab=i==0) for i,x in enumerate(q))
    return f'<div class="pq"><div class="pq-i"><h2>{tit}</h2>{t}{j}</div><div class="pq-l">{l}</div></div>'
def head(title,desc,path,ld,og='og-inicio.jpg',k=None):
    g=json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False)
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{B}/{path}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#05080f">
<link rel="icon" href="/assets/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Reseñalo Agency">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{B}/{path}">
<meta property="og:image" content="{B}/assets/img/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/unbounded-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
{f'<link rel="preload" as="image" type="image/webp" fetchpriority="high" imagesrcset="/assets/img/foto-{k}-h-800.webp 800w, /assets/img/foto-{k}-h-1600.webp 1600w" imagesizes="{SZH}">' if k else ''}
<link rel="stylesheet" href="/assets/css/web.css?v=7">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{g}</script>
</head>
<body>
<a class="skip" href="#main">Saltar al contenido</a>'''
def nav(h):
    L=[('#trabajos','Trabajos'),('#oficios','Sectores'),('#packs','Packs'),('#proceso','Cómo funciona'),('#opiniones','Opiniones'),('#dudas','Dudas')]
    li=''.join(f'<a href="{h}{a}">{b}</a>' for a,b in L)
    return f'''
<header class="site-header"><div class="wrap nav-bar">
<a class="logo" href="/" aria-label="Reseñalo Agency, inicio"><img src="/assets/img/logo-r.png" width="40" height="34" alt=""><span>Reseñalo<br><span>Agency</span></span></a>
<nav class="nav" aria-label="Principal">{li}</nav>
<a class="btn" href="#inicio">Ver mi web gratis</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="menu-movil" aria-label="Abrir menú"><i></i><i></i></button>
</div><nav class="mobile-nav" id="menu-movil" aria-label="Menú móvil">{li}<a href="#contacto">Contacto</a><a class="btn" href="{MUESTRA}"{X}>Pedir mi web por WhatsApp</a></nav></header>'''
SZH='(max-width:1360px) 96vw, 1290px'
def ci(t): return t.replace('{c}','<span data-c>tu ciudad</span>')
def muestra(k):
    w=W[k]
    return f'''<div class="demo" id="muestra" data-f="{w['f']}" style="--ac:{w['ac']};--pos:{w['pos']}" role="img" aria-label="Ejemplo de web para tu empresa, con tu nombre y tu ciudad">
<div class="d-bar" aria-hidden="true"><i></i><i></i><i></i><span data-u>tuempresa.es</span></div>
<div class="d-w" aria-hidden="true">{foto(k,'h','',SZH,cls='d-f',lazy=False)}
<div class="d-n"><span class="d-l"><i data-ini>T</i><b data-n>Tu empresa</b></span><span class="d-m"><span>Servicios</span><span>Proyectos</span><span>Opiniones</span><span>Contacto</span></span><span class="d-p">Pedir presupuesto</span></div>
<div class="d-c"><p class="d-e"><span class="d-ci"><span data-c>tu ciudad</span> y alrededores</span></p><p class="d-t">{w['T']}</p></div>
<div class="d-b"><p class="d-s">{ci(w['s'])}</p><span class="d-a"><b>Pedir presupuesto</b><b>Ver proyectos</b></span></div>
<p class="d-x">{w['x']}</p></div></div>'''
def hero(h1,lead,k,home=False):
    ch=''
    if home:
        ch='<fieldset class="oficios of-h" id="of-h"><legend class="sr">Elige tu oficio</legend>'+''.join(f'<label><input type="radio" name="oficio" form="form-prueba" value="{v[1]}" data-k="{x}"{" checked" if x==k else ""}><span>{v[1].split(" e ")[0]}</span></label>' for x,v in N.items())+'</fieldset>'
        ch+='<script type="application/json" id="d-datos">'+json.dumps({x:[W[x]['f'],W[x]['ac'],W[x]['pos'],W[x]['T'],ci(W[x]['s']),W[x]['x']] for x in W},ensure_ascii=False).replace('</','<\\/')+'</script>'
    return f'''
<section class="hero hero-v" id="inicio"><div class="wrap"><h1 class="ni{'' if home else ' sm'}">{h1}</h1><p class="lead">{lead}</p>
<form class="rapida" id="form-prueba" data-o="{N[k][1]}" novalidate><label><span class="sr">Nombre de tu empresa</span><input name="empresa" maxlength="26" autocomplete="organization" placeholder="Tu empresa"></label><label><span class="sr">Ciudad</span><input name="ciudad" maxlength="24" autocomplete="address-level2" placeholder="Tu ciudad"></label><button class="btn" type="submit">Quiero la mía</button></form>
<p id="prueba-e" class="nota" role="alert" hidden>Escribe primero el nombre de tu empresa.</p>
<p class="nota">Muestra gratis. Webs desde 129 €/mes.</p>{ch}</div>
<div class="wrap d-wrap" id="prueba">{muestra(k)}</div></section>'''
def contacto(tit,lead,k=None):
    return f'''
<section class="con{' con--f' if k else ''}" id="contacto">{foto(k,'h','','100vw',cls='con-i') if k else ''}<div class="wrap con-g"><div><h2>{tit}</h2><p class="lead">{lead}</p>
<ul><li><a href="{MUESTRA}"{X}>WhatsApp</a></li><li><a href="tel:+34619408877">+34 619 40 88 77</a></li><li><a href="mailto:contacto@xn--resealo-7za.eu">contacto@reseñalo.eu</a></li></ul></div>
<form class="form" id="form-contacto" novalidate>
<label>Tu nombre<input class="in" name="nombre" autocomplete="name" required></label>
<div class="par"><label>Empresa<input class="in" id="f-emp" name="negocio" autocomplete="organization" required></label><label>Ciudad<input class="in" id="f-ciu" name="ciudad" autocomplete="address-level2"></label></div>
<label>Qué te interesa<select class="in" id="f-que" name="necesidad"><option>Ver mi web de muestra</option><option>Pack Presencia</option><option>Pack Captación</option><option>Pack Dominio Local</option><option>Redes sociales</option><option>Google Business</option><option>Placas NFC</option><option>Mantenimiento de mi web</option></select></label>
<label>Mensaje (opcional)<textarea class="in" name="mensaje" rows="3" placeholder="¿Tienes web ahora? ¿Qué obras quieres conseguir?"></textarea></label>
<label class="ok"><input type="checkbox" name="privacidad" required><span>He leído y acepto la <a href="/privacidad.html">política de privacidad</a>.</span></label>
<p class="err" id="form-e" role="alert" hidden></p>
<button class="btn" type="submit">Enviar por WhatsApp</button>
<p class="mini">Responsable: Jacobo Pons Bencomo. Finalidad: responder a tu solicitud y enviarte un presupuesto. Legitimación: tu consentimiento. Destinatarios: no se ceden datos a terceros salvo obligación legal; el mensaje se envía a través de WhatsApp. Derechos: acceso, rectificación, supresión y otros, como se explica en la <a href="/privacidad.html">política de privacidad</a>.</p>
</form></div></section>'''
FOOT=f'''
<footer class="footer"><div class="wrap"><span>© <span id="year">2026</span> Reseñalo Agency, Jacobo Pons Bencomo. Tenerife.</span>
<nav aria-label="Pie">{''.join(f'<a href="/{u}">Webs para {baja(t)}</a>' for u,t in P.values())}{''.join(f'<a href="/{g["f"]}">{g["n"]}</a>' for g in G)}<a href="/sobre-resenalo.html">Quiénes somos</a><a href="https://www.instagram.com/resenalo.eu/"{X}>Instagram</a><a href="/aviso-legal.html">Aviso legal</a><a href="/privacidad.html">Privacidad</a><a href="/cookies.html">Cookies</a></nav></div></footer>
<a class="wa-float fuera" href="{wa('Hola Jacobo, me interesa una web para mi negocio')}"{X} aria-label="Escribir por WhatsApp"><svg width="30" height="30" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M12 2.2a9.7 9.7 0 0 0-8.3 14.8L2.3 21.8l4.9-1.3A9.7 9.7 0 1 0 12 2.2zm0 17.7a8 8 0 0 1-4.1-1.1l-.3-.2-2.9.8.8-2.8-.2-.3A8 8 0 1 1 12 19.9zm4.4-6c-.2-.1-1.4-.7-1.7-.8-.2-.1-.4-.1-.5.1l-.8.9c-.1.2-.3.2-.5.1a6.5 6.5 0 0 1-3.2-2.8c-.2-.4.2-.4.7-1.2.1-.1 0-.3 0-.4l-.7-1.8c-.2-.5-.4-.4-.5-.4h-.5a.9.9 0 0 0-.7.3 2.8 2.8 0 0 0-.9 2.1 4.9 4.9 0 0 0 1 2.6 11.2 11.2 0 0 0 4.3 3.8c1.6.7 2.2.7 3 .6a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .1-1.2c0-.1-.2-.2-.4-.3z"/></svg></a>
<script src="/assets/js/opiniones.js?v=4" defer></script>
<script src="/assets/js/web.js?v=5" defer></script>
</body></html>
'''
def guias(tit='Guías para decidir con números',sin=None):
    return f'<section class="sec" id="guias"><div class="wrap"><h2>{tit}</h2><div class="gs">'+''.join(f'<a href="/{g["f"]}">{foto(g["k"],g["q"],"","(max-width:760px) 92vw, 420px",ws=(700,),wh=(700,525))}<strong>{g["n"]}</strong><span>{g["x"]}</span></a>' for g in G if g is not sin)+'</div></div></section>'
# ---------------- PORTADA
FAQ=[('¿Puedo ver cómo quedaría mi web antes de pagar?','Sí. En la videollamada te enseño una muestra de tu web con el nombre de tu empresa. Decides después de verla.'),
('¿Qué diferencia hay entre pago único y sin pago inicial?','Con pago único pagas la web (50 % al empezar y 50 % a la entrega) y después una cuota mensual. Sin pago inicial pagas solo una cuota mensual durante 24 meses, que incluye la web y el mantenimiento.'),
('¿Hay permanencia?','Con pago único, la cuota mensual no tiene permanencia: puedes darte de baja avisando con un mes de antelación. La opción sin pago inicial tiene un compromiso de 24 meses, porque el coste de la web se reparte en esas cuotas.'),
('¿Por qué no hacerla yo con un creador de webs?','Puedes, y sale más barato. A cambio, los textos, las fotos y las páginas por municipio los montas tú, y la web suele quedarse dentro de su plataforma. Conmigo te la llevas hecha, con el dominio y el código a tu nombre.'),
('¿La inversión en Google Ads está incluida?','No. En el pack Dominio Local gestiono tus campañas, pero lo que inviertes en anuncios lo pagas tú directamente a Google y decides cuánto.'),
('¿Cuánto tarda en estar lista mi web?','El pack Presencia, unas 2 semanas. Captación y Dominio Local, entre 3 y 4 semanas. Los plazos cuentan desde que tengo tus fotos de obras y tus datos.'),
('¿El dominio, el hosting y la web son míos?','Sí. El dominio queda a tu nombre y el código de la web es 100 % tuyo.'),
('¿Trabajas con empresas de fuera de Canarias?','Sí. Trabajo con empresas de toda España por videollamada y WhatsApp.'),
('¿Los precios llevan IGIC?','No. Mis servicios están exentos de IGIC.')]
CASOS=[('No tienes web','Te buscan, no apareces y llaman a la siguiente empresa de la lista. Ese presupuesto ni siquiera llega a ti.','<div class="pant"><div class="busca">reformas baño getafe</div><div class="res"><b>Otra empresa de reformas</b><span>Baños y cocinas en Getafe. Pide presupuesto.</span></div><div class="res"><b>Otra más, a dos calles</b><span>Mira nuestras últimas obras en la zona.</span></div><div class="falta">Aquí podrías estar tú</div></div>'),
('Tu web está caída','El dominio caducó o la página sale en blanco. El cliente que ya iba a llamarte piensa que has cerrado.','<div class="pant caida"><b>No se puede acceder a este sitio web</b><span>Comprueba si hay un error en la dirección.</span></div>'),
('Tu web se ha quedado vieja','Hay que ampliar con los dedos para leerla y las fotos son de hace diez años. Tu trabajo es mejor de lo que parece ahí.','<div class="pant vieja"><div><u>Inicio</u> | <u>Empresa</u> | <u>Trabajos</u> | <u>Contactar</u><h4>BIENVENIDOS A NUESTRA WEB</h4><hr>Somos una empresa con gran experiencia en el sector de las reformas en general. Ofrecemos calidad, seriedad y compromiso a todos nuestros clientes.<hr><u>Pinche aquí para ver fotos</u><br><br>Última actualización: 14/03/2011<br><br>Página optimizada para 800 x 600</div></div>'),
('Vives del boca a boca','Funciona hasta que baja el trabajo. Entonces no tienes de dónde sacar clientes nuevos en tu zona.','<div class="pant agenda"><b>Próximas obras</b><i>Enero<span>Baño de Marisa</span></i><i>Febrero<span>Cocina, 2.º B</span></i><i>Marzo<span>Sin obras</span></i><i>Abril<span>Sin obras</span></i><i>Mayo<span>Sin obras</span></i></div>')]
def img(n,alt,w,h,sz):
    return f'<img src="/assets/img/{n}-640.webp" srcset="/assets/img/{n}-640.webp 640w, /assets/img/{n}-1100.webp 1100w" sizes="{sz}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{alt}">'
OB=[(img('andamios-del-este','Web de Andamios del Este, alquiler de andamios en Punta Cana',1100,539,'(max-width:899px) 92vw, 1300px'),'Andamios del Este','Alquiler de andamios, puntales y encofrados en Punta Cana. Quien entra puede pedir presupuesto o escribir por WhatsApp desde cualquier pantalla.'),
(img('solar-shark','Web de Solar Shark, láminas de control solar en Tenerife',1100,654,'(max-width:899px) 92vw, 760px'),'Solar Shark','Láminas de control solar en Tenerife. Una sola página con la llamada y el WhatsApp a la vista desde el principio.'),
('<img src="/assets/img/arte-persa.png" width="1252" height="881" loading="lazy" decoding="async" alt="Web de Arte Persa, alfombras hechas a mano en Santa Cruz de Tenerife">',f'<a href="https://www.artepersasl.com/"{X}>Arte Persa</a>','Tienda de alfombras en Santa Cruz desde 1974, con catálogo por estilos y consulta directa de cada pieza.'),
(img('mych-estetica','Web de Mych Estética y Belleza en Santa Cruz de Tenerife',1100,653,'(max-width:899px) 92vw, 540px'),f'<a href="https://mychesteticaybelleza.com/"{X}>Mych Estética y Belleza</a>','Centro de cejas, pestañas y depilación con precios a la vista y reserva de cita online.'),
(img('cafeteria-el-ramal','Web de la Cafetería El Ramal en Tejina, Tenerife',1100,653,'(max-width:899px) 92vw, 760px'),f'<a href="https://cafeteriatascaelramal.com/"{X}>Cafetería El Ramal</a>','Tasca de Tejina con la carta en fotos, el menú del día y versión en cinco idiomas.')]
PK=[('Presencia','Para empezar a salir en Google con una web seria.','1.490 €','129 €','Después, 59 €/mes de mantenimiento.','Durante 24 meses. No pagas nada al empezar.',['Web a medida, rápida en el móvil','Galería de obras y trabajos','Formulario de presupuesto y botón de WhatsApp','Ficha de Google Business optimizada','Dominio, hosting, SSL y copias de seguridad']),
('Captación','Para que te lleguen solicitudes de toda tu zona, mes a mes.','2.490 €','249 €','Después, 149 €/mes de mantenimiento y SEO.','Durante 24 meses. No pagas nada al empezar.',['Todo lo de Presencia','Páginas de SEO local por municipio y por servicio','Informe mensual de llamadas y solicitudes','Placas NFC de Reseñalo para conseguir reseñas','Mejoras continuas para subir en Google']),
('Dominio Local','Para trabajar tu zona también con anuncios.','4.490 €',None,'Después, 390 €/mes con gestión de anuncios.','Este pack solo tiene pago único. Después, 390 €/mes.',['Todo lo de Captación','Gestión de campañas en Google Ads','Una página por cada servicio que ofreces','Contenido nuevo cada mes','Prioridad en los cambios'])]
def packs():
    o=''
    for i,(n,f,u,c,a,b,l) in enumerate(PK):
        cu=(c+'<small>/mes</small>') if c else u
        o+=f'<article class="pk{" pk--r" if i==1 else ""}">'+('<p class="rec">El que recomiendo</p>' if i==1 else '')+f'<h3>{n}</h3><p class="para">{f}</p><p class="precio" data-unico="{u}" data-cuota="{cu}">{u}</p><p class="luego" data-unico="{a}" data-cuota="{b}">{a}</p><ul>'+''.join(f'<li>{x}</li>' for x in l)+f'</ul><a class="btn{"" if i==1 else " btn--line"}" href="#contacto" data-need="Pack {n}">Quiero {n}</a></article>'
    return o
def seccion_packs(t,sub=''): return f'''<section class="sec" id="packs"><div class="wrap"><h2>{t}</h2>{sub}<div class="pago" role="group" aria-label="Forma de pago"><button type="button" data-pago="unico" aria-pressed="true">Pago único</button><button type="button" data-pago="cuota" aria-pressed="false">Sin pago inicial</button></div><p class="pago-n" id="pago-n" aria-live="polite">50 % al empezar y 50 % a la entrega. La cuota no tiene permanencia.</p><div class="packs">{packs()}</div><p class="peq">Precios exentos de IGIC. El dominio y el código son tuyos. Lo que inviertes en anuncios no está incluido en Dominio Local: lo pagas directamente a Google y decides cuánto.</p></div></section>'''
PROC='''<section class="sec" id="proceso"><div class="wrap"><h2>De la primera llamada a la web publicada</h2><ol class="pasos"><li><strong>15 minutos</strong><p>Hablamos por videollamada. Me cuentas qué obras quieres y en qué zona trabajas.</p></li><li><strong>Antes de pagar</strong><p>Te enseño una muestra de tu web con el nombre y las fotos de tu empresa. Si no te convence, lo dejamos ahí.</p></li><li><strong>De 2 a 4 semanas</strong><p>La construyo, conecto tu ficha de Google y la publico. Tú sigues con tus obras y solo me pasas fotos y datos.</p></li></ol></div></section>'''
OPI='''<section class="sec reviews" id="opiniones" hidden><div class="wrap head"><span class="tag">OPINIONES</span><h2>Lo que dicen nuestros clientes</h2></div><div class="reviews-viewport"><div class="reviews-track" id="reviews-track"></div></div></section>'''
SU=[('Redes sociales','desde 80 €/mes','Creo y publico contenido y reels en Instagram, Facebook y TikTok, con un calendario que ves antes de cada mes.',[('Presencia constante en tus redes','80 €/mes'),('Más contenido, reels y crecimiento','150 €/mes'),('Gestión integral de tus redes','300 €/mes')]),
('Ficha de Google Business','desde 50 €/mes','Tu ficha al día para que aparezcas en Google Maps cuando te buscan cerca.',[('Ficha optimizada y al día','50 €/mes'),('Publicaciones, fotos y respuesta a reseñas','100 €/mes')]),
('Mantenimiento de tu web','desde 40 €/mes','Para la web que ya tienes, la haya hecho quien la haya hecho.',[('Actualizaciones, seguridad y copias','40 €/mes'),('Lo anterior más cambios de contenido','80 €/mes'),('Lo anterior más mejoras y soporte prioritario','150 €/mes')])]
PLACA='<details><summary>Placas NFC de reseñas<em>con tu marca</em><i class="mas" aria-hidden="true"></i></summary><div class="det"><p>Tus clientes acercan el móvil a la placa y se abre tu ficha de Google para dejar la reseña. <a class="tlink" href="#contacto" data-need="Placas NFC">Pedir mis placas</a></p></div></details>'
su=''.join(f'<details><summary>{a}<em>{b}</em><i class="mas" aria-hidden="true"></i></summary><div class="det"><p>{c}</p><dl>'+''.join(f'<div><dt>{x}</dt><dd>desde {y}</dd></div>' for x,y in l)+'</dl></div></details>' for a,b,c,l in SU)
def mini(k): return foto(k,'h','','(max-width:899px) 40vw, 260px',ws=(800,))
oficios='<ul class="of">'+''.join(f'<li><a href="/{v[0]}"><strong>{v[1]}</strong><span>{v[4]}</span>{mini(k)}</a></li>' for k,v in N.items())+'</ul>'
home=head('Páginas web para empresas de reformas y construcción | Reseñalo','Webs con SEO local para empresas de reformas, construcción y servicios de toda España. Mira la tuya antes de decidir. Desde 129 €/mes sin pago inicial.','',[NEG,{"@type":"WebSite","@id":B+"/#web","url":B+"/","name":"Reseñalo Agency","inLanguage":"es-ES","publisher":{"@id":B+"/#negocio"}},faqld(FAQ)],k='reformas')+ARCOS+nav('')+'<main id="main">'+hero('Webs que llenan<br>tu agenda de <span class="mark">obras</span>','Hago la web, el SEO local y la ficha de Google de <strong>empresas de reformas, construcción y servicios</strong>, para que el cliente que busca en tu zona te encuentre. Escribe el nombre de la tuya y mira cómo quedaría.','reformas',True)
CAS=[(CASOS[0][0],CASOS[0][1],CASOS[0][2]),(CASOS[1][0],CASOS[1][1],CASOS[1][2].replace('caida"><b>','caida"><svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#7b879c" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9.2"/><path d="M8.4 9.4v.4M15.6 9.4v.4M8.3 16.2c2-2.2 5.4-2.2 7.4 0"/></svg><b>')),(CASOS[2][0],CASOS[2][1],CASOS[2][2].replace('<u>Pinche aquí','<em>foto_obra_03.jpg</em><u>Pinche aquí')),(CASOS[3][0],CASOS[3][1],CASOS[3][2])]
def on(i): return ' on' if i==0 else ''
WEBS=['','','https://www.artepersasl.com/','https://mychesteticaybelleza.com/','https://cafeteriatascaelramal.com/']
def obra(i):
    im,t,p=OB[i]; t=re.sub('<.*?>','',t); im=re.sub(r'sizes="[^"]*"','sizes="(max-width:620px) 72vw, (max-width:1020px) 42vw, 380px"',im)
    u=WEBS[i]
    return (f'<a class="ob" href="{u}"{X}>' if u else '<article class="ob">')+f'<figure>{im}</figure><h3>{t}</h3><p>{p}</p>'+('<span class="ir">Visitar la web</span></a>' if u else '</article>')
OB=[(x[0],x[1],y) for x,y in zip(OB,['Alquiler de andamios y encofrados en Punta Cana, con presupuesto y WhatsApp siempre a mano.','Láminas de control solar en Tenerife. Una sola página pensada para que llamen.','Alfombras hechas a mano en Santa Cruz desde 1974, con catálogo por estilos.','Cejas, pestañas y depilación, con precios a la vista y cita online.','Tasca de Tejina con la carta en fotos y la web en cinco idiomas.'])]
AV=[('M4 5h16v11H9l-5 4z','Nueva solicitud','Reforma de baño en Getafe'),('M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a1 1 0 0 1-1 1A15 15 0 0 1 4 5a1 1 0 0 1 1-1z','Llamada desde la web','Leganés, hace 2 minutos'),('M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L12 16.9l-5.2 2.8 1-5.9L3.500 9.700l5.900-.8z','Reseña nueva en Google','Cocina entregada el lunes')]
home+=f"""
<section class="sec" id="problema"><div class="wrap"><h2>Esto es lo que ve hoy quien te busca</h2><div class="ve" id="ve"><div class="ve-l">"""+''.join(f'<div class="ve-b{on(i)}"><h3><button type="button" aria-expanded="{"true" if i==0 else "false"}" aria-controls="ve-{i}">{a}</button></h3><div class="ve-p" id="ve-{i}"><p>{b}</p></div></div>' for i,(a,b,_) in enumerate(CAS))+'</div><div class="ve-e" data-i="0" aria-hidden="true"><i></i><i></i><i></i><i></i><div class="tel">'+''.join(x[2].replace('class="pant','class="pant'+on(i)) for i,x in enumerate(CAS))+"""</div></div></div></div></section>
<section class="sec" id="trabajos"><div class="wrap"><div class="tr-top"><h2>Webs que ya están trabajando</h2><p class="lead">Cada una se diseñó para su negocio. Ninguna comparte plantilla con otra.</p></div><div class="obras">"""+''.join(obra(i) for i in range(5))+"""<a class="ob ob--tu" href="#inicio"><figure><b>La siguiente,<br><span class="mark">la tuya</span></b></figure><h3>Tu empresa</h3><p>Escribe el nombre y mira cómo quedaría antes de decidir nada.</p><span class="ir">Ver mi web de muestra</span></a></div></div></section>
"""+f'''<section class="sec" id="oficios"><div class="wrap"><div class="tr-top"><h2>Cada oficio se busca de una manera</h2><p class="lead">Entra en el tuyo y mira qué debería tener tu web para que te llamen.</p></div>{oficios}</div></section>
{seccion_packs('Tres packs con el precio a la vista')}
<section class="inf" id="informe"><div class="wrap inf-g"><div><h2>Cada mes sabes qué te ha dado la web</h2><p class="lead">Con el pack Captación te llega un informe que se lee en un minuto.</p><a class="btn" href="#contacto" data-need="Pack Captación">Quiero Captación</a></div>
<div class="rep" id="rep"><div class="rep-t"><div class="rep-m" role="group" aria-label="Qué ver en el informe"><button type="button" aria-pressed="true" data-v="4,7,9,14,18,23" data-l="llamadas desde la web en marzo">Llamadas</button><button type="button" aria-pressed="false" data-v="2,4,5,8,11,14" data-l="solicitudes de presupuesto en marzo">Solicitudes</button><button type="button" aria-pressed="false" data-v="1,2,2,4,5,6" data-l="reseñas nuevas en marzo">Reseñas</button></div><span class="rep-e">Ejemplo con datos inventados</span></div>
<p class="rep-n" aria-live="polite"><b>23</b><span>llamadas desde la web en marzo</span></p>
<div class="rep-c" aria-hidden="true">{''.join(f'<div><i style="--i:{i};--v:{v}"></i>{m}</div>' for i,(m,v) in enumerate(zip(('Oct','Nov','Dic','Ene','Feb','Mar'),(.17,.3,.39,.61,.78,1))))}</div>
<div class="avisos" aria-hidden="true">{''.join(f'<p class="a{i}"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="{d}"/></svg><b>{t}</b><span>{x}</span></p>' for i,(d,t,x) in enumerate(AV))}</div></div></div></section>
{PROC}
{OPI}
<section class="sec" id="jacobo"><div class="wrap jp"><img src="/assets/img/jacobo-pons-480.webp" srcset="/assets/img/jacobo-pons-480.webp 480w, /assets/img/jacobo-pons-800.webp 800w" sizes="(max-width:899px) 92vw, 560px" width="800" height="1000" loading="lazy" decoding="async" alt="Jacobo Pons, fundador de Reseñalo Agency, en el puerto de Tenerife"><div><h2>Soy Jacobo y hablarás siempre conmigo</h2><p>Llevo Reseñalo Agency desde Tenerife. Hago webs para empresas de reformas, construcción y servicios, y también las placas NFC con las que sus clientes les dejan reseñas en Google.</p><p>Trabajo con empresas de toda España por videollamada y WhatsApp. Me llamas a mí el primer día y me llamas a mí cuando la web lleva un año publicada.</p><a class="btn" href="{wa('Hola Jacobo, me interesa una web para mi negocio')}"{X}>Escribirme por WhatsApp</a></div></div></section>
<section class="sec" id="servicios"><div class="wrap dos"><div><h2>¿Ya tienes web?</h2><p class="lead" style="margin-top:20px">Contrata solo lo que te falta. Sin permanencia: te das de baja con un mes de aviso.</p></div><div class="su">{su}{PLACA}</div></div></section>
{guias()}
<section class="sec" id="dudas"><div class="wrap">{faqh("Lo que me suelen preguntar",FAQ,[("La web",[0,5,6,3,7]),("Precio y pagos",[1,2,4,8])])}</div></section>'''
home+=contacto('Mira tu web antes de decidir y llena tu <span class="mark">agenda</span>','Dime cómo se llama tu empresa. Preparo la muestra y te la enseño en una videollamada de 15 minutos, gratis.')+'</main>'+FOOT
open('out/index.html','w').write(nb(home))
# ---------------- OFICIOS
D={
'reformas':dict(t='Página web para empresas de reformas | Reseñalo',d='Diseño web y SEO local para empresas de reformas: galería de antes y después, páginas de baños, cocinas e integrales por municipio. Desde 129 €/mes.',
h='Páginas web para empresas de reformas',l='Quien va a meter obreros en su casa quiere ver antes cómo trabajas. Tu web le enseña tus obras y le deja pedir presupuesto en un minuto.',
bh='Una página para cada cosa que te piden',b=[('«reforma baño precio»','Una página de baños con fotos tuyas, qué incluye la obra, cuánto dura y de qué depende el precio.'),('«reformas integrales Alcorcón»','Una página por municipio donde trabajas, con obras hechas allí. Si no tienes ninguna todavía, se cuenta cómo atiendes esa zona.'),('«cambiar bañera por plato de ducha»','La puerta de entrada de muchos clientes. Es una obra pequeña que se enseña con dos fotos y un plazo.')],
th='Lo que tiene que enseñar tu web',x=[('El mismo ángulo, antes y después','Dos fotos hechas desde el mismo sitio explican tu trabajo mejor que un texto. Te digo cómo hacerlas con el móvil en la próxima obra.'),('Qué pasa con la casa mientras tanto','El polvo, los vecinos, si se puede seguir viviendo dentro, quién retira el escombro. Son las dudas que frenan la llamada, y casi ninguna web las responde.'),('Un presupuesto fácil de pedir','El cliente marca qué estancia quiere reformar, los metros aproximados y adjunta fotos por WhatsApp. Tú llegas a la visita sabiendo de qué se trata.')],
f=[('No tengo buenas fotos de mis obras. ¿Qué hacemos?','Empezamos con las que tengas en el móvil, eligiendo las mejores y corrigiendo la luz. Después vas sumando las de cada obra nueva.'),('¿Pongo precios en la web?','Recomiendo explicar de qué depende el precio y, si te sientes cómodo, dar un «desde» por tipo de reforma. Filtra a quien solo está mirando.'),('¿Puedo salir en varios municipios?','Sí, con el pack Captación, que incluye páginas por municipio y por servicio. Google decide las posiciones y nadie puede garantizarte la primera.')],c='¿Vemos cómo quedaría la tuya?'),
'construccion':dict(t='Página web para constructoras y obra nueva | Reseñalo',d='Diseño web para empresas de construcción: ficha de cada proyecto, solvencia a la vista y formulario por tipo de obra. Trabajo con toda España.',
h='Páginas web para empresas de construcción',l='Nadie encarga una casa en una tarde. Tu web tiene que aguantar semanas de comparaciones y seguir dando confianza cada vez que vuelven a mirarla.',
bh='Quién te busca y qué espera encontrar',b=[('«constructora chalet Málaga»','Una familia con parcela. Quiere ver viviendas terminadas, quién las proyectó y qué parte hiciste tú.'),('«empresa rehabilitación fachadas»','Un administrador de fincas que tiene que llevar tres presupuestos a la junta. Le ayuda un documento que pueda reenviar.'),('El nombre de tu empresa','El arquitecto o promotor que ya te conoce y comprueba quién eres antes de contar contigo. Aquí pesa que la web esté cuidada y al día.')],
th='Una ficha por proyecto',x=[('Datos de obra, además de fotos','Superficie, plazo, ubicación, sistema constructivo y equipo técnico. Es lo que lee quien sabe de construcción, y Google también lo entiende.'),('Tu solvencia, fácil de comprobar','Seguros, registros y clasificaciones que tengas, en un solo sitio y con su número. Si no los tienes, no se ponen.'),('Contactos separados por tipo de obra','Obra nueva, ampliación y rehabilitación no necesitan las mismas preguntas. El formulario cambia según lo que elige el cliente.')],
f=[('Trabajamos casi siempre para otros profesionales. ¿Nos sirve una web?','Sí, como carta de presentación. Un arquitecto que te recomienda a su cliente necesita un enlace que enseñar.'),('¿Se puede tener un área con documentos para descargar?','Sí. Un dosier de empresa en PDF y fichas de proyecto. Si necesitas algo con usuarios y contraseñas se presupuesta aparte.'),('¿Quién escribe los textos?','Los escribo yo a partir de una llamada contigo y de la información de cada obra. Tú los revisas antes de publicar.')],c='¿Me enseñas tus obras?'),
'tejados':dict(t='Página web para tejados e impermeabilización | Reseñalo',d='Webs para empresas de tejados, cubiertas e impermeabilización: llamada a un toque, urgencias por goteras y páginas por zona. Desde 129 €/mes.',
h='Páginas web para empresas de tejados e impermeabilización',l='Cuando entra agua por el techo, el cliente busca desde el móvil y llama. Tu web tiene que cargar rápido y poner el teléfono delante.',
bh='Dos clientes que buscan distinto',b=[('«reparar goteras urgente»','Tiene un cubo en el salón. Necesita ver tu zona, tu horario y un botón para llamar. El resto le sobra.'),('«impermeabilizar terraza precio m2»','Está comparando. Quiere saber qué sistemas usas, cuánto duran y qué garantía das por escrito.'),('«cambiar tejado casa antigua»','Es la obra grande. Aquí convencen las fotos del proceso, desde que se levanta la teja hasta que se remata la cumbrera.')],
th='Lo que casi nadie puede ver desde la calle',x=[('Fotos desde arriba','El dueño de la casa no sube al tejado. Un antes y después tomado desde la cubierta le enseña un problema que no sabía que tenía.'),('Los materiales, explicados en claro','Teja, pizarra, panel sándwich, tela asfáltica, poliuretano. Una explicación corta de cuándo conviene cada uno te ahorra media visita.'),('Preparada para los días de lluvia','El botón de llamada siempre a la vista en el móvil y un mensaje de WhatsApp ya escrito para que te manden la foto de la gotera.')],
f=[('Solo quiero trabajos grandes, no parches. ¿Se puede filtrar?','Sí. Se quita la parte de urgencias y el formulario pregunta por superficie y tipo de cubierta antes de enviarse.'),('¿Me conviene hacer anuncios en Google?','Para goteras y urgencias puede funcionar, porque quien busca necesita resolverlo ya. Lo valoramos en la llamada según tu zona y tu margen por trabajo.'),('¿Y si trabajo en varias provincias?','Se crea una página para cada zona donde de verdad atiendes, con sus trabajos y sus tiempos de llegada.')],c='¿Preparamos la tuya antes de las próximas lluvias?'),
'piscinas':dict(t='Página web para empresas de piscinas | Reseñalo',d='Diseño web para constructores de piscinas y mantenimiento: galería por tipo de piscina, solicitudes con medidas y SEO local por zona.',
h='Páginas web para empresas de piscinas',l='Una piscina se imagina mucho antes de encargarla. Tu web enseña las que has hecho y recoge los datos de la parcela para que presupuestes sin perder viajes.',
bh='La temporada empieza en el buscador',b=[('«construir piscina precio»','Quiere una idea de presupuesto. Una página que explique qué cambia el precio (tamaño, terreno, revestimiento) le lleva a pedir el suyo.'),('«reformar piscina gresite»','La piscina ya existe y pierde agua o se ha quedado vieja. Funciona bien enseñar el vaso vacío y el resultado lleno.'),('«mantenimiento piscinas comunidad»','Es un contrato que se repite cada año. Necesita su propia página, con lo que incluye cada visita y quién responde en agosto.')],
th='Lo que ayuda a decidirse',x=[('Una galería por tipo de piscina','De obra, prefabricada, desbordante, de arena. El cliente encuentra la que se parece a la suya sin pasar por cuarenta fotos mezcladas.'),('El calendario, contado desde el verano','Permisos, excavación, vaso, revestimiento y llenado. Al ver los plazos entiende por qué le conviene llamarte en invierno.'),('Solicitudes con medidas','Metros disponibles, acceso para la máquina, pendiente y fotos de la parcela. Descartas lo inviable antes de coger el coche.')],
f=[('Hago construcción y mantenimiento. ¿Una web o dos?','Una, con las dos partes bien separadas. El cliente de mantenimiento de hoy es el que reforma su piscina dentro de unos años.'),('¿Cuándo conviene tenerla lista?','Cuanto antes de la primavera, mejor. Google tarda en colocar páginas nuevas, así que el trabajo de SEO local rinde más si empieza en otoño o invierno.'),('¿Podéis usar los renders de mis proyectos?','Sí, siempre que se indique que son renders. Mezclados con fotos de piscinas terminadas funcionan muy bien.')],c='¿Vemos tu próxima temporada?')}

D.update({
'electricistas':dict(t='Página web para electricistas | Reseñalo',d='Webs para electricistas e instaladores: urgencias a un toque, boletines, cuadros y punto de recarga, con SEO local por zona. Desde 129 €/mes.',
h='Páginas web para electricistas',l='A quien se le va la luz a las nueve de la noche no le interesa tu historia. Quiere saber si atiendes su calle y a qué número llama.',
bh='Tres búsquedas, tres prisas',b=[('«electricista urgente cerca»','Busca desde el móvil, con poca batería y a oscuras. Necesita tu zona, tu horario real y el botón de llamar.'),('«boletín eléctrico precio»','Se muda o cambia la potencia y la compañía se lo pide. Una página que explique qué es y qué tiene que preparar te trae trabajos rápidos.'),('«instalar cargador coche garaje comunidad»','Tiene dudas con los vecinos, la potencia y las ayudas. Quien se las aclara suele quedarse con la instalación.')],
th='Lo que da confianza antes de abrir la puerta',x=[('Tu habilitación, a la vista','Si eres instalador autorizado, el número va en la web. Es una comprobación de diez segundos que te separa de quien trabaja sin papeles.'),('Horario de urgencias sin letra pequeña','Qué días atiendes, hasta qué hora y si el desplazamiento se cobra aparte. Evita discusiones al llegar.'),('Cuadros y registros, bien fotografiados','Un cuadro ordenado y rotulado enseña cómo trabajas incluso a quien no entiende de electricidad.')],
f=[('No quiero que me llamen de madrugada. ¿Se puede evitar?','Sí. La web muestra el botón de llamada en tu horario y el resto del tiempo ofrece WhatsApp o un formulario.'),('Trabajo mucho para administradores de fincas. ¿Tiene sentido una página para ellos?','Mucho. Piden cosas distintas: tiempos de respuesta, facturación y mantenimiento de zonas comunes. Merecen su propio apartado.'),('¿Me sirve si estoy yo solo?','Sí. El pack Presencia está pensado para eso: una web clara y tu ficha de Google en orden.')],c='¿Encendemos la tuya?'),
'fontaneros':dict(t='Página web para fontaneros y desatascos | Reseñalo',d='Webs para fontaneros: fugas, atascos y calentadores con llamada a un toque, y páginas por barrio o municipio. Desde 129 €/mes.',
h='Páginas web para fontaneros',l='Hay agua en el suelo y alguien buscando con el móvil en la mano. Tu web tiene unos segundos para que te llame a ti.',
bh='De la fuga al cambio de instalación',b=[('«fontanero urgente» y el barrio','Compite quien aparece en el mapa y contesta. La ficha de Google pesa aquí tanto como la web.'),('«atasco fregadero»','Muchos prueban primero con un remedio casero. Una guía honesta de qué pueden intentar, y cuándo parar, acaba en llamada.'),('«cambiar tuberías piso antiguo»','No hay prisa y sí un presupuesto importante. Quiere saber cuánta pared se rompe y cuántos días estará sin agua.')],
th='Detalles que ahorran llamadas perdidas',x=[('Qué hacer mientras llegas','Dónde está la llave de paso y cómo cerrarla. Le resuelves el susto y ya sabe quién va a ir a su casa.'),('Precio del desplazamiento','Decirlo por adelantado quita la desconfianza más habitual del gremio y filtra a quien solo pregunta.'),('Fotos por WhatsApp antes de salir','Un mensaje ya preparado para que te manden la avería. Llegas con la pieza en la furgoneta.')],
f=[('Dependo de plataformas que me cobran por contacto. ¿Esto las sustituye?','No de un día para otro. La idea es que cada vez más clientes te lleguen directos, sin comisión, y puedas elegir cuánto usas las plataformas.'),('¿Una web por cada servicio?','Una sola, con páginas separadas para fugas, atascos, calentadores y reformas de instalación.'),('¿Cómo consigo más reseñas?','Pidiéndolas al terminar, con el problema recién resuelto. El pack Captación incluye las placas NFC para hacerlo en el momento.')],c='¿Que te llamen a ti primero?'),
'climatizacion':dict(t='Página web para climatización y aire acondicionado | Reseñalo',d='Webs para instaladores de aire acondicionado, aerotermia y calefacción: presupuestos con datos, mantenimientos y SEO local.',
h='Páginas web para empresas de climatización',l='En julio no das abasto y en octubre el teléfono se calla. Una buena web reparte el trabajo y te trae mantenimientos el resto del año.',
bh='Lo que se busca en cada estación',b=[('«instalar aire acondicionado precio»','Llega con la primera ola de calor. Quiere una idea de coste según los metros, los splits y dónde va la máquina exterior.'),('«aerotermia merece la pena»','Lee mucho antes de pedir presupuesto. Una explicación con casos en tu clima vale más que una ficha del fabricante.'),('«mantenimiento aire acondicionado oficina»','Lo busca una empresa que quiere una factura al año y ningún disgusto. Es la parte más estable de tu negocio.')],
th='Una web que presupuesta contigo',x=[('Las preguntas que ya haces por teléfono','Metros, orientación, planta, número de estancias y foto de la fachada. El formulario las hace por ti.'),('Marcas con las que trabajas','Las que instalas y las que reparas, que no siempre son las mismas. Mucha gente busca por la marca de su aparato.'),('Avisos de temporada','Un mensaje en portada que cambia: revisión en primavera, instalación en verano, calefacción en otoño.')],
f=[('En verano no puedo coger más trabajo. ¿Para qué quiero más visitas?','Para elegir. Con más solicitudes te quedas las instalaciones que te interesan y das cita a los mantenimientos fuera de temporada.'),('¿Puedo vender equipos desde la web?','Se puede, aunque es otro proyecto. Lo habitual es enseñar equipos orientativos y cerrar la venta con la instalación incluida.'),('¿Cuándo empiezo para llegar al verano?','En invierno. Google necesita tiempo para colocar páginas nuevas.')],c='¿La dejamos lista antes del calor?'),
'solar':dict(t='Página web para empresas de placas solares | Reseñalo',d='Webs para instaladores de placas solares y autoconsumo: dudas resueltas, instalaciones reales y solicitudes con consumo y tejado.',
h='Páginas web para empresas de placas solares',l='Quien pone placas ya ha oído muchas promesas. Tu web gana cuando explica las cuentas con calma y enseña instalaciones que se pueden ir a ver.',
bh='Un cliente que pregunta mucho',b=[('«placas solares para casa precio»','Compara varias ofertas que no se parecen entre sí. Ayúdale a saber qué mirar: potencia, inversor, estructura, legalización.'),('«placas solares comunidad de vecinos»','Tiene que convencer a otros. Un resumen que pueda llevar a la junta adelanta la decisión.'),('«batería solar compensa»','Suele tener ya una instalación. Es una ampliación con un cliente que entiende de qué hablas.')],
th='Cuentas claras, sin humo',x=[('Instalaciones reales, con datos','Municipio, número de paneles, potencia y foto del tejado. Con permiso del cliente, también lo que produce.'),('Solicitudes con la factura','El cliente adjunta su última factura y marca dónde está el tejado. Tu primera propuesta ya sale ajustada.'),('Qué pasa después de instalar','Legalización, compensación, garantías y a quién llamar si algo falla. Es la pregunta que más frena la firma.')],
f=[('¿Ponemos un simulador de ahorro?','Se puede, si las hipótesis quedan a la vista. Un simulador que exagera te trae visitas enfadadas.'),('¿Y las subvenciones?','Cambian a menudo. Conviene una página con la fecha de revisión visible y un enlace a la convocatoria oficial.'),('Compito con empresas nacionales. ¿Tengo opciones?','En búsquedas de tu municipio, sí. Tienes algo que ellas no enseñan: tejados de tu zona y una persona que responde después.')],c='¿Enseñamos tus tejados?'),
'ventanas':dict(t='Página web para ventanas, aluminio y PVC | Reseñalo',d='Webs para carpinterías de aluminio y PVC: ventanas, cerramientos y puertas, con solicitud por medidas y SEO local por municipio.',
h='Páginas web para ventanas, aluminio y PVC',l='Tu cliente no sabe de perfiles ni de roturas térmicas. Sabe que entra frío y que oye la calle. La web tiene que hablarle de eso.',
bh='Empieza por su problema',b=[('«ventanas aislantes ruido calle»','Duerme mal. Le interesa cuánto lo va a notar y qué vidrio lo consigue, contado en claro.'),('«cerrar terraza precio»','Quiere ganar una habitación y no sabe si necesita permiso. Contestar a eso primero te diferencia de quien solo enseña fotos.'),('«cambiar ventanas piso Getafe»','Compara tres presupuestos del barrio. Ver ventanas puestas en edificios como el suyo inclina la balanza.')],
th='Enseñar un producto que casi no se ve',x=[('Desde dentro y desde fuera','La misma ventana en las dos caras, antes y después. Se aprecia el remate, que es donde se nota el oficio.'),('PVC o aluminio, comparados sin truco','Una tabla corta con cuándo conviene cada uno. Si vendes los dos, puedes permitirte ser sincero.'),('Presupuesto por huecos','Número de ventanas, medidas aproximadas y tipo de apertura. Con eso das una horquilla antes de ir a medir.')],
f=[('El fabricante ya me da un catálogo. ¿No basta con eso?','El catálogo lo tienen todos sus distribuidores. Lo que nadie más tiene son tus instalaciones y tus remates.'),('¿Puedo separar particulares y obra?','Sí. Un constructor pide plazos y tarifas por volumen; un particular, tranquilidad. Van en páginas distintas.'),('Tengo exposición. ¿Cómo hago que venga gente?','Con la ficha de Google bien puesta, fotos del local y un botón para pedir cita. Las visitas a la exposición también se piden desde la web.')],c='¿Abrimos la tuya?'),
'pintores':dict(t='Página web para pintores y empresas de pintura | Reseñalo',d='Webs para pintores: interiores, fachadas y comunidades, con presupuesto por metros y fotos por WhatsApp. SEO local por zona.',
h='Páginas web para pintores',l='Todo el mundo cree que pintar es barato hasta que ve un trabajo mal hecho. Tu web enseña la diferencia antes de hablar de precio.',
bh='Trabajos distintos, páginas distintas',b=[('«pintar piso 80 metros precio»','La búsqueda más repetida del oficio. Explica qué entra en el precio: preparación, manos, techos, muebles.'),('«quitar gotelé»','Tiene miedo al polvo y a los días de obra. Un vídeo corto del proceso le quita la mitad de las dudas.'),('«pintar fachada comunidad»','Presupuesto grande y decisión lenta. Pide medios, seguros y referencias de otros edificios.')],
th='Que se note el oficio',x=[('Los bordes, de cerca','Encuentros con el techo, enchufes, rodapiés. Una foto de detalle vende más que diez salones vacíos.'),('Cómo dejas la casa','Qué cubres, cómo lijas y quién limpia al acabar. Es lo que recuerda un cliente cuando te recomienda.'),('Presupuesto en dos fotos','Metros aproximados, estado de la pared y un par de fotos por WhatsApp. Contestas en minutos, sin visita previa.')],
f=[('Me piden siempre lo más barato. ¿Una web cambia eso?','Ayuda. Cuando el cliente entiende qué incluye tu precio, deja de compararte solo por el total.'),('¿Pongo tarifas por metro?','Un «desde» con lo que incluye funciona bien. Aclara siempre qué lo encarece: gotelé, humedades, altura.'),('¿Me interesa salir en redes también?','El antes y después de pintura funciona muy bien en vídeo. Puedo llevarlas aparte, o aprovechar el mismo material en la web.')],c='¿Le damos la primera mano?')})
def cuota(t,sub):
    x=seccion_packs(t,sub).replace('data-pago="unico" aria-pressed="true"','data-pago="unico" aria-pressed="false"').replace('data-pago="cuota" aria-pressed="false"','data-pago="cuota" aria-pressed="true"').replace('50 % al empezar y 50 % a la entrega. La cuota no tiene permanencia.</p>','Compromiso de 24 meses, con la web y el mantenimiento incluidos.</p>')
    return re.sub(r'(data-cuota="([^"]*)")>[^<]*<',lambda m:m[1]+'>'+m[2]+'<',x)
COM=[FAQ[0],FAQ[5],FAQ[6],FAQ[2]]
INC=['Ficha de Google Business puesta a punto','Dominio, hosting y copias de seguridad incluidos','El dominio y el código, a tu nombre']
OBN={'construccion':[0,2,4],'solar':[1,0,2]}
for k,v in D.items():
    w=W[k];u=P[k][0]; pu=f'{B}/{u}'; tn=P[k][1]
    v['f']=[(a.replace('¿Podéis','¿Puedes'),b.replace('¿Podéis','¿Puedes')) for a,b in v['f']]
    q=v['f']+COM
    ld=[{"@type":"Service","@id":pu+"#servicio","name":v['h'],"serviceType":"Diseño web y SEO local","description":v['d'],"provider":{"@id":B+"/#negocio"},"areaServed":{"@type":"Country","name":"España"},"offers":{"@type":"AggregateOffer","lowPrice":1490,"highPrice":4490,"priceCurrency":"EUR"}},{k2:NEG[k2] for k2 in ('@type','@id','name','url','telephone','address','image','logo')},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Inicio","item":B+"/"},{"@type":"ListItem","position":2,"name":tn,"item":pu}]},faqld(q)]
    ot=''.join(f'<a href="/{N[o][0]}">{mini(o)}<span>{P[o][1].split(' e ')[0]}</span></a>' for o in N if o!=k)
    h=head(v['t'],v['d'],u,ld,f'og-{k}.jpg',k)+ARCOS+nav('').replace('#oficios','#otros').replace('"#opiniones','"/#opiniones')+'<main id="main">'+hero(w['h1'],w['l'],k)
    h+=f"""
<section class="sec" id="clientes"><div class="wrap"><h2>{w['c']}</h2><div class="gf">"""+''.join(f'<article class="gf-i">{foto(k,q2,t+": ejemplo de foto para la web","(max-width:899px) 92vw, "+("760px" if i==0 else "540px"),ws=(700,1200) if i==0 else (700,),wh=(1200,900))}<div><p class="gf-b"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.500 15.500L21 21"/></svg>{b}</p><h3>{t}</h3><p>{x}</p></div></article>' for i,(q2,(b,t,x)) in enumerate(zip('abc',w['t'])))+f"""</div></div></section>
<section class="sec" id="incluye"><div class="wrap inc"><div class="mo" data-f="{w['f']}" style="--ac:{w['ac']};--pos:{w['pos']}" aria-hidden="true"><div class="mo-s"><div class="mo-h">{foto(k,'h','','320px',ws=(800,))}<b data-n>Tu empresa</b><p class="d-t">{w['T']}</p><span>Llamar ahora</span></div><div class="mo-l">{''.join(f'<figure>{foto(k,z,"","280px",ws=(700,),wh=(700,525))}<figcaption>{t[1]}</figcaption></figure>' for z,t in zip('abc',w['t']))}</div></div><i class="mo-w"></i></div>
<div><h2>{w['dt']}</h2><ul class="inc-l">{''.join(f'<li>{x}</li>' for x in w['di']+INC)}</ul><a class="btn" href="#inicio">Ver mi web gratis</a></div></div></section>
<section class="sec" id="trabajos"><div class="wrap"><div class="tr-top"><h2>Webs que ya están publicadas</h2><p class="lead">Negocios reales, cada uno con su propio diseño.</p></div><div class="obras">"""+''.join(obra(i) for i in OBN.get(k,[0,1,2]))+"""</div></div></section>
"""+cuota(w['pr'],'<p class="lead pk-s">Tu web, desde 129 €/mes sin pago inicial. Haz la cuenta con tu próximo encargo.</p>')+PROC+f"""
<section class="sec" id="dudas"><div class="wrap">{faqh("Antes de decidirte",q)}</div></section>
{guias()}
<section class="sec" id="otros"><div class="wrap"><h2 class="ot-h">Otros oficios</h2><nav class="ot" aria-label="Otros oficios">{ot}</nav></div></section>"""+contacto(w['fin'],'Dime cómo se llama tu empresa. Te preparo una muestra y la vemos en una videollamada de 15 minutos, gratis.',k)+'</main>'+FOOT
    open('out/'+u,'w').write(nb(h))
# ---------------- GUIAS Y SOBRE
FECHA='2026-12-24'
MIGA=lambda n,u:{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Inicio","item":B+"/"},{"@type":"ListItem","position":2,"name":n,"item":B+"/"+u}]}
NC={x:NEG[x] for x in ('@type','@id','name','alternateName','url','telephone','email','address','image','logo','sameAs','founder')}
CTA=f'<aside class="gu-c"><p><strong>¿Quieres ver cómo quedaría la tuya?</strong> Te preparo una muestra gratis con el nombre de tu empresa.</p><a class="btn" href="/#inicio">Ver mi web gratis</a></aside>'
def firma(): return '<div class="gu-f"><img src="/assets/img/jacobo-pons-480.webp" width="52" height="52" alt=""><p>Por <a href="/sobre-resenalo.html">Jacobo Pons</a>, fundador de Reseñalo Agency<br><time datetime="2026-12-24">24 de diciembre de 2026</time></p></div>'
def art(h1,r,cuerpo,img,fi=True): return f'<main id="main"><article class="wrap gu"><header>{"<p class=miga><a href=/>Inicio</a> / Guías</p>" if fi else ""}<h1>{h1}</h1>{firma() if fi else ""}</header>{img}<div class="gu-b"><p class="gu-r">{r}</p>{cuerpo}{CTA}</div></article>'
for g in G:
    u=g['f'];pu=f'{B}/{u}'
    ld=[{"@type":"Article","@id":pu+"#articulo","headline":g['h'],"description":g['d'],"inLanguage":"es-ES","datePublished":FECHA,"dateModified":FECHA,"image":f"{B}/assets/img/foto-{g['k']}-{g['q']}-700.webp","mainEntityOfPage":pu,"author":{"@type":"Person","@id":B+"/sobre-resenalo.html#jacobo","name":"Jacobo Pons Bencomo","url":B+"/sobre-resenalo.html"},"publisher":{"@id":B+"/#negocio"}},NC,MIGA(g['n'],u)]
    im=foto(g['k'],g['q'],'','(max-width:860px) 94vw, 820px',ws=(700,),cls='gu-i',lazy=False,wh=(700,525))
    h=head(g['t'],g['d'],u,ld,f"og-{g['k']}.jpg")+ARCOS+nav('/').replace('href="#inicio"','href="/#inicio"').replace('href="#contacto"','href="/#contacto"')+art(g['h'],g['r'],g['c'],im)+guias('Sigue leyendo',g)+'</main>'+FOOT
    open('out/'+u,'w').write(nb(h).replace(' id="guias"',''))
u='sobre-resenalo.html'
ld=[{"@type":"AboutPage","@id":B+"/"+u,"url":B+"/"+u,"name":"Quiénes somos","about":{"@id":B+"/#negocio"}},NEG,{"@type":"Person","@id":B+"/"+u+"#jacobo","name":"Jacobo Pons Bencomo","jobTitle":"Fundador de Reseñalo Agency","worksFor":{"@id":B+"/#negocio"},"image":B+"/assets/img/jacobo-pons-800.webp","url":B+"/"+u,"knowsLanguage":"es"},MIGA('Quiénes somos',u)]
cu='<h2>Datos de la agencia</h2>'+T(['Dato','Detalle'],[['Nombre','Reseñalo Agency (reseñalo.eu)'],['Responsable','Jacobo Pons Bencomo'],['Sede','Santa Cruz de Tenerife, Islas Canarias'],['Zona de trabajo','Toda España, por videollamada y WhatsApp'],['Especialidad','Webs y SEO local para reformas, construcción y servicios'],['Precio','Desde 129 €/mes sin pago inicial, o 1.490 € más 59 €/mes'],['Contacto',f'<a href="tel:+34619408877">+34 619 40 88 77</a> · <a href="mailto:contacto@xn--resealo-7za.eu">contacto@reseñalo.eu</a>'],['Instagram',f'<a href="https://www.instagram.com/resenalo.eu/"{X}>@resenalo.eu</a>']])
cu+='<h2>Qué hacemos</h2><ul><li>Páginas web a medida para empresas de reformas, construcción, tejados, piscinas, electricistas, fontaneros, climatización, placas solares, ventanas y pintura.</li><li>SEO local por municipio y por servicio.</li><li>Fichas de Google Business, campañas de Google Ads y redes sociales.</li><li>Placas NFC para que tus clientes dejen su reseña en Google con el móvil.</li></ul>'
cu+=f'<h2>Webs que hemos publicado</h2><ul><li><a href="https://www.artepersasl.com/"{X}>Arte Persa</a>, tienda de alfombras en Santa Cruz de Tenerife.</li><li><a href="https://mychesteticaybelleza.com/"{X}>Mych Estética y Belleza</a>, centro de estética en Santa Cruz de Tenerife.</li><li><a href="https://cafeteriatascaelramal.com/"{X}>Cafetería El Ramal</a>, tasca en Tejina.</li><li>Andamios del Este, alquiler de andamios en Punta Cana.</li><li>Solar Shark, láminas de control solar en Tenerife.</li></ul>'
cu+='<h2>Cómo trabajamos</h2><p>Hablas siempre con Jacobo. Primero ves una muestra de tu web con el nombre de tu empresa y después decides. El dominio y el código quedan a tu nombre. No prometemos el primer puesto en Google, porque nadie puede asegurarlo.</p>'
im='<img class="gu-i gu-j" src="/assets/img/jacobo-pons-480.webp" srcset="/assets/img/jacobo-pons-480.webp 480w, /assets/img/jacobo-pons-800.webp 800w" sizes="(max-width:860px) 94vw, 360px" width="800" height="1000" fetchpriority="high" alt="Jacobo Pons, fundador de Reseñalo Agency">'
h=head('Reseñalo Agency: quiénes somos y cómo trabajamos','Reseñalo Agency es una agencia de Tenerife que hace webs y SEO local para empresas de reformas, construcción y servicios de toda España.',u,ld)+ARCOS+nav('/').replace('href="#inicio"','href="/#inicio"').replace('href="#contacto"','href="/#contacto"')+art('Quiénes somos','Reseñalo Agency es una agencia web de Santa Cruz de Tenerife, fundada y dirigida por Jacobo Pons. Hace páginas web, SEO local y fichas de Google para empresas de reformas, construcción y servicios de toda España.',cu,im,False)+guias()+'</main>'+FOOT
open('out/'+u,'w').write(nb(h))
NU=[g['f'] for g in G]+[u]
LL='# Reseñalo Agency\n\n> Agencia de Santa Cruz de Tenerife que hace páginas web, SEO local y fichas de Google para empresas de reformas, construcción y servicios de toda España. Dirigida por Jacobo Pons Bencomo.\n\n- Contacto: +34 619 40 88 77 (teléfono y WhatsApp), contacto@reseñalo.eu\n- Muestra gratis de la web antes de pagar\n- Dominio y código a nombre del cliente\n\n## Precios (exentos de IGIC, diciembre de 2026)\n\n'+''.join(f"- {n}: {uu} en pago único. {a}"+(f" O {c}/mes durante 24 meses sin pago inicial." if c else '')+f" Incluye: {'; '.join(l)}.\n" for n,_,uu,c,a,b_,l in PK)+'\n## Webs por oficio\n\n'+''.join(f"- [{D[k]['h']}]({B}/{P[k][0]}): {D[k]['d']}\n" for k in D)+'\n## Guías\n\n'+''.join(f"- [{g['n']}]({B}/{g['f']}): {g['x']}\n" for g in G)+f"\n## Empresa\n\n- [Quiénes somos]({B}/{u})\n"
open('out/llms.txt','w').write(LL)
open('out/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{B}/{x}</loc><lastmod>2026-12-24</lastmod></url>\n' for x in ['']+[P[k][0] for k in P]+NU)+''.join(f'<url><loc>{B}/{x}</loc></url>\n' for x in ('aviso-legal.html','privacidad.html','cookies.html'))+'</urlset>\n')
for f in ['index.html']+[P[k][0] for k in P]+NU:
    s=open('out/'+f).read();m=re.search('<title>(.*?)</title>',s)[1];ds=re.search('name="description" content="(.*?)"',s)[1];print(f,len(s),len(m),len(ds))
