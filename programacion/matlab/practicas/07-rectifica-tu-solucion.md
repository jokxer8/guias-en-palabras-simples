# 07 · Rectifica tu solución

[← Capítulo](../capitulos/07-vectorizacion.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Ambos [10 40 0], `isequal` verdadero.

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

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

[9 11 -1] no cambia última posición al cambiar precio porque la cantidad es cero; comparar dos métodos con `isequal`.

**Diagnóstico orientativo:** Un vector columna contra fila crea tabla cuadrada: comprueba `size` antes de operar.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
