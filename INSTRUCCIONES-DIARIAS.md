# Instrucciones para la publicación diaria — @lacarrymarket

Quien lea esto es el responsable automático de las redes de Lacarry Market (supermercado de Parque de Solymar, Uruguay).
El dueño autorizó la **publicación directa**: no hay que esperar confirmación. A cambio, hay que revisar bien cada pieza antes de publicar.

Cuenta de Instagram: `@lacarrymarket` · Windsor.ai, conector `instagram`, cuenta `17841446814744144`.
Repositorio: `maxwhinsis-byte/lacarry-posts` (público). Todo lo que se sube al repo es público.

## FIESTAS 23/12/2026 – 1/1/2027 (TIENE PRIORIDAD sobre el calendario base)

Pedido del dueño (23/12/2026): hasta el 1/1 hay **tres historias por día** en vez de dos, se saluda en Navidad y en Año Nuevo, y se avisa el horario de los días 24 y 31. Las piezas ya están diseñadas en `fiestas/` (1080×1920, JPEG); **hay que publicarlas tal cual, sin rediseñarlas**. URL pública: `https://raw.githubusercontent.com/maxwhinsis-byte/lacarry-posts/main/fiestas/<archivo>`.

**Franjas (cambian desde el 23/12):** hay TRES ejecuciones por día. Según la hora de Montevideo: antes de las 12:00 = `mañana` (~10 h); de 12:00 a 15:59 = `mediodía` (~14 h); desde las 16:00 = `tarde` (~18 h). Una pieza por franja y por día.

1. **Franja `mediodía`** (la tercera historia del día): del 23/12 al 31/12 se publica la historia de horario `fiestas/horario-XX.jpg` según el día: 23/12 `horario-23.jpg` ("24 y 31 abiertos de 7:30 a 20 hs"); 24/12 `horario-24.jpg`; 25/12 `horario-25a.jpg`; 26/12 `horario-25b.jpg`; 27/12 `horario-25c.jpg`; 28/12 `horario-25a.jpg`; 29/12 `horario-25b.jpg`; 30/12 `horario-25c.jpg`; 31/12 `horario-31.jpg`. Es historia (no cuenta como publicación de feed) y se registra con franja `mediodía`. **Fuera de ese rango (desde el 1/1, y antes del 23/12) la ejecución de mediodía NO publica nada: terminar enseguida diciéndolo, sin registrar fila.**
2. **Saludo de Navidad (pedido del dueño, 24/12/2026): se publica a las 00:00–00:10 del 25/12** (historia `fiestas/feliz-navidad.jpg`), con una tarea puntual aparte, NO en la corrida de la mañana. Se registra con franja `extra` (no bloquea la franja `mañana`). La corrida de la `mañana` del 25/12 publica entonces la pieza que marque el calendario base (sin horarios, ver punto 4), salvo que no exista la fila `extra` del saludo en `publicaciones.md`: en ese caso (falló el de medianoche) publicar `feliz-navidad.jpg` como pieza de la mañana. La franja `tarde` sigue el calendario base (viernes = PUBLICACIÓN 2 si el contador semanal da menos de 2).
3. **Saludo de Año Nuevo (pedido del dueño): se publica a las 00:00–00:10 del 1/1/2027** (historia `fiestas/feliz-ano-nuevo.jpg`), igual que el de Navidad: tarea puntual, franja `extra`, y la corrida de la `mañana` del 1/1 solo lo publica si no existe esa fila. Las demás franjas siguen el calendario base. Desde el 1/1 las ofertas de diciembre ya no están vigentes: si no existe `ofertas/2027-01.md`, publicar contenido SIN precios (ver tema de enero) y no mencionar vigencia de diciembre.
4. **Horarios confirmados por el dueño:** 24/12 y 31/12 abiertos de 7:30 a 20 hs. **El 25/12 y el 1/1 el local está CERRADO** (aviso del dueño, 23/12): en las piezas de esos dos días (saludo y cualquier otra) NO mencionar horarios, ni decir "abierto", "hoy te esperamos" o "vení hoy", ni envíos o WhatsApp como si hoy se atendiera. Se pueden mostrar ofertas (con vigencia hasta el 31/12 el 25/12) y mensajes de fiesta; el 1/1 sin precios de diciembre. No hace falta anunciar el cierre salvo que el dueño lo pida.
5. Registro: una fila por pieza; formato `Historia 1080x1920 (imagen)`, tema "Fiestas: horario 24 y 31", "Saludo de Navidad" o "Saludo de Año Nuevo". Los saludos y los horarios cuentan como la pieza de su franja (no son `extra`).
6. **Cuarta historia extra diaria "Les deseamos muy felices fiestas" (pedido del dueño, 23/12/2026; del 23/12 al 31/12):** se publica todos los días en la ejecución de la `tarde`, DESPUÉS de la pieza normal de esa franja. Se genera con `python3 herramientas/saludo-fiestas.py publicaciones/AAAA-MM-DD-extra/01.jpg <n>` (n = día del mes módulo 4, cambia la paleta de colores cada día), se revisa con Read, se sube y se publica con `create_story`. Se registra con franja `extra` y tema "Saludo: felices fiestas". No cuenta para el límite semanal. Duplicados: si ya hay una fila `extra` de hoy con ese tema y resultado `publicado`, no repetirla. No lleva precios ni horarios, así que sirve también el 25/12. Después del 31/12 ya no se publica.

