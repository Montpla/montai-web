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

S_AGENTES = "/servicios/agentes-de-ia.html"
S_DESARROLLO = "/servicios/desarrollo-a-medida.html"
S_CONSULTORIA = "/servicios/consultoria-ia.html"
S_FORMACION = "/servicios/formacion-ia.html"
CACERES_URL = "/agencia-ia-caceres.html"
a = lambda url, txt: '<a href="%s">%s</a>' % (url, txt)

# Los textos siguen el documento «Textos SEO para MontAI» (diciembre de 2026), adaptados a la
# regla de AGENTS.md: el agente atiende SOLO WhatsApp (el documento decía «WhatsApp, web y correo»).
#
# Campos de cada página
#   problema      (h2a, h2b, [párrafos])            sección de texto tras la cabecera
#   incluye_h2 / incluye_lead / incluye             tarjetas «Qué incluye» (4 o 6)
#   ejemplo_h2 / ejemplo                            el caso concreto (fondo crema)
#   extra         [(eyebrow, h2a, h2b, [párrafos])] secciones de texto tras el ejemplo
#   como_h2 / como_lead / pasos                     «Cómo trabajamos»
#   precio        (h2a, h2b, [párrafos])            sin cifras: AGENTS.md §4
#   encaja_h2 / encaja_lead / encaja / no_encaja
#   faq           [(pregunta, respuesta)]           TEXTO PLANO: va también al JSON-LD
# Los párrafos pueden llevar enlaces internos (helper a()).

