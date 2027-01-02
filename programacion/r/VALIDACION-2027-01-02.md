# Evidencia · R · 2 de enero de 2027

[Plan Maestro](PLAN-MAESTRO.md) · [Matriz](MATRIZ-CONOCIMIENTOS.md)

**Alcance:** 01–02; revisión documental de sintaxis, cálculos y casos discriminantes. No se encontró R ni Rscript en el entorno autorizado (command -v R Rscript), no se instalaron herramientas. Ejecución literal, diagnósticos reales y verificación de tipos en R quedan pendientes; no atribuir estos resultados a un intérprete R.

| Competencia | Control esperado | Mutante que falla | Restauración prevista |
|---|---|---|---|
| 01 Agrupar antes de dividir | (3+9+6)/3 = 6; tercer dato 0 → 4 | 3+9+6/3 = 14 | Restituir paréntesis; 6/4 |
| 01 Velocidad global | 20/4 = 5; 12/4 = 3 | 12+8/4 = 14 | Agrupar distancia total; 5/3 |
| 02 Conservar código | "007" (character), no 7 | 007 (double) | Comillas; comprobar typeof |
| 02 Recalcular | 6/3 = 2, 9/3 = 3 | No repetir asignación; conserva 2 | Recalcular; 3 |
| 02 Límite | 40,30,20 → TRUE,FALSE,FALSE | Mayor o igual: incluye 30 | Mayor estricto; repetir los tres casos |

Se ejecutaron **22 contrastes independientes con aritmética/comparaciones de Python** (no R), incluidos valores cero, medias fraccionarias, mutantes aritméticos y desigualdad estricta. No validan semántica de sintaxis ni mensajes del intérprete. Los nombres y tipos se cotejaron documentalmente; el caso texto/número solo se contrastó como pérdida de ceros en el modelo. Pruebas originales/mutantes/restauradas en R pendientes.

**Editorial:** dos capítulos, seis prácticas independientes, 24 pistas individuales, dos rectificaciones y tres SVG. Cierre acumulativo previsto al capítulo 05. El lector debe justificar resultados y registrar ayuda. La observación de aprendizaje permanece pendiente.

Fuentes: [manual R](https://cran.r-project.org/doc/manuals/r-release/R-intro.html), [aritmética](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Arithmetic.html), [asignación](https://stat.ethz.ch/R-manual/R-devel/library/base/html/assignOps.html), [tipos](https://stat.ethz.ch/R-manual/R-devel/library/base/html/typeof.html) y [comparaciones](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Comparison.html).

**Revisión visual:** los tres SVG se renderizaron con Inkscape a 380 px; se inspeccionaron localmente tipografía, contraste y encaje. No es una prueba de la vista publicada de GitHub.