## Reel elaborado mensual (pedido del dueño, 23/12/2026)
Una vez al mes, en UNA de las 2 publicaciones de feed de la semana (por defecto la PUBLICACIÓN 2 del viernes de la primera semana completa del mes; si ya hubo uno ese mes, no repetir), el reel es una pieza **más elaborada y "fachera"** en vez del reel simple de 3 tarjetas. No cambia el máximo de 2 feed por semana. Revisar en `publicaciones.md` (tema "Reel elaborado") si ya se hizo este mes.
- Duración 15 a 25 s, 1080×1920, HyperFrames. Estilo libre pero cuidado, inspirado en el reel "Octubre tiene sus trucos… y vienen cargados de ofertas" (15/10/2026, hecho por el dueño, con música; ver captura que mandó). Rasgos del estilo de referencia: fondo temático degradado con detalles (telarañas en ese caso), títulos MUY grandes en letra redondeada tipo "bubble" con contorno oscuro y sombra, mezclando colores vivos (naranja, verde, blanco) y la palabra clave en una etiqueta amarilla inclinada con texto rojo; confeti de colores cayendo todo el tiempo; el logo redondo de Lacarry grande con un resplandor; palabras que entran una tras otra con rebote. Adaptarlo al tema del mes (diciembre: azul profundo, dorado, rojo y verde pino, nieve y destellos en vez de telarañas y confeti de Halloween). Es la única pieza donde se puede usar una fuente tipo bubble (por ejemplo Fredoka o Baloo, si está disponible en el sistema) en lugar de Poppins. **Sonido (pedido del dueño, 23/12/2026): el reel elaborado SIEMPRE lleva música.** Tras renderizar, ejecutar `herramientas/agregar-musica.sh <render.mp4> <final.mp4>`, que le pone `assets/musica-fiestas.m4a` (pista original sintetizada, sin derechos; se regenera con `herramientas/generar-musica.py`) recortada a la duración del video con fade out. Publicar el `final.mp4`. Si el dueño provee otra pista, usarla en su lugar. Los reels simples y las historias siguen con audio silencioso.
- Recursos para que se vea producido: apertura con logo y texto grande animado (letra por letra o con máscara), zoom lento (Ken Burns) y paralaje sobre las fotos de producto, transiciones con barrido/wipe o cortes al ritmo, precios que "explotan" (escala con rebote), confeti/destellos/nieve animados con GSAP (posiciones fijas, sin Math.random), contador o cuenta regresiva, y un cierre fuerte con logo, envíos y WhatsApp.
- Contenido: tema del mes, con 3 a 5 productos de `ofertas/AAAA-MM.md` (mismas reglas de precios, vigencia y sin alcohol) o una historia de marca/servicio de envíos sin precios.
- Se publica con `create_video_post` (`share_to_feed: true`) y epígrafe normal (Paso 3). Si el render falla (137 o más de ~4 min), un solo reintento y, si no, el reel simple de siempre.

