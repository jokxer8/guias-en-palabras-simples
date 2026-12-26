# 05 · Recorre filas y detecta la última fila

[← Capítulo 04](04-decisiones-y-arreglos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 06 · Hojas, libros y referencias explícitas

**Meta:** Contar registros de una columna aunque existan espacios vacíos.

## Antes de escribir

Una biblioteca anota préstamos en una hoja. Algunas filas están vacías porque falta información, y cada día aparecen registros nuevos. En lugar de comprobar una cantidad fija de filas, detectaremos hasta dónde llegan los datos y contaremos las celdas ocupadas. No editaremos datos de la hoja.

### Las piezas que vas a usar

- Retoma Option Explicit, Sub, End Sub, Dim, As Long, Set, ThisWorkbook, Worksheets, Range y MsgBox. El punto accede a una propiedad de un objeto; Set asigna una referencia al objeto, no su contenido.
- `hoja.Rows.Count` devuelve cuántas filas admite esa hoja; no cuántas tienen datos. `hoja.Cells(fila, 1)` representa una celda: fila y columna numéricas separadas por coma; 1 significa A. `.Value` lee su valor.
- `.End(xlUp)` se mueve hacia arriba como Fin + flecha arriba. Si parte de la última fila vacía, llega a la última celda ocupada de esa columna (o a fila 1 si no hay datos). `.Row` devuelve el número de fila de esa celda. La última fila física ocupada necesita un caso aparte, porque End podría saltar a una fila anterior.
- `IsEmpty(valor)` devuelve True si la celda está realmente vacía. `Not` invierte True/False. No considera vacía una fórmula que devuelve texto vacío; en este capítulo usamos exclusivamente textos o celdas vacías reales, sin fórmulas.
- `For fila = 2 To ultima` inicia un bucle con la fila 2 y avanza hasta ultima incluida; Next aumenta de uno en uno y cierra el bloque. Si ultima es menor que 2, no hay vueltas. `total = total + 1` suma una unidad al contador.

### ¿Por qué?

El número de registros cambia; usar siempre cinco filas podría dejar datos fuera o contar huecos como registros.

### ¿Para qué?

Para revisar inventarios, solicitudes y registros de una columna conocida sin modificar el libro.

![Busca última fila física de la hoja → Sube hasta el último dato en A → Recorre desde fila 2: cuenta no vacías](../assets/mapa-05.svg)

### ¿Cómo?

En tu libro desechable LaboratorioVBA.xlsm crea una hoja llamada Prestamos. Escribe Código en A1, L01 en A2, deja A3 vacía y escribe L02 en A4. Agrega el Sub siguiente al módulo existente sin duplicar Option Explicit. El bloque If antes del bucle cubre incluso el caso de la última fila física ocupada.

~~~vb
Option Explicit

Sub ContarPrestamos()
    Dim hoja As Worksheet
    Dim ultima As Long
    Dim fila As Long
    Dim total As Long

    Set hoja = ThisWorkbook.Worksheets("Prestamos")
    If IsEmpty(hoja.Cells(hoja.Rows.Count, 1).Value) Then
        ultima = hoja.Cells(hoja.Rows.Count, 1).End(xlUp).Row
    Else
        ultima = hoja.Rows.Count
    End If

    total = 0
    For fila = 2 To ultima
        If Not IsEmpty(hoja.Cells(fila, 1).Value) Then
            total = total + 1
        End If
    Next fila

    MsgBox "Registros: " & CStr(total)
End Sub
~~~

Desde el editor coloca el cursor en ContarPrestamos y ejecuta F5. Predice antes: ultima = 4, registros = 2 (A3 no cuenta). Escribe L03 en A5: espera 3. Borra solo los datos de ejemplo A2:A5, dejando A1: espera 0. Si obtienes un error de subíndice, revisa que la pestaña diga Prestamos. Nunca uses Rows sin especificar la hoja: podría apuntar a otra. En una hoja enorme el bucle podría ser lento; aquí trabajamos con pocos registros propios.

### ¿Cuándo usarlo?

Cuando una columna identifica registros y la primera fila contiene un encabezado. No sirve para detectar todos los datos de cualquier columna, ni para considerar una fórmula vacía como celda vacía. Si hay grandes huecos, más adelante usaremos tablas y métodos de consulta.

### Práctica

Crea la hoja Entregas con A1 Código, A2 E01, A3 E02, A4 y A5 vacías, A6 E03. Escribe una macro que cuente solo las entregas y prediga el resultado si agregas E04 en A7. Conserva todas las celdas.

- [Pistas](../practicas/05-pistas.md)
- [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.

Fuentes: [Range.End](https://learn.microsoft.com/en-us/office/vba/api/excel.range.end) · [Worksheet.Cells](https://learn.microsoft.com/en-us/office/vba/api/excel.worksheet.cells) · [IsEmpty](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/isempty-function) · [For...Next](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/fornext-statement). Se consultó el [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/) como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 04](04-decisiones-y-arreglos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 06 · Hojas, libros y referencias explícitas
