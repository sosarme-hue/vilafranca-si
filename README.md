# Blog de eivissa.si (feed)

Esta rama se despliega en eivissa.si/blog-feed/ (Hostinger git deploy, directory "blog-feed").
El plugin «Eivissa Sí – Blog» lee posts/*.json cada hora y crea o actualiza las entradas en es, ca y en.
Los artículos se acumulan: nunca se borra ninguno.

## Formato de cada artículo (posts/AAAA-MM-DD-slug.json)
- date: "AAAA-MM-DD"; slug: igual que el nombre del archivo sin .json
- status: "publish" (o "draft" para que solo se vea en wp-admin)
- img_id: id de una imagen de la mediateca de eivissa.si (ver /mnt/project-files/eivissa/fotos.json)
- credit: "" (sin créditos de fotos, regla de Alex)
- title, lead: {"es","ca","en"}
- body: {"es": [líneas], "ca": [...], "en": [...]}. Cada línea es un párrafo; "## " = subtítulo; "- " = elemento de lista; **negrita**; [texto](/ruta/).

## Reglas
- 2 artículos cada 3 días: uno de actualidad/agenda (eventos de la propia web: /wp-json/tribe/events/v1/events) y uno de fondo (lugares, historia, playas, gastronomía) de Eivissa, Formentera o Sant Josep.
- 350–650 palabras por idioma. Solo datos verdaderos y comprobados; nada inventado.
- En catalán siempre «Eivissa», nunca «Ibiza».
- Enlaces internos solo a páginas que existan (comprobar que dan 200).
