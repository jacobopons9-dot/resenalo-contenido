import json, os
os.makedirs("posts", exist_ok=True)
H = "\n\n#Tenerife #NegociosLocales #PaginasWeb #MarketingDigital #ReseñaloAgency"
CTA_W = "\n\n👉 Escríbeme por DM o por WhatsApp (enlace en el perfil) y te preparo una propuesta en 48 h."
P = {}

P["001"] = dict(service="web", caption="Tu web trabaja 24 horas al día. La pregunta es: ¿para ti o para tu competencia? 👀\n\nSi la gente entra y se va sin llamar, sin reservar y sin escribirte, no tienes un problema de visitas. Tienes un problema de web.\n\nGuarda este carrusel y revisa la tuya punto por punto." + CTA_W + H, slides=[
 dict(kind="cover", title="5 señales de que tu web te está [costando] clientes", kicker="Diseño web"),
 dict(title="1. En el móvil *se ve mal*", text="La mayoría de tus clientes te buscan desde el teléfono. Si tienen que hacer zoom para leer, se van a la siguiente opción."),
 dict(title="2. No hay un *botón claro*", text="Llamar, reservar o escribir por WhatsApp tiene que estar a **un toque**, en cualquier parte de la página."),
 dict(title="3. Tarda en *cargar*", text="Cada segundo de espera es un cliente que pierde la paciencia antes de ver lo que ofreces."),
 dict(title="4. Lleva años *sin tocarse*", text="Horarios viejos, carta desactualizada, fotos de otra época. Transmite que el negocio está abandonado."),
 dict(title="5. Google *no la encuentra*", text="Sin SEO local, quien busca tu servicio en tu zona encuentra a otro antes que a ti."),
 dict(theme="blue", title="¿Cuántas has marcado?", text="Si son 2 o más, tu web necesita una vuelta. Primera propuesta en 48 h.", button="Pide tu web ↗"),
])

P["002"] = dict(service="web", caption="La pregunta que todo el mundo hace y casi nadie responde claro: ¿cuánto cuesta una web? 💶\n\nAquí tienes mis precios de partida. Antes de empezar te doy un presupuesto cerrado, sin sorpresas, y se puede fraccionar el pago.\n\nTodo exento de IGIC." + CTA_W + H, slides=[
 dict(kind="cover", title="¿Cuánto cuesta una web para tu negocio?", text="Precios reales. Sin letra pequeña.", kicker="Precios claros"),
 dict(title="Elige según lo que *necesitas*", prices=[
   dict(name="Landing", price="500 €", desc="Una página para un servicio o una campaña."),
   dict(name="Varias páginas", price="750 €", desc="Inicio, servicios, sobre nosotros y contacto."),
   dict(name="Web completa", price="950 €", desc="A medida, con reservas o citas, blog y SEO local.", hl=True),
   dict(name="Tienda online", price="1.300 €", desc="Pagos, envíos y gestión de pedidos.")],
   note="Precios desde. Exentos de IGIC."),
 dict(title="Y además, *siempre*:", list_style="ok", list=["Presupuesto cerrado antes de empezar", "Pago fraccionado si lo necesitas", "Dominio, hosting y SSL a tu nombre", "El código es 100 % tuyo"]),
 dict(theme="blue", title="¿Cuál encaja con tu negocio?", text="Cuéntame qué necesitas y te digo qué opción te sale más a cuenta.", button="Hablar por WhatsApp", wa=True),
])

P["003"] = dict(service="nfc", caption="Tus clientes salen contentos… y se olvidan de decírselo a Google. 🙃\n\nLas reseñas pesan a la hora de elegir dónde comer, a qué peluquería ir o a quién llamar. La clave es quitarle al cliente todo el esfuerzo.\n\nCon una placa NFC acercan el móvil y se abre tu ficha de Google para dejar la reseña. Personalizada con tu marca.\n\n👉 Escríbeme por DM y te cuento cómo funciona en tu negocio." + "\n\n#Tenerife #ReseñasGoogle #PlacasNFC #RestaurantesTenerife #NegociosLocales", slides=[
 dict(kind="cover", title="Tu competencia no es mejor que tú.\nSolo tiene [más reseñas].", kicker="Google"),
 dict(title="Tus clientes están contentos.\n*Pero no se acuerdan.*", text="Casi nadie deja una reseña por iniciativa propia. No es falta de ganas: es pereza y olvido."),
 dict(kind="plate", title="La solución: *un gesto*", text="Una placa con tu marca en la mesa, la barra o el mostrador."),
 dict(title="Así de *fácil*", list=["El cliente acerca el móvil a la placa", "Se abre tu ficha de Google", "Deja su reseña en segundos"]),
 dict(theme="blue", title="¿La quieres con tu logo?", text="Personalizada con tu marca y enlazada a tu ficha de Google.", button="Escríbeme por DM"),
])

