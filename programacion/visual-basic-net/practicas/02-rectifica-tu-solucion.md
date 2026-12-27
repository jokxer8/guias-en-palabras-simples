# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-guarda-datos-y-protege-sus-tipos.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Dim cajas As Integer = 3 y `Dim total = cajas * piezas`; resultado 21.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Dentro de Main escribe `Dim hojas As Integer = 6`, `Dim etiquetas As Integer = 8`, `Dim total = hojas * etiquetas` y `System.Console.WriteLine(total)`. Debe verse 48; si hojas vale 0 debe verse 0. Mantén las opciones y el módulo del ejemplo. El tipo de total se deduce como Integer.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

24+6=30; `Integer` no acepta ese texto implícitamente con Strict; no uses conversión para ocultarlo.

**Diagnóstico orientativo:** El código acepta demasiadas conversiones: verifica `Option Strict On` y mensaje de compilador.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