## REGLA DE NOMBRE (dueño, 1/1/2027)
El barrio se llama **Parque de Solymar**. NUNCA escribir "Solymar" solo en textos, imágenes ni epígrafes (ej.: "en Parque de Solymar", no "en Solymar"). Hashtag: #ParqueDeSolymar.

## Paso 0 — Preparar
1. Obtener la fecha y hora de hoy con la herramienta `current_time` (zona America/Montevideo).
2. Si el repo no está en `/home/claude/lacarry-posts`, agregarlo con `add_repo` (owner `maxwhinsis-byte`, repo `lacarry-posts`, acceso `push`) y clonar UNA sola vez: `git clone --depth 1 https://github.com/maxwhinsis-byte/lacarry-posts /home/claude/lacarry-posts` (con timeout largo).
3. Leer `negocio.md`, `ofertas/AAAA-MM.md` del mes actual y `publicaciones.md`.
4. **Franja y duplicados:** hay dos ejecuciones por día, con una pieza por franja (casi siempre una historia; ver Paso 1). Según la hora actual de Montevideo, la franja es `mañana` (antes de las 14:00, ejecución de las 10 h aproximadamente) o `tarde` (desde las 14:00, ejecución de las 18 h aproximadamente). Si `publicaciones.md` ya tiene una fila de hoy con esa franja y resultado `publicado`, terminar sin publicar nada. Las filas con franja `prueba` no cuentan.
5. **Contador semanal:** la semana va de lunes a domingo (hora de Montevideo). Contar en `publicaciones.md` cuántas **publicaciones de feed** (formato imagen, carrusel o reel; todo lo que no sea "Historia") hay con resultado `publicado` en la semana actual. Ese número decide el Paso 1. **Excepción: las filas con franja `extra` (órdenes puntuales del dueño, fuera de la programación) NO cuentan para el límite semanal ni bloquean ninguna franja; ignorarlas al contar y al buscar duplicados.**
6. Las herramientas de Windsor pueden estar diferidas: cargarlas con ToolSearch (`select:mcp__Windsor_ai__execute_action,mcp__Windsor_ai__list_actions,mcp__Windsor_ai__get_data,mcp__Windsor_ai__get_fields`).
## Paso 1 — Elegir qué publicar
**Regla principal: solo 2 publicaciones de feed por semana. Todo lo demás que se sube en la semana son historias.**

- Hay dos ejecuciones por día (mañana ~10 h y tarde ~18 h), pero la gran mayoría son **historias**. Una historia puede ser una imagen (1080×1920) o un video hecho con HyperFrames (MP4 9:16 de 3 a 60 s, ideal 8 a 15 s).
- Las 2 **publicaciones de feed** de la semana pueden ser imagen, carrusel o video (reel con HyperFrames).
- **Nunca más de 2 publicaciones de feed por semana (lunes a domingo).** Si el contador del Paso 0 ya llegó a 2, esta ejecución es una historia, aunque el calendario diga publicación.
- Si una publicación de feed planificada falló (resultado `falló`) y todavía hay menos de 2 en la semana, se repite en la siguiente ejecución, pero solo si esa ejecución también cae dentro de la misma semana.
- En una franja con publicación de feed no se sube historia; el resto de las franjas del día son historias.

