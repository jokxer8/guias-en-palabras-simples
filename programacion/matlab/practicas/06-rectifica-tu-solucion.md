# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-conjuntos-y-logica.md) · [Capítulos](../capitulos/README.md)

~~~matlab
solicitudes = [12 13 12 16];
listas = [16 12 20];
disp(intersect(solicitudes, listas))
disp(setdiff(solicitudes, listas))
mascara = ismember(solicitudes, listas);
disp(mascara)
disp(solicitudes(mascara & (solicitudes >= 15)))
disp(setdiff(listas, solicitudes))
~~~

Resultados esperados: [12 16], 13, [1 0 1 1], 16 y 20. La coincidencia cuenta identificadores, no unidades físicas; para inventario de cantidades necesitarías conservar las frecuencias.

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB pendiente. Las salidas son predicciones calculadas.
