# Plan Maestro · Haskell desde cero

[← Portada](README.md) · [Capítulos](capitulos/README.md) · [Catálogo](../../README.md)

**2 publicados · 22 pendientes.**

Ruta original inspirada en el índice de [Haskell Notes for Professionals](https://goalkicker.com/HaskellBook/) (mayo 2019, 78 temas, contenidos compilados a partir de Stack Overflow Documentation bajo CC BY-SA según GoalKicker). Consulta el [manual oficial de GHC](https://ghc.gitlab.haskell.org/ghc/doc/users_guide/) y la [documentación de Haskell](https://www.haskell.org/documentation/). Los ejemplos y gráficos son propios. La correspondencia señala cobertura esencial o panorama, no promete reproducir la profundidad del libro. No se propone instalar dependencias ni usar servicios externos sin necesidad.

| Capítulo | Tema | Comprueba que puedes… | Estado | Temas del índice | Cobertura |
|---:|---|---|---|---|---|
| 01 | [Entorno y primer programa](capitulos/01-entorno-y-primer-programa.md) | Distinguir expresión, archivo y acción de salida. | Publicado | 1, 23 | Esencial |
| 02 | [Valores, tipos y funciones](capitulos/02-valores-tipos-y-funciones.md) | Expresar contrato y contrastar una fórmula. | Publicado | 2, 67, 73 | Esencial |
| 03 | Patrones y guardas | Seleccionar reglas por casos. | Pendiente | 25 | Esencial |
| 04 | Pares, listas y rangos | Representar colecciones y posiciones. | Pendiente | 15, 52 | Esencial |
| 05 | Comprensiones y recursión | Transformar listas y reconocer caso base. | Pendiente | 21, 46 | Esencial; esquemas avanzados en panorama |
| 06 | Funciones de orden superior | Reutilizar y componer transformaciones. | Pendiente | 12, 32, 35, 37, 56 | Esencial |
| 07 | Map, filter, fold y ordenamiento | Seleccionar, transformar y resumir. | Pendiente | 3, 16 | Esencial |
| 08 | Tipos algebraicos y registros | Representar alternativas y campos. | Pendiente | 11, 28, 41 | Esencial |
| 09 | Maybe y Either | Distinguir ausencia, error y resultado. | Pendiente | 18, 28 | Esencial |
| 10 | Clases de tipos | Usar contratos Eq, Ord y Show. | Pendiente | 9 | Esencial |
| 11 | Módulos y proyectos | Separar archivos y reproducir dependencias. | Pendiente | 19, 40, 51 | Esencial |
| 12 | Entrada, salida y archivos | Separar cálculo de efectos. | Pendiente | 10 | Esencial |
| 13 | Text, Map, vectores y parseo | Elegir estructuras y analizar texto. | Pendiente | 22, 36, 39, 75 | Esencial; Attoparsec panorama |
| 14 | Functor y Applicative | Combinar transformaciones con contexto. | Pendiente | 26, 64 | Esencial |
| 15 | Monad y do | Encadenar operaciones con contexto. | Pendiente | 18, 76 | Esencial |
| 16 | Foldable, Traversable y Monoid | Recorrer y combinar estructuras. | Pendiente | 3, 4, 13 | Esencial |
| 17 | State, Reader y transformadores | Distinguir estado simulado y entorno. | Pendiente | 8, 54, 61, 65, 72 | Profundización; free monads panorama |
| 18 | Pruebas y diagnósticos | Detectar contraejemplos y fallos de tipos. | Pendiente | 6, 27, 43, 74 | Esencial |
| 19 | Evaluación perezosa y concurrencia | Distinguir coste de memoria y ejecución concurrente. | Pendiente | 24, 30, 31, 44, 57 | Esencial y panorama de optimización |
| 20 | Fechas, formatos, datos y web | Seleccionar interfaces sin depender de servicios reales. | Pendiente | 29, 33, 34, 38, 45, 47, 48, 53, 55, 58, 60, 70, 71 | Panorama: ecosistemas especializados o históricos |
| 21 | Extensiones y abstracciones GHC | Reconocer cuándo una extensión agrega requisitos. | Pendiente | 5, 7, 14, 17, 20, 42, 49, 50, 59, 62, 63, 66, 68, 69, 77, 78 | Panorama avanzado; no requisito de cierre |
| 22 | Prácticas fáciles | Resolver cálculos, tipos y listas. | Pendiente | Síntesis 01–05 | Práctica |
| 23 | Prácticas intermedias | Combinar composición, datos y módulos. | Pendiente | Síntesis 06–16 | Práctica |
| 24 | Prácticas avanzadas | Construir regla verificable, efectos aislados y pruebas. | Pendiente | Síntesis 17–21 | Práctica |

Los ejemplos históricos de GHCJS, bibliotecas gráficas y ecosistemas web especializados se presentarán como panorama, no como dependencias obligatorias. Las fases finales tendrán pistas y soluciones separadas.

## Módulos y evaluaciones

| Tramo | Criterio de cierre | Estado de evaluación |
|---|---|---|
| 01–04 | Expresiones, funciones, casos y colecciones iniciales | Pendiente de 04 |
| 05–08 | Recursión, composición y datos propios | Pendiente |
| 09–12 | Ausencia, errores, tipos, módulos y efectos | Pendiente |
| 13–16 | Parseo y abstracciones de transformación | Pendiente |
| 17–21 | Diseño, diagnóstico y límites de profundización | Pendiente |
| 22–24 | Prácticas finales de tres niveles | Pendiente |

Los repasos de módulo 24h/7d/30d comenzarán tras el cierre respectivo; las evaluaciones se publicarán al concluir cada tramo. Consulta [rúbricas](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).

## Registro de validación

[02/01/2027, capítulos 01–02](VALIDACION-2027-01-02.md): revisión documental y contraste independiente; entorno GHC no disponible. Validación de estudiantes pendiente.
