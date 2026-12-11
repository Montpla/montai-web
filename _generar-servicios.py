# -*- coding: utf-8 -*-
"""
Genera las páginas de servicio de montai.es (carpeta servicios/) y la página local
«Agencia de IA en Cáceres» (agencia-ia-caceres.html).

POR QUÉ EXISTEN
  La portada lo cuenta todo en una página larga con anclas. Google necesita una URL propia
  para posicionar cada búsqueda: «consultoría de IA para pymes», «formación en IA para
  equipos», «agencia de IA en Cáceres»… Cada página tiene su title, su H1 y sus datos
  estructurados (Service + BreadcrumbList + FAQPage).

REGLAS (ver AGENTS.md)
  · Solo WhatsApp: el agente no atiende web, teléfono, correo ni redes.
  · Sin precios, sin testimonios, sin estadísticas inventadas. Los plazos son los de la portada.
  · Si cambias un plazo aquí, cámbialo también en index.html, llms.txt y _generar-sectores.py.

USO
  python _generar-servicios.py
  python _generar-sitemap.py
"""
import io, os, sys, json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import (AQUI, WA, DOM, q, WA_ICON, SERVICIOS, SECTORES, TOPBAR, FOOTER,
                    HEAD_COMUN, REVEAL, titulo_blog, lista_enlaces)

try: sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception: pass

PASO_DIAG = ("Diagnóstico gratuito",
             "Treinta minutos para mirar cómo trabajáis hoy: dónde se va el tiempo y qué te compensa quitarte de encima. Si no creemos que te compense, te lo decimos.",
             "30 min · Sin compromiso")

