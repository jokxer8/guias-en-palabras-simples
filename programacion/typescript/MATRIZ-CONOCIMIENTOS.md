# Matriz de conocimientos · typescript

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md)

Esta matriz identifica el núcleo obligatorio (A) de cada lección publicada y su evidencia observable. Las herramientas de ejecución son auxiliares (B); los conceptos de capítulos posteriores permanecen futuros (D) hasta enseñarse. La evidencia es objetivo de comprobación, no certificación de aprendizaje ni revisión exhaustiva de cada símbolo. Las dependencias enumeradas remiten exclusivamente a lecciones anteriores.

| Concepto (A) | Introducción, explicación y ejemplo guiado | Primera práctica independiente | Primera evaluación acumulativa / cierre | Requisitos previos | Nivel objetivo y evidencia concreta |
|---|---|---|---|---|---|
| editor, compilación y console.log | [01](capitulos/01-entorno-y-primer-programa.md) | [Retos 01](capitulos/01-entorno-y-primer-programa.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | Ninguno | 1 (fundamentos): Distingue fuente TS, JS y salida; diagnóstico pendiente si no hay tsc. |
| number, string, boolean y const | [02](capitulos/02-variables-y-tipos-basicos.md) | [Retos 02](capitulos/02-variables-y-tipos-basicos.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [01](capitulos/01-entorno-y-primer-programa.md) | 1 (fundamentos): Recalcula y rechaza asignación incompatible. |
| array, índice, tupla y literal | [03](capitulos/03-arrays-tuplas-y-literales.md) | [Retos 03](capitulos/03-arrays-tuplas-y-literales.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [01](capitulos/01-entorno-y-primer-programa.md), [02](capitulos/02-variables-y-tipos-basicos.md) | 1 (fundamentos): Accede índices, modifica array, literal inválido. |
| unión, null, typeof y condición | [04](capitulos/04-condiciones-uniones-null-y-estrechamiento.md) | [Retos 04](capitulos/04-condiciones-uniones-null-y-estrechamiento.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [02](capitulos/02-variables-y-tipos-basicos.md), [03](capitulos/03-arrays-tuplas-y-literales.md) | 1 (fundamentos): Distingue número cero, texto y null. |
| función, parámetros, retorno y composición | [05](capitulos/05-funciones-y-retorno.md) | [Retos 05](capitulos/05-funciones-y-retorno.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [02](capitulos/02-variables-y-tipos-basicos.md), [04](capitulos/04-condiciones-uniones-null-y-estrechamiento.md) | 2 (autonomía en este alcance): Retorna y combina dos resultados. |
| objetos, interfaz y funciones de estado | [06](capitulos/06-objetos-e-interfaces.md) | [Retos 06](capitulos/06-objetos-e-interfaces.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [02](capitulos/02-variables-y-tipos-basicos.md), [04](capitulos/04-condiciones-uniones-null-y-estrechamiento.md), [05](capitulos/05-funciones-y-retorno.md) | 2 (autonomía en este alcance): No muta ficha al calcular minutos/días pendientes. |
| clases, constructor, this y composición | [07](capitulos/07-clases-y-composicion.md) | [Retos 07](capitulos/07-clases-y-composicion.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [02](capitulos/02-variables-y-tipos-basicos.md), [05](capitulos/05-funciones-y-retorno.md), [06](capitulos/06-objetos-e-interfaces.md) | 2 (autonomía en este alcance): Dos instancias comparten tarifa, no duración. |
| genéricos y conservación del tipo | [08](capitulos/08-genericos.md) | [Retos 08](capitulos/08-genericos.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [02](capitulos/02-variables-y-tipos-basicos.md), [04](capitulos/04-condiciones-uniones-null-y-estrechamiento.md), [05](capitulos/05-funciones-y-retorno.md), [06](capitulos/06-objetos-e-interfaces.md), [07](capitulos/07-clases-y-composicion.md) | 2 (autonomía en este alcance): Mismo T se conserva por llamada, diagnóstico real o pendiente. |

## Límites

- B: entorno autorizado, archivo de práctica y comandos de ejecución que la lección describe. Si falta entorno, conserva evidencia documental sin certificar ejecución.
- C: variantes opcionales solo después de resolver el núcleo; no cuentan como requisito para aprobar el módulo.
- D: los temas pendientes del Plan Maestro no pueden incorporarse como requisitos obligatorios ni como única rectificación antes de enseñarse.
