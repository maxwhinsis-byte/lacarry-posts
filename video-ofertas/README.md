# Video de ofertas para las pantallas del súper

Genera el video de las teles (1280×720, 30 fps, H.264 High 4.0, AAC estéreo) con la temática de Navidad y Año Nuevo: portada, una oferta cada 5 s en el orden del PDF, mini-cortes festivos cada 20 ofertas y cierre con cuenta regresiva y fuegos artificiales. El render corre en GitHub Actions, así no ocupa disco ni procesador de la PC. El video no entra al repo: queda como artifact del workflow durante 30 días.

## Regenerarlo

```bash
gh workflow run video-ofertas.yml -f version=normal -f modo=prueba
gh workflow run video-ofertas.yml -f version=normal -f modo=completo
```

- `prueba` deja en el artifact `revision` las hojas de contacto, el reporte de recorte (`tarjetas.json`: duplicados, bordes, tamaños) y los fotogramas de diseño.
- `completo` agrega `video` (el MP4) y `verificacion` (reporte y fotogramas al azar).

También se puede lanzar desde la pestaña Actions del repo, en "Video de ofertas". Para bajar el video:

```bash
gh run download <id-de-la-corrida> -n video
```

## Otra versión o el mes siguiente

Copiá `config/normal.json` y cambiá lo necesario; `version` es el nombre del archivo sin `.json`.

- `pdfs`: lista de PDFs en orden. Para la versión Carnicería, agregá su PDF después del general.
- `tarjetas_por_pagina`: `1` (una oferta por página, como diciembre) o `4` (cenefas de 2×2).
- `bienvenida`, `mes`, `subtitulo`, `saludo`, `vigencia`, `aclaracion`, `agradecimiento`: textos de portada y cierre.
- `frases_corte`: frases que se alternan en los mini-cortes; `minicorte_cada` es cada cuántas ofertas van (`0` los desactiva).
- `prueba`: páginas que se usan para los fotogramas de prueba.

La portada, el árbol, la guirnalda, la nieve y los fuegos están dibujados en código (`render.py`), así que no dependen del arte de las cenefas.

## Archivos

- `recortar.py`: rasteriza y detecta cada tarjeta, arma las hojas de contacto y busca duplicados.
- `render.py`: dibuja los fotogramas, codifica por tramos, une y agrega el audio.
- `musica.py`: sintetiza la pista lo-fi navideña con numpy, sin material con derechos.
- `verificar.py`: controla el resultado con ffprobe.
- `recursos/`: logo y tipografía Barlow Condensed (licencia OFL).
