# 07 · Tablas, filtros y validación

[← Capítulo 06](06-hojas-libros-y-referencias-explicitas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 08](./08-detecta-duplicados-sin-eliminar.md)

**Meta:** Filtrar una tabla ficticia y limitar la entrada de cantidades mediante una regla de validación.

## Antes de empezar: recupera y anticipa

Usa Excel de escritorio para Windows y una copia propia .xlsm sin información real. No habilites macros ajenas ni modifiques configuración de seguridad; Excel web no ejecuta VBA.

Sin consultar el capítulo anterior: Qué diferencia hay entre contar filas y leer valores? Qué es referencia explícita? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** ListObject representa tabla, AutoFilter oculta, Field es posición dentro de tabla y Criteria1 regla; := pasa argumento por nombre; DataBodyRange excluye encabezado. Validación no garantiza integridad al pegar.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de escribir

Una hoja de pedidos tiene nombres, estados y cantidades. Para preparar entregas queremos ver solo los pendientes, sin quitar los entregados. También deseamos evitar cantidades fuera del intervalo permitido al escribir en la hoja. Una tabla organiza las filas bajo encabezados; un filtro oculta temporalmente filas; la validación propone o exige reglas para las nuevas entradas manuales.

### Las piezas que vas a usar

- Recuerda ThisWorkbook, Worksheet, Set y Range del capítulo 06. `ListObject` representa una tabla; `hoja.ListObjects("Pedidos")` obtiene la tabla por su nombre (no el nombre de la hoja).
- `tabla.Range.AutoFilter Field:=2, Criteria1:="Pendiente"` muestra solo filas cuyo segundo campo es Pendiente. Field es el número de columna contado desde la izquierda de la tabla, no el número de columna de la hoja. Criteria1 indica qué valor buscar. `:=` asigna un argumento por nombre; la coma separa argumentos. Como se llama a un método sin recoger un resultado, no necesitamos rodear toda la lista de argumentos con paréntesis.
- `tabla.ListRows.Count` cuenta todas las filas de datos, incluso ocultas. `tabla.ListRows(i).Range.EntireRow.Hidden` consulta si la fila de datos i está oculta. Hidden es un Boolean. Not invierte True y False; For recorre del 1 al total. Recuerda Next y la suma acumulada de capítulos anteriores.
- `tabla.ListColumns("Cantidad").DataBodyRange` identifica las celdas de datos de esa columna, sin encabezado. La tabla de esta práctica siempre tiene filas. Una tabla vacía puede tener DataBodyRange igual a Nothing (ausencia de objeto); no ejecutes la macro en ella.
- `Validation.Add Type:=xlValidateWholeNumber, AlertStyle:=xlValidAlertStop, Operator:=xlBetween, Formula1:="1", Formula2:="9"` configura una regla para enteros entre 1 y 9, ambos incluidos, con alerta de detención. Type, AlertStyle, Operator, Formula1 y Formula2 son argumentos con nombre. Los valores xl son constantes reconocidas por Excel. ShowError = True activa la advertencia, ErrorMessage es el texto mostrado al escribir un valor inválido.
- La validación no es un mecanismo de integridad absoluta: pegado de datos o cambios mediante código pueden evadirla. Debes comprobar los datos antes de usarlos.

### ¿Por qué?

Filtrar evita copiar listas incompletas y una regla clara ayuda a evitar errores de entrada.

### ¿Para qué?

Para revisar pedidos y mostrar al usuario qué cantidades puede introducir, sin eliminar ningún dato.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Tabla: las filas siguen existiendo → Filtro: muestra los pendientes → Validación: comprueba la entrada](../assets/mapa-07.svg)

</details>

### ¿Cómo?

Usa una copia nueva de LaboratorioVBA.xlsm en Excel de escritorio para Windows. No abras libros reales. Crea hoja Gestion y escribe en A1:C4:

| Producto | Estado | Cantidad |
|---|---|---:|
| Papel | Pendiente | 2 |
| Tinta | Entregado | 1 |
| Sobres | Pendiente | 4 |

Selecciona A1:C4 y usa Insertar → Tabla, marcando que tiene encabezados. En Diseño de tabla establece el nombre Pedidos. No dejes filtros previos ni filas ocultas manualmente; las cantidades no deben tener validación previa. La macro solo se ejecuta una vez en esta copia fresca porque agrega una regla de validación; para repetir desde cero crea otra copia base. La variante Range.AutoFilter se enseña aquí en Excel para Windows; consulta la documentación si usas Mac.

~~~vb
Option Explicit

