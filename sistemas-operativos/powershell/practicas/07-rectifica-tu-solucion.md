# 07 · Rectifica tu solución

[Capítulo](../capitulos/07-distingue-una-salida-de-un-error.md) · [Pistas](07-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Existencia</summary>

Ruta existente con «Hola» devuelve Hola; ausente da excepción capturada. No diagnostiques únicamente por ausencia de texto; registra entrada.

</details>

<details>
<summary>Intermedia · Vacío</summary>

Vacío existe y produce cero texto; ausente no existe y produce error al leer. Si ambos se clasifican ausencia, separa Test-Path y lectura.

</details>

<details>
<summary>Difícil · Tres estados</summary>

n: OK, v: existe vacío, x: error capturado/no existe. Si v no produce salida, no lo marques como error. Coteja archivos conservados.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

`$estado = Get-EstadoLectura -Ruta $ausente -Verbose; $estado` muestra mensajes del flujo detallado y el estado «no legible». No dependas del idioma del mensaje de error.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
