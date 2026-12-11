# MontAI — guía de trabajo para agentes de IA

> Documento de traspaso. Escrito para que **cualquier** asistente de IA (Claude, GPT, Gemini, Copilot…)
> pueda continuar el trabajo sin contexto previo. Si vas a tocar este proyecto, lee esto primero.
>
> ⚠️ **Este repositorio es PÚBLICO** (github.com/Montpla/montai-web). No escribas aquí tokens,
> claves de API ni identificadores de infraestructura. Esos datos están en `_INFRA-PRIVADO.md`,
> que está en `.gitignore` y nunca debe subirse.

---

## 1. Qué es esto

**MontAI** es una agencia española de **inteligencia artificial** para pequeños negocios. Hace cuatro
tipos de trabajo, y la web debe presentarlos todos (no solo WhatsApp):

1. **Agentes de IA** — el servicio principal (sin etiqueta «Servicio estrella» en la web: el dueño la quitó): un agente que atiende WhatsApp, resuelve dudas y agenda
   citas solo. Es el único que se puede probar en vivo, por eso protagoniza la historia de la portada.
   **Canal: solo WhatsApp** (confirmado por el dueño). No ofrezcas agentes en web, correo, teléfono,
   redes ni Telegram; en el texto de un artículo se pueden explicar como tema, pero no como servicio nuestro.
2. **Desarrollo a medida** con IA: automatizaciones (n8n, Make…), apps, webs y herramientas internas.
   La automatización va aquí dentro, no como servicio aparte.
3. **Consultoría y estrategia**: diagnóstico y plan de qué hacer con IA.
4. **Formación y mentoría**.

No añadas a la web servicios fuera de esta lista sin que el dueño lo confirme.

Este repositorio es **solo la web** (`montai.es`). El sistema completo tiene más piezas:

| Pieza | Dónde vive | Qué hace |
|---|---|---|
| **Web pública** | este repo → Vercel | Capta clientes y los lleva al agente |
| **Bot de WhatsApp** | n8n (workflow) | El producto: atiende, agenda, guarda leads |
| **Bot de Telegram** | n8n (workflow) | Canal secundario, sigue activo |
| **CRM** | Airtable | Tablas `Leads` y `Citas` |
| **Puente WhatsApp** | Evolution API | Conecta WhatsApp con n8n |
| **Blog automático** | tarea programada local | Publica 1 artículo/semana en este repo |

Detalles de acceso, IDs y nombres de credenciales: **`_INFRA-PRIVADO.md`** (local, no versionado).

---

## 2. La web

**Sitio estático puro.** Sin build, sin framework, sin dependencias. Se edita el HTML y ya.

```
index.html          Home. CSS propio embebido en <style>. NO usa Tailwind.
404.html            Página de error (Vercel la sirve sola con estado 404). noindex.
privacidad.html     Política de privacidad (RGPD)
sectores/*.html     Páginas por sector. GENERADAS, no se editan a mano (ver §2.1)
servicios/*.html    Una página por servicio (agentes, desarrollo, consultoría, formación). GENERADAS (§2.4)
agencia-ia-caceres.html  Página local «Agencia de IA en Cáceres». GENERADA (§2.4)
css/montai.css      Estilos compartidos de sectores/, blog/, privacidad y 404: el MISMO diseño que la
                    portada (paleta, tipografía, botones, cabecera .topbar y pie .foot). La home los
                    lleva en línea a propósito: es la página de entrada. Si cambias la cabecera o el
                    pie de la portada, cámbialos también aquí, en el HTML de esas páginas y en
                    _generar-sectores.py.
_generar-sectores.py  Generador de sectores/. Los textos viven aquí.
_generar-servicios.py Generador de servicios/ y de agencia-ia-caceres.html. Los textos viven aquí.
_comun.py           Cabecera, pie, icono y piezas comunes de los generadores
_cabecera_pie.py    Copia la cabecera y el pie de _comun.py al blog, privacidad y 404
_generar-sitemap.py Regenera sitemap.xml (todas las páginas, con su fecha real)
blog/index.html     Índice del blog
blog/*.html         Artículos (misma plantilla, ver §5)
blog/style.css      Lo propio del blog; se carga DESPUÉS de css/montai.css
sitemap.xml         GENERADO: ejecuta `python _generar-sitemap.py` tras añadir o cambiar páginas
robots.txt
llms.txt            Resumen del sitio para asistentes de IA (AI SEO). Ver §2.2
vercel.json         Cabeceras de seguridad (CSP, X-Frame-Options...). Ver §2.3
*.png, favicon.*    Iconos
slides-video.html   Presentación suelta, no enlazada desde el menú
```

