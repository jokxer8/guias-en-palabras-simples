# 03 · Operadores y dimensiones

[← Capítulo 02](02-variables-matrices-e-indices.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 04 · Decisiones y ciclos](04-decisiones-y-ciclos.md)

**Meta:** Distinguir multiplicación matricial de elemento a elemento.

## Antes de escribir: multiplicar no siempre significa lo mismo

Una tienda registra cantidades de dos productos en dos sucursales. En cada sucursal hay precios diferentes. Una multiplicación por pareja permite calcular el ingreso por producto y sucursal; una multiplicación matricial hace otra operación.

- La **dimensión** indica cuántas filas y columnas tiene una matriz. `size(A)` devuelve esas cantidades en ese orden. Los paréntesis indican que la función recibe la matriz A.
- El operador `.*` multiplica valores de posiciones correspondientes. El punto antes del asterisco cambia la operación respecto a `*`, que realiza multiplicación matricial: combina cada fila izquierda con una columna derecha, multiplicando cada pareja y sumando los productos.
- Para multiplicar matrices con `*`, el número de columnas de la primera debe coincidir con el de filas de la segunda. El resultado tiene las filas de la primera y columnas de la segunda. Para `.*`, hoy usaremos matrices iguales en tamaño; MATLAB también admite ciertos tamaños compatibles mediante expansión implícita.
- `+` suma cada pareja de elementos en matrices de igual tamaño; `-` resta. `./` divide cada pareja y `.^` eleva cada elemento a la potencia correspondiente. Evita divisores cero. `/` y `^` tienen significado matricial diferente.
- Recuerda: `=` asigna, los corchetes agrupan, espacios separan columnas, el punto y coma interior separa filas, el final oculta la salida automática; `disp()` muestra el valor.

### ¿Por qué?

Confundir ambas multiplicaciones puede producir cifras válidas sintácticamente, pero equivocadas para el problema.

### ¿Para qué?

Para calcular ingresos por posición y reconocer cuándo necesitas una operación de álgebra lineal.

![Cantidades y precios; operación por parejas o matricial](../assets/mapa-03.svg)

### ¿Cómo?

**1.** Predice la esquina superior izquierda del ingreso por pareja: dos unidades a cinco pesos son diez.

**2.** En tu carpeta de práctica crea `ingresos.m` en el editor y escribe:

~~~matlab
A = [2 3; 4 1];
B = [5 7; 6 8];
disp(size(A))
disp(A .* B)
~~~

Ejecuta Run. La dimensión esperada es `2 2`. La matriz de ingresos esperada tiene primera fila 10 y 21; segunda 24 y 8.

**3.** Agrega debajo y predice la primera celda como 2 por 5 más 3 por 6, o sea 28.

~~~matlab
disp(A * B)
~~~

Ahora las filas esperadas son 28 y 38; 26 y 36. No son los ingresos individuales. Cambia B por `[5 7 9]` y vuelve a ejecutar: el producto por pareja tiene tamaños incompatibles, y el producto matricial también. Restaura B y comprueba cada dimensión antes de operar.

### ¿Cuándo usarlo?

Usa operaciones por parejas para datos que representan posiciones equivalentes, y el producto matricial cuando tengas un modelo de combinaciones (sistemas lineales, transformaciones).

### Práctica

Representa dos almacenes con cantidades `[3 2; 1 4]` y precios `[4 5; 6 2]`. Predice ambas multiplicaciones. Cambia solamente el precio de la última posición a 3 y explica qué celdas cambian en cada resultado.

[Ver pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Comprobación editorial:** Se cotejó la sintaxis con documentación oficial de MATLAB R2026b. Ejecución pendiente: las salidas son resultados esperados, no pruebas ejecutadas.

Fuentes: [Operaciones de arreglos y matrices](https://www.mathworks.com/help/matlab/matlab_prog/array-vs-matrix-operations.html) · [size](https://www.mathworks.com/help/matlab/ref/size.html).

[← Capítulo 02](02-variables-matrices-e-indices.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 04 · Decisiones y ciclos](04-decisiones-y-ciclos.md)
