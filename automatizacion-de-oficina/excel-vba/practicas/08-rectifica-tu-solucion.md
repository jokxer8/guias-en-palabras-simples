# 08 · Rectifica tu solución

[Capítulo](../capitulos/08-detecta-duplicados-sin-eliminar.md) · [Pistas](08-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Coincidencias</summary>

Marcas A1 Repetido dos veces, B2 Único, Vacío. Escribe señales en columna libre, no sustituyas códigos. No uses una búsqueda que marque solo la segunda aparición.

</details>

<details>
<summary>Intermedia · Dos grupos</summary>

Repetido, Repetido, Repetido, Único, Repetido, Vacío. Si marca una sola fila por grupo, recuenta mediante CountIf en toda la fuente.

</details>

<details>
<summary>Difícil · Caso</summary>

A7 y a7 quedan Repetido; B8 Único; vacío separado. No prometas detección sensible a mayúsculas con CountIf. Si esa política se necesitara, sería otra regla que no se ha enseñado. Revisa valores intactos.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

[← Volver al capítulo](../capitulos/08-detecta-duplicados-sin-eliminar.md) · [Pistas](08-pistas.md)

~~~vb
Option Explicit
Sub RevisarMatriculas()
    Dim hoja As Worksheet
    Dim codigos As Range
    Dim celda As Range
    Dim codigo As String
    Set hoja = ThisWorkbook.Worksheets("Matriculas")
    Set codigos = hoja.Range("A2:A7")
    For Each celda In codigos
        codigo = CStr(celda.Value)
        If Len(Trim(codigo)) = 0 Then
            celda.Offset(0, 1).Value = "Falta dato"
        ElseIf Application.WorksheetFunction.CountIf(codigos, codigo) > 1 Then
            celda.Offset(0, 1).Value = "Consultar"
        Else
            celda.Offset(0, 1).Value = "Valido"
        End If
    Next
End Sub
~~~
Espera cuatro Consultar, un Valido y un Falta dato. Después de cambiar A4 a M44, quedan dos Consultar, tres Valido y un Falta dato. A2:A7 conserva exactamente los seis lugares; los únicos cambios de la macro están en B.

**Comprobación:** revisión documental con fuentes oficiales; ejecución en Excel de escritorio pendiente. Las salidas son esperadas, no mediciones.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