PAGINAS = [
 {
  "ruta": "servicios/agentes-de-ia.html",
  "nombre": "Agentes de IA para WhatsApp",
  "servicio": "Agente de IA para WhatsApp",
  "title": "Agente de IA para WhatsApp para tu negocio | MontAI",
  "desc": "Un agente de IA atiende el WhatsApp de tu negocio a cualquier hora: resuelve dudas, da citas en tu Google Calendar y te pasa lo importante.",
  "badge": "Servicio 01 · WhatsApp",
  "h1a": "Agentes de IA que atienden a tus clientes",
  "h1b": "a cualquier hora",
  "sub": "Un agente que conoce tus servicios, tus precios y tu agenda atiende tu <strong>WhatsApp</strong>: resuelve dudas, da y cambia citas y hace seguimiento de cada cliente. Cuando hace falta una persona, te pasa la conversación ya resumida.",
  "wa": "Hola MontAI, me interesa un agente de IA para mi WhatsApp",
  "cta": "Quiero un agente para mi WhatsApp",
  "cta2": ("/#probar", "Prueba nuestro agente →"),
  "facts": [("Plazo típico", "7–14 días laborables"), ("Canal", "WhatsApp, el que ya usan tus clientes"),
            ("Se conecta con", "Google Calendar, tu CRM, hojas de cálculo y correo"),
            ("Antes de contratar", 'Escríbele a <a href="/#probar">nuestro propio agente</a>')],
  "incluye_h2": ("Lo que hace", "por ti, cada día"),
  "incluye": [
    ("Responde las dudas de siempre", "Horarios, servicios, precios que tú nos indiques, dónde estás y cómo llegar. Con tu información real y tu forma de hablar, no con respuestas genéricas."),
    ("Da, cambia y anula citas", "Consulta los huecos reales de tu Google Calendar, deja la reserva hecha y envía el recordatorio. Sin que nadie tenga que coger el teléfono."),
    ("Hace seguimiento", "Vuelve a escribir a quien preguntó y no reservó, o a quien tiene una revisión pendiente, cuando y como tú decidas."),
    ("Te pasa lo que necesita una persona", "Una queja, una urgencia o un caso fuera de lo habitual llegan a tu equipo con un resumen de la conversación. El agente no improvisa."),
  ],
  "ejemplo_h2": ("Un mensaje", "a las 23:47"),
  "ejemplo": [
    "Una clienta escribe a las 23:47 pidiendo cita. El agente le ofrece los huecos reales del jueves y el viernes, deja la reserva hecha en tu calendario y le envía el recordatorio el mismo día.",
    "Por la mañana no tienes un mensaje pendiente: tienes una cita. Si la clienta hubiera pedido algo fuera de lo habitual, te habría llegado la conversación con un resumen para que contestaras tú.",
  ],
  "pasos": [PASO_DIAG,
            ("Lo configuramos con tus datos", "Servicios, precios, horarios y tono. Lo conectamos a tu WhatsApp y a tu calendario, y lo pruebas tú antes que nadie.", "7–14 días laborables"),
            ("En marcha y afinado", "Empieza a atender de verdad. Revisamos conversaciones reales y lo ajustamos, con soporte y revisiones mensuales.", "Después del arranque")],
  "encaja": ["Te escriben mucho por WhatsApp y casi siempre preguntan lo mismo.",
             "Das citas y una parte se te escapa por no contestar a tiempo.",
             "Los mensajes de la noche y el fin de semana se quedan esperando.",
             "Sois pocos y nadie puede estar pendiente del móvil todo el día."],
  "no_encaja": ["Casi no recibes mensajes: no te compensa.",
                "Cada respuesta exige criterio profesional. Ahí el agente solo puede recoger los datos y pasártelos.",
                "Quieres atender por teléfono, web o redes: solo trabajamos con WhatsApp."],
  "faq": [
    ("¿Atiende también llamadas, la web o las redes sociales?", "No. Trabajamos solo con WhatsApp, que es el canal donde ya te escriben tus clientes. Preferimos hacer una cosa y hacerla bien."),
    ("¿El cliente sabrá que habla con una IA?", "No lo escondemos, pero tampoco lo disfrazamos de persona. El agente se presenta como asistente y resuelve en segundos. Cuando la conversación necesita a alguien de tu equipo, te la pasa con el contexto ya resumido."),
    ("¿Qué pasa si no sabe responder algo?", "No se lo inventa. Le dice al cliente que lo consulta con el equipo y te pasa la conversación con un resumen, para que contestes tú."),
    ("¿Puedo usar mi número de WhatsApp actual?", "Lo vemos en el diagnóstico: depende de cómo uses hoy WhatsApp en tu negocio. Te explicamos las opciones antes de empezar, sin sorpresas."),
    ("¿Cuánto tarda en estar funcionando?", "Un agente de WhatsApp suele estar en marcha en 7–14 días laborables, con pruebas contigo antes de que hable con ningún cliente."),
  ],
  "blog": ["que-es-un-agente-de-ia", "automatizar-atencion-cliente-ia", "chatbot-agendar-citas-automatico",
           "reducir-tiempo-respuesta-clientes-ia", "mantener-tono-humano-con-ia"],
  "cierre": "Deja de contestar lo mismo cada día",
  "cierresub": "Cuéntanos cómo te escriben hoy tus clientes y te decimos qué podría resolver un agente. El diagnóstico es gratis.",
 },
 {
  "ruta": "servicios/desarrollo-a-medida.html",
  "nombre": "Automatización y desarrollo a medida con IA",
  "servicio": "Desarrollo a medida y automatización con IA",
  "title": "Automatización a medida con IA para pymes | MontAI",
  "desc": "Automatizaciones, apps y herramientas internas con IA, conectadas a tu CRM, agenda y hojas de cálculo. Lo repetitivo, hecho solo, en 2–4 semanas.",
  "badge": "Servicio 02 · A medida",
  "h1a": "Desarrollo a medida:",
  "h1b": "lo repetitivo, hecho solo",
  "sub": "Si lo que necesitas no existe, lo construimos: <strong>automatizaciones, aplicaciones, webs y herramientas internas con IA</strong>, conectadas a lo que ya usas. Las tareas que hoy alguien hace a mano pasan a hacerse solas.",
  "wa": "Hola MontAI, me interesa un desarrollo a medida con IA",
  "cta": "Cuéntanos tu proyecto",
  "cta2": ("#ejemplo", "Ver un ejemplo ↓"),
  "facts": [("Plazo típico", "2–4 semanas, según integraciones"), ("Herramientas", "n8n, Make y desarrollo propio"),
            ("Se conecta con", "CRM, agenda, correo, hojas de cálculo y programas con API"),
            ("Primer paso", "Diagnóstico gratuito de 30 minutos")],
  "incluye_h2": ("Lo que", "construimos"),
  "incluye": [
    ("Automatización de procesos", "Los datos pasan solos de un programa a otro: del formulario al CRM, del correo a la hoja de cálculo, de la reserva a la factura. Con n8n, Make o código propio, según convenga."),
    ("Documentos que se leen solos", "La IA lee facturas, albaranes, formularios o correos, extrae lo importante y lo registra donde toca. Si falta algo, lo reclama."),
    ("Herramientas internas y paneles", "Aplicaciones pequeñas hechas para tu equipo: un panel con lo pendiente, un buscador sobre tu documentación, un asistente para preparar presupuestos."),
    ("Webs y aplicaciones con IA", "Cuando hace falta algo de cara al cliente, lo diseñamos y lo construimos, conectado al resto de tus herramientas."),
  ],
  "ejemplo_h2": ("Las facturas", "que se registran solas"),
  "ejemplo": [
    "En una asesoría, las facturas que llegan por correo se leen, se registran en el programa de gestión y quedan archivadas por cliente. Si falta un documento, el sistema lo reclama solo.",
    "El lunes, el equipo tiene un panel con lo pendiente. Nadie copia datos a mano, y el tiempo que se iba en eso vuelve al trabajo que sí necesita a una persona.",
  ],
  "pasos": [PASO_DIAG,
            ("Lo diseñamos, construimos y probamos", "Con tus datos y tus procesos reales. Lo conectamos a lo que ya usas y lo pruebas tú antes de ponerlo a trabajar.", "2–4 semanas"),
            ("Lo entregamos y lo seguimos", "Queda funcionando y explicado a quien lo va a usar. Lo revisamos con casos reales y lo ajustamos cuando cambie algo.", "Soporte · Revisiones")],
  "encaja": ["Alguien de tu equipo copia datos de un programa a otro cada semana.",
             "Tus herramientas no hablan entre sí y todo se cruza a mano.",
             "Hay un proceso que siempre se hace igual y siempre lleva demasiado.",
             "Necesitas una herramienta concreta que no encuentras hecha."],
  "no_encaja": ["El proceso cambia cada semana o aún no está definido: primero conviene ordenarlo (eso es la consultoría).",
                "Basta con una herramienta que ya existe: te la recomendamos y no construimos nada."],
  "faq": [
    ("¿Qué son n8n y Make?", "Plataformas para conectar aplicaciones y automatizar procesos sin reinventar la rueda. Las usamos cuando encajan, y programamos a medida cuando no."),
    ("¿Funciona con el programa que ya uso?", "Si tiene API o permite exportar e importar datos, normalmente sí. Lo comprobamos en el diagnóstico antes de comprometer nada."),
    ("¿Cuánto tarda?", "Un desarrollo a medida suele llevar 2–4 semanas, según las integraciones. Te damos el plazo antes de empezar."),
    ("¿Cuánto cuesta?", "Depende de lo que haya que construir. Te damos un presupuesto cerrado antes de empezar: sabes lo que pagas y lo que recibes, sin cuotas sorpresa."),
  ],
  "blog": ["integrar-ia-con-tu-crm", "seguimiento-leads-automatico-ia", "cualificar-leads-automaticamente-ia",
           "captar-leads-redes-sociales-automatico", "recuperar-clientes-perdidos-ia"],
  "cierre": "¿Qué tarea te gustaría no volver a hacer?",
  "cierresub": "Cuéntanosla. En el diagnóstico gratuito vemos si se puede automatizar, con qué y en cuánto tiempo.",
 },
 {
  "ruta": "servicios/consultoria-ia.html",
  "nombre": "Consultoría y estrategia de IA",
  "servicio": "Consultoría de IA para pymes",
  "title": "Consultoría de IA para pymes en España | MontAI",
  "desc": "Diagnóstico gratuito de 30 minutos y un plan de IA por prioridades en 5 días laborables: qué automatizar primero, con qué herramientas y qué no.",
  "badge": "Servicio 03 · Estrategia",
  "h1a": "Consultoría de IA:",
  "h1b": "qué automatizar primero, y qué no",
  "sub": "Antes de construir nada, miramos <strong>qué tareas te roban más tiempo</strong> y te damos un plan claro: qué hacer con IA, con qué herramientas y en qué orden. Si no te compensa, te lo decimos.",
  "wa": "Hola, quiero mi diagnóstico gratuito",
  "cta": "Pide tu diagnóstico gratuito",
  "cta2": ("#ejemplo", "Ver un ejemplo ↓"),
  "facts": [("Primer paso", "Diagnóstico gratuito de 30 minutos"), ("El plan", "En 5 días laborables tras el diagnóstico"),
            ("Qué recibes", "Prioridades, herramientas y orden de trabajo"),
            ("Compromiso", "Si no te compensa, te lo decimos")],
  "incluye_h2": ("Lo que", "te llevas"),
  "incluye": [
    ("Diagnóstico gratuito", "Treinta minutos para entender cómo trabajáis hoy, qué se repite y dónde se pierde el tiempo. Sin compromiso."),
    ("Mapa de tareas", "Qué tareas te quitan más horas, cuáles se pueden automatizar y cuáles necesitan a una persona sí o sí."),
    ("Plan ordenado por prioridades", "Qué hacer primero, qué después y qué no merece la pena. Pensado para tu tamaño y tu presupuesto, no para una gran empresa."),
    ("Qué herramientas usar, y cuáles no", "Una recomendación concreta. Si con algo que ya pagas es suficiente, te lo decimos antes de que compres nada nuevo."),
  ],
  "ejemplo_h2": ("El problema", "no era el que parecía"),
  "ejemplo": [
    "En una clínica, la auditoría muestra que el problema no es captar pacientes, sino las ausencias y las revisiones olvidadas.",
    "El plan lo ordena así: primero recordatorios automáticos, después seguimiento de revisiones y, solo si hace falta, un agente. Sin comprar tecnología por moda.",
  ],
  "pasos": [PASO_DIAG,
            ("Análisis y plan", "Ordenamos lo que vimos en un plan por prioridades: qué hacer, con qué herramientas, en qué orden y qué dejar fuera.", "5 días laborables"),
            ("Lo pones en marcha", "Con tu equipo, con quien quieras o con nosotros: el plan es tuyo y no te obliga a contratar nada más.", "Tú decides")],
  "encaja": ["Sabes que la IA te puede ayudar, pero no por dónde empezar.",
             "Te han ofrecido herramientas y no sabes si compensan.",
             "Quieres un orden antes de gastar en tecnología.",
             "Ya probasteis algo con IA y no salió como esperabais."],
  "no_encaja": ["Ya sabes exactamente qué quieres construir: ve directo a un agente o a un desarrollo a medida.",
                "Buscas un informe largo para un cajón: el plan es corto y accionable."],
  "faq": [
    ("¿El diagnóstico es gratis de verdad?", "Sí. Son 30 minutos, sin compromiso. Si no vemos que la IA te compense, te lo decimos ahí mismo."),
    ("¿Tengo que contrataros después?", "No. El plan es tuyo y puedes llevarlo a cabo con quien quieras. Si te encaja que lo hagamos nosotros, lo hablamos."),
    ("¿Tengo que preparar algo?", "No hace falta. Basta con que nos cuentes cómo trabajáis hoy: qué se repite, qué se olvida y qué os quita más tiempo."),
    ("¿Cuándo tengo el plan?", "En 5 días laborables después del diagnóstico."),
  ],
  "blog": ["ia-para-pequenos-negocios-empezar", "errores-al-automatizar-negocio", "calcular-roi-automatizacion-ia",
           "chatbot-vs-persona-cuando-usar"],
  "cierre": "Primero el plan, después la tecnología",
  "cierresub": "En 30 minutos vemos dónde se te va el tiempo y si la IA te compensa. Si no, te lo decimos.",
 },
 {
  "ruta": "servicios/formacion-ia.html",
  "nombre": "Formación y mentoría en IA",
  "servicio": "Formación en IA para equipos",
  "title": "Formación en IA para equipos de pequeñas empresas | MontAI",
  "desc": "Talleres y mentoría en IA para equipos, directivos y profesionales, con vuestros casos reales. Taller en una semana; programa en 4 sesiones.",
  "badge": "Servicio 04 · Formación",
  "h1a": "Formación en IA",
  "h1b": "para que tu equipo la use cada día",
  "sub": "Enseñamos a tu equipo a usar la IA en su día a día, <strong>con vuestros casos reales</strong> y con las herramientas que usáis de verdad, no con diapositivas genéricas.",
  "wa": "Hola MontAI, me interesa la formación en IA para mi equipo",
  "cta": "Hablemos de tu equipo",
  "cta2": ("#ejemplo", "Ver un ejemplo ↓"),
  "facts": [("Formatos", "Taller, programa de 4 sesiones y mentoría"), ("Plazo típico", "Taller en 1 semana"),
            ("Para quién", "Equipos, directivos y profesionales"),
            ("Tamaño", "Sesiones individuales o en grupos pequeños")],
  "incluye_h2": ("Cómo", "formamos"),
  "incluye": [
    ("A la medida de cada persona", "Sesiones individuales o en grupos pequeños, según el nivel de cada uno. Nadie se aburre y nadie se queda atrás."),
    ("Con vuestras herramientas", "Sobre el CRM, las automatizaciones (n8n, Make) y los asistentes de IA que usáis de verdad, con vuestros casos reales."),
    ("Seguimiento tras el arranque", "Mentoría para resolver dudas y ajustar procesos cuando ya lo usáis en el día a día."),
    ("Para directivos y profesionales", "Para quien quiere meter la IA en su propia forma de trabajar: preparar, resumir, decidir y delegar mejor."),
  ],
  "ejemplo_h2": ("Tres usos concretos", "para el día siguiente"),
  "ejemplo": [
    "El equipo de una peluquería aprende, con sus mensajes reales, a preparar respuestas, campañas para los huecos flojos y resúmenes de la semana.",
    "Al salir del taller, cada persona tiene tres usos concretos para el día siguiente. No una lista de herramientas: tareas suyas, hechas en menos tiempo.",
  ],
  "pasos": [("Hablamos 30 minutos", "Qué hace cada persona, qué herramientas usáis y qué nivel tenéis. Sin compromiso.", "30 min · Gratis"),
            ("Preparamos el taller", "Con vuestros casos y vuestras herramientas, no con ejemplos genéricos.", "Taller en 1 semana"),
            ("Sesiones y seguimiento", "El taller, o el programa completo, y mentoría para cuando ya lo usáis a diario.", "Programa en 4 sesiones")],
  "encaja": ["Tu equipo ya usa la IA a ratos, pero sin método.",
             "Vais a poner en marcha un agente o una automatización y queréis entenderla.",
             "Como directivo o profesional, quieres usarla en tu propio trabajo.",
             "Queréis aprender con vuestros casos, no con teoría."],
  "no_encaja": ["Buscas un curso teórico genérico: lo nuestro es práctico y sobre vuestro trabajo.",
                "Nadie del equipo tendrá tiempo de practicar después: la formación sola no cambia nada."],
  "faq": [
    ("¿Hace falta saber de tecnología?", "No. Empezamos desde donde esté cada persona y trabajamos con tareas que ya hacéis."),
    ("¿Qué herramientas veis?", "Las que uséis o vayáis a usar: asistentes de IA, vuestro CRM, automatizaciones con n8n o Make y, si lo tenéis, vuestro agente de WhatsApp."),
    ("¿Cuánto dura?", "Un taller se puede preparar y hacer en una semana. El programa completo son 4 sesiones, y la mentoría continúa después si la necesitáis."),
    ("¿Hay seguimiento?", "Sí. La mentoría sirve para resolver dudas y ajustar procesos cuando ya usáis la IA en el día a día."),
  ],
  "blog": ["ia-para-pequenos-negocios-empezar", "que-es-un-agente-de-ia", "mantener-tono-humano-con-ia",
           "errores-al-automatizar-negocio"],
  "cierre": "Que la IA sea una herramienta más del equipo",
  "cierresub": "Cuéntanos quiénes sois y a qué dedicáis el día. Te proponemos un taller con vuestros casos.",
 },
]

