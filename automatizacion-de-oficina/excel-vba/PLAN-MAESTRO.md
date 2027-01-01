# Plan Maestro · Excel VBA desde cero

[← Portada](README.md) · [Capítulos](capitulos/README.md) · [Catálogo](../../README.md)

**17 publicados · 0 pendientes.** No necesitas conocimientos previos.

| Capítulo | Tema | Comprueba que puedes… | Estado | Correspondencia al índice consultado |
|---:|---|---|---|---|
| 01 | [Crea una macro de práctica segura](capitulos/01-crea-una-macro-de-practica-segura.md) | Ejecutar un mensaje en un libro propio. | Publicado | 1, 24, 27 |
| 02 | [Variables y funciones sencillas](capitulos/02-variables-y-funciones-sencillas.md) | Reconocer variables y usar una función de texto. | Publicado | 1, 28, 30–31 |
| 03 | [Celdas, rangos y nombres](capitulos/03-celdas-rangos-y-nombres.md) | Leer dos celdas de una hoja propia. | Publicado | 4–5 |
| 04 | [Decisiones y arreglos](capitulos/04-decisiones-y-arreglos.md) | Separar registros según una condición. | Publicado | 2–3 |
| 05 | [Recorre filas y detecta la última fila](capitulos/05-recorre-filas-y-detecta-la-ultima-fila.md) | Contar datos sin asumir un tamaño fijo. | Publicado | 14 |
| 06 | [Hojas, libros y referencias explícitas](capitulos/06-hojas-libros-y-referencias-explicitas.md) | Identificar el libro y hoja correctos. | Publicado | 10, 12–13, 20 |
| 07 | [Tablas, filtros y validación](capitulos/07-tablas-filtros-y-validacion.md) | Filtrar una tabla y comprobar filas. | Publicado | 11, 15, 19 |
| 08 | [Detecta duplicados sin eliminar](capitulos/08-detecta-duplicados-sin-eliminar.md) | Marcar coincidencias conservando los datos. | Publicado | 7 |
| 09 | [Formato condicional y rangos combinados](capitulos/09-formato-condicional-y-rangos-combinados.md) | Aplicar formato sin perder registros. | Publicado | 6, 9 |
| 10 | [Funciones propias y controles](capitulos/10-funciones-propias-y-controles.md) | Calcular un valor y seleccionar una opción. | Publicado | 8, 15 |
| 11 | [Resúmenes, tablas dinámicas y gráficos](capitulos/11-resumenes-tablas-dinamicas-y-graficos.md) | Revisar un indicador con su origen. | Publicado | 17, 21 |
| 12 | [Archivos y propiedades](capitulos/12-archivos-y-propiedades.md) | Identificar un archivo y metadatos del documento. | Publicado | 16, 22 |
| 13 | [Automatización entre aplicaciones y binding](capitulos/13-automatizacion-entre-aplicaciones-y-binding.md) | Distinguir referencias tempranas y tardías. | Publicado | 18, 23 |
| 14 | [SQL local, depuración y seguridad](capitulos/14-sql-local-depuracion-y-seguridad.md) | Consultar datos ficticios con parámetros y revisar errores. | Publicado | 25–31 |
| 15 | [Prácticas fáciles](capitulos/15-practicas-faciles.md) | Crear macros de cálculo y texto. | Publicado | 1–5, 24 |
| 16 | [Prácticas intermedias](capitulos/16-practicas-intermedias.md) | Revisar filas, tablas y duplicados. | Publicado | 6–15, 19 |
| 17 | [Prácticas avanzadas](capitulos/17-practicas-avanzadas.md) | Generar y comprobar un reporte reproducible. | Publicado | 16–23, 25–31 |

La numeración de la última columna corresponde a los capítulos del [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/). Es una correspondencia temática, no una reproducción del libro. Los temas históricos se revisarán a la luz de la [documentación oficial](https://learn.microsoft.com/en-us/office/vba/api/overview/excel), y los contenidos de panorama no implican instalar servicios. Las tres prácticas finales tendrán enunciados, pistas y soluciones por separado. Los estados no certifican la ejecución cuando la evidencia sigue pendiente.


## Recorrido acumulativo 3.2

[Preparación inicial: lectura o laboratorio](PREPARA-TU-ENTORNO.md)

Consulta la [matriz de conocimientos](MATRIZ-DE-CONOCIMIENTOS.csv) para identificar conceptos centrales, requisitos y evaluación prevista.

- Capítulos 01–04 → [evaluación del módulo 1](evaluaciones/EVALUACIONES.md#modulo-1) → [recuperación](evaluaciones/EVALUACIONES.md#recuperacion-1).
- Capítulos 05–08 → [evaluación del módulo 2](evaluaciones/EVALUACIONES.md#modulo-2) → [recuperación](evaluaciones/EVALUACIONES.md#recuperacion-2).
- Capítulos 09–12 → [evaluación del módulo 3](evaluaciones/EVALUACIONES.md#modulo-3) → [recuperación](evaluaciones/EVALUACIONES.md#recuperacion-3).
- Capítulos 13–14 → [evaluación del módulo 4](evaluaciones/EVALUACIONES.md#modulo-4) → [recuperación](evaluaciones/EVALUACIONES.md#recuperacion-4).

Las pruebas se registran con entorno y resultados; si faltan herramientas, conserva la predicción documental y marca la ejecución pendiente.

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.

**Corte 28/12, 3.2:** capítulos 09–10 incorporan prácticas independientes, ayudas, rectificaciones y repasos propios. En ese corte, el tramo 09–12 continuaba abierto. Ejecución específica pendiente; no se declara aprendizaje.

**Corte 29/12, 3.2:** capítulos 11–12 y evaluación del módulo 3 publicados tras revisión documental y contrapruebas de diseño; ejecución específica y observación educativa pendientes.

[Contrapruebas de diseño reproducibles 11–12](practicas/verificar_11_12.py): ejecutar con Python 3 desde la raíz de esta guía; no equivale a ejecutar el lenguaje o la aplicación de esta guía.

**Corte 30/12, 3.2:** capítulos 13–14 publicados con revisión documental y contrapruebas de diseño; ejecución específica y observación educativa pendientes. Módulo 4 cerrado editorialmente con evaluación y recuperación.

**Corte 31/12, 3.2:** capítulos 15–16 publicados; prácticas, contrapruebas de diseño y revisión documental. Ejecución específica pendiente. Práctica avanzada pendiente.

[Contrapruebas de diseño reproducibles 15–16](practicas/verificar_15_16.py): ejecutar con Python 3; no equivale a ejecutar el lenguaje ni su interfaz.

**Corte 01/01/2027, 3.2:** ruta editorial completa; contrapruebas de diseño del cierre, no ejecución de entorno específico ni validación pedagógica.

[Contrapruebas de diseño reproducibles](practicas/verificar_17.py): requiere Python 3 como verificador auxiliar; no ejecuta el lenguaje de la guía.
