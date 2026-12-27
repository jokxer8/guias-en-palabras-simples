# 03 · Rectifica tu solución

[← Capítulo](../capitulos/03-operadores-y-dimensiones.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

`[2 3].*[4 5]` produce [8 15].

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~matlab
A = [3 2; 1 4];
B = [4 5; 6 2];
disp(A .* B)
disp(A * B)
B(2, 2) = 3;
disp(A .* B)
disp(A * B)
~~~

Primeras matrices esperadas: [12 10; 6 8] y [24 19; 28 13]. Tras cambiar el precio: [12 10; 6 12] y [24 21; 28 17]. La operación por parejas cambia una celda; el producto matricial cambia la segunda columna.

Compara con tu predicción y corrige solo lo necesario.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Producto matricial 26 y luego 6; producto por posición [6 20], luego [6 0]; distinguir forma del resultado.

**Diagnóstico orientativo:** Una operación crea una matriz inesperada: verifica filas y columnas y expansión implícita.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