CACERES = {
  "ruta": "agencia-ia-caceres.html",
  "title": "Agencia de inteligencia artificial en Cáceres | MontAI",
  "desc": "Agencia de inteligencia artificial con base en Cáceres: agentes de IA para WhatsApp, automatización, consultoría y formación para negocios pequeños.",
  "h1a": "Agencia de IA en Cáceres",
  "h1b": "para negocios pequeños",
  "sub": "Somos una agencia de inteligencia artificial <strong>con base en Cáceres</strong>. Trabajamos con negocios de la ciudad y, en remoto, con negocios de toda España: agentes de IA para WhatsApp, automatización y desarrollo a medida, consultoría y formación.",
  "wa": "Hola MontAI, tengo un negocio y quiero ver qué puede hacer la IA por mí",
  "facts": [("Dónde", "Calle Marqués de Oquendo, Cáceres (España)"), ("Con quién", "Negocios de Cáceres y, en remoto, de toda España"),
            ("Contacto", '<a href="https://wa.me/34676085750" target="_blank" rel="noopener">WhatsApp +34 676 08 57 50</a> · <a href="mailto:montai@montai.es">montai@montai.es</a>'),
            ("Primer paso", "Diagnóstico gratuito de 30 minutos")],
  "faq": [
    ("¿Dónde estáis?", "En Cáceres, en la calle Marqués de Oquendo. Puedes escribirnos por WhatsApp al +34 676 08 57 50 o por correo a montai@montai.es."),
    ("¿Trabajáis solo con negocios de Cáceres?", "No. Somos de Cáceres y trabajamos con negocios de la ciudad, pero la mayor parte del trabajo se hace en remoto, así que atendemos a negocios de toda España."),
    ("¿Con qué tipo de negocios trabajáis?", "Sobre todo con negocios de una a diez personas: clínicas, peluquerías y centros de estética, asesorías y despachos, y cualquier negocio que atienda a sus clientes por WhatsApp o pierda horas en tareas repetitivas."),
    ("¿Solo hacéis agentes de WhatsApp?", "No. El agente de WhatsApp es lo más conocido porque se puede probar al momento, pero también hacemos desarrollo a medida, consultoría y formación."),
    ("¿Cómo empezamos?", "Con un diagnóstico gratuito de 30 minutos: nos cuentas cómo trabajáis y te decimos qué te compensa hacer con IA y qué no."),
  ],
  "blog": ["ia-para-pequenos-negocios-empezar", "que-es-un-agente-de-ia", "calcular-roi-automatizacion-ia", "errores-al-automatizar-negocio"],
}

