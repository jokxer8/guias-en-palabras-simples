# 07 · Rectifica tu solución

[Capítulo](../capitulos/07-tablas-filtros-y-validacion.md) · [Pistas](07-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Filtro</summary>

A y C visibles, B oculta; total 3. Si desaparecen filas del origen, no usaste solo filtro. Retíralo y comprueba 3 filas.

</details>

<details>
<summary>Intermedia · Validación</summary>

Dos Confirmado visibles de cuatro; 0 se rechaza, 5 se admite con alerta de detención configurada. Si pegado elude validación, no lo presentes como integridad total. Retira filtro sin borrar filas.

</details>

<details>
<summary>Difícil · Conservación</summary>

Tres visibles, total cinco; 6 se rechaza según validación manual. Al retirar filtro cinco visibles. Si total cambia, revisa que no hayas eliminado datos. Cierra copia tras comprobar.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

[← Volver al capítulo](../capitulos/07-tablas-filtros-y-validacion.md) · [Pistas](07-pistas.md)

~~~vb
Option Explicit
Sub RevisarTaller()
    Dim hoja As Worksheet
    Dim tabla As ListObject
    Dim i As Long
    Dim visibles As Long
    Set hoja = ThisWorkbook.Worksheets("Inscripciones")
    Set tabla = hoja.ListObjects("Taller")
    tabla.Range.AutoFilter Field:=2, Criteria1:="Confirmado"
    For i = 1 To tabla.ListRows.Count
        If Not tabla.ListRows(i).Range.EntireRow.Hidden Then
            visibles = visibles + 1
        End If
    Next
    tabla.ListColumns("Cupos").DataBodyRange.Validation.Add Type:=xlValidateWholeNumber, AlertStyle:=xlValidAlertStop, Operator:=xlBetween, Formula1:="1", Formula2:="5"
    tabla.ListColumns("Cupos").DataBodyRange.Validation.ShowError = True
    MsgBox CStr(visibles) & " de " & CStr(tabla.ListRows.Count)
End Sub
~~~
Espera 2 de 4. Comprueba 0 y 5 mediante entrada manual, y al borrar el filtro verifica que vuelven cuatro filas.

**Comprobación:** revisión documental con fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
