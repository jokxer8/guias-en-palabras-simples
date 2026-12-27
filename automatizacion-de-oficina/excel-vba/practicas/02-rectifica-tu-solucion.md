# 02 · Variables y funciones sencillas · Rectifica tu solución

[← Capítulo](../capitulos/02-variables-y-funciones-sencillas.md) · [Pistas](./02-pistas.md)

En el módulo con Option Explicit, escribe `Sub ContarCodigo()` y, dentro: `Dim codigo As String`, `Dim longitud As Long`, `codigo = "AB 42"`, `longitud = Len(codigo)`, `MsgBox "Longitud: " & CStr(longitud)`. Cierra con `End Sub`. Debe aparecer Longitud: 5; con `codigo = ""` aparece Longitud: 0. No se escribe en ninguna celda.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.


## Rectificación de los tres retos 3.0

Libro 5; AB 42 tiene 5 caracteres y la cadena vacía 0. Len cuenta los espacios; Ana tiene 3 caracteres sin espacios frente a 7 con espacios. No confundas & con suma.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/02-variables-y-funciones-sencillas.md)