ORG_ID = DOM + "/#organization"


def jsonld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False, indent=1)


def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in faq]}


def breadcrumb_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        dict({"@type": "ListItem", "position": i + 1, "name": n}, **({"item": DOM + u} if u else {}))
        for i, (n, u) in enumerate(items)]}


def head(p, ldjson):
    url = DOM + "/" + p["ruta"]
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}" />
<meta name="author" content="MontAI" />
<meta name="robots" content="index, follow" />
<meta name="theme-color" content="#0b0a09" />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="website" />
<meta property="og:url" content="{url}" />
<meta property="og:title" content="{p['title']}" />
<meta property="og:description" content="{p['desc']}" />
<meta property="og:image" content="{DOM}/og-image.png" />
<meta property="og:locale" content="es_ES" />
<meta property="og:site_name" content="MontAI" />
<meta name="twitter:card" content="summary_large_image" />
{ldjson}
{HEAD_COMUN}
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>

{WA_ICON}

{TOPBAR()}
"""


def facts_html(facts):
    return "\n".join('        <div><dt>%s</dt><dd>%s</dd></div>' % f for f in facts)


def faq_html(faq):
    return "\n".join('<details><summary>%s</summary><div class="body">%s</div></details>' % f for f in faq)


def pasos_html(pasos):
    return "\n".join('      <div class="step rv"><h3>%s</h3>\n        <p>%s</p>\n        <span class="when">%s</span></div>' % x
                     for x in pasos)


def explorar(actual_url, blog):
    otros = [(u, n, "") for u, n, _ in SERVICIOS if u != actual_url]
    secs = [(u, n, "") for u, n in SECTORES]
    guias = [("/blog/%s.html" % b, titulo_blog(b), "") for b in blog]
    col = lambda t, items: ('    <div class="explore-col"><p class="eyebrow">%s</p>\n    <ul class="links">\n%s\n    </ul></div>'
                            % (t, lista_enlaces(items)))
    return "\n".join([col("Otros servicios", otros + [("/agencia-ia-caceres.html", "Agencia de IA en Cáceres", "")]),
                      col("Por sector", secs), col("Guías del blog", guias + [("/blog/", "Todas las guías →", "")])])


def final_html(cierre, sub, wa):
    return f"""<section class="final">
  <div class="wrap">
    <p class="badge"><span class="dot"></span> Sin formularios · sin compromiso</p>
    <h2>{cierre}</h2>
    <p class="lead">{sub}</p>
    <a class="btn btn-wa btn-full" href="{wa}" target="_blank" rel="noopener">
      <svg aria-hidden="true"><use href="#wa-icon"/></svg> Escríbenos por WhatsApp</a>
    <p class="micro" style="margin-top:14px">O por correo: <a href="mailto:montai@montai.es" style="color:var(--amber)">montai@montai.es</a></p>
  </div>
