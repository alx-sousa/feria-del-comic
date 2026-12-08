# Notas técnicas y pruebas

## Arquitectura y archivos

GitHub Pages sirve archivos estáticos. HTML5 define el contenido, CSS define el diseño y JavaScript nativo añade interacciones. El navegador recibe los archivos directamente. El sitio puede ejecutarse con la [vista local](../README.md#vista-local).

| Ruta | Uso |
| --- | --- |
| [`index.html`](../index.html) | Portada, navegación, contenido institucional, tarjetas de galería y exposición. También contiene los enlaces internos y los metadatos. |
| [`styles.css`](../styles.css) | Paleta, tipografía, componentes, tamaños de pantalla, foco y movimiento reducido. |
| [`script.js`](../script.js) | Menú móvil, filtros y visor mediante `dialog`. Sin JavaScript, la navegación y el contenido siguen disponibles y el control «Ampliar lámina» enlaza cada PNG. |
| [`assets/`](../assets/) | Imágenes originales y sus variantes ligeras. |
| [`tests/`](../tests/) | Validación de enlaces y pruebas de navegador desde una subruta equivalente a Pages. |
| [`docs/`](.) | Guías y decisiones de mantenimiento. |
| [`.github/workflows/check.yml`](../.github/workflows/check.yml) y [`.nojekyll`](../.nojekyll) | CI del sitio y archivo que indica a Pages que sirva el contenido sin procesarlo con Jekyll. |

Mantén los enlaces de navegación relativos a cada página. Al crear páginas en subcarpetas, revisa las referencias a estilos, scripts y recursos desde esa ubicación y desde la URL que lleva el prefijo `/feria-del-comic/`. La comprobación estática actual está centrada en `index.html`. Si se agregan páginas, amplía la validación a esas rutas.

Las tarjetas de los grupos y la exposición enlazan a una [carpeta pública de historietas](https://drive.google.com/drive/folders/1FUyXyXaRe45DW-03hWCV_Yq970h6uXrg). El CI comprueba los cuatro enlaces y simula la navegación a Drive.

## Recursos gráficos

El ZIP original contenía los cinco PNG que siguen en `assets/`. `logo-cecyte.png` es el logotipo, `portada-feria-comic.png` es el cartel y `personajes-3ro-c.png`, `personajes-3ro-d.png` y `personajes-3ro-e.png` son las láminas de cada grupo. El origen del material se explica en [Contexto](CONTEXTO.md#origen-y-autoría).

Los archivos de `assets/web/` son versiones WebP con nombres que indican el ancho. Se generaron a partir de los PNG con Pillow y remuestreo LANCZOS. En los recursos con transparencia, el alfa del WebP coincide con la versión redimensionada. El logo usa WebP sin pérdida. Las láminas y el cartel tienen compresión visual y sus originales están disponibles. Si se añade material, conserva las dimensiones en el HTML, el texto alternativo y la carga diferida para recursos fuera de la portada. Compara visualmente la variante con el original antes de publicarla.

## Verificación reproducible

Desde la raíz del repositorio, con Python y Node.js disponibles:

```sh
node --check script.js
python tests/check_site.py
python -m pip install playwright==1.65.3
python -m playwright install chromium
python tests/check_browser.py
```

Instala Playwright en un entorno de pruebas, preferiblemente un entorno virtual. Apps y librerías de pruebas no forman parte del sitio publicado. Puedes pasar `--browser` con la ruta de un ejecutable compatible o `--axe` con la ruta de axe-core para añadir su revisión automática. El CI ejecuta las comprobaciones en Chromium en cada PR.

## Evidencia de la primera publicación

| Verificación | Resultado registrado |
| --- | --- |
| Sintaxis y referencias | JavaScript válido, 35 referencias HTML y 10 identificadores verificados. |
| Edge en Windows | Vista a 320, 390, 768, 1024 y 1440 px sin desbordamiento. |
| Interacciones | Filtros, visor, menú táctil, teclado, Escape, foco, cartel, movimiento reducido y acceso sin JavaScript. |
| Axe | Sin infracciones detectadas con reglas WCAG 2.0 y 2.1 A/AA en las vistas evaluadas. |
| Imágenes | Cinco PNG conservados. La lámina de portada de 3.81 MiB se sirve como WebP de aproximadamente 115 KiB a 480 px o 312 KiB a 960 px. |
| CI | [Ejecución exitosa en Chromium](https://github.com/alx-sousa/feria-del-comic/actions/runs/47969125868). |

Queda pendiente la revisión manual en dispositivos físicos, Safari móvil y lectores de pantalla. Axe cubre las reglas y estados que se ejecutaron. Si el navegador abre un PNG por separado, puede solicitar el favicon del dominio. La página HTML referencia su propio icono mediante una ruta relativa.
