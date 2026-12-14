# cambrils.si

Guía ciudadana de Cambrils (ES / CA / EN). Web estática generada con Python, sin WordPress.

- `python3 _gen/build.py` genera todas las páginas en la raíz del repositorio.
- `_gen/sights.py`, `content*.py`: textos de las secciones, monumentos, historia, personajes, barrios y el capítulo propio de El Port.
- `_gen/g/*.txt`, `data.py`, `fichas.py`: directorio de negocios y zonas.
- Cada lunes: `python3 _gen/fetch_agenda.py` (agenda de cambrils.cat y cambrils-turisme.com) y `python3 _gen/fetch_guardias.py` (farmacias de guardia del COFT), luego `build.py`.
- Fotos en `img/` con sus créditos en `_gen/meta/img.json` (Wikimedia Commons).
- Se publica desde la rama `cambrils-si` en Hostinger, carpeta `site/` de cambrils.si.
