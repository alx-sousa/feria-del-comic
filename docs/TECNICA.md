# Notas técnicas y pruebas

El HTML conserva el contenido y los enlaces internos incluso sin JavaScript. El script mejora el menú y los filtros, y usa el elemento nativo `dialog` para la ampliación. Cada lámina enlaza su PNG original, que también funciona cuando el visor no está disponible. Los WebP se generan a partir de los PNG con Pillow, LANCZOS y alfa exacto en el tamaño de salida. El logotipo usa WebP sin pérdida de color y los demás recursos usan compresión visual con los originales disponibles.

## Verificación

- Sintaxis y rutas estáticas con `node --check script.js` y `python tests/check_site.py`.
- Navegador con `python -m pip install playwright`, `python -m playwright install chromium` y `python tests/check_browser.py`. Opcionalmente, pasa la ruta de un ejecutable con `--browser` y la de axe-core con `--axe`. Las pruebas levantan un servidor local efímero desde una subruta equivalente a la de Pages.
- La exposición y las tarjetas de 3.º C, 3.º D y 3.º E enlazan a la misma carpeta de Google Drive. El control «Ampliar lámina» conserva el acceso al PNG original y al visor. El CI prueba la navegación a Drive con una respuesta simulada.
## Resultado local

| Verificación | Resultado |
| --- | --- |
| JavaScript y referencias | Sintaxis válida, 35 referencias y 10 identificadores comprobados |
| Edge en Windows sobre HTTP y subruta | 320, 390, 768, 1024 y 1440 px sin desbordamiento |
| Interacciones | Filtros C/D/E, visor, controles táctiles, teclado, Escape, foco de retorno, cartel y navegación sin JavaScript |
| Accesibilidad automática | Axe con reglas WCAG 2.0 y 2.1 A/AA sin infracciones detectadas en portada, galería y visor |
| Imágenes | Los cinco PNG se conservaron. El alfa de cada WebP transparente coincide con la versión redimensionada. La lámina de portada pasa de 3.81 MiB a 115 KiB en su variante móvil de 480 px o 312 KiB a 960 px |

Pendiente de validación manual en dispositivos físicos, Safari móvil y lectores de pantalla. La prueba automática de axe cubre las reglas y estados ejecutados.

La apertura directa de un PNG puede hacer que el navegador solicite el favicon del dominio. La página HTML sí carga su icono mediante una ruta relativa.
