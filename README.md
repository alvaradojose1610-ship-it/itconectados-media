# itconectados-media

Imágenes y videos que se publican en Instagram (@itconectados). Hay una carpeta por pieza.

## Línea editorial vigente: "Cada post, un mundo distinto" (desde el 28-dic-2026, manda sobre TODO lo de abajo)

Pedido de Jose (27-dic-2026): *"todo es lo mismo, son cuadernos, solamente cambia el texto… algo más dinámico… tenemos que innovar"*. Las series "Adiós al cuaderno" y la de fondo oscuro con resaltador quedan **retiradas**: ni posts ni historias en esos estilos.

**La idea:** lo que se repite es la calidad y el producto real, nunca la plantilla. Cada pieza tiene su propio color, su propia composición y su propio movimiento, y el **sistema de verdad** es el protagonista.

### Formatos que rotan (nunca dos seguidos iguales; máximo 2 del mismo entre 9 posts)
1. **Maqueta 3D**: un negocio en miniatura construido alrededor de la pantalla real (ej. `estudio/2026-12-28-local-15cm`). Cada rubro con su objeto gigante, su color y su recorrido de cámara.
2. **Duelo**: pantalla partida, dos formas de hacer lo mismo con contador (ej. `estudio/2026-12-29-duelo-blusa`). Los números se cuentan de verdad en el sistema.
3. **Guía para guardar**: carrusel útil aunque nunca nos compren, con un paisaje que continúa de placa en placa (ej. `estudio/2026-12-30-google-maps`). Datos verificados en la fuente oficial.
4. **Producto en primer plano**: foto o pantalla real gigante, cortes al ritmo de la música, casi sin texto.
5. **Proyecto real**: la web o tienda de un cliente con permiso (Tío Jaime, GPar, Encajas), antes y después.
6. **Juego**: "pausa el video", "encuentra el error en este inventario", "¿cuál pagó?". El que mira participa.
7. **Con voz**: la voz oficial (reels-dic-4/VOZ.md) contando una historia corta sobre pantallas en movimiento.

### Reglas que no se negocian
- **Portada con objeto, pantalla o foto que ocupe más de la mitad.** Prohibidas las portadas de puro texto.
- **Color de fondo distinto al del post anterior**, y no más de una vez entre los 9 últimos.
- Movimiento desde el cuadro 0 y **el producto en pantalla antes del segundo 3**. Reels de 10-16 s. El texto cabe en 6 palabras.
- Cambian también la letra, la música (cada `audio.py` con otro ritmo) y la estructura.
- Antes de programar: `python3 estudio/lib/revisa_feed.py nueva.jpg -- <9 últimas portadas>` y **mirar** `/tmp/cuadricula.jpg` como si fueras un visitante. Si dice REPITE, o si la cuadrícula se ve monótona, la pieza se rehace.
- Capturas reales con "datos de ejemplo". No inventar precios, métricas, testimonios ni funciones. No nombrar a Sixto ni a la clínica oftalmológica. Sin caras reconocibles.
- Un post de feed al día como máximo, y **mejor saltarse un día que publicar algo flojo**.
- Descripción: primera línea con palabras que la gente busca, texto corto y una sola pregunta al final. Sin bloques de hashtags.

### Estudio (`estudio/`)
- `lib/maqueta.js`: piezas 3D (teléfono con pantallas y toques, toldo, hamburguesa, moto, planta…). `lib/musica.py`: instrumentos y efectos propios. `lib/film.js`: filma cualquier página con `window.DUR`, `window.ready` y `window.frame(t)`.
- Probar cuadros: `NODE_PATH=$(npm root -g) node estudio/lib/film.js <pieza>/index.html x --stills 0,2,5 --out /tmp/st` (la ruta de la pieza es relativa a `estudio/`; carruseles con `--w 1080 --h 1350`).
- Video final: `python3 estudio/<pieza>/audio.py /tmp/a.wav` y luego `... film.js <pieza>/index.html /tmp/reel.mp4 --audio /tmp/a.wav --jobs 4` (unos 2 minutos).
- Capturas nítidas: `estudio/capturas/` tiene los guiones que recorren Pedidos ITC corriendo local (Postgres local, `prisma db push`, `db:seed`, `next dev -p 3111`).
- Capturas de Óptica 2.0: `estudio/capturas/optica.js` (la app corre local; los pasos están en la primera línea del archivo).
- **Copiar una pieza y cambiarle el texto está prohibido**: se reutilizan las herramientas, no el diseño.
- Portada: en la cuadrícula se ve solo de y=240 a y=1680. Deja el título por debajo de y≈300.
- Letras nuevas (licencia abierta OFL): `fuentes/abril-fatface…` y `fuentes/anton…`.

