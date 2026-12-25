# 04 · Decisiones y cortocircuito · Rectifica tu solución

[← Capítulo](../capitulos/04-decisiones-y-cortocircuito.md) · [Pistas](./04-pistas.md)

Dentro de Main declara tornillos y capacidad como Integer. Usa `If tornillos < 0 OrElse capacidad <= 0 Then` y muestra «Entrada inválida»; sigue con `ElseIf capacidad > 0 AndAlso (tornillos \ capacidad) >= 1 Then` y muestra «Caja disponible»; usa Else para «Faltan tornillos» y cierra con End If. Para (12, 6), (5, 6) y (12, 0) espera respectivamente disponible, faltan e inválida. No se divide cuando la capacidad es cero.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.
