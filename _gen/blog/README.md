# Blog de la guía

Cada tres días se publican **2 artículos nuevos** en castellano, catalán e inglés. Ningún artículo se borra:
todos siguen en `/blog/` (archivo ordenado por meses, también cuando cambia el mes) y los 3 últimos salen en la portada.

## Cómo añadir los artículos de la tanda
1. Si ya hay archivos con la fecha de hoy (hora de Madrid) en `_gen/blog/posts/`, no hagas nada.
2. Crea dos archivos `_gen/blog/posts/AAAA-MM-DD-slug.json` (slug en minúsculas, sin acentos, con guiones; el campo
   `slug` es igual al nombre del archivo sin `.json`). Campos:
   - `date`: AAAA-MM-DD (hoy, hora de Madrid)
   - `img`: clave de una foto de la web (las de `kit.IMG` que existen; lista con
     `cd _gen && python3 -I -c "import kit; print([k for k in kit.IMG if kit.has(k)])"`). El crédito sale solo.
     Elige una que muestre de verdad lo que cuenta el artículo y, si se puede, que no se haya usado en artículos recientes.
   - `alt`, `title`, `lead`: objetos `{"es": ..., "ca": ..., "en": ...}`
   - `body`: `{"es": [...], "ca": [...], "en": [...]}`. Cada elemento es un párrafo. `"## "` al principio = subtítulo;
     `"- "` = punto de lista; `**negrita**`; enlaces `[texto](/ruta/)` con la ruta del idioma correspondiente
     (castellano `/…`, catalán `/ca/…`, inglés `/en/…`). Comprueba que las rutas existen en el repo.
3. Una tanda = **un artículo de actualidad** (agenda de los próximos días o de temporada, a partir de
   `_gen/data/agenda_raw.json` y sus traducciones) y **un artículo de fondo** (historia, patrimonio, naturaleza, playas,
   gastronomía, barrios, rutas, vida práctica…), con tema distinto de los ya publicados.
4. 350-650 palabras por idioma. Solo datos verdaderos: los textos y datos que ya hay en `_gen/` (fichas de «Qué ver»,
   historia, guías, agenda oficial) y fuentes fiables (ayuntamiento, turismo oficial, Wikipedia/Viquipèdia).
   No inventes nombres, fechas, horarios, precios ni cifras. Si algo no se puede confirmar, no se pone.
   No menciones negocios que no estén en el directorio de la web.
5. Genera la web completa: `cd _gen && python3 -I build.py` (escribe /blog/, /ca/blog/, /en/blog/, las páginas de los
   artículos, el bloque de la portada y el sitemap).
