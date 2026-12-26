# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-funciones-y-ayuda.md) · [Capítulos](../capitulos/README.md)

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
