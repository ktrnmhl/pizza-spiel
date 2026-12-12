"""Baut die iPad-Web-Apps:
pizza-spiel.html -> docs/index.html, kuchen/kuchen-spiel.html -> docs/kuchen/index.html,
geschenke/geschenke-spiel.html -> docs/geschenke/index.html.

Aufruf: erst in docs/sw.js, docs/kuchen/sw.js bzw. docs/geschenke/sw.js die VERSION hochzählen, dann python3 build.py.
Die Versionsnummer steht klein unten in der Mitte des Spiels.
"""
from pathlib import Path

here = Path(__file__).parent
APP = """<meta charset="utf-8">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Pizza backen">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#ff8c42">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="apple-touch-icon.png">"""

SW = """<script>
if ('serviceWorker' in navigator) {
  const hadSW = !!navigator.serviceWorker.controller;
  navigator.serviceWorker.register('sw.js', { updateViaCache: 'none' }).then(r => r.update()).catch(() => {});
  // Kommt eine neue Fassung an, einmal neu laden
  let reloaded = false;
  navigator.serviceWorker.addEventListener('controllerchange', () => { if (hadSW && !reloaded) { reloaded = true; location.reload(); } });
}
</script>
</body>"""

import re


def build(src_path, out_dir, title, theme):
    src = src_path.read_text(encoding="utf-8")
    app = APP.replace("Pizza backen", title).replace("#ff8c42", theme)
    assert src.count('<meta charset="utf-8">') == 1 and src.count("</body>") == 1
    ver = re.search(r"VERSION = '([^']+)'", (out_dir / "sw.js").read_text(encoding="utf-8")).group(1)
    page = src.replace("__VER__", ver).replace('<meta charset="utf-8">', app).replace("</body>", SW)
    (out_dir / "index.html").write_text(page, encoding="utf-8")
    print(f"{out_dir.relative_to(here)}/index.html geschrieben ({ver})")


build(here / "pizza-spiel.html", here / "docs", "Pizza backen", "#ff8c42")
build(here / "kuchen" / "kuchen-spiel.html", here / "docs" / "kuchen", "Kuchen backen", "#ff8fb8")
build(here / "geschenke" / "geschenke-spiel.html", here / "docs" / "geschenke", "Geschenke", "#4d8ff7")
