"""Comprueba enlaces locales, imágenes, IDs y metadatos de las cinco páginas."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "orthokinetica.html", "postura.html", "servicios.html", "contacto.html"]
REQUIRED_META = [
    "og:title", "og:description", "og:url", "og:image", "og:type",
    "og:image:width", "og:image:height", "twitter:card", "twitter:image",
]


class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.attrs: list[tuple[str, dict]] = []
        self.ids: list[str] = []
        self.metas: dict[str, str] = {}

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.append(d["id"])
        if tag == "meta":
            key = d.get("property") or d.get("name")
            if key:
                self.metas[key] = d.get("content", "")
        self.attrs.append((tag, d))


def main():
    errors = 0
    for page in PAGES:
        p = Parser()
        raw = (ROOT / page).read_text(encoding="utf-8")
        p.feed(raw)
        missing, ext, anchors = [], [], []
        for _tag, d in p.attrs:
            for attr in ("src", "href"):
                v = d.get(attr, "")
                if not v or v.startswith(("#", "data:", "mailto:", "tel:")):
                    if v.startswith("#"):
                        anchors.append(v[1:])
                    continue
                u = urlparse(v)
                if u.scheme in ("http", "https"):
                    ext.append(v)
                    continue
                target = ROOT / unquote(u.path)
                if not target.exists():
                    missing.append(v)
        dup = sorted({i for i in p.ids if p.ids.count(i) > 1})
        bad_anchors = [a for a in anchors if a and a not in p.ids]
        bad_meta = [m for m in REQUIRED_META if not p.metas.get(m)]
        ok = not (missing or dup or bad_anchors or bad_meta)
        errors += 0 if ok else 1
        print(f"{page}: {'OK' if ok else 'ERRORES'}")
        if missing: print("  recursos ausentes:", missing)
        if dup: print("  IDs duplicados:", dup)
        if bad_anchors: print("  anclas rotas:", bad_anchors)
        if bad_meta: print("  metadatos ausentes:", bad_meta)
        print("  og:title:", p.metas.get("og:title"))
        print("  og:description:", p.metas.get("og:description"))
        print("  og:image:", p.metas.get("og:image"))
        print("  og:url:", p.metas.get("og:url"))
        print("  twitter:card:", p.metas.get("twitter:card"))
        print("  enlaces externos:", len(ext))
    print("TOTAL ERRORES:", errors)
    raise SystemExit(errors)


if __name__ == "__main__":
    main()
