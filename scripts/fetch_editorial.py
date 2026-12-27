"""Descarga y optimiza fotografías editoriales libres de Unsplash para Odontokinética.
Licencia Unsplash: uso comercial gratuito sin atribución obligatoria (créditos en README).
"""
from __future__ import annotations

import io
import urllib.request
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img" / "editorial"
OUT.mkdir(parents=True, exist_ok=True)

# (nombre de archivo, photo ID de Unsplash, ancho de descarga, ancho final, calidad WebP)
PHOTOS = [
    # Hero / fondos editoriales a pantalla amplia
    ("hero-tmj-xray",        "photo-1763198302194-86616d1cc75a", 2200, 2000, 84),
    ("hero-skeleton-xray",   "photo-1763198302535-265c44183bcb", 2200, 2000, 84),
    ("posture-xray",         "photo-1763198302243-51142ba5b24a", 2000, 1800, 84),
    ("torso-xray",           "photo-1763198302249-db661c45bf7d", 1600, 1400, 82),
    ("feet-xray",            "photo-1763198302090-76a6ca09ebd3", 1400, 1200, 82),
    ("skull-cervical",       "photo-1637781930945-090e6672b750", 1600, 1400, 83),
    ("skull-dark",           "photo-1673251672498-237773856ace", 1600, 1400, 83),
    ("skeleton-sky",         "photo-1760659905722-467f7430a252", 1600, 1400, 83),
    ("skeleton-anatomy",     "photo-1508387027939-27cccde53673", 1600, 1400, 82),

    # Consulta y práctica clínica
    ("clinic-main",          "photo-1629909613654-28e377c37b09", 1800, 1600, 84),
    ("clinic-detail",        "photo-1643660526741-094639fbe53a", 1600, 1400, 83),
    ("clinic-light",         "photo-1598256989800-fe5f95da9787", 1600, 1400, 83),
    ("clinic-suite",         "photo-1643660527098-559f89e45a92", 1600, 1400, 83),
    ("dental-xray-review",   "photo-1777444969135-caf869407707", 1600, 1400, 83),

    # Ortodoncia, ortopedia y estética dental
    ("braces-model",         "photo-1720685193942-5a1c5ac7fd80", 1600, 1400, 83),
    ("braces-detail",        "photo-1720685193964-4529228a33c1", 1600, 1400, 83),
    ("implant-model",        "photo-1593022356769-11f762e25ed9", 1600, 1400, 83),
    ("dental-hands",         "photo-1775630159225-362225844076", 1600, 1400, 83),
    ("smile-close",          "photo-1677026010083-78ec7f1b84ed", 1600, 1400, 84),
    ("smile-portrait",       "photo-1567516364473-233c4b6fcfbe", 1600, 1400, 83),

    # Postura, biomecánica y bienestar
    ("posture-therapy",      "photo-1768507423533-b87b62769758", 1600, 1400, 83),
    ("back-care",            "photo-1699523229208-be1e1dd9252d", 1600, 1400, 83),
    ("balance-silhouette",   "photo-1544367567-0f2fcb009e0b", 1800, 1600, 84),
    ("wellness-movement",    "photo-1552196563-55cd4e45efb3", 1600, 1400, 83),
    ("stretch-posture",      "photo-1581122584612-713f89daa8eb", 1600, 1400, 83),
    ("bare-foot",            "photo-1637662722004-68be528ef359", 1400, 1200, 82),
    ("foot-care",            "photo-1675159364615-38e1f6b62282", 1400, 1200, 82),

    # Segunda tanda: anatomía muscular, diagnóstico por imagen y pacientes
    ("back-musculature",     "photo-1716996236828-18583f5abe5d", 1600, 1400, 83),
    ("woman-xrays",          "photo-1746109970085-b71d7e48ca2e", 1600, 1400, 83),
    ("dental-lightbox",      "photo-1588776814546-1ffcf47267a5", 1600, 1400, 83),
    ("dentist-patient",      "photo-1777331903190-341a3dd0441b", 1600, 1400, 83),
    ("dental-exam",          "photo-1606811971618-4486d14f3f99", 1600, 1400, 83),
    ("balance-foot",         "photo-1561049501-e1f96bdd98fd", 1600, 1400, 83),
    ("balance-board",        "photo-1541757088-906d4dcd1a0f", 1600, 1400, 83),
    ("implant-demo",         "photo-1777445826358-f95518f49b44", 1600, 1400, 83),
    ("child-dental",         "photo-1758205308172-fc864545dcf7", 1600, 1400, 83),
    ("child-smile",          "photo-1706307121034-81829ec35a0d", 1600, 1400, 83),
    ("adult-smile",          "photo-1544507888-56d73eb6046e", 1600, 1400, 83),
    ("skull-bnw",            "photo-1648025487795-2f7bd6d620bf", 1600, 1400, 83),
]

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; OdontokineticaAssets/1.0)"}

for name, photoid, dl_w, final_w, quality in PHOTOS:
    url = f"https://images.unsplash.com/{photoid}?auto=format&fit=max&w={dl_w}&q=90"
    req = urllib.request.Request(url, headers=HEADERS)
    data = urllib.request.urlopen(req, timeout=40).read()
    im = Image.open(io.BytesIO(data)).convert("RGB")
    if im.width > final_w:
        im = im.resize((final_w, round(im.height * final_w / im.width)), Image.Resampling.LANCZOS)
    target = OUT / f"{name}.webp"
    im.save(target, "WEBP", quality=quality, method=6)
    print(f"{name:24s} {im.width:4d}x{im.height:<4d} {target.stat().st_size:7d} bytes")
