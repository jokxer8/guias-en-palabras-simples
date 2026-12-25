# 03 · Rectifica tu solución

[← Capítulo](../capitulos/03-operadores-y-dimensiones.md) · [Pistas](03-pistas.md)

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
