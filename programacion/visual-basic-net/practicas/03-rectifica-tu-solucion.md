# 03 · Rectifica tu solución

[← Capítulo](../capitulos/03-opera-y-convierte-valores.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

17 \ 5 = 3; 17 Mod 5 = 2; (5+6)/2 = 5.5.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Dentro de Main declara `Dim sobres As Integer = 26`, `Dim porPaquete As Integer = 4`, `Dim paquetes As Integer = sobres \ porPaquete`, `Dim residuo As Integer = sobres Mod porPaquete` y `Dim media As Decimal = CDec(sobres) / CDec(2)`. Muestra las tres variables con WriteLine. Espera 6 paquetes, 2 sobres y 13 de promedio; con 28, espera 7, 0 y 14. La igualdad 6 × 4 + 2 demuestra que no se perdió ningún sobre.

Compara tu predicción, tus instrucciones y el resultado observado. Si no coinciden, cambia una sola cosa a la vez y vuelve a comprobar.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

4 y 2, luego 5 y 1; promedio 19.5. No mezclar residuo y `/`.

**Diagnóstico orientativo:** Aparecen 4.25 paquetes completos: revisa operador entero `\` y `Mod`, evita redondear arbitrariamente.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
