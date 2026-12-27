# Evaluaciones acumulativas · En palabras simples 3.0

[Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulos](../capitulos/README.md)

Resuelve al final de cada tramo, sin copiar ejemplos. Prepara datos ficticios diferentes; anota predicción y obtén evidencia propia. Si no tienes el entorno, registra solo revisión de diseño y ejecución pendiente. No marques como aprobado un caso que no ejecutaste.

| Módulo | Capacidad observada |
|---|---|
| 01–05 | [Módulo 1](#módulo-1) · Una colecta de libros |
| 06–10 | [Módulo 2](#módulo-2) · Un préstamo de material |
| 11–13 | [Módulo 3](#módulo-3) · Gestor de solicitudes de taller |

<a id="evaluacion-1"></a>

## Módulo 1
**Capítulos 01–05 · Una colecta de libros**

Construye una consola que recibe unidades recogidas (texto) frente a una meta de 12. Declara el dato de la meta, separa la resta en un método y muestra un mensaje comprensible. Para un segundo apartado recorre los estados de revisión true, false, true, false y presenta cantidad revisada y total.

**Criterios de aceptación:** Prueba entradas 0, 12, 13, -1, abc y vacía. La meta no cambia y no se admite más que la meta ni menos de cero; registra conversión, decisión y salida. El contador debe concordar con la cantidad de estados, sin alterar el arreglo. Prueba también arreglo vacío y solo false; cuenta desde cero. Una copia que usa <12 en vez de <=12 debe fallar exactamente con 12. Una que incrementa por todos los valores debe fallar con false. Restáuralas y comprueba.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

**Competencias y comprobación:** conversión y decisiones, resta de meta y métodos separados del mensaje. [Regresa al cierre del módulo](../capitulos/05-divide-una-tarea-en-metodos.md). [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 03](../capitulos/03-toma-decisiones-y-valida-texto-con-tryparse.md); repite con un caso equivalente sin ayuda: meta 9: 0,9,10,-1,texto y lista true,false,false. [Rectificación de este módulo (después del intento)](RECTIFICA-EVALUACIONES.md#evaluacion-1). [Continuar al siguiente módulo](../capitulos/06-trabaja-con-listas-y-diccionarios.md).

<a id="evaluacion-2"></a>

## Módulo 2
**Capítulos 06–10 · Un préstamo de material**

Representa en una clase o record estos materiales, conservando el orden de llegada:

| ID | Título | Prioridad | Entregado | Duración |
|---|---|---:|---|---|
| X1 | Cuaderno | 2 | false | 0 |
| X2 | Cuaderno | 1 | true | sin registro |
| X3 | Lápiz | 1 | false | 8 |
| X4 | Agenda | 1 | false | sin registro |
| X5 | Cuaderno | 2 | false | 5 |

Mantén una lista en el orden indicado y un diccionario con las duraciones registradas. Muestra pendientes ordenados primero por prioridad y después por título mediante comparación ordinal; conserva todos los IDs en la lista de origen. Si coinciden prioridad y título, conserva el orden de llegada. Guarda lista y diccionario en dos archivos JSON de práctica y léelos en otro proceso; verifica los datos completos después de reconstruirlos. No se admite reemplazar un archivo fuente.

**Criterios de aceptación:** Predice el orden por ID, la longitud de la fuente, estado y duración de cada ID. Verifica la vista y la lista fuente antes y después, reabre ambos JSON e identifica un documento inválido sin escribir sobre él. Repite el caso con todos entregados: la vista debe quedar vacía, no el origen. En una copia del código omite ThenBy; la prueba de empate debe fallar. En otra copia intenta utilizar título como clave; comprueba por qué deja de distinguir X1, X2 y X5. La ausencia de registro X4 debe distinguirse del cero X1. Los resultados y las correcciones de las mutaciones están en la rectificación, no en el enunciado.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

**Competencias y comprobación:** IDs, cero frente a ausencia, filtros, empate, persistencia y pruebas. [Regresa al cierre del módulo](../capitulos/10-prueba-reglas-del-programa.md). [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 08](../capitulos/08-filtra-y-ordena-datos-con-linq.md); repite con un caso equivalente sin ayuda: P1 Z(1), P2 A(1), P3 Z(2), P4 A(0 hecha); prueba el desempate y duraciones P1=0,P2=5, ambas restantes ausentes. [Rectificación de este módulo (después del intento)](RECTIFICA-EVALUACIONES.md#evaluacion-2). [Continuar al siguiente módulo](../capitulos/11-practicas-faciles-calcula-valida-y-muestra-resultados.md).

<a id="evaluacion-3"></a>

## Módulo 3
**Capítulos 11–13 · Gestor de solicitudes de taller**

Integra validación, clase, lista, búsqueda por ID, persistencia y pruebas. Prepara fuente.json con [{ "Id":21,"Titulo":"Solicitud","Lista":false },{ "Id":22,"Titulo":"Solicitud","Lista":false },{ "Id":23,"Titulo":"Entrega","Lista":true }]. Completa ID 22 en una copia candidata. Antes de escribir verifica títulos, identificadores positivos y únicos.

**Criterios de aceptación:** Incluye casos ID 22 y 99 con la fuente anterior, entrada de cero bytes, JSON roto {, dos filas con ID 21 y títulos «A» y «B», y candidato previo cuyo texto sea «conservar». Prueba además lista [], ID 0 y título de espacios. En una copia de la regla, busca por título en lugar de ID: el caso 22 debe detectar que el registro 21 no cambió correctamente. En otra, omite la unicidad: el duplicado debe impedir aprobar. Entregable: código, fuente y copia candidata de laboratorio, tabla de pruebas; rechaza casos fallidos sin reemplazar la fuente.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

**Competencias y comprobación:** diagnóstico JSON, cambio por ID único, relectura y protección de fuente. [Regresa al cierre del módulo](../capitulos/13-practicas-dificiles-construye-y-prueba-un-gestor-de-tareas.md). [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 12](../capitulos/12-practicas-intermedias-combina-listas-clases-y-archivos.md); repite con un caso equivalente sin ayuda: IDs 31 y 32 ambos Revisar pendientes; completa 32, prueba 99 y candidato existente. [Rectificación de este módulo (después del intento)](RECTIFICA-EVALUACIONES.md#evaluacion-3). [Retornar al índice](../capitulos/README.md).

## Cómo valorar el resultado

Aplica la rúbrica común de 100 puntos y el umbral orientativo de 80, con todos los requisitos esenciales (regla, conservación de datos y pruebas de fallo) satisfechos. Registra autonomía por separado: 0 todavía no resuelve; 1 consultó solución; 2 usó pistas; 3 resolvió sin ayuda; 4 además explica y adapta. Si no tienes el entorno, anota ejecución pendiente, no una puntuación de competencia. La antigua escala de cuatro criterios de 0 a 2 era formativa; no equivale a esta rúbrica. Las actividades de repaso concretas están en los capítulos.

[Guía de rúbricas](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Metodología](../../../docs/educacion/METODOLOGIA-EDUCATIVA.md)
