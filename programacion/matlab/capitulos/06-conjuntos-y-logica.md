# 06 · Conjuntos y lógica

[← Capítulo 05](05-funciones-y-ayuda.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Identificar coincidencias, elementos ausentes y condiciones combinadas.


### Antes de continuar

**Requisitos:** MATLAB ya disponible, una carpeta de práctica y el editor o ventana de comandos. Si no tienes acceso, realiza la predicción en papel y deja la ejecución pendiente; no contrates acceso.

**Recupera sin mirar:** Recuerda comparación lógica y vectores; diferencia elementos de identificadores repetidos. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** `intersect` trabaja con valores únicos; `ismember` indica posición por posición.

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

## Del ejemplo a una hipótesis

**Predice primero:** Una lista contiene un cuatro repetido. Qué diferencia habrá entre coincidencias únicas y posiciones marcadas? Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


![Solicitadas 4, 7, 4, 9; entregadas 7 y 4; coincidencias 4 y 7, pendiente 9.](../assets/mapa-06.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Usa operaciones de conjuntos para comparar identificadores únicos y máscaras cuando necesitas conservar la posición de cada registro.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Identifica coincidencias entre [1 2 2 4] y [2 5].

**Aceptación:** Entrega coincidencias únicas y máscara posicional; explica cómo se representa la repetición.

#### 2 · Intermedia — transferencia

En un taller hay solicitudes [12 13 12 16] y piezas listas [16 12 20]. Calcula las coincidencias únicas, las solicitudes pendientes y las posiciones de las piezas listas. Selecciona solicitudes listas con identificador mayor o igual a 15; después calcula qué piezas listas no se solicitaron.

**Aceptación:** Coteja coincidencias, elementos pendientes, máscara y filtro de umbral; identifica elementos listos no solicitados.

#### 3 · Difícil — creación y diagnóstico

Con solicitudes [3 7 7 9] y listas [7 9 4], extrae pendientes y solicitudes listas mayores que 7; añade 3 a listas.

**Incidencia sin causa revelada:** Devuelve 7 una vez cuando se necesitaban todas sus posiciones. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Compara pendientes y filtro de solicitudes antes y después de añadir una confirmación; explica por qué el conjunto no sustituye la máscara posicional.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba coincidencia única no se confunde con máscara. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Para [4 4 7] y [4 8], identifica coincidencia única y máscara.
- En 7 días: Solicitudes [1 9 1 5], listas [9 1 6]; recupera pendientes, coincidencias y solicitudes >=5 listas.
- En 30 días: Solicitudes [2 5 5 8], listas [5 8 9]; agrega 2, vuelve a obtener pendientes y selecciona solicitudes listas >5.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB pendiente. Las salidas son predicciones calculadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [intersect](https://www.mathworks.com/help/matlab/ref/intersect.html) · [ismember](https://www.mathworks.com/help/matlab/ref/ismember.html) · [setdiff](https://www.mathworks.com/help/matlab/ref/setdiff.html) · [union](https://www.mathworks.com/help/matlab/ref/union.html) · [operadores lógicos](https://www.mathworks.com/help/matlab/logical-operations.html).

[← Capítulo 05](05-funciones-y-ayuda.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 07](07-vectorizacion.md) después de intentar las prácticas.
