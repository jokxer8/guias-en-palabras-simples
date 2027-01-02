# Plan Maestro · R desde cero

[← Portada](README.md) · [Capítulos](capitulos/README.md) · [Catálogo](../../README.md)

**2 publicados · 26 pendientes.** Desde cero, orientado a análisis estadístico y reproducibilidad.

Índice consultado: [R Notes for Professionals, GoalKicker](https://books.goalkicker.com/RBook/) (mayo de 2018, 127 temas; recopilación de Stack Overflow Documentation, texto CC BY-SA según el editor). Los ejemplos y diagramas son propios, no reproducimos el libro. Referencia primaria: [An Introduction to R](https://cran.r-project.org/doc/manuals/r-release/R-intro.html).

| Capítulo | Tema | Comprueba que puedes… | Estado | Capítulos del libro |
|---:|---|---|---|---|
| 01 | [Entorno y primer cálculo](capitulos/01-entorno-y-primer-calculo.md) | Distinguir consola y archivo; interpretar una expresión con unidades. | Publicado | 1, 3, 120 |
| 02 | [Variables, tipos y operadores](capitulos/02-variables-tipos-y-operadores.md) | Guardar números, texto y valores lógicos y recomputar un cociente. | Publicado | 2, 3, 15–17, 119 |
| 03 | Vectores, índices y reciclaje | Elegir índices y detectar reciclajes. | Pendiente | 11, 34, 39, 97 |
| 04 | Matrices y listas | Seleccionar columnas y elementos por estructura. | Pendiente | 4, 9–10 |
| 05 | Marcos de datos, factores y ausencias | Distinguir ausencia, cero y categorías. | Pendiente | 18, 29, 66 |
| 06 | Importación y exportación de texto y CSV | Leer y exportar datos sintéticos. | Pendiente | 20, 91–92, 96 |
| 07 | Filtrar, ordenar y seleccionar | Seleccionar registros y ordenar. | Pendiente | 39, 52 |
| 08 | Decisiones, ciclos y funciones | Separar reglas y funciones simples. | Pendiente | 51, 62, 87, 105 |
| 09 | Familia apply, vectorización y agrupación | Comparar transformaciones por grupos. | Pendiente | 19, 31–32, 65, 68, 124 |
| 10 | Texto, fechas y expresiones regulares | Interpretar texto y fechas con formato conocido. | Pendiente | 6–7, 12–14, 30, 55, 57, 99–100, 115 |
| 11 | Limpieza, duplicados y datos faltantes | Identificar ausencias y duplicados. | Pendiente | 66, 73 |
| 12 | Unir y resumir tablas | Unir sin multiplicar filas por accidente. | Pendiente | 77, 124 |
| 13 | Reorganizar datos: formato ancho y largo | Cambiar estructura conservando observaciones. | Pendiente | 60, 114 |
| 14 | Gráficos básicos y lectura | Leer ejes y elegir representación. | Pendiente | 25–27, 85, 106 |
| 15 | ggplot2, tidyverse y tuberías | Construir gráfico con capas y tuberías explicadas. | Pendiente | 21, 28, 35, 44, 77, 116 |
| 16 | data.table como alternativa | Filtrar y agrupar con sintaxis alternativa. | Pendiente | 23–24 |
| 17 | Probabilidad, semillas y muestreo | Repetir una simulación con semilla y explicar muestra. | Pendiente | 37, 101, 117 |
| 18 | Estadística descriptiva y distribuciones | Describir centro, dispersión y distribución. | Pendiente | 46, 80 |
| 19 | Comparaciones, incertidumbre y pruebas | Comparar grupos expresando incertidumbre. | Pendiente | 63, 70 |
| 20 | Regresión lineal e interpretación | Interpretar residuales y coeficientes. | Pendiente | 5, 22, 111 |
| 21 | GLM y series temporales | Distinguir regresión y pronóstico temporal. | Pendiente | 45, 56, 59 |
| 22 | Aprendizaje automático y evaluación | Separar entrenamiento y evaluación. | Pendiente | 64, 78, 103, 107–108, 110 |
| 23 | Reproducibilidad, paquetes y diagnóstico | Reproducir entorno y diagnosticar errores. | Pendiente | 8, 40–43, 50, 74, 76, 90, 118, 120, 126–127 |
| 24 | Reportes, Shiny, SQL y JSON | Producir informe local con datos ficticios. | Pendiente | 47, 49, 53–54, 61, 81, 83, 93, 104, 112, 123 |
| 25 | Panorama de técnicas avanzadas | Reconocer límites de métodos y recursos especializados. | Pendiente | 33, 36, 38, 48, 58, 67, 69, 71–72, 75, 79, 82, 84, 86, 88–89, 94–95, 98, 102, 109, 113, 121–122, 125 |
| 26 | Prácticas fáciles | Resolver cálculos y selección de datos. | Pendiente | Síntesis 01–08 |
| 27 | Prácticas intermedias | Combinar transformación y gráficos. | Pendiente | Síntesis 09–16 |
| 28 | Prácticas avanzadas | Entregar análisis reproducible con límites y evidencia. | Pendiente | Síntesis 17–25 |

Los temas especializados de capítulos 23–25 se tratan como panorama: minería de texto, servicios REST, web scraping/crawling, GPU, Spark, análisis de imágenes, objetos S4, supervivencia, Fourier y ODE no serán requisitos de primeros proyectos ni implicarán servicios o paquetes instalados. Temas de redes sociales, extracción web y adquisición externa quedan fuera de prácticas por privacidad, acceso y cambios de API; los ejemplos serán locales, ficticios y reproducibles. Orientaciones antiguas de paquetes se contrastarán con versiones vigentes al redactar. No se afirma cobertura exhaustiva de cada capítulo del libro.

## Recorrido y comprobación 3.2

| Tramo | Evaluación inicial | Para continuar |
|---|---|---|
| 01–05 · Fundamentos | Pendiente al cierre 05 | Reconocer datos y estructura. |
| 06–10 · Preparación | Pendiente al cierre 10 | Importar y transformar. |
| 11–16 · Análisis | Pendiente al cierre 16 | Limpiar, agrupar y visualizar. |
| 17–22 · Estadística y modelos | Pendiente al cierre 22 | Justificar decisiones y límites. |
| 23–25 · Reproducibilidad | Pendiente al cierre 25 | Integrar un informe verificable. |
| 26–28 · Prácticas finales | Pendiente | Tres niveles, pistas y soluciones separadas. |

El reloj de recuperación acumulativa comenzará al cerrar cada módulo. Las evaluaciones y sus claves se publicarán solo en el cierre correspondiente. [Matriz de conocimientos](MATRIZ-CONOCIMIENTOS.md) · [Rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Registro de evidencia](VALIDACION-2027-01-02.md). La validación técnica y pedagógica son independientes del cierre editorial.