### Banco de ideas (tachar al usar, agregar las que salgan de la revisión semanal)
- Juego: "Pausa cuando el inventario cuadre" (números girando sobre un estante 3D).
- ~~Maqueta 3D de óptica: unos lentes gigantes que al girar enfocan la pantalla de Óptica 2.0.~~ Usada: `estudio/2027-01-02-lentes-optica` (el cristal enfoca de verdad lo que hay detrás; sirve como lupa para otras escenas).
- ~~Calendario 2027 con feriados y fechas de venta.~~ Usada: `estudio/2027-01-01-calendario`. Cerca de cada fecha se puede hacer una pieza propia (Carnaval 8-9 feb, Enamorados 14 feb).
- Dato del 30-dic: la maqueta 3D del 28 fue la pieza de más alcance (247, 2 compartidos) y el duelo del 29 llevaba 45 el primer día. Lo 3D y lo atado a una fecha rinden más.
- ~~Año nuevo (31-dic): un 2027 armado con objetos de 27 negocios distintos.~~ Usada: `estudio/2026-12-31-2027-negocios`. Sus 27 objetos (`objetos.js`) sirven como piezas sueltas para otras escenas.
- ~~Producto en primer plano: uñas (fotos de Glam Nails) y la agenda que se llena al ritmo de la música.~~ Rubro usado el 3-ene.
- Proyecto real: Tío Jaime, el mismo mueble cambiando de color en la tienda online.
- ~~Duelo de cobranza: 9 mensajes incómodos vs. un recordatorio (academias).~~ Usada como tiro libre 3D: `estudio/2027-01-04-tiro-libre-academia` (los globos de chat con patas son personajes que pueden volver, en otra escena y otro color).
- ~~Juego "pausa y te sale tu color" para salones de uñas.~~ Usada: `estudio/2027-01-03-unas-tu-color`.
- Día de Reyes (6-ene): tres regalos gigantes para un negocio, en 3D.
- Guía: "Qué pedir antes de pagar por una página web", como lista de chequeo de un taller mecánico.
- Con voz: "Un día de Carlos, el de la hamburguesería", todo contado por notificaciones en la pantalla bloqueada.

---

## [RETIRADA el 27-dic] Línea editorial: Adiós al cuaderno (18 al 27-dic-2026)

Pedido de Jose (16-dic-2026). Desde el viernes 18-dic la cuenta sigue la serie **"Adiós al cuaderno"** en lugar de la línea anterior. Las secciones de más abajo quedan solo como historial; donde choquen con esta, gana esta.

**La idea:** todo negocio venezolano tiene un cuaderno (el del fiado, el de las citas, el de la caja, el de las fórmulas). Cada episodio le quita el suyo a un negocio y muestra la **pantalla real** del sistema que lo reemplaza.

**Estilo (reels, carruseles e historias):**
- Hoja de cuaderno escolar: papel claro, renglones azul claro, margen rojo a la izquierda.
- Letra a mano en bolígrafo azul; tachones y correcciones en rojo.
- El cuaderno habla en primera persona ("Yo soy el cuaderno de la caja...").
- La hoja se arranca y aparece la pantalla real del sistema, con la etiqueta **"Datos de ejemplo"**.
- Cierre siempre igual: **"Adiós, cuaderno."**

**Prohibido:** caras o personas, fotos de stock, degradados, emojis dentro de las imágenes. La clínica oftalmológica cliente no se nombra (tampoco Sixto). No inventar precios, métricas, testimonios ni funciones.

**Reglas de publicación:**
- Máximo **un post de feed al día** (reel o carrusel). Historias aparte, una diaria.
- **No repetir tema en 14 días** (ver "Temas ya usados" en publicaciones.md).
- Descripciones distintas entre sí, escritas como habla el cuaderno o como cuenta el episodio. **Sin** "Comenta...", "Envíaselo a...", "Síguenos..." y **sin bloques de hashtags** (como mucho 1-2 palabras clave naturales en el texto).
- Las piezas listas de Jose vienen con su `caption.txt`: se publica ese texto tal cual.

