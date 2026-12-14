# salou.si

Guía ciudadana de Salou, Vila-seca y La Pineda (ES / CA / EN). Web estática generada con Python.

- `_gen/`: generador. `python3 _gen/build.py` escribe todas las páginas en la raíz del repositorio.
- `_gen/g/*.txt`: datos del directorio (Google Maps, diciembre de 2026). `python3 _gen/data.py` crea `_gen/fichas.json`.
- `_gen/sights.py`, `content*.py`: textos de las secciones, monumentos, historia, barrios y Vila-seca y La Pineda.
- `img/`: fotos de Wikimedia Commons (autor y licencia en `_gen/meta/img.json` y en /creditos-de-las-fotos/).
- `enviar.php`: formularios. El destinatario se guarda en el servidor (`vf-config.php`, fuera del repositorio).

Se publica en Hostinger con despliegue Git desde la rama `main`.
