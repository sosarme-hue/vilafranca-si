# vilafranca.si

Guía ciudadana de Vilafranca del Penedès en HTML estático (ES / CA / EN).

- `_gen/` contiene el generador en Python. `python3 _gen/build.py` regenera todas las páginas en la raíz del repo.
- `python3 _gen/fetch_agenda.py _gen/data/agenda_raw.json` descarga la agenda oficial de Turisme de Vilafranca (turismevilafranca.com/agenda).
- La actualización semanal la hace una tarea programada: agenda → build → commit → despliegue Git en Hostinger.
- Fichas de negocios: `_gen/fichas.json` (verificadas con datos de Google, diciembre de 2026).
- Fotos: Wikimedia Commons y Unsplash, con autor y licencia en /creditos-de-las-fotos/.

No guardes claves ni contraseñas en este repositorio.