PAGINAS = [
 {
  "ruta": "servicios/agentes-de-ia.html",
  "nombre": "Agentes de IA para WhatsApp",
  "servicio": "Agente de IA para WhatsApp",
  "title": "Agente de IA para WhatsApp para tu negocio | MontAI",
  "desc": "Un agente de IA atiende el WhatsApp de tu negocio, da citas y hace seguimiento con tu información real. Diagnóstico gratuito de 30 minutos.",
  "badge": "Servicio 01 · WhatsApp",
  "h1a": "Agentes de IA que atienden a tus clientes",
  "h1b": "a cualquier hora",
  "sub": "En MontAI instalamos agentes de IA para negocios pequeños que atienden tu <strong>WhatsApp</strong> con la información real de tu negocio: tus servicios, tus horarios, tu agenda y tu forma de hablar. Resuelven lo repetitivo en segundos, dan citas y hacen seguimiento. Y cuando la conversación necesita a una persona, te la pasan ya resumida, con todo el contexto.",
  "wa": "Hola MontAI, quiero mi diagnóstico gratuito para un agente de IA en WhatsApp",
  "cta": "Pide tu diagnóstico gratuito",
  "cta2": ("/#probar", "Prueba nuestro agente →"),
  "facts": [("Plazo típico", "7–14 días laborables"), ("Canal", "WhatsApp, el que ya usan tus clientes"),
            ("Se conecta con", "Google Calendar, tu CRM, hojas de cálculo y correo"),
            ("Antes de contratar", 'Escríbele a <a href="/#probar">nuestro propio agente</a>')],
  "problema": ("El problema:", "mensajes que llegan cuando no puedes contestar", [
    "Tu cliente no escribe solo en horario de oficina. Escribe a las 23:47 para pedir cita, el domingo para preguntar un precio o justo cuando estás con otro cliente y no puedes coger el móvil. Si nadie contesta, muchas veces no espera: busca a otro.",
    "En un negocio pequeño, atender mensajes compite con atender clientes. Cada interrupción te saca de lo que estás haciendo, y cada mensaje sin responder es una cita, un presupuesto o una venta que puede irse a la competencia.",
    "El problema no es falta de ganas: es que el día no da para todo. Un agente de IA se queda con esa primera capa de atención —las preguntas de siempre, las citas, los recordatorios— para que tú y tu equipo os dediquéis a lo que de verdad necesita criterio.",
  ]),
  "incluye_h2": ("Qué hace un agente de IA", "de MontAI"),
  "incluye_lead": "No es un robot de respuestas enlatadas ni un menú de «pulsa 1, pulsa 2». Es un asistente entrenado con tu negocio, que conversa en lenguaje natural y actúa: consulta tu agenda, reserva, confirma y registra.",
  "incluye": [
    ("Atiende tu WhatsApp a cualquier hora", "También de noche, en festivos y mientras estás con otro cliente, en el canal donde ya te escriben tus clientes."),
    ("Responde con tu información real", "Servicios, los precios que tú decidas mostrar, horarios, ubicación y normas de tu negocio. Con tu forma de hablar, no con respuestas genéricas."),
    ("Da, cambia y cancela citas", "Sobre tu agenda real: Google Calendar u otra herramienta que ya uses. La reserva queda hecha sin que nadie coja el teléfono."),
    ("Confirma y recuerda", "Envía confirmaciones y recordatorios para reducir ausencias y huecos vacíos en la agenda."),
    ("Hace seguimiento", "De presupuestos y de clientes que quedaron a medias, cuando y como tú decidas, sin que tengas que acordarte tú."),
    ("Te pasa lo que necesita una persona", "Una queja, una urgencia o un caso fuera de lo habitual llegan a tu equipo con un resumen de qué pide el cliente y qué se ha hablado."),
  ],
  "ejemplo_h2": ("Un ejemplo,", "tal y como pasa"),
  "ejemplo": [
    "Una clienta escribe a las 23:47 pidiendo cita para esta semana. El agente le ofrece los huecos reales del jueves y el viernes, deja la reserva hecha en tu agenda y le envía el recordatorio el mismo día. Tú te enteras por la mañana, con la cita ya en el calendario.",
    "Si esa misma clienta pide algo fuera de lo habitual —un caso delicado, una queja, algo que no está en tu información—, el agente no se lo inventa: te pasa la conversación resumida para que respondas tú. Esa es la diferencia entre automatizar y perder el control.",
  ],
  "extra": [
    ("Integraciones", "Conectado", "a lo que ya usas", [
      "El agente no vive aislado. Se conecta con tu WhatsApp, tu Google Calendar, tu CRM, tus hojas de cálculo y tu correo, para que los datos no haya que copiarlos a mano entre pantallas. Si un cliente reserva, la cita aparece donde ya miras tu agenda; si deja sus datos, quedan registrados donde ya guardas tus clientes.",
      "Trabajamos con las herramientas que ya tienes, y si usas algo poco común, lo miramos en el diagnóstico antes de prometerte nada. Si además quieres que otros procesos se hagan solos, eso es " + a(S_DESARROLLO, "desarrollo a medida y automatización") + ".",
    ]),
    ("Confianza", "Transparente", "con tus clientes", [
      "El agente se presenta como asistente, no se disfraza de persona. Resuelve en segundos lo que puede resolver y deriva lo demás. Un cliente que descubre un engaño pierde la confianza; uno al que le resuelven en diez segundos, la gana.",
      "Los datos de tus clientes se tratan conforme al RGPD, con finalidad clara y borrado a petición. No compartimos ni vendemos datos a terceros.",
    ]),
  ],
  "como_h2": ("Cómo lo ponemos", "en marcha"),
  "como_lead": "Si todavía no sabes si lo que necesitas es un agente, empieza por la " + a(S_CONSULTORIA, "consultoría de IA") + ": te decimos qué automatizar primero.",
  "pasos": [PASO_DIAG,
            ("Lo configuramos con tus datos", "Servicios, precios, horarios y tono. Lo conectamos a tu WhatsApp y a tu agenda, y lo pruebas tú antes que nadie, con casos reales.", "7–14 días laborables"),
            ("En marcha y afinado", "Empieza a atender de verdad. Lo seguimos afinando con las conversaciones reales, con soporte y revisiones mensuales.", "Después del arranque")],
  "precio": ("¿Cuánto cuesta", "un agente de IA?", [
    "Depende de tu negocio: de las integraciones y de lo que tenga que hacer el agente. Quien te dé un precio cerrado sin conocerte se lo está inventando. Lo que sí te garantizamos es el cómo: presupuesto cerrado antes de empezar, sin cuotas sorpresa ni letra pequeña, y diagnóstico gratuito y sin compromiso.",
    "La referencia útil no es el precio, sino lo que te cuesta hoy el problema: mensajes sin responder, citas que no se dan y horas de tu equipo en lo repetitivo.",
  ]),
  "encaja": ["Te escriben mucho por WhatsApp y casi siempre preguntan lo mismo.",
             "Das citas y una parte se te escapa por no contestar a tiempo.",
             "Los mensajes de la noche y el fin de semana se quedan esperando.",
             "Sois pocos y nadie puede estar pendiente del móvil todo el día."],
  "no_encaja": ["Casi no recibes mensajes: no te compensa.",
                "Cada respuesta exige criterio profesional. Ahí el agente solo puede recoger los datos y pasártelos.",
                "Quieres atender por teléfono, web o redes: solo trabajamos con WhatsApp."],
  "faq": [
    ("¿Solo hacéis agentes de WhatsApp?", "El agente atiende solo WhatsApp: preferimos hacer una cosa y hacerla bien. Pero MontAI no hace solo agentes: también desarrollamos herramientas a medida, hacemos consultoría y formamos a tu equipo."),
    ("¿Atiende también llamadas, la web o las redes sociales?", "No. Trabajamos solo con WhatsApp, que es el canal donde ya te escriben tus clientes."),
    ("¿El agente se hace pasar por una persona?", "No. Se presenta como asistente y resuelve en segundos. Cuando la conversación necesita a alguien de tu equipo, te la pasa con el contexto ya resumido."),
    ("¿Tengo que instalar o configurar algo?", "No. Nosotros lo montamos, lo conectamos a tu WhatsApp y a tu agenda, y te lo entregamos funcionando. Tú solo revisas las conversaciones si te apetece."),
    ("¿Puedo usar mi número de WhatsApp actual?", "Lo vemos en el diagnóstico: depende de cómo uses hoy WhatsApp en tu negocio. Te explicamos las opciones antes de empezar, sin sorpresas."),
    ("¿Cuánto tarda en estar funcionando?", "Un agente suele estar en marcha en 7–14 días laborables, con pruebas contigo incluidas. El diagnóstico previo son 30 minutos y puede ser esta misma semana."),
    ("¿Se conecta con mi agenda y mi CRM?", "Sí. Se conecta con Google Calendar, tu CRM, hojas de cálculo, correo y la mayoría de aplicaciones con API. Si usas algo poco común, lo miramos en el diagnóstico."),
    ("¿Puedo probarlo antes de contratar?", "Sí. Escríbele a nuestro propio agente por WhatsApp al +34 676 08 57 50: es el mismo tipo de sistema que instalaríamos en tu negocio."),
  ],
  "blog": ["que-es-un-agente-de-ia", "automatizar-atencion-cliente-ia", "chatbot-agendar-citas-automatico",
           "reducir-tiempo-respuesta-clientes-ia", "mantener-tono-humano-con-ia"],
  "cierre": "Cuéntanos qué mensajes se te quedan sin responder",
  "cierresub": "Pide tu diagnóstico gratuito de 30 minutos. Miramos tu caso y te decimos, sin compromiso, si un agente te compensa y por dónde empezar.",
 },
 {
  "ruta": "servicios/desarrollo-a-medida.html",
  "nombre": "Automatización y desarrollo a medida con IA",
  "servicio": "Desarrollo a medida y automatización con IA",
  "title": "Automatización a medida con IA para pymes | MontAI",
  "desc": "Automatizamos lo que hoy se hace a mano: facturas, documentos, citas y datos entre tus herramientas, con n8n, Make y tu CRM. Presupuesto cerrado.",
  "badge": "Servicio 02 · A medida",
  "h1a": "Desarrollo a medida:",
  "h1b": "lo repetitivo, hecho solo",
  "sub": "En MontAI automatizamos las tareas que hoy se hacen a mano y, si lo que necesitas no existe, lo construimos: <strong>automatizaciones, aplicaciones, webs y herramientas internas con IA</strong>, conectadas a lo que ya usas. Sin cambiar tu forma de trabajar y sin obligarte a comprar un programa nuevo que nadie va a abrir.",
  "wa": "Hola MontAI, quiero contaros un proceso que me quita tiempo",
  "cta": "Cuéntanos qué proceso te quita tiempo",
  "cta2": ("#ejemplo", "Ver un ejemplo ↓"),
  "facts": [("Plazo típico", "2–4 semanas, según integraciones"), ("Herramientas", "n8n, Make y desarrollo propio"),
            ("Se conecta con", "CRM, agenda, correo, hojas de cálculo y programas con API"),
            ("Primer paso", "Diagnóstico gratuito de 30 minutos")],
  "problema": ("Automatización para pymes:", "dónde se va el tiempo", [
    "Hay tareas que nadie debería seguir haciendo a mano: copiar datos de un correo a una hoja de cálculo, registrar facturas una a una, perseguir documentos que faltan, pasar información de una herramienta a otra. Son horas cada semana que no aportan nada al cliente y que, sin embargo, se comen el día de tu equipo.",
    "La automatización con IA no va de robots ni de grandes proyectos. Va de mirar tu semana y encontrar lo que se repite: lo que hoy alguien hace a mano, siempre igual, y podría hacerse solo con una regla clara y una revisión humana donde haga falta.",
    "En negocios pequeños lo vemos una y otra vez: facturas que llegan por correo y se registran a mano, presupuestos que se preparan copiando datos, citas que se confirman una a una, clientes a los que nadie hace seguimiento porque no da tiempo. Cada tarea parece pequeña; sumadas, son días enteros al mes.",
  ]),
  "incluye_h2": ("Qué podemos automatizar", "o construir para ti"),
  "incluye_lead": "Empezamos por un proceso concreto, el que más tiempo te robe, y lo dejamos funcionando antes de pensar en el siguiente. Esto es lo que más nos piden:",
  "incluye": [
    ("Automatización de procesos", "Con n8n y Make, conectando las herramientas que ya usas: del formulario al CRM, del correo a la hoja de cálculo, de la reserva a la factura."),
    ("Facturas y documentos", "Se leen, se clasifican, se archivan por cliente y se reclama lo que falta. La IA extrae lo importante y lo registra donde toca."),
    ("Datos que se mueven solos", "Entre tu correo, tu CRM, tu agenda y tus hojas de cálculo, sin copiar y pegar."),
    ("Avisos y seguimientos automáticos", "Presupuestos sin respuesta, revisiones olvidadas, documentos pendientes: nada se queda esperando a que alguien se acuerde."),
    ("Aplicaciones, webs y herramientas internas", "Con IA, cuando no existe nada que encaje con tu forma de trabajar: un buscador sobre tu documentación, un asistente para preparar presupuestos."),
    ("Paneles sencillos", "Para ver de un vistazo qué está pendiente, sin perseguir a nadie."),
  ],
  "ejemplo_h2": ("Un ejemplo:", "las facturas de una asesoría"),
  "ejemplo": [
    "En una asesoría, las facturas que llegan por correo se leen automáticamente, se registran en el programa de gestión y quedan archivadas por cliente. Si falta un documento, el sistema lo reclama solo. Y el lunes, en vez de una mañana de copiar datos, hay un panel con lo pendiente.",
    "Nadie ha cambiado de programa ni ha aprendido una herramienta nueva: el trabajo repetitivo simplemente dejó de hacerse a mano. Eso es el desarrollo a medida bien entendido: discreto, y se nota en horas.",
  ],
  "extra": [
    ("Integraciones", "Conectado a tus herramientas,", "no al revés", [
      "Trabajamos sobre lo que ya tienes: tu CRM, tu agenda, tus hojas de cálculo, tu correo y la mayoría de aplicaciones con API. Con n8n y Make conectamos piezas que hoy no se hablan, y con IA hacemos que el sistema entienda documentos y mensajes en lenguaje natural, no solo campos fijos. Lo explicamos en " + a("/blog/integrar-ia-con-tu-crm.html", "cómo integrar la IA con tu CRM") + ".",
      "Si una herramienta no permite conexión, te lo decimos en el diagnóstico y buscamos la alternativa antes de construir nada. Sin sorpresas a mitad de proyecto. Y si lo que se repite es contestar a clientes por WhatsApp, lo que necesitas es un " + a(S_AGENTES, "agente de IA") + ".",
    ]),
  ],
  "como_h2": ("Cómo", "trabajamos"),
  "como_lead": "Si no tienes claro qué proceso atacar primero, empieza por la " + a(S_CONSULTORIA, "consultoría de IA") + ". Y para que tu equipo saque partido de lo que construimos, está la " + a(S_FORMACION, "formación en IA para tu equipo") + ".",
  "pasos": [PASO_DIAG,
            ("Lo construimos y lo probamos contigo", "Con tus datos y tus casos reales, antes de que trabaje en serio. Lo conectamos a lo que ya usas.", "2–4 semanas, según integraciones"),
            ("Lo entregamos y lo seguimos", "Queda funcionando y explicado a quien lo va a usar. Lo seguimos afinando, con soporte y revisiones mensuales.", "Soporte · Revisiones")],
  "precio": ("¿Cuánto cuesta", "automatizar un proceso?", [
    "Depende del proceso y de las integraciones, y te lo decimos antes de empezar: presupuesto cerrado, sin cuotas sorpresa ni letra pequeña a los tres meses. El diagnóstico es gratuito y no te compromete a nada.",
    "La cuenta que importa es la otra: cuántas horas a la semana se van hoy en esa tarea y qué haría tu equipo con ellas si volvieran.",
  ]),
  "encaja": ["Alguien de tu equipo copia datos de un programa a otro cada semana.",
             "Tus herramientas no hablan entre sí y todo se cruza a mano.",
             "Hay un proceso que siempre se hace igual y siempre lleva demasiado.",
             "Necesitas una herramienta concreta que no encuentras hecha."],
  "no_encaja": ["El proceso cambia cada semana o aún no está definido: primero conviene ordenarlo (eso es la consultoría).",
                "Basta con una herramienta que ya existe: te la recomendamos y no construimos nada."],
  "faq": [
    ("¿Necesito cambiar de programas para automatizar?", "Normalmente no. Conectamos lo que ya usas —CRM, agenda, hojas de cálculo, correo— con n8n, Make y la mayoría de aplicaciones con API. Si algo no se puede conectar, lo vemos en el diagnóstico."),
    ("¿Qué proceso conviene automatizar primero?", "El que más horas se coma y más se repita igual: registrar documentos, pasar datos entre herramientas, confirmar citas o hacer seguimiento. En el diagnóstico gratuito lo miramos tarea por tarea y lo ordenamos por retorno."),
    ("¿Cuánto tarda un desarrollo a medida?", "Entre 2 y 4 semanas según las integraciones, con pruebas contigo incluidas. Empezamos por un proceso concreto y lo dejamos funcionando antes de ampliar."),
    ("¿La IA puede equivocarse con mis documentos?", "Por eso diseñamos con revisión humana donde importa: el sistema hace el trabajo pesado y marca lo dudoso para que lo valide una persona. Tú decides qué se hace solo y qué se revisa."),
    ("¿Y si lo que necesito no existe en el mercado?", "Lo construimos: aplicaciones, webs y herramientas internas con IA a la medida de tu proceso, en lugar de adaptar tu negocio a un programa genérico."),
    ("¿Qué son n8n y Make?", "Plataformas para conectar aplicaciones y automatizar procesos sin reinventar la rueda. Las usamos cuando encajan, y programamos a medida cuando no."),
    ("¿Mi negocio es demasiado pequeño para esto?", "Al contrario: cuanto más pequeño es el equipo, más duele cada hora perdida. Trabajamos sobre todo con negocios de una a diez personas."),
  ],
  "blog": ["integrar-ia-con-tu-crm", "seguimiento-leads-automatico-ia", "cualificar-leads-automaticamente-ia",
           "captar-leads-redes-sociales-automatico", "recuperar-clientes-perdidos-ia"],
  "cierre": "Cuéntanos qué tarea se repite cada semana",
  "cierresub": "Pide tu diagnóstico gratuito de 30 minutos. Miramos el proceso contigo y te decimos si compensa automatizarlo y cómo.",
 },
 {
  "ruta": "servicios/consultoria-ia.html",
  "nombre": "Consultoría y estrategia de IA",
  "servicio": "Consultoría de IA para pymes",
  "title": "Consultoría de IA para pymes en España | MontAI",
  "desc": "Antes de construir nada, miramos qué tareas te roban más tiempo y te damos un plan de IA por prioridades. Si no compensa, te lo decimos. Diagnóstico gratis.",
  "badge": "Servicio 03 · Estrategia",
  "h1a": "Consultoría de IA:",
  "h1b": "qué automatizar primero, y qué no",
  "sub": "La consultoría de IA de MontAI empieza al revés: antes de construir o comprar nada, miramos <strong>qué tareas te roban más tiempo</strong> y te damos un plan claro —qué hacer con IA, con qué herramientas y en qué orden—. Si algo no te compensa, te lo decimos.",
  "wa": "Hola, quiero mi diagnóstico gratuito",
  "cta": "Pide tu diagnóstico gratuito",
  "cta2": ("#ejemplo", "Ver un ejemplo ↓"),
  "facts": [("Primer paso", "Diagnóstico gratuito de 30 minutos"), ("El plan", "En 5 días laborables tras el diagnóstico"),
            ("Qué recibes", "Prioridades, herramientas y orden de trabajo"),
            ("Compromiso", "Si no te compensa, te lo decimos")],
  "problema": ("El problema", "no suele ser la tecnología", [
    "Todo el mundo te vende una herramienta de IA. Nadie te dice si la necesitas, ni en qué orden, ni qué dejar para más adelante. Y en un negocio pequeño, comprar tecnología por moda sale caro: no solo en dinero, también en semanas de un equipo que no tiene semanas de sobra.",
    "Cuando un negocio nos dice «queremos meter IA», casi siempre el problema real es otro: mensajes que no se contestan, ausencias que dejan huecos, presupuestos sin seguimiento, documentos que se registran a mano. La IA es un medio; el plan consiste en atacar primero lo que más duele.",
    "Sin ese orden, es fácil gastar en lo vistoso y seguir perdiendo horas en lo importante. Con orden, cada paso se paga solo antes de dar el siguiente.",
  ]),
  "incluye_h2": ("Qué incluye", "la consultoría"),
  "incluye_lead": "Trabajamos sobre tu día a día real, no sobre una plantilla. Esto es lo que recibes:",
  "incluye": [
    ("Diagnóstico gratuito", "Treinta minutos para mirar cómo trabajáis hoy y dónde se va el tiempo. Sin compromiso."),
    ("Mapa de tareas repetitivas", "Qué se hace a mano, cuánto cuesta en horas y qué se puede automatizar."),
    ("Plan de IA por prioridades", "Qué hacer primero y qué después, con el retorno esperado de cada paso. Pensado para tu tamaño, no para una gran empresa."),
    ("Qué herramientas usar, y cuáles no", "Según lo que ya tienes: tu CRM, tu agenda, tu correo, n8n o Make. Si con algo que ya pagas es suficiente, te lo decimos."),
    ("Qué no hacer todavía", "Y por qué. A veces la mejor decisión es esperar."),
    ("Acompañamiento", "Para poner el plan en marcha, lo construyamos nosotros o no."),
  ],
  "ejemplo_h2": ("Un ejemplo: la clínica", "que no necesitaba captar más"),
  "ejemplo": [
    "En una clínica, la auditoría mostró que el problema no era captar pacientes, sino las ausencias y las revisiones olvidadas: huecos vacíos en la agenda cada semana. El plan lo ordenó así: primero recordatorios automáticos, después seguimiento de revisiones y, solo si hacía falta, un agente de atención.",
    "Sin comprar tecnología por moda y sin tocar lo que ya funcionaba. Ese orden —primero lo que devuelve horas y dinero, después lo demás— es exactamente lo que hace una buena consultoría.",
  ],
  "extra": [],
  "como_h2": ("Cómo", "trabajamos"),
  "como_lead": "Empezamos con el diagnóstico gratuito de 30 minutos, por videollamada o en persona si estás en " + a(CACERES_URL, "Cáceres") + ". El plan llega en 5 días laborables, ordenado por prioridades. A partir de ahí decides tú: lo ponemos en marcha juntos —" + a(S_AGENTES, "agentes de IA") + ", " + a(S_DESARROLLO, "desarrollo a medida y automatización") + " o " + a(S_FORMACION, "formación en IA") + "— o te lo llevas y lo ejecutas por tu cuenta. Sin ataduras.",
  "pasos": [PASO_DIAG,
            ("Análisis y plan", "Ordenamos lo que vimos en un plan por prioridades: qué hacer, con qué herramientas, en qué orden y qué dejar fuera.", "5 días laborables"),
            ("Lo pones en marcha", "Con tu equipo, con quien quieras o con nosotros: el plan es tuyo y no te obliga a contratar nada más.", "Tú decides")],
  "precio": ("¿Cuánto cuesta", "la consultoría?", [
    "El diagnóstico de 30 minutos es gratuito y sin compromiso. Si después quieres el plan completo y el acompañamiento, te damos presupuesto cerrado antes de empezar, sin cuotas sorpresa. Y si en el diagnóstico vemos que la IA no te compensa todavía, te lo decimos y no pagas nada.",
    "Preferimos eso a un cliente descontento con una herramienta que no necesitaba.",
  ]),
  "encaja_h2": ("Para quién es", "(y para quién no)"),
  "encaja_lead": [
    "Es para negocios pequeños y pymes que saben que la IA puede ayudarles pero no quieren gastar a ciegas: clínicas, asesorías, peluquerías y estética, talleres, academias, comercios y despachos donde el día se va entre mensajes, citas y documentos.",
    "No es para quien busca un informe bonito para guardar en un cajón. El plan que entregamos está pensado para ejecutarse: pasos concretos, en orden, con lo que cuesta en tiempo ponerlos en marcha.",
  ],
  "encaja": ["Sabes que la IA te puede ayudar, pero no por dónde empezar.",
             "Te han ofrecido herramientas y no sabes si compensan.",
             "Quieres un orden antes de gastar en tecnología.",
             "Ya probasteis algo con IA y no salió como esperabais."],
  "no_encaja": ["Ya sabes exactamente qué quieres construir: ve directo a un agente o a un desarrollo a medida.",
                "Buscas un informe largo para un cajón: el plan es corto y accionable."],
  "faq": [
    ("¿Qué miro antes de contratar consultoría de IA?", "Que empiecen por tu problema y no por su herramienta: que te pregunten por tus tareas, tus horas y tus procesos antes de recomendarte nada, y que sean capaces de decirte «esto no te compensa»."),
    ("¿El diagnóstico es de verdad gratuito?", "Sí: 30 minutos, sin compromiso. Miramos cómo trabajáis y qué tarea te compensaría más quitarte de encima. Si no lo vemos rentable, te lo decimos ahí mismo."),
    ("¿Tengo que preparar algo?", "No hace falta. Basta con que nos cuentes cómo trabajáis hoy: qué se repite, qué se olvida y qué os quita más tiempo."),
    ("¿Cuándo recibo el plan?", "En 5 días laborables tras el diagnóstico, ordenado por prioridades: qué hacer primero, con qué herramientas y qué dejar para después."),
    ("¿Tengo que contrataros también la implantación?", "No. El plan es tuyo: puedes ejecutarlo con nosotros —agentes, desarrollo a medida o formación— o por tu cuenta. Sin ataduras."),
    ("¿Trabajáis solo en Cáceres?", "Estamos en Cáceres y trabajamos en remoto con negocios de toda España. El diagnóstico puede ser por videollamada o en persona si estás cerca."),
    ("¿Y si mi equipo no sabe nada de IA?", "Es lo habitual y está previsto en el plan: incluimos qué necesita aprender cada persona y, si quieres, lo resolvemos con formación práctica con vuestros casos reales."),
  ],
  "blog": ["ia-para-pequenos-negocios-empezar", "errores-al-automatizar-negocio", "calcular-roi-automatizacion-ia",
           "chatbot-vs-persona-cuando-usar"],
  "cierre": "Empieza por saber qué te compensa",
  "cierresub": "Pide tu diagnóstico gratuito de 30 minutos. Saldrás sabiendo qué automatizar primero, qué no tocar todavía y por qué.",
 },
 {
  "ruta": "servicios/formacion-ia.html",
  "nombre": "Formación y mentoría en IA",
  "servicio": "Formación en IA para equipos",
  "title": "Formación en IA para equipos de pequeñas empresas | MontAI",
  "desc": "Formación práctica en IA con los casos reales de tu equipo y las herramientas que ya usáis. Sesiones individuales o en grupos pequeños, con seguimiento.",
  "badge": "Servicio 04 · Formación",
  "h1a": "Formación en IA",
  "h1b": "para que tu equipo la use cada día",
  "sub": "En MontAI formamos a personas, no a diapositivas: sesiones prácticas con los mensajes, documentos y procesos de tu propio negocio, para que cada persona salga con <strong>usos concretos para el día siguiente</strong>. Y con seguimiento después, cuando ya lo usáis a diario y aparecen las dudas de verdad.",
  "wa": "Hola MontAI, me interesa la formación en IA para mi equipo",
  "cta": "Cuéntanos qué quieres que aprenda tu equipo",
  "cta2": ("#ejemplo", "Ver un ejemplo ↓"),
  "facts": [("Formatos", "Taller, programa de 4 sesiones y mentoría"), ("Plazo típico", "Taller en 1 semana"),
            ("Para quién", "Equipos, directivos y profesionales"),
            ("Dónde", "Presencial en Cáceres o en remoto")],
  "problema": ("Por qué la formación genérica", "no funciona", [
    "La IA no falla en tu negocio por falta de herramientas: falla porque nadie ha enseñado a tu equipo a usarla con sus casos, sus clientes y sus herramientas de verdad. Un curso genérico de diapositivas se olvida a la semana; lo que se aprende haciendo el trabajo real, se queda.",
    "Tu equipo no necesita saber qué es un modelo de lenguaje. Necesita preparar respuestas a clientes en la mitad de tiempo, resumir una reunión sin perder lo importante, redactar una campaña para los huecos flojos o dejar de copiar datos entre pantallas.",
    "Por eso trabajamos sobre vuestro material real: vuestros mensajes, vuestro CRM, vuestras automatizaciones y los asistentes que ya usáis. Lo aprendido se aplica esa misma tarde, no «algún día».",
  ]),
  "incluye_h2": ("Cómo es", "la formación"),
  "incluye_lead": "Adaptamos el formato a cada persona y a cada equipo, porque no aprende igual quien atiende al público que quien lleva la gestión:",
  "incluye": [
    ("Individual o en grupo pequeño", "Sesiones 1:1 o en grupos pequeños, según el nivel y el rol de cada persona. Nadie se aburre y nadie se queda atrás."),
    ("Para equipos, directivos y profesionales", "Para quien quiere meter la IA en su forma de trabajar: preparar, resumir, decidir y delegar mejor."),
    ("Con vuestras herramientas y vuestros casos", "Asistentes de IA, CRM, automatizaciones con n8n y Make, hojas de cálculo y correo. Casos reales de vuestro negocio en cada sesión, nada de ejemplos de manual."),
    ("Mentoría y seguimiento", "Tras el arranque resolvemos dudas y ajustamos procesos cuando ya lo usáis a diario."),
  ],
  "ejemplo_h2": ("Un ejemplo: el equipo", "de una peluquería"),
  "ejemplo": [
    "El equipo de una peluquería aprende, con sus mensajes reales, a preparar respuestas a clientas, a montar campañas para los huecos flojos de la semana y a resumir el día en dos minutos. Al salir del taller, cada persona tiene tres usos concretos para el día siguiente.",
    "Nada de teoría sobre el futuro de la IA: herramientas para el martes que viene, con el negocio que ya tienen.",
  ],
  "extra": [
    ("Contenido", "Qué aprende", "tu equipo", [
      "Según vuestro caso, trabajamos cosas como estas: escribir y responder con ayuda de la IA sin perder vuestro tono, preparar propuestas y presupuestos más rápido, resumir reuniones y documentos largos, organizar la semana con asistentes, y entender qué puede hacer un " + a(S_AGENTES, "agente") + " o una " + a(S_DESARROLLO, "automatización") + " por vosotros —y qué no debe hacer nunca—.",
      "También el criterio: qué datos no se comparten con una IA, cómo revisar lo que genera y cuándo es mejor hacerlo a mano. Usar la IA cada día exige saber usarla bien.",
    ]),
    ("Formatos", "Formatos", "y plazos", [
      "Un taller práctico se puede hacer en una semana desde que lo decidimos. Si quieres un cambio más profundo, el programa completo son 4 sesiones, con práctica entre una y otra y seguimiento al final.",
      "Las sesiones pueden ser presenciales en " + a(CACERES_URL, "Cáceres") + " o en remoto para equipos de toda España. Antes de empezar miramos el nivel de cada persona para no aburrir a quien ya sabe ni perder a quien empieza de cero.",
    ]),
  ],
  "como_h2": ("Sin sorpresas,", "de principio a fin"),
  "como_lead": "Si antes quieres saber qué necesita aprender cada persona, la " + a(S_CONSULTORIA, "consultoría de IA") + " lo incluye en el plan.",
  "pasos": [("Hablamos 30 minutos", "Qué hace cada persona, qué herramientas usáis y qué nivel tenéis. Sin compromiso.", "30 min · Gratis"),
            ("Preparamos el taller", "Con vuestros casos y vuestras herramientas, no con ejemplos genéricos.", "Taller en 1 semana"),
            ("Sesiones y seguimiento", "El taller, o el programa completo, y mentoría para cuando ya lo usáis a diario.", "Programa en 4 sesiones")],
  "precio": ("¿Cuánto cuesta", "formar a mi equipo?", [
    "Depende del formato: sesiones individuales, grupos pequeños, taller o programa de 4 sesiones. Te damos presupuesto cerrado antes de empezar, sin cuotas sorpresa. Y si antes quieres saber si tu equipo lo necesita, empezamos por el diagnóstico gratuito de 30 minutos.",
    "La comparación útil: lo que cuesta una semana de tu equipo haciendo a mano lo que podría hacer con ayuda.",
  ]),
  "encaja": ["Tu equipo ya usa la IA a ratos, pero sin método.",
             "Vais a poner en marcha un agente o una automatización y queréis entenderla.",
             "Como directivo o profesional, quieres usarla en tu propio trabajo.",
             "Queréis aprender con vuestros casos, no con teoría."],
  "no_encaja": ["Buscas un curso teórico genérico: lo nuestro es práctico y sobre vuestro trabajo.",
                "Nadie del equipo tendrá tiempo de practicar después: la formación sola no cambia nada."],
  "faq": [
    ("¿La formación es para gente técnica?", "No. Es para equipos, directivos y profesionales de negocios pequeños, partan del nivel que partan. Trabajamos con vuestros casos y herramientas reales, sin tecnicismos."),
    ("¿Sesiones individuales o en grupo?", "Las dos cosas: 1:1 para quien necesita un ritmo propio o un uso muy concreto, y grupos pequeños para equipos que comparten procesos. Lo decidimos según vuestro caso."),
    ("¿Qué herramientas veis?", "Las que uséis o vayáis a usar: asistentes de IA, vuestro CRM, automatizaciones con n8n o Make y, si lo tenéis, vuestro agente de WhatsApp."),
    ("¿Cuánto dura?", "Un taller práctico puede hacerse en una semana. El programa completo son 4 sesiones, con práctica entre ellas y seguimiento posterior."),
    ("¿Presencial u online?", "Presencial en Cáceres o en remoto para toda España. En ambos casos, con vuestro material real sobre la mesa."),
    ("¿Qué pasa después de las sesiones?", "Mentoría de seguimiento: cuando ya usáis la IA a diario, resolvemos las dudas que aparecen y ajustamos los procesos. Ahí es donde la formación se convierte en hábito."),
    ("¿Y si además necesitamos un agente o una automatización?", "La formación encaja con el resto de servicios: el equipo que entiende la IA aprovecha mejor un agente de atención o una automatización, y sabe pedir lo que necesita."),
  ],
  "blog": ["ia-para-pequenos-negocios-empezar", "que-es-un-agente-de-ia", "mantener-tono-humano-con-ia",
           "errores-al-automatizar-negocio"],
  "cierre": "Que tu equipo también sepa usarla",
  "cierresub": "Cuéntanos qué hace tu equipo cada día y te proponemos el formato que encaja: taller en una semana o programa en 4 sesiones, con seguimiento.",
 },
]