Sub RevisarPedidos()
    Dim hoja As Worksheet
    Dim tabla As ListObject
    Dim i As Long
    Dim visibles As Long

    Set hoja = ThisWorkbook.Worksheets("Gestion")
    Set tabla = hoja.ListObjects("Pedidos")
    tabla.Range.AutoFilter Field:=2, Criteria1:="Pendiente"

    For i = 1 To tabla.ListRows.Count
        If Not tabla.ListRows(i).Range.EntireRow.Hidden Then
            visibles = visibles + 1
        End If
    Next

    tabla.ListColumns("Cantidad").DataBodyRange.Validation.Add Type:=xlValidateWholeNumber, AlertStyle:=xlValidAlertStop, Operator:=xlBetween, Formula1:="1", Formula2:="9"
    tabla.ListColumns("Cantidad").DataBodyRange.Validation.ShowError = True
    tabla.ListColumns("Cantidad").DataBodyRange.Validation.ErrorMessage = "Escribe un entero entre 1 y 9."
    MsgBox "Visibles: " & CStr(visibles) & vbCrLf & "Total: " & CStr(tabla.ListRows.Count)
End Sub
~~~

<details>
<summary>Comprueba después de predecir</summary>

Predice dos filas visibles de tres. Ejecuta desde el editor (F5). Confirma que Tinta queda oculta, no eliminada. Intenta escribir 12 en una cantidad visible: espera una advertencia que impida la entrada manual; cancela esa edición. Escribe 6, que sí cumple la regla. Retira el filtro desde la flecha del encabezado Estado, eligiendo borrar el filtro; deben reaparecer tres filas. No guardes cambios en un archivo real.

</details>

Si obtienes error al buscar la tabla, revisa el nombre en Diseño de tabla. Si la validación falla porque ya existe, parte de una copia fresca; no borres reglas desconocidas. No uses filas ocultas manualmente en este ejemplo, porque la comprobación cuenta lo que se ve.

### ¿Cuándo usarlo?

Para listas de inventario o pedidos cuando necesitas examinar una categoría sin alterar las demás. La validación ayuda en formularios manuales, pero sigue siendo necesario validar al importar o procesar datos.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Tabla A/B/C con estados Pendiente/Hecho/Pendiente, cantidades 2,3,4: filtra. | El filtro oculta solo los estados no solicitados y conserva el total de filas. |
| Intermedio | Tabla Taller con cuatro filas, dos Confirmado; limita cantidades enteras de 1 a 5 y prueba 0/5. | Confirma visibles y totales, y prueba los límites manuales de la validación en la copia. |
| Difícil | En copia fresca tabla de cinco filas y cantidades 1–4, filtra estado, comprueba total vs visible, prueba cantidad fuera del rango y borra filtro, no filas. | Registra filtro y validación, retira el filtro y confirma número original de registros sin borrar filas. |

[Pistas progresivas](../practicas/07-pistas.md) · [Rectifica tus resultados](../practicas/07-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. ListObject representa tabla, AutoFilter oculta, Field es posición dentro de tabla y Criteria1 regla. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Práctica

Crea otra hoja ficticia Inscripciones con tabla Taller, columnas Nombre, Estado y Cupos, y filas Eva/Confirmado/1, Luis/Pendiente/3, Ana/Confirmado/2, Omar/Pendiente/4. Filtra Confirmado, verifica dos visibles y cuatro totales, y aplica validación de enteros de 1 a 5 a Cupos. Prueba escribir 0 (rechazo esperado), 5 (aceptado) y retira el filtro sin borrar datos.

- [Pistas](../practicas/07-pistas.md)
- [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.

Fuentes: [ListObject](https://learn.microsoft.com/en-us/office/vba/api/excel.listobject) · [AutoFilter](https://learn.microsoft.com/en-us/office/vba/api/excel.range.autofilter) · [Validation.Add](https://learn.microsoft.com/en-us/office/vba/api/excel.validation.add) · [Índice](https://goalkicker.com/ExcelVBABook/). Se consultó el índice de GoalKicker como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 06](06-hojas-libros-y-referencias-explicitas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 08](./08-detecta-duplicados-sin-eliminar.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Tres filas X/Pendiente/1,Y/Hecho/5,Z/Pendiente/0: predice visibles, total y qué cantidad rechazaría validación 1–5.
- **7 días:** resuelve la recuperación de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2), indicando qué parte aplica a ListObject, AutoFilter y validación de datos.
- **30 días:** completa la transferencia de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 08](08-detecta-duplicados-sin-eliminar.md) cuando hayas terminado las prácticas.
