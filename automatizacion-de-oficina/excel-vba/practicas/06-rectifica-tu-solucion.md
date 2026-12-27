# 06 · Rectifica tu solución

[Capítulo](../capitulos/06-hojas-libros-y-referencias-explicitas.md) · [Pistas](06-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Hoja explícita</summary>

Con A1=9 en Datos, muestra 9; si sale otro valor comprueba que nombres coincidan y que la macro esté en el libro propio. Si no hay 9, utiliza el valor que hayas escogido y documenta.

</details>

<details>
<summary>Intermedia · Hoja activa</summary>

Se espera 7 aunque Otra muestre 20. Si aparece 20 has consultado la hoja activa; cambia a referencia explícita y repite sin asignar celdas.

</details>

<details>
<summary>Difícil · Copia activa</summary>

La macro de A devuelve 15 aunque B esté activa. Si usaste ActiveWorkbook devuelve 99; confirma ruta/nombre de ambos y celdas intactas. No ejecutes macro ajena.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

[← Volver al capítulo](../capitulos/06-hojas-libros-y-referencias-explicitas.md) · [Pistas](06-pistas.md)

~~~vb
Option Explicit
Sub SaldoDePrueba()
    Dim libro As Workbook
    Dim ventas As Worksheet
    Dim devoluciones As Worksheet
    Dim saldo As Long
    Set libro = ThisWorkbook
    Set ventas = libro.Worksheets("Ventas")
    Set devoluciones = libro.Worksheets("Devoluciones")
    saldo = CLng(ventas.Range("A2").Value) - CLng(devoluciones.Range("A2").Value)
    MsgBox ventas.Name & ": " & CStr(ventas.Range("A2").Value) & vbCrLf & devoluciones.Name & ": " & CStr(devoluciones.Range("A2").Value) & vbCrLf & "Saldo: " & CStr(saldo)
End Sub
~~~
Predice Ventas: 12, Devoluciones: 3, Saldo: 9. Cambia las devoluciones de prueba a 12: saldo 0. La hoja seleccionada no debe intervenir.

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