CACERES = {
  "ruta": "agencia-ia-caceres.html",
  "title": "Agencia de inteligencia artificial en Cáceres | MontAI",
  "desc": "MontAI, agencia de inteligencia artificial en Cáceres: agentes de IA para WhatsApp, automatización, consultoría y formación. Diagnóstico gratuito.",
  "h1a": "Agencia de inteligencia artificial",
  "h1b": "en Cáceres",
  "sub": "Somos MontAI, una agencia de inteligencia artificial de Cáceres para negocios pequeños de toda España: diseñamos <strong>agentes de IA, automatizaciones y herramientas a medida</strong> sobre el día a día real de cada negocio, y formamos a quien los va a usar.",
  "wa": "Hola MontAI, tengo un negocio y quiero mi diagnóstico gratuito",
  "facts": [("Dónde", "Calle Marqués de Oquendo, Cáceres (España)"), ("Con quién", "Negocios de Cáceres y, en remoto, de toda España"),
            ("Contacto", '<a href="https://wa.me/34676085750" target="_blank" rel="noopener">WhatsApp +34 676 08 57 50</a> · <a href="mailto:montai@montai.es">montai@montai.es</a>'),
            ("Primer paso", "Diagnóstico gratuito de 30 minutos")],
  "servicios_txt": {
    S_AGENTES: ("Agentes de IA que atienden tu WhatsApp a cualquier hora, dan citas y hacen seguimiento con la información real de tu negocio.", "Plazo típico: 7–14 días laborables"),
    S_DESARROLLO: ("Facturas, documentos y datos que se mueven solos entre tus herramientas, con n8n, Make y tu CRM.", "Plazo típico: 2–4 semanas"),
    S_CONSULTORIA: ("Antes de construir nada, un plan claro de qué automatizar primero y qué no, ordenado por prioridades.", "Plan en 5 días laborables"),
    S_FORMACION: ("Tu equipo aprende a usar la IA con vuestros casos reales y las herramientas que ya usáis, con seguimiento después.", "Taller en 1 semana"),
  },
  "sectores_txt": [
    "Si tienes un negocio en Cáceres —una clínica, una asesoría, una peluquería, un taller, una academia, un comercio— y el día se te va entre mensajes, citas, documentos y tareas que se repiten, hay algo que la IA puede quitarte de encima. Y puedes hablarlo en persona, aquí, sin intermediarios.",
    "Trabajamos sobre todo con negocios de una a diez personas, donde cada hora perdida duele más. En Cáceres y en toda España, los casos se parecen: clínicas dentales que pierden citas por ausencias, peluquerías y centros de estética que no pueden contestar mientras trabajan, asesorías y despachos ahogados en documentos, talleres y academias que viven de la agenda.",
  ],
  "local": [
    "Estamos en la calle Marqués de Oquendo, en Cáceres. Si estás cerca, el diagnóstico y la formación pueden ser en persona; si estás en otra provincia, trabajamos en remoto con la misma cercanía: videollamada, pruebas contigo y soporte continuo.",
    "Y usamos lo que vendemos: el agente que contesta nuestro WhatsApp es nuestro. Puedes " + a("/#probar", "escribirle") + " al +34 676 08 57 50 y comprobar cómo atiende antes de contratar nada.",
  ],
  "como_lead": "Un agente suele estar en marcha en 7–14 días laborables; un desarrollo a medida, en 2–4 semanas; el plan de consultoría llega en 5 días laborables tras el diagnóstico, y un taller de formación puede hacerse en una semana.",
  "precio": [
    "Depende de lo que necesites. Quien te dé un precio cerrado sin conocer tu negocio se lo está inventando. Lo que sí te garantizamos es cómo funciona: presupuesto cerrado antes de empezar, sin cuotas sorpresa ni letra pequeña, diagnóstico gratuito y sin compromiso, y honestidad si no lo vemos rentable.",
    "La referencia útil no es el precio, sino lo que te cuesta hoy el problema: mensajes sin responder, huecos en la agenda y horas de tu equipo en lo repetitivo.",
  ],
  "contacto": [
    "<strong>MontAI</strong> · Calle Marqués de Oquendo, Cáceres (España). Escríbenos por " + '<a href="https://wa.me/34676085750" target="_blank" rel="noopener">WhatsApp al +34 676 08 57 50</a>' + " o por correo a " + '<a href="mailto:montai@montai.es">montai@montai.es</a>' + " y cuéntanos qué te quita tiempo. Te respondemos nosotros —y si es de madrugada, nuestro agente—.",
  ],
  "faq": [
    ("¿Dónde está MontAI?", "En Cáceres, en la calle Marqués de Oquendo. Trabajamos en persona con negocios de Cáceres y en remoto con negocios pequeños de toda España."),
    ("¿Solo hacéis agentes de WhatsApp?", "No. El agente de WhatsApp es nuestro servicio más conocido porque puedes probarlo al momento, pero también hacemos desarrollo a medida y automatización, consultoría de IA y formación para equipos."),
    ("¿Para qué tipo de negocios trabajáis?", "Sobre todo negocios pequeños de una a diez personas: clínicas, asesorías y despachos, peluquerías y estética, talleres, academias y comercios con mucho trabajo repetitivo."),
    ("¿El diagnóstico es gratuito?", "Sí: 30 minutos, sin compromiso, en persona en Cáceres o por videollamada. Miramos tu caso y te decimos qué te compensaría automatizar primero. Si no lo vemos rentable, te lo decimos."),
    ("¿Cuánto tardáis en poner algo en marcha?", "Un agente, 7–14 días laborables; un desarrollo a medida, 2–4 semanas según integraciones; el plan de consultoría, 5 días laborables tras el diagnóstico; un taller de formación puede hacerse en una semana."),
    ("¿Puedo probar vuestro agente antes?", "Claro: escríbele por WhatsApp al +34 676 08 57 50. Es el mismo tipo de sistema que instalaríamos en tu negocio."),
  ],
  "blog": ["ia-para-pequenos-negocios-empezar", "que-es-un-agente-de-ia", "calcular-roi-automatizacion-ia", "errores-al-automatizar-negocio"],
  "cierre": "Cuéntanos qué te quita tiempo",
  "cierresub": "Mensajes sin responder, papeleo, procesos que se atascan o un equipo que quiere usar IA y no sabe cómo. Pide tu diagnóstico gratuito de 30 minutos.",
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


def parrafos(ps, sangria="      "):
    return "\n".join('%s<p>%s</p>' % (sangria, x) for x in ps)


def h2(par):
    a, b = par
    return '<h2>%s <span class="grad">%s</span></h2>' % (a, b) if b else '<h2>%s</h2>' % a


class Fondo:
    """Alterna fondo oscuro / .alt entre secciones seguidas (la crema rompe la secuencia)."""
    def __init__(self):
        self.alt = False

    def __call__(self, extra=""):
        self.alt = not self.alt
        clases = ("alt " if self.alt else "") + extra
        return (' class="%s"' % clases.strip()) if clases.strip() else ""


def sec_texto(fondo, eyebrow, titulo, ps, id_=""):
    idattr = ' id="%s"' % id_ if id_ else ""
    return f"""<section{fondo()}{idattr}>
  <div class="wrap narrow">
    <p class="eyebrow">{eyebrow}</p>
    {h2(titulo)}
    <div class="texto">
{parrafos(ps)}
    </div>
  </div>
</section>"""


def sec_faq(fondo, faq):
    return f"""<section{fondo()} id="preguntas">
  <div class="wrap narrow">
    <p class="eyebrow">Dudas habituales</p>
    <h2>Preguntas <span class="grad">frecuentes</span></h2>
    <div class="faq-list">
{faq_html(faq)}
    </div>
  </div>
</section>"""


def sec_como(fondo, titulo, lead, pasos):
    lead_html = '\n    <p class="lead">%s</p>' % lead if lead else ""
    return f"""<section{fondo()} id="como">
  <div class="wrap">
    <p class="eyebrow">Cómo trabajamos</p>
    {h2(titulo)}{lead_html}
    <div class="steps">
{pasos_html(pasos)}
    </div>
  </div>
</section>"""


def explorar(actual_url, blog):
    otros = [(u, n, "") for u, n, _ in SERVICIOS if u != actual_url]
    secs = [(u, n, "") for u, n in SECTORES]
    guias = [("/blog/%s.html" % b, titulo_blog(b), "") for b in blog]
    col = lambda t, items: ('    <div class="explore-col"><p class="eyebrow">%s</p>\n    <ul class="links">\n%s\n    </ul></div>'
                            % (t, lista_enlaces(items)))
    return "\n".join([col("Otros servicios", otros + [(CACERES_URL, "Agencia de IA en Cáceres", "")]),
                      col("Por sector", secs), col("Guías del blog", guias + [("/blog/", "Todas las guías →", "")])])


def final_html(cierre, sub, wa):
    return f"""<section class="final">
  <div class="wrap">
    <p class="badge"><span class="dot"></span> Sin formularios · sin compromiso</p>
    <h2>{cierre}</h2>
    <p class="lead">{sub}</p>
    <a class="btn btn-wa btn-full" href="{wa}" target="_blank" rel="noopener">
      <svg aria-hidden="true"><use href="#wa-icon"/></svg> Pedir mi diagnóstico gratuito</a>
    <p class="micro" style="margin-top:14px">Por WhatsApp al +34 676 08 57 50 o por correo: <a href="mailto:montai@montai.es" style="color:var(--amber)">montai@montai.es</a></p>
  </div>
</section>"""


def pagina_servicio(p):
    url = "/" + p["ruta"]
    wa = WA + q(p["wa"])
    ld = "\n".join(jsonld(x) for x in [
        {"@context": "https://schema.org", "@type": "Service", "@id": DOM + url + "#servicio",
         "name": p["nombre"], "serviceType": p["servicio"], "description": p["desc"], "url": DOM + url,
         "provider": {"@type": "ProfessionalService", "@id": ORG_ID, "name": "MontAI", "url": DOM + "/",
                      "address": {"@type": "PostalAddress", "streetAddress": "Calle Marqués de Oquendo", "addressLocality": "Cáceres",
                                  "addressRegion": "Extremadura", "addressCountry": "ES"}},
         "areaServed": {"@type": "Country", "name": "España"}, "inLanguage": "es-ES"},
        breadcrumb_ld([("Inicio", "/"), ("Servicios", "/#servicios"), (p["nombre"], None)]),
        faq_ld(p["faq"])])
    cards = "\n".join('      <div class="card rv"><span class="n">0%d</span><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d)
                      for i, (t, d) in enumerate(p["incluye"]))
    si = "\n".join('          <li>%s</li>' % x for x in p["encaja"])
    no = "\n".join('          <li>%s</li>' % x for x in p["no_encaja"])
    encaja_lead = parrafos(p.get("encaja_lead", []), "    ").replace("<p>", '<p class="lead">')
    pr = p["problema"]
    f = Fondo()
    f.alt = True  # la cabecera es oscura: la primera sección también, la segunda en .alt
    bloques = [sec_texto(f, "El punto de partida", (pr[0], pr[1]), pr[2]),
               f"""<section{f()}>
  <div class="wrap">
    <p class="eyebrow">Qué incluye</p>
    {h2(p['incluye_h2'])}
    <p class="lead">{p['incluye_lead']}</p>
    <div class="g2">
{cards}
    </div>
  </div>
</section>""",
               f"""<section class="cream" id="ejemplo">
  <div class="wrap narrow">
    <p class="eyebrow">Un caso concreto</p>
    {h2(p['ejemplo_h2'])}
    <div class="story-text">
{parrafos(p['ejemplo'])}
    </div>
  </div>
</section>"""]
    f.alt = True  # tras la crema, oscuro
    for eb, a1, b1, ps in p["extra"]:
        bloques.append(sec_texto(f, eb, (a1, b1), ps))
    bloques.append(sec_como(f, p["como_h2"], p.get("como_lead"), p["pasos"]))
    pc = p["precio"]
    bloques.append(sec_texto(f, "Precio", (pc[0], pc[1]), pc[2]))
    bloques.append(f"""<section{f()}>
  <div class="wrap">
    <p class="eyebrow">¿Es para ti?</p>
    {h2(p.get('encaja_h2', ('Te encaja si…', 'y si no, te lo decimos')))}
{encaja_lead}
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
</section>""")
    bloques.append(sec_faq(f, p["faq"]))
    bloques.append(f"""<section{f('explore')}>
  <div class="wrap explore-grid">
{explorar(url, p['blog'])}
  </div>
</section>""")
    cuerpo = "\n\n".join(bloques)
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

{cuerpo}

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
    serv = "\n".join('      <a class="card rv" href="%s"><span class="n">0%d</span><h3>%s</h3><p>%s</p><p class="when">%s</p><span class="more">Ver el servicio →</span></a>'
                     % (u, i + 1, l, p["servicios_txt"][u][0], p["servicios_txt"][u][1]) for i, (u, n, l) in enumerate(SERVICIOS))
    lema = {"Clínicas dentales": "Citas, confirmaciones y recordatorios para que no se quede un sillón vacío.",
            "Peluquerías y estética": "Reservas por WhatsApp sin soltar las tijeras.",
            "Asesorías y despachos": "Las consultas repetidas y la documentación pendiente, resueltas sin perder horas facturables."}
    secs = "\n".join('      <a class="card rv" href="%s"><h3>%s</h3><p>%s</p><span class="more">Ver la página →</span></a>'
                     % (u, n, lema[n]) for u, n in SECTORES)
    guias = lista_enlaces([("/blog/%s.html" % b, titulo_blog(b), "") for b in p["blog"]] + [("/blog/", "Todas las guías →", "")])
    pasos = [PASO_DIAG,
             ("Lo construimos y lo probamos contigo", "Configuramos el agente o desarrollamos la herramienta con tus datos, tus procesos y tu forma de hablar. Lo pruebas tú antes que nadie.", "Plazos según el servicio"),
             ("Funciona y lo seguimos afinando", "Revisamos cómo va con casos reales y lo ajustamos, con soporte y revisiones mensuales.", "Soporte · Revisiones mensuales")]
    f = Fondo()
    f.alt = True  # tras la crema, oscuro
    bloques = [f"""<section class="alt" id="servicios">
  <div class="wrap">
    <p class="eyebrow">Qué hacemos</p>
    <h2>Qué hacemos <span class="grad">en MontAI</span></h2>
    <p class="lead">Cuatro servicios que se combinan según lo que necesite tu negocio. Puedes empezar por uno solo —un agente, un diagnóstico, una automatización, un taller— y crecer desde ahí.</p>
    <div class="g2">
{serv}
    </div>
  </div>
</section>""",
               f"""<section class="cream" id="sectores">
  <div class="wrap">
    <p class="eyebrow">Por sector</p>
    <h2>Negocios de Cáceres <span class="grad">con mucho trabajo repetitivo</span></h2>
    <div class="story-text">
{parrafos(p['sectores_txt'])}
    </div>
    <div class="g3" style="margin-top:36px">
{secs}
    </div>
  </div>
</section>"""]
    bloques.append(sec_texto(f, "Dónde estamos", ("De Cáceres,", "trabajando para toda España"), p["local"]))
    bloques.append(sec_como(f, ("Cómo", "trabajamos"), p["como_lead"], pasos))
    bloques.append(sec_texto(f, "Precio", ("¿Cuánto", "cuesta?"), p["precio"]))
    bloques.append(sec_texto(f, "Contacto", ("Contacto", "en Cáceres"), p["contacto"], "contacto"))
    bloques.append(sec_faq(f, p["faq"]))
    bloques.append(f"""<section{f('explore')}>
  <div class="wrap narrow">
    <p class="eyebrow">Guías del blog</p>
    <ul class="links">
{guias}
    </ul>
  </div>
</section>""")
    cuerpo = "\n\n".join(bloques)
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
          <svg aria-hidden="true"><use href="#wa-icon"/></svg> Pide tu diagnóstico gratuito</a>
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

{cuerpo}

{final_html(p['cierre'], p['cierresub'], wa)}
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