### 2.1. Páginas de sector

`sectores/*.html` **están generadas**. Si editas el HTML a mano, el siguiente
`python _generar-sectores.py` se lo lleva por delante. **Edita los textos en el script.**

Existen por dos motivos, y conviene no perder ninguno de vista al tocarlas:

1. **SEO.** "IA para clínicas dentales" compite mucho menos que "automatizar whatsapp negocio",
   donde la web hoy no aparece. Es una apuesta a medio plazo.
2. **Venta.** Al visitar un negocio se le manda una página escrita *para su sector*, no la home
   genérica. Esto sirve desde el primer día, sin esperar a posicionar.

**Cada sector lleva un texto distinto en su enlace de WhatsApp** (`?text=Hola MontAI, tengo una
clínica dental…`). Así se sabe desde qué página ha escrito cada persona sin necesidad de
herramientas. No lo unifiques.

**Añadir un sector:** copia un bloque de `SECTORES` en el script, cambia los textos, ejecuta el
script y luego: `python _generar-sitemap.py`, la línea en `llms.txt`, una tarjeta en la sección
`#sectores` de `index.html`, la entrada en `SECTORES` de `_comun.py` y las comprobaciones de §8.
Cada sector lleva sus propios títulos de sección, su paso 2, sus guías del blog y sus servicios
relacionados (campos `pains_h2`, `servs_h2`, `paso2`, `guias`, `servicios_rel`): no los copies
de otro sector, Google penaliza las páginas casi idénticas.

### 2.2. AI SEO (llms.txt, WebMCP, datos estructurados)

Se añadió en noviembre de 2026 a raíz de una auditoría SEO (77/100). Mantenlo:

- **`llms.txt`**: índice en Markdown del sitio para asistentes de IA. **Cada artículo o sector
  nuevo se añade aquí también**, igual que al sitemap.
- **WebMCP**: la home registra dos herramientas para agentes de IA del navegador
  (`obtener_informacion_montai`, `contactar_por_whatsapp`) en el último `<script>` de `index.html`.
  Leen los datos del propio DOM (`#servicios h3`, `#sectores a.card`, `#proceso h3`, `#faq .faq-item`):
  si cambias esas clases o ids, actualiza el script. Usa `document.modelContext` (con
  `navigator.modelContext` de respaldo) y no hace nada si el navegador no lo soporta.
- **JSON-LD de la home**: un `@graph` con Organization/ProfessionalService, WebSite, WebPage
  (con `about`/`mentions`) y BreadcrumbList, más el FAQPage. **El FAQPage debe coincidir con las
  preguntas visibles** de `#faq`: si cambias una pregunta, cámbiala en los dos sitios.
- **El FAQ no es un acordeón** a propósito: Google da menos peso al contenido oculto en
  `<details>`/pestañas. No lo vuelvas a plegar.
- Title de la home ≤ 60 caracteres y meta description ≤ 160. H1 de la portada:
  «Agencia de inteligencia artificial para negocios pequeños» (pedido por la auditoría SEO: el H1
  debe decir qué somos). El JSON-LD de la organización lleva teléfono, calle de Cáceres y el
  catálogo de los cuatro servicios con su URL, y **ningún `"price"`**.

### 2.3. Cabeceras de seguridad (`vercel.json`)

La CSP lista los únicos orígenes externos permitidos: Cloudinary y base44 (imágenes), Google Fonts
y `cdn.tailwindcss.com` (ya no lo usa ninguna página; se puede quitar). **Si una página nueva carga algo de otro dominio, hay
que añadirlo a la CSP o el navegador lo bloqueará en silencio.** Después de publicar, abre la página
y mira la consola: un error "Content Security Policy" significa que falta un origen.

### 2.4. Páginas de servicio y de Cáceres

Nacen de la auditoría SEO de diciembre de 2026: Google no tenía una URL propia para posicionar
«consultoría de IA para pymes», «formación en IA para equipos» o «agencia de IA en Cáceres».
`servicios/*.html` y `agencia-ia-caceres.html` **están generadas** por `_generar-servicios.py`:
edita los textos allí y ejecuta `python _generar-servicios.py && python _generar-sitemap.py`.

- Los textos siguen el documento «Textos SEO para MontAI» (dic. 2026), adaptados a «solo WhatsApp»:
  el documento decía «WhatsApp, web y correo» para el agente y eso NO se publica. Los campos de
  cada página (problema, incluye, ejemplo, extra, como, precio, encaja, faq) están descritos en
  el propio generador. Las URL del documento (`/servicios/agentes-ia/`, `/servicios/x/`) redirigen
  a las reales en `vercel.json`.
