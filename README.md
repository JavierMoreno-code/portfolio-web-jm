# JM · La Autopsia del Dato

## Formación y aprendizaje continuo

Edita [data/formacion.json](data/formacion.json) para mantener la sección de formación. Cada ficha necesita un `titulo` y un `estado`.

- Para añadir un curso, agrega un objeto al array con su título y el estado `en-curso` o `completado`.
- Cuando termines un curso, cambia su estado de `en-curso` a `completado`. La ficha aparecerá en el grupo correspondiente.
- Para una titulación académica, usa `academica`.
- En `categoria` puedes indicar el área de un curso o el nivel de FP. Usa `plataforma` si está confirmada. Ambos campos son opcionales.
- Si tienes un enlace real al certificado, añade la propiedad `certificado` con una URL absoluta que empiece por `https://` o `http://`. Omite la propiedad cuando no tengas enlace.

La página lee el JSON desde una ruta relativa, compatible con GitHub Pages bajo `/portfolio-web-jm/`. Para revisar la sección en local, sirve la carpeta por HTTP. Con Python disponible, ejecuta `python -m http.server 8000` desde la raíz y abre `http://localhost:8000/`. Abrir `index.html` como archivo local puede impedir que el navegador cargue el JSON.
