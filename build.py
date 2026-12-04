"""Baut aus pizza-spiel.html die iPad-Web-App in docs/index.html.

Aufruf: python3 build.py
Danach in docs/sw.js die VERSION hochzählen, damit das iPad die neue Fassung lädt.
"""
from pathlib import Path

here = Path(__file__).parent
src = (here / "pizza-spiel.html").read_text(encoding="utf-8")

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

assert src.count('<meta charset="utf-8">') == 1 and src.count("</body>") == 1
page = src.replace('<meta charset="utf-8">', APP).replace("</body>", SW)
(here / "docs" / "index.html").write_text(page, encoding="utf-8")
print("docs/index.html geschrieben")
