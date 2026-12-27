# 02 · Variables, matrices e índices

[← Capítulo 01](01-entorno-y-primer-calculo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · Operadores y dimensiones](03-operadores-y-dimensiones.md)

**Meta:** Seleccionar una celda por fila y columna.


### Antes de continuar

**Requisitos:** MATLAB ya disponible, una carpeta de práctica y el editor o ventana de comandos. Si no tienes acceso, realiza la predicción en papel y deja la ejecución pendiente; no contrates acceso.

**Recupera sin mirar:** Recuerda asignación, `disp` y el uso de corchetes para agrupar. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** El primer índice es fila y el segundo columna. Dos puntos `:` seleccionan todas las posiciones de esa dimensión; `datos(:,2)` significa todas las filas de la columna 2.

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

## Del ejemplo a una hipótesis

**Predice primero:** Dibuja dos filas y dos columnas; en la tabla del ejemplo, comprueba que fila y columna no se invierten. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1. Identifica las posiciones antes del código.** Estante 1 corresponde a fila 1 y estante 2 a fila 2. Cuaderno es columna 1 y agenda es columna 2. ¿Qué número está en la fila 2, columna 2? Haz tu predicción.

**2. Crea `estantes.m` en el editor, dentro de tu carpeta de práctica.** Primero construye la matriz y guárdala; luego muestra el dato seleccionado.

~~~matlab
inventario = [8 3; 5 7];
disp(inventario(2, 2))
~~~

Ejecuta Run. Deberías ver `7`. Si escribes `disp(inventario(1, 2))` en lugar de la segunda línea, el resultado esperado es `3`.

**3. Prueba un índice inválido.** Sustituye el primer índice por 0. MATLAB debe indicar un error de índice. No intentes arreglarlo cambiando el valor de la matriz; vuelve a poner 2. Si intentas construir una matriz con filas de longitudes distintas, no obtendrás la tabla rectangular planeada: revisa que cada fila tenga dos elementos.


![Fila 1: 8 | 3; Fila 2: 5 | 7; (2, 2) devuelve 7.](../assets/mapa-02.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando tienes números que puedes organizar en tabla (por ejemplo medidas por día y estación). El próximo capítulo distinguirá operaciones sobre matrices de operaciones sobre cada elemento.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Registra dos días, filas [6 2; 9 3]; consulta fila 2 columna 1.

**Aceptación:** Construye la matriz con dos filas de igual tamaño; selecciona una posición por coordenadas y explica ambas.

#### 2 · Intermedia — transferencia

En una tabla distinta, fila 1 representa lunes y fila 2 martes. La primera columna registra llamadas (10 y 14); la segunda, visitas (4 y 6). Construye la matriz y consulta las llamadas del martes. Predice y luego consulta las visitas del lunes.

**Aceptación:** Dibuja qué significa cada fila y columna, y coteja las dos celdas solicitadas evitando invertir coordenadas.

#### 3 · Difícil — creación y diagnóstico

Representa tres días con dos medidas [2 7;5 0;6 4]; extrae segunda columna y cambia el dato de martes de la segunda columna a 8 sin cambiar el lunes.

**Incidencia sin causa revelada:** Una consulta de celda devuelve un mensaje de índice inválido. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Entrega matriz, columna extraída y cambio localizado; verifica que los datos de lunes se conservan y diagnostica una coordenada inválida.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba lee coordenadas sin intercambiar fila/columna. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Con [4 1;8 2], consulta fila 2 columna 1 y luego fila 1 columna 2.
- En 7 días: Anota lunes/ martes, 6/9 llamadas y 2/5 visitas; cambia solo visitas del martes a 0.
- En 30 días: Con tres días [3 8;4 0;5 6], extrae columna 2, sustituye dato del segundo día por 9 y demuestra que el resto sigue intacto.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Comprobación editorial:** se cotejó la sintaxis con las fuentes oficiales. No hay MATLAB disponible en el entorno de revisión: ejecución pendiente. Las salidas son resultados esperados, no un registro de pruebas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Matrices y arreglos](https://www.mathworks.com/help/matlab/learn_matlab/matrices-and-arrays.html) · [Indexación](https://www.mathworks.com/help/matlab/math/array-indexing.html).

[← Capítulo 01](01-entorno-y-primer-calculo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · Operadores y dimensiones](03-operadores-y-dimensiones.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 03](03-operadores-y-dimensiones.md) después de intentar las prácticas.
