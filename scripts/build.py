"""Construye las cinco páginas estáticas de Odontokinética.
Todo el contenido proviene del sitio oficial odontokinetica.com, con ortografía
y redacción corregidas sin alterar el significado médico.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SITE_URL = "https://ventasymarketing60-design.github.io/odontokinetica"
OG_IMAGE = f"{SITE_URL}/assets/og/odontokinetica-og.jpg"
OG_TITLE = "Odontokinética | Dra. Yazmín Vivian Carlos"
OG_DESCRIPTION = "Especialistas en Orthokinética, ortodoncia y equilibrio postural"

PHONE_DISPLAY = "55-5534-0400"
PHONE_HREF = "tel:+525555340400"
WHATSAPP_NUMBER = "525561103410"
WHATSAPP = f"https://wa.me/{WHATSAPP_NUMBER}"
MAIL = "mailto:dra.yazvivian@gmail.com"
EMAIL = "dra.yazvivian@gmail.com"
ADDRESS = ("Río Mixcoac #66, Interior 1202, entre calle Huertas y Recreo, cerca de Av. Insurgentes, "
           "Col. Actipan del Valle, Alcaldía Benito Juárez, C.P. 03230, Ciudad de México.")
MAP_EMBED = ("https://maps.google.com/maps?q=19.36668900433539,-99.1789028612014&z=17&output=embed")
MAP_LINK = "https://www.google.com/maps/search/?api=1&query=19.36668900433539,-99.1789028612014"

NAV = [
    ("Inicio", "index.html"),
    ("Orthokinética", "orthokinetica.html"),
    ("Postura", "postura.html"),
    ("Servicios", "servicios.html"),
    ("Contacto", "contacto.html"),
]

WA_ICON = '''<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.92 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2Zm0 18.13h-.01a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.36c0-4.53 3.69-8.22 8.23-8.22 2.2 0 4.26.86 5.81 2.41a8.16 8.16 0 0 1 2.4 5.82c0 4.54-3.69 8.21-8.19 8.21Zm4.51-6.15c-.25-.12-1.47-.73-1.7-.81-.23-.08-.4-.12-.56.12-.17.25-.64.81-.78.98-.15.17-.29.19-.54.07-.25-.12-1.04-.38-1.98-1.22-.73-.65-1.23-1.46-1.37-1.71-.15-.25-.02-.38.11-.5.11-.11.25-.29.37-.44.12-.14.16-.25.25-.41.08-.17.04-.31-.02-.43-.06-.12-.56-1.35-.77-1.85-.2-.48-.4-.42-.56-.43h-.47c-.16 0-.43.06-.65.31-.23.25-.87.85-.87 2.07s.89 2.4 1.01 2.56c.12.17 1.75 2.67 4.23 3.74.59.25 1.05.4 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.15-1.18-.06-.1-.23-.16-.48-.28Z"/></svg>'''


def wa_link(text: str = "Hola, me gustaría agendar una cita en Odontokinética.") -> str:
    return f"{WHATSAPP}?text={html.escape(text, quote=True)}"


def head(page_title: str, description: str, filename: str, jsonld: dict | None = None) -> str:
    canonical = f"{SITE_URL}/" if filename == "index.html" else f"{SITE_URL}/{filename}"
    if jsonld is None:
        jsonld = {
            "@context": "https://schema.org",
            "@type": "Dentist",
            "name": "Odontokinética — Dra. Yazmín Vivian Carlos",
            "description": OG_DESCRIPTION,
            "url": f"{SITE_URL}/",
            "image": OG_IMAGE,
            "telephone": "+52 55-5534-0400",
            "email": EMAIL,
            "address": {
                "@type": "PostalAddress",
                "streetAddress": "Río Mixcoac #66, Interior 1202, entre calle Huertas y Recreo, cerca de Av. Insurgentes, Col. Actipan del Valle",
                "addressLocality": "Ciudad de México",
                "addressRegion": "CDMX",
                "postalCode": "03230",
                "addressCountry": "MX",
            },
            "openingHoursSpecification": [
                {
                    "@type": "OpeningHoursSpecification",
                    "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                    "opens": "09:00", "closes": "14:00",
                },
                {
                    "@type": "OpeningHoursSpecification",
                    "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                    "opens": "16:00", "closes": "19:00",
                },
                {
                    "@type": "OpeningHoursSpecification",
                    "dayOfWeek": ["Saturday"],
                    "opens": "09:00", "closes": "14:00",
                },
            ],
        }
    return f'''<!doctype html>
<html lang="es-MX">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(page_title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <meta name="theme-color" content="#102C50">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" href="assets/img/logo-header.png" type="image/png">

  <!-- Open Graph / WhatsApp / Facebook -->
  <meta property="og:locale" content="es_MX">
  <meta property="og:site_name" content="Odontokinética — Dra. Yazmín Vivian Carlos">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{OG_TITLE}">
  <meta property="og:description" content="{OG_DESCRIPTION}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta property="og:image:secure_url" content="{OG_IMAGE}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Odontokinética — Dra. Yazmín Vivian Carlos. Orthokinética, ortodoncia y equilibrio postural.">

  <!-- Twitter Cards -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{OG_TITLE}">
  <meta name="twitter:description" content="{OG_DESCRIPTION}">
  <meta name="twitter:image" content="{OG_IMAGE}">
  <meta name="twitter:image:alt" content="Odontokinética — Dra. Yazmín Vivian Carlos. Identidad azul premium.">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preload" as="image" href="assets/og/odontokinetica-og.jpg">
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500;9..40,600;9..40,700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/main.css">
  <script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip-link" href="#contenido">Saltar al contenido principal</a>'''


def header(active: str) -> str:
    links = []
    for label, href in NAV:
        current = ' aria-current="page"' if href == active else ''
        links.append(f'<a class="nav-link" href="{href}"{current}>{label}</a>')
    mobile = []
    for label, href in NAV:
        current = ' aria-current="page"' if href == active else ''
        mobile.append(f'<a href="{href}"{current}>{label}</a>')
    return f'''
<header class="site-header">
  <div class="shell header-inner">
    <a class="brand" href="index.html" aria-label="Odontokinética — Inicio">
      <img class="brand__logo" src="assets/img/logo-header.png" alt="Logo de Odontokinética" width="107" height="80">
      <span class="brand__text">
        <span class="brand__name">Odontokinética</span>
        <span class="brand__sub">Dra. Yazmín Vivian Carlos</span>
      </span>
    </a>
    <nav class="nav-desktop" aria-label="Navegación principal">
      {''.join(links)}
    </nav>
    <div class="header-actions">
      <a class="header-phone" href="{PHONE_HREF}"><span>Agenda tu cita</span>{PHONE_DISPLAY}</a>
      <a class="btn btn--primary btn--sm" href="contacto.html">Agendar cita <span class="btn__arrow" aria-hidden="true">→</span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Abrir menú">
        <span></span><span></span>
      </button>
    </div>
  </div>
</header>

<div class="mobile-menu" id="mobile-menu" aria-hidden="true">
  <nav class="mobile-nav" aria-label="Navegación móvil">
    {''.join(mobile)}
  </nav>
  <div class="mobile-menu__meta">
    <span>Agenda tu cita:&nbsp;</span><a href="{PHONE_HREF}">{PHONE_DISPLAY}</a>
    <a href="{wa_link()}">WhatsApp: +52 55-6110-3410</a>
    <a class="btn btn--gold" href="contacto.html">Solicitar cita <span class="btn__arrow" aria-hidden="true">→</span></a>
  </div>
</div>

<div class="page-curtain" aria-hidden="true"><img src="assets/img/logo-header.png" alt=""></div>'''


def footer() -> str:
    return f'''
<footer class="site-footer">
  <div class="shell">
    <div class="footer-grid">
      <div class="footer-brand">
        <img class="footer-brand__logo" src="assets/img/logo-header.png" alt="Logo de Odontokinética" width="107" height="80" loading="lazy">
        <div class="footer-brand__name">Odontokinética</div>
        <p class="footer-brand__sub">Dra. Yazmín Vivian Carlos · Cirujano Dentista, egresada de la UNAM. Consulta privada desde 1982.</p>
        <div class="footer-unam">
          <img src="assets/img/logo-unam-footer.png" alt="Escudo de la UNAM" width="40" height="40" loading="lazy">
          <span>Avalado por la UNAM</span>
        </div>
      </div>

      <div class="footer-col">
        <h4>Navegación</h4>
        <ul>
          {''.join(f'<li><a href="{href}">{label}</a></li>' for label, href in NAV)}
        </ul>
      </div>

      <div class="footer-col">
        <h4>Contacto</h4>
        <ul>
          <li><a href="{PHONE_HREF}">Oficina: {PHONE_DISPLAY}</a></li>
          <li><a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp: +52 55-6110-3410</a></li>
          <li><a href="{MAIL}">{EMAIL}</a></li>
        </ul>
        <p class="footer-address" style="margin-top:14px">{ADDRESS}</p>
      </div>

      <div class="footer-col">
        <h4>Horario de consulta</h4>
        <p>Previa cita</p>
        <p>Lunes a viernes<br>9:00 a 14:00 hrs. y 16:00 a 19:00 hrs.</p>
        <p>Sábados<br>9:00 a 14:00 hrs.</p>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© Odontokinética · Dra. Yazmín Vivian Carlos · Ciudad de México</span>
      <span class="footer-cards">Aceptamos: <span>Mastercard</span> <span>Visa</span></span>
    </div>
  </div>
</footer>

<a class="whatsapp-fab" href="{wa_link()}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp a Odontokinética">
  {WA_ICON}<span>WhatsApp</span>
</a>
<script src="assets/js/main.js" defer></script>
</body>
</html>'''


def cta_band(title: str, text: str) -> str:
    return f'''
<section class="cta-band">
  <div class="geo-arcs" aria-hidden="true"></div>
  <div class="shell cta-band__inner" data-reveal>
    <div>
      <span class="eyebrow">Atención personalizada</span>
      <h2 class="display display--md cta-band__title" style="margin-top:18px">{title}</h2>
      <p class="cta-band__text">{text}</p>
    </div>
    <div class="cta-band__actions">
      <a class="btn btn--gold" href="contacto.html">Agendar una cita <span class="btn__arrow" aria-hidden="true">→</span></a>
      <a class="btn btn--ghost" href="{wa_link()}" target="_blank" rel="noopener">{WA_ICON} Escribir por WhatsApp</a>
    </div>
  </div>
</section>'''


def facts_section() -> str:
    facts = [
        ("Diagnóstico diferencial",
         "Según la American Dental Association, el 34 % de los pacientes presentan síntomas de Disfunción Temporomandibular y es en el diagnóstico diferencial donde radica el éxito del tratamiento."),
        ("Postura corporal",
         "Todo tipo de tatuajes, cicatrices y piercings alteran la postura corporal."),
        ("Sistema nervioso",
         "La lengua es una zona ampliamente inervada, por lo que es posible atravesar un nervio durante la colocación de un piercing, provocando daños sensoriales según el nervio e incluso una parestesia (adormecimiento)."),
        ("Esmalte y dentina",
         "Una hernía hiatal puede provocar destrucción de esmalte y dentina."),
    ]
    cards = ''.join(
        f'''<article class="fact" data-reveal>
              <span class="fact__tag">¿Sabías que? · {tag}</span>
              <p>{text}</p>
            </article>''' for tag, text in facts
    )
    return f'''
<section class="section section--mist">
  <div class="geo-grid" aria-hidden="true"></div>
  <div class="shell">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Conocimiento clínico</span>
      <h2 class="display display--md">Lo que conviene <em>saber</em></h2>
      <p class="lead">Datos de la práctica clínica que explican por qué el equilibrio del sistema masticatorio y la postura se evalúan de forma integral.</p>
    </div>
    <div class="facts">{cards}</div>
  </div>
</section>'''


def write_page(filename: str, content: str) -> None:
    (ROOT / filename).write_text(content, encoding="utf-8")
    print("Generado:", filename, (ROOT / filename).stat().st_size, "bytes")


# ============================================================================
# PÁGINA 1 — INICIO
# ============================================================================
def build_index() -> None:
    cv_items = [
        "Cirujano dentista egresada de la Universidad Nacional Autónoma de México.",
        "Especialista en Ortodoncia y Ortopedia Maxilar.",
        "Práctica institucional en el Hospital Central Militar.",
        "Diplomado en Endodoncia.",
        "Diplomado en Odontopediatría.",
        "Diplomado en Odontología Neurofocal.",
        "Diplomado en Flores de Bach.",
        "Diplomado en Dolor Craneofacial.",
        "Máster en Orthokinética.",
        "Diplomado en Fisiopatología del Sistema Musculo-Esquelético, Cráneo Mandibular, Cráneo Cervical y Dolor Facial. Dr. Mariano Rocabado, Chile.",
        "Diplomado en Rehabilitación Miofuncional Postural, Método Di Rocca.",
        "Especialista en Postura Corporal.",
        "Especialista en Cadenas Musculares GDS.",
        "Conferencista de congresos académicos avalados por la Universidad Nacional Autónoma de México.",
        "Miembro de la Asociación Dental Mexicana.",
        "Miembro de la Asociación Mexicana de Ortodoncia.",
        "Consulta privada desde 1982.",
    ]
    cv_html = ''.join(f'<li>{item}</li>' for item in cv_items)

    services = [
        ("01", "Equilibrio neuromuscular", "Orthokinética", "orthokinetica.html", "assets/img/Servicios/img-servicio-orthokinetica.jpg",
         "Estabilidad de las articulaciones temporomandibulares para lograr un equilibrio neuromuscular con menor desgaste energético."),
        ("02", "Ortopedia", "Maxilar", "servicios.html#ortopedia-maxilar", "assets/img/Servicios/img-servicio-maxilar.jpg",
         "Intervención oportuna durante el desarrollo de los maxilares en las etapas de crecimiento del niño."),
        ("03", "Ortodoncia", "Contemporánea", "servicios.html#ortodoncia-contemporanea", "assets/img/Servicios/img-servicio-contemporanea.jpg",
         "Ubicación de los dientes naturales en la posición ideal según parámetros de estética dentofacial y de la ATM."),
        ("04", "Salud y", "Estética", "servicios.html#salud-y-estetica", "assets/img/Servicios/img-servicio-estetica.jpg",
         "Diseño de sonrisa que considera posición, tamaño, forma y color de los dientes, encías y labios."),
        ("05", "Postura", "Corporal", "postura.html", "assets/img/Servicios/img-servicio-postura.jpg",
         "Evaluación del equilibrio postural relacionado con el pie, el ojo, el oído interno y el sistema masticatorio."),
        ("06", "Odontología", "Holística", "servicios.html#odontologia-holistica", "assets/img/Servicios/img-servicio-holistica.jpg",
         "Atención biológica al paciente en su totalidad como unidad de cuerpo, mente y alma."),
    ]
    cards_html = ''.join(f'''
        <a class="service-card" href="{href}" data-reveal>
          <div class="service-card__media">
            <img src="{img}" alt="{kicker} {title}" loading="lazy" width="400" height="200">
          </div>
          <div class="service-card__body">
            <span class="service-card__index">{num} / 06</span>
            <span class="service-card__kicker">{kicker}</span>
            <h3 class="service-card__title">{title}</h3>
            <p class="service-card__text">{desc}</p>
            <span class="service-card__link"><span>Explorar</span><span aria-hidden="true">→</span></span>
          </div>
        </a>''' for num, kicker, title, href, img, desc in services)

    body = f'''
<main id="contenido">
  <!-- HERO -->
  <section class="hero">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="geo-arcs" aria-hidden="true"></div>
    <div class="shell hero__inner">
      <div>
        <span class="hero__eyebrow">Odontokinética · Ciudad de México</span>
        <h1 class="hero__title">Una perfecta sonrisa <em>perdura</em> con salud articular</h1>
        <p class="hero__text">Orthokinética, ortodoncia y equilibrio postural bajo una misma filosofía: diagnosticar y tratar al paciente de forma integral, con tecnología de vanguardia y atención personalizada.</p>
        <div class="hero__actions">
          <a class="btn btn--gold" href="contacto.html">Agendar una cita <span class="btn__arrow" aria-hidden="true">→</span></a>
          <a class="btn btn--ghost" href="{wa_link()}" target="_blank" rel="noopener">{WA_ICON} WhatsApp</a>
        </div>
        <div class="hero__signature">
          <span><strong>Dra. Yazmín Vivian Carlos</strong></span>
          <span>Consulta privada desde 1982</span>
          <span>{PHONE_DISPLAY}</span>
        </div>
      </div>
      <div class="hero__visual" data-parallax="0.05">
        <div class="hero__frame">
          <img src="assets/img/header-inicio-02.png" alt="Identidad visual de Orthokinética en Odontokinética" width="900" height="380">
        </div>
        <span class="hero__caption">Orthokinética · Equilibrio neuromuscular y postural</span>
        <div class="hero__badge">
          <img src="assets/img/dra-vivian.jpg" alt="Retrato de la Dra. Yazmín Vivian Carlos" width="250" height="250" loading="eager">
          <span>Dra. Yazmín Vivian Carlos</span>
        </div>
      </div>
    </div>
    <span class="hero__scroll" aria-hidden="true">Descubrir</span>
  </section>

  <!-- PRESENTACIÓN DE ORTHOKINÉTICA -->
  <section class="section section--white">
    <div class="shell editorial" data-reveal>
      <div class="editorial__media" data-parallax="0.04">
        <div class="media-frame">
          <img src="assets/img/Orthokinetica/imagen-header-orthokinetica.png" alt="Orthokinética: diagnóstico de desórdenes temporomandibulares" loading="lazy" width="350" height="400">
        </div>
      </div>
      <div>
        <span class="eyebrow">01 / Nuestra filosofía</span>
        <h2 class="display display--md editorial__title" style="margin-top:18px">La <em>Orthokinética</em> como punto de partida</h2>
        <div class="editorial__body">
          <p>Orthokinética es una filosofía que permite diagnosticar desórdenes temporomandibulares (DTM) empleando tecnología de vanguardia. Si estos no son tratados oportunamente, pueden provocar serios desequilibrios neuromusculares y posturales.</p>
          <p><strong>Ortho</strong> significa correcto, idóneo, adecuado. <strong>Kinesis</strong> significa dinámica, movimiento, fluidez en el accionar: dinámica en la Ortodoncia contemporánea. Es una filosofía porque trata al paciente integralmente, mejorando su calidad de vida.</p>
          <p style="margin-top:24px"><a class="text-link" href="orthokinetica.html">Conocer Orthokinética <span aria-hidden="true">→</span></a></p>
        </div>
      </div>
    </div>
  </section>

  <!-- DOCTORA -->
  <section class="section section--mist">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="shell">
      <div class="section-head" data-reveal>
        <span class="eyebrow">02 / Quiénes somos</span>
        <h2 class="display display--md">Soy la doctora <em>Yazmín Vivian Carlos</em></h2>
        <p class="lead">Somos un equipo de trabajo con espíritu de servicio, donde se brinda atención de calidad y calidez a los pacientes; apoyándonos en el conocimiento y tecnologías dentales de vanguardia en beneficio de nuestra comunidad.</p>
      </div>
      <div class="doctor-grid">
        <div data-reveal="left">
          <div class="doctor-portrait">
            <div class="doctor-portrait__frame">
              <img src="assets/img/dra-vivian.jpg" alt="Dra. Yazmín Vivian Carlos" width="250" height="250" loading="lazy">
            </div>
            <div class="doctor-portrait__badge">Cirujano Dentista · UNAM</div>
          </div>
          <div class="doctor-video">
            <iframe src="https://www.youtube-nocookie.com/embed/ZnPF_5NdjUI" title="Video de presentación de la Dra. Yazmín Vivian Carlos" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
          </div>
        </div>
        <div data-reveal="right">
          <span class="editorial__label">Trayectoria y formación</span>
          <ul class="cv-list">{cv_html}</ul>
        </div>
      </div>
    </div>
  </section>

  <!-- FILOSOFÍA: MISIÓN, VISIÓN, VALORES -->
  <section class="section section--white">
    <div class="shell">
      <div class="section-head" data-reveal>
        <span class="eyebrow">03 / Filosofía de trabajo</span>
        <h2 class="display display--md">Compromiso con la <em>salud integral</em></h2>
      </div>
      <div class="values-grid">
        <article class="value-card" data-reveal>
          <span class="value-card__num">01</span>
          <h3>Misión</h3>
          <p>Somos un equipo de trabajo con espíritu de servicio, donde se brinda atención de calidad y calidez a los pacientes; apoyándonos en el conocimiento y tecnologías dentales de vanguardia en beneficio de nuestra comunidad.</p>
        </article>
        <article class="value-card" data-reveal>
          <span class="value-card__num">02</span>
          <h3>Visión</h3>
          <p>Evolucionar de ser una confiable clínica dental a un respetado y confiable Centro Integral para la Salud, mejorando continuamente para satisfacer las necesidades y expectativas de nuestros pacientes.</p>
        </article>
        <article class="value-card" data-reveal>
          <span class="value-card__num">03</span>
          <h3>Valores</h3>
          <p>Compromiso responsable con nuestros pacientes, actuando honestamente y ofreciendo servicios de manera integral.</p>
        </article>
      </div>
    </div>
  </section>

  <!-- SERVICIOS DESTACADOS -->
  <section class="section section--mist">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="shell">
      <div class="section-head" data-reveal>
        <span class="eyebrow">04 / Especialidades</span>
        <h2 class="display display--md">Servicios para tu <em>salud bucal</em> y corporal</h2>
        <p class="lead">Cada tratamiento se diseña de manera personalizada, considerando la estabilidad de las articulaciones, la oclusión y el equilibrio postural.</p>
      </div>
      <div class="card-grid card-grid--3">{cards_html}</div>
      <div style="margin-top:38px;text-align:center" data-reveal>
        <a class="btn btn--outline" href="servicios.html">Ver todos los servicios <span class="btn__arrow" aria-hidden="true">→</span></a>
      </div>
    </div>
  </section>

  <!-- SALUD ARTICULAR Y EQUILIBRIO CORPORAL -->
  <section class="section section--navy">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="geo-arcs" aria-hidden="true"></div>
    <div class="shell">
      <div class="section-head" data-reveal>
        <span class="eyebrow">05 / Salud articular y equilibrio corporal</span>
        <h2 class="display display--md">Todo está <em>conectado</em></h2>
        <p class="lead">La postura estática se relaciona con el ojo, el pie y el sistema masticatorio. Cuando la mandíbula y las articulaciones temporomandibulares pierden su equilibrio, el sistema tónico postural puede responder con contracturas, bloqueos y alteraciones a distancia.</p>
      </div>
      <div class="card-grid card-grid--2">
        <article class="fact" style="background:rgba(255,255,255,.06);border-color:rgba(220,238,255,.2);color:#D2E3F4" data-reveal>
          <span class="fact__tag">Articulación temporomandibular</span>
          <p>Orthokinética equilibra primero las articulaciones temporomandibulares a través de la Férula Orthokinética, antes de buscar una oclusión ideal con Ortodoncia, Prótesis fija, Prótesis removible, Implantes o Dentaduras. Cada tratamiento es personalizado.</p>
        </article>
        <article class="fact" style="background:rgba(255,255,255,.06);border-color:rgba(220,238,255,.2);color:#D2E3F4" data-reveal>
          <span class="fact__tag">Posturología</span>
          <p>La Posturología estudia y mide el equilibrio estático-postural del cuerpo, relacionando el ojo, la boca y el pie para verificar si están en equilibrio entre sí y corregir los factores que alteran el sistema tónico postural.</p>
        </article>
      </div>
      <div style="margin-top:40px;display:flex;flex-wrap:wrap;gap:14px" data-reveal>
        <a class="btn btn--gold" href="orthokinetica.html">Explorar Orthokinética <span class="btn__arrow" aria-hidden="true">→</span></a>
        <a class="btn btn--ghost" href="postura.html">Explorar Postura <span class="btn__arrow" aria-hidden="true">→</span></a>
      </div>
    </div>
  </section>

  {facts_section()}

  <!-- CONFIANZA PROFESIONAL -->
  <section class="trust-strip">
    <div class="shell trust-strip__inner" data-reveal>
      <div class="trust-item">
        <span class="trust-item__value">Desde 1982</span>
        <span class="trust-item__label">Consulta privada</span>
      </div>
      <div class="trust-item">
        <span class="trust-item__value">UNAM</span>
        <span class="trust-item__label">Formación y aval institucional</span>
      </div>
      <div class="trust-item">
        <span class="trust-item__value">Atención integral</span>
        <span class="trust-item__label">Articulación, oclusión y postura</span>
      </div>
      <div class="trust-item">
        <div class="trust-unam">
          <img src="assets/img/logo-unam-footer.png" alt="Escudo de la UNAM" width="40" height="40" loading="lazy">
          <span>Avalado por la UNAM</span>
        </div>
        <a class="text-link" href="contacto.html" style="margin-top:8px">Agendar cita <span aria-hidden="true">→</span></a>
      </div>
    </div>
  </section>

  {cta_band('Tu salud articular merece una evaluación integral', 'Escríbenos o llámanos para solicitar una cita. Horario de consulta: lunes a viernes, 9:00 a 14:00 y 16:00 a 19:00 hrs.; sábados, 9:00 a 14:00 hrs. Previa cita.')}
</main>'''

    write_page("index.html", head("Odontokinética | Dra. Yazmín Vivian Carlos",
                                  "Especialistas en Orthokinética, ortodoncia y equilibrio postural. Consulta privada de la Dra. Yazmín Vivian Carlos en la Ciudad de México.",
                                  "index.html") + header("index.html") + body + footer())


# ============================================================================
# PÁGINA 2 — ORTHOKINÉTICA
# ============================================================================
def build_orthokinetica() -> None:
    symptoms_a = [
        "Dolores de cabeza y cuello", "Migrañas",
        "Dolor de espalda (lumbalgia, ciática, cervicalgia)",
        "Dolor o cansancio al masticar", "Ruidos articulares",
        "Dolor de oído", "Zumbidos", "Mareos",
        "Pérdida de equilibrio", "Sensibilidad en el cuero cabelludo",
        "Tinnitus", "Sordera", "Vértigo",
    ]
    symptoms_b = [
        "Dolor ocular", "Visión borrosa", "Dolor de garganta",
        "Dificultad al deglutir", "Dolor de brazos",
        "Entumecimiento de los dedos de la mano", "Pérdida de fuerza",
        "Dolor de músculos pectorales", "Dolor de rodillas y pies",
        "Trastornos del sueño", "Fatiga crónica",
        "Confusión mental y falta de retención", "Fibromialgia",
    ]
    sym_a = ''.join(f'<li>{s}</li>' for s in symptoms_a)
    sym_b = ''.join(f'<li>{s}</li>' for s in symptoms_b)

    body = f'''
<main id="contenido">
  <section class="page-hero">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="geo-arcs" aria-hidden="true"></div>
    <div class="shell page-hero__grid">
      <div>
        <span class="hero__eyebrow">Especialidad · Orthokinética</span>
        <h1 class="page-hero__title">Equilibrio <em>neuromuscular</em></h1>
        <p class="page-hero__text">Orthokinética es una filosofía que permite diagnosticar desórdenes temporomandibulares (DTM) empleando tecnología de vanguardia. Si estos no son tratados oportunamente, pueden provocar serios desequilibrios neuromusculares y posturales.</p>
        <blockquote class="page-hero__quote">«Una perfecta sonrisa perdura con salud articular»</blockquote>
      </div>
      <div class="page-hero__visual">
        <img src="assets/img/Orthokinetica/imagen-header-orthokinetica.png" alt="Orthokinética en Odontokinética" width="350" height="400">
      </div>
    </div>
    <span class="page-hero__index" aria-hidden="true">01</span>
  </section>

  <!-- QUÉ SIGNIFICA -->
  <section class="section section--white">
    <div class="shell editorial editorial--reverse" data-reveal>
      <div>
        <span class="eyebrow">Filosofía y significado</span>
        <h2 class="display display--md editorial__title" style="margin-top:18px">El nombre de una <em>forma de trabajar</em></h2>
        <div class="editorial__body">
          <p><strong>Ortho</strong> significa correcto, idóneo, adecuado.</p>
          <p><strong>Kinesis</strong> significa dinámica, movimiento, fluidez en el accionar: dinámica en la Ortodoncia contemporánea.</p>
          <p><strong>¿Por qué es una filosofía?</strong> Porque trata al paciente integralmente, mejorando su calidad de vida.</p>
        </div>
      </div>
      <div class="editorial__media">
        <div class="media-frame">
          <img src="assets/img/Orthokinetica/orthokinetica.jpg" alt="Orthokinética: filosofía de diagnóstico y tratamiento integral" loading="lazy" width="250" height="250">
        </div>
      </div>
    </div>
  </section>

  <!-- DTM Y SÍNTOMAS -->
  <section class="section section--mist">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="shell">
      <div class="section-head" data-reveal>
        <span class="eyebrow">Disfunciones temporomandibulares · DTM</span>
        <h2 class="display display--md">Cuando la articulación <em>se desequilibra</em></h2>
        <p class="lead">Orthokinética permite diagnosticar desórdenes temporomandibulares con tecnología de vanguardia. Estos, si no se tratan oportunamente, pueden provocar serios desequilibrios neuromusculares y posturales. Algunos de los síntomas son:</p>
      </div>
      <ul class="symptom-columns" data-reveal>
        {sym_a}
        {sym_b}
      </ul>
      <div class="gallery-grid">
        <figure data-reveal><img src="assets/img/Orthokinetica/sintomas1.jpg" alt="Síntomas asociados a disfunción temporomandibular" loading="lazy" width="300" height="200"></figure>
        <figure data-reveal><img src="assets/img/Orthokinetica/sintomas2.jpg" alt="Síntomas asociados a disfunción temporomandibular" loading="lazy" width="300" height="200"></figure>
        <figure data-reveal><img src="assets/img/Orthokinetica/sintomas3.jpg" alt="Síntomas asociados a disfunción temporomandibular" loading="lazy" width="300" height="200"></figure>
        <figure data-reveal><img src="assets/img/Orthokinetica/sintomas4.jpg" alt="Síntomas asociados a disfunción temporomandibular" loading="lazy" width="300" height="200"></figure>
      </div>
    </div>
  </section>

  <!-- TRATAMIENTO -->
  <section class="section section--white">
    <div class="shell section-head" style="margin-bottom:0" data-reveal>
      <span class="eyebrow">En qué consiste el tratamiento</span>
      <h2 class="display display--md">Primero la <em>articulación</em>, después la oclusión</h2>
      <p class="lead">Orthokinética primero equilibra las articulaciones temporomandibulares (ATM) a través de la <strong>Férula Orthokinética</strong>, eliminando la sintomatología de forma inmediata. Después de manejar la alteración cráneo-mandibular del paciente se buscará una oclusión ideal, ya sea con Ortodoncia, Prótesis fija, Prótesis removible, Implantes o Dentaduras. Cada tratamiento es personalizado.</p>
      <p class="lead" style="margin-top:20px">El Dr. Diego Tatis, autor de la filosofía y gran investigador de origen colombiano, ha unido los más avanzados métodos de diagnóstico, procedimientos clínicos y los productos más modernos de la tecnología en Ortodoncia contemporánea a un concepto estratégico: <strong>«La excelencia integral»</strong>, disminuyendo el costo biológico, el tiempo de sillón y el tiempo general de tratamiento. De esta manera se obtienen dientes estéticos y articulaciones saludables, logrando salud integral.</p>
    </div>
  </section>

  <!-- FÉRULA ORTHOKINÉTICA -->
  <section class="section section--navy">
    <div class="geo-arcs" aria-hidden="true"></div>
    <div class="shell">
      <div class="quote-band" data-reveal>
        <div class="geo-arcs" aria-hidden="true"></div>
        <div class="quote-band__inner">
          <span class="eyebrow">Aparato intraoral removible</span>
          <blockquote style="margin-top:20px">La Férula Orthokinética</blockquote>
          <p style="margin-top:22px;color:#D6E8FA;max-width:70ch">Aparato intraoral removible de acrílico que permite un balance neuromuscular al descomprimir los cóndilos, eliminando el dolor de músculos de cabeza y cuello de forma inmediata; remodela y desinflama la articulación (ATM) y reposiciona la mandíbula.</p>
        </div>
      </div>
      <div style="max-width:860px;margin-top:44px" data-reveal>
        <p style="color:#D2E3F4">Su elaboración comienza con un examen clínico para determinar si el paciente es candidato al tratamiento. Le siguen estudios radiológicos que confirman la disfunción; finalmente, con apoyo de softwares que arrojan mediciones exactas y personalizadas (<strong style="color:#fff">C.P.I. Orthokinético</strong>), se diseña la férula.</p>
      </div>
    </div>
  </section>

  <!-- NIÑOS -->
  <section class="section section--white">
    <div class="shell editorial" data-reveal>
      <div class="editorial__media">
        <div class="media-frame">
          <img src="assets/img/Orthokinetica/nino.jpg" alt="Orthokinética en niños" loading="lazy" width="250" height="250">
        </div>
      </div>
      <div>
        <span class="eyebrow">Orthokinética · Niños</span>
        <h2 class="display display--md editorial__title" style="margin-top:18px">Aprovechar el <em>potencial de crecimiento</em></h2>
        <div class="editorial__body">
          <p>El mal desempeño de las funciones vitales como la respiración, la deglución y el patrón masticatorio detiene el crecimiento y desarrollo de los niños; es importante prevenirlo hasta los 13 o 14 años de edad. En este periodo la corrección se realiza con Ortopedia, ya que el niño cuenta con potenciales de crecimiento, adaptación y corrección que Orthokinética aprovecha de forma muy sencilla.</p>
          <p>Así se previenen dolores de oído y respiraciones orales que, al no oxigenar correctamente el cerebro, pueden limitar el rendimiento escolar, el crecimiento y el descanso. Esto conlleva a una asimetría facial, en la que el paciente busca compensar su equilibrio adoptando posiciones posturales incorrectas.</p>
          <p>Orthokinética en niños utiliza el sistema trainer, que contribuye a eliminar los hábitos miofuncionales, la deglución atípica, los problemas de fonación y a corregir la posición mandibular y de la espina dorsal. La posición mandibular incorrecta y la mala postura corporal tienen causas comunes: en quienes respiran por la boca y presentan interposición lingual, la cabeza se ubica en posición adelantada y aparecen problemas craneofaciales y posturales, como hiperlordosis y escoliosis.</p>
          <p>La segunda fase, correctiva, se realiza cuando el adolescente cuenta con toda la dentadura permanente, mediante la Ortodoncia orthokinética desde un punto de vista integral, tomando en cuenta la estabilidad de las articulaciones para evitar que el tratamiento recidive.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ADULTOS -->
  <section class="section section--mist">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="shell editorial editorial--reverse" data-reveal>
      <div>
        <span class="eyebrow">Orthokinética · Adultos</span>
        <h2 class="display display--md editorial__title" style="margin-top:18px">Recuperar y mantener la <em>salud articular</em></h2>
        <div class="editorial__body">
          <p>Todos los adultos pueden beneficiarse de los tratamientos personalizados que ofrece Orthokinética, una filosofía que contribuye a la recuperación y mantenimiento de la salud articular.</p>
          <p>Cuando el paciente tiene alteración en el equilibrio postural y en la ATM puede presentar: dolores musculares de cabeza y cuello, migrañas, dolor de ojos y visión borrosa, dolor de oídos, zumbido, vértigos, pérdida de equilibrio y cambios en la audición, problemas al deglutir y al hablar, dificultad para abrir y cerrar la boca, dolor y entumecimiento del brazo y dedos de la mano (túnel del carpo), dolor de espalda (lumbalgias, ciáticas y cervicalgia), rodillas, pies y dificultad en la marcha.</p>
          <p>Para el tratamiento eficaz e inmediato de los problemas en adultos empleamos la Férula Orthokinética, equilibrando las articulaciones temporomandibulares y logrando un efecto neuromuscular que minimiza el dolor de inmediato. Después de manejar la alteración craneomandibular y de que la sintomatología haya desaparecido favorablemente, se busca una oclusión ideal.</p>
        </div>
      </div>
      <div class="editorial__media">
        <div class="media-frame">
          <img src="assets/img/Orthokinetica/adulto.jpg" alt="Orthokinética en adultos" loading="lazy" width="250" height="250">
        </div>
      </div>
    </div>
  </section>

  {cta_band('Evaluemos tu articulación y tu equilibrio', 'La Orthokinética se aplica tanto en niños como en adultos. Solicita una cita para una valoración personalizada.')}
</main>'''

    write_page("orthokinetica.html", head("Orthokinética | Odontokinética | Dra. Yazmín Vivian Carlos",
                                          "Orthokinética: diagnóstico de desórdenes temporomandibulares, Férula Orthokinética y tratamientos en niños y adultos.",
                                          "orthokinetica.html") + header("orthokinetica.html") + body + footer())


# ============================================================================
# PÁGINA 3 — POSTURA
# ============================================================================
def build_postura() -> None:
    manifestations = [
        "Cefaleas y migrañas", "Dolores de espalda",
        "Dolores de las extremidades superiores", "Ciáticas",
        "Vértigos", "Acúfenos", "Artralgias",
        "Mialgias como la fibromialgia",
    ]
    man_html = ''.join(f'<li>{m}</li>' for m in manifestations)

    body = f'''
<main id="contenido">
  <section class="page-hero">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="geo-arcs" aria-hidden="true"></div>
    <div class="shell page-hero__grid">
      <div>
        <span class="hero__eyebrow">Especialidad · Posturología</span>
        <h1 class="page-hero__title">Postura y <em>equilibrio</em></h1>
        <p class="page-hero__text">La Posturología es la ciencia que estudia y mide el equilibrio estático-postural de nuestro cuerpo. Lo relaciona con el ojo, la boca y el pie para verificar si están en equilibrio entre sí; en caso de constatarse alguna alteración, analiza qué ha provocado esta en el Sistema Tónico Postural y corrige cada uno de los factores patológicos.</p>
      </div>
      <div class="page-hero__visual">
        <img src="assets/img/Postura/imagen-header-postura.png" alt="Diagrama postural de Posturología" width="350" height="400">
      </div>
    </div>
    <span class="page-hero__index" aria-hidden="true">02</span>
  </section>

  <!-- OJO · BOCA · PIE -->
  <section class="section section--white">
    <div class="shell">
      <div class="section-head" data-reveal>
        <span class="eyebrow">Receptores principales</span>
        <h2 class="display display--md">Ojo, boca y <em>pie</em></h2>
        <p class="lead">En postura estática se estudian los receptores principales: el ojo, el pie y el sistema masticatorio. Aunque este último no es un receptor propiamente dicho, juega un rol importante en la alteración de la postura.</p>
      </div>
      <div class="posture-diagram" data-reveal>
        <div class="geo-arcs" aria-hidden="true"></div>
        <h3 class="posture-diagram__title">Triángulo del equilibrio postural</h3>
        <p class="posture-diagram__sub">Esquema de los tres sistemas evaluados según la Posturología, en relación con el Sistema Tónico Postural.</p>
        <div class="posture-diagram__nodes">
          <div class="node">
            <div class="node__dot">01</div>
            <h3>Ojo</h3>
            <p>Refracción o visión, y movilidad ocular o convergencia.</p>
          </div>
          <div class="node">
            <div class="node__dot">02</div>
            <h3>Boca</h3>
            <p>Posición mandibular con respecto al cráneo y al cuerpo; sistema masticatorio.</p>
          </div>
          <div class="node">
            <div class="node__dot">03</div>
            <h3>Pie</h3>
            <p>Distribución de las cargas posturales: problemas adaptativos y anatómicos.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ENFOQUE TERAPÉUTICO -->
  <section class="section section--mist">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="shell editorial" data-reveal>
      <div class="editorial__media">
        <div class="media-frame">
          <img src="assets/img/Postura/posturainicio.jpg" alt="Evaluación de la postura corporal" loading="lazy" width="250" height="250">
        </div>
      </div>
      <div>
        <span class="eyebrow">Enfoque terapéutico</span>
        <h2 class="display display--md editorial__title" style="margin-top:18px">Prevención y <em>tratamiento</em></h2>
        <div class="editorial__body">
          <p>Desde el punto de vista terapéutico, la Posturología es un sistema preventivo y curativo de las manifestaciones más frecuentes de las alteraciones posturales:</p>
          <ul>{man_html}</ul>
        </div>
      </div>
    </div>
  </section>

  <!-- QUÉ ES LA POSTUROLOGÍA -->
  <section class="section section--white">
    <div class="shell">
      <div class="section-head" data-reveal>
        <span class="eyebrow">Análisis de los receptores</span>
        <h2 class="display display--md">Cómo se relacionan los <em>sistemas</em></h2>
      </div>
      <div class="editorial__body" style="max-width:920px" data-reveal>
        <p>Con respecto al <strong>receptor ocular</strong>, se estudia la refracción o visión y la movilidad ocular o convergencia. Cuando se pierde la coordinación de la convergencia o se altera la refracción, la cabeza adopta posiciones viciadas que hacen que las cadenas musculares superiores trabajen mal, provocando bloqueos cráneo-cervicales. Sus síntomas más evidentes son: cefalea, vértigos, hormigueos en las manos, contracturas en los músculos del hombro, fatiga y pérdida de fuerza, entre otros.</p>
        <p>En cuanto al <strong>receptor podálico</strong>, lo que se altera es la distribución de las cargas posturales; por ello se debe hablar de problemas adaptativos y de problemas anatómicos.</p>
        <p>En relación con el <strong>sistema masticatorio</strong>, se estudia la posición mandibular con respecto al cráneo y al cuerpo. La mandíbula está articulada al cráneo por las articulaciones temporomandibulares, bilaterales y sincronizadas, lo que funcionalmente las distingue de las demás articulaciones del cuerpo. Estas soportan la tracción, pero no la compresión; cuando cambian de posición, el Sistema Nervioso Central lo evidencia y su única defensa es el bruxismo (apretar los dientes de forma involuntaria), normalmente durante el sueño. Esto genera contracciones musculares cráneo-cervicales, bloqueos de las vértebras cervicales y de las suturas craneanas, pérdida de la convergencia y, como consecuencia, pérdida del equilibrio de las cadenas musculares.</p>
      </div>
      <figure style="margin:48px auto 0;max-width:760px;border:1px solid var(--silver);padding:10px;background:var(--white)" data-reveal>
        <img src="assets/img/Postura/posturageneral.jpg" alt="Representación general de la postura corporal" loading="lazy" width="600" height="200" style="width:100%">
      </figure>
    </div>
  </section>

  <!-- BIOQUÍMICA -->
  <section class="section section--mist">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="shell editorial editorial--reverse" data-reveal>
      <div>
        <span class="eyebrow">Factores que influyen</span>
        <h2 class="display display--md editorial__title" style="margin-top:18px">Bioquímica del <em>organismo</em></h2>
        <div class="editorial__body">
          <p>Otra de las cosas que estudia la Posturología es la bioquímica del organismo, dado que sus alteraciones (toxinas, carencias de nutrientes, intolerancias alimenticias, entre otras) pueden crear también contracturas musculares que alteran la postura del cuerpo.</p>
          <p>También la psique y su interacción con todo el organismo a través del sistema neurovegetativo influyen en un buen equilibrio general y, por ende, postural.</p>
        </div>
      </div>
      <div class="editorial__media">
        <div class="media-frame">
          <img src="assets/img/Postura/postura1.jpg" alt="Bioquímica del organismo y postura" loading="lazy" width="250" height="250">
        </div>
      </div>
    </div>
  </section>

  <!-- PLATAFORMA DE LIZARD -->
  <section class="section section--white">
    <div class="shell editorial" data-reveal>
      <div class="editorial__media">
        <div class="media-frame">
          <img src="assets/img/Postura/lizard.jpg" alt="Plataforma de Lizard para posturometría" loading="lazy" width="250" height="250">
        </div>
      </div>
      <div>
        <span class="eyebrow">Diagnóstico clínico e instrumental</span>
        <h2 class="display display--md editorial__title" style="margin-top:18px">Plataforma de <em>Lizard</em></h2>
        <div class="editorial__body">
          <p>En la alteración de la postura intervienen diferentes factores, por lo que debe ser tratada desde varias disciplinas que coordinen el diagnóstico y el lenguaje terapéutico. El diagnóstico se realiza de forma clínica e instrumental.</p>
          <blockquote style="margin-top:18px;padding-left:20px;border-left:2px solid var(--champagne);font-family:var(--font-display);font-style:italic;font-size:1.45rem;line-height:1.4;color:var(--navy)">Con la posturometría podemos evidenciar las alteraciones de los receptores posturales principales (ojo, pie) y también del sistema masticatorio, así como medir las adaptaciones o falta de adaptación del Sistema Tónico Postural.</blockquote>
        </div>
      </div>
    </div>
  </section>

  {cta_band('Conoce tu equilibrio postural', 'Solicita una valoración postural en Odontokinética. Atención personalizada con previa cita.')}
</main>'''

    write_page("postura.html", head("Postura y Posturología | Odontokinética | Dra. Yazmín Vivian Carlos",
                                    "Posturología: equilibrio estático-postural, relación entre ojo, boca y pie, plataforma de Lizard y enfoque terapéutico.",
                                    "postura.html") + header("postura.html") + body + footer())


# ============================================================================
# PÁGINA 4 — SERVICIOS
# ============================================================================
def build_servicios() -> None:
    services = [
        ("01", "equilibrio-neuromuscular", "Equilibrio Neuromuscular", "Orthokinética",
         "assets/img/Servicios/img-servicio-orthokinetica.jpg",
         "Novedosa filosofía dirigida a mejorar la calidad de vida del paciente de forma integral, mediante la estabilidad de las articulaciones temporomandibulares (ATM), logrando así un equilibrio neuromuscular con menor desgaste energético.",
         "orthokinetica.html", "Más información", True),
        ("02", "ortopedia-maxilar", "Ortopedia", "Maxilar",
         "assets/img/Servicios/img-servicio-maxilar.jpg",
         "Es la intervención oportuna durante el desarrollo de los maxilares en etapas de crecimiento del niño. Durante esta etapa se adquieren malos hábitos que alteran el desarrollo facial, produciendo deformaciones dento-esqueléticas y, por ende, un crecimiento deficiente que repercute en todas las áreas del ser, incluyendo el emocional.",
         "contacto.html#formulario", "Contáctanos", False),
        ("03", "ortodoncia-contemporanea", "Ortodoncia", "Contemporánea",
         "assets/img/Servicios/img-servicio-contemporanea.jpg",
         "A través de la ortodoncia, los dientes naturales se ubican en la posición ideal de acuerdo con parámetros de estética dentofacial personalizados para cada paciente y su articulación temporomandibular (ATM), permitiendo los movimientos mandibulares así como hablar, masticar y deglutir. Como resultado, el tratamiento se efectúa en un menor tiempo.",
         "contacto.html#formulario", "Contáctanos", False),
        ("04", "salud-y-estetica", "Salud y", "Estética",
         "assets/img/Servicios/img-servicio-estetica.jpg",
         "Diseñar una sonrisa es un tratamiento que se utiliza para modificar la posición, el tamaño, la forma y el color de los dientes. Para lograr la belleza del rostro se deben considerar las encías y los labios. «La sonrisa es la luz de nuestro rostro, lo que nos abre muchas puertas, genera aptitudes positivas y nos alisa el camino para llegar a los demás».",
         "contacto.html#formulario", "Contáctanos", False),
        ("05", "postura-corporal", "Postura", "Corporal",
         "assets/img/Servicios/img-servicio-postura.jpg",
         "El control de la postura de nuestro cuerpo no depende exclusivamente de los músculos, ni del sistema neurovegetativo que los regula, ni tampoco del estado de la columna vertebral. Existen otros sistemas que controlan a distancia el equilibrio postural, como el pie, el ojo y el oído interno, fundamentalmente. Además, la boca, sin ser un controlador de la postura, puede llegar a perturbarla en caso de tener problemas de oclusión.",
         "postura.html", "Más información", True),
        ("06", "odontologia-holistica", "Odontología", "Holística",
         "assets/img/Servicios/img-servicio-holistica.jpg",
         "Tratar biológicamente no solo significa actuar sobre el órgano enfermo, sino tratar al paciente en su totalidad como unidad de cuerpo, mente y alma. Esto permite testear en el paciente los planos estructural, químico, psíquico y energético, identificando los bloqueos que en ellos se están produciendo para poder corregirlos con el tratamiento adecuado.",
         "contacto.html#formulario", "Contáctanos", False),
    ]
    rows = ''
    for num, anchor, kicker, title, img, desc, href, cta, info in services:
        reverse = ' service-row--reverse' if int(num) % 2 == 0 else ''
        btn_class = 'btn--outline' if info else 'btn--primary'
        rows += f'''
        <article class="service-row{reverse}" id="{anchor}" data-reveal>
          <div class="service-row__media">
            <img src="{img}" alt="{kicker} {title}" loading="lazy" width="400" height="200">
          </div>
          <div>
            <span class="service-row__num">{num}</span>
            <div class="service-row__kicker">{kicker}</div>
            <h2 class="service-row__title">{title}</h2>
            <p class="service-row__text">{desc}</p>
            <div class="service-row__actions">
              <a class="btn btn--sm {btn_class}" href="{href}">{cta} <span class="btn__arrow" aria-hidden="true">→</span></a>
              <a class="btn btn--sm btn--ghost" style="color:var(--navy);border-color:rgba(16,44,80,.25)" href="{wa_link('Hola, me gustaría recibir información sobre ' + kicker + ' ' + title + '.')}" target="_blank" rel="noopener">{WA_ICON} Consultar</a>
            </div>
          </div>
        </article>'''

    body = f'''
<main id="contenido">
  <section class="page-hero page-hero--simple">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="geo-arcs" aria-hidden="true"></div>
    <div class="shell page-hero__grid">
      <div>
        <span class="hero__eyebrow">Especialidades · Odontokinética</span>
        <h1 class="page-hero__title">Servicios <em>integrales</em></h1>
        <p class="page-hero__text">Seis áreas de atención que confluyen en una misma visión: estabilidad articular, estética dentofacial y equilibrio postural, con tratamientos personalizados para cada paciente.</p>
      </div>
    </div>
    <span class="page-hero__index" aria-hidden="true">03</span>
  </section>

  <section class="section section--white">
    <div class="shell">{rows}</div>
  </section>

  {cta_band('Hablemos del tratamiento que necesitas', 'Cada caso se evalúa de manera individual. Contáctanos por teléfono, correo o WhatsApp para agendar tu cita.')}
</main>'''

    write_page("servicios.html", head("Servicios | Odontokinética | Dra. Yazmín Vivian Carlos",
                                      "Equilibrio neuromuscular, Ortopedia Maxilar, Ortodoncia Contemporánea, Salud y Estética, Postura Corporal y Odontología Holística.",
                                      "servicios.html") + header("servicios.html") + body + footer())


# ============================================================================
# PÁGINA 5 — CONTACTO
# ============================================================================
def build_contacto() -> None:
    body = f'''
<main id="contenido">
  <section class="page-hero page-hero--simple">
    <div class="geo-grid" aria-hidden="true"></div>
    <div class="geo-arcs" aria-hidden="true"></div>
    <div class="shell page-hero__grid">
      <div>
        <span class="hero__eyebrow">Ubicación y agenda</span>
        <h1 class="page-hero__title">Estamos para <em>atenderte</em></h1>
        <p class="page-hero__text">{ADDRESS}</p>
      </div>
    </div>
    <span class="page-hero__index" aria-hidden="true">04</span>
  </section>

  <section class="section section--white">
    <div class="shell contact-layout">
      <div data-reveal="left">
        <span class="eyebrow">Datos de contacto</span>
        <h2 class="display display--sm" style="margin-top:16px">Agenda tu <em>cita</em></h2>
        <div class="contact-info" style="margin-top:34px">
          <div class="contact-block">
            <div class="contact-block__label">Dirección</div>
            <div class="contact-block__value" style="font-size:1.25rem">{ADDRESS}</div>
          </div>
          <div class="contact-block">
            <div class="contact-block__label">Teléfono de oficina</div>
            <div class="contact-block__value"><a href="{PHONE_HREF}">{PHONE_DISPLAY}</a></div>
          </div>
          <div class="contact-block">
            <div class="contact-block__label">WhatsApp</div>
            <div class="contact-block__value"><a href="{wa_link()}" target="_blank" rel="noopener">+52 55-6110-3410</a></div>
          </div>
          <div class="contact-block">
            <div class="contact-block__label">Correo electrónico</div>
            <div class="contact-block__value" style="font-size:1.3rem"><a href="{MAIL}">{EMAIL}</a></div>
          </div>
        </div>

        <div class="hours-card">
          <h3>Horario de consulta</h3>
          <p style="font-size:13px;color:var(--clinical);margin-top:4px;letter-spacing:.08em;text-transform:uppercase">Previa cita</p>
          <ul>
            <li><span>Lunes a viernes (mañana)</span><strong>9:00 a 14:00 hrs.</strong></li>
            <li><span>Lunes a viernes (tarde)</span><strong>16:00 a 19:00 hrs.</strong></li>
            <li><span>Sábados</span><strong>9:00 a 14:00 hrs.</strong></li>
          </ul>
        </div>

        <a class="btn btn--primary" style="margin-top:24px;width:100%" href="{wa_link()}" target="_blank" rel="noopener">
          {WA_ICON} Escribir por WhatsApp <span class="btn__arrow" aria-hidden="true">→</span>
        </a>

        <div class="map-wrap" data-reveal>
          <iframe src="{MAP_EMBED}" title="Mapa de ubicación de Odontokinética en Río Mixcoac, Actipan del Valle, Ciudad de México" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
        </div>
        <a class="map-wrap__link" href="{MAP_LINK}" target="_blank" rel="noopener">Abrir indicaciones en Google Maps <span aria-hidden="true">→</span></a>
      </div>

      <div data-reveal="right">
        <div class="form-card" id="formulario">
          <span class="eyebrow">Escríbenos</span>
          <h2 class="display display--sm" style="margin-top:16px">¿Tienes dudas o <em>comentarios</em>?</h2>
          <p class="lead" style="margin-top:14px;font-size:15px">Completa el formulario y te responderemos en breve. Al enviarlo podrás hacer llegar tu mensaje directamente por correo electrónico o por WhatsApp.</p>

          <form id="contact-form" class="form-grid" novalidate style="margin-top:32px">
            <div class="field">
              <label for="nombre">Nombre *</label>
              <input id="nombre" name="nombre" type="text" autocomplete="name" placeholder="Ingresa tu nombre" required aria-describedby="err-nombre">
              <span class="field__error" id="err-nombre" role="alert"></span>
            </div>
            <div class="form-row">
              <div class="field">
                <label for="telefono">Teléfono *</label>
                <input id="telefono" name="telefono" type="tel" autocomplete="tel" placeholder="(55)..." required aria-describedby="err-telefono">
                <span class="field__error" id="err-telefono" role="alert"></span>
              </div>
              <div class="field">
                <label for="correo">Correo *</label>
                <input id="correo" name="correo" type="email" autocomplete="email" placeholder="micorreo@..." required aria-describedby="err-correo">
                <span class="field__error" id="err-correo" role="alert"></span>
              </div>
              <div class="field">
                <label for="servicio">¿En qué te podemos ayudar? *</label>
                <select id="servicio" name="servicio" required aria-describedby="err-servicio">
                  <option value="">Selecciona</option>
                  <option value="Dudas y/o comentarios">Dudas y/o comentarios</option>
                  <option value="Generar cita">Generar cita</option>
                </select>
                <span class="field__error" id="err-servicio" role="alert"></span>
              </div>
            </div>
            <div class="field">
              <label for="comentarios">Comentarios *</label>
              <textarea id="comentarios" name="comentarios" placeholder="Cuéntanos brevemente cómo podemos ayudarte" required aria-describedby="err-comentarios"></textarea>
              <span class="field__error" id="err-comentarios" role="alert"></span>
            </div>
            <div>
              <button class="btn btn--primary" type="submit">Enviar mensaje a Odontokinética <span class="btn__arrow" aria-hidden="true">→</span></button>
              <p class="form-note">* Campos obligatorios. Tu mensaje se abre en tu aplicación de correo o WhatsApp, sin almacenarse en terceros.</p>
            </div>
          </form>

          <div class="form-result" id="form-result" role="status" aria-live="polite">
            <h3>Tu mensaje está listo</h3>
            <p>Elige cómo deseas enviarlo. Si tu navegador bloquea la apertura del correo, puedes enviarlo directamente por WhatsApp.</p>
            <div class="form-result__actions">
              <button class="btn btn--primary btn--sm" type="button" id="form-mail-btn">Abrir en correo</button>
              <a class="btn btn--gold btn--sm" id="form-wa-btn" href="{wa_link()}" target="_blank" rel="noopener">{WA_ICON} Enviar por WhatsApp</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  {cta_band('Prefieres hablar con nosotros', 'Llámanos al {phone} o escríbenos por WhatsApp al +52 55-6110-3410.'.format(phone=PHONE_DISPLAY))}
</main>'''

    write_page("contacto.html", head("Contacto | Odontokinética | Dra. Yazmín Vivian Carlos",
                                     "Dirección, teléfono 55-5534-0400, WhatsApp +52 55-6110-3410, correo, mapa y horarios de consulta de Odontokinética en Ciudad de México.",
                                     "contacto.html") + header("contacto.html") + body + footer())


# ============================================================================
# 404 (redirección de rutas antiguas .php en GitHub Pages)
# ============================================================================
def build_404() -> None:
    aliases = {
        "index.php": "index.html",
        "orthokinetica.php": "orthokinetica.html",
        "postura.php": "postura.html",
        "servicios.php": "servicios.html",
        "contacto.php": "contacto.html",
        "testimonios.php": "index.html",
    }
    mapping = ','.join(f'"{k}":"{v}"' for k, v in aliases.items())
    page = f'''<!doctype html>
<html lang="es-MX">
<head>
  <meta charset="utf-8">
  <title>{OG_TITLE}</title>
  <meta name="description" content="{OG_DESCRIPTION}">
  <meta http-equiv="refresh" content="0; url=index.html">
  <link rel="canonical" href="{SITE_URL}/">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{OG_TITLE}">
  <meta property="og:description" content="{OG_DESCRIPTION}">
  <meta property="og:url" content="{SITE_URL}/">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{OG_TITLE}">
  <meta name="twitter:description" content="{OG_DESCRIPTION}">
  <meta name="twitter:image" content="{OG_IMAGE}">
</head>
<body>
  <p>Si no eres redirigido automáticamente, <a href="index.html">ir al inicio de Odontokinética</a>.</p>
  <script>
    (function () {{
      var map = {{{mapping}}};
      var tail = location.pathname.split('/').pop();
      if (map[tail]) {{ location.replace(map[tail] + location.hash); }}
      else {{ location.replace('index.html'); }}
    }})();
  </script>
</body>
</html>'''
    write_page("404.html", page)


if __name__ == "__main__":
    build_index()
    build_orthokinetica()
    build_postura()
    build_servicios()
    build_contacto()
    build_404()
