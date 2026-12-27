# Contraprueba crítica · En palabras simples 3.1

[Documentación educativa](README.md) · [Auditoría](AUDITORIA-PEDAGOGICA.md) · [Plan Maestro](../../PLAN-MAESTRO.md)

**Base:** [8ef3c33c](https://github.com/jokxer8/guias-en-palabras-simples/tree/8ef3c33c59e36399e573de0d380ecd3c88c45824), publicación de la segunda auditoría. **Fecha:** 27 de diciembre de 2026. Este corte es una revisión crítica adicional, no una auditoría experimental de aprendizaje. Se conserva el registro 3.1 anterior.

## Criterio y alcance

Se volvió a cotejar el punto de entrada de las 24 rutas y sus respuestas de práctica (en PS Vita, también el capítulo 12, entrada recomendada), el recorrido de las 76 evaluaciones y un conjunto de modelos técnicos. El propósito fue buscar defectos que un contador de encabezados, ayudas o enlaces no puede descubrir: datos que el principiante no puede preparar, resultados que una implementación incorrecta produciría, sintaxis literal y una solución que no completa el encargo.

Se priorizaron cambios comprobables. No se afirma nueva revisión exhaustiva de cada operador o de las 978 prácticas, ni que los estudiantes hayan demostrado autonomía. Se conservan las pruebas y límites del corte previo.

## Revisión del punto de entrada

| Ruta | Caso de lectura contrastado y decisión |
|---|---|
| Algoritmia | 19 lápices en paquetes de cinco: tres completos y cuatro sobrantes, conservar total; criterio correcto. |
| C | Mensaje fuente y ejecutable previo; revisados además los módulos 2/3, antes solo tenían fragmentos. |
| C++ | Guardar y recompilar son acciones distintas; completados los módulos 2/3 con código comprobable. |
| C# | Saludo y líneas de Aula 3/Aula 4 corresponden a Program.cs; ejecución .NET continúa pendiente. |
| Python | Dos avisos y cartel sin comillas; se contrastó sintaxis de todos los bloques, se aclaró referencia al propio primer capítulo. |
| MATLAB | 4×6 y 0×6 son entradas diferentes; se corrigieron instrucciones de cierre que revelaban el resultado o duplicaban verbos. Ejecución MATLAB pendiente. |
| TypeScript | Texto y delimitadores, orden de mensajes; se corrigieron frases mecánicas del seguimiento. No se dispone de tsc para validar diagnósticos estáticos. |
| VB.NET | Saludo, comilla incompleta y programa anterior; instrucciones de seguimiento revisadas y reescritas. Compilación del SDK pendiente. |
| Git | Primer registro, agenda preparada/borrador no seguido y dos registros: se distinguen estado e historial; no se utiliza configuración global. |
| GitHub | README con jerarquía, visibilidad y referencias main/ensayo; el primer capítulo permite leer ramas sin exigir crearlas. |
| SQL | Títulos de tres filas; se detectaron dependencias en 02–07 y se añadieron tablas de práctica preparadas. |
| MySQL | Versión y base seleccionada no identifican por sí solas la conexión; se corrigió una conclusión equivocada en 01 y sus ayudas. |
| PostgreSQL | Base/rol efectivos y `\conninfo` se distinguen; navegación y restricción de laboratorio preservadas. |
| SQL Server | Dos instancias pueden tener la misma versión y nombre de base; se añadió un caso discriminante EXTERNO/LAB. |
| MongoDB | Seleccionar base no demuestra persistencia. `use` y `show collections` son órdenes del intérprete; no se rotulan como JavaScript ejecutable fuera de mongosh. |
| Oracle Database | DUAL ofrece fila auxiliar; esquema, usuario y servicio no equivalen a instancia. Ejecución en Oracle pendiente. |
| Linux | Editor, distribución, núcleo y pregunta sobre compatibilidad son actividades de lectura, no requieren VM. |
| Bash | Redacción y código publicados tenían doble barra de escape que imprimía texto en lugar de un salto; se detectó y reparó. |
| PowerShell | Primer ejercicio pide tamaños exactos antes de enseñar creación de archivos; se prepararon archivos de bytes exactos y se desarrolló la rectificación. |
| LaTeX | Fuente truncada y PDF de otra carpeta: se fijó el escenario concreto y se añadió fuente completa a la rectificación. La compilación sigue pendiente. |
| Excel VBA | Se desarrollaron los tres procedimientos de práctica completos y el modo seguro de reabrir el libro; no se habilitaron macros ni se ejecutó Excel. |
| .NET Framework | Destino, compilador y CLR son elementos distintos; el primer mapa no presupone que un runtime moderno sustituya el Framework. |
| EF6 | Tres objetos visibles y dos guardados: se definieron sus identificadores y se distinguió la prueba conceptual de un motor realmente disponible. |
| PS Vita | Fichas A, B, C y reconocimiento documental sin tocar hardware; capítulo 12 indica que es el primer paso, no exige los capítulos anteriores. |

La tabla es un cotejo de entrada y puntos de riesgo; no acredita la ejecución de las 72 actividades de esos capítulos.

## Hallazgos corregidos y contrapruebas

| Hallazgo | Consecuencia | Corrección y comprobación |
|---|---|---|
| En C y C++ los módulos 2 y 3 describían soluciones, pero no ofrecían un modelo íntegro de código. | Dificultades para reproducir la rectificación de arreglos, punteros, memoria y enlace, búsqueda, clase y archivos. | Cuatro modelos íntegros: [C](../../programacion/c/practicas/evaluaciones-acumulativas-rectificacion.md), [C++](../../programacion/cpp/practicas/evaluaciones-acumulativas-rectificacion.md). Se compilaron con GCC/G++ C17/C++17 y se verificaron 29 casos agrupados con 10 controles negativos. |
| Las preparaciones SQL 02–07 pedían derivar INSERT antes de enseñarlo, y la rectificación de 02 usaba COUNT. | El estudiante podía entender la consulta y fallar por preparación, o creer que debía conocer una función futura. | Datos auxiliares literales antes del reto, enlazados a la [preparación](../../bases-de-datos/sql/PREPARA-TU-ENTORNO.md); 6 comparaciones SQLite del contenido de las tablas con los modelos. En [02](../../bases-de-datos/sql/capitulos/02-nombra-columnas-tipos-y-null.md) se explica IS NOT NULL y COUNT queda opcional para después de 04; [03](../../bases-de-datos/sql/capitulos/03-ordena-y-filtra-resultados.md) explica BETWEEN antes de exigir los dos límites. |
| Secuencias de escape dobles en ayudas, rectificaciones y dos capítulos Bash. | Un `printf` de la respuesta podía emitir los caracteres \n en vez de un salto de línea. | 31 secuencias corregidas, cinco modelos exactos de la [rectificación Bash](../../sistemas-operativos/bash/RECTIFICA-TU-SOLUCION-3.0.md) contrastados con 8 comprobaciones de salida/canal/estado (incluido el control negativo de doble barra). |
| Tres fragmentos de navegación en SQL, MySQL y SQL Server 03 terminaban en `[04`. | El lector veía texto roto aunque los enlaces válidos del final funcionaran. | Se eliminaron únicamente los fragmentos, conservando la continuación válida. Se añadió una prueba unitaria para detectar ese patrón en el verificador. |
| VERSION()/ProductVersion se interpretaban como identidad suficiente del servidor. | Riesgo de confundir una base homónima en otro servidor o instancia. | Nuevos casos ficticios, se exige comparar la conexión autorizada, no se expone conexión real. Referencias oficiales [MySQL](https://dev.mysql.com/doc/refman/8.4/en/information-functions.html) y [SQL Server](https://learn.microsoft.com/en-us/sql/t-sql/functions/serverproperty-transact-sql). |
| El primer capítulo de PowerShell pedía archivos de tamaño exacto sin suministrarlos. | Un editor puede añadir salto o marca de codificación y el principiante observaría valores inesperados. | [Datos capítulo 01](../../sistemas-operativos/powershell/practicas/datos/01/README.md) y [módulo 1](../../sistemas-operativos/powershell/practicas/datos/modulo-01/README.md) con seis archivos y tamaño exacto comprobado byte a byte. Se explica ubicación y copia; no se afirma ejecución PowerShell. |
| Bloques de mongosh mezclaban ayudas de consola con funciones y rotulación JavaScript. | Copiar `use` a un archivo JS ordinario sería una instrucción inválida. | Separación explícita del entorno interactivo y marcación de los bloques mixtos. [Referencia de mongosh](https://www.mongodb.com/docs/mongodb-shell/reference/access-mdb-shell-help/). |
| Redundancia y redacción mecánica sobrevivientes. | Aumentaban longitud sin aportar orientación. | Se retiraron 91 párrafos de instrucciones genéricas redundantes donde ya había ejemplo y práctica concreta; se revisaron 24 frases de cierre en MATLAB, TypeScript y VB.NET para conservar una tarea concreta sin anticipar su resultado. |
| Casos iniciales sin una ficha o modelo suficientemente completo. | Dificultad para saber qué se espera en caso de fallo. | LaTeX recibe una fuente truncada exacta y contexto de PDF antiguo; Excel VBA muestra uno, dos y tres procedimientos completos; EF6 da tres IDs concretos y diferencia observación de predicción; PS Vita 12 explica su papel como punto de entrada. |

## Evidencia técnica posterior

El [verificador de esta contraprueba](../../herramientas/verificar_contraprueba_31.py) extrae directamente modelos de C/C++ y Bash y datos SQL publicados. Ejecutado en Linux aislado: **49 comprobaciones agrupadas, 11 controles negativos detectados** (29 de modelos C/C++, ocho de Bash, seis comparaciones de datos SQLite y seis verificaciones de bytes de archivos PowerShell). No se suman a ese número las comprobaciones históricas. El verificador de modelos SQLite 3.1 volvió a superar 115 comprobaciones incluyendo 12 variantes deliberadamente incorrectas.

También se comprobó la sintaxis de **44 bloques autónomos completos** (23 C y 21 C++ con compiladores 14.2.0 y advertencias estrictas), sin errores. Se omitieron 12 bloques que no eran autónomos por fragmentos o encabezados locales; los nuevos modelos de varios archivos sí fueron compilados y ejecutados en las pruebas de módulo. Se analizaron sintácticamente 92 bloques Python: 91 válidos y el error deliberado de comillas del capítulo 01 se detectó; esto no implica ejecución de los 91 ni resultados de estudiantes.

- Control estructural: 326 capítulos, 24 guías; cero errores y cero avisos.
- Control pedagógico: 326 recursos con al menos 12 ayudas identificables, 76 evaluaciones con ancla, 24 matrices de conceptos nucleares. Permanecen las 101 referencias repetidas a 24 tareas concretas de recuperación de módulo, identificadas en el corte anterior.
- 19 pruebas unitarias de los verificadores pasaron, incluida la de navegación incompleta añadida hoy.

## Puerta de calidad desde esta contraprueba

Antes de aprobar un ejercicio, resuélvelo a partir del enunciado, no desde la solución. Si hay datos auxiliares necesarios, entrégalos completos por separado (no la consulta de respuesta). Antes de dar por válido un bloque, comprueba el código exactamente como el estudiante lo puede copiar, incluidas barras, comillas, rutas, saltos y archivos. En lenguajes con compilador disponible, prueba fuente completa e incluye una variante que falle si se omite un requisito. Mantén una vía conceptual cuando falta herramienta; registra como pendiente lo que no ejecutaste. Conserva el estándar 3.1 y no prometas una calificación de excelencia sin evidencia independiente.

La ejecución de los entornos no disponibles y de otras variantes, revisión semántica granular de los símbolos y observación de aprendizaje con participantes consentidos siguen pendientes. No se modificaron equipos personales ni se generaron costos.
