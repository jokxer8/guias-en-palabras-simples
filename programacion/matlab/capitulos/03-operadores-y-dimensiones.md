# 03 · Operadores y dimensiones

[← Capítulo 02](02-variables-matrices-e-indices.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · Decisiones y ciclos](04-decisiones-y-ciclos.md)

**Meta:** Distinguir multiplicación matricial de elemento a elemento.


### Antes de continuar

**Requisitos:** MATLAB ya disponible, una carpeta de práctica y el editor o ventana de comandos. Si no tienes acceso, realiza la predicción en papel y deja la ejecución pendiente; no contrates acceso.

**Recupera sin mirar:** Recuerda dimensiones y posición de cada dato de una matriz. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** `*` combina filas y columnas; `.*` conserva posiciones cuando las formas coinciden.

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

## Del ejemplo a una hipótesis

**Predice primero:** Antes de ejecutar, calcula el producto de dos unidades por cinco pesos y distingue la forma matricial. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1.** Predice la esquina superior izquierda del ingreso por pareja: calcula dos unidades a cinco pesos.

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


![Cantidades y precios; operación por parejas o matricial](../assets/mapa-03.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Usa operaciones por parejas para datos que representan posiciones equivalentes, y el producto matricial cuando tengas un modelo de combinaciones (sistemas lineales, transformaciones).

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Con [2 3] y [4 5] realiza producto elemento por elemento.

**Aceptación:** Aplica el operador por posición sobre vectores compatibles y compara ambos componentes con cálculo manual.

#### 2 · Intermedia — transferencia

Representa dos almacenes con cantidades `[3 2; 1 4]` y precios `[4 5; 6 2]`. Predice ambas multiplicaciones. Cambia solamente el precio de la última posición a 3 y explica qué celdas cambian en cada resultado.

**Aceptación:** Calcula ambas multiplicaciones y coteja qué celdas cambian al alterar un precio; distingue dimensiones de cada resultado.

#### 3 · Difícil — creación y diagnóstico

Una fila de cantidades [2 5] y columna de pesos [3;4] representan una suma ponderada; contrasta `*` y `.*` con fila de pesos correspondiente y cambia el 5 a 0.

**Incidencia sin causa revelada:** Una operación crea una matriz inesperada. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Compara producto matricial y por posición con formatos compatibles, modifica cantidad, verifica formas y explica discrepancias de dimensión.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba contrasta dos productos y sus dimensiones. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Compara [3 4].*[2 5] con sus dos productos manuales.
- En 7 días: Con A=[1 2;3 4], B=[2 1;3 2], compara .* y *, cambia B(2,2) a 0.
- En 30 días: Una fila [3 0] se pondera con [5;2], contrasta resultado escalar y versión por posición con [5 2].
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Comprobación editorial:** Se cotejó la sintaxis con documentación oficial de MATLAB R2026b. Ejecución pendiente: las salidas son resultados esperados, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Operaciones de arreglos y matrices](https://www.mathworks.com/help/matlab/matlab_prog/array-vs-matrix-operations.html) · [size](https://www.mathworks.com/help/matlab/ref/size.html).

[← Capítulo 02](02-variables-matrices-e-indices.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · Decisiones y ciclos](04-decisiones-y-ciclos.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 04](04-decisiones-y-ciclos.md) después de intentar las prácticas.
