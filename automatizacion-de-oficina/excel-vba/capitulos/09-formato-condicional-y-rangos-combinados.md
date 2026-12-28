# 09 · Formato condicional y rangos combinados

[← Capítulo 08](08-detecta-duplicados-sin-eliminar.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 10 · Funciones propias y controles](10-funciones-propias-y-controles.md)

**Meta:** Aplicar una regla visual inclusiva a números, sin cambiar los valores, y decidir cuándo es seguro combinar celdas.

## Antes de empezar

Una hoja de recepción registra cantidades de cajas. Queremos destacar las cantidades suficientes sin sustituirlas por texto ni eliminar filas. El formato condicional cambia apariencia automáticamente según una regla; combinar celdas altera la estructura, no es lo mismo. Reservaremos una fila de título para una combinación segura.

**Requisitos y preparación:** [03: rangos](03-celdas-rangos-y-nombres.md), [04: decisiones](04-decisiones-y-arreglos.md), [06: hojas explícitas](06-hojas-libros-y-referencias-explicitas.md), [08: conserva datos](08-detecta-duplicados-sin-eliminar.md). Recupera: dirección y valor de una celda, comparación >=. Excel de escritorio con VBA, copia .xlsm ficticia nueva (ver [preparación](../PREPARA-TU-ENTORNO.md)). No habilites macros ajenas. Excel web no ejecuta VBA. Crea hoja Formato, sin reglas previas. Escribe A1=Existencias; B1 y C1 vacías; A2:A5 números 2,7,9,6. No uses fórmulas ni datos reales. Si no tienes el entorno, realiza la traza en papel y conserva la ejecución como pendiente.

## Las piezas que vas a usar

- FormatConditions es la colección de reglas de un rango. `FormatConditions.Add(xlCellValue, xlGreaterEqual, 7)` crea una condición de valor de celda; xlGreaterEqual significa mayor o igual. Las comas separan tipo de condición, operador y umbral. xlCellValue y xlGreaterEqual son constantes de Excel con nombres.
- Declaramos `Dim regla As FormatCondition`, una referencia a la regla creada; `Set regla = ...` asigna la referencia, no un valor de celda. `regla.Interior.Color = RGB(180, 230, 180)` define color verde claro; RGB recibe intensidades rojo, verde, azul de 0 a 255. El criterio decide qué celdas aparecen verdes; no escribe sus valores.
- `Application.WorksheetFunction.CountA(hoja.Range("B1:C1"))` cuenta celdas no vacías, incluidas fórmulas que muestran texto vacío. Solo si devuelve cero consideramos segura la combinación del título nuevo. `Merge` combina físicamente celdas; Excel conserva únicamente el valor superior izquierdo. No combines filas de una tabla de datos; si hay otra celda ocupada evita perderla. Los rangos usados aquí empiezan sin combinar.
- `FormatConditions.Count` permite comprobar que el rango no tenga ya una regla. `Exit Sub` termina la macro; evita apilar reglas por accidente al repetir. El título se trata con una decisión independiente de la apariencia de las cantidades.

## Del problema al ejemplo

**Predice primero:** Predice qué números aparecen verdes, cómo cambian si A3 pasa de 7 a 5, y qué ocurre con el título si B1 contiene una nota. Anota antes de ejecutar.

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Valores intactos; Regla de color; Título separado](../assets/mapa-09.svg)

En el editor de VBA de tu libro de prueba, coloca el bloque en un módulo estándar. Ejecuta el Sub indicado desde el editor.

~~~vb
Option Explicit
Sub RevisarFormato()
    Dim hoja As Worksheet
    Dim valores As Range
    Dim regla As FormatCondition
    Set hoja = ThisWorkbook.Worksheets("Formato")
    Set valores = hoja.Range("A2:A5")
    If valores.FormatConditions.Count > 0 Then
        MsgBox "Usa una copia sin reglas previas"
        Exit Sub
    End If
    Set regla = valores.FormatConditions.Add(xlCellValue, xlGreaterEqual, 7)
    regla.Interior.Color = RGB(180, 230, 180)
    If Application.WorksheetFunction.CountA(hoja.Range("B1:C1")) = 0 Then
        hoja.Range("A1:C1").Merge
    Else
        MsgBox "Titulo sin combinar: hay otros datos"
    End If
