# JM · La Autopsia del Dato

## Formación y aprendizaje continuo

Edita [data/formacion.json](data/formacion.json) para mantener la sección de formación. Cada ficha necesita un `titulo` y un `estado`.

- Para añadir un curso, agrega un objeto al array con su título y el estado `en-curso` o `completado`.
- Cuando termines un curso, cambia su estado de `en-curso` a `completado`. La ficha aparecerá en el grupo correspondiente.
- Para una titulación académica, usa `academica`.
- En `categoria` puedes indicar el área de un curso o el nivel de FP. Usa `plataforma` si está confirmada. Ambos campos son opcionales.
- Si tienes un enlace real al certificado, añade la propiedad `certificado` con una URL absoluta que empiece por `https://` o `http://`. Omite la propiedad cuando no tengas enlace.

La página lee el JSON desde una ruta relativa, compatible con GitHub Pages bajo `/portfolio-web-jm/`. Si falla la carga de las fichas o JavaScript está desactivado, la sección enlaza al JSON.

## Vista previa local

Desde la raíz, ejecuta `python -m http.server 8000 --bind 127.0.0.1` y abre `http://127.0.0.1:8000/`. Para comprobar la ruta de GitHub Pages, ejecuta el mismo comando desde la carpeta que contiene `portfolio-web-jm` y abre `http://127.0.0.1:8000/portfolio-web-jm/`. El navegador puede impedir que la página lea el JSON cuando se abre como archivo local.

## Expedientes

Los resúmenes viven en `index.html`. La ficha de [Video Automation Engine](proyectos/video-automation-engine.html) sirve de estructura para nuevos expedientes con evidencia suficiente. Incluye contexto, arquitectura, pruebas y límites. Añade enlaces a repositorios o demos en la ficha correspondiente cuando tengas su URL pública autorizada. Mantén las rutas internas relativas y utiliza únicamente capturas o demostraciones autorizadas.

## Contacto y metadatos

El bloque `.contact-links` de `index.html` contiene las acciones de contacto. Cuando dispongas de datos autorizados, añade allí un enlace `mailto:` para el correo, una URL HTTPS para LinkedIn o una ruta relativa al PDF del CV. Usa la clase `button`; para el PDF indica el formato en la etiqueta y usa `download` si quieres descargarlo directamente.

Cuando esté confirmada la URL pública final, añade `rel="canonical"` y `og:url` con esa URL. Para acompañar el enlace con una imagen, configura `og:image` y `twitter:image` con una URL absoluta pública del recurso aprobado. La portada usa WebP con el PNG original como alternativa.

## Codificación

Guarda los archivos de texto como UTF-8 sin BOM, tal como indica `.editorconfig`. Windows PowerShell 5.1 puede convertir letras acentuadas en signos de interrogación al enviar texto a programas externos. Para editar, usa un editor en UTF-8 o un script que lea y escriba los archivos con `encoding="utf-8"` sin pasar los textos por esa canalización.

Ejecuta `python tools/check_encoding.py` para detectar UTF-8 inválido, texto mal decodificado o signos de interrogación que hayan sustituido letras en el HTML y los títulos de formación.
