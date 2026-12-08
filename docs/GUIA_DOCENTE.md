# Guía del docente

## Configura tu acceso una vez

1. En [GitHub](https://github.com/signup), crea una cuenta personal y verifica tu correo. Comparte con el propietario del repositorio tu **nombre de usuario de GitHub**.
2. El propietario abre [Settings → Collaborators](https://github.com/alx-sousa/feria-del-comic/settings/access), selecciona **Add people** y envía la invitación al usuario exacto. Acepta la invitación desde GitHub o desde su correo oficial, con la cuenta invitada. [Instrucciones de GitHub para colaboradores](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository).
3. En la herramienta de IA que elijas, abre su opción de conectar GitHub, si existe. Autoriza desde la pantalla oficial y limita el acceso a `feria-del-comic` cuando sea posible. Si solo aparece tu cuenta y la aplicación necesita instalarse en la cuenta propietaria, el propietario debe habilitarla para este repositorio. Revisa qué permisos pide, especialmente escritura y aprobación de cambios. [Cómo se instala una GitHub App](https://docs.github.com/en/apps/using-github-apps/installing-a-github-app-from-a-third-party).

| Acceso de la herramienta | Qué puede hacer |
| --- | --- |
| Solo consulta | Leer el código y los documentos públicos, explicar cómo funciona el sitio y preparar una propuesta. Una persona u otra herramienta autorizada aplica el cambio. |
| Edición local | Modificar una copia y ejecutar pruebas. Para enviar una rama a GitHub necesita una sesión con escritura o el apoyo de un colaborador. |
| Escritura en GitHub | Enviar cambios en una rama y abrir un PR si cuenta con los permisos de código y PR correspondientes. La fusión depende también de las reglas de la rama. |
| Publicación y administración | Con Pages ya configurado, publicar normalmente consiste en fusionar un PR aprobado en la rama que publica. Cambiar la configuración de Pages, invitar usuarios o administrar un dominio requiere el permiso correspondiente. |

## Pide un cambio y revisa el resultado

En un solo mensaje, describe qué quieres, dónde debe verse y qué material debe usar la IA. Añade un ejemplo o una condición de aceptación si te ayuda. Puedes comenzar con uno de los [prompts](PROMPTS.md). Por ejemplo:

> En la sección Cómics, agrega el PDF que adjunto y muéstralo con el título que aparece en su portada. Comprueba que se pueda abrir desde un celular. Haz el cambio en una rama y abre un PR para que lo revise.

Un **pull request (PR)** es una propuesta que permite revisar el cambio antes de incorporarlo a la rama principal. Abre el enlace que te entregue la IA, lee el resumen, revisa **Files changed** y usa la vista previa si existe. Comprueba desde el celular los textos, enlaces y material de clase. Si necesitas un ajuste, indícalo en la misma tarea. Cuando estés conforme, aprueba el cambio y sigue [Publicación](PUBLICACION.md) para fusionar, confirmar el despliegue y abrir la versión pública. Ese mismo documento explica cómo recuperar una versión anterior.

## Tareas habituales

| Quiero… | Qué conviene entregar a la IA |
| --- | --- |
| Cambiar el diseño | Indica qué secciones quieres rediseñar, el estilo deseado y los materiales que deben conservarse. Pide una vista previa de celular y computadora. |
| Agregar una pestaña o página | Proporciona nombre, contenido y lugar en el menú. Aclara si será una sección dentro del inicio o una página con su propia dirección. Pide que compruebe los enlaces desde ambos lugares. |
| Añadir historietas, imágenes o documentos | Proporciona archivos autorizados o enlaces de lectura, título real y crédito cuando corresponda. Añade una descripción de las imágenes. Para recursos de Drive, prueba el enlace en una ventana privada si su acceso debe ser público. Si el material se limita al grupo, mantén el acceso dentro de la plataforma escolar. |
| Incorporar video | Comparte el enlace autorizado y especifica si quieres mostrar un enlace o un reproductor. Incluye subtítulos o transcripción y comprueba la reproducción sin tu sesión si debe ser pública. |
| Crear una actividad o cuestionario | Entrega instrucciones, preguntas, respuestas y retroalimentación. Un ejercicio estático puede corregirse en el navegador sin guardar resultados. Si necesitas calificaciones o entregas, define primero la plataforma escolar y el acceso. |
| Cambiar la dirección o migrar | Usa las opciones de [Publicación](PUBLICACION.md) para comparar organización, dominio propio y otro alojamiento. Indica quién administrará la nueva dirección antes de autorizar el cambio. |

Evita adjuntar contraseñas, tokens, datos personales o listas del alumnado en el chat, en un PR o en el repositorio.