End Sub
~~~

En el caso inicial se espera que 7 y 9 aparezcan verdes; 2 y 6 no. A1:C1 se combina y conserva Existencias. Modifica manualmente A3 a 5: su color desaparece sin repetir macro; todos los números siguen editables. Para el caso con B1 ocupada, usa una segunda hoja nueva Formato en otra copia y pon B1=Nota antes de ejecutar: conserva la nota y no combina; el formato sí se aplica. Con una regla >7 el caso 7 queda sin color aunque 9 esté bien; con >=7 ambos pasan. Si hay error 9 revisa el nombre de hoja; si la regla no se actualiza revisa el operador y rango en Administrar reglas, no reemplaces valores. Comprueba por separado la regla y los valores.

</details>

## Cuándo utilizarlo

Para marcar alertas o rangos sin modificar registros. Evita combinar celdas de tablas destinadas a ordenar, filtrar o importar. En presentaciones puedes usar un título independiente; no sacrifiques datos por estética.

## Tres retos independientes

Empieza cada caso en una copia de práctica nueva y anota la predicción antes de consultar pistas. Entrega el código propio, cada entrada, el resultado observado o razonado y una explicación de la regla utilizada. No uses datos privados. Si no tienes el entorno, no inventes una ejecución.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Hoja Pedidos en libro nuevo, A2:A6 = 4,5,8,3,5. Añade regla >=5. No combines celdas. | Regla y colores previstos, cinco valores intactos; modificar el primer 5 a 2 debe cambiar el formato. |
| Intermedia | Hoja Cartel nueva, A1=Recepción, B1=Notas, C1 vacía. Decide si combinar. Prueba otra copia donde B1:C1 estén vacías, sin formato. | Conserva todos los datos; registro de CountA y decisión en ambas copias. |
| Difícil | Hoja Cupos nueva A1=Control, B1=Turno tarde, C1 vacía; A2:A6=1,6,10,5,6. Se requieren suficientes (>=6) y conservar título/notas. Un informe resalta solo 10. Diseña macro y contraprueba. | Regla correcta con igualdad e interior, nota intacta, valores sin cambio. A2=7 tras ejecutar debe cambiar visualmente. |

[Pistas progresivas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Hoja R24 A2:A4=3,4,9; regla >=4.
- **7 días:** Hoja R7 A1=T, B1 vacía, C1=Nota; A2:A5=3,5,5,7; regla >=5.
- **30 días:** Hoja R30 con A2:A5=0,2,4,6; el formato debe marcar valores menores o iguales a 4. Usa xlLessEqual, constante que indica <=; verifica límite y exterior.

[Rectificación de los repasos, después de intentarlos](../practicas/09-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 no resuelvo aún; 1 consulté la solución; 2 necesité pistas; 3 sin ayuda; 4 explico y adapto. Registro por separado el entorno y la ayuda recibida. No es la nota acumulativa.

Este tramo 09–12 sigue abierto. El repaso individual se realiza desde este capítulo; la recuperación de módulo comienza después de su evaluación al completar el tramo. No se requiere resolver capítulos pendientes.

**Comprobación:** revisión documental y trazas de diseño de datos, no ejecución en Excel de escritorio con VBA; pendiente de comprobación en ese entorno y de observación con estudiantes. Fuentes oficiales consultadas el 28/12/2026: [FormatConditions.Add](https://learn.microsoft.com/en-us/office/vba/api/excel.formatconditions.add) · [Range.Merge](https://learn.microsoft.com/en-us/office/vba/api/excel.range.merge) · [CountA](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheetfunction.counta).

[← Capítulo 08](08-detecta-duplicados-sin-eliminar.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 10 · Funciones propias y controles](10-funciones-propias-y-controles.md)
