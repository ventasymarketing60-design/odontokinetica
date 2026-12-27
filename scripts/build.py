"""Construye las cinco páginas estáticas de Odontokinética.
Todo el contenido proviene del sitio oficial odontokinetica.com, con ortografía
y redacción corregidas sin alterar el significado médico.
Dirección visual: editorial azul profundo, fotografía a sangre, composiciones
asimétricas y revelados suaves (iteración II).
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

IMG = "assets/img/editorial"

WA_ICON = '''<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.92 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2Zm0 18.13h-.01a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.36c0-4.53 3.69-8.22 8.23-8.22 2.2 0 4.26.86 5.81 2.41a8.16 8.16 0 0 1 2.4 5.82c0 4.54-3.69 8.21-8.19 8.21Zm4.51-6.15c-.25-.12-1.47-.73-1.7-.81-.23-.08-.4-.12-.56.12-.17.25-.64.81-.78.98-.15.17-.29.19-.54.07-.25-.12-1.04-.38-1.98-1.22-.73-.65-1.23-1.46-1.37-1.71-.15-.25-.02-.38.11-.5.11-.11.25-.29.37-.44.12-.14.16-.25.25-.41.08-.17.04-.31-.02-.43-.06-.12-.56-1.35-.77-1.85-.2-.48-.4-.42-.56-.43h-.47c-.16 0-.43.06-.65.31-.23.25-.87.85-.87 2.07s.89 2.4 1.01 2.56c.12.17 1.75 2.67 4.23 3.74.59.25 1.05.4 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.15-1.18-.06-.1-.23-.16-.48-.28Z"/></svg>'''


def wa_link(text: str = "Hola, me gustaría agendar una cita en Odontokinética.") -> str:
    return f"{WHATSAPP}?text={html.escape(text, quote=True)}"


def head(page_title: str, description: str, filename: str, hero_preload: str = "hero-tmj-xray.webp",
         jsonld: dict | None = None) -> str:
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
  <link rel="preload" as="image" href="{IMG}/{hero_preload}">
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500;9..40,600;9..40,700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/css/main.css">
  <script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
</head>
<body class="is-loading">
<a class="skip-link" href="#contenido">Saltar al contenido principal</a>
<div class="preloader" aria-hidden="true">
  <div class="preloader__inner">
    <img class="preloader__logo" src="assets/img/logo-header.png" alt="">
    <span class="preloader__name">Odontokinética</span>
    <span class="preloader__bar"></span>
  </div>
</div>'''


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
  {WA_ICON}
</a>
<script src="assets/js/main.js" defer></script>
</body>
</html>'''


def cta_band(title: str, text: str, bg: str = "balance-silhouette.webp") -> str:
    return f'''
<section class="section section--tight">
  <div class="shell">
    <div class="cta-band" data-reveal="scale">
      <div class="cta-band__bg" data-parallax="0.06"><img src="{IMG}/{bg}" alt="" loading="lazy"></div>
      <div class="cta-band__overlay" aria-hidden="true"></div>
      <div class="orb orb--c" aria-hidden="true"></div>
      <div class="cta-band__inner">
        <div>
          <span class="eyebrow eyebrow--light">Atención personalizada</span>
          <h2 class="display display--md cta-band__title">{title}</h2>
          <p class="cta-band__text">{text}</p>
        </div>
        <div class="cta-band__actions">
          <a class="btn btn--gold" href="contacto.html">Agendar una cita <span class="btn__arrow" aria-hidden="true">→</span></a>
          <a class="btn btn--glass" href="{wa_link()}" target="_blank" rel="noopener">{WA_ICON} Escribir por WhatsApp</a>
        </div>
      </div>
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
        f'''<article class="fact-item" data-reveal>
              <span class="fact-item__tag">¿Sabías que? · {tag}</span>
              <p>{text}</p>
            </article>''' for tag, text in facts
    )
    return f'''
<section class="section section--mist">
  <div class="mesh-grid" aria-hidden="true"></div>
  <div class="orb orb--b" aria-hidden="true"></div>
  <div class="shell">
    <div class="section-head" data-reveal>
      <span class="eyebrow">Conocimiento clínico</span>
      <h2 class="display display--md">Lo que conviene <em>saber</em></h2>
      <p class="lead">Datos de la práctica clínica que explican por qué el equilibrio del sistema masticatorio y la postura se evalúan de forma integral.</p>
    </div>
    <div class="facts-flow">{cards}</div>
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
        ("01", "Equilibrio neuromuscular", "Orthokinética", "orthokinetica.html", "hero-tmj-xray.webp",
         "Estabilidad de las articulaciones temporomandibulares para lograr un equilibrio neuromuscular con menor desgaste energético."),
        ("02", "Ortopedia", "Maxilar", "servicios.html#ortopedia-maxilar", "child-dental.webp",
         "Intervención oportuna durante el desarrollo de los maxilares en las etapas de crecimiento del niño."),
        ("03", "Ortodoncia", "Contemporánea", "servicios.html#ortodoncia-contemporanea", "braces-model.webp",
         "Ubicación de los dientes naturales en la posición ideal según parámetros de estética dentofacial y de la ATM."),
        ("04", "Salud y", "Estética", "servicios.html#salud-y-estetica", "smile-close.webp",
         "Diseño de sonrisa que considera posición, tamaño, forma y color de los dientes, encías y labios."),
        ("05", "Postura", "Corporal", "postura.html", "back-musculature.webp",
         "Evaluación del equilibrio postural relacionado con el pie, el ojo, el oído interno y el sistema masticatorio."),
        ("06", "Odontología", "Holística", "servicios.html#odontologia-holistica", "balance-foot.webp",
         "Atención biológica al paciente en su totalidad como unidad de cuerpo, mente y alma."),
    ]
    first_num, first_kicker, first_title, first_href, first_img, first_desc = services[0]
    side_html = ''.join(f'''
        <a class="soft-card" href="{href}" data-reveal>
          <span class="soft-card__label">{num} / 06 · {kicker}</span>
          <h3>{title}</h3>
          <p class="soft-card__text">{desc}</p>
          <span class="text-link">Explorar</span>
        </a>''' for num, kicker, title, href, img, desc in services[1:])

    body = f'''
<main id="contenido">
  <!-- HERO CINEMATOGRÁFICO A PANTALLA AMPLIA -->
  <section class="hero">
    <div class="hero__bg" data-parallax="0.08"><img src="{IMG}/hero-tmj-xray.webp" alt="Radiografía de la cabeza y el cuello humanos, articulación temporomandibular" fetchpriority="high" width="2000" height="1125"></div>
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="hero__veil" aria-hidden="true"></div>
    <div class="orb orb--a" aria-hidden="true"></div>
    <div class="shell hero__inner">
      <div>
        <span class="eyebrow eyebrow--light">Odontokinética · Ciudad de México</span>
        <h1 class="hero__title">Una perfecta sonrisa <em>perdura</em> con salud articular</h1>
        <p class="hero__lead">Orthokinética, ortodoncia y equilibrio postural bajo una misma filosofía: diagnosticar y tratar al paciente de forma integral, con tecnología de vanguardia y atención personalizada.</p>
        <div class="hero__actions">
          <a class="btn btn--gold" href="contacto.html">Agendar una cita <span class="btn__arrow" aria-hidden="true">→</span></a>
          <a class="btn btn--glass" href="{wa_link()}" target="_blank" rel="noopener">{WA_ICON} WhatsApp</a>
        </div>
        <div class="hero__signature">
          <span><strong>Dra. Yazmín Vivian Carlos</strong></span>
          <i aria-hidden="true"></i>
          <span>Consulta privada desde 1982</span>
          <i aria-hidden="true"></i>
          <span>{PHONE_DISPLAY}</span>
        </div>
      </div>
      <div class="hero__compose">
        <div class="hero__ring" aria-hidden="true"></div>
        <div class="hero__portrait">
          <img src="assets/img/dra-vivian.jpg" alt="Retrato de la Dra. Yazmín Vivian Carlos" width="250" height="250" fetchpriority="high">
        </div>
        <div class="glass-chip glass-chip--top">
          <span class="glass-chip__icon" aria-hidden="true">OK</span>
          <span><strong>Orthokinética</strong><small>· Equilibrio neuromuscular y postural</small></span>
        </div>
        <div class="glass-chip glass-chip--bottom">
          <span class="glass-chip__icon glass-chip__icon--gold" aria-hidden="true">✦</span>
          <span><strong>Dra. Yazmín Vivian Carlos</strong><small>Cirujano Dentista · UNAM</small></span>
        </div>
      </div>
    </div>
    <span class="hero__scroll" aria-hidden="true">Descubrir</span>
  </section>

  <!-- CREDENCIALES SOLAPADAS -->
  <div class="stats-overlap">
    <div class="shell">
      <div class="stats-pill" data-reveal="scale">
        <div class="stat">
          <span class="stat__value">Desde 1982</span>
          <span class="stat__label">Consulta privada</span>
        </div>
        <div class="stat">
          <span class="stat__value">UNAM</span>
          <span class="stat__label">Formación y aval institucional</span>
        </div>
        <div class="stat">
          <span class="stat__value" style="font-size:clamp(1.55rem,2.2vw,2rem)">Atención integral</span>
          <span class="stat__label">Articulación, oclusión y postura</span>
        </div>
        <div class="stat">
          <div class="trust-unam">
            <img src="assets/img/logo-unam-footer.png" alt="Escudo de la UNAM" width="40" height="40" loading="lazy">
            <span>Avalado por la UNAM</span>
          </div>
          <a class="text-link" href="contacto.html" style="margin-top:4px">Agendar cita</a>
        </div>
      </div>
    </div>
  </div>

  <!-- PRESENTACIÓN DE ORTHOKINÉTICA -->
  <section class="section section--white">
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="shell editorial" data-reveal>
      <div class="editorial__media">
        <div class="media-stage">
          <div class="media-stage__blob" aria-hidden="true"></div>
          <div class="media-stage__main" data-reveal="mask">
            <img src="{IMG}/hero-skeleton-xray.webp" alt="Radiografía del esqueleto y la cabeza humanos" loading="lazy" width="2000" height="3011">
          </div>
          <div class="media-stage__sub" data-reveal="mask">
            <img src="{IMG}/braces-model.webp" alt="Modelo dental con brackets de ortodoncia" loading="lazy" width="1400" height="1050">
          </div>
          <div class="media-stage__caption">
            <strong>ATM</strong>
            <span>Articulación<br>temporomandibular</span>
          </div>
        </div>
      </div>
      <div>
        <span class="eyebrow">01 / Nuestra filosofía</span>
        <h2 class="display display--md editorial__title">La <em>Orthokinética</em> como punto de partida</h2>
        <div class="editorial__body prose">
          <p>Orthokinética es una filosofía que permite diagnosticar desórdenes temporomandibulares (DTM) empleando tecnología de vanguardia. Si estos no son tratados oportunamente, pueden provocar serios desequilibrios neuromusculares y posturales.</p>
          <p><strong>Ortho</strong> significa correcto, idóneo, adecuado. <strong>Kinesis</strong> significa dinámica, movimiento, fluidez en el accionar: dinámica en la Ortodoncia contemporánea. Es una filosofía porque trata al paciente integralmente, mejorando su calidad de vida.</p>
          <p style="margin-top:24px"><a class="text-link" href="orthokinetica.html">Conocer Orthokinética</a></p>
        </div>
      </div>
    </div>
  </section>

  <!-- DOCTORA -->
  <section class="section section--mist">
    <div class="orb orb--b" aria-hidden="true"></div>
    <div class="shell">
      <div class="section-head" data-reveal>
        <span class="eyebrow">02 / Quiénes somos</span>
        <h2 class="display display--md">Soy la doctora <em>Yazmín Vivian Carlos</em></h2>
        <p class="lead">Somos un equipo de trabajo con espíritu de servicio, donde se brinda atención de calidad y calidez a los pacientes; apoyándonos en el conocimiento y tecnologías dentales de vanguardia en beneficio de nuestra comunidad.</p>
      </div>
      <div class="doctor-stage" data-reveal="scale">
        <div class="doctor-stage__bg" data-parallax="0.05"><img src="{IMG}/dental-lightbox.webp" alt="" loading="lazy"></div>
        <div class="doctor-stage__overlay" aria-hidden="true"></div>
        <div class="doctor-grid">
          <div data-reveal="left">
            <div class="doctor-portrait">
              <img src="assets/img/dra-vivian.jpg" alt="Dra. Yazmín Vivian Carlos" width="250" height="250" loading="lazy">
            </div>
            <h3 class="doctor-name">Dra. Yazmín Vivian Carlos<small>Cirujano Dentista · UNAM</small></h3>
            <div class="doctor-video">
              <iframe src="https://www.youtube-nocookie.com/embed/ZnPF_5NdjUI" title="Video de presentación de la Dra. Yazmín Vivian Carlos" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
            </div>
          </div>
          <div data-reveal="right">
            <span class="soft-card__label">Trayectoria y formación</span>
            <h3 class="display display--sm" style="color:var(--white);margin-top:10px">Una formación <em>integral</em></h3>
            <ul class="cv-list">{cv_html}</ul>
          </div>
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
      <div class="values-flow">
        <article class="value-item" data-reveal>
          <span class="value-item__num">01</span>
          <h3>Misión</h3>
          <p>Somos un equipo de trabajo con espíritu de servicio, donde se brinda atención de calidad y calidez a los pacientes; apoyándonos en el conocimiento y tecnologías dentales de vanguardia en beneficio de nuestra comunidad.</p>
        </article>
        <article class="value-item" data-reveal>
          <span class="value-item__num">02</span>
          <h3>Visión</h3>
          <p>Evolucionar de ser una confiable clínica dental a un respetado y confiable Centro Integral para la Salud, mejorando continuamente para satisfacer las necesidades y expectativas de nuestros pacientes.</p>
        </article>
        <article class="value-item" data-reveal>
          <span class="value-item__num">03</span>
          <h3>Valores</h3>
          <p>Compromiso responsable con nuestros pacientes, actuando honestamente y ofreciendo servicios de manera integral.</p>
        </article>
      </div>
    </div>
  </section>

  <!-- SERVICIOS DESTACADOS -->
  <section class="section section--mist">
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="shell">
      <div class="section-head" data-reveal>
        <span class="eyebrow">04 / Especialidades</span>
        <h2 class="display display--md">Servicios para tu <em>salud bucal</em> y corporal</h2>
        <p class="lead">Cada tratamiento se diseña de manera personalizada, considerando la estabilidad de las articulaciones, la oclusión y el equilibrio postural.</p>
      </div>
      <div class="bento">
        <a class="bento__photo" href="{first_href}" data-reveal="mask">
          <img src="{IMG}/clinic-main.webp" alt="Consulta dental moderna de Odontokinética" loading="lazy" width="1600" height="1069">
          <div class="bento__photo-body">
            <span class="eyebrow eyebrow--light">{first_num} / 06 · {first_kicker}</span>
            <h3>{first_title}</h3>
            <p>{first_desc}</p>
            <span class="text-link">Explorar</span>
          </div>
        </a>
        <div class="bento__side">{side_html}</div>
      </div>
      <div style="margin-top:38px;text-align:center" data-reveal>
        <a class="btn btn--outline" href="servicios.html">Ver todos los servicios <span class="btn__arrow" aria-hidden="true">→</span></a>
      </div>
    </div>
  </section>

  <!-- SALUD ARTICULAR Y EQUILIBRIO CORPORAL -->
  <section class="photo-band">
    <div class="photo-band__bg" data-parallax="0.09"><img src="{IMG}/posture-xray.webp" alt="" loading="lazy" width="1800" height="2001"></div>
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="photo-band__overlay" aria-hidden="true"></div>
    <div class="shell">
      <div class="photo-band__header" data-reveal>
        <span class="eyebrow eyebrow--light">05 / Salud articular y equilibrio corporal</span>
        <h2 class="display display--md display--light">Todo está <em>conectado</em></h2>
        <p class="lead">La postura estática se relaciona con el ojo, el pie y el sistema masticatorio. Cuando la mandíbula y las articulaciones temporomandibulares pierden su equilibrio, el sistema tónico postural puede responder con contracturas, bloqueos y alteraciones a distancia.</p>
      </div>
      <div class="values-flow">
        <article class="glass-panel" data-reveal>
          <span class="glass-panel__tag">Articulación temporomandibular</span>
          <h3>Primero la articulación</h3>
          <p>Orthokinética equilibra primero las articulaciones temporomandibulares a través de la Férula Orthokinética, antes de buscar una oclusión ideal con Ortodoncia, Prótesis fija, Prótesis removible, Implantes o Dentaduras. Cada tratamiento es personalizado.</p>
        </article>
        <article class="glass-panel" data-reveal>
          <span class="glass-panel__tag">Posturología</span>
          <h3>Ojo, boca y pie en equilibrio</h3>
          <p>La Posturología estudia y mide el equilibrio estático-postural del cuerpo, relacionando el ojo, la boca y el pie para verificar si están en equilibrio entre sí y corregir los factores que alteran el sistema tónico postural.</p>
        </article>
      </div>
      <div style="margin-top:40px;display:flex;flex-wrap:wrap;gap:14px" data-reveal>
        <a class="btn btn--gold" href="orthokinetica.html">Explorar Orthokinética <span class="btn__arrow" aria-hidden="true">→</span></a>
        <a class="btn btn--glass" href="postura.html">Explorar Postura <span class="btn__arrow" aria-hidden="true">→</span></a>
      </div>
    </div>
  </section>

  {facts_section()}

  {cta_band('Tu salud articular merece una evaluación integral', 'Escríbenos o llámanos para solicitar una cita. Horario de consulta: lunes a viernes, 9:00 a 14:00 y 16:00 a 19:00 hrs.; sábados, 9:00 a 14:00 hrs. Previa cita.', 'clinic-light.webp')}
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
    symptom_gallery = ''.join(
        f'<figure data-reveal="mask"><img src="{IMG}/{img}" alt="{alt}" loading="lazy" width="1400" height="934"></figure>'
        for img, alt in [
            ("skull-cervical.webp", "Cráneo y columna cervical: relación con los síntomas de disfunción temporomandibular"),
            ("torso-xray.webp", "Radiografía del torso y los hombros: desequilibrio neuromuscular y postural"),
            ("dental-lightbox.webp", "Estudio radiológico dental para el diagnóstico de DTM"),
            ("feet-xray.webp", "Radiografía de los pies: cadenas posturales y equilibrio"),
        ]
    )

    body = f'''
<main id="contenido">
  <section class="hero hero--sub">
    <div class="hero__bg" data-parallax="0.08"><img src="{IMG}/skull-cervical.webp" alt="Radiografía del cráneo y la columna cervical" fetchpriority="high" width="1400" height="2023"></div>
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="hero__veil" aria-hidden="true"></div>
    <div class="shell hero__inner">
      <div>
        <span class="eyebrow eyebrow--light">Especialidad · Orthokinética</span>
        <h1 class="hero__title">Equilibrio <em>neuromuscular</em></h1>
        <p class="hero__lead">Orthokinética es una filosofía que permite diagnosticar desórdenes temporomandibulares (DTM) empleando tecnología de vanguardia. Si estos no son tratados oportunamente, pueden provocar serios desequilibrios neuromusculares y posturales.</p>
        <blockquote class="hero__quote">«Una perfecta sonrisa perdura con salud articular»</blockquote>
        <div class="hero__actions">
          <a class="btn btn--gold" href="contacto.html">Agendar una cita <span class="btn__arrow" aria-hidden="true">→</span></a>
          <a class="btn btn--glass" href="orthokinetica.html#ferula">Conocer la Férula <span class="btn__arrow" aria-hidden="true">→</span></a>
        </div>
      </div>
      <div class="hero__compose">
        <div class="hero__ring" aria-hidden="true"></div>
        <div class="media-stage__main" data-reveal="mask" style="aspect-ratio:4/4.6;width:min(340px,80%);margin-left:auto">
          <img src="{IMG}/hero-tmj-xray.webp" alt="Radiografía de la cabeza y el cuello humanos" fetchpriority="high" width="2000" height="1125">
        </div>
        <div class="glass-chip glass-chip--bottom">
          <span class="glass-chip__icon" aria-hidden="true">ATM</span>
          <span><strong>Estabilidad articular</strong><small>Base de la Orthokinética</small></span>
        </div>
      </div>
    </div>
  </section>

  <!-- QUÉ SIGNIFICA -->
  <section class="section section--white">
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="shell editorial editorial--reverse" data-reveal>
      <div>
        <span class="eyebrow">Filosofía y significado</span>
        <h2 class="display display--md editorial__title">El nombre de una <em>forma de trabajar</em></h2>
        <div class="editorial__body prose">
          <p><strong>Ortho</strong> significa correcto, idóneo, adecuado.</p>
          <p><strong>Kinesis</strong> significa dinámica, movimiento, fluidez en el accionar: dinámica en la Ortodoncia contemporánea.</p>
          <p><strong>¿Por qué es una filosofía?</strong> Porque trata al paciente integralmente, mejorando su calidad de vida.</p>
        </div>
      </div>
      <div class="editorial__media">
        <div class="media-stage">
          <div class="media-stage__blob" aria-hidden="true"></div>
          <div class="media-stage__main" data-reveal="mask">
            <img src="{IMG}/dental-exam.webp" alt="Examen dental: filosofía de diagnóstico y tratamiento integral" loading="lazy" width="1400" height="1050">
          </div>
          <div class="media-stage__sub" data-reveal="mask">
            <img src="{IMG}/braces-detail.webp" alt="Detalle de aparato ortodóntico" loading="lazy" width="1400" height="1050">
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- DTM Y SÍNTOMAS -->
  <section class="section section--mist">
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="shell">
      <div class="section-head" data-reveal>
        <span class="eyebrow">Disfunciones temporomandibulares · DTM</span>
        <h2 class="display display--md">Cuando la articulación <em>se desequilibra</em></h2>
        <p class="lead">Orthokinética permite diagnosticar desórdenes temporomandibulares con tecnología de vanguardia. Estos, si no se tratan oportunamente, pueden provocar serios desequilibrios neuromusculares y posturales. Algunos de los síntomas son:</p>
      </div>
      <ul class="flow-columns" data-reveal>
        {sym_a}
        {sym_b}
      </ul>
      <div class="gallery-grid" style="margin-top:56px">{symptom_gallery}</div>
    </div>
  </section>

  <!-- TRATAMIENTO -->
  <section class="photo-band">
    <div class="photo-band__bg" data-parallax="0.09"><img src="{IMG}/woman-xrays.webp" alt="" loading="lazy" width="1400" height="934"></div>
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="photo-band__overlay" aria-hidden="true"></div>
    <div class="shell">
      <div class="photo-band__header" data-reveal>
        <span class="eyebrow eyebrow--light">En qué consiste el tratamiento</span>
        <h2 class="display display--md display--light">Primero la <em>articulación</em>, después la oclusión</h2>
      </div>
      <div class="values-flow">
        <article class="glass-panel" data-reveal>
          <span class="glass-panel__tag">Férula Orthokinética</span>
          <h3>Estabilizar la ATM</h3>
          <p>Orthokinética primero equilibra las articulaciones temporomandibulares (ATM) a través de la <strong>Férula Orthokinética</strong>, eliminando la sintomatología de forma inmediata. Después de manejar la alteración cráneo-mandibular del paciente se buscará una oclusión ideal, ya sea con Ortodoncia, Prótesis fija, Prótesis removible, Implantes o Dentaduras. Cada tratamiento es personalizado.</p>
        </article>
        <article class="glass-panel" data-reveal>
          <span class="glass-panel__tag">Dr. Diego Tatis</span>
          <h3>«La excelencia integral»</h3>
          <p>El Dr. Diego Tatis, autor de la filosofía y gran investigador de origen colombiano, ha unido los más avanzados métodos de diagnóstico, procedimientos clínicos y los productos más modernos de la tecnología en Ortodoncia contemporánea a un concepto estratégico: <strong>«La excelencia integral»</strong>, disminuyendo el costo biológico, el tiempo de sillón y el tiempo general de tratamiento. De esta manera se obtienen dientes estéticos y articulaciones saludables, logrando salud integral.</p>
        </article>
      </div>
    </div>
  </section>

  <!-- FÉRULA ORTHOKINÉTICA -->
  <section class="section section--white" id="ferula">
    <div class="shell">
      <div class="editorial" data-reveal>
        <div class="editorial__media">
          <div class="media-stage">
            <div class="media-stage__blob" aria-hidden="true"></div>
            <div class="media-stage__main" data-reveal="mask">
              <img src="{IMG}/implant-model.webp" alt="Aparato intraoral removible y modelo dental" loading="lazy" width="1400" height="934">
            </div>
            <div class="media-stage__sub" data-reveal="mask">
              <img src="{IMG}/dental-hands.webp" alt="Valoración clínica personalizada" loading="lazy" width="1400" height="934">
            </div>
            <div class="media-stage__caption"><strong>C.P.I.</strong><span>Orthokinético</span></div>
          </div>
        </div>
        <div>
          <span class="eyebrow">Aparato intraoral removible</span>
          <h2 class="display display--md editorial__title">La Férula <em>Orthokinética</em></h2>
          <div class="editorial__body prose">
            <p>Aparato intraoral removible de acrílico que permite un balance neuromuscular al descomprimir los cóndilos, eliminando el dolor de músculos de cabeza y cuello de forma inmediata; remodela y desinflama la articulación (ATM) y reposiciona la mandíbula.</p>
            <p>Su elaboración comienza con un examen clínico para determinar si el paciente es candidato al tratamiento. Le siguen estudios radiológicos que confirman la disfunción; finalmente, con apoyo de softwares que arrojan mediciones exactas y personalizadas (<strong>C.P.I. Orthokinético</strong>), se diseña la férula.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- NIÑOS -->
  <section class="section section--mist">
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="shell editorial" data-reveal>
      <div class="editorial__media">
        <div class="media-stage">
          <div class="media-stage__blob" aria-hidden="true"></div>
          <div class="media-stage__main" data-reveal="mask">
            <img src="{IMG}/child-smile.webp" alt="Niño sonriente" loading="lazy" width="1400" height="2100">
          </div>
          <div class="media-stage__sub" data-reveal="mask">
            <img src="{IMG}/child-dental.webp" alt="Revisión dental en niños" loading="lazy" width="1400" height="934">
          </div>
        </div>
      </div>
      <div>
        <span class="eyebrow">Orthokinética · Niños</span>
        <h2 class="display display--md editorial__title">Aprovechar el <em>potencial de crecimiento</em></h2>
        <div class="editorial__body prose">
          <p>El mal desempeño de las funciones vitales como la respiración, la deglución y el patrón masticatorio detiene el crecimiento y desarrollo de los niños; es importante prevenirlo hasta los 13 o 14 años de edad. En este periodo la corrección se realiza con Ortopedia, ya que el niño cuenta con potenciales de crecimiento, adaptación y corrección que Orthokinética aprovecha de forma muy sencilla.</p>
          <p>Así se previenen dolores de oído y respiraciones orales que, al no oxigenar correctamente el cerebro, pueden limitar el rendimiento escolar, el crecimiento y el descanso. Esto conlleva a una asimetría facial, en la que el paciente busca compensar su equilibrio adoptando posiciones posturales incorrectas.</p>
          <p>Orthokinética en niños utiliza el sistema trainer, que contribuye a eliminar los hábitos miofuncionales, la deglución atípica, los problemas de fonación y a corregir la posición mandibular y de la espina dorsal. La posición mandibular incorrecta y la mala postura corporal tienen causas comunes: en quienes respiran por la boca y presentan interposición lingual, la cabeza se ubica en posición adelantada y aparecen problemas craneofaciales y posturales, como hiperlordosis y escoliosis.</p>
          <p>La segunda fase, correctiva, se realiza cuando el adolescente cuenta con toda la dentadura permanente, mediante la Ortodoncia orthokinética desde un punto de vista integral, tomando en cuenta la estabilidad de las articulaciones para evitar que el tratamiento recidive.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ADULTOS -->
  <section class="section section--white">
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="shell editorial editorial--reverse" data-reveal>
      <div>
        <span class="eyebrow">Orthokinética · Adultos</span>
        <h2 class="display display--md editorial__title">Recuperar y mantener la <em>salud articular</em></h2>
        <div class="editorial__body prose">
          <p>Todos los adultos pueden beneficiarse de los tratamientos personalizados que ofrece Orthokinética, una filosofía que contribuye a la recuperación y mantenimiento de la salud articular.</p>
          <p>Cuando el paciente tiene alteración en el equilibrio postural y en la ATM puede presentar: dolores musculares de cabeza y cuello, migrañas, dolor de ojos y visión borrosa, dolor de oídos, zumbido, vértigos, pérdida de equilibrio y cambios en la audición, problemas al deglutir y al hablar, dificultad para abrir y cerrar la boca, dolor y entumecimiento del brazo y dedos de la mano (túnel del carpo), dolor de espalda (lumbalgias, ciáticas y cervicalgia), rodillas, pies y dificultad en la marcha.</p>
          <p>Para el tratamiento eficaz e inmediato de los problemas en adultos empleamos la Férula Orthokinética, equilibrando las articulaciones temporomandibulares y logrando un efecto neuromuscular que minimiza el dolor de inmediato. Después de manejar la alteración craneomandibular y de que la sintomatología haya desaparecido favorablemente, se busca una oclusión ideal.</p>
        </div>
      </div>
      <div class="editorial__media">
        <div class="media-stage">
          <div class="media-stage__blob" aria-hidden="true"></div>
          <div class="media-stage__main" data-reveal="mask">
            <img src="{IMG}/adult-smile.webp" alt="Adulto sonriente en equilibrio y bienestar" loading="lazy" width="1400" height="934">
          </div>
          <div class="media-stage__sub" data-reveal="mask">
            <img src="{IMG}/smile-close.webp" alt="Sonrisa y salud dental" loading="lazy" width="1400" height="934">
          </div>
        </div>
      </div>
    </div>
  </section>

  {cta_band('Evaluemos tu articulación y tu equilibrio', 'La Orthokinética se aplica tanto en niños como en adultos. Solicita una cita para una valoración personalizada.', 'skull-dark.webp')}
</main>'''

    write_page("orthokinetica.html", head("Orthokinética | Odontokinética | Dra. Yazmín Vivian Carlos",
                                          "Orthokinética: diagnóstico de desórdenes temporomandibulares, Férula Orthokinética y tratamientos en niños y adultos.",
                                          "orthokinetica.html", "skull-cervical.webp") + header("orthokinetica.html") + body + footer())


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
  <section class="hero hero--sub">
    <div class="hero__bg" data-parallax="0.08"><img src="{IMG}/posture-xray.webp" alt="Radiografía del esqueleto humano y la postura" fetchpriority="high" width="1800" height="2001"></div>
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="hero__veil" aria-hidden="true"></div>
    <div class="shell hero__inner">
      <div>
        <span class="eyebrow eyebrow--light">Especialidad · Posturología</span>
        <h1 class="hero__title">Postura y <em>equilibrio</em></h1>
        <p class="hero__lead">La Posturología es la ciencia que estudia y mide el equilibrio estático-postural de nuestro cuerpo. Lo relaciona con el ojo, la boca y el pie para verificar si están en equilibrio entre sí; en caso de constatarse alguna alteración, analiza qué ha provocado esta en el Sistema Tónico Postural y corrige cada uno de los factores patológicos.</p>
        <div class="hero__actions">
          <a class="btn btn--gold" href="contacto.html">Solicitar valoración <span class="btn__arrow" aria-hidden="true">→</span></a>
          <a class="btn btn--glass" href="postura.html#triangulo">Ver el triángulo postural <span class="btn__arrow" aria-hidden="true">→</span></a>
        </div>
      </div>
      <div class="hero__compose">
        <div class="hero__ring" aria-hidden="true"></div>
        <div class="media-stage__main" data-reveal="mask" style="aspect-ratio:4/4.6;width:min(340px,80%);margin-left:auto">
          <img src="{IMG}/balance-foot.webp" alt="Silueta de una persona en equilibrio sobre un pie" fetchpriority="high" width="1400" height="2152">
        </div>
        <div class="glass-chip glass-chip--bottom">
          <span class="glass-chip__icon" aria-hidden="true">01</span>
          <span><strong>Ojo · Boca · Pie</strong><small>Triángulo del equilibrio postural</small></span>
        </div>
      </div>
    </div>
  </section>

  <!-- OJO · BOCA · PIE -->
  <section class="section section--white" id="triangulo">
    <div class="shell">
      <div class="section-head" data-reveal>
        <span class="eyebrow">Receptores principales</span>
        <h2 class="display display--md">Ojo, boca y <em>pie</em></h2>
        <p class="lead">En postura estática se estudian los receptores principales: el ojo, el pie y el sistema masticatorio. Aunque este último no es un receptor propiamente dicho, juega un rol importante en la alteración de la postura.</p>
      </div>
      <div class="posture-panel" data-reveal="scale">
        <div class="mesh-grid" aria-hidden="true"></div>
        <div class="orb orb--a" aria-hidden="true"></div>
        <span class="eyebrow eyebrow--light">Posturología</span>
        <h3 class="display display--sm display--light" style="margin-top:16px">Triángulo del equilibrio postural</h3>
        <p class="lead" style="color:#C9DBEE;margin-top:12px">Esquema de los tres sistemas evaluados según la Posturología, en relación con el Sistema Tónico Postural.</p>
        <div class="posture-panel__nodes">
          <div class="posture-node">
            <div class="posture-node__orb">01</div>
            <h3>Ojo</h3>
            <p>Refracción o visión, y movilidad ocular o convergencia.</p>
          </div>
          <div class="posture-node">
            <div class="posture-node__orb">02</div>
            <h3>Boca</h3>
            <p>Posición mandibular con respecto al cráneo y al cuerpo; sistema masticatorio.</p>
          </div>
          <div class="posture-node">
            <div class="posture-node__orb">03</div>
            <h3>Pie</h3>
            <p>Distribución de las cargas posturales: problemas adaptativos y anatómicos.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ENFOQUE TERAPÉUTICO -->
  <section class="section section--mist">
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="shell editorial" data-reveal>
      <div class="editorial__media">
        <div class="media-stage">
          <div class="media-stage__blob" aria-hidden="true"></div>
          <div class="media-stage__main" data-reveal="mask">
            <img src="{IMG}/back-musculature.webp" alt="Musculatura humana desde atrás: evaluación de la postura corporal" loading="lazy" width="1400" height="2190">
          </div>
          <div class="media-stage__sub" data-reveal="mask">
            <img src="{IMG}/balance-board.webp" alt="Valoración del equilibrio postural" loading="lazy" width="1400" height="934">
          </div>
        </div>
      </div>
      <div>
        <span class="eyebrow">Enfoque terapéutico</span>
        <h2 class="display display--md editorial__title">Prevención y <em>tratamiento</em></h2>
        <div class="editorial__body prose">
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
      <div class="bento" data-reveal>
        <div class="bento__photo" style="min-height:460px">
          <img src="{IMG}/torso-xray.webp" alt="Radiografía del torso y los hombros humanos" loading="lazy" width="1400" height="788">
          <div class="bento__photo-body">
            <span class="eyebrow eyebrow--light">Sistema tónico postural</span>
            <h3>Cada receptor influye en todo el cuerpo</h3>
          </div>
        </div>
        <div class="bento__side">
          <article class="soft-card">
            <span class="soft-card__label">Receptor ocular</span>
            <p class="soft-card__text">Con respecto al <strong>receptor ocular</strong>, se estudia la refracción o visión y la movilidad ocular o convergencia. Cuando se pierde la coordinación de la convergencia o se altera la refracción, la cabeza adopta posiciones viciadas que hacen que las cadenas musculares superiores trabajen mal, provocando bloqueos cráneo-cervicales. Sus síntomas más evidentes son: cefalea, vértigos, hormigueos en las manos, contracturas en los músculos del hombro, fatiga y pérdida de fuerza, entre otros.</p>
          </article>
          <article class="soft-card">
            <span class="soft-card__label">Receptor podálico</span>
            <p class="soft-card__text">En cuanto al <strong>receptor podálico</strong>, lo que se altera es la distribución de las cargas posturales; por ello se debe hablar de problemas adaptativos y de problemas anatómicos.</p>
          </article>
        </div>
      </div>
      <div class="section-head" style="max-width:920px;margin:56px 0 0" data-reveal>
        <span class="eyebrow">Sistema masticatorio</span>
      </div>
      <div class="editorial__body" style="max-width:920px;margin-top:20px" data-reveal>
        <p>En relación con el <strong>sistema masticatorio</strong>, se estudia la posición mandibular con respecto al cráneo y al cuerpo. La mandíbula está articulada al cráneo por las articulaciones temporomandibulares, bilaterales y sincronizadas, lo que funcionalmente las distingue de las demás articulaciones del cuerpo. Estas soportan la tracción, pero no la compresión; cuando cambian de posición, el Sistema Nervioso Central lo evidencia y su única defensa es el bruxismo (apretar los dientes de forma involuntaria), normalmente durante el sueño. Esto genera contracciones musculares cráneo-cervicales, bloqueos de las vértebras cervicales y de las suturas craneanas, pérdida de la convergencia y, como consecuencia, pérdida del equilibrio de las cadenas musculares.</p>
      </div>
      <figure class="media-stage__main" style="margin:48px auto 0;max-width:960px;aspect-ratio:3/1" data-reveal="mask">
        <img src="{IMG}/posture-xray.webp" alt="Representación general de la postura corporal" loading="lazy" width="1800" height="2001">
      </figure>
    </div>
  </section>

  <!-- BIOQUÍMICA -->
  <section class="section section--mist">
    <div class="orb orb--b" aria-hidden="true"></div>
    <div class="shell editorial editorial--reverse" data-reveal>
      <div>
        <span class="eyebrow">Factores que influyen</span>
        <h2 class="display display--md editorial__title">Bioquímica del <em>organismo</em></h2>
        <div class="editorial__body prose">
          <p>Otra de las cosas que estudia la Posturología es la bioquímica del organismo, dado que sus alteraciones (toxinas, carencias de nutrientes, intolerancias alimenticias, entre otras) pueden crear también contracturas musculares que alteran la postura del cuerpo.</p>
          <p>También la psique y su interacción con todo el organismo a través del sistema neurovegetativo influyen en un buen equilibrio general y, por ende, postural.</p>
        </div>
      </div>
      <div class="editorial__media">
        <div class="media-stage">
          <div class="media-stage__blob" aria-hidden="true"></div>
          <div class="media-stage__main" data-reveal="mask">
            <img src="{IMG}/wellness-movement.webp" alt="Bienestar, movimiento y bioquímica del organismo" loading="lazy" width="1400" height="1120">
          </div>
          <div class="media-stage__sub" data-reveal="mask">
            <img src="{IMG}/stretch-posture.webp" alt="Estiramiento y equilibrio postural" loading="lazy" width="1400" height="2097">
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- PLATAFORMA DE LIZARD -->
  <section class="photo-band">
    <div class="photo-band__bg" data-parallax="0.09"><img src="{IMG}/balance-board.webp" alt="" loading="lazy" width="1400" height="934"></div>
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="photo-band__overlay" aria-hidden="true"></div>
    <div class="shell editorial" data-reveal>
      <div class="editorial__media">
        <div class="glass-panel" data-reveal="scale">
          <span class="glass-panel__tag">Diagnóstico clínico e instrumental</span>
          <h3>Plataforma de <em>Lizard</em></h3>
          <p>En la alteración de la postura intervienen diferentes factores, por lo que debe ser tratada desde varias disciplinas que coordinen el diagnóstico y el lenguaje terapéutico. El diagnóstico se realiza de forma clínica e instrumental.</p>
          <blockquote class="hero__quote" style="margin-top:22px;font-size:1.5rem">Con la posturometría podemos evidenciar las alteraciones de los receptores posturales principales (ojo, pie) y también del sistema masticatorio, así como medir las adaptaciones o falta de adaptación del Sistema Tónico Postural.</blockquote>
        </div>
      </div>
      <div>
        <span class="eyebrow eyebrow--light">Posturometría</span>
        <h2 class="display display--md display--light editorial__title">Medir el equilibrio con <em>precisión</em></h2>
        <div class="editorial__body prose" style="color:#D3E4F5">
          <p>La evaluación integra la información clínica con la medición instrumental de los receptores posturales, para identificar el origen de las alteraciones del Sistema Tónico Postural y coordinar el tratamiento adecuado.</p>
          <p style="margin-top:26px"><a class="btn btn--gold" href="contacto.html">Agendar valoración postural <span class="btn__arrow" aria-hidden="true">→</span></a></p>
        </div>
      </div>
    </div>
  </section>

  {cta_band('Conoce tu equilibrio postural', 'Solicita una valoración postural en Odontokinética. Atención personalizada con previa cita.', 'balance-foot.webp')}
</main>'''

    write_page("postura.html", head("Postura y Posturología | Odontokinética | Dra. Yazmín Vivian Carlos",
                                    "Posturología: equilibrio estático-postural, relación entre ojo, boca y pie, plataforma de Lizard y enfoque terapéutico.",
                                    "postura.html", "posture-xray.webp") + header("postura.html") + body + footer())


# ============================================================================
# PÁGINA 4 — SERVICIOS
# ============================================================================
def build_servicios() -> None:
    services = [
        ("01", "equilibrio-neuromuscular", "Equilibrio Neuromuscular", "Orthokinética",
          "hero-tmj-xray.webp",
          "Novedosa filosofía dirigida a mejorar la calidad de vida del paciente de forma integral, mediante la estabilidad de las articulaciones temporomandibulares (ATM), logrando así un equilibrio neuromuscular con menor desgaste energético.",
          "orthokinetica.html", "Más información", True),
        ("02", "ortopedia-maxilar", "Ortopedia", "Maxilar",
          "child-dental.webp",
          "Es la intervención oportuna durante el desarrollo de los maxilares en etapas de crecimiento del niño. Durante esta etapa se adquieren malos hábitos que alteran el desarrollo facial, produciendo deformaciones dento-esqueléticas y, por ende, un crecimiento deficiente que repercute en todas las áreas del ser, incluyendo el emocional.",
          "contacto.html#formulario", "Contáctanos", False),
        ("03", "ortodoncia-contemporanea", "Ortodoncia", "Contemporánea",
          "braces-detail.webp",
          "A través de la ortodoncia, los dientes naturales se ubican en la posición ideal de acuerdo con parámetros de estética dentofacial personalizados para cada paciente y su articulación temporomandibular (ATM), permitiendo los movimientos mandibulares así como hablar, masticar y deglutir. Como resultado, el tratamiento se efectúa en un menor tiempo.",
          "contacto.html#formulario", "Contáctanos", False),
        ("04", "salud-y-estetica", "Salud y", "Estética",
          "smile-portrait.webp",
          "Diseñar una sonrisa es un tratamiento que se utiliza para modificar la posición, el tamaño, la forma y el color de los dientes. Para lograr la belleza del rostro se deben considerar las encías y los labios. «La sonrisa es la luz de nuestro rostro, lo que nos abre muchas puertas, genera aptitudes positivas y nos alisa el camino para llegar a los demás».",
          "contacto.html#formulario", "Contáctanos", False),
        ("05", "postura-corporal", "Postura", "Corporal",
          "back-musculature.webp",
          "El control de la postura de nuestro cuerpo no depende exclusivamente de los músculos, ni del sistema neurovegetativo que los regula, ni tampoco del estado de la columna vertebral. Existen otros sistemas que controlan a distancia el equilibrio postural, como el pie, el ojo y el oído interno, fundamentalmente. Además, la boca, sin ser un controlador de la postura, puede llegar a perturbarla en caso de tener problemas de oclusión.",
          "postura.html", "Más información", True),
        ("06", "odontologia-holistica", "Odontología", "Holística",
          "balance-silhouette.webp",
          "Tratar biológicamente no solo significa actuar sobre el órgano enfermo, sino tratar al paciente en su totalidad como unidad de cuerpo, mente y alma. Esto permite testear en el paciente los planos estructural, químico, psíquico y energético, identificando los bloqueos que en ellos se están produciendo para poder corregirlos con el tratamiento adecuado.",
          "contacto.html#formulario", "Contáctanos", False),
    ]
    rows = ''
    for num, anchor, kicker, title, img, desc, href, cta, info in services:
        reverse = ' editorial-row--reverse' if int(num) % 2 == 0 else ''
        btn_class = 'btn--outline' if info else 'btn--primary'
        wa_text = 'Hola, me gustaría recibir información sobre ' + kicker + ' ' + title + '.'
        rows += f'''
        <article class="editorial-row{reverse}" id="{anchor}" data-reveal>
          <div class="editorial-row__media" data-reveal="mask">
            <img src="{IMG}/{img}" alt="{kicker} {title}" loading="lazy" width="1400" height="934">
            <span class="editorial-row__num" aria-hidden="true">{num}</span>
          </div>
          <div>
            <span class="editorial-row__kicker">{kicker}</span>
            <h2 class="display display--sm editorial-row__title">{title}</h2>
            <p class="editorial-row__text">{desc}</p>
            <div class="editorial-row__actions">
              <a class="btn btn--sm {btn_class}" href="{href}">{cta} <span class="btn__arrow" aria-hidden="true">→</span></a>
              <a class="btn btn--sm btn--glass" style="color:var(--navy-900);background:rgba(23,105,170,.07);border-color:rgba(16,44,80,.16)" href="{wa_link(wa_text)}" target="_blank" rel="noopener">{WA_ICON} Consultar</a>
            </div>
          </div>
        </article>'''

    body = f'''
<main id="contenido">
  <section class="hero hero--sub">
    <div class="hero__bg" data-parallax="0.08"><img src="{IMG}/clinic-main.webp" alt="Consulta dental moderna con silla y equipamiento" fetchpriority="high" width="1600" height="1069"></div>
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="hero__veil" aria-hidden="true"></div>
    <div class="shell hero__inner">
      <div>
        <span class="eyebrow eyebrow--light">Especialidades · Odontokinética</span>
        <h1 class="hero__title">Servicios <em>integrales</em></h1>
        <p class="hero__lead">Seis áreas de atención que confluyen en una misma visión: estabilidad articular, estética dentofacial y equilibrio postural, con tratamientos personalizados para cada paciente.</p>
        <div class="hero__actions">
          <a class="btn btn--gold" href="contacto.html">Agendar cita <span class="btn__arrow" aria-hidden="true">→</span></a>
          <a class="btn btn--glass" href="{wa_link()}" target="_blank" rel="noopener">{WA_ICON} WhatsApp</a>
        </div>
      </div>
      <div class="hero__compose">
        <div class="hero__ring" aria-hidden="true"></div>
        <div class="media-stage__main" data-reveal="mask" style="aspect-ratio:4/4.6;width:min(340px,80%);margin-left:auto">
          <img src="{IMG}/dentist-patient.webp" alt="Dentista conversando con el paciente en una consulta moderna" fetchpriority="high" width="1400" height="1050">
        </div>
        <div class="glass-chip glass-chip--top">
          <span class="glass-chip__icon" aria-hidden="true">06</span>
          <span><strong>Especialidades</strong><small>Atención personalizada</small></span>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="shell"><div class="editorial-rows">{rows}</div></div>
  </section>

  {cta_band('Hablemos del tratamiento que necesitas', 'Cada caso se evalúa de manera individual. Contáctanos por teléfono, correo o WhatsApp para agendar tu cita.', 'dentist-patient.webp')}
</main>'''

    write_page("servicios.html", head("Servicios | Odontokinética | Dra. Yazmín Vivian Carlos",
                                      "Equilibrio neuromuscular, Ortopedia Maxilar, Ortodoncia Contemporánea, Salud y Estética, Postura Corporal y Odontología Holística.",
                                      "servicios.html", "clinic-main.webp") + header("servicios.html") + body + footer())


# ============================================================================
# PÁGINA 5 — CONTACTO
# ============================================================================
def build_contacto() -> None:
    body = f'''
<main id="contenido">
  <section class="hero hero--sub">
    <div class="hero__bg" data-parallax="0.08"><img src="{IMG}/clinic-suite.webp" alt="Espacio de consulta de Odontokinética" fetchpriority="high" width="1400" height="934"></div>
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="hero__veil" aria-hidden="true"></div>
    <div class="shell hero__inner">
      <div>
        <span class="eyebrow eyebrow--light">Ubicación y agenda</span>
        <h1 class="hero__title">Estamos para <em>atenderte</em></h1>
        <p class="hero__lead">{ADDRESS}</p>
        <div class="hero__actions">
          <a class="btn btn--gold" href="{PHONE_HREF}">{PHONE_DISPLAY} <span class="btn__arrow" aria-hidden="true">→</span></a>
          <a class="btn btn--glass" href="{wa_link()}" target="_blank" rel="noopener">{WA_ICON} WhatsApp</a>
        </div>
      </div>
      <div class="hero__compose">
        <div class="hero__ring" aria-hidden="true"></div>
        <div class="media-stage__main" data-reveal="mask" style="aspect-ratio:4/4.6;width:min(340px,80%);margin-left:auto">
          <img src="{IMG}/clinic-light.webp" alt="Consulta dental luminosa" fetchpriority="high" width="1400" height="934">
        </div>
        <div class="glass-chip glass-chip--bottom">
          <span class="glass-chip__icon glass-chip__icon--gold" aria-hidden="true">✦</span>
          <span><strong>Previa cita</strong><small>Lunes a sábado</small></span>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--white">
    <div class="mesh-grid" aria-hidden="true"></div>
    <div class="shell">
      <div class="contact-panel" data-reveal="scale">
        <div class="contact-panel__info">
          <span class="eyebrow eyebrow--light">Datos de contacto</span>
          <h2 class="display display--sm display--light" style="margin-top:16px">Agenda tu <em>cita</em></h2>
          <div class="contact-info-list">
            <div class="contact-info-list__item">
              <span class="contact-info-list__tag" aria-hidden="true">◎</span>
              <span><strong>Dirección</strong>{ADDRESS}</span>
            </div>
            <a href="{PHONE_HREF}">
              <span class="contact-info-list__tag" aria-hidden="true">☎</span>
              <span><strong>Teléfono de oficina</strong>{PHONE_DISPLAY}</span>
            </a>
            <a href="{wa_link()}" target="_blank" rel="noopener">
              <span class="contact-info-list__tag" aria-hidden="true">✆</span>
              <span><strong>WhatsApp</strong>+52 55-6110-3410</span>
            </a>
            <a href="{MAIL}">
              <span class="contact-info-list__tag" aria-hidden="true">✉</span>
              <span><strong>Correo electrónico</strong>{EMAIL}</span>
            </a>
          </div>

          <div class="hours-flow">
            <span class="hours-flow__tag">Previa cita</span>
            <h3 class="hours-flow__title">Horario de consulta</h3>
            <ul>
              <li><span>Lunes a viernes (mañana)</span><strong>9:00 a 14:00 hrs.</strong></li>
              <li><span>Lunes a viernes (tarde)</span><strong>16:00 a 19:00 hrs.</strong></li>
              <li><span>Sábados</span><strong>9:00 a 14:00 hrs.</strong></li>
            </ul>
          </div>

          <a class="btn btn--gold btn--block" style="margin-top:26px" href="{wa_link()}" target="_blank" rel="noopener">
            {WA_ICON} Escribir por WhatsApp <span class="btn__arrow" aria-hidden="true">→</span>
          </a>
        </div>

        <div class="contact-panel__form" id="formulario">
          <span class="eyebrow">Escríbenos</span>
          <h2 class="display display--sm" style="margin-top:16px">¿Tienes dudas o <em>comentarios</em>?</h2>
          <p class="lead" style="margin-top:14px;font-size:15px">Completa el formulario y te responderemos en breve. Al enviarlo podrás hacer llegar tu mensaje directamente por correo electrónico o por WhatsApp.</p>

          <form id="contact-form" class="form-grid" novalidate>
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

      <div class="map-frame" style="margin-top:28px" data-reveal>
        <iframe src="{MAP_EMBED}" title="Mapa de ubicación de Odontokinética en Río Mixcoac, Actipan del Valle, Ciudad de México" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
      </div>
      <a class="map-link" href="{MAP_LINK}" target="_blank" rel="noopener">Abrir indicaciones en Google Maps <span aria-hidden="true">→</span></a>
    </div>
  </section>

  {cta_band('Prefieres hablar con nosotros', 'Llámanos al {phone} o escríbenos por WhatsApp al +52 55-6110-3410.'.format(phone=PHONE_DISPLAY), 'clinic-detail.webp')}
</main>'''

    write_page("contacto.html", head("Contacto | Odontokinética | Dra. Yazmín Vivian Carlos",
                                     "Dirección, teléfono 55-5534-0400, WhatsApp +52 55-6110-3410, correo, mapa y horarios de consulta de Odontokinética en Ciudad de México.",
                                     "contacto.html", "clinic-suite.webp") + header("contacto.html") + body + footer())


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
