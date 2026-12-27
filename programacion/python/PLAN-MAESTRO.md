# Plan Maestro · Python desde cero

[← Portada](README.md) · [Capítulos](capitulos/README.md) · [Catálogo](../../README.md)

**18 publicados · 0 pendientes.** No necesitas conocimientos previos.

| Capítulo | Tema | Comprueba que puedes… | Estado |
|---:|---|---|---|
| 01 | [Ejecuta tu primer programa en Python](capitulos/01-ejecuta-tu-primer-programa.md) | Cambiar un mensaje, volver a ejecutar el archivo y ver el cambio. | Publicado |
| 02 | [Guarda datos y calcula un resultado](capitulos/02-guarda-datos-y-calcula-un-resultado.md) | Predecir un total y distinguir el número `3` del texto `"3"`. | Publicado |
| 03 | [Pide un dato y conviértelo](capitulos/03-pide-un-dato-y-conviertelo.md) | Leer una cantidad escrita por otra persona y usarla como número con una entrada válida. | Publicado |
| 04 | [Toma decisiones con `if`](capitulos/04-toma-decisiones-con-if.md) | Distinguir cantidades válidas de una cantidad negativa y reconocer cómo funciona la sangría. | Publicado |
| 05 | [Repite instrucciones con for](capitulos/05-repite-instrucciones-con-for.md) | Recorrer una lista pequeña y comprobar el resultado para una lista vacía. | Publicado |
| 06 | [Divide el trabajo en funciones](capitulos/06-divide-el-trabajo-en-funciones.md) | Llamar la misma función con dos datos distintos y comprobar lo que devuelve. | Publicado |
| 07 | [Organiza datos con listas y diccionarios](capitulos/07-organiza-datos-con-listas-y-diccionarios.md) | Representar productos y consultar sus cantidades sin confundir su nombre con su número. | Publicado |
| 08 | [Lee y escribe archivos de texto](capitulos/08-lee-y-escribe-archivos-de-texto.md) | Abrir un archivo UTF-8 en una carpeta de práctica, escribir y recuperar el contenido. | Publicado |
| 09 | [Entiende los errores y valida entradas](capitulos/09-entiende-los-errores-y-valida-entradas.md) | Distinguir un valor inválido de un archivo ausente y mostrar un mensaje útil en vez de ocultar el error. | Publicado |
| 10 | [Lee una tabla CSV](capitulos/10-lee-una-tabla-csv.md) | Distinguir filas correctas de filas incompletas y contar cada grupo. | Publicado |
| 11 | [Guarda datos en JSON](capitulos/11-guarda-datos-en-json.md) | Volver a leer datos guardados y distinguir un documento inválido de una lista vacía. | Publicado |
| 12 | [Separa un programa en módulos](capitulos/12-separa-un-programa-en-modulos.md) | Importar una función propia sin ejecutar accidentalmente el programa entero. | Publicado |
| 13 | [Crea un entorno de práctica aislado](capitulos/13-crea-un-entorno-de-practica-aislado.md) | Crear y reconocer un entorno virtual sin cambiar la instalación del sistema. | Publicado |
| 14 | [Comprueba las reglas con pruebas](capitulos/14-comprueba-las-reglas-con-pruebas.md) | Ver pasar un caso válido y fallar de forma explicable un caso incorrecto. | Publicado |
| 15 | [Construye un verificador de archivos sencillo](capitulos/15-construye-un-verificador-de-archivos-sencillo.md) | Presentar totales y devolver un estado útil para saber si la revisión terminó bien. | Publicado |
| 16 | [Prácticas fáciles](capitulos/16-practicas-faciles.md) | Resolver ejercicios de texto, números y decisiones, con pistas y soluciones separadas. | Publicado |
| 17 | [Prácticas intermedias](capitulos/17-practicas-intermedias.md) | Combinar listas, funciones y errores en problemas distintos de la práctica fácil. | Publicado |
| 18 | [Prácticas avanzadas](capitulos/18-practicas-avanzadas.md) | Entregar un verificador reproducible de CSV con datos ficticios, informes y pruebas; comparar con pistas y soluciones separadas. | Publicado |

Las tres prácticas finales tienen enunciados, pistas y soluciones en archivos separados. Ruta editorial completa; la verificación indicada en cada capítulo conserva su alcance por entorno.

## Piloto educativo 3.0

Los 18 capítulos se revisaron con el nuevo estándar; las prácticas de cada lección tienen tres actividades diferenciadas, ayuda gradual, rectificación y repaso. Consulta las [cuatro evaluaciones acumulativas](EVALUACIONES-ACUMULATIVAS.md); el nivel 2 es una meta acotada, no una competencia demostrada automáticamente. [Continuación profesional planificada](../../docs/educacion/RUTAS-DE-APRENDIZAJE.md).

Verificación de esta revisión: en Linux con Python 3.12.16, 88 procesos de soluciones 01–12, más 27 procesos y tres unitarias de las evaluaciones acumulativas. Los ejemplos y soluciones de 13–18 conservan las comprobaciones de las ediciones anteriores; otras variantes están pendientes. No se observó a estudiantes.

## Recorrido recomendado 3.2: evalúa antes de avanzar

| Capítulos | Encargo | Refuerzo |
|---|---|---|
| 01–04 | [Evaluación acumulativa](EVALUACIONES-ACUMULATIVAS.md#evaluacion-a) | [Capítulo 04](capitulos/04-toma-decisiones-con-if.md) |
| 05–08 | [Evaluación acumulativa](EVALUACIONES-ACUMULATIVAS.md#evaluacion-b) | [Capítulo 07](capitulos/07-organiza-datos-con-listas-y-diccionarios.md) |
| 09–12 | [Evaluación acumulativa](EVALUACIONES-ACUMULATIVAS.md#evaluacion-c) | [Capítulo 10](capitulos/10-lee-una-tabla-csv.md) |
| 13–18 | [Evaluación acumulativa](EVALUACIONES-ACUMULATIVAS.md#evaluacion-d) | [Capítulo 18](capitulos/18-practicas-avanzadas.md) |

Consulta la [matriz de conocimientos](MATRIZ-DE-CONOCIMIENTOS.md) para identificar requisitos y evidencias. La revisión editorial no certifica ejecución ni competencia de estudiantes.

**Control de la edición 3.1:** 56 comprobaciones del [verificador directo](practicas/verificar_evaluaciones_3_1.py) en Linux/Python 3.12.16, incluidas cuatro mutaciones detectadas. Las comprobaciones históricas de 88 procesos (01–12) y 64 controles (13–18) se repitieron sin fallos; no se suman como casos distintos automáticamente. Windows/macOS, nuevas variantes de repaso y observación de estudiantes pendientes.

**Contraprueba puntual del repaso 04 (27/12/2026):** [ocho procesos](practicas/verificar_repaso_04.py) desde el programa defectuoso publicado y su rectificación separada, en Python 3.12.16/Linux. El caso de cuatro vehículos distingue ambas versiones; no cambia el recorrido ni certifica otros repasos.

**Tercera auditoría (27/12/2026):** los cuatro módulos mantienen su recorrido. Sus [pistas independientes](practicas/EVALUACIONES-PISTAS.md) ya no muestran las soluciones. El módulo A comprueba valores interiores y sus extremos, el D distingue pruebas unitarias e integración y verifica los estados y la integridad del CSV. Consulta la [evidencia técnica posterior al intento](practicas/EVALUACIONES-RECTIFICACION.md#validacion-tecnica), incluidos casos deliberadamente defectuosos detectados. Se conserva la ruta base completa de 18 capítulos; observación pedagógica y otros entornos pendientes.

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.
