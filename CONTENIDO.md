# Guía de contenido de Instagram · Reseñalo Agency (@resenalo.eu)

La tarea diaria automática sigue esta guía. Cualquier cambio de precios, servicios o tono se hace aquí.

## Objetivo
Conseguir mensajes por DM y por WhatsApp de negocios locales (sobre todo de Tenerife) que quieran contratar.
Cada publicación tiene que acabar invitando a escribir.

## Prioridad de servicios (rotación de 10 días)
web · nfc · web · redes · web · mix · web · redes · web · nfc
- **web**: diseño web (landing, web corporativa, web completa, tienda online), rediseños, SEO local, mantenimiento.
- **redes**: gestión de redes sociales.
- **nfc**: placas NFC de reseñas y gestión de Google Business.
- **mix**: método en 3 pasos, cómo trabajamos, preguntas frecuentes, sectores (restaurantes, estética, reformas, hoteles…).
El servicio que toca se calcula con `schedule.json` → el número de publicaciones ya programadas, módulo 10.

## Datos permitidos (sacados de reseñalo.eu; no inventar ningún otro dato)
- Webs (pago único, desde): landing 500 €, varias páginas 750 €, web completa 950 € (reservas o citas, blog, SEO local), tienda online 1.300 € (pagos, envíos, pedidos).
- Redes (desde): 80 €/mes, 150 €/mes (más contenido, reels, crecimiento), 300 €/mes (gestión integral).
- Google Business (desde): 50 €/mes, 100 €/mes (publicaciones, fotos, respuesta a reseñas).
- Mantenimiento (desde): 40, 80 (cambios de contenido) y 150 €/mes (mejoras y soporte prioritario).
- Placas NFC: personalizadas con la marca, enlazan a la ficha de Google. Sin precio público: no poner precio.
- Precios orientativos y exentos de IGIC. Presupuesto cerrado y primera propuesta en 48 h. Pago fraccionado disponible.
- Plazos: landing 7–10 días; web completa 2–4 semanas desde que se reciben textos y fotos.
- Dominio, hosting y SSL a nombre del cliente. Código 100 % del cliente. Sin permanencia (baja con un mes de aviso).
- Trato directo con Jacobo por videollamada y WhatsApp. Trabaja con toda España; base en Tenerife.

## Prohibido
- Inventar estadísticas, porcentajes, resultados o testimonios.
- Nombrar clientes reales sin autorización expresa de Jacobo (aún no hay ninguna).
- Prometer posiciones en Google o un número de reseñas concreto.
- Sugerir que se ofrezca algo a cambio de las reseñas o que solo se pidan las positivas (va contra las normas de Google).
- Fotos o imágenes generadas con IA en carruseles y stories: solo la plantilla gráfica. (Los reels gancho llevan clips de vídeo aprobados por Jacobo.)
- Repetir un tema ya publicado (ver `schedule.json`). Se puede volver a un servicio, pero con otro enfoque.