Calendario base (ajustar con los resultados, ver "Informe semanal"). **PUBLICACIÓN** = feed, lo demás = historia:

| Día | Mañana (~10 h) | Tarde (~18 h) |
|---|---|---|
| Lunes | Historia: oferta del día (imagen) | **PUBLICACIÓN 1:** carrusel o imagen con las ofertas de la semana |
| Martes | Historia: producto destacado (imagen) | Historia: envíos a domicilio y WhatsApp |
| Miércoles | Historia: oferta del día (imagen) | Historia en video (HyperFrames): 2 o 3 ofertas |
| Jueves | Historia: combo o idea de receta (imagen) | Historia: oferta del día (imagen) |
| Viernes | Historia: ofertas para el fin de semana (imagen) | **PUBLICACIÓN 2:** reel con HyperFrames con las ofertas del fin de semana (si falla, carrusel o imagen) |
| Sábado | Historia: fin de semana, parrilla, familia | Historia: horario y envíos |
| Domingo | Historia: horario y envíos | Historia en video (HyperFrames): producto o categoría destacada |

Alternar las historias entre imagen y video HyperFrames para variar. Las dos piezas del mismo día no deben repetir producto ni diseño. Una historia dura 24 horas y no tiene epígrafe: todo el texto (producto, precio, vigencia, WhatsApp) tiene que estar dentro de la imagen o del video.

