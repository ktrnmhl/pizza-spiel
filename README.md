# Pizza backen

Pizza-Belegspiel für Kinder ab 4 Jahren, gemacht fürs iPad. Comic-Stil, nichts zu lesen. Läuft nach dem ersten Öffnen auch offline.

**Spielen:** https://ktrnmhl.github.io/pizza-spiel/

Aufs iPad: Link in Safari öffnen → Teilen → „Zum Home-Bildschirm“.

## So wird gespielt
- Tomatensauce: Schüssel auf den Teig ziehen und mit dem Finger verstreichen
- Käse und Mais: über die Pizza wischen, dann wird gestreut
- Mozzarella, Salami, Schinken, Thunfisch, Sardellen, Muscheln, Oliven, Spinat, Basilikum: einzeln auf die Pizza ziehen; zum Entfernen wieder runterziehen
- Pilz, Paprika und Zwiebel: aufs Brett ziehen, dreimal mit dem Finger durchwischen (schneiden), Scheiben auf die Pizza ziehen
- Ofen (oben rechts): backen
- Nach dem Backen kann nicht mehr belegt werden. Der Pizzaroller liegt neben der Pizza: einfach über die Pizza wischen, ein Wischer schneidet sie in acht Stücke
- Teller (erscheint nach dem ersten Schnitt): servieren, ein Gast isst die Pizza Stück für Stück und trinkt sein Wasser, dann fragt das Spiel „Nochmal?“
- Neue Pizza (oben links): antippen

## Kuchen backen (zweites Spiel)

**Spielen:** https://ktrnmhl.github.io/pizza-spiel/kuchen/

T-Rex, Brachiosaurus, Stegosaurus, Triceratops, Ankylosaurus und ein roter Koch-Velociraptor mit Kochmütze backen einen Kuchen, danach feiert der orange Velociraptor Geburtstag.
- Zutaten (Mehl, Zucker, Ei, Butter, Milch, Honig, Schokolade, Erdbeeren, Blaubeeren, Banane, Karotte, Nüsse) nach oben ziehen: die Dinos tun sie in die Schüssel
- Mit dem Finger in der Schüssel rühren, bis alles verrührt ist
- Ofen (oben rechts): Teig kommt in die Form und in den Ofen
- Kuchen verzieren: rosa, Schoko- oder blauen Guss und Streusel darüberwischen; Kerzen, Erdbeeren, Kirschen, Blaubeeren, Sahne, Schokolinsen, Gummibärchen und Zuckerherzen einzeln aufsetzen
- Partyhut (oben rechts): Geburtstagsfeier, Kerzen auspusten, der Kuchen wird in acht Stücke geschnitten, alle essen mit, dann „Nochmal?“

## Geschenke für den T-Rex (drittes Spiel)

**Spielen:** https://ktrnmhl.github.io/pizza-spiel/geschenke/

Der T-Rex hat in Deutschland Geburtstag und bleibt zu Hause zum Schmücken. Brachiosaurus, Triceratops, Stegosaurus und Ankylosaurus reisen zu ihm.
- Möhrentorte: die vier Möhren antippen, sie fliegen in die Schüssel, dann ist die Torte fertig
- Koffer: jeden Koffer antippen, Kleider und Partyhut fliegen hinein und er klappt zu
- Sortieren am Flughafen: Geschenke fahren auf dem Gepäckband in den Bauch vom Flugzeug; jedes in die Kiste mit der gleichen Farbe ziehen (rot, blau, gelb, grün). Falsche Kiste: sie wackelt und das Geschenk hüpft zurück. Danach werden die Kisten eingeladen
- Reise: Flugzeug übers Meer, Schiff ans Ufer, Propellerflugzeug übers Land, Auto zum Haus vom T-Rex (Fahrzeug antippen: es hupt oder wackelt)
- Auspacken: Geschenke antippen, sie gehen auf und eine Stimme sagt, was drin ist; danach Konfetti und „Nochmal?“
- Pfeil (Intro-Szenen): weiter; Haus (oben links): von vorn

## Aufbau
- `pizza-spiel.html`: das Pizza-Spiel (Quelle)
- `kuchen/kuchen-spiel.html`, `kuchen/icon.svg`: das Kuchen-Spiel (Quelle) und sein Icon; ausgeliefert aus `docs/kuchen/`
- `geschenke/geschenke-spiel.html`, `geschenke/icon.svg`: das Geschenke-Spiel (Quelle) und sein Icon; ausgeliefert aus `docs/geschenke/`
- `build.py`: baut daraus die Web-App in `docs/`
- `docs/`: was GitHub Pages ausliefert (Seite, Manifest, Offline-Speicher `sw.js`, Icons)
- `icon.svg`: Vorlage für die App-Icons

Nach einer Änderung: in `docs/sw.js` (Pizza) bzw. `docs/kuchen/sw.js` (Kuchen) bzw. `docs/geschenke/sw.js` (Geschenke) die `VERSION` hochzählen, dann `python3 build.py`. Die Version steht klein unten in der Mitte des Spiels, so sieht man auf dem iPad, ob die neue Fassung angekommen ist. Die Spielseite selbst lädt das iPad immer zuerst frisch aus dem Netz, nur offline kommt sie aus dem Speicher.
