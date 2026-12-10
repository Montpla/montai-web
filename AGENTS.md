# MontAI — guía de trabajo para agentes de IA

> Documento de traspaso. Escrito para que **cualquier** asistente de IA (Claude, GPT, Gemini, Copilot…)
> pueda continuar el trabajo sin contexto previo. Si vas a tocar este proyecto, lee esto primero.
>
> ⚠️ **Este repositorio es PÚBLICO** (github.com/Montpla/montai-web). No escribas aquí tokens,
> claves de API ni identificadores de infraestructura. Esos datos están en `_INFRA-PRIVADO.md`,
> que está en `.gitignore` y nunca debe subirse.

---

## 1. Qué es esto

**MontAI** es una agencia española de automatización con IA para pequeños negocios. Su producto es
un **agente de IA que atiende WhatsApp**: responde clientes, resuelve dudas y agenda citas solo.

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
privacidad.html     Política de privacidad (RGPD)
sectores/*.html     Páginas por sector. GENERADAS, no se editan a mano (ver §2.1)
css/montai.css      Estilos compartidos, usados por sectores/. La home los lleva
                    en línea a propósito: es la página de entrada.
_generar-sectores.py  Generador de sectores/. Los textos viven aquí.
blog/index.html     Índice del blog
blog/*.html         Artículos (misma plantilla, ver §5)
blog/style.css      Estilos compartidos del blog
sitemap.xml         Hay que añadir cada artículo nuevo a mano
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
script y luego **cuatro cosas más a mano**: la URL en `sitemap.xml`, la línea en `llms.txt`, una
tarjeta en la sección `#sectores` de `index.html`, y las comprobaciones de §8.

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
- Title de la home ≤ 60 caracteres y meta description ≤ 160.

### 2.3. Cabeceras de seguridad (`vercel.json`)

La CSP lista los únicos orígenes externos permitidos: Cloudinary y base44 (imágenes), Google Fonts
y `cdn.tailwindcss.com` (blog y privacidad). **Si una página nueva carga algo de otro dominio, hay
que añadirlo a la CSP o el navegador lo bloqueará en silencio.** Después de publicar, abre la página
y mira la consola: un error "Content Security Policy" significa que falta un origen.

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

Rediseño de diciembre de 2026: se dejó el cristal oscuro (glassmorphism) por una estética **clara y
editorial**, más cercana para el público real (dueños de clínicas, peluquerías, asesorías).

- **Papel cálido** `#F4EFE6` + **tinta** `#1A1915`. Una o dos **franjas de noche** `#13151B`
  (sección «Pruébalo» y cierre) que recuerdan que el producto trabaja de noche.
- Tipografía: **Fraunces** (titulares, cursiva para el acento) + **Onest** (texto). Google Fonts.
- Oro: `#8A6612` para **texto** sobre papel (4,6:1) y `#C9A84C` (oro de marca) **solo** como
  decoración o sobre fondo oscuro. El oro de marca sobre papel NO pasa contraste.
- Logo en texto («Mont*AI*»), sin imagen: pesa 0 KB y se lee nítido a cualquier tamaño.

Tres decisiones deliberadas. **No las "simplifiques":**

1. **El botón de WhatsApp es SÓLIDO y es el único verde de la página.** Es el que convierte.
2. **La demo del teléfono es una conversación de ejemplo con negocios ficticios**, y lo dice debajo.
   El agente real se prueba por WhatsApp. No la presentes como «el agente real»: no lo es.
3. **Las animaciones de aparición solo se activan si hay JS** (`html.js`, lo añade un script en el
   `<head>`). Sin JS todo el contenido es visible.

### Contraste

Objetivo ≥4,5 en texto normal, ≥3,0 en texto grande. Valores medidos: `--ink3 #5F5A50` sobre papel
5,98 · `--gold #8A6612` sobre papel 4,60 · gris de noche `#B9B4AA` sobre `#13151B` 8,84.
Si cambias colores, vuelve a medir antes de publicar.

### Rendimiento

La home pesa ~68 KB de HTML (gran parte es JSON-LD), sin imágenes. Antes llegó a pesar 2,3 MB
(imagen de héroe + Tailwind por CDN). **No vuelvas a meter Tailwind por CDN ni imágenes pesadas.**
El teléfono de la demo y el QR son HTML/SVG en línea, no imágenes.

### Piezas interactivas de la home

- **Reloj**: muestra la hora real de España (`Europe/Madrid`) y adapta el texto («mañana», «el lunes»…).
- **Demo por sector**: pestañas Clínica / Peluquería / Asesoría / Restaurante; guiones en el objeto
  `S` del script final. Las horas de los mensajes salen de la hora actual: nunca quedan desfasadas.
- **Calculadora** `#calculadora`: consultas/semana × 4,3 × proporción que se va × valor medio.
  El botón abre WhatsApp **con los números escritos**: llega un lead ya cualificado.
- **Preguntas de prueba**: cada tarjeta de `#probar` abre WhatsApp con su pregunta ya escrita.
- **QR** (solo escritorio) para escribir desde el móvil. Generado con `segno`; si cambia el número,
  regenéralo.

## 4. Reglas de contenido (no negociables)

**Canal de contacto: WhatsApp** (y el email como alternativa para quien no quiera escribir por
WhatsApp). Los CTA genéricos (menú, botón flotante, cierre) llevan este enlace:

```
https://wa.me/34676085750?text=Hola%20MontAI%2C%20vengo%20de%20la%20web%20y%20quiero%20automatizar%20mi%20negocio
```

- Los CTA específicos (pruebas de `#probar`, calculadora, diagnóstico, «mi sector no está») llevan
  **su propio texto precargado** a propósito: así se sabe desde dónde escribe cada persona, igual
  que en las páginas de sector. No los unifiques.
- El icono es el símbolo SVG `#wa-icon`; el botón flotante usa la clase `wa-float` (home) o `float` (sectores).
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
- **Plantilla:** copia `blog/seguimiento-leads-automatico-ia.html` y adapta solo meta, JSON-LD,
  breadcrumb, `<h1>` y el cuerpo de `<div class="prose">`.
- **Al publicar hay que tocar 4 ficheros:** el artículo nuevo, `blog/index.html` (añadir tarjeta al
  grid), `sitemap.xml` (añadir `<url>`) y `llms.txt` (añadir una línea en "Guías del blog").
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
