# Auditoría pedagógica · Transición 3.0

[Catálogo](../../README.md) · [Metodología](METODOLOGIA-EDUCATIVA.md) · [Plan Maestro](../../PLAN-MAESTRO.md)

**Corte inicial: 27 de diciembre de 2026.** Rama de partida main, commit [670cda6ea53acde78fb4049addfbc0d549ac55dd](https://github.com/jokxer8/guias-en-palabras-simples/tree/670cda6ea53acde78fb4049addfbc0d549ac55dd). Punto de restauración comprobado: [respaldo/antes-eps-3-20261227](https://github.com/jokxer8/guias-en-palabras-simples/tree/respaldo/antes-eps-3-20261227), mismo commit. No se reescribe historial ni se eliminan materiales.

## Inventario y alcance real

- 326 capítulos, 24 guías, 8 categorías. Revisados el README y los 24 planes; 326 registros en el [inventario base](INVENTARIO-BASE-2026-12-27.csv) con referencias de pistas, soluciones, imágenes y señales estructurales.
- La comprobación automática de la copia de partida leyó archivos Markdown y SVG, detectó 262 señales no bloqueantes (no son 262 errores confirmados), sin destinos relativos rotos fuera de bloques literales ni SVG XML inválidos. Las [señales base](SENALES-BASE-2026-12-27.csv) son candidatos a verificar manualmente, no un diagnóstico pedagógico.
- Inspección semántica focalizada: Python 01–18, TypeScript 01–08, Algoritmia 01, Git 01, SQL 01 y Linux 21 = 30 capítulos distintos (9,2 % de 326). En TypeScript la intervención de esta tanda se limita a honestidad de evidencia; falta adaptación pedagógica general. Los restantes 296 capítulos no se declaran revisados semánticamente. [Inventario actual con estado por capítulo](INVENTARIO-ACTUAL-2026-12-27.csv).
- [Matriz de 41 hallazgos de la revisión](MATRIZ-HALLAZGOS-2026-12-27.csv): guía, capítulo, archivo, evidencia, gravedad, solución, estado y comprobación. El estado «corregido editorialmente» no equivale a una comprobación técnica total.

## Gravedad

| Gravedad | Criterio | Acción |
|---|---|---|
| Crítico | Invalida una evaluación, enseña un error importante o compromete seguridad. | Corregir antes de publicar ese contenido. |
| Alto | Obstáculo importante para comprensión/autonomía. | Prioridad próxima, no multiplicar el problema. |
| Medio | Dificulta continuidad o claridad. | Corrección de ruta por tandas. |
| Bajo | Presentación o consistencia. | Regularizar sin desplazar hallazgos de fondo. |

## Correcciones de este corte

| Capítulo | Evidencia de partida | Cambio y estado |
|---|---|---|
| Python 18 | H1 y «Las piezas que vas a usar» repetidos; tabla y JSON de respuestas visibles antes de la predicción. | Duplicados eliminados, tabla de trabajo sin respuestas; solución aparte, pruebas históricas preservadas. |
| Python 16–17 | Resultados de retos ya visibles. | Predicción vacía, resultados separados y recuperación/ayuda gradual. |
| Python 01–15 | Prácticas no graduadas ni repaso uniforme. | Tres actividades por capítulo, pistas progresivas, soluciones y autoevaluación; algunas variantes técnicas pendientes. |
| Linux 21 | Incidente con causa enunciada antes de diagnosticar. | Laboratorio guiado separado de evaluación independiente con causa reservada al instructor; ejecución de nuevas variantes pendiente de VM. |
| SQL 01 | DDL e instrucciones de entorno distraían del primer SELECT. | Preparación auxiliar [SQLite](../../bases-de-datos/sql/PREPARA-TU-ENTORNO.md); prácticas independientes. |
| Git 01 | Demasiadas órdenes de terminal y Git juntas. | [Preparación](../../control-de-versiones/git/PREPARA-TU-ENTORNO.md) y cinco comprobaciones con editor y estado local, sin configuración global. |
| Algoritmia 01 | Objetivo y utilidad redundantes, predicción revelada en diagrama. | Conserva situación cotidiana, separa propósito, predicción y verificación; tres prácticas. |
| TypeScript 01–08 | Equivalencia de JavaScript no aporta diagnósticos de TypeScript; varias predicciones reveladas. | Corrige el primer comando y etiquetas de evidencia; extensión pedagógica de los ocho pendiente. |

## Pruebas realizadas y límites

- Python 3.12.16 Linux: 88 comprobaciones de proceso de las soluciones 01–12 (incluyendo fallos deliberados y archivos físicos) mediante el [verificador del piloto](../../herramientas/verificar_piloto_python.py). Cuatro [evaluaciones acumulativas](../../programacion/python/EVALUACIONES-ACUMULATIVAS.md) comprobaron 27 procesos y tres pruebas unitarias. Código original de soluciones 13–18 preservado y contrastado con el commit de partida; su evidencia previa sigue vigente para ese código, no para todas las nuevas tareas.
- SQLite 3.55.0 Linux: cinco consultas en memoria contra la preparación y comprobación de los datos intactos. Git 2.56.1 Linux: tres escenarios de estado e historial con carpetas desechables, incluidos archivo no preparado y segundo commit.
- El [verificador estructural](../../herramientas/verificar_catalogo.py) tiene siete pruebas unitarias (incluye enlace real roto, texto literal que no debe marcarse, encabezado duplicado, SVG inválido, alt ausente, inventario y recuento global).
- Tras las correcciones: 326/24, cero errores estructurales y 253 señales no bloqueantes en el [registro posterior](SENALES-POST-2026-12-27.csv). Las seis imágenes SVG modificadas se analizaron y renderizaron; no es certificación en navegador. La ejecución nueva de Linux 21, TypeScript real y otras tecnologías, Windows/macOS y las variantes no ensayadas siguen pendientes. No se instalaron herramientas ni se accedió a la infraestructura personal. No existe evaluación formal de estudiantes. Los resultados de la auditoría inicial no son una calificación experimental de la metodología.

## Fases y seguimiento

| Fase | Alcance | Estado |
|---|---|---|
| 1 | Inventario, copia de restauración, documentación y correcciones prioritarias | Implementada en este corte, con señales pendientes. |
| 2 | Piloto Python 18/18, actividades, rúbrica y evaluaciones | Revisión editorial implementada; pruebas no cubiertas y observación pedagógica pendientes. |
| 3 | Algoritmia, Git, GitHub, SQL, Linux y Bash | Prioridades puntuales realizadas; resto pendiente de revisión por capítulo. |
| 4 | Resto de rutas, nuevas guías en estándar 3.0 | Pendiente por ruta; no adjudicar nivel ni corrección sin inspección. |
| 5 | Rutas integradoras, proyectos y competencia aplicada | [Planificado](RUTAS-DE-APRENDIZAJE.md); implementación y evaluación pendientes. |

Mantén la matriz con estados y evidencias posteriores, no borres hallazgos históricos. Cada lote futuro documentará cuántos capítulos se inspeccionaron realmente, cambios, prácticas, pruebas, limitaciones y próximo paso. Cero avisos automáticos no demuestra aprendizaje.
## Segundo corte · Revisión integral del catálogo (27 de diciembre de 2026)

Por decisión del autor, la fase de adaptación editorial de las guías existentes se ejecuta en este corte, no mediante publicaciones parciales futuras. La base de trabajo es [main después del piloto 3.0, 16abf6d](https://github.com/jokxer8/guias-en-palabras-simples/tree/16abf6ded49c2322a59bdfb3d8c79a1f86e1a08e). El respaldo de la versión anterior y el primer inventario se mantienen inalterados.

- **326 capítulos y 24 guías revisados individualmente**, incluido el recorrido documental de PS Vita. No se añadieron capítulos numerados ni se modificaron los objetivos de las rutas. Los ejemplos originales se preservaron, salvo las aclaraciones o reparaciones documentadas.
- Se revisaron objetivos, requisitos, piezas de sintaxis antes de la acción, predicción, ejemplos, prácticas diferenciadas, criterios específicos, pistas, rectificaciones, repaso y continuidad. Las guías tienen una evaluación acumulativa accesible: [24 rutas y 76 encargos por módulos](INDICE-EVALUACIONES.md). Se mantienen las prácticas de cierre previstas.
- Correcciones destacadas: expresiones regulares de .NET Framework 07 (texto duplicado y sintaxis dañada reconstruida); Oracle 03 (NVL, no COALESCE en el ejemplo); VBA 08 (CountIf no distingue mayúsculas/minúsculas, Trim solo detecta vacío); PowerShell 07 (Get-Content y Test-Path tienen funciones diferentes); referencias del plan LaTeX 06–07; navegación PS Vita 11–12; criterios diferenciados para las prácticas.
- 77 SVG incorporaron título o descripción derivados de su contenido original, con píxeles idénticos antes y después al renderizar con Inkscape a 360 px. Se añadieron 16 diagramas Mermaid simples con texto equivalente para los temas sin diagrama detectado anteriormente; la sintaxis y referencias se revisaron, no se certificó el renderizado en navegador.
- [Inventario integral](INVENTARIO-INTEGRAL-2026-12-27.csv) con estado editorial de cada capítulo y [matriz por categoría](revision-integral-2026-12-27/README.md) con las limitaciones específicas. Se conserva la matriz inicial de 41 hallazgos como evidencia histórica.

### Comprobaciones nuevas en entorno aislado

| Alcance | Resultado verificable | Límites |
|---|---|---|
| Python, capítulos 01–12 | [88 procesos](../../herramientas/verificar_piloto_python.py) correctos en Linux con Python 3.12.16. | No todas las variaciones ni Windows/macOS. |
| Python, capítulos 13–18 | [64 comprobaciones](../../herramientas/verificar_python_13_18.py): entornos virtuales, pruebas de reglas, casos físicos de texto/CSV y 5 pruebas unitarias. | Casos definidos, no un certificado de aprendizaje. |
| C y C++ | 11 ejemplos C y 10 C++ recompilados y ejecutados con GCC/G++ 14.2.0, C17/C++17, -Werror -Wall -Wextra -Wpedantic, 21/21. | No comprende las nuevas prácticas ni otros compiladores. |
| SQL (SQLite) | [57 comprobaciones en memoria](../../herramientas/verificar_retos_sqlite_3.py), SQLite 3.55.0, incluyendo cambio SCAN a SEARCH con índice. | Reproduce datos de los retos; no extrae Markdown automáticamente, no valida permisos, rendimiento o comandos CLI, ni otros motores. |
| Bash | 43 bloques superaron bash -n. | Sintaxis, no comportamiento ni ejecución en VM. |
| Catálogo | 9 pruebas unitarias, 326 capítulos y 24 rutas, 0 errores estructurales; [señales del corte](SENALES-INTEGRAL-2026-12-27.csv). | Se mejoró la detección de Mermaid y nombres reales de rectificación; no implica auditoría de disponibilidad de cada enlace externo ni eficacia educativa. |

### Estado y continuidad

Fases 3 y 4: adaptación editorial de las rutas publicadas completa en este corte, con limitaciones técnicas declaradas por ruta. El estado **pedagógico** continúa pendiente en todas: no se ha realizado un estudio con participantes, y no se acredita competencia profesional. Los nuevos retos de MySQL, PostgreSQL, SQL Server, MongoDB, Oracle, MATLAB, TypeScript (tsc), VBA, .NET, EF6, PowerShell, LaTeX, entornos systemd y otras plataformas requieren sus respectivos entornos; no se instalaron herramientas ni se manipuló una consola real. La fase 5 (rutas profesionales integradoras) sigue planificada, no publicada ni aprobada como nuevo alcance.

A partir de la siguiente tanda diaria, todo capítulo nuevo se redacta y verifica directamente con el estándar 3.0; las correcciones posteriores serán mejoras basadas en pruebas o feedback, no una repetición del proceso anterior. Evita duplicar guías, prácticas o registros.

## Tercer corte · Perfeccionamiento 3.1 (27 de diciembre de 2026)

**Referencia auditada:** [141ff28333aaa6d7336b77720fae7c50d3612f45](https://github.com/jokxer8/guias-en-palabras-simples/tree/141ff28333aaa6d7336b77720fae7c50d3612f45). Se verificó que main coincidía con esta versión al comenzar. Por decisión del autor se conserva la estructura 3.0, pero se corrigen problemas de fondo detectados en una segunda auditoría crítica. No basta con añadir secciones, ni con cumplir un contador de capítulos.

| Hallazgo de la segunda auditoría | Intervención de este corte |
|---|---|
| Evaluación de Python 01–04 exige `elif` y `>` antes de enseñarlos. | [Python 04](../../programacion/python/capitulos/04-toma-decisiones-con-if.md): comparación, igualdad, límite, tres rutas, orden, caso guiado y ejercicio antes de evaluar; puentes adicionales de parámetros, desempaquetado, acumulación, archivos, errores y módulos. [Evaluaciones](../../programacion/python/EVALUACIONES-ACUMULATIVAS.md). |
| Datos de C# no detectan la ausencia de desempate ni el uso de títulos como identificador. | [Evaluación del módulo 2](../../programacion/csharp/evaluaciones/EVALUACIONES.md#evaluacion-2): X4 Agenda después de X3 Lápiz con prioridad 1; X5 Cuaderno repetido; duración 0 frente a ausencia, retención de lista, persistencia y variantes incorrectas. Resultado modelo X4, X3, X1, X5; ejecución .NET pendiente. [C# 09](../../programacion/csharp/capitulos/09-guarda-y-recupera-json.md) presenta una transformación mínima antes del programa completo. |
| Git 04–06 carecía del dato inválido y de su origen. | [Caso de evaluaciones de Git](../../control-de-versiones/git/EVALUACION-ACUMULATIVA.md): identifica registros, ramas, Domingo inválido, criterio y reversión; probado con repositorios locales temporales. |
| GitHub 08 pedía interpretar un flujo no suministrado. | [GitHub Actions 08](../../control-de-versiones/github/capitulos/08-github-actions.md): maqueta de ejecución, dos pasos correctos y otro omitido, aviso de cuota sin ejecución y estados diferenciados. Sin consumo de Actions. |
| TypeScript módulo 2 no definía tarifa. | [Evaluaciones de TypeScript](../../programacion/typescript/practicas/EVALUACIONES-ACUMULATIVAS.md): tarifa definida, caso alternativo, datos de confirmación y comprobaciones para detectar omisiones. |
| Linux 01 exigía VM aunque era conceptual; Linux 21 no ofrecía alternativa independiente autodidacta. | [Linux 01](../../sistemas-operativos/linux/capitulos/01-que-es-linux.md) comienza sin instalación; respuesta guiada separada. [Linux 21](../../sistemas-operativos/linux/capitulos/21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md) conserva caso operativo con docente y añade D1/D2 ficticios, evidencias por etapas, causas en la rectificación y rúbrica documental distinta de la prueba operativa. |
| PS Vita 12 no proporcionaba fichas completas. | [PS Vita 12](../../videojuegos-y-consolas/ps-vita-sd2vita/capitulos/12-antes-de-cambiar-la-consola.md): tres fichas documentales; observación física opcional y autorizada no equivale a intervención; se conserva recorrido de seguridad. |
| Algoritmia 02 invita a pasar al siguiente capítulo antes de las prácticas. | [Algoritmia 02](../../programacion/algoritmia/capitulos/02-toma-decisiones-y-prueba-los-limites.md) sitúa la continuación al cierre; se alinea la navegación de las rutas y se evita exigir Python para prácticas de papel de Algoritmia. |
| Primeros capítulos recuerdan una lección inexistente; falta preparación del entorno. | Exploración cotidiana en lugar de requisito previo y recursos de preparación conceptual/laboratorio para los entornos especializados. Ningún gasto, instalación ni equipo del autor utilizado. |
| Pistas, rectificaciones y recuperación repetitivas; evaluaciones desconectadas. | Se revisan por ruta los retos, ayudas y respuestas; 4 ayudas ocultas por práctica, recuperación con datos o casos de módulo enlazados; las 76 evaluaciones quedan conectadas a su cierre y cuentan con retorno/refuerzo y criterios. Se incorporan 24 matrices de conocimientos protagonistas. Consulta el [registro por categoría y matrices](revision-3.1-2026-12-27/README.md). |
| Rúbricas con escalas incompatibles. | [Instrumentos separados](RUBRICAS-DE-EVALUACION.md): autonomía formativa 0–4, rúbrica acumulativa de 100 puntos con requisitos esenciales, equivalencia orientativa de escalas diagnósticas y entorno faltante aparte. |
| Falta evidencia de estudiantes reales. | [Protocolo e instrumento de observación](PILOTO-OBSERVACION.md) preparado, con evaluación inicial, actividad independiente, ayuda, error, retención y transferencia. No se contactó a participantes ni se inventaron observaciones. |

### Indicadores comparables

El [registro 3.1](revision-3.1-2026-12-27/README.md) contiene ocho inventarios de cambios, [indicadores antes/después](revision-3.1-2026-12-27/INDICADORES.csv) y [señales posteriores](revision-3.1-2026-12-27/SENALES-POST-3.1.csv). Los estados anteriores de verificación técnica se conservan como histórico. El nuevo control es diferente del estructural: incluye señales sobre prerrequisitos del primer capítulo, coincidencias de pistas, cobertura de ayudas, rectificaciones repetidas, recuperación, navegación, rúbrica y evaluación. Ningún detector garantiza comprensión semántica; también se amplió la detección de anclas numéricas reales y se comprobó que un ancla inexistente no pase por su aspecto.

| Indicador de detección | Base auditada 3.0 | Corte 3.1 |
|---|---:|---:|
| Guías / capítulos | 24 / 326 | 24 / 326 |
| Capítulos con recurso que contiene al menos 12 ayudas numeradas identificables | 113 | 326 |
| Evaluaciones con acceso anclado desde capítulo de cierre | 10 de 76 | 76 de 76 |
| Matrices de conocimientos de ruta identificadas | 0 | 24 |
| Candidatos por texto de pista idéntico entre al menos cuatro archivos | 566 | 0 |
| Razón de rectificación repetida al menos tres veces en un archivo | 53 | 0 |
| Repasos con formulación genérica detectada por los patrones del script | 238 | 0 |
| Referencias al capítulo anterior en primeras lecciones (candidatos) | 13 | 0 |
| Señales pedagógicas candidatas (todas las familias) | 1.754 | 101 |
| Errores / avisos del verificador estructural | 0 / 0 | 0 / 0 |

Estas cifras se obtuvieron con la misma versión del verificador 3.1 sobre el commit de partida y el corte posterior. Pueden diferir de los recuentos de la auditoría anterior porque las reglas de detección no son idénticas. **Se cotejaron las 101 señales restantes:** son repeticiones textuales de enlaces de recuperación acumulativa; conducen a 24 destinos distintos, todos con escenarios y datos concretos. Se mantienen deliberadamente como señales revisables, no como 101 problemas de aprendizaje. La agrupación por módulo se usa para evitar que el estudiante repita decenas de ejercicios innecesarios.

**Alcance del cambio comprobado por archivos:** 326 capítulos modificados, 305 capítulos con cambios en sus materiales de pistas y 326 con cambios en su rectificación (los otros 21 conservan pistas previamente específicas, revisadas sin modificación). Debido a que algunas guías agrupan materiales, son 250 archivos de pistas y 296 de rectificación/soluciones modificados, incluidos los encargos acumulativos. Se verificaron 76 módulos y sus enlaces; actualizadas 24 matrices de conocimientos, portadas, índices y planes individuales. Se preservó la numeración y no se eliminó ningún archivo. Los 18 tests unitarios de ambos verificadores pasaron. Las correcciones de pruebas y puentes específicos están descritas en los archivos de las rutas; no se equipara una modificación con una ejecución.

**El descenso de señales no sustituye el análisis del contenido.** Las referencias repetidas a una actividad de módulo pueden ser correctas si el enlace lleva a un caso concreto. No se cambia el verificador para ocultar esas señales; se conserva el resultado para revisión.

### Evidencia técnica y alcance real

| Tecnología / área | Comprobaciones de 3.1 | Qué queda sin certificar |
|---|---|---|
| Python 3.12.16 Linux | [56 comprobaciones nuevas](../../programacion/python/practicas/verificar_evaluaciones_3_1.py) a partir de bloques de Markdown y archivos físicos; cuatro reglas defectuosas detectadas (límite, cero, nombre vacío, duplicado) y grupo de tres unitarias. Repetidos correctamente los verificadores de 88 y 64 comprobaciones históricos, sin sumar como casos nuevos. | Todas las variantes nuevas de repaso y otros sistemas operativos. |
| Git 2.56.1 Linux | 17 aserciones reales, 13 comprobaciones y cuatro controles negativos; repositorios y remoto bare local de práctica. | No prueba todos los retos individuales ni Windows/macOS. |
| Algoritmia | 13 comprobaciones de trazas y cuatro variantes erróneas con datos reproducidos en Python. | Es contraste de razonamiento, no evaluación de una persona. |
| GitHub | Tres casos reales de `test -s` local: ausente, vacío y con texto; estados de Actions revisados documentalmente. | No se ejecutó Actions ni se certificó la interfaz. |
| Bash 5.2.37 GNU Linux | [26 aserciones](../../sistemas-operativos/bash/verificacion/verificar-3.1.py) satisfactorias, cinco detectan variantes incorrectas, casos reproducidos diferenciados de bloques publicados. | No todas las nuevas actividades ni otros intérpretes. |
| Linux | Bloques publicados 07 y 11 en directorio temporal: comprobación de permisos y recuperación de bytes originales. | VM completa, systemd operativo y expediente C no ejecutados. |
| C# | Modelos, datos discriminantes, resultados y errores revisados documentalmente. | SDK .NET no disponible; no se afirma que se ejecutó el programa. |
| Excel VBA, LaTeX, .NET Framework, EF6, PowerShell | 27 contrastes documentales/reproducidos en Python de resultados y reglas. | No son ejecución de esas tecnologías; no había los entornos específicos. El binario pdfLaTeX no disponía de article.cls. |
| PS Vita | Fichas y casos documentales, sin modificar hardware. | Pruebas físicas pendientes. |
| C (GCC 14.2.0/C17) y C++ (G++ 14.2.0/C++17) | [C](../../programacion/c/VALIDACION-3.1.md): 25 comprobaciones agrupadas (16 iniciales más 9 bloques completos); [C++](../../programacion/cpp/VALIDACION-3.1.md): 17 (9 iniciales más 8 bloques completos). Seis mutantes detectados; compilación estricta y ejecución aislada. | Módulos 2/3 completos, otras variantes y compiladores pendientes. |
| TypeScript | [16 comprobaciones de comportamiento](../../programacion/typescript/VALIDACION-3.1.md), Node 24.24.0 con eliminación de anotaciones; tres mutantes detectados. | No compilación estática con tsc ni Playground. |
| MATLAB y VB.NET | Modelos de código y evaluaciones revisados y ampliados. | Ejecutables en sus entornos pendientes. |
| SQL en SQLite 3.55.0 | [115 comprobaciones](../../bases-de-datos/sql/practicas/verificar_modelos_31.py) con modelos extraídos de los Markdown, incluyendo 12 variantes deliberadamente incorrectas detectadas; ejecución Linux en bases desechables. | Casos de comandos/entornos no cubiertos y todos los otros motores. |
| MySQL, PostgreSQL, SQL Server, MongoDB y Oracle | Revisión de enunciados, datos, ayudas, soluciones y casos discriminantes; comprobación documental. | Ejecución real específica de cada motor no confirmada; SQLite no la reemplaza. |

### Límites y siguiente paso

Las matrices identifican los conceptos **nucleares** de cada capítulo y sus dependencias, no un diccionario exhaustivo de cada operador, carácter o comando auxiliar; deben ampliarse al detectar una dependencia no explicada. Un ejemplo nuevo que aún no se ejecutó conserva estado documental. El control estructural, la lectura editorial y la ejecución de casos definidos no constituyen un estudio de aprendizaje. Los participantes reales, pruebas técnicas aún no disponibles, nuevas variantes individuales no ejecutadas y revisión visual en navegador continúan como deuda explícita. No se afirma el logro del nivel profesional por haber completado una guía.

Desde la próxima tanda se aplica 3.1 antes de publicar: revisión específica del enunciado, datos y prerrequisitos; resolver y comprobar; ayudas progresivas y retroalimentación; evaluación de omisiones; retorno y repaso. Se mantienen los temas, horarios y autorizaciones del Plan Maestro. Las rutas profesionales se implementarán únicamente dentro del alcance que se acuerde; no se crean por cumplir una cuota.

## Contraprueba posterior de 3.1

Se revisó el corte publicado 8ef3c33c antes de solicitar una nueva auditoría independiente. Consulte el [informe de contraprueba](CONTRAPRUEBA-3.1-2026-12-27.md): se resolvieron defectos de datos auxiliares, modelos de evaluación incompletos, barras dobles en Bash, navegación rota y claridad de las primeras lecciones. 49 comprobaciones agrupadas y 11 controles negativos, más comprobación sintáctica C/C++ y Python. Se mantienen los inventarios históricos 3.1; la contraprueba no sustituye validación real con estudiantes.

### Corrección puntual del repaso Python 04 (27/12/2026, revisión de la tarde)

Sobre el corte de la contraprueba `1ac928ee` persistía un ejercicio de reparación a 30 días sin programa de partida ni definición del cobro por vehículo. Se incorporó un [caso reproducible con código defectuoso](../../programacion/python/capitulos/04-toma-decisiones-con-if.md), cuatro pistas graduales y [rectificación independiente](../../programacion/python/practicas/04-rectifica-tu-solucion.md#repaso-30-días--estacionamiento). La regla admite 1–4 vehículos y cobra 10 pesos por vehículo; cero y cinco muestran avisos sin total. El [verificador específico](../../programacion/python/practicas/verificar_repaso_04.py) ejecutó ocho procesos desde los dos bloques literales con Python 3.12.16 en Linux: el defectuoso rechazó cuatro, los otros tres casos coincidieron con la regla, y el corregido cumplió los cuatro. El cambio de un solo operador se comprobó por igualdad del resto del código. Es una validación adicional y acotada, no una revisión masiva ni una observación de estudiantes; no modifica el número de capítulos ni las mediciones del corte anterior.

## Tercera auditoría y respuesta 3.2

La auditoría independiente del corte 7db4ab41 valoró el diseño con 8,9/10 (no eficacia medida). La respuesta versionada en el [informe 3.2](TERCERA-AUDITORIA-2026-12-27.md) y el [registro de revisión](revision-3.2-2026-12-27/README.md) incluye datos discriminantes, pruebas de omisiones, carga cognitiva, pistas, recuperación, enlaces, rúbrica y piloto. Se mantienen los antecedentes intactos y se separan evidencias de ejecución, revisión documental y aprendizaje pendiente.

## 28 de diciembre · Primera tanda ordinaria 3.2

[Registro de publicación del 28](PUBLICACION-2026-12-28.md): veinte capítulos nuevos, 60 prácticas independientes, 244 ayudas adicionales (240 individuales, cuatro acumulativas), 60 repasos individuales, matrices en las 26 rutas y un encargo acumulativo nuevo en AngularJS. Se preserva el corte histórico y se aplica el estándar desde el diseño. Quedan dos señales justificadas de PS Vita y una de Angular abierto hasta 04; no equivalen a defectos confirmados. La ejecución en entornos específicos y la observación con estudiantes se indican por separado.


## 29 de diciembre · Segunda tanda ordinaria 3.2

[Registro de publicación](PUBLICACION-2026-12-29.md): 20 capítulos, 60 prácticas e igual número de repasos individuales, ocho evaluaciones acumulativas, 366 capítulos y 26 guías. Verificadores generales sin errores, 30 unitarias, 4.440 ayudas detectadas, 85 de 85 rectificaciones directas y dos señales justificadas de Vita. Las pruebas de entorno, los modelos y la revisión documental se registran por separado; el piloto de estudiantes sigue pendiente.

## 30 de diciembre · Tercera tanda ordinaria 3.2

[Registro de publicación](PUBLICACION-2026-12-30.md): 20 capítulos, 60 prácticas, 60 repasos individuales y cuatro evaluaciones de cierre. 386 capítulos y 26 guías. Verificadores generales: 0 errores/avisos, 30 pruebas unitarias, 4.688 ayudas y 89/89 rectificaciones directas; dos señales Vita justificadas. Los 21 SVG se cotejaron visualmente. Se corrigió una práctica que repetía el ejemplo guiado en Excel VBA 14 y se repitieron las pruebas. Los contrastes de diseño, el comportamiento de bloques literales y la ejecución específica de cada tecnología se mantienen separados. No hay resultados observados en estudiantes.

## 31 de diciembre · Cuarta tanda ordinaria 3.2

[Registro de publicación](PUBLICACION-2026-12-31.md): 20 capítulos, 60 prácticas, seis evaluaciones acumulativas. 406 capítulos en 26 guías; EF6 16/16, nueve rutas activas. Se corrigió un duplicado de la tabla global de prácticas finales; los tres números de cierre se muestran de manera independiente. 95/95 evaluaciones con enlace y rectificación directa, 4.944 ayudas en 1.236 grupos, 30 unitarias, 0 errores/avisos; dos señales Vita justificadas. Pruebas documentales, modelos y ejecución literal acotada informadas por separado. No se acredita ejecución de entornos específicos ausentes ni resultados de estudiantes.

## 1 de enero de 2027 · Quinta tanda ordinaria 3.2

[Registro de publicación](PUBLICACION-2027-01-01.md): 16 capítulos, 48 prácticas y 192 pistas; cinco rutas completas editorialmente. 422 capítulos, 26 guías, 95 evaluaciones modulares con enlace y rectificación directa; dos encargos integradores finales adicionales (VB.NET y Excel VBA). 5.136 ayudas en 1.284 grupos completos, 30 unitarias, 0 errores/avisos estructurales y las dos señales Vita justificadas. 17 SVG revisados. Se mantienen separadas la revisión documental, los modelos, la ejecución en Node y la validación en el entorno específico. La observación pedagógica continúa pendiente.

## 2 de enero de 2027 · Sexta tanda ordinaria 3.2

[Registro de publicación](PUBLICACION-2027-01-02.md): 16 capítulos, 48 prácticas y tres evaluaciones acumulativas. 438 capítulos en 31 guías; 98/98 módulos con enlaces y rectificaciones directas; 5.340 pistas, 1.335 grupos completos. 30 unitarias y cero avisos/errores estructurales. Seis señales candidatas conservadas: dos justificadas de Vita y cuatro de rutas nuevas cuyos primeros módulos todavía no cierran. La ejecución literal de Perl, los contrastes de diseño, la revisión de SVG y el aprendizaje individual se mantienen separados.