P["004"] = dict(service="web", caption="Una cosa que debería ser lo normal y no lo es: que tu web sea TUYA. 🔑\n\nHe visto muchos negocios atados a una agencia o a una plataforma, sin poder llevarse su propia web. Conmigo no funciona así:\n\n✅ El código es 100 % tuyo\n✅ Dominio, hosting y SSL a tu nombre\n✅ Sin permanencia (solo aviso con un mes de antelación)\n✅ Trato directo conmigo, por videollamada y WhatsApp" + CTA_W + H, slides=[
 dict(kind="cover", title="¿Tu web es *tuya*… o de tu agencia?", kicker="Transparencia"),
 dict(title="Lo que *no* debería pasarte", list_style="x", list=["No poder llevarte tu web a otro sitio", "El dominio a nombre de otra empresa", "Permanencias de 12 o 24 meses", "No saber ni con quién hablar"]),
 dict(title="Cómo trabajo *yo*", list_style="ok", list=["Código 100 % tuyo", "Dominio, hosting y SSL a tu nombre", "0 permanencia", "Trato 1 a 1 por videollamada y WhatsApp"]),
 dict(big="0", title="meses de permanencia", text="Te quedas porque funciona, no porque firmaste."),
 dict(theme="blue", title="Hablemos de tu negocio", text="Primera propuesta en 48 h.", button="Pide tu web ↗"),
])

P["005"] = dict(service="redes", caption="Publicar todos los días no sirve de nada si nadie acaba escribiéndote. 📱\n\nEstos son los errores que más veo en las redes de los negocios locales. ¿Te suena alguno?\n\nSi prefieres dedicarte a tu negocio y que yo me encargue de tus redes, tengo planes desde 80 €/mes, sin permanencia.\n\n👉 Escríbeme por DM." + "\n\n#Tenerife #RedesSociales #MarketingLocal #Instagram #NegociosLocales", slides=[
 dict(kind="cover", title="Publicar no es lo mismo que [vender]", kicker="Redes sociales"),
 dict(title="Error 1: *publicar sin plan*", text="Una foto cuando te acuerdas no construye nada. Hace falta constancia y una idea detrás."),
 dict(title="Error 2: *hablar solo de ti*", text="A tu cliente le interesa qué gana él. Enséñale el resultado, no solo el producto."),
 dict(title="Error 3: *no decir qué hacer*", text="Cada publicación tiene que invitar a algo: reservar, escribir, llamar o pasarse por el local."),
 dict(title="Error 4: *no responder*", text="Un mensaje sin contestar es un cliente que se va a otro sitio."),
 dict(theme="blue", title="¿Te las llevo yo?", text="Planes desde 80 €/mes. Sin permanencia.", button="Escríbeme por DM"),
])

P["006"] = dict(service="web", caption="Cómo es trabajar conmigo, paso a paso. 🛠️\n\nSin reuniones eternas ni procesos que no entiendes. Hablamos, te mando una propuesta en 48 h con presupuesto cerrado, y en días tienes tu web funcionando.\n\nLos plazos cuentan desde que me pasas los textos y las fotos." + CTA_W + H, slides=[
 dict(kind="cover", title="De la primera llamada a tu web [online]", kicker="Proceso"),
 dict(big="48h", title="para tu primera propuesta", text="Con presupuesto cerrado. Sabes lo que vas a pagar antes de empezar."),
 dict(title="Plazos *reales*", prices=[
   dict(name="Landing", price="7–10 días", desc="Una página lista para captar clientes."),
   dict(name="Web completa", price="2–4 semanas", desc="A medida, con reservas, blog y SEO local.", hl=True)],
   note="Desde que recibo tus textos y fotos."),
 dict(title="Y cuando está *online*", list_style="ok", list=["Dominio, hosting y SSL configurados", "Todo a tu nombre", "Mantenimiento opcional con copias y soporte por WhatsApp"]),
 dict(theme="blue", title="¿Empezamos?", text="Cuéntame tu negocio y te mando la propuesta.", button="Hablar por WhatsApp", wa=True),
])

P["007"] = dict(service="mix", caption="Mi método para que un negocio local crezca en internet, en 3 pasos. 🧭\n\n1️⃣ Que te encuentren: web y Google\n2️⃣ Que te elijan: redes y una imagen profesional\n3️⃣ Que te recomienden: reseñas en Google\n\nNo hace falta hacerlo todo a la vez. Empieza por donde más clientes estás perdiendo." + CTA_W + H, slides=[
 dict(kind="cover", title="El método en [3 pasos] para llenar tu negocio", kicker="Nuestro método"),
 dict(big="01", title="Que te *encuentren*", text="Una web rápida y bien posicionada, y una ficha de Google completa. Si no apareces, no existes."),
 dict(big="02", title="Que te *elijan*", text="Redes cuidadas y una imagen profesional que transmita confianza a primera vista."),
 dict(big="03", title="Que te *recomienden*", text="Reseñas en Google que hablan por ti. Las placas NFC lo ponen fácil."),
 dict(theme="blue", title="¿En qué paso estás tú?", text="Te digo por dónde empezar, sin compromiso.", button="Escríbeme por DM"),
])

