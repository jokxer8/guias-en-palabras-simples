# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-graficas-2d-y-subgraficas.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Máximo 7 en día 2; `plot(dias,ingresos)`, título/ejes legibles.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Dos paneles con mismas etiquetas de tiempo; segundo pasa de [5 1 4] a [5 4 1] y máximo permanece día 1.

**Diagnóstico orientativo:** Una serie tiene tres puntos y eje X cuatro: revisa longitud antes de graficar.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
