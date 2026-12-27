# 05 · Rectifica tu solución

[Capítulo](../capitulos/05-recorre-filas-y-detecta-la-ultima-fila.md) · [Pistas](05-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Encabezado</summary>

Última fila ocupada 2, recuento 1. Si cuento 2, comprueba que se excluya A1. No escribas en la columna de códigos.

</details>

<details>
<summary>Intermedia · Huecos</summary>

Antes: última 5, dos códigos; después última 6, tres. Una regla que detiene al primer hueco queda en uno. Conserva originales.

</details>

<details>
<summary>Difícil · Solo encabezado</summary>

Antes (última=1, códigos=0); después (4,1). No calcules contador como última-1, pues daría tres; prueba encabezado solo de nuevo.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

[← Volver al capítulo](../capitulos/05-recorre-filas-y-detecta-la-ultima-fila.md) · [Pistas](05-pistas.md)

~~~vb
Option Explicit
Sub ContarEntregas()
    Dim hoja As Worksheet
    Dim ultima As Long
    Dim i As Long
    Dim total As Long
    Set hoja = ThisWorkbook.Worksheets("Entregas")
    If IsEmpty(hoja.Cells(hoja.Rows.Count, 1).Value) Then
        ultima = hoja.Cells(hoja.Rows.Count, 1).End(xlUp).Row
    Else
        ultima = hoja.Rows.Count
    End If
    For i = 2 To ultima
        If Not IsEmpty(hoja.Cells(i, 1).Value) Then
            total = total + 1
        End If
    Next i
    MsgBox "Entregas: " & CStr(total)
End Sub
~~~
La variable Long comienza en cero al entrar al Sub. Espera Entregas: 3, luego 4 al agregar E04 y 0 si quitas los datos de prueba dejando el encabezado.

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