</section>"""


def pagina_servicio(p):
    url = "/" + p["ruta"]
    wa = WA + q(p["wa"])
    ld = "\n".join(jsonld(x) for x in [
        {"@context": "https://schema.org", "@type": "Service", "@id": DOM + url + "#servicio",
         "name": p["nombre"], "serviceType": p["servicio"], "description": p["desc"], "url": DOM + url,
         "provider": {"@type": "ProfessionalService", "@id": ORG_ID, "name": "MontAI", "url": DOM + "/",
                      "address": {"@type": "PostalAddress", "addressLocality": "Cáceres", "addressRegion": "Extremadura", "addressCountry": "ES"}},
         "areaServed": {"@type": "Country", "name": "España"}, "inLanguage": "es-ES"},
        breadcrumb_ld([("Inicio", "/"), ("Servicios", "/#servicios"), (p["nombre"], None)]),
        faq_ld(p["faq"])])
    cards = "\n".join('      <div class="card rv"><span class="n">0%d</span><h3>%s</h3><p>%s</p></div>' % (i + 1, a, b)
                      for i, (a, b) in enumerate(p["incluye"]))
    ej = "\n".join('      <p>%s</p>' % x for x in p["ejemplo"])
    si = "\n".join('          <li>%s</li>' % x for x in p["encaja"])
    no = "\n".join('          <li>%s</li>' % x for x in p["no_encaja"])
    return head(p, ld) + f"""
