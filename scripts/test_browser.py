"""Pruebas funcionales y responsive con Playwright (Chromium)."""
from __future__ import annotations

import sys
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

BASE = "http://localhost:8765"
PAGES = ["index.html", "orthokinetica.html", "postura.html", "servicios.html", "contacto.html"]
WIDTHS = [375, 768, 1440]


def main() -> int:
    errors: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for width in WIDTHS:
            context = browser.new_context(viewport={"width": width, "height": 900})
            for page_name in PAGES:
                page = context.new_page()
                console_errors: list[str] = []
                failed: list[str] = []
                page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
                page.on("response", lambda r: failed.append(f"{r.status} {r.url}") if r.status >= 400 else None)
                page.goto(f"{BASE}/{page_name}", wait_until="load")
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                page.wait_for_timeout(500)
                metrics = page.evaluate("""() => ({
                  overflow: document.documentElement.scrollWidth > window.innerWidth,
                  scrollWidth: document.documentElement.scrollWidth,
                  innerWidth: window.innerWidth,
                  brokenImgs: [...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src')),
                  title: document.title,
                  og: document.querySelector('meta[property="og:image"]')?.content,
                  wa: [...document.querySelectorAll('a[href*="wa.me"]')].every(a => a.href.includes('525561103410')),
                  phone: [...document.querySelectorAll('a[href^="tel:"]')].every(a => a.href.includes('525555340400'))
                })""")
                label = f"[{width}px] {page_name}"
                if console_errors: errors.append(f"{label} consola: {console_errors}")
                if failed: errors.append(f"{label} HTTP: {failed}")
                if metrics["overflow"]: errors.append(f"{label} desbordamiento horizontal {metrics['scrollWidth']}>{metrics['innerWidth']}")
                if metrics["brokenImgs"]: errors.append(f"{label} imágenes rotas: {metrics['brokenImgs']}")
                if not metrics["wa"] or not metrics["phone"]: errors.append(f"{label} enlaces de contacto incorrectos")
                print(label, "OK" if not (console_errors or failed or metrics["overflow"] or metrics["brokenImgs"]) else "ERRORES")

                if width == 375 and page_name == "index.html":
                    toggle = page.locator(".menu-toggle")
                    assert toggle.is_visible(), "botón de menú móvil no visible"
                    toggle.click()
                    page.wait_for_timeout(500)
                    assert toggle.get_attribute("aria-expanded") == "true"
                    assert page.locator(".mobile-menu.is-open").is_visible()
                    assert page.locator(".mobile-nav a").count() == 5
                    print("  menú móvil: ABIERTO correctamente")
                    page.locator('.mobile-nav a[href="postura.html"]').click()
                    page.wait_for_url("**/postura.html")
                    print("  navegación móvil → postura.html: OK")
                    page.close()
                    continue
                page.close()
            context.close()

        # Formulario de contacto
        context = browser.new_context(viewport={"width": 1440, "height": 900})
        page = context.new_page()
        page.goto(f"{BASE}/contacto.html", wait_until="load")
        page.locator('#contact-form button[type="submit"]').click()
        errs = page.locator(".field.is-invalid").count()
        if errs != 5:
            errors.append(f"formulario: se esperaban 5 campos inválidos, se obtuvieron {errs}")
        page.fill("#nombre", "Ana Pérez")
        page.fill("#telefono", "55 1234 5678")
        page.fill("#correo", "ana@ejemplo.com")
        page.select_option("#servicio", "Generar cita")
        page.fill("#comentarios", "Me gustaría agendar una valoración de Orthokinética.")
        page.locator('#contact-form button[type="submit"]').click()
        visible = page.locator("#form-result.is-visible").count() == 1
        wa_href = page.locator("#form-wa-btn").get_attribute("href")
        if not visible or "Ana" not in wa_href:
            errors.append("formulario: panel de envío o enlace WhatsApp incorrecto")
        print("formulario validación y envío:", "OK" if visible and "Ana" in wa_href else "ERROR")
        context.close()
        browser.close()

    print("ERRORES TOTALES:", len(errors))
    for e in errors:
        print(" -", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