P["008"] = dict(service="redes", caption="Qué incluye que yo me encargue de tus redes. 📲\n\nTres planes según hasta dónde quieras llegar. Todos sin permanencia y con trato directo conmigo.\n\nPrecios desde, exentos de IGIC.\n\n👉 Escríbeme por DM y vemos cuál te encaja." + "\n\n#Tenerife #GestionRedesSociales #CommunityManager #NegociosLocales #ReseñaloAgency", slides=[
 dict(kind="cover", title="Tus redes, [en buenas manos]", text="Tú te ocupas de tu negocio. Yo, de que se vea.", kicker="Redes sociales"),
 dict(title="Planes de *gestión de redes*", prices=[
   dict(name="Básico", price="80 €/mes", desc="Presencia constante y cuidada."),
   dict(name="Medio", price="150 €/mes", desc="Más contenido, reels y crecimiento.", hl=True),
   dict(name="Completo", price="300 €/mes", desc="Gestión integral de tus redes."),
   dict(name="Permanencia", price="0", desc="Te quedas porque funciona.")],
   note="Precios desde. Exentos de IGIC."),
 dict(title="Lo que *ganas*", list_style="ok", list=["Tiempo para tu negocio", "Una imagen coherente y profesional", "Un perfil que invita a escribirte"]),
 dict(theme="blue", title="¿Hablamos?", text="Te enseño qué haría con tu perfil.", button="Escríbeme por DM"),
])

P["009"] = dict(service="web", caption="Restaurantes y cafeterías: esto es lo mínimo que tu web debería tener. 🍽️\n\nTu cliente quiere tres cosas: ver la carta, saber dónde estás y reservar. Si para eso tiene que buscar, se va al de al lado.\n\nGuarda este post si tienes un restaurante (o mándaselo a alguien que lo tenga)." + CTA_W + "\n\n#Tenerife #RestaurantesTenerife #Hosteleria #PaginasWeb #ReseñaloAgency", slides=[
 dict(kind="cover", title="Lo que la web de tu restaurante [necesita sí o sí]", kicker="Hostelería"),
 dict(kind="browser", title="Que se entienda *en 3 segundos*", browser=dict(url="turestaurante.com", h="Cocina de aquí,\ncon vistas al mar", sub="Abierto hoy · 13:00 – 23:00", cta="Reservar mesa")),
 dict(title="El *checklist*", list_style="ok", list=["Carta actualizable sin pagar a nadie", "Botón de reserva siempre visible", "WhatsApp y llamada a un toque", "Mapa y horario claros", "Perfecta en el móvil"]),
 dict(title="Y que Google *te encuentre*", text="Con SEO local, quien busca «restaurante en tu zona» puede llegar a ti en vez de a tu competencia."),
 dict(theme="blue", title="¿Revisamos la tuya?", text="Te digo qué le falta, sin compromiso.", button="Pide tu web ↗"),
])

P["010"] = dict(service="nfc", caption="Tu ficha de Google es tu escaparate en internet. Muchas veces la ven antes que tu web. 🗺️\n\nFotos viejas, horarios mal puestos y reseñas sin contestar le dicen al cliente que no te importa.\n\nMe encargo de tu Google Business desde 50 €/mes: publicaciones, fotos y respuesta a reseñas. Y con las placas NFC consigues que tus clientes dejen reseña en segundos." + "\n\n👉 Escríbeme por DM.\n\n#Tenerife #GoogleBusiness #ReseñasGoogle #PlacasNFC #NegociosLocales", slides=[
 dict(kind="cover", title="Tu ficha de Google es tu [escaparate]", kicker="Google Business"),
 dict(title="Lo que ve tu cliente *antes que tu web*", list_style="x", list=["Fotos de hace años", "Horario que no coincide", "Reseñas sin respuesta", "Pocas reseñas recientes"]),
 dict(title="Me encargo *yo*", prices=[
   dict(name="Básico", price="50 €/mes", desc="Tu ficha cuidada y al día."),
   dict(name="Completo", price="100 €/mes", desc="Publicaciones, fotos y respuesta a reseñas.", hl=True)],
   note="Precios desde. Exentos de IGIC."),
 dict(kind="plate", title="Y para las reseñas: *placas NFC*", text="Personalizadas con tu marca y enlazadas a tu ficha."),
 dict(theme="blue", title="¿Le damos una vuelta a tu ficha?", button="Escríbeme por DM"),
])

for k, v in P.items():
    json.dump(v, open(f"posts/{k}.json", "w"), ensure_ascii=False, indent=1)
print(len(P), "posts")
