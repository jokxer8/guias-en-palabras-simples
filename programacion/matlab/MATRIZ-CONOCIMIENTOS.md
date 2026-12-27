# Matriz de conocimientos · matlab

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md)

Esta matriz identifica el núcleo obligatorio (A) de cada lección publicada y su evidencia observable. Las herramientas de ejecución son auxiliares (B); los conceptos de capítulos posteriores permanecen futuros (D) hasta enseñarse. La evidencia es objetivo de comprobación, no certificación de aprendizaje ni revisión exhaustiva de cada símbolo. Las dependencias enumeradas remiten exclusivamente a lecciones anteriores.

| Concepto (A) | Introducción, explicación y ejemplo guiado | Primera práctica independiente | Primera evaluación acumulativa / cierre | Requisitos previos | Nivel objetivo y evidencia concreta |
|---|---|---|---|---|---|
| archivo .m, multiplicar y disp | [01](capitulos/01-entorno-y-primer-calculo.md) | [Retos 01](capitulos/01-entorno-y-primer-calculo.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | Ninguno | 1 (fundamentos): Ejecuta o predice 24 y 0; identifica archivo. |
| matriz, fila, columna e índices | [02](capitulos/02-variables-matrices-e-indices.md) | [Retos 02](capitulos/02-variables-matrices-e-indices.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [01](capitulos/01-entorno-y-primer-calculo.md) | 1 (fundamentos): Lee coordenadas sin intercambiar fila/columna. |
| producto por posiciones y matricial | [03](capitulos/03-operadores-y-dimensiones.md) | [Retos 03](capitulos/03-operadores-y-dimensiones.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [01](capitulos/01-entorno-y-primer-calculo.md), [02](capitulos/02-variables-matrices-e-indices.md) | 1 (fundamentos): Contrasta dos productos y sus dimensiones. |
| if, for y contador | [04](capitulos/04-decisiones-y-ciclos.md) | [Retos 04](capitulos/04-decisiones-y-ciclos.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [01](capitulos/01-entorno-y-primer-calculo.md), [02](capitulos/02-variables-matrices-e-indices.md), [03](capitulos/03-operadores-y-dimensiones.md) | 1 (fundamentos): Cuenta umbral incluido y diferencia estricto. |
| funciones .m, parámetros, retorno y help | [05](capitulos/05-funciones-y-ayuda.md) | [Retos 05](capitulos/05-funciones-y-ayuda.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [01](capitulos/01-entorno-y-primer-calculo.md), [03](capitulos/03-operadores-y-dimensiones.md), [04](capitulos/04-decisiones-y-ciclos.md) | 2 (autonomía en este alcance): Retorno calculado para tres entradas, help y archivo. |
| intersect, setdiff, ismember y máscara | [06](capitulos/06-conjuntos-y-logica.md) | [Retos 06](capitulos/06-conjuntos-y-logica.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [02](capitulos/02-variables-matrices-e-indices.md), [04](capitulos/04-decisiones-y-ciclos.md) | 2 (autonomía en este alcance): Coincidencia única no se confunde con máscara. |
| vectorización, ciclo y equivalencia | [07](capitulos/07-vectorizacion.md) | [Retos 07](capitulos/07-vectorizacion.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [02](capitulos/02-variables-matrices-e-indices.md), [03](capitulos/03-operadores-y-dimensiones.md), [04](capitulos/04-decisiones-y-ciclos.md) | 2 (autonomía en este alcance): Igualdad entre cálculo por ciclo y vector, incluido cero. |
| plot, subplot, unidades y dimensiones | [08](capitulos/08-graficas-2d-y-subgraficas.md) | [Retos 08](capitulos/08-graficas-2d-y-subgraficas.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [01](capitulos/01-entorno-y-primer-calculo.md), [02](capitulos/02-variables-matrices-e-indices.md), [07](capitulos/07-vectorizacion.md) | 2 (autonomía en este alcance): Dos paneles con pares, unidades y máximo correcto. |

## Límites

- B: entorno autorizado, archivo de práctica y comandos de ejecución que la lección describe. Si falta entorno, conserva evidencia documental sin certificar ejecución.
- C: variantes opcionales solo después de resolver el núcleo; no cuentan como requisito para aprobar el módulo.
- D: los temas pendientes del Plan Maestro no pueden incorporarse como requisitos obligatorios ni como única rectificación antes de enseñarse.
