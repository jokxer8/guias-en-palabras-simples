# 11 · Rectifica tu solución

[Capítulo](../capitulos/11-comprueba-version-y-comandos-disponibles.md) · [Pistas](11-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Existencia</summary>

Get-Date presente; otro no (si de verdad es inventado en la sesión). Si no hay salida, verifica estado/error y no instales nada.

</details>

<details>
<summary>Intermedia · Fuente</summary>

Get-ChildItem normalmente reconocido; Get-InformeInventado ausente. No ejecutes los buscados; registro no prueba comportamiento.

</details>

<details>
<summary>Difícil · Compatibilidad</summary>

Primeros dos normalmente presentes; inventado ausente. Compatibilidad con versiones ajenas queda por probar, no se concluye de una sola sesión.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

Consulta `Get-Date` y `Get-InformeLocal` con `Get-Command`. El primero normalmente aparece; si el segundo no aparece en tu sesión, anota que no está disponible allí, no que está roto.

Compara lo obtenido con tu predicción y explica una diferencia, si la hubo.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