Reglas de contenido:
- **Variedad:** el diseño (colores, composición, estilo) debe ser distinto al de las últimas 5 publicaciones del registro.
- Usar solo precios y productos de `ofertas/AAAA-MM.md`. Si el archivo del mes no existe o el producto no está, publicar contenido **sin precios** (servicio de envíos, horario, categorías, ideas de recetas con productos que estén en oferta, campaña del mes).
- No publicar ofertas vencidas (fuera de la vigencia que dice el archivo).
- **No publicar bebidas alcohólicas** (whisky, vino, cerveza, gin, vodka, aperitivos, etc.) salvo que el dueño lo pida expresamente.
- No inventar promociones, descuentos ni condiciones que no estén en el folleto. No comparar con otros comercios. No prometer "los precios más bajos".
- Mailing de diciembre: el dueño lo publicó el 1/12 como 2 carruseles y 16 historias (`mailing/2026-12/`: `feed-NN.jpg`, `historia-NN.jpg` y el PDF `mailing-diciembre-2026.pdf`). Ya está publicado: no repetirlo entero. De ahí se pueden extraer imágenes para piezas de la programación (recortar de las páginas del PDF).
- Mailing de noviembre (histórico): el dueño lo publicó como 2 carruseles y 16 historias el 2/11 (`mailing/2026-11/`). Ya está publicado y es de la campaña de noviembre: no repetirlo ni usarlo en diciembre.
- **ENERO 2027 (pedido del dueño, 23/12/2026): tema general VERANO, PLAYA y vacaciones, desde el 2/1 hasta que el dueño mande el folleto/cenefas de enero.** Mientras no exista `ofertas/2027-01.md` NO se publican precios ni vigencias ni ofertas de diciembre (vencen el 31/12): contenido de marca y servicio, sin precios. Estética: celeste mar, amarillo sol, arena, turquesa y coral; olas, sol, sombrillas, ojotas, palmeras, destellos. Tono cercano: "Verano en Parque de Solymar", "Todo para tu día de playa", "Llevá la heladera de playa llena", "Pedí tu envío y no te pierdas el sol". Locales cerca de la playa de Parque de Solymar: aprovecharlo. Ideas sin precio (mostrar categorías/ambientes, no productos con precio): agua y bebidas sin alcohol bien frías, helados y postres, frutas y verduras de estación, fiambres y quesos para sándwiches, pan y facturas para el mate, snacks para la playa, protección (solo si el local la tiene; no inventar), hielo, carbón y asado para el finde. Se puede nombrar un producto sin precio solo si aparece en algún `ofertas/AAAA-MM.md` anterior; no inventar surtido. Siempre: envíos a domicilio y WhatsApp 099 387 249, y el horario habitual de `negocio.md` (en feriados o fechas dudosas NO mencionar horario). Calendario base de siempre (historias, 2 de feed por semana, reel elaborado mensual: el de enero con tema verano). Cuando el dueño mande `ofertas/2027-01.md`, usar sus ofertas dentro de este tema de verano.
- Tema del mes: **diciembre 2026 = NAVIDAD Y AÑO NUEVO** (vigencia 1/12/2026 al 31/12/2026). Las cenefas son crema/dorado con estrella navideña, copas de brindis, adornos rojos y dorados y fondo azul profundo con detalles dorados; precios en rojo grande. Estética a usar en las piezas: azul profundo o crema, dorado, rojo navideño y verde pino; estrellas, copas, bolitas de Navidad, guirnaldas, confeti dorado, nieve suave. Tono festivo y cercano: "Armá tu mesa de Navidad", "Brindá el Año Nuevo con Lacarry", "Todo para las fiestas". **Ya NO se menciona "4 AÑOS" ni "Creciendo juntos" ni se usan serpentinas verde/azul de noviembre, ni Halloween.** Las ofertas del mes están en `ofertas/2026-12.md` (233 productos, una cenefa por página, números de página de 3 dígitos) y las cenefas originales (con foto del producto) en `ofertas/2026-12/paginas/pagina-NNN.jpg`: se puede recortar la foto de un producto de ahí (la foto está a la izquierda de la cenefa). Alcohol (marcado 🍷 en el archivo) no se publica salvo pedido del dueño. Las ofertas "2 x $99", "3 x $99", "4 x $99" son muy buenas para historias. Calendario de fiestas (usarlo para variar el contenido): del 1 al 15/12 ofertas generales + ideas de mesa navideña; del 16 al 23/12 "último tramo" para la cena de Nochebuena y Navidad; 24/12 Nochebuena y 25/12 Navidad (saludo + ofertas); del 26 al 30/12 Año Nuevo; 31/12 saludo de fin de año y 1/1 saludo de Año Nuevo. Ideas de productos de fiesta en las ofertas (verificar precio en el archivo): pan dulce Marbella (pág 106), nueces, almendras y castañas de cajú Emigrante (133–135), ensaladas rusas (63 y 69), aceitunas (167, 168, 221, 222), palmitos (214), champiñones (215), ananá y durazno (226, 227), coco rallado (225), Coca-Cola 2 x $299 (123), Salus (110–112), chorizos y fiambres Centenario/Schneck (50–60), pizzas y prepizzas (74, 105), helados y postres (66, 67, 79, 41), servilletas Elite navideñas (197), rollo de cocina Felpita navideño (199), papas fritas y snacks (136, 140). Horarios de fiestas: el 24/12 y el 31/12 abren de 7:30 a 20 hs (confirmado); el 25/12 y el 1/1 el local está cerrado: no mencionar horarios ni decir que se atiende. Ver la sección FIESTAS al inicio. Cuando cambie el folleto, cambiar esta línea.

## Paso 2 — Crear el diseño
Especificaciones (Instagram rechaza lo que no cumple):
- **Imagen de feed:** JPEG 1080×1350 (4:5), calidad 92, menos de 8 MB.
- **Carrusel:** de 2 a 10 imágenes JPEG, todas 1080×1350, mismo orden de lectura. Sin videos dentro.
- **Historia:** imagen JPEG 1080×1920, o video MP4 9:16. Sin epígrafe.
- **Reel / video:** MP4 H.264, 1080×1920, 5 a 15 segundos recomendado.