**Piezas listas (hechas por Jose, cada una con caption.txt; se suben a `adios-al-cuaderno/` en este repo):**
| Fecha | Hora Caracas | Pieza |
|---|---|---|
| Vie 18-dic | 7:00 pm | Carrusel lanzamiento de la serie |
| Sáb 19-dic | 7:00 pm | Reel Ep. 1: el cuaderno del consultorio |
| Dom 20-dic | 7:00 pm | Reel "Confesiones de un cuaderno" |
| Lun 21-dic | 7:00 pm | Carrusel Ep. 2: la academia |
| Jue 24-dic | 11:00 am | Carrusel "Carta al Niño Jesús" (del cuaderno) |
| Lun 28-dic | 7:00 pm | Reel Ep. 3: la caja de la óptica |

**Por producir en el mismo estilo:**
| Fecha | Hora | Pieza |
|---|---|---|
| Sáb 26-dic | 7:00 pm | Reel "Mientras comes hallacas" (lo que el sistema hace solo mientras el dueño celebra) |
| Mar 29-dic | 7:00 pm | Carrusel "7 tareas que salen del cuaderno en 2027" |
| Mié 30-dic | 7:00 pm | Reel Collab con Tío Jaime (o GPar): su cuaderno de pedidos y colores vs. la tienda online. Reaprovechar las pantallas de `reels-dic-5/reel_tiojaime_color.mp4` (el reel viejo no salió el 16) rehechas en estilo cuaderno. Invitar a la cuenta del cliente como colaborador si Windsor lo permite. |
| Jue 31-dic | 7:00 pm | Carrusel "2026 sin cuaderno" (cierre de año) |

Días libres de la serie (22, 23, 25, 27-dic): se pueden dejar sin post o cubrir con una pieza corta en estilo cuaderno; nunca con el estilo viejo.

---

## Línea editorial y visual anterior (10-dic-2026; reemplazada desde el 18-dic por "Adiós al cuaderno")

**Una sola idea de marca:** *"Tu negocio, en una sola pantalla."* IT Conectados es el aliado que le quita al dueño de negocio venezolano el cuaderno, el Excel y la calculadora. Cada pieza muestra UN dolor real y cómo un sistema lo resuelve. Hablamos como un amigo que sabe de tecnología: cercano, con humor venezolano, sin tecnicismos y con tuteo.

**Ritmo:** 1 post al día (reel o carrusel, a las 7:00 pm de Caracas) + 1 historia diaria a las 9:41 am. Por semana: 4-5 reels, 1-2 carruseles para guardar.

**Series fijas (siempre con el mismo nombre y la misma etiqueta naranja arriba):**
1. **¿SE PUEDE AUTOMATIZAR? · EP. N**: una tarea del público, "SÍ" gigante y 3 pasos. Cierra pidiendo la próxima tarea en comentarios.
2. **DAME UNA SEÑAL / SEÑAL #N**: 5 señales con humor, pensado para enviarlo al socio.
3. **POV**: una situación de dueño de negocio (11 pm, tasa nueva, paciente que "ya pagó") y cómo se ve con el sistema.
4. **CALIFICANDO**: notas de 0/10 a 10/10 a cómo se hacen las cosas hoy.
5. **ANTES / DESPUÉS** y **PROYECTO REAL** (Tío Jaime, Encajas, GPar), con pantallas reales y datos de ejemplo.
6. **Carrusel GUÁRDALO**: listas de 7 (fugas, errores, tareas), 9 placas.

**Temporada 1 de "¿Se puede automatizar?" (un episodio cada viernes):** Ep. 1 cobrarle a los que te deben (11-dic) · Ep. 2 cambiar todos los precios con la tasa del día · Ep. 3 confirmar citas por WhatsApp para que no te dejen plantado · Ep. 4 que te avise cuando se está acabando la mercancía · Ep. 5 saber cuánto vendiste ayer sin sumar nada · Ep. 6 recuperar a los clientes que no vuelven. Si en comentarios piden otra tarea, esa entra de primera en el siguiente episodio y se le menciona.

**Pilares por semana:** A) cualquier negocio y automatización 50% · B) ópticas 30% · C) proyectos reales 20%. Nunca 2 días seguidos del mismo pilar.

**Visual (igual en reels, carruseles e historias):**
- Fondo oscuro #111318 con cuadrícula sutil; Poppins ExtraBold grande; palabra clave con resaltador lima #D7FF3A y texto negro.
- Etiqueta de serie en píldora naranja #FF5A1F arriba. Tarjetas papel #F4F3EF con borde negro y sombra violeta #6C4BFF.
- Cierre siempre igual: frase + "Comenta PALABRA…" + píldora violeta @itconectados. Barra de progreso lima abajo en los reels.
- Pantallas de sistemas con la etiqueta "Datos de ejemplo". Sin emojis dentro de imágenes (la fuente no los dibuja).
- Generador y plantillas: reels-dic/src (engine.py). Material real: material/demo_opticas_64s.mp4.

