# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-variables-matrices-e-indices.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

`datos(2,1)` devuelve 9.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~matlab
registro = [10 4; 14 6];
disp(registro(2, 1))
disp(registro(1, 2))
~~~
Esperas 14 y 4, respectivamente. Si sale 6, elegiste martes y visitas, no martes y llamadas.

Compara con tu resultado y explica por escrito por qué cambia. Corrige solo lo necesario.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Columna 2 [7;0;4], al cambiar martes a 8 queda [7;8;4]; `datos(2,2)=8`.

**Diagnóstico orientativo:** El índice cero falla: MATLAB empieza en 1; comprueba dimensiones antes de seleccionar.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
