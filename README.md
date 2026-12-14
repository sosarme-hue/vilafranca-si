# calafell.si

Guía ciudadana de Calafell y Segur de Calafell (ES / CA / EN). Web estática generada con Python, sin WordPress.

- `python3 _gen/build.py` genera todas las páginas en la raíz del repositorio.
- `_gen/sights.py`, `content*.py`: textos de las secciones, monumentos, historia, personajes, barrios y el capítulo propio de Segur de Calafell.
- `_gen/g/*.txt`, `data.py`, `fichas.py`: directorio de negocios y zonas.
- Cada lunes: `python3 _gen/fetch_agenda.py` (agenda de calafell.cat y visit.calafell.cat) y `python3 _gen/fetch_guardias.py` (farmacias de guardia del COFT), luego `build.py`.
- Fotos en `img/` con sus créditos en `_gen/meta/img.json` (Wikimedia Commons).
- Se publica desde la rama `calafell-si` en Hostinger, carpeta `site/` de calafell.si.
