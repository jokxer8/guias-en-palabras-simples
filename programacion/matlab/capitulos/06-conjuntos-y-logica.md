# 06 · Conjuntos y lógica

[← Capítulo 05](05-funciones-y-ayuda.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Vectorización

**Meta:** Identificar coincidencias, elementos ausentes y condiciones combinadas.

## Antes de escribir: dos listas que deben coincidir

Una biblioteca registra identificadores de cajas solicitadas y cajas entregadas. Quiere saber cuáles llegaron y cuáles siguen pendientes.

- Un **conjunto** considera valores únicos, sin importar cuántas veces aparezcan. Los vectores `[ ]` pueden contener repetidos. `intersect(A,B)` devuelve valores comunes sin repetidos y ordenados de menor a mayor. `setdiff(A,B)` devuelve valores que están en A y no en B; cambiar el orden de las entradas cambia la pregunta. `union(A,B)` reúne valores de ambos, sin repetir.
- `ismember(A,B)` devuelve una **máscara lógica** con un verdadero (1) o falso (0) por cada posición de A; indica si ese valor existe en B. `A(mascara)` selecciona las posiciones verdaderas de A; conserva sus repetidos.
- `&` significa Y elemento a elemento, `|` significa O elemento a elemento y `~` niega cada valor lógico. Los paréntesis agrupan comparaciones, `>=` significa mayor o igual. No uses `&&` ni `||` para combinar vectores: se usan para condiciones escalares con cortocircuito.
- Las comas separan entradas de funciones; el espacio separa números dentro de un vector fila. `disp` imprime el resultado; el punto y coma oculta resultados intermedios.

### ¿Por qué?

Comparar listas posición por posición no sirve si las entregas llegaron en otro orden.

### ¿Para qué?

Reconocer qué falta, qué coincide y seleccionar valores por más de una regla.

![Solicitadas 4, 7, 4, 9; entregadas 7 y 4; coincidencias 4 y 7, pendiente 9.](../assets/mapa-06.svg)

### ¿Cómo?

**1.** Predice qué pasa con el 4 repetido. Crea `entregas.m` en el editor y ejecuta Run.

~~~matlab
solicitadas = [4 7 4 9];
entregadas = [7 4];
comunes = intersect(solicitadas, entregadas);
faltantes = setdiff(solicitadas, entregadas);
todas = union(solicitadas, entregadas);
mascara = ismember(solicitadas, entregadas);
disp(comunes)
disp(faltantes)
disp(todas)
disp(mascara)
disp(solicitadas(mascara))
~~~

Esperas [4 7], 9, [4 7 9], [1 1 1 0] y [4 7 4] en ese orden. El último vector sí conserva repetidos: es una selección de posiciones, no un conjunto.

**2.** Para pedir solo las cajas entregadas cuyo identificador es mayor o igual a 7, escribe al final:

~~~matlab
seleccion = mascara & (solicitadas >= 7);
disp(solicitadas(seleccion))
disp(solicitadas(~mascara))
~~~

Esperas 7 y 9. La negación selecciona las no entregadas. Cambia `&` por `|` en la definición de seleccion: ahora las cuatro posiciones cumplen al menos una regla; espera [4 7 4 9].

**3.** Si usas `&&` con vectores, MATLAB puede indicar que exige valores lógicos escalares. Si usas una máscara de dimensiones distintas, revisa el tamaño y la correspondencia de posiciones antes de seleccionar.

### ¿Cuándo usarlo?

Usa operaciones de conjuntos para comparar identificadores únicos y máscaras cuando necesitas conservar la posición de cada registro.

### Práctica

En un taller hay solicitudes [12 13 12 16] y piezas listas [16 12 20]. Calcula las coincidencias únicas, las solicitudes pendientes y las posiciones de las piezas listas. Selecciona solicitudes listas con identificador mayor o igual a 15; después calcula qué piezas listas no se solicitaron.

[Ver pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB pendiente. Las salidas son predicciones calculadas.

Fuentes: [intersect](https://www.mathworks.com/help/matlab/ref/intersect.html) · [ismember](https://www.mathworks.com/help/matlab/ref/ismember.html) · [setdiff](https://www.mathworks.com/help/matlab/ref/setdiff.html) · [union](https://www.mathworks.com/help/matlab/ref/union.html) · [operadores lógicos](https://www.mathworks.com/help/matlab/logical-operations.html).

[← Capítulo 05](05-funciones-y-ayuda.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Vectorización