- Cada página tiene title (≤ 60), meta description (≤ 160), H1 propio y JSON-LD
  (Service o ProfessionalService + BreadcrumbList + FAQPage que coincide con su FAQ visible).
- **Sin precios** ni `"price"` en los datos estructurados (ni siquiera `"price": "0"`: Google lo
  puede leer como servicio gratuito).
- La portada enlaza a cada servicio desde su tarjeta («Todo sobre…») y el pie de todas las páginas
  enlaza los cuatro servicios y la página de Cáceres.
- Dirección pública: «Calle Marqués de Oquendo, Cáceres». No inventes número, código postal ni
  horario: no los tenemos.

### Despliegue

`git push origin master` → **Vercel despliega solo**. No hay más pasos.

**Verificación obligatoria** — que exista el commit en local NO significa que esté publicado:

```bash
git status -sb                 # debe decir rama sincronizada, no "ahead of origin"
git log origin/master -1       # debe aparecer TU commit
curl -sk -o /dev/null -w "%{http_code}" https://www.montai.es/<pagina>   # debe dar 200
```

Ya ha pasado que un artículo quedara commiteado pero sin subir y nadie se enterase durante días.
**Verifica siempre contra la URL pública, no contra el repo local.**

---

## 3. Reglas de diseño (no negociables)

Portada de diciembre de 2026 hecha sobre **una maqueta que diseñó el propio dueño** («La IA, puesta a
trabajar en tu negocio») y adaptada a MontAI. Noche cálida: negro tostado, ámbar y naranja, un bloque
crema para sectores y una lámina holográfica interactiva en el héroe. El blog, los sectores, la
privacidad y la 404 usan `css/montai.css`, que replica ese mismo diseño (cabecera y pie idénticos a
los de la portada, bloque crema en «Qué hace por ti» de cada sector, sin brillos naranjas de fondo).

- Portada: fondo `#0b0a09`, texto `#f6f0e3`, acentos **ámbar** `#ffa028` y **naranja** `#ff6b1a`,
  bloque crema `#f3ead9`. El verde de WhatsApp `#25D366` solo en botones/enlaces de WhatsApp.
- Tipografía: **Archivo** (titulares condensados en mayúsculas, `font-stretch:70%`) + **IBM Plex Mono**
  (400/500/700) para reloj, etiquetas y la lámina. Google Fonts.
- **Sin fotos en la portada** (las de `img/` las usan las páginas de sector y el blog). No uses
  imágenes generadas por IA: el dueño no quiere que la web «parezca hecha con IA».
- CSS y JS de la portada van **en línea** en `index.html`; no hay librerías.

Decisiones deliberadas. **No las "simplifiques":**

1. **Los botones de WhatsApp son SÓLIDOS y verdes.** Son los que convierten. El botón «Hablemos →» de la
   barra (ámbar) lleva a `#contacto`, el cierre con dos botones grandes: WhatsApp y correo.
2. **La lámina del héroe (`#clothStage`) es WebGL nativo, sin Three.js** (la maqueta traía 865 KB de
   Three.js; se reescribió en ~250 líneas con el mismo sombreado). Si no hay WebGL se ve el póster
   `.poster`. En móvil el lienzo usa `touch-action:pan-y` para que el dedo siga desplazando la página.
3. **La historia `#historia`**: 4 capítulos (08:12 → 11:40 → 16:20 → 23:47) y un móvil `sticky` que
   va mostrando mensajes (array `STORY` del primer script). Lleva «Recreación con un negocio ficticio».
4. **El reloj del héroe y el del cierre muestran la hora real de España** (`Europe/Madrid`).
5. **`#orientacion` («¿Por dónde empiezo?») son respuestas escritas a mano**, no una IA, y así lo dice
   la nota. Cada respuesta termina con un enlace a WhatsApp con el problema del usuario precargado.
   El agente real se prueba en `#probar` (número + QR + 3 pruebas).

### Contraste (medido)

`--faint #8f826d` sobre `#0b0a09` 5,26 · `--muted #b9ab94` sobre `#100e0c` 8,55 · ámbar sobre fondo 9,71 ·
texto del botón verde 7,76 · texto `#5d4f3a` sobre crema 6,65. Si cambias colores, vuelve a medir.

### Rendimiento

HTML ~105 KB (mucho es JSON-LD y el QR en SVG), sin imágenes de entrada. La lámina se pausa fuera de
pantalla y con la pestaña oculta. **No metas Three.js ni Tailwind por CDN.**

