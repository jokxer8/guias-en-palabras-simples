# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-funciones-y-ayuda.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

`function salida=doble(x)`; `salida=2*x; end` produce 6 y 0.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Una posibilidad es guardar `areaRectangulo.m`:

~~~matlab
function area = areaRectangulo(base, altura)
% AREARECTANGULO calcula el area de un rectangulo.
% Entradas: base y altura; salida: unidades cuadradas.
    area = base * altura;
end
~~~

En Command Window:

~~~matlab
disp(areaRectangulo(7, 4))
disp(areaRectangulo(2, 9))
disp(areaRectangulo(0, 5))
help areaRectangulo
~~~

Esperas 28, 18 y 0, más el texto de ayuda. Cero es una entrada admitida para este ejercicio. No es una validación geométrica completa.

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB pendiente. Las salidas son predicciones calculadas.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

14,0,3; encabezado de función con dos parámetros, comentario inicial y nombre de archivo coincidente.

**Diagnóstico orientativo:** MATLAB dice función no reconocida: comprueba nombre de archivo, función y carpeta actual.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
