# 09 · Transformaciones, imágenes y gráficos 3D

[← Capítulo 08](08-graficas-2d-y-subgraficas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 10 →](10-sistemas-lineales-y-descomposicion.md)

**Meta:** Transformar una coordenada y distinguir una matriz de colores de una matriz de alturas.

### Antes de continuar

**Requisitos:** Utiliza MATLAB si ya tienes acceso; de lo contrario, traza coordenadas y tablas en papel. Retoma [matrices e índices](02-variables-matrices-e-indices.md), [productos](03-operadores-y-dimensiones.md) y [gráficas](08-graficas-2d-y-subgraficas.md).

**Recupera sin mirar:** Dibuja el punto (3,1), marca la fila 2 y columna 1 de [2 4; 7 1] y recuerda cuál es el resultado de multiplicar una matriz 2×2 por una columna 2×1.

## Antes de escribir

Imagina un plano de una bodega y un mapa de temperatura. El primero necesita cambiar la orientación de los puntos; el segundo necesita mostrar qué zonas son más calientes. Son usos distintos de una matriz.

- En una coordenada (x,y), x es horizontal e y vertical. Escribe un punto como columna `[x; y]`; dentro de los corchetes el punto y coma cambia de fila. Una **transformación lineal** multiplica esa columna por una matriz. Por ejemplo, `[2 0; 0 3]` duplica x y triplica y: para (1,2) produce (2,6).
- Para girar 90 grados en sentido contrario al reloj alrededor del origen, `[0 -1; 1 0]` transforma (x,y) en (-y,x). El signo menos cambia el signo del valor; no es la misma operación que intercambiar coordenadas. El producto `*` usa filas por columnas, no `.*`. Para varios puntos, cada columna de P contiene un punto.
- Una imagen de datos es una cuadrícula: cada número de una matriz ocupa una celda visual llamada píxel. `imagesc(C)` asigna colores a los valores mediante una escala; no modifica la matriz. `colorbar` muestra esa escala. En una imagen, la primera fila aparece arriba por defecto; X es columna e Y es fila.
- Una superficie 3D añade altura Z. `surf(C)` representa las columnas y filas como posiciones X e Y y los valores como altura; no es una foto tridimensional. Los ejes y la barra de color explican qué significa cada valor. `figure` abre una figura nueva, `title` rotula y `xlabel`, `ylabel`, `zlabel` nombran ejes. Las comillas simples encierran texto. Para un mapa real de distancias no confundas un índice con una unidad física.


### ¿Por qué y para qué?

Una matriz permite cambiar todas las posiciones con una misma regla, sin alterar la interpretación de los datos del mapa. Si necesitas ver dónde está una zona caliente, la imagen resuelve esa pregunta; si necesitas comparar alturas, una superficie muestra un valor Z por posición.

## Del ejemplo a una hipótesis

**Predice primero:** Para P con columnas (2,1), (1,3), anticipa los dos puntos después del giro. Para C = [2 8; 5 1], localiza el valor mayor indicando fila y columna; predice dónde estará la altura mayor.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

1. En el editor crea `giro.m`. Primero calcula posiciones, sin gráfica:

~~~matlab
P = [2 1; 1 3];
R = [0 -1; 1 0];
Q = R * P
~~~

La primera fila de Q contiene x nuevas y la segunda contiene y nuevas. Calculamos Q = [-1 -3; 2 1]. Si solo intercambiaras filas, el primer punto sería (1,2) y no el giro correcto. Comprueba también el cero: el origen no se desplaza.

2. Crea otro archivo, `mapa.m`, y visualiza exactamente las mismas cuatro lecturas de dos formas:

~~~matlab
C = [2 8; 5 1];
figure
imagesc(C)
colorbar
title('Lecturas por zona')
xlabel('Columna')
ylabel('Fila')
figure
surf(C)
colorbar
title('Altura segun lectura')
xlabel('Columna')
ylabel('Fila')
zlabel('Lectura')
~~~

El máximo 8 está en fila 1, columna 2, por tanto X=2 e Y=1; en la imagen ocupa esa celda y en la superficie altura 8. En 3D la perspectiva puede hacer que el punto parezca atrás o delante: lee los ejes. Cambia solo C(2,1) a 9: predice el máximo y vuelve a visualizar. Debe pasar a fila 2, columna 1. Comparar colores entre figuras con escalas automáticas distintas puede engañar; compara números y etiquetas.


![Puntos Cada columna coordenada x, y; Transformación Producto R × P cambia posiciones; Mapa de valores Imagen o superficie color ≠ altura](../assets/mapa-09.svg)

</details>

### ¿Cuándo usarlo?

Usa transformaciones cuando cambias posiciones, e imágenes de matriz para ver patrones por celdas; la superficie ayuda a interpretar alturas de una cuadrícula. Evita deducir distancias físicas o valores absolutos únicamente por color.

### Prácticas independientes

Usa datos ficticios, anota tu predicción y conserva código o traza y resultado. Resuelve sin ver las ayudas primero; si no hay entorno, marca ejecución pendiente.

#### 1 · Fácil — orientación

Señales de una planta: puntos (3,2), (-1,4) y (0,0). Gira los tres 90 grados en sentido antihorario alrededor del origen. Entrega matriz P, matriz transformada y coordenadas anotadas.

**Aceptación:** Respeta el orden de columnas y conserva el origen; cada punto debe cumplir la regla del giro, incluidas coordenadas negativas.

#### 2 · Intermedia — interpretar lecturas

Mediciones de una cámara térmica ficticia: [6 2 9; 4 8 1]. Crea una imagen con escala y una superficie con ejes nombrados; explica coordenadas del máximo y mínimo antes y después de reemplazar 4 por 10. Entrega código o traza con dos tablas.

**Aceptación:** Mantén 2 filas y 3 columnas, localiza extremos por fila y columna, compara estados y distingue altura de color.

#### 3 · Difícil — crear y diagnosticar

Necesitas ampliar un plano: duplica x y triplica y sin cambiar origen. Puntos (1,2), (4,-1), (0,3). Una transformación recibida devuelve [3 12 0; 4 -2 6]. Determina con evidencia si cumple el encargo, sustituye la regla y muestra tres puntos nuevos. Entrega matriz, predicción y comprobación.

**Aceptación:** La transformación debe conservar el signo, ajustar cada eje por su propio factor y mantener el punto con x=0 sobre ese eje.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica tu decisión, registra cualquier síntoma y el caso que lo detecta.
- En 24 h: Gira (2,5) y (−3,1); compara con un giro horario.
- En 7 días: Con [3 9 1; 5 8 2], indica en qué ejes aparece la altura mayor y menor; modifica (2,1) a 12 y vuelve a localizar.
- En 30 días: Un plano requiere triplicar x conservando y. Predice la matriz obtenida con los puntos (2,-1), (-3,4) y (0,5); explica por qué un giro no sustituye esa ampliación.

[Ver pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Comprobación editorial 3.2:** ejercicio y contrapruebas de diseño revisadas. Documentación MATLAB R2026b cotejada; ejecución y gráficos en MATLAB pendientes. Los resultados se presentan como cálculo razonado. Validación pedagógica con estudiantes pendiente.

Fuentes: [imagesc](https://www.mathworks.com/help/matlab/ref/imagesc.html) · [surf](https://www.mathworks.com/help/matlab/ref/surf.html) · [mtimes](https://www.mathworks.com/help/matlab/ref/mtimes.html).

[← Capítulo 08](08-graficas-2d-y-subgraficas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 10 →](10-sistemas-lineales-y-descomposicion.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta entorno, registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) se usa al cerrar módulo, no para esta lectura.
