# 03 · Rectifica tu solución

[← Capítulo](../capitulos/03-operadores-y-dimensiones.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~matlab
a = [2 3];
b = [4 5];
disp(a .* b)
~~~
Parejas 2×4=8, 3×5=15; son dos elementos, no su suma.

**Si tu intento falla:** No confundas la salida de dos posiciones con una suma ponderada.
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

**Si tu intento falla:** El precio B(2,2) afecta una celda de .* y dos en *: verifica ambas matrices.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~matlab
cantidades = [2 5];
pesosCol = [3;4];
pesosFila = [3 4];
disp(cantidades * pesosCol)
disp(cantidades .* pesosFila)
cantidades(2) = 0;
disp(cantidades * pesosCol)
disp(cantidades .* pesosFila)
~~~
La suma ponderada inicial es 6+20=26 (un valor), los productos por posición [6 20] (dos valores); con cero se obtiene 6 y [6 0]. Una fila y columna tienen distinta orientación: no exijas equivalencia literal de formas.

**Diagnóstico orientativo:** Una operación crea una matriz inesperada: verifica filas y columnas y expansión implícita.

**Si tu intento falla:** No uses fila .* columna para obtener pares: expansión implícita puede producir 2x2, no [6 20].
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Compara [3 4].*[2 5] con sus dos productos manuales. Conserva tu predicción y registra qué ocurrió.