### Piezas interactivas de la home

- **Servicios** `#servicios`: 4 `article.svc`, cada uno con lista, un `.svc-example` y su plazo típico
  (`.svc-meta`): agente 7–14 días laborables · desarrollo 2–4 semanas · plan de consultoría 5 días
  laborables · taller en 1 semana (programa en 4 sesiones). Plazos dados por el dueño; si cambian,
  cámbialos también en la FAQ, el JSON-LD, la orientación, WebMCP y `llms.txt`.
  WebMCP lee `#servicios h3`: deben ser exactamente los 4 servicios.
- **Calculadora** `#calculadora`: horas/semana × 4,33 × % automatizable × coste/hora.
  El botón abre WhatsApp con los números escritos.
- **Pruebas** de `#probar`: cada una abre WhatsApp con su pregunta escrita. **QR** oculto en móvil
  (generado con `segno`; si cambia el número, regenéralo).
- **Sectores** `#sectores`: tarjetas crema `a.sector.card` que enlazan a las páginas de sector
  (las lee WebMCP).
- **Contacto** `#contacto` (cierre) y **aviso legal resumido** `#aviso-legal` al final de la home; el
  aviso completo sigue en `/privacidad.html#aviso-legal`.
- **FAQ** `#faq`: acordeón; cada `.faq-item` lleva `h3 > button.faq-q` y `.body`. El texto debe
  coincidir con el `FAQPage` del JSON-LD.

### Redirecciones (vercel.json)

`vercel.json` lleva `redirects` 308 para direcciones que la gente o los buscadores piden y no existen:
sin `.html` (`/privacidad`, `/sectores/<slug>`, `/blog/<slug>`), secciones sueltas (`/contacto`,
`/servicios`, `/aviso-legal`…) y `/apple-touch-icon-precomposed.png`. Si en Vercel (Observability →
404) aparece otra URL rota, añádela ahí en vez de crear una página.

## 4. Reglas de contenido (no negociables)

**Canal de contacto: WhatsApp** (y el email como alternativa para quien no quiera escribir por
WhatsApp). Los CTA genéricos (cierre, pie) llevan este enlace:

```
https://wa.me/34676085750?text=Hola%20MontAI%2C%20vengo%20de%20la%20web%20y%20quiero%20automatizar%20mi%20negocio
```

- Los CTA específicos (pruebas de `#probar`, calculadora, diagnóstico, «mi sector no está») llevan
  **su propio texto precargado** a propósito: así se sabe desde dónde escribe cada persona, igual
  que en las páginas de sector. No los unifiques.
- El icono es el símbolo SVG `#wa-icon`. **Ninguna página lleva botón flotante**: el botón «Hablemos →» de la barra fija (a `/#contacto`) hace ese papel en toda la web.
- **Nunca** introduzcas enlaces `t.me` ni clases `tg-icon` / `tg-float`. La web usó Telegram hasta
  julio de 2026 y quedan referencias en documentación antigua: ignóralas.
- Matiz: en el **texto** de un artículo sí se puede mencionar Telegram como tema (el bot también lo
  atiende). Lo prohibido es que Telegram aparezca en los **CTA o enlaces de contacto**.

**Nunca inventes:**

- **Testimonios.** Los antiguos ("Juan M.", "María G.", con inicial en vez de foto y sin empresa)
  se retiraron porque se leían como falsos y restaban credibilidad. No los repongas ni crees otros.
  Solo se añadirá prueba social cuando haya un cliente real que permita nombre + empresa + cifra.
- **Precios.** El dueño nunca ha dado cifras. La sección de precio responde la objeción con honestidad
  ("presupuesto cerrado antes de empezar, sin cuotas sorpresa") sin dar números. Mantenlo así.
- **Estadísticas con fuente.** Se retiró un "+30% en ventas · Garantizado" por poco creíble. Si usas
  cifras en un artículo, mantenlas genéricas y sin atribuir a estudios inventados.

**Argumento central de la web:** MontAI vende agentes de IA **y tiene uno funcionando**. Por eso la
página no describe el producto: invita a **probarlo** ("Probar el agente ahora"). El CTA es la demo.
Es el mayor diferenciador frente a la competencia — consérvalo en cualquier rediseño.

---

## 5. Blog automático

Se publica **1 artículo por semana** sin intervención humana.

- **Banco de temas:** `_blog-topics.md` (en `.gitignore`, NO se sube). Formato:
  `[ ] slug | Título | palabra clave`. La rutina coge el primer `[ ]`, escribe y lo marca `[x]`.
