# 02 · Rectifica tu solución

[Capítulo](../capitulos/02-variables-y-funciones-sencillas.md) · [Pistas](02-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Libro</summary>

Len("Libro")=5. Ejemplo: Dim texto As String, Dim longitud As Long, texto = "Libro", longitud = Len(texto), MsgBox "Longitud: " & longitud. No cambies una celda para guardar el número.

</details>

<details>
<summary>Intermedia · Espacio</summary>

Primero Len("AB 42")=5; luego Len("")=0. Si sigue apareciendo 5 revisa si recalculaste longitud después de la asignación; usa dos mensajes y verifica el nuevo valor.

</details>

<details>
<summary>Difícil · Comparación</summary>

La primera longitud es 7 y la segunda 3. No se necesita reescribir el origen: usa texto = "  Ana  " y limpio = "Ana", muestra ambos Len. Si sale 3 para ambos, verifica que no hayas sustituido la primera cadena.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

En el módulo con Option Explicit, escribe `Sub ContarCodigo()` y, dentro: `Dim codigo As String`, `Dim longitud As Long`, `codigo = "AB 42"`, `longitud = Len(codigo)`, `MsgBox "Longitud: " & CStr(longitud)`. Cierra con `End Sub`. Debe aparecer Longitud: 5; con `codigo = ""` aparece Longitud: 0. No se escribe en ninguna celda.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
