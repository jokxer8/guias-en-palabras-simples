# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-variables-matrices-e-indices.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~matlab
datos = [6 2;9 3];
valor = datos(2,1);
disp(valor)
~~~
Fila 2 corresponde a la segunda lista 9 3; columna 1 selecciona 9. Fila 1 columna 2 mostraría 2.

**Si tu intento falla:** Si seleccionas datos(1,2), obtienes 2 en vez de 9: invertiste coordenadas.
</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~matlab
registro = [10 4; 14 6];
disp(registro(2, 1))
disp(registro(1, 2))
~~~
Esperas 14 y 4, respectivamente. Si sale 6, elegiste martes y visitas, no martes y llamadas.

Compara ambas salidas del caso anterior con las tuyas y fundamenta la primera diferencia observada.

**Si tu intento falla:** La llamada del martes está en (2,1), no (2,2).
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~matlab
datos = [2 7;5 0;6 4];
disp(datos(:,2))
datos(2,2) = 8;
disp(datos(:,2))
disp(datos(1,:))
~~~
Primera columna extraída de interés (segunda columna): [7;0;4]. Después: [7;8;4]. La fila 1 permanece [2 7]. Intenta la coordenada 0 por separado y comprueba diagnóstico: MATLAB empieza por 1.

**Diagnóstico orientativo:** El índice cero falla: MATLAB empieza en 1; comprueba dimensiones antes de seleccionar.

**Si tu intento falla:** Una asignación datos(:,2)=8 altera todos los días; usa una sola posición.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Con [4 1;8 2], consulta fila 2 columna 1 y luego fila 1 columna 2. Conserva tu predicción y registra qué ocurrió.
