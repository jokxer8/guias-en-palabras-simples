# 07 · Rectifica tu solución

[Volver al capítulo](../capitulos/07-distingue-una-salida-de-un-error.md) · [Pistas](./07-pistas.md)

`$estado = Get-EstadoLectura -Ruta $ausente -Verbose; $estado` muestra mensajes del flujo detallado y el estado «no legible». No dependas del idioma del mensaje de error.


## Rectificación de los tres retos 3.0

Lectura de nota y vacío puede tener éxito; ausente falla. Estado no depende de que texto sea vacío. -ErrorAction Stop permite catch; cada ruta temporal es independiente.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/07-distingue-una-salida-de-un-error.md)
