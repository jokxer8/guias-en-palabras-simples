# 08 · Gráficas 2D y subgráficas

[← Capítulo 07](07-vectorizacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Transformaciones, imágenes y gráficos 3D

**Meta:** Crear dos gráficas independientes en una misma figura e interpretar tendencias con etiquetas.


### Antes de continuar

**Requisitos:** MATLAB ya disponible, una carpeta de práctica y el editor o ventana de comandos. Si no tienes acceso, realiza la predicción en papel y deja la ejecución pendiente; no contrates acceso.

**Recupera sin mirar:** Recuerda vectores de igual tamaño y cómo identificar posición máxima sin cambiar valores. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Cada vector y eje X deben corresponder; `subplot(1,2,i)` elige panel.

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

## Del ejemplo a una hipótesis

**Predice primero:** Identifica el máximo en cada serie al leer los vectores del código; no mires aún la gráfica. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


![Datos: Días 1 · 2 · 3: dos series; Panel superior: 5 · 9 · 7: préstamos; Panel inferior: 4 · 6 · 10: devoluciones.](../assets/mapa-08.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando necesitas comparar tendencias ordenadas y explicar los valores de cada serie. El gráfico de líneas no implica mediciones entre los días registrados.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Representa días [1 2 3] e ingresos [5 7 6] con plot, título y unidades; registra el máximo.

**Aceptación:** Entrega gráfica con tres pares de datos, título, unidades y localización del máximo respaldada por la serie.

#### 2 · Intermedia — transferencia

Un gimnasio registra entradas [8 12 10 15] y salidas [9 9 11 13] durante cuatro días. Construye una figura con dos paneles lado a lado, con títulos y unidades. Identifica el máximo de cada serie y explica si la línea de salidas es constante entre los dos primeros días. Cambia el último registro de entradas a 8 y vuelve a localizar el máximo.

**Aceptación:** Entrega dos paneles con ejes legibles; compara máximos y el efecto del cambio del último registro.

#### 3 · Difícil — creación y diagnóstico

Dos equipos miden [2 3 2] y [5 1 4] en tres días. Usa dos subgráficas y justifica el cambio al invertir los dos últimos valores del segundo.

**Incidencia sin causa revelada:** Una serie tiene tres puntos y eje X cuatro. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Representa ambas series con los mismos índices; explica qué cambia al intercambiar dos datos y documenta cómo detectar longitud de ejes incompatible.


### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba dos paneles con pares, unidades y máximo correcto. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Dibuja días [1 2 3] y personas [4 9 3], señala máximo.
- En 7 días: Grafica dos paneles con [4 7 10 5] y [3 3 6 8]; cambia 10 a 2 y localiza máximo.
- En 30 días: En dos paneles compara [1 4 2] con [6 3 8], intercambia últimos valores de segunda y explica el cambio; prueba longitudes 3 y 2.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB y comprobación de gráficas pendientes. Las salidas son predicciones calculadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [plot](https://www.mathworks.com/help/matlab/ref/plot.html) · [subplot y recomendación de tiledlayout](https://www.mathworks.com/help/matlab/ref/subplot.html).

[← Capítulo 07](07-vectorizacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Transformaciones, imágenes y gráficos 3D

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

## Antes de pasar al siguiente módulo

Comprueba estas capacidades: Retorno calculado para tres entradas, help y archivo; Coincidencia única no se confunde con máscara; Igualdad entre cálculo por ciclo y vector, incluido cero; Dos paneles con pares, unidades y máximo correcto.

[Evaluación del módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) · [Rúbrica acumulativa (100 puntos)](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo de este módulo](05-funciones-y-ayuda.md) · [Rectificación después de intentar](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-2). Intenta sin ayuda; anota pistas o solución consultadas. Puedes continuar libremente, pero si faltan requisitos esenciales vuelve al tramo de refuerzo y repite con sus nuevos datos antes de declarar autonomía.

[Volver al índice de la guía](README.md).
