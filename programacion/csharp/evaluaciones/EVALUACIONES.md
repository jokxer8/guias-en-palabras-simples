# Evaluaciones acumulativas · En palabras simples 3.0

[Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulos](../capitulos/README.md)

Resuelve al final de cada tramo, sin copiar ejemplos. Prepara datos ficticios diferentes; anota predicción y obtén evidencia propia. Si no tienes el entorno, registra solo revisión de diseño y ejecución pendiente. No marques como aprobado un caso que no ejecutaste.

| Módulo | Capacidad observada |
|---|---|
| 01–05 | [Módulo 1](#módulo-1) · Una colecta de libros |
| 06–10 | [Módulo 2](#módulo-2) · Un préstamo de material |
| 11–13 | [Módulo 3](#módulo-3) · Gestor de solicitudes de taller |

## Módulo 1
**Capítulos 01–05 · Una colecta de libros**

Construye una consola que recibe unidades recogidas (texto) frente a una meta de 12. Declara el dato de la meta, separa la resta en un método y muestra un mensaje comprensible. Para un segundo apartado recorre los estados de revisión true, false, true, false y presenta cantidad revisada y total.

**Criterios de aceptación:** Prueba entradas 0, 12, 13, -1, abc y vacía. La meta no cambia y no se admite más que la meta ni menos de cero; registra conversión, decisión y salida. El contador debe concordar con la cantidad de estados, sin alterar el arreglo.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

## Módulo 2
**Capítulos 06–10 · Un préstamo de material**

Representa en una clase o record tres materiales: IDs X1/X2/X3, título Cuaderno/Cuaderno/Lápiz, prioridad 2/1/1, entregado false/true/false. Mantén una lista en ese orden y un diccionario que registra duración X1=0 y X3=8; X2 no tiene registro. Muestra pendientes ordenados por prioridad y título, guarda una lista de práctica en JSON y léela en otro proceso.

**Criterios de aceptación:** No uses el título como clave ni conviertas ausencia de duración en 0. Ejecuta una prueba de lectura válida y otra con JSON inválido, y una comprobación del orden. Identifica en una tabla si cada caso pasó o queda pendiente.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

## Módulo 3
**Capítulos 11–13 · Gestor de solicitudes de taller**

Integra validación, clase, lista, búsqueda por ID, persistencia y pruebas. Prepara JSON con IDs 21/22/23, títulos Solicitud/Solicitud/Entrega y estados false/false/true. Completa ID 22 en una copia candidata. Antes de escribir verifica títulos, identificadores positivos y únicos.

**Criterios de aceptación:** Incluye casos ID 22, ID 99, entrada vacía, JSON roto, IDs repetidos y candidato preexistente. Entregable: código, fuente y copia candidata de laboratorio, tabla de pruebas; rechaza casos fallidos sin reemplazar la fuente.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

## Cómo valorar el resultado

Asigna 0 (pendiente o incorrecto), 1 (parcial/con ayuda) o 2 (correcto, autónomo y verificable) en comprensión, resolución, comprobaciones y explicación. Conserva las cuatro notas y la evidencia que justifica cada una; revisa cualquier criterio de seguridad antes de continuar. No equivale a certificación profesional. Repite una variante a las 24 horas, otra a los 7 días y una transferencia a los 30 días.

[Guía de rúbricas](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Metodología](../../../docs/educacion/METODOLOGIA-EDUCATIVA.md)
