# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-graficas-2d-y-subgraficas.md) · [Capítulos](../capitulos/README.md)

~~~matlab
dias = [1 2 3 4];
entradas = [8 12 10 15];
salidas = [9 9 11 13];
figure
subplot(1,2,1)
plot(dias, entradas, 'o-')
title('Entradas')
xlabel('Dia')
ylabel('Personas')
grid on
subplot(1,2,2)
plot(dias, salidas, 's-')
title('Salidas')
xlabel('Dia')
ylabel('Personas')
grid on
~~~
El máximo de entradas es 15 el día 4; el máximo de salidas es 13 ese mismo día. Los dos primeros valores de salidas son iguales; el primer tramo queda horizontal. Con entradas [8 12 10 8], el máximo pasa a 12 el día 2.

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB y comprobación de gráficas pendientes. Las salidas son predicciones calculadas.
