# Publicación y recuperación

## Configuración actual

El proyecto está en el [repositorio público alx-sousa/feria-del-comic](https://github.com/alx-sousa/feria-del-comic). GitHub Pages publica desde `main` y la carpeta `/(root)`, con la opción **Deploy from a branch**. La dirección pública es [alx-sousa.github.io/feria-del-comic](https://alx-sousa.github.io/feria-del-comic/). Para un cambio habitual de contenido, el flujo de Pages se inicia al actualizar la rama que publica. La [configuración de Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) se administra por separado.

## Publicar una actualización

1. Abre el PR propuesto. Comprueba **Files changed** y revisa que solo incluya el cambio acordado. Para material nuevo, revisa también la autorización de publicación y el acceso a enlaces.
2. Confirma que el CI del último commit esté en verde y que el docente haya aprobado la publicación. La persona con permiso para fusionar integra el PR en `main`. Cuando la rama esté protegida, aplica las revisiones que GitHub indique.
3. En **Actions**, espera que termine con éxito **pages build and deployment** para el commit integrado. Abre la URL de **Settings → Pages** y comprueba el cambio y sus enlaces en una ventana privada. Si falla, conserva el enlace a la ejecución, identifica el paso que falló y decide si procede una corrección o una reversión.

## Recuperar la versión anterior

1. Identifica el PR que causó el problema en el historial de la rama y comprueba cuál fue el último despliegue correcto en **Actions**.
2. Abre el PR integrado y selecciona **Revert** si GitHub ofrece esa opción. Se abrirá un PR de reversión que conserva el historial. Si hay conflictos o no aparece el botón, pide a un colaborador autorizado que prepare la reversión en una rama y revise los cambios posteriores que deben mantenerse. [Procedimiento de GitHub para revertir un PR](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/reverting-a-pull-request).
3. Ejecuta el CI de la reversión, obtén la aprobación y sigue el flujo habitual de publicación. Verifica la URL pública antes de dar por recuperado el sitio.

## Usar una URL independiente del propietario

El cambio requiere autorización del responsable del sitio y acceso para administrar la nueva ubicación. La configuración actual puede seguir funcionando durante la evaluación.

- **Organización de GitHub.** Crea una organización administrada por las personas autorizadas y prueba allí una copia en un repositorio separado. Una vez aprobada la transición, se puede transferir el repositorio para conservar su historial y sus PR, o publicar una copia si se prefiere mantener ambos sitios. Configura Pages en la organización. Un sitio de proyecto usa el formato `https://<organizacion>.github.io/<repositorio>/`. Verifica el nuevo sitio y actualiza los enlaces compartidos. Los enlaces del repositorio pueden redirigirse después de transferirlo, pero la URL anterior de Pages requiere un plan propio de transición. [Transferencia de repositorios](https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository).
- **Dominio propio.** El responsable del dominio verifica su control y configura **Custom domain** en **Settings → Pages**. Configura los registros DNS que exige GitHub para el tipo de dominio. Para un subdominio, el registro CNAME apunta al host de GitHub Pages sin ruta de repositorio. Una vez activo el certificado, habilita HTTPS y verifica recursos y enlaces en la dirección definitiva. [Dominios personalizados en GitHub Pages](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site).

## Migrar a otro alojamiento

El sitio se puede servir desde otro alojamiento de archivos estáticos. Publica una copia de un commit aprobado en una dirección de prueba. Configura `index.html` como entrada y verifica recursos, subrutas, enlaces, navegación y HTTPS. Conserva el repositorio y la publicación anterior hasta confirmar la nueva. Cambia DNS y enlaces compartidos solo después de la aprobación. Si hay un fallo, vuelve a la publicación anterior siguiendo el procedimiento de la plataforma o restaura los registros DNS autorizados.
