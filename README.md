# Odontokinética — Dra. Yazmín Vivian Carlos

Rediseño completo del sitio oficial: cinco páginas independientes con identidad visual azul premium, contenido real de `odontokinetica.com` y fotografías originales optimizadas.

## URL pública

https://ventasymarketing60-design.github.io/odontokinetica/

## Estructura

| Página | Archivo | Contenido |
| --- | --- | --- |
| Inicio | `index.html` | Hero, Orthokinética, dra. Yazmín Vivian Carlos, misión/visión/valores, servicios destacados, salud articular, datos y confianza profesional |
| Orthokinética | `orthokinetica.html` | Filosofía y significado, DTM y síntomas, tratamiento, Férula Orthokinética, niños y adultos |
| Postura | `postura.html` | Posturología, diagrama ojo–boca–pie, enfoque terapéutico, receptores, bioquímica y plataforma de Lizard |
| Servicios | `servicios.html` | Las seis especialidades en fichas individuales con imagen y acceso a información o contacto |
| Contacto | `contacto.html` | Dirección, teléfono, WhatsApp, correo, mapa, horarios y formulario validado |

Recursos:
- `assets/img/` — 27 fotografías y logotipos originales de `odontokinetica.com`, optimizados (4,18 MB → 0,98 MB).
- `assets/og/odontokinetica-og.jpg` — portada Open Graph de 1200 × 630 px con la identidad azul y el logo original.
- `assets/css/main.css` — sistema de diseño (Cormorant Garamond + DM Sans, paleta azul y champagne, animaciones y responsive).
- `assets/js/main.js` — menú móvil, revelados al scroll, parallax discreto, transiciones entre páginas y validación del formulario.
- `404.html` — redirecciona las rutas antiguas `.php` a las nuevas páginas.

## Metadatos sociales

Presentes en el HTML inicial de las cinco páginas: `og:title`, `og:description`, `og:image` (URL absoluta HTTPS de 1200 × 630), `og:url`, `og:type=website`, `twitter:card=summary_large_image`, además de datos estructurados JSON-LD (`Dentist`).

## Mantenimiento

```bash
python scripts/validate.py                 # enlaces, imágenes, IDs y metadatos
python scripts/test_browser.py             # responsive, menú, navegación y formulario (requiere servidor en :8765)
python scripts/build.py                    # regenera el HTML desde las plantillas
python scripts/prepare_assets.py           # optimiza imágenes y regenera la portada OG
```

El formulario valida los campos en el navegador y prepara el mensaje para enviarlo realmente por correo (`mailto:dra.yazvivian@gmail.com`) o por WhatsApp (`+52 55-6110-3410`), sin depender de servicios de terceros.