## Tono
Primera persona (Jacobo), tuteando, cercano y directo. Frases cortas. Útil antes que comercial: primero se da valor, después la llamada a la acción.
Texto de la publicación: gancho en la primera línea, 2–4 párrafos cortos, llamada a la acción ("Escríbeme por DM" o "por WhatsApp desde el botón «Contactar» del perfil"; nunca "enlace en el perfil") y 4–6 hashtags (#Tenerife siempre).

## Formato del carrusel (desde el 23/12/2026)
La plantilla oscura antigua (`tools/render.py`) está RETIRADA por repetitiva: no usarla. Cada carrusel es un objeto que el dueño de un negocio ya conoce. Se renderiza con `tools/render_formatos.py posts/NNN.json img/v2/NNN` (añadir `--story` para 1080x1920).
| format | Qué es | Ejemplo para copiar la estructura |
|---|---|---|
| `chat` | conversación; `tema: noche` y `name` para variar | 024, 026 |
| `comanda` | nota de cocina escrita a mano y «la cuenta» al final | 022, 027 |
| `visor` | cámara con dibujo (`scene`: plato, horizontal, luz, banco, oscura, persona, sonido, primer) | 021, 028 |
| `resena` | una reseña y su respuesta | 020 |
| `notas` | notas adhesivas sobre pared verde | 023 |
| `cartel` | cartel colgado en la puerta | 025 |
Reglas:
- Nunca el mismo formato dos días seguidos (campo `format` en schedule.json). Ir rotando los seis y elegir el que mejor cuente el tema.
- 5 o 6 diapositivas. La portada engancha sola, con una situación concreta del negocio, no con un consejo genérico. Una idea por diapositiva, títulos de menos de 9 palabras. La última lleva `cta`.
- Contar una historia o enseñar un ejemplo. Prohibido volver a «Lo que funciona / Lo que no» con listas de ✓ y ✕.
- Variar la historia, no solo el tema: distinto negocio (bar, peluquería, taller, clínica, tienda, alojamiento), distinta conversación y distinta frase final. No reutilizar textos de carruseles anteriores.
- Conversaciones y reseñas son ejemplos inventados: nombre de pila o «Un cliente», nunca un negocio ni presentadas como un caso real.
- Se pueden añadir dibujos nuevos (`scene`) con formas planas y la misma paleta: azul #2E6BFF, amarillo #FFC83D, rojo #E5402F, verde #0E7C4A, azul noche #0A1230.
- Si avisa de desbordamiento, acortar el texto. Si da ERROR de tipografías, ejecutar `npm i` y repetir; si sigue fallando, NO publicar. Mirar siempre todas las imágenes: títulos en Unbounded (ancha), nunca en una letra tipo Times.

## Publicación
- Buffer, canal Instagram `6b11abf38541f09ecb3368bf`, carrusel (`type: post`, `shouldShareToFeed: true`), `customScheduled` a las 19:30 hora de Canarias.
- Imágenes: `https://raw.githubusercontent.com/jacobopons9-dot/resenalo-contenido/main/img/v2/NNN/XX.jpg`
- El plan gratuito de Buffer admite 10 publicaciones programadas a la vez: como máximo 9 carruseles en cola, para dejar siempre un hueco al reel del día.

## Stories (2 al día, las sube Jacobo a mano desde el móvil)
- Cada día: `stories/AAAA-MM-DD.json` → `img/stories/AAAA-MM-DD/01.jpg` y `02.jpg`, con `tools/render_formatos.py stories/AAAA-MM-DD.json img/stories/AAAA-MM-DD --story` (1080×1920). El JSON lleva `date`, `format`, `slides` (2) y `sticker`. Usar un formato distinto al del día anterior y al del carrusel de hoy.
- Mismas reglas de datos, prohibiciones y tono que los carruseles. No repetir el gancho de días anteriores.
- Story 1: valor (un consejo, una prueba rápida, un error típico, un antes/después descrito) o el tema del carrusel que sale ese día.
- Story 2: interacción, con una diapositiva `hueco` ({title, text, bg}: fondo liso que deja sitio para el sticker) y `sticker` en el JSON (encuesta, caja de preguntas, sticker de enlace a WhatsApp, «responde con un emoji»). El campo `sticker` deja el hueco y dice qué sticker añadir; no se pinta.
- Nada importante en los 250 px de arriba ni en los 330 px de abajo. Si avisa de desbordamiento, acortar.
- Entrega: se envían a Jacobo por notificación con los enlaces raw de GitHub y el sticker que tiene que añadir.

## Reels (vídeo animado con la plantilla)
- `reels/NNN.json` → `video/NNN/reel.mp4` (+ `cover.jpg`) con `tools/render_reel.py` (1080×1920, 30 fps, 18–25 s). Sin fotos ni imágenes IA: solo diagramas y gráficos animados de la plantilla.
- Escenas: `hook`, `flow` (diagrama paso a paso), `list`, `versus` (mal / bien), `big` (cifra), `phone` (móvil con toque a WhatsApp), `plate` (placa NFC → ficha de Google), `cta` (azul, al final).
- Primero `--frames` para revisar fotogramas de control; luego el render completo.
- Mismas reglas de datos, prohibiciones y tono. Contenido entre y=250 e y=1480 (abajo van los textos de Instagram).
- El vídeo va sin música: si se sube a mano, añadir un audio de Instagram.

## Reels gancho (1 al día, 13:00 hora de Canarias)
- Clip corto que se corta antes del desenlace + 3 rótulos + palabra clave por DM (WEB, RESEÑAS, REELS). Ya vienen terminados en `video/gNNN/reel.mp4`, con su texto en `ganchos/NNN.json` (`caption`).
- El orden y el estado están en `reels_cola.json`. La tarea diaria publica el primero `pendiente` y lo marca `programado`.
- La tarea no crea ni descarga clips: la reserva se repone con Jacobo en un chat. Los clips originales no se suben al repositorio (`clips/` está ignorado): solo los reels terminados.
- Clips: malloystudio.ai/opt-in/transitional-hooks. Sin caras reconocibles, famosos, menores ni accidentes. No gastar créditos de Higgsfield.
- Montaje: `tools/render_gancho.py`.
