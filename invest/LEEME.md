# Invest Córdoba Capital

Página del programa: `invest/index.html`. Tiene cuatro secciones: el programa, la Guía del Inversor, la Guía de Servicios e Invest Nexus.

## Dónde se edita cada cosa

| Qué | Dónde |
|---|---|
| Guía del Inversor (capítulos, indicadores, sectores, proyectos, incentivos, reconocimientos) | `datos/guia_inversor.xlsx` |
| Guía de Servicios (directorio de entidades) | `datos/guia_servicios.xlsx` |
| Descripción y objetivos del programa, mail, LinkedIn | bloque `PROGRAMA` al principio del `<script>` de `index.html` |
| Videos de Invest Nexus | Se actualizan solos (ver abajo) |

Cada Excel tiene una hoja **LEEME** con las reglas. Lo importante: no renombrar las hojas ni los títulos de la fila 1.

Para actualizar una guía: editá el Excel y subilo a GitHub con el mismo nombre (Add file → Upload files, dentro de `invest/datos/`). La página toma los cambios en unos minutos.

## Invest Nexus

GitHub lee el canal de YouTube todos los días a las 7:30 y guarda los últimos videos en `nexus/videos.json` (`.github/workflows/nexus.yml`). La página muestra los 6 más nuevos y un botón al canal.
La primera vez, corrélo a mano: pestaña **Actions** → "Actualizar Invest Nexus" → **Run workflow**.
Si el canal publica otras cosas además de las entrevistas, completá `FILTRO` en `nexus/actualizar_videos.py` (por ejemplo `'Nexus'`).

## Nota

La página lee los Excel desde el servidor, así que no funciona abriendo el archivo con doble clic: hay que verla publicada (GitHub Pages) o con un servidor local.
