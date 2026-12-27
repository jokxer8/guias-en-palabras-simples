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

**Criterios de aceptación:** Prueba entradas 0, 5, 12, 13, -1, abc y vacía. La meta no cambia y no se admite más que la meta ni menos de cero; registra conversión, decisión y salida. El contador debe concordar con la cantidad de estados, sin alterar el arreglo. Prueba también arreglo vacío y solo false; cuenta desde cero. Tras resolver el encargo, comprueba por separado una variante que acepta solo los extremos, otra que excluye el límite superior y otra que cuenta todos los valores. Qué casos discriminan cada error? Registra los fallos y restaura la solución.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

**Competencias y comprobación:** conversión y decisiones, resta de meta y métodos separados del mensaje. [Regresa al cierre del módulo](../capitulos/05-divide-una-tarea-en-metodos.md). [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 03](../capitulos/03-toma-decisiones-y-valida-texto-con-tryparse.md); repite con un caso equivalente sin ayuda: meta 9: 0,4,9,10,-1,texto y lista true,false,false. [Rectificación de este módulo (después del intento)](RECTIFICA-EVALUACIONES.md#evaluacion-1). [Continuar al siguiente módulo](../capitulos/06-trabaja-con-listas-y-diccionarios.md).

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

Mantén una lista en el orden indicado y un diccionario con las duraciones registradas. Muestra pendientes ordenados primero por prioridad y después por título mediante comparación ordinal; conserva todos los IDs en la lista de origen. Si coinciden prioridad y título, conserva el orden de llegada. El ID distingue materiales, no constituye un tercer criterio de ordenación. Guarda lista y diccionario en dos archivos JSON de práctica y léelos en otro proceso; verifica los datos completos después de reconstruirlos. No se admite reemplazar un archivo fuente.

Segundo conjunto obligatorio: **X5, X2, X3, X4, X1**. Intercambia únicamente la primera y la última fila de la tabla; conserva títulos, prioridades, estados y duraciones asociados a sus IDs. Usa otra carpeta vacía de práctica y repite la consulta y la relectura. La regla de ordenación no cambia.

**Criterios de aceptación:** Predice el orden por ID en ambos conjuntos, la longitud de la fuente, estado y duración de cada ID. Verifica la vista y la lista fuente antes y después, reabre ambos JSON e identifica un documento inválido sin escribir sobre él. Repite el caso con todos entregados: la vista debe quedar vacía, no el origen. La ausencia de registro X4 debe distinguirse del cero X1.

Después de comprobar tu solución, realiza tres contrapruebas en copias aisladas: omite el segundo criterio, añade el ID como tercer criterio ascendente ordinal y utiliza título en vez de ID como clave del diccionario. Identifica qué casos incumple cada versión y explica por qué. Restáuralas antes de entregar. Los resultados de estas mutaciones están en la rectificación.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |

[Rectificación del módulo (abre después)](RECTIFICA-EVALUACIONES.md)

**Competencias y comprobación:** IDs, cero frente a ausencia, filtros, empate, persistencia y pruebas. [Regresa al cierre del módulo](../capitulos/10-prueba-reglas-del-programa.md). [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 08](../capitulos/08-filtra-y-ordena-datos-con-linq.md); repite sin ayuda con las fichas en este orden: P2 Z(1), P3 A(1), P1 Z(1), P4 A(0 hecha); prueba el desempate y orden de llegada, con duraciones P1=0,P2=5 y P3/P4 ausentes. [Rectificación de este módulo (después del intento)](RECTIFICA-EVALUACIONES.md#evaluacion-2). [Continuar al siguiente módulo](../capitulos/11-practicas-faciles-calcula-valida-y-muestra-resultados.md).

<a id="evaluacion-3"></a>

## Módulo 3
**Capítulos 11–13 · Gestor de solicitudes de taller**

Integra validación, clase, lista, búsqueda por ID, persistencia y pruebas. Prepara fuente.json con [{ "Id":21,"Titulo":"Solicitud","Lista":false },{ "Id":22,"Titulo":"Solicitud","Lista":false },{ "Id":23,"Titulo":"Entrega","Lista":true }]. Completa únicamente el ID 22 en una copia candidata. Los IDs 21 y 23 deben conservarse íntegros: el 21 sigue pendiente y el 23 ya estaba completado; tampoco debes alterar sus títulos, IDs ni el orden de los registros. Antes de escribir verifica títulos, identificadores positivos y únicos.

**Criterios de aceptación:** Incluye casos ID 22 y 99 con la fuente anterior, entrada de cero bytes, JSON roto {, dos filas con ID 21 y títulos «A» y «B», y candidato previo cuyo texto sea «conservar». Prueba además lista [], ID 0 y título de espacios. Después de resolver, prueba en una copia la actualización por título en vez de ID. Compara el estado de los tres registros, incluida la permanencia del ID 21 sin cambios. En otra copia omite la unicidad y compara el resultado con el requisito. Restáuralas y registra qué prueba descubre cada omisión. Entregable: código, fuente y copia candidata de laboratorio, tabla de pruebas; rechaza casos fallidos sin reemplazar la fuente. Para comprobar sus bytes, usa el [recurso auxiliar preparado en el capítulo 13](../capitulos/13-practicas-dificiles-construye-y-prueba-un-gestor-de-tareas.md#recurso-auxiliar-conservar-el-archivo-original).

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
