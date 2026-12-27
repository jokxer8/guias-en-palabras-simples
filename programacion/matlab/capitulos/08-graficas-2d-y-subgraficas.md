# 08 · Gráficas 2D y subgráficas

[← Capítulo 07](07-vectorizacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Transformaciones, imágenes y gráficos 3D

**Meta:** Crear dos gráficas independientes en una misma figura e interpretar tendencias con etiquetas.

## Antes de escribir: dos series en una figura

Una biblioteca anota préstamos y devoluciones durante tres días. Las dos series pueden aumentar o disminuir y quieres compararlas sin confundirlas.

- Una gráfica 2D coloca puntos mediante dos coordenadas: X horizontal (día) e Y vertical (cantidad). `plot(X,Y)` conecta esos puntos con líneas; ambos vectores deben contener el mismo número de elementos.
- `figure` abre una figura nueva; `subplot(m,n,p)` crea o selecciona un panel: m filas, n columnas, p posición numerada por filas empezando en 1. `subplot(2,1,1)` es el panel superior y `subplot(2,1,2)` el inferior. Para disposiciones modernas más flexibles MathWorks recomienda `tiledlayout`, pero aquí aprenderemos la sintaxis de subgráficas del recorrido.
- Las opciones de línea entre comillas simples son texto: `'o-'` significa marcador circular y línea continua; `'s-'` marcador cuadrado y línea continua. El guion aquí no resta números.
- `title('texto')`, `xlabel('texto')` y `ylabel('texto')` rotulan el panel actual. `grid on` activa las líneas auxiliares; `on` es una opción de comando, no una variable. Las comas separan argumentos de funciones.

### ¿Por qué?

Una cifra aislada no muestra si la cantidad subió o bajó. Dos paneles con etiquetas ayudan a comparar sin superponer líneas.

### ¿Para qué?

Presentar una serie de datos por panel y comprobar su evolución.

![Datos: Días 1 · 2 · 3: dos series; Panel superior: 5 · 9 · 7: préstamos; Panel inferior: 4 · 6 · 10: devoluciones.](../assets/mapa-08.svg)

### ¿Cómo?

**1.** Predice el día de máximo préstamo y el de máxima devolución. Crea `biblioteca.m` y ejecuta desde el editor.

~~~matlab
dias = [1 2 3];
prestamos = [5 9 7];
devoluciones = [4 6 10];
figure
subplot(2,1,1)
plot(dias, prestamos, 'o-')
title('Prestamos')
xlabel('Dia')
ylabel('Libros')
grid on
subplot(2,1,2)
plot(dias, devoluciones, 's-')
title('Devoluciones')
xlabel('Dia')
ylabel('Libros')
grid on
~~~

El panel superior debe mostrar 5, 9 y 7; el inferior 4, 6 y 10. El día 2 tiene más préstamos; el día 3 tiene más devoluciones. El tamaño vertical de los paneles puede ajustarse automáticamente: lee las etiquetas de los ejes, no solo la altura visual.

**2.** Cambia devoluciones a [4 6 6] y ejecuta otra vez. El último tramo inferior queda horizontal; el superior permanece igual.

**3.** Si omites un elemento en un vector de Y mientras conservas tres de X, MATLAB puede indicar longitudes incompatibles. Corrige las mediciones, no inventes un dato. Si ambos paneles aparecen en la misma posición, revisa el tercer argumento de subplot.

### ¿Cuándo usarlo?

Cuando necesitas comparar tendencias ordenadas y explicar los valores de cada serie. El gráfico de líneas no implica mediciones entre los días registrados.

### Práctica

Un gimnasio registra entradas [8 12 10 15] y salidas [9 9 11 13] durante cuatro días. Construye una figura con dos paneles lado a lado, con títulos y unidades. Identifica el máximo de cada serie y explica si la línea de salidas es constante entre los dos primeros días. Cambia el último registro de entradas a 8 y vuelve a localizar el máximo.

[Ver pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB y comprobación de gráficas pendientes. Las salidas son predicciones calculadas.

Fuentes: [plot](https://www.mathworks.com/help/matlab/ref/plot.html) · [subplot y recomendación de tiledlayout](https://www.mathworks.com/help/matlab/ref/subplot.html).

[← Capítulo 07](07-vectorizacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Transformaciones, imágenes y gráficos 3D