- **Plantilla:** copia `blog/seguimiento-leads-automatico-ia.html` (estilo nocturno, sin Tailwind) y
  adapta solo: meta y JSON-LD del `<head>`, la categoría de `.crumbs`, el `<h1>` (la parte final en
  `<span class="grad">`), la fecha y los minutos de `.post-meta`, el cuerpo de `<div class="prose">`,
  el texto del bloque `.post-cta` y las dos filas de «Sigue leyendo».
  Dentro de `.prose` usa solo `p`, `h2`, `h3`, `ul/ol`, `strong`, `blockquote`, `table` y
  `<div class="callout"><strong class="hl">Título:</strong> texto</div>`. **No uses clases de Tailwind.**
- **Al publicar hay que tocar 4 ficheros:** el artículo nuevo, `blog/index.html` (copiar un `<li>` de
  `<ol class="post-list">` y ponerlo **el primero**: el más reciente va arriba y se ve más grande;
  sube también el número de «N guías», aquí y en la sección `#guias` de la portada),
  `python _generar-sitemap.py` (usa el `dateModified` del artículo) y `llms.txt` (añadir una
  línea en "Guías del blog").
- **Cada artículo debe llevar los dos scripts de analítica** en el `<head>` (ver §6). Si faltan,
  ese artículo no se mide.

⚠️ `_blog-topics.md` está en `.gitignore`, así que **no viaja con `git clone`**. Si falta, hay que
reconstruirlo mirando qué `.html` existen ya en `blog/`.

---

## 6. Analítica

Dos productos de Vercel, ambos **sin cookies, sin IP y sin perfilado** (por eso no hace falta banner
de consentimiento, y la política de privacidad §8 los declara):

```html
<script defer src="/_vercel/insights/script.js"></script>        <!-- visitas -->
<script defer src="/_vercel/speed-insights/script.js"></script>  <!-- velocidad -->
```

Están en las 12 páginas. **Cualquier página nueva debe llevarlos.**

⚠️ **Trampa conocida:** activar Web Analytics en el panel de Vercel **no publica la ruta**
`/_vercel/insights/script.js` — solo aparece **tras el siguiente despliegue**. Hasta entonces da 404,
que parece exactamente "no lo han activado". Si da 404, **lanza un despliegue antes de sacar
conclusiones**.

Comprobar que mide de verdad (que el fichero exista no basta): carga la web en un navegador y busca
en las peticiones de red un **`POST /_vercel/insights/view` → 200**. Eso es la visita registrándose.

**Ojo:** "Speed Insights" y "Web Analytics" son productos distintos en pestañas distintas del panel,
y se confunden. `speed-insights` = cómo de rápido. `insights` = cuánta gente.

---

## 7. Trampas conocidas (aprendidas a base de fallos)

| Síntoma | Causa real |
|---|---|
| "El blog lleva semanas sin publicar" | La tarea programada solo corre con la app abierta. Antes era solo los miércoles y se perdieron 3 semanas seguidas. Ahora comprueba a diario y publica solo si han pasado ≥7 días. |
| "Esto no se ha publicado" (y sí estaba) | `git status` compara contra una referencia **obsoleta**. **Haz siempre `git fetch origin` antes** de diagnosticar nada. |
| Rutas rotas de un día para otro | La carpeta del proyecto se ha movido ya dos veces (estuvo en `OneDrive\Desktop\WEB MONTAi`). Si una ruta falla, **búscala** antes de dar nada por perdido. |
| La analítica no mide | Ver §6: hace falta un despliegue posterior a la activación. |
| Texto gris ilegible | Ver §3: medir contraste sobre el fondo compuesto, no sobre negro. |

---

## 8. Antes de dar algo por terminado

```bash
# 1. Sincronizar de verdad
git fetch origin && git status -sb

# 2. Nada sensible en el commit (repo PÚBLICO)
git status --porcelain | grep -iE "env|topics|token|secret|privado"   # debe salir vacío

# 3. Sin rastros de Telegram en los CTA
grep -rn "t.me/\|tg-icon\|tg-float" *.html blog/*.html               # debe salir vacío

# 4. Analítica en toda página nueva
grep -c "_vercel/insights" <pagina>.html                             # debe dar 1

# 5. Publicado DE VERDAD
curl -sk -o /dev/null -w "%{http_code}" https://www.montai.es/<pagina>   # 200
```

Y una regla general: **verifica contra la web pública, no contra tu copia local.** La mayoría de los
fallos de este proyecto han sido cosas que parecían hechas y no lo estaban.