<main id="contenido" tabindex="-1">
<header class="hero">
  <div class="wrap hero-grid">
    <div>
      <nav class="crumb" aria-label="Ruta"><a href="/">Inicio</a> / <a href="/#servicios">Servicios</a> / <span>{p['nombre']}</span></nav>
      <p class="badge"><span class="dot"></span> {p['badge']}</p>
      <h1>{p['h1a']} <span class="grad">{p['h1b']}</span></h1>
      <p class="sub">{p['sub']}</p>
      <div class="cta-row">
        <a class="btn btn-wa btn-full" href="{wa}" target="_blank" rel="noopener">
          <svg aria-hidden="true"><use href="#wa-icon"/></svg> {p['cta']}</a>
        <a class="btn btn-gh btn-full" href="{p['cta2'][0]}">{p['cta2'][1]}</a>
      </div>
      <p class="micro">Diagnóstico gratuito de 30 minutos · <b>sin compromiso</b></p>
    </div>
    <aside class="facts" aria-label="En resumen">
      <p class="eyebrow">En resumen</p>
      <dl>
{facts_html(p['facts'])}
      </dl>
    </aside>
  </div>
</header>

<section class="alt">
  <div class="wrap">
    <p class="eyebrow">Qué incluye</p>
    <h2>{p['incluye_h2'][0]} <span class="grad">{p['incluye_h2'][1]}</span></h2>
    <div class="g2">
{cards}
    </div>
  </div>
