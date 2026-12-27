# 07 · Vectorización

[← Capítulo 06](06-conjuntos-y-logica.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 08 →](08-graficas-2d-y-subgraficas.md)

**Meta:** Comparar un ciclo con una operación vectorizada que produce los mismos datos.


### Antes de continuar

**Requisitos:** MATLAB ya disponible, una carpeta de práctica y el editor o ventana de comandos. Si no tienes acceso, realiza la predicción en papel y deja la ejecución pendiente; no contrates acceso.

**Recupera sin mirar:** Recuerda `.*`, `size` y el bucle `for`. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Preasigna con `zeros(size(...))`, multiplica por posición y compara.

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

## Del ejemplo a una hipótesis

**Predice primero:** Con cantidades [3 5 2] y precios [4 6 8], calcula los tres importes. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


![Datos: 3 · 5 · 2: cantidades; Operación: 4 · 6 · 8: precio por posición; Importes: 12 · 30 · 16: mismo resultado.](../assets/mapa-07.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando cada registro puede calcularse independientemente. Si un paso depende del resultado anterior, el ciclo puede ser más natural.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Convierte [1 4 0] de cm a mm vectorizando y luego con bucle.

**Aceptación:** Entrega versión vectorial y versión iterativa comparadas; verifica posiciones y dimensiones.

#### 2 · Intermedia — transferencia

Un taller mide tres piezas en centímetros: [12 9 15]. Convierte cada medida a milímetros multiplicando por 10, añade 2 mm de margen a cada pieza y compara una solución con ciclo con una vectorizada. Repite con [0 4 8] y explica qué representa el margen en la primera posición.

**Aceptación:** Convierte medidas con margen de dos maneras, coteja equivalencia y prueba el vector que contiene cero.

#### 3 · Difícil — creación y diagnóstico

Dos vectores [2 4 0] y [5 3 8] producen ingresos por posición; resta 1 a cada resultado vectorizado, comprueba con bucle y cambia último precio.

**Incidencia sin causa revelada:** Un vector columna contra fila crea tabla cuadrada. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Compara dos métodos de cálculo por posición, modifica precio único y verifica dimensión y que un ingreso de cantidad cero no se altera.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.
- En 24 h: resuelve de nuevo el reto fácil con un dato distinto; registra en qué te equivocaste sin mirar código anterior.
- En 7 días: combina el reto difícil con una idea recuperada de la lección anterior; compara casos normales y de límite.
- En 30 días: crea un caso nuevo usando esta regla, prueba al menos dos entradas y explica si otra solución sería válida.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB y comprobación de gráficas pendientes. Las salidas son predicciones calculadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Vectorización](https://www.mathworks.com/help/matlab/matlab_prog/vectorization.html).

[← Capítulo 06](06-conjuntos-y-logica.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 08 →](08-graficas-2d-y-subgraficas.md)
