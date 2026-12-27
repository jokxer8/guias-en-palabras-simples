# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-graficas-2d-y-subgraficas.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~matlab
dias = [1 2 3];
ingresos = [5 7 6];
plot(dias,ingresos)
title('Ingresos')
xlabel('Dia')
ylabel('Unidades monetarias')
~~~
El mayor valor es 7, asociado al día 2; la gráfica tiene tres pares y ejes etiquetados.

**Si tu intento falla:** No tomes índice máximo como ingreso; 7 corresponde a día 2.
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

**Si tu intento falla:** Cambiar último 15 a 8 desplaza máximo, no modifica la serie de salidas.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~matlab
dias = [1 2 3];
equipoA = [2 3 2];
equipoB = [5 1 4];
figure
subplot(1,2,1)
plot(dias,equipoA)
title('Equipo A')
xlabel('Dia')
ylabel('Medicion')
subplot(1,2,2)
plot(dias,equipoB)
title('Equipo B')
xlabel('Dia')
ylabel('Medicion')
equipoB = [5 4 1];
subplot(1,2,2)
plot(dias,equipoB)
title('Equipo B revisado')
xlabel('Dia')
ylabel('Medicion')
~~~
B cambia día 2 de 1 a 4 y día 3 de 4 a 1; ambas variantes mantienen máximo 5 en día 1. La serie A no cambia. Si la serie tiene dos valores y X tres, compara numel antes de dibujar; no inventes una medición.

**Diagnóstico orientativo:** Una serie tiene tres puntos y eje X cuatro: revisa longitud antes de graficar.

**Si tu intento falla:** Longitudes incompatibles invalidan pares, no rellenes datos inventados.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Dibuja días [1 2 3] y personas [4 9 3], señala máximo. Conserva tu predicción y registra qué ocurrió.
