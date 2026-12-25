# 02 · Variables, matrices e índices

[← Capítulo 01](01-entorno-y-primer-calculo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 03 · Operadores y dimensiones](03-operadores-y-dimensiones.md)

**Meta:** Seleccionar una celda por fila y columna.

## Antes de escribir: organiza una tabla pequeña

Una tienda cuenta cuadernos y agendas en dos estantes. El primero tiene 8 cuadernos y 3 agendas; el segundo, 5 cuadernos y 7 agendas. Queremos consultar las agendas del segundo estante sin buscar a mano cada vez.

- Una variable como `inventario` identifica un dato. `=` le asigna un valor. En MATLAB los datos numéricos forman arreglos; un número solo puede verse como un arreglo de una fila y una columna.
- Una **matriz** es un arreglo rectangular de filas y columnas. `[8 3]` usa corchetes para agrupar dos valores en una fila; el espacio los separa. También puedes usar coma en lugar de espacio.
- En `[8 3; 5 7]` el punto y coma **dentro de los corchetes** inicia otra fila. Fuera de ellos, al final, suprime la salida automática, como vimos antes.
- Un **índice** es una posición. En MATLAB el primer índice es 1, no 0. Los paréntesis después del nombre de una matriz permiten consultar posiciones: `inventario(2, 2)` significa «fila 2, columna 2». La coma separa esas dos coordenadas.
- `disp()` muestra un dato; si dentro de sus paréntesis aparece otro paréntesis, primero se obtiene el valor indicado en la expresión interior.

### ¿Por qué?

Con la estructura de filas y columnas conservas la relación entre estantes y productos. La posición debe interpretarse igual al guardar y al leer.

### ¿Para qué?

Para guardar cuatro números relacionados y consultar exactamente el que necesitas.

![Fila 1: 8 | 3; Fila 2: 5 | 7; (2, 2) devuelve 7.](../assets/mapa-02.svg)

### ¿Cómo?

**1. Identifica las posiciones antes del código.** Estante 1 corresponde a fila 1 y estante 2 a fila 2. Cuaderno es columna 1 y agenda es columna 2. ¿Qué número está en la fila 2, columna 2? Predice 7.

**2. Crea `estantes.m` en el editor, dentro de tu carpeta de práctica.** Primero construye la matriz y guárdala; luego muestra el dato seleccionado.

~~~matlab
inventario = [8 3; 5 7];
disp(inventario(2, 2))
~~~

Ejecuta Run. Deberías ver `7`. Si escribes `disp(inventario(1, 2))` en lugar de la segunda línea, el resultado esperado es `3`.

**3. Prueba un índice inválido.** Sustituye el primer índice por 0. MATLAB debe indicar un error de índice. No intentes arreglarlo cambiando el valor de la matriz; vuelve a poner 2. Si intentas construir una matriz con filas de longitudes distintas, no obtendrás la tabla rectangular planeada: revisa que cada fila tenga dos elementos.

### ¿Cuándo usarlo?

Cuando tienes números que puedes organizar en tabla (por ejemplo medidas por día y estación). El próximo capítulo distinguirá operaciones sobre matrices de operaciones sobre cada elemento.

### Práctica

En una tabla distinta, fila 1 representa lunes y fila 2 martes. La primera columna registra llamadas (10 y 14); la segunda, visitas (4 y 6). Construye la matriz y consulta las llamadas del martes. Predice y luego consulta las visitas del lunes.

[Ver pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Comprobación editorial:** se cotejó la sintaxis con las fuentes oficiales. No hay MATLAB disponible en el entorno de revisión: ejecución pendiente. Las salidas son resultados esperados, no un registro de pruebas.

Fuentes: [Matrices y arreglos](https://www.mathworks.com/help/matlab/learn_matlab/matrices-and-arrays.html) · [Indexación](https://www.mathworks.com/help/matlab/math/array-indexing.html).

[← Capítulo 01](01-entorno-y-primer-calculo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 03 · Operadores y dimensiones](03-operadores-y-dimensiones.md)