</section>

<section class="cream" id="ejemplo">
  <div class="wrap narrow">
    <p class="eyebrow">Un caso concreto</p>
    <h2>{p['ejemplo_h2'][0]} <span class="grad">{p['ejemplo_h2'][1]}</span></h2>
    <div class="story-text">
{ej}
    </div>
  </div>
</section>

<section id="como">
  <div class="wrap">
    <p class="eyebrow">Cómo trabajamos</p>
    <h2>Sin sorpresas, <span class="grad">de principio a fin</span></h2>
    <div class="steps">
{pasos_html(p['pasos'])}
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="eyebrow">¿Es para ti?</p>
    <h2>Te encaja si… <span class="grad">y si no, te lo decimos</span></h2>
    <div class="g2">
      <div class="card fit yes rv"><h3>Encaja si</h3>
        <ul>
{si}
        </ul></div>
      <div class="card fit no rv"><h3>No encaja si</h3>
        <ul>
{no}
        </ul></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap narrow">
    <p class="eyebrow">Preguntas frecuentes</p>
    <h2>Lo que nos <span class="grad">preguntáis</span></h2>
    <div class="faq-list">
{faq_html(p['faq'])}
    </div>
  </div>
</section>

<section class="alt explore">
  <div class="wrap explore-grid">
{explorar(url, p['blog'])}
  </div>
</section>

{final_html(p['cierre'], p['cierresub'], wa)}
</main>

{FOOTER()}

{REVEAL}
</body>
</html>
"""


def pagina_caceres(p):
    url = "/" + p["ruta"]
    wa = WA + q(p["wa"])
    org = {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": ORG_ID, "name": "MontAI",
           "url": DOM + "/", "image": DOM + "/og-image.png", "logo": DOM + "/favicon-512.png",
           "description": p["desc"], "telephone": "+34676085750", "email": "montai@montai.es",
           "address": {"@type": "PostalAddress", "streetAddress": "Calle Marqués de Oquendo", "addressLocality": "Cáceres",
                       "addressRegion": "Extremadura", "addressCountry": "ES"},
           "areaServed": [{"@type": "City", "name": "Cáceres"}, {"@type": "Country", "name": "España"}],
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Servicios de inteligencia artificial", "itemListElement": [
               {"@type": "Offer", "itemOffered": {"@type": "Service", "name": l, "url": DOM + u}} for u, _, l in SERVICIOS]}}
    ld = "\n".join(jsonld(x) for x in [org, breadcrumb_ld([("Inicio", "/"), ("Agencia de IA en Cáceres", None)]), faq_ld(p["faq"])])
    plazos = {"Agentes de IA": "Plazo típico: 7–14 días laborables", "Desarrollo a medida": "Plazo típico: 2–4 semanas",
              "Consultoría": "Plan en 5 días laborables", "Formación": "Taller en 1 semana"}
    serv = "\n".join('      <a class="card rv" href="%s"><span class="n">0%d</span><h3>%s</h3><p>%s</p><span class="more">Ver el servicio →</span></a>'
                     % (u, i + 1, l, plazos[n]) for i, (u, n, l) in enumerate(SERVICIOS))
    lema = {"Clínicas dentales": "Citas, confirmaciones y recordatorios para que no se quede un sillón vacío.",
            "Peluquerías y estética": "Reservas por WhatsApp sin soltar las tijeras.",
            "Asesorías y despachos": "Las consultas repetidas y la documentación pendiente, resueltas sin perder horas facturables."}
    secs = "\n".join('      <a class="card rv" href="%s"><h3>%s</h3><p>%s</p><span class="more">Ver la página →</span></a>'
                     % (u, n, lema[n]) for u, n in SECTORES)
    guias = lista_enlaces([("/blog/%s.html" % b, titulo_blog(b), "") for b in p["blog"]] + [("/blog/", "Todas las guías →", "")])
    pasos = pasos_html([PASO_DIAG,
                        ("Lo construimos y lo probamos", "Configuramos el agente o desarrollamos la herramienta con tus datos, tus procesos y tu forma de hablar. Lo pruebas tú antes que nadie.", "Agente de WhatsApp: 7–14 días laborables"),
                        ("Funciona y lo seguimos afinando", "Revisamos cómo va con casos reales y lo ajustamos, con soporte y revisiones mensuales.", "Soporte · Revisiones mensuales")])
    return head(p, ld) + f"""