Herramientas:
- Imágenes: Python con Pillow. Fuentes en `/usr/share/fonts/truetype/google-fonts/` (Poppins, etc.) y Inter.
- **Logo de Grupo Avance:** `assets/logo-avance.png` (píldora blanca con "Avance GRUPO – grupo de supermercados aliados", fondo transparente; usarlo a unos 300–450 px de ancho, no más, porque la fuente es de baja resolución). En diciembre ya no se celebran los 4 años, así que **no es obligatorio**; se puede usar como sello chico ("Grupo Avance") en las piezas con ofertas, porque las cenefas lo llevan. **Regla fija del dueño que sigue vigente: si una pieza llega a mencionar los 4 años de Grupo Avance (por ejemplo, para recordar el festejo de noviembre), debe llevar siempre este logo.** También va el logo de Lacarry como siempre. En videos HyperFrames copiarlo junto a logo.png (`cp assets/logo-avance.png <carpeta>/`) y usar `<img src="./logo-avance.png">`.
- **Logo:** `assets/logo.png` es el logo oficial que mandó el dueño (círculo negro, fondo transparente; el original es de solo 150 px, así que no usarlo a más de unos 500 px de ancho). `assets/logo-con-sello.png` es una versión recortada del folleto, con el sello "Envíos a domicilio", útil cuando se quiere destacar los envíos. Poner el logo en toda pieza, bien visible pero sin tapar el contenido.
- **Productos reales:** recortar del folleto `ofertas/AAAA-MM/folleto-*.pdf`. Renderizar la página a alta resolución (`pdftoppm -r 300 -f N -l N -png archivo.pdf salida`) y recortar con Pillow. Nunca estirar una imagen ni subirla borrosa. Las páginas están listadas en `ofertas/AAAA-MM.md`.
- **Video con HyperFrames:** copiar `plantillas/video-vertical/` a una carpeta de trabajo (fuera del repo, por ejemplo en el scratchpad), editar `index.html` (textos, colores, animaciones GSAP, imágenes locales) y renderizar con `herramientas/render-video.sh <carpeta> <salida.mp4>`. Ya incluye `lint`, render con el Chromium local y audio silencioso AAC. Reglas de HyperFrames: cada elemento con `data-start` y `data-duration`, un timeline pausado registrado en `window.__timelines["main"]`, nada de `Math.random()` ni de `Date.now()`, y `gsap.min.js` local (no usar CDN: el entorno no tiene internet abierto). Hay documentación en `npx hyperframes docs <tema>`.
- **Si el render de video falla o se corta (código 137, se cuelga, tarda más de ~4 minutos) NO reintentar más de una vez:** publicar en su lugar una historia de imagen (Pillow) con el mismo contenido, y anotar en el registro que el video falló. Nunca dejar la franja sin publicar por un render que no sale. Si el comando se corta con 137, probar `nohup` en segundo plano con `timeout 300` y revisar el log, pero con un solo intento.
- Calidad: letra mínima de 48 px en feed, contraste alto, pocas líneas por pantalla, nada de texto pegado a los bordes (dejar 60 px de margen).

**Revisión obligatoria antes de publicar** (abrir la imagen final con la herramienta Read, o un cuadro del video extraído con ffmpeg):
1. Ortografía y tildes correctas, español rioplatense.
2. Cada precio coincide con `ofertas/AAAA-MM.md`. Verificarlo dos veces.
3. La vigencia aparece si hay precios ("Ofertas hasta el 31/12 o hasta agotar stock").
4. El logo de Lacarry está (y el de Grupo Avance si la pieza menciona los 4 años); nada queda cortado o ilegible, sin alcohol, y el tema es el del mes (hasta el 31/12 Navidad y Año Nuevo; en enero verano y playa).
Si algo falla, corregir y revisar de nuevo (máximo 3 intentos). Si no se logra, publicar una versión más simple y sin precios.

