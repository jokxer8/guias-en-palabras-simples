# 07 · Rectifica tu solución

[← Capítulo](../capitulos/07-vectorizacion.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~matlab
medidas = [1 4 0];
porVector = medidas .* 10;
porCiclo = zeros(size(medidas));
for i = 1:numel(medidas)
    porCiclo(i) = medidas(i) * 10;
end
disp(porVector)
disp(porCiclo)
disp(isequal(porCiclo,porVector))
~~~
Ambos [10 40 0], isequal verdadero; compara los datos completos y no solo el primero.

**Si tu intento falla:** Multiplicar por índice en vez de medida cambia el significado; comprueba posición cero.
</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~matlab
medidas = [12 9 15];
porCiclo = zeros(size(medidas));
for i = 1:numel(medidas)
    porCiclo(i) = medidas(i) * 10 + 2;
end
porVector = medidas .* 10 + 2;
disp(porCiclo)
disp(porVector)
disp(isequal(porCiclo, porVector))
~~~
Resultados esperados: [122 92 152] en ambos métodos y verdadero. Para [0 4 8], ambos métodos devuelven [2 42 82]; esos 2 mm son el margen, no una longitud original.

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB y comprobación de gráficas pendientes. Las salidas son predicciones calculadas.

**Si tu intento falla:** Añadir 2 antes de convertir agrega 20 mm en vez de 2.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~matlab
cantidades = [2 4 0];
precios = [5 3 8];
porVector = cantidades .* precios - 1;
porCiclo = zeros(size(cantidades));
for i = 1:numel(cantidades)
    porCiclo(i) = cantidades(i)*precios(i)-1;
end
disp(porVector)
disp(isequal(porVector,porCiclo))
precios(3) = 12;
disp(cantidades .* precios - 1)
~~~
Inicial [9 11 -1] y equivalencia verdadera. Tras cambiar 8 a 12 queda [9 11 -1] porque 0×12−1 es −1. No interpretamos este ajuste como ingreso real; es una prueba aritmética. Verifica que ambos vectores siguen siendo filas con tres posiciones.

**Diagnóstico orientativo:** Un vector columna contra fila crea tabla cuadrada: comprueba `size` antes de operar.

**Si tu intento falla:** Si la cantidad final es cero, cambiar precio no altera -1 después del ajuste; no cambies a 0 solo por precio.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Convierte [3 0 7] cm a mm con ciclo y vector. Conserva tu predicción y registra qué ocurrió.