<main id="contenido" tabindex="-1">
<header class="hero">
  <div class="wrap hero-grid">
    <div>
      <nav class="crumb" aria-label="Ruta"><a href="/">Inicio</a> / <span>Agencia de IA en Cáceres</span></nav>
      <p class="badge"><span class="dot"></span> Cáceres · España</p>
      <h1>{p['h1a']} <span class="grad">{p['h1b']}</span></h1>
      <p class="sub">{p['sub']}</p>
      <div class="cta-row">
        <a class="btn btn-wa btn-full" href="{wa}" target="_blank" rel="noopener">
          <svg aria-hidden="true"><use href="#wa-icon"/></svg> Cuéntanos qué necesitas</a>
        <a class="btn btn-gh btn-full" href="#servicios">Ver los servicios ↓</a>
      </div>
      <p class="micro">Diagnóstico gratuito de 30 minutos · <b>sin compromiso</b></p>
    </div>
    <aside class="facts" aria-label="Datos de contacto">
      <p class="eyebrow">MontAI en Cáceres</p>
      <dl>
{facts_html(p['facts'])}
      </dl>
    </aside>
  </div>
</header>

<section class="alt" id="servicios">
  <div class="wrap">
    <p class="eyebrow">Qué hacemos</p>
    <h2>Cuatro servicios, <span class="grad">una sola agencia</span></h2>
    <p class="lead">Puedes empezar por uno solo —un agente, un diagnóstico, una automatización— y crecer desde ahí.</p>
    <div class="g2">
{serv}
    </div>
  </div>
</section>

<section class="cream">
  <div class="wrap">
    <p class="eyebrow">Por sector</p>
    <h2>Negocios pequeños, <span class="grad">problemas concretos</span></h2>
    <p class="lead">Trabajamos sobre todo con negocios de una a diez personas. Estos son los sectores con página propia; si el tuyo no está, cuéntanoslo igualmente.</p>
    <div class="g3">
{secs}
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <p class="eyebrow">Cómo trabajamos</p>
    <h2>Sin sorpresas, <span class="grad">de principio a fin</span></h2>
    <div class="steps">
{pasos}
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap narrow">
    <p class="eyebrow">Preguntas frecuentes</p>
    <h2>Lo que nos <span class="grad">preguntáis</span></h2>
    <div class="faq-list">
{faq_html(p['faq'])}
    </div>
  </div>
</section>

<section class="explore">
  <div class="wrap narrow">
    <p class="eyebrow">Guías del blog</p>
    <ul class="links">
{guias}
    </ul>
  </div>
</section>

{final_html("Hablemos de tu negocio", "Escríbenos por WhatsApp y cuéntanos a qué te dedicas. El diagnóstico es gratis y sin compromiso.", wa)}
</main>

{FOOTER()}

{REVEAL}
</body>
</html>
"""


def escribir(ruta, html):
    p = os.path.join(AQUI, ruta)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    io.open(p, "w", encoding="utf-8").write(html)
    print("  OK  %-40s %6.1f KB" % (ruta, os.path.getsize(p) / 1024))


def main():
    for p in PAGINAS:
        escribir(p["ruta"], pagina_servicio(p))
    escribir(CACERES["ruta"], pagina_caceres(CACERES))
    print("\nRecuerda: python _generar-sitemap.py")


if __name__ == "__main__":
    main()
