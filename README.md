# El Automóvil · Enciclopedia ilustrada

**Web:** https://rusben.github.io/car/

Versión actualizada de la [Enciclopedia Interactiva del Automóvil](https://rusben.github.io/elautomovil/): una web estática y adaptable a móvil que explica cómo funciona un coche, desde el Benz Patent-Motorwagen de 1886 hasta el coche eléctrico y la conducción autónoma.

## Contenido

| # | Capítulo | Temas |
|---|----------|-------|
| 01 | Historia | Benz Patent-Motorwagen, Ford T, el coche del siglo XXI |
| 02 | El motor | Ciclo de cuatro tiempos, bloque y culata, pistón y biela, cigüeñal, distribución, lubricación y refrigeración, diésel |
| 03 | Alimentación y escape | Carburador, inyección electrónica, common rail, colectores, turbo, catalizador |
| 04 | Sistema eléctrico | Batería, alternador, encendido, bobinas, motor de arranque y start-stop |
| 05 | Transmisión | Embrague, caja manual, automática y doble embrague, diferencial, dirección |
| 06 | Frenos, suspensión y ruedas | Frenos, ABS y ESP, suspensión McPherson, amortiguadores, neumáticos |
| 07 | Seguridad | Cinturón, airbag, reposacabezas, estructura y Euro NCAP |
| 08 | El coche de hoy | Coche eléctrico, batería de tracción, híbridos, ADAS, conducción autónoma |

## Imágenes

Todas las imágenes proceden de [Wikimedia Commons](https://commons.wikimedia.org) y tienen licencia libre (CC BY, CC BY-SA, CC0 o dominio público). El autor, la licencia y el enlace a la ficha original aparecen bajo cada imagen y en la sección **Créditos y licencias** de la web. Los datos están en [`data/credits.json`](data/credits.json).

## Estructura

```
index.html          Página generada (no editar a mano)
css/style.css       Estilos (tema claro/oscuro automático)
js/main.js          Navegación activa, barra de progreso y visor de imágenes
img/                Imágenes descargadas de Wikimedia Commons
data/credits.json   Autor, licencia y origen de cada imagen
tools/content.py    Textos de la enciclopedia
tools/template.html Plantilla HTML
tools/build.py      Genera index.html a partir de content.py + credits.json
tools/fetch_images.py  Descarga las imágenes y sus metadatos de Commons
tools/commons_search.py Busca imágenes con licencia libre en Commons
source/             Textos extraídos de la web original (referencia)
```

## Editar y regenerar

```bash
# 1. Editar textos en tools/content.py (o añadir imágenes en IMAGES de tools/fetch_images.py)
python3 tools/fetch_images.py   # solo si cambian las imágenes
python3 tools/build.py          # regenera index.html
python3 -m http.server          # vista previa en http://localhost:8000
```

Se publica automáticamente con **GitHub Pages** desde la rama `main`.

## Licencia

- Textos: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es).
- Código: MIT.
- Imágenes: cada una con su propia licencia, indicada en la web y en `data/credits.json`.
