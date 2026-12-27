# Matriz de conocimientos · visual-basic-net

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md)

Esta matriz identifica el núcleo obligatorio (A) de cada lección publicada y su evidencia observable. Las herramientas de ejecución son auxiliares (B); los conceptos de capítulos posteriores permanecen futuros (D) hasta enseñarse. La evidencia es objetivo de comprobación, no certificación de aprendizaje ni revisión exhaustiva de cada símbolo. Las dependencias enumeradas remiten exclusivamente a lecciones anteriores.

| Concepto (A) | Introducción, explicación y ejemplo guiado | Primera práctica independiente | Primera evaluación acumulativa / cierre | Requisitos previos | Nivel objetivo y evidencia concreta |
|---|---|---|---|---|---|
| Main, Console.WriteLine y compilación | [01](capitulos/01-crea-tu-primer-programa.md) | [Retos 01](capitulos/01-crea-tu-primer-programa.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | Ninguno | 1 (fundamentos): Distingue guardar/compilar/ejecutar, detecta literal incompleto. |
| Dim, Integer, inferencia y Strict | [02](capitulos/02-guarda-datos-y-protege-sus-tipos.md) | [Retos 02](capitulos/02-guarda-datos-y-protege-sus-tipos.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [01](capitulos/01-crea-tu-primer-programa.md) | 1 (fundamentos): Comprueba inferencia y rechazo de texto con Strict On. |
| división entera, Mod, Decimal y CDec | [03](capitulos/03-opera-y-convierte-valores.md) | [Retos 03](capitulos/03-opera-y-convierte-valores.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [02](capitulos/02-guarda-datos-y-protege-sus-tipos.md) | 1 (fundamentos): Reconstruye unidades con cociente y residuo, promedio decimal. |
| If, ElseIf, OrElse y AndAlso | [04](capitulos/04-decisiones-y-cortocircuito.md) | [Retos 04](capitulos/04-decisiones-y-cortocircuito.md) | [Módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) | [02](capitulos/02-guarda-datos-y-protege-sus-tipos.md), [03](capitulos/03-opera-y-convierte-valores.md) | 1 (fundamentos): Evita división por cero; prueba límite. |
| Date, array, List y Enum | [05](capitulos/05-fechas-listas-arreglos-y-enumeraciones.md) | [Retos 05](capitulos/05-fechas-listas-arreglos-y-enumeraciones.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [01](capitulos/01-crea-tu-primer-programa.md), [02](capitulos/02-guarda-datos-y-protege-sus-tipos.md), [04](capitulos/04-decisiones-y-cortocircuito.md) | 2 (autonomía en este alcance): Date.AddDays, índice, recuento y estado Enum. |
| For Each, Dictionary y TryGetValue | [06](capitulos/06-bucles-y-diccionarios.md) | [Retos 06](capitulos/06-bucles-y-diccionarios.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [02](capitulos/02-guarda-datos-y-protege-sus-tipos.md), [04](capitulos/04-decisiones-y-cortocircuito.md), [05](capitulos/05-fechas-listas-arreglos-y-enumeraciones.md) | 2 (autonomía en este alcance): Diferencia cero existente de ausencia. |
| Function, Sub, ByRef, ByVal y recursión | [07](capitulos/07-funciones-byval-byref-y-recursion.md) | [Retos 07](capitulos/07-funciones-byval-byref-y-recursion.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [02](capitulos/02-guarda-datos-y-protege-sus-tipos.md), [03](capitulos/03-opera-y-convierte-valores.md), [04](capitulos/04-decisiones-y-cortocircuito.md), [06](capitulos/06-bucles-y-diccionarios.md) | 2 (autonomía en este alcance): Comprueba ByRef/ByVal y caso base. |
| Class, campo Private, propiedad y método Boolean | [08](capitulos/08-clases-y-encapsulacion.md) | [Retos 08](capitulos/08-clases-y-encapsulacion.md) | [Módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) | [02](capitulos/02-guarda-datos-y-protege-sus-tipos.md), [04](capitulos/04-decisiones-y-cortocircuito.md), [07](capitulos/07-funciones-byval-byref-y-recursion.md) | 2 (autonomía en este alcance): Rechazo no muta estado; objetos independientes. |

## Límites

- B: entorno autorizado, archivo de práctica y comandos de ejecución que la lección describe. Si falta entorno, conserva evidencia documental sin certificar ejecución.
- C: variantes opcionales solo después de resolver el núcleo; no cuentan como requisito para aprobar el módulo.
- D: los temas pendientes del Plan Maestro no pueden incorporarse como requisitos obligatorios ni como única rectificación antes de enseñarse.
