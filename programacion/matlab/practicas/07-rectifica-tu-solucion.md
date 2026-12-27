# 07 · Rectifica tu solución

[← Capítulo](../capitulos/07-vectorizacion.md) · [Capítulos](../capitulos/README.md)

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