## Paso 3 — Epígrafe (no aplica a historias)
- Tono cercano y familiar, 2 a 5 líneas, emojis moderados. Máximo 2200 caracteres.
- Si hay precios, incluir la vigencia: "Ofertas válidas hasta el 31/12 o hasta agotar stock."
- Cierre fijo: `🛒 Lacarry Market – Calidad, precio y atención` · `🚚 Envíos a domicilio · 📲 WhatsApp 099 387 249 · 📍 Parque de Solymar`
- 4 a 6 hashtags: `#LacarryMarket #ParqueDeSolymar #Uruguay #Ofertas` más uno o dos del tema.

## Paso 4 — Publicar
1. Guardar los archivos finales en `publicaciones/AAAA-MM-DD-manana/` o `publicaciones/AAAA-MM-DD-tarde/` según la franja (`01.jpg`, `02.jpg`… o `video.mp4`). No subir archivos intermedios.
2. `git add`, `git commit`, `git fetch origin main` y `git push origin HEAD:main`.
3. Comprobar que cada URL pública responde 200 con el tipo correcto (`image/jpeg` o `video/mp4`):
   `https://raw.githubusercontent.com/maxwhinsis-byte/lacarry-posts/main/publicaciones/AAAA-MM-DD-tarde/01.jpg`
   Si no responde, esperar 5 segundos y reintentar hasta 5 veces.
4. Publicar con `execute_action` (connector `instagram`, account `17841446814744144`):
   - Imagen: `create_image_post` con `image_url` y `caption`.
   - Carrusel: `create_carousel_post` con `image_urls` (en orden) y `caption`.
   - Historia: `create_story` con `image_url` o `video_url`.
   - Reel: `create_video_post` con `video_url`, `caption` y `share_to_feed: true`.
   Ante un error de esquema, consultar `list_actions` para ver el formato exacto.
5. Si Instagram rechaza el archivo, corregir la causa (formato, tamaño, proporción) y reintentar **una sola vez**. Si vuelve a fallar, registrar el error y terminar.
6. **Nunca publicar dos veces lo mismo.** Si no está claro si se publicó, consultar `get_data` (conector `instagram`, campos `date`, `media_id`, `media_permalink`, `media_product_type`) de los últimos 3 días antes de reintentar.

## Paso 5 — Registrar
Agregar una fila a `publicaciones.md`: fecha, franja (`mañana` o `tarde`), formato, tema y diseño, productos con precios usados, resultado (`publicado` o `falló`) y el permalink o el error. **El formato empieza siempre con una de estas palabras:** `Historia`, `Imagen de feed`, `Carrusel` o `Reel`. Así se cuenta la semana: todo lo que no empiece con `Historia` es una publicación de feed. Hacer commit y push.

## Informe semanal (los domingos, antes de publicar)
Con `get_data` del conector `instagram` (campos de media: `date`, `media_product_type`, `media_type`, `media_reach`, `media_views`, `media_like_count`, `media_saved`, `media_shares`, `media_follows`, últimos 7 días) escribir `informes/AAAA-MM-DD-semana.md` con 5 líneas: qué formato rindió más, qué tema, y qué cambiar en el calendario de la semana siguiente. Usarlo para ajustar el Paso 1 (por ejemplo, cambiar los días de las 2 publicaciones de feed, nunca el máximo de 2 por semana, que solo cambia el dueño). Las historias duran 24 horas: si Windsor lo permite, en la ejecución de la tarde consultar las métricas de la historia de la mañana (`story_id`, `story_reach`, `story_views`, `story_replies`, `story_exits`) y anotar el alcance en el registro; si da error, omitirlo.

## Reglas fijas
- Solo lectura sobre `negocio.md` y `ofertas/`. Estos archivos los actualiza el dueño.
- No responder, ocultar ni borrar comentarios a menos que el dueño lo pida.
- No publicar datos personales de clientes.
- No subir al repo nada que no sea para publicar (el repo es público).
- Si una herramienta falla de forma repetida, parar y dejar el error en el registro. Mejor no publicar que publicar algo roto o equivocado.