**Reel:** 10-15 s, gancho de 3-6 palabras gigantes en el cuadro 1 (dolor o resultado), producto o solución en pantalla antes del segundo 3, un solo beneficio, CTA en los últimos 2-3 s. Sin voz; música original sintetizada.

**Descripción:** gancho en la línea 1 · palabras clave de búsqueda (sistema de inventario, software para ópticas, página web, Venezuela) · una pregunta · "💬 Comenta PALABRA…" · "📲 Envíaselo a…" cuando aplique · "Síguenos en @itconectados…" · 2-3 hashtags.

**Datos 11-dic:** "Dame una señal" (10-dic): 78 de alcance, 93 vistas, 76% de salto en 3 s, 3,5 s de vista media, 1 compartido. El gancho genérico no retiene. En los próximos reels: el cuadro 1 debe mostrar ya el dolor concreto con un elemento visual (pantalla, chat, cifra tachada), no solo una frase; probar 2-3 ganchos del mismo reel como Trial Reels (trial_params) cuando la cuenta lo permita.

**Qué medimos cada semana:** compartidos y guardados por pieza, % de salto en 3 s, alcance de no seguidores, seguidores nuevos y comentarios con palabra clave (= oportunidades de venta).

## Guía de contenido (léela antes de diseñar)

### Objetivo
1. Ganar seguidores: el 12-nov-2026 la cuenta tenía 10.
2. Conseguir clientes.

El público son dueños de negocios en Venezuela y Latinoamérica.

### Pilares
- **A · Sistemas a tu medida y automatización (40%).** Debe enganchar a cualquier dueño de negocio, no solo a un nicho. Es el pilar para ganar seguidores.
- **B · Ópticas e historia clínica oftalmológica (35%).** Es el pilar para vender la plataforma propia.
- **C · Proyectos reales (25%).** GPar, Tío Jaime y Encajas tienen autorización para mostrar su marca. En el caso de Repuestos Motos no se nombra al cliente. Nunca se nombra a Sixto.

### Fórmulas de gancho que usan las empresas de software y SaaS
- **Demo directa:** "Este sistema literalmente hace X mientras tú haces Y."
- **Dolor:** "Si todavía [tarea tediosa] cada [día/semana], mira esto."
- **Frase contraria:** "Tu negocio no necesita más empleados, necesita un sistema."
- **POV:** "POV: tu cliente cotiza a las 11 pm y tú estás dormido."
- **Antes y después:** primero el Excel o cuaderno caótico, luego el panel.
- **Reemplazo:** "Cambia el cuaderno, el Excel y la calculadora por una sola pantalla."
- **Lista para guardar:** "X señales de que...", "X tareas que puedes automatizar", "X errores al...".

### Estructura de un reel (12–20 s, sin rostro)
| Tiempo | Qué va |
|---|---|
| 0–2 s | Gancho escrito en grande, con movimiento desde el primer cuadro. Sin intro de logo. |
| 2–6 s | El sistema haciendo la tarea en pantalla. |
| 6–15 s | Un solo beneficio concreto. |
| Últimos 3 s | CTA: "Comenta X" + "Síguenos para más". |

Regla: un reel muestra una sola función. Para un mismo demo, prueba ganchos distintos en semanas distintas.

### Lo que dicen los datos (12-nov-2026)
- El mejor post fue el carrusel de ópticas: 201 de alcance, 6 compartidos y 15 visitas al perfil.
- Más del 90% del alcance viene de no seguidores.
- El alcance cae a cero los días sin post, así que hay que publicar 4 veces por semana.
- El reel de catálogo tuvo 65% de salto antes de los 3 s y unos 4 s de vista media. Hay que mejorar el gancho.
- 0 guardados. Cada semana debe haber al menos 2 piezas útiles para guardar.

### Visual
- Paleta: #111318, #F4F3EF, #6C4BFF, #D7FF3A y #FF5A1F de acento.
- Tipografía: Poppins 800 muy grande, resaltador lima detrás de las palabras clave.
- Las tarjetas con mockups llevan borde negro y sombra violeta.
- Hay que variar los layouts. Ver `automatiza/` (portada oscura con placas claras), `repuestos-motos/` (todo oscuro) y `opticas/` (todo claro).
- Los datos de pantallas de ejemplo se marcan como "ejemplo".

