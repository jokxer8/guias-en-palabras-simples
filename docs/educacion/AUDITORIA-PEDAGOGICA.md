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
