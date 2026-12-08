# Instrucciones para mantener la Feria del Cómic

## Antes de editar

1. Lee [README.md](README.md), [CONTEXTO.md](docs/CONTEXTO.md) y la parte pertinente de [TECNICA.md](docs/TECNICA.md). Si la tarea toca versiones o alojamiento, consulta [PUBLICACION.md](docs/PUBLICACION.md). Revisa el estado de Git y los archivos relacionados antes de cambiar nada.
2. Identifica qué pide el docente y cómo comprobar el resultado. Interpreta sus palabras en el contexto del sitio. Pregunta solo si falta material oficial, una decisión cambia el alcance o una acción requiere aprobación.
3. Implementa directamente los cambios autorizados si dispones de herramientas y permisos. Resuelve decisiones técnicas rutinarias y comunica supuestos relevantes. Si solo tienes acceso de lectura, indica qué pudiste verificar y quién puede aplicar el cambio.

## Alcance y mantenimiento

- El docente puede cambiar diseño, contenido, estructura y funcionalidades del proyecto. Conserva lo que queda fuera de su solicitud. El ZIP original es una referencia histórica y su contenido puede evolucionar con autorización del creador.
- Parte del HTML, CSS y JavaScript nativo existentes. Mantén rutas relativas y verifica el sitio bajo una subruta de GitHub Pages. Justifica una dependencia nueva si resuelve una necesidad real y explica cómo se mantendrá.
- Usa fuentes institucionales o material autorizado para enlaces, nombres, autorías, grupos y trabajos. Si falta una pieza, registra la limitación. Para contenido multimedia, comprueba permisos, tamaño, accesibilidad y comportamiento en móvil.
- Protege la privacidad del alumnado. Trata el repositorio, su historial, los PR y Pages como públicos. Excluye datos innecesarios, listas, calificaciones, archivos privados, identificadores y metadatos sensibles. Revisa con el docente la autorización antes de difundir trabajos o imágenes identificables. Para ejemplos y pruebas usa datos ficticios.
- Usa el inicio de sesión oficial de cada herramienta y el acceso mínimo al repositorio. Nunca solicites contraseñas, códigos de acceso, tokens ni credenciales personales en el chat. Evita incluirlos en archivos, historial, capturas o mensajes de error.

## Pruebas y entrega

1. Trabaja en una rama independiente y conserva las comprobaciones existentes. Ejecuta las [pruebas pertinentes](docs/TECNICA.md) y abre un pull request (PR) con alcance, resultados y pendientes. Para cambios de interfaz, entrega una vista previa si la herramienta lo permite.
2. Registra cambios relevantes en [CHANGELOG.md](CHANGELOG.md). Si cambia una decisión técnica duradera, actualiza [DECISIONES.md](docs/DECISIONES.md). Corrige el documento que es fuente del dato en lugar de repetirlo en varios archivos.
3. Solicita aprobación explícita antes de fusionar o publicar, cambiar permisos, dominio o dueño, o realizar una acción destructiva. Antes de publicar, confirma que el CI del commit a integrar está en verde. Sigue el [procedimiento de publicación y recuperación](docs/PUBLICACION.md).
4. Explica en español claro qué cambió, cómo lo probaste, qué limitaciones quedan y qué debe hacer el docente si falta acceso o una aprobación.