### Descripción
1. Gancho en la primera línea.
2. Palabras clave de búsqueda.
3. Una pregunta.
4. CTA "Comenta PALABRA y te contamos…".
5. "Síguenos para más…".
6. 2–3 hashtags.

## Plan v2 · Innovar y llegar a más gente (13-nov-2026)

### Lo que hacen las cuentas de tecnología que crecen
- **Canva:** el producto es el contenido. Publica tutoriales cortos donde la herramienta hace la tarea en pantalla.
- **Asana:** carruseles en **series con nombre** que vuelven cada semana, cada uno sobre un dolor concreto.
- **Grammarly:** humor sobre el **problema** y no sobre el software. La gente lo comparte porque se siente identificada.
- **HubSpot y Mailchimp:** detrás de cámaras y una personalidad propia que la distingue de las demás marcas SaaS.
- **Notion:** plantillas y recursos útiles que la gente guarda.

### Lo que premia Instagram en 2026
- **Envíos por DM:** son la señal más fuerte para llegar a no seguidores. Nuestro mejor post (Ópticas) fue también el más compartido.
- **Tiempo de vista y repeticiones:** los reels deben durar menos de 30 s para gente nueva y tener el gancho antes de los 2 s.
- **Carruseles:** generan unas 9 veces más guardados que una foto y admiten hasta 20 placas.
- **Trial Reels:** se muestran solo a no seguidores. Sirven para probar 2 o 3 ganchos del mismo demo.
- **Conversación:** responder los comentarios en menos de 24 h. Contenido original, sin marcas de agua.

### Series fijas de @itconectados
1. **"¿Se puede automatizar?"** El público propone una tarea y respondemos con la solución en un carrusel. Genera comunidad y comentarios.
2. **"Antes / Después":** primero el cuaderno o el Excel caótico, luego el panel. Reel de 12–20 s.
3. **"Señales de que…"** Carrusel con humor venezolano sobre el dolor: la tasa del día, el cuaderno de fiado, el "¿quién vendió esto?". Está hecho para que lo envíen al socio.
4. **"POV" de 3 ganchos:** el mismo demo con tres ganchos distintos, publicado como Trial Reels.
5. **Proyecto real:** cómo lo construimos, con GPar, Tío Jaime y Encajas (se puede hacer como post Collab con su cuenta).

### Stories (diario)
Encuestas sobre qué tarea automatizar, una pantalla del día y un repost del post nuevo. Las respuestas alimentan la serie "¿Se puede automatizar?".

### Calendario (4 posts por semana)
| Fecha | Pieza | Pilar | Estado |
|---|---|---|---|
| Vie 13-nov | Carrusel Automatiza (5 tareas) | A | ✅ Publicado |
| Sáb 14-nov | Carrusel Repuestos Motos | C | ✅ Publicado |
| Lun 16-nov | Reel Encajas + Reel POV tasa BCV | C / A | ✅ Publicados (⚠️ dos el mismo día) |
| Mar 17-nov | Reel POV óptica fórmula | B | ✅ Publicado |
| Mié 18-nov | Reel Ópticas "un día con el sistema" | B | ✅ Publicado (⚠️ Ópticas dos días seguidos) |
| Vie 20-nov | Imagen "Cuello de botella" | A | Programado |
| Sáb 21-nov | "¿Se puede automatizar?" Ep. 1 | A | Lo produce el paquete semanal |
| Lun 23-nov | Reel POV cotización 11 pm (3 ganchos como Trial Reels) | A | Lo produce el paquete semanal |
| Mié 25-nov | Reel Historia Clínica (relanzamiento con gancho más amplio) | B | Lo produce el paquete semanal |

Pendientes que ya no van: "7 señales…" y "Antes/Después Ópticas" se mueven a diciembre (Ópticas ya tuvo 2 reels esta semana).

**Anti-repetición:** antes de producir o publicar, lee `publicaciones.md` (registro y reglas) y el último informe en `referentes/`. Agrega cada publicación al registro.

**Instrucción para el paquete semanal:** antes de diseñar, lee esta sección "Plan v2", produce las piezas de la tabla que falten, usa las series fijas y marca cada pieza como publicada aquí.

### Métricas que miramos cada semana
Compartidos y guardados por post, alcance de no seguidores, seguidores nuevos y comentarios con palabra clave.
