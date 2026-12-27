# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-guarda-datos-y-protege-sus-tipos.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Dentro de Main:

~~~vb
Dim cajas As Integer = 3
Dim piezas As Integer = 7
Dim total = cajas * piezas
Console.WriteLine(total)
~~~
21; el tipo del producto se deduce Integer si Option Infer está activo.

**Si tu intento falla:** No uses texto "3" como dato numérico si quieres comprobar tipos.
</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Dentro de Main escribe `Dim hojas As Integer = 6`, `Dim etiquetas As Integer = 8`, `Dim total = hojas * etiquetas` y `System.Console.WriteLine(total)`. Debe verse 48; si hojas vale 0 debe verse 0. Mantén las opciones y el módulo del ejemplo. El tipo de total se deduce como Integer.

**Si tu intento falla:** Un resultado constante 48 no responde a cero hojas.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Dentro de Main con Option Strict On en primer nivel:

~~~vb
Dim paquetesA As Integer = 4
Dim piezasA As Integer = 6
Dim paquetesB As Integer = 3
Dim piezasB As Integer = 2
Dim total = paquetesA * piezasA + paquetesB * piezasB
Console.WriteLine(total)
~~~
24+6=30. Sustituye solo asignación de paquetesA por "cuatro" en una copia: Option Strict On debe rechazarla. No conviertas el texto forzadamente; corrige al entero 4 y recompila.

**Diagnóstico orientativo:** El código acepta demasiadas conversiones: verifica `Option Strict On` y mensaje de compilador.

**Si tu intento falla:** El compilador debe advertir texto a Integer: no ocultes el fallo con conversiones forzadas.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Declara 4 cajas de 5, calcula total con tipo inferido. Conserva tu predicción y registra qué ocurrió.
