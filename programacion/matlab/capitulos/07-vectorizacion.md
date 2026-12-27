# 07 · Vectorización

[← Capítulo 06](06-conjuntos-y-logica.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 08 · Gráficas 2D y subgráficas

**Meta:** Comparar un ciclo con una operación vectorizada que produce los mismos datos.

## Antes de escribir: un cálculo por registro

Un comedor registra bandejas de [3 5 2] unidades con precios [4 6 8] pesos. Quieres obtener el importe por registro sin repetir instrucciones a mano.

- **Vectorización** significa aplicar una operación a un conjunto de datos mediante vectores o matrices, en lugar de escribir cada paso de un ciclo.
- `.*` multiplica elemento a elemento, mientras que `*` realiza multiplicación matricial; recuerda el capítulo 03. Los vectores fila del ejemplo tienen el mismo tamaño, y los espacios separan sus elementos.
- `zeros(size(cantidades))` crea un arreglo de ceros con las mismas dimensiones de cantidades. `numel(cantidades)` devuelve el número total de elementos. Los paréntesis encierran entradas de funciones; cuando anidas llamadas, la interna se evalúa primero.
- `1:numel(cantidades)` expresa una secuencia de índices desde 1 hasta el número de elementos. Retomamos `for i = ...`, el bloque `end`, la selección por índice `cantidades(i)` y la asignación con `=`.
- `isequal(a,b)` compara dimensiones y valores completos; devuelve un lógico verdadero o falso. La coma separa argumentos; `disp` muestra resultados y el punto y coma oculta salidas intermedias.

### ¿Por qué?

Una operación vectorizada expresa directamente la relación entre las cantidades y los precios. No promete una mejora de velocidad universal; debe medirse si importa el rendimiento.

### ¿Para qué?

Transformar todos los registros de una tabla numérica manteniendo el cálculo por posición.

![Datos: 3 · 5 · 2: cantidades; Operación: 4 · 6 · 8: precio por posición; Importes: 12 · 30 · 16: mismo resultado.](../assets/mapa-07.svg)

### ¿Cómo?

**1.** Antes de ejecutar, calcula los tres importes. Guarda `importes.m` en el editor y pulsa Run.

~~~matlab
cantidades = [3 5 2];
precios = [4 6 8];
porCiclo = zeros(size(cantidades));
for i = 1:numel(cantidades)
    porCiclo(i) = cantidades(i) * precios(i);
end
porVector = cantidades .* precios;
disp(porCiclo)
disp(porVector)
disp(isequal(porCiclo, porVector))
~~~

Esperas dos vectores [12 30 16] y un verdadero (1). La multiplicación escalar dentro del ciclo y la multiplicación elemento a elemento hacen la misma operación.

**2.** Cambia la cantidad de la segunda posición a cero y anticipa la salida: [12 0 16] y verdadero. Si cambias solamente un precio, observa qué posición cambia.

**3.** Si reemplazas `.*` por `*` con dos vectores fila de tres elementos, la multiplicación matricial no tiene dimensiones compatibles. Evita también combinar fila y columna accidentalmente: la expansión implícita puede crear una matriz de resultados, no los tres importes. Verifica siempre `size` de ambas entradas.

### ¿Cuándo usarlo?

Cuando cada registro puede calcularse independientemente. Si un paso depende del resultado anterior, el ciclo puede ser más natural.

### Práctica

Un taller mide tres piezas en centímetros: [12 9 15]. Convierte cada medida a milímetros multiplicando por 10, añade 2 mm de margen a cada pieza y compara una solución con ciclo con una vectorizada. Repite con [0 4 8] y explica qué representa el margen en la primera posición.

[Ver pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB y comprobación de gráficas pendientes. Las salidas son predicciones calculadas.

Fuentes: [Vectorización](https://www.mathworks.com/help/matlab/matlab_prog/vectorization.html).

[← Capítulo 06](06-conjuntos-y-logica.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 08 · Gráficas 2D y subgráficas
