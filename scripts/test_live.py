"""Verificación final contra la URL pública de GitHub Pages."""
from playwright.sync_api import sync_playwright

BASE = "https://ventasymarketing60-design.github.io/odontokinetica/"
PAGES = ["", "orthokinetica.html", "postura.html", "servicios.html", "contacto.html"]
EXPECTED_OG = BASE + "assets/og/odontokinetica-og.jpg"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    errors = 0
    for width in (375, 1440):
        ctx = browser.new_context(viewport={"width": width, "height": 900})
        for path in PAGES:
            page = ctx.new_page()
            console, bad = [], []
            page.on("console", lambda m: console.append(m.text) if m.type == "error" else None)
            page.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
            page.goto(BASE + path, wait_until="load", timeout=45000)
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(500)
            m = page.evaluate("""() => ({
              overflow: document.documentElement.scrollWidth > window.innerWidth,
              broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src')),
              og: document.querySelector('meta[property="og:image"]')?.content,
              ogTitle: document.querySelector('meta[property="og:title"]')?.content,
              ogDesc: document.querySelector('meta[property="og:description"]')?.content,
              twitter: document.querySelector('meta[name="twitter:card"]')?.content,
              title: document.title
            })""")
            ok = (not console and not bad and not m["overflow"] and not m["broken"]
                  and m["og"] == EXPECTED_OG
                  and m["ogTitle"] == "Odontokinética | Dra. Yazmín Vivian Carlos"
                  and m["ogDesc"] == "Especialistas en Orthokinética, ortodoncia y equilibrio postural"
                  and m["twitter"] == "summary_large_image")
            errors += 0 if ok else 1
            print(f"[{width}px] {path or '(root)'}", "OK" if ok else "ERROR",
                  "consola:", console[:2], "HTTP:", bad[:2], "imágenes:", m["broken"][:2],
                  "overflow:", m["overflow"], "OG:", m["og"] == EXPECTED_OG)
            page.close()
        ctx.close()
    browser.close()
print("ERRORES:", errors)
