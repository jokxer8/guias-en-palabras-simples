# Evidencia de revisión de los capítulos 01–02

**Corte: 28 de diciembre de 2026.** Evidencia del autor; consulta después de intentar las prácticas. No es una prueba de ejecución del framework ni una evaluación de estudiantes.

| Capacidad | Defecto plausible | Datos discriminantes | Método y resultado |
|---|---|---|---|
| Reconocer legado | Dar por confirmada versión por atributo, seguridad por funcionamiento | Fichas con atributo y versión ausente, versión 1.8.3 documentada sin ejecución, objetivo de nueva aplicación pública | Lectura manual separa indicio, fuente de versión, seguridad y decisión. |
| Rastrear texto | Cambiar valor o nombre equivocado | Norte/Sur con misma propiedad; módulo incorrecto; propiedad inexistente | Traza de los fragmentos exactos, 17 contrastes documentales en conjunto. |
| Reparar | Mirar solo valor e ignorar módulo o propiedad; recrear módulo | 5/9, C4/T7, Sur/Oeste, segunda creación con lista vacía | Se detectan discordancias originales y variante incorrecta; se repite traza reparada. |

Comando de repetición: desde esta guía, `python3 -B verificacion/verificar_lectura_01_02.py`. El script extrae texto de cuatro bloques JS y de HTML, contrasta nombres con reglas acotadas a estos enunciados; no interpreta JavaScript, AngularJS ni HTML como navegador. Prueba de diseño, no resultado ejecutado de AngularJS. Se comprobó sintaxis de los cuatro bloques JavaScript literales con `node --check` (Node 24.24.0/Linux); no se llamó a una biblioteca. La portada y los dos diagramas SVG se analizaron como XML y se renderizaron a 380 px con Inkscape para inspección visual.

Referencias primarias contrastadas: [fin oficial de soporte](https://docs.angularjs.org/misc/version-support-status), fuentes históricas oficiales de [módulos](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/module.ngdoc), [controladores](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/controller.ngdoc) y [enlace de datos](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/databinding.ngdoc). Se consultó el texto fuente de la versión 1.8.3 porque el sitio de documentación muestra aviso de fin de soporte y no carga el contenido de las páginas mediante lectura textual.

No se descargó AngularJS, ni se instaló software, sino que se usaron herramientas de revisión ya disponibles. Entorno de AngularJS y observaciones pedagógicas pendientes; estos objetivos son deliberadamente de lectura y razonamiento.
