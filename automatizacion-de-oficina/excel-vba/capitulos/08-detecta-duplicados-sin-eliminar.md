# 08 · Detecta duplicados sin eliminar

[← Capítulo 07](07-tablas-filtros-y-validacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Formato condicional y rangos combinados

**Meta:** Señalar cuáles códigos están repetidos y distinguirlos de datos ausentes, manteniendo todas las filas de origen.

## Antes de escribir

Una recepción registra códigos de paquetes. Repetir un código puede significar que llegó dos veces o que se registró por error. No debemos decidir qué fila borrar sin saberlo. La macro contará coincidencias y escribirá un aviso en una columna reservada exclusivamente para la práctica.

### Las piezas que vas a usar

- `hoja.Range("A2:A6")` define el rango de códigos. Los dos puntos dentro de la cadena delimitan la primera y la última celda. Un objeto Range puede representar varias celdas. `For Each celda In codigos` recorre cada celda del rango; Dim celda As Range declara su referencia.
- `CStr(celda.Value)` convierte el dato a texto. `Trim` quita los espacios de los extremos para comprobar si está vacío; compararemos únicamente códigos de texto alfanuméricos exactos, sin espacios, comodines ni fórmulas.
- `Application.WorksheetFunction.CountIf(codigos, codigo)` cuenta las celdas de ese rango que coinciden con el código; la coma separa el rango y el criterio. El resultado incluye la propia celda y no distingue mayúsculas/minúsculas para texto. CountIf interpreta * y ? como comodines y otros criterios especiales; por eso solo aceptamos códigos ficticios alfanuméricos sin esos caracteres en este ejemplo. No generalices este conteo a texto arbitrario.
- `celda.Offset(0, 1)` apunta a la celda en la misma fila, una columna a la derecha. Cero indica desplazamiento vertical y uno horizontal; la coma separa ambos. Escribe solo en esa celda de salida con .Value = "Revisar". La columna A no recibe asignaciones.
- `If ... ElseIf ... Else ... End If` decide entre vacío, duplicado (conteo > 1) y único. `Len` devuelve la longitud de un texto. Conserva Option Explicit una sola vez en el módulo.

### ¿Por qué?

Borrar coincidencias automáticamente puede perder datos válidos; distinguir una coincidencia de una decisión de negocio previene pérdidas.

### ¿Para qué?

Para una auditoría inicial de códigos, mientras conservamos los valores originales para revisión humana.

![Rango original: códigos intactos → Vacío aparte; si hay más de 1, revisar → Salida separada: revisar coincidencias](../assets/mapa-08.svg)

### ¿Cómo?

Crea una copia de práctica nueva y una hoja llamada Revision. Escribe en A1:B6 los siguientes datos; deja libre B2:B6 para los avisos.

| Código | Revisión |
|---|---|
| P01 | |
| P02 | |
| P01 | |
| | |
| P03 | |

Predice qué filas mostrarán Revisar, Sin código o Único. Utiliza exclusivamente ese libro ficticio, sin fórmulas en los códigos y sin información previa en B2:B6.

~~~vb
Option Explicit

Sub MarcarCoincidencias()
    Dim hoja As Worksheet
    Dim codigos As Range
    Dim celda As Range
    Dim codigo As String

    Set hoja = ThisWorkbook.Worksheets("Revision")
    Set codigos = hoja.Range("A2:A6")

    For Each celda In codigos
        codigo = CStr(celda.Value)
        If Len(Trim(codigo)) = 0 Then
            celda.Offset(0, 1).Value = "Sin codigo"
        ElseIf Application.WorksheetFunction.CountIf(codigos, codigo) > 1 Then
            celda.Offset(0, 1).Value = "Revisar"
        Else
            celda.Offset(0, 1).Value = "Unico"
        End If
    Next
End Sub
~~~

Ejecuta desde el editor. En B2:B6 espera Revisar, Unico, Revisar, Sin codigo, Unico. Verifica que los cinco valores o huecos originales siguen en A2:A6. Cambia P01 de A4 por P04 y repite: A2 y A4 pasan a Unico. Solo sobrescribimos el resultado previo de la columna de salida de este libro de práctica; no hay eliminación de registros. La tabla tiene límite fijo para aprender el mecanismo: no supone detectar filas fuera de ese intervalo.

Si aparece error 9, comprueba el nombre Revision. Si una fila tiene caracteres especiales, no uses el conteo anterior como prueba de igualdad exacta; deberías definir otra comparación y validarla.

### ¿Cuándo usarlo?

Al revisar un conjunto de identificadores bajo una regla de coincidencia conocida. Antes de retirar filas, hace falta confirmar qué define un duplicado real y preservar la evidencia.

### Práctica

En una hoja Matriculas ficticia registra A2:A7 con M11, M22, M11, M33, M22 y una celda vacía. Reserva B2:B7 para la salida. Crea una macro que señale las coincidencias como Consultar, las únicas como Valido y la vacía como Falta dato. Predice cuántas filas estarán en cada categoría. Cambia M11 de A4 a M44 y vuelve a comprobar; no borres ninguna fila.

- [Pistas](../practicas/08-pistas.md)
- [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.

Fuentes: [CountIf](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheetfunction.countif) · [Range.Offset](https://learn.microsoft.com/en-us/office/vba/api/excel.range.offset) · [Índice](https://goalkicker.com/ExcelVBABook/). Se consultó el índice de GoalKicker como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 07](07-tablas-filtros-y-validacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Formato condicional y rangos combinados
