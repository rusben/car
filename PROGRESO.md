# Estado del trabajo (interrumpido por apagado)

Objetivo: web moderna basada en https://rusben.github.io/elautomovil/ con fotos libres de Wikimedia Commons,
publicada en repo público github.com/rusben/car con README y GitHub Pages activado.

Hecho:
- source/textos_originales.txt: texto extraído de las páginas originales.
- tools/commons_search.py: búsqueda de imágenes con licencia libre.
- tools/fetch_images.py: descarga las imágenes elegidas (diccionario IMAGES) y genera data/credits.json.

Pendiente:
1. Arreglar fetch_images.py: el nombre de fichero sale mal porque la URL lleva "?utm_..." (quitar query antes de sacar la extensión); se cortó en "airbag" por 429 (rate limit) -> volver a ejecutar.
2. Escribir index.html + css/js con los capítulos: historia, motor, alimentación, sistema eléctrico, transmisión, frenos/suspensión/ruedas, seguridad, coche eléctrico/híbrido/ADAS, créditos.
3. README.md, crear repo público rusben/car (no hay `gh`; SSH a GitHub funciona), push y activar GitHub Pages.
