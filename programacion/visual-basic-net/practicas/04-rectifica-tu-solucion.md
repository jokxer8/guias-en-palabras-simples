# 04 · Rectifica tu solución

[← Capítulo](../capitulos/04-decisiones-y-cortocircuito.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

0 no alcanza; 3 y 5 alcanzan. `>=` incluye límite.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Dentro de Main declara tornillos y capacidad como Integer. Usa `If tornillos < 0 OrElse capacidad <= 0 Then` y muestra «Entrada inválida»; sigue con `ElseIf capacidad > 0 AndAlso (tornillos \ capacidad) >= 1 Then` y muestra «Caja disponible»; usa Else para «Faltan tornillos» y cierra con End If. Para (12, 6), (5, 6) y (12, 0) espera respectivamente disponible, faltan e inválida. No se divide cuando la capacidad es cero.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

4 grupos,insuficiente para uno, inválido e inválido; usa OrElse/AndAlso y no evalúe división con 0.

**Diagnóstico orientativo:** El cero provoca excepción antes del aviso: revisa orden y operador de cortocircuito.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
