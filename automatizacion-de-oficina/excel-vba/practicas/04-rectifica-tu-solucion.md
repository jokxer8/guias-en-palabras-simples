# 04 · Rectifica tu solución

[Capítulo](../capitulos/04-decisiones-y-arreglos.md) · [Pistas](04-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Segundo valor</summary>

Segundo valor 1: insuficiente. Con Dim cajas(1 To 3), cajas(2)=1. Si obtienes 6, comprueba si accediste a cajas(3).

</details>

<details>
<summary>Intermedia · Límites</summary>

0 y 4 inválidos; 3 recupera 5 (posición válida). No intentes acceder a cajas(0) ni cajas(4). Si hay error de subíndice, valida antes con LBound y UBound, como en el capítulo.

</details>

<details>
<summary>Difícil · Inclusión</summary>

Estados: insuficiente, suficiente, suficiente; posición -1 inválida. Un operador > clasificaría 2 mal, por eso repite con valor exacto al mínimo.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

Dentro de otro Sub declara `Dim lapices(1 To 3) As Long`, `Dim indice As Long`, `Dim minimo As Long`. Asigna 6, 1, 3; minimo = 3; elige primero indice = 2. Usa `If indice < LBound(lapices) Or indice > UBound(lapices) Then` para mostrar «Posición inválida»; `ElseIf lapices(indice) < minimo Then` para mostrar «Faltan lápices» y Else para «Existencia suficiente». Cierra End If y End Sub. Espera falta para 2, suficiencia para 3 y posición inválida para 0. Cambiar lapices(2) a 3 produce suficiencia.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
