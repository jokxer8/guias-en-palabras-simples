# 03 · Rectifica tu solución

[Capítulo](../capitulos/03-celdas-rangos-y-nombres.md) · [Pistas](03-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Suma</summary>

Si la hoja de prueba es activa, MsgBox Range("A1").Value + Range("A2").Value muestra 8. Si usaste A1 dos veces sale 4; verifica cada referencia y mantiene celdas 2,6.

</details>

<details>
<summary>Intermedia · Nombre</summary>

La suma es 12; comprueba que Inicio apunte a B1, no a B2. Si el editor lee otra hoja, actívala para esta práctica o usa referencia explícita si ya se explicó. Sin escritura.

</details>

<details>
<summary>Difícil · Control</summary>

Se esperan A1=1 y B1=4 inicialmente; después A1=1, B1=9. Si ambas lecturas cambian, revisa referencias y evita asignar una celda desde la macro. Coteja manualmente las dos.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

En un Sub nuevo, declara `hoja As Worksheet`, `primera As Long` y `segunda As Long` con Dim. Establece hoja mediante Set como en el capítulo. Escribe `primera = CLng(hoja.Range("SegundaLista").Value)`, `segunda = CLng(hoja.Cells(2, 2).Value)` y muestra `MsgBox "Total: " & CStr(primera + segunda)`. Cierra el Sub. Espera 12 y luego 14. Seleccionar otra hoja no cambia el origen.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
