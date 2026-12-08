# Feria del Cómic

Sitio del CECyTE Tabasco, Plantel 9 Villa Chichicapa. Presenta el proyecto de la carrera Técnica en Animación Digital y las láminas de los grupos 3.º C, D y E.

## Ejecutar localmente

Desde esta carpeta, ejecuta `python -m http.server 8000 --bind 127.0.0.1` y abre [el sitio local](http://127.0.0.1:8000/). Detén el servidor con Ctrl+C. El sitio usa HTML, CSS y JavaScript nativo y se publica sin compilación.

- [Notas técnicas y pruebas](docs/TECNICA.md)
- [Registro de cambios](CHANGELOG.md)

## Publicar con GitHub Pages

1. Integra el PR validado en la rama principal del repositorio.
2. En **Settings → Pages → Build and deployment**, selecciona **Deploy from a branch**, la rama principal y **/(root)**. Guarda la configuración.
3. Espera a que finalice el flujo **pages build and deployment** en **Actions**. Abre la dirección que muestra **Settings → Pages** y verifica la portada, los recursos y la galería.

Para revertir una publicación, integra un PR que revierta el cambio y comprueba de nuevo la URL en Pages. Consulta el [procedimiento de GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).
