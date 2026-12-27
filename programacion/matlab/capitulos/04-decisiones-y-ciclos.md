# 04 · Decisiones y ciclos

[← Capítulo 03](03-operadores-y-dimensiones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Clasificar números y recorrer datos.


### Antes de continuar

**Requisitos:** MATLAB ya disponible, una carpeta de práctica y el editor o ventana de comandos. Si no tienes acceso, realiza la predicción en papel y deja la ejecución pendiente; no contrates acceso.

**Recupera sin mirar:** Recuerda índices y comparación de números. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** El contador cambia dentro de `if`; `end` cierra los bloques.

## Antes de escribir: una regla que se repite

Una tienda revisa tres estantes con 8, 2 y 4 artículos. Quiere saber cuántos estantes necesitan reposición cuando tienen menos de cinco artículos.

- Una **condición** compara valores y produce verdadero o falso. `<` significa menor que; `>=` significa mayor o igual; `==` comprueba igualdad, distinto de `=` que asigna un valor.
- `if` ejecuta un bloque cuando la condición es verdadera. `elseif` prueba otra condición si la anterior fue falsa; `else` cubre el caso restante. `end` cierra el bloque.
- Un **ciclo** repite instrucciones. `for i = 1:3` recorre índices 1, 2 y 3; los dos puntos generan una secuencia por pasos de uno. Cada vuelta asigna a i el índice siguiente. `end` cierra también el ciclo. Indentar (dejar espacios al comienzo) hace visible qué instrucciones pertenecen a cada bloque.
- `contador = contador + 1` toma el valor anterior del contador, suma uno y guarda el nuevo. Los paréntesis de `stock(i)` consultan el índice i del vector fila que ya conocemos.
- `while` repite mientras una condición sea verdadera; exige cambiar las variables que controlan la condición para evitar un ciclo interminable.

### ¿Por qué?

La misma regla aplicada a cada estante evita repetir código y mantiene el criterio uniforme.

### ¿Para qué?

Para contar casos que necesitan atención y distinguir decisiones de recorridos.

## Del ejemplo a una hipótesis

**Predice primero:** Si solo interesan datos menores que cinco, cómo decidirías si 2, 4 y 5 cuentan? Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1.** Haz la cuenta a mano. Identifica cuáles valores están por debajo de 5 y cuenta cuántos estantes.

**2.** Crea `reposicion.m` en el editor, en tu carpeta de práctica. Inicializa el contador y recorre tres posiciones.

~~~matlab
stock = [8 2 4];
contador = 0;
for i = 1:3
    if stock(i) < 5
        contador = contador + 1;
    end
end
disp(contador)
~~~

Ejecuta Run. Esperas 2. La vuelta 1 no suma; la vuelta 2 suma 1 y la vuelta 3 añade otro.

**3.** Cambia el último 4 por 5. Como 5 no es menor que 5, esperas 1. Prueba con `[5 5 5]`: esperas cero.

**4.** En un archivo distinto prueba una clasificación de una sola cantidad; si está bajo el límite, muestra 1; en caso contrario, 0.

~~~matlab
cantidad = 5;
if cantidad < 5
    disp(1)
else
    disp(0)
end
~~~

Esperas 0. Si omites un `end`, el editor debe señalar un bloque incompleto. Si cambias el rango a `1:4` en el primer programa, el índice 4 no existe: revisa juntos datos y rango.


![Cantidad, condición y contador de faltantes](../assets/mapa-04.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando cada dato puede necesitar una decisión. Si conoces de antemano cuántas posiciones recorres, un `for` es adecuado. Si solo conoces la condición de parada, considera `while`.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Cuenta los valores >= 4 de [2 4 6] con bucle.

**Aceptación:** Inicializa y recorre el contador; prueba los tres valores, incluido el umbral exacto.

#### 2 · Intermedia — transferencia

Registra cuatro temperaturas ficticias `[19 22 25 20]`. Cuenta cuántas son iguales o mayores que 22. Cambia el 20 por 22 y comprueba el caso límite.

**Aceptación:** Registra conteo inicial y tras el cambio al límite; justifica qué comparación incluye ese valor.

#### 3 · Difícil — creación y diagnóstico

Un almacén registra [0 3 5 3]; cuenta valores mayores que 3 y los iguales a 3 por separado; prueba [0 0 0 0].

**Incidencia sin causa revelada:** Se cuenta también el 3 cuando el umbral es exclusivo. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Mantén separados conteos estrictos e iguales y comprueba ambos con todos ceros, controlando los límites de cada condición.


### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba cuenta umbral incluido y diferencia estricto. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Cuenta los valores >=5 en [4 5 7] con contador.
- En 7 días: Registra [18 19 23 20], cuenta >=20; cambia 19 a 20.
- En 30 días: Con [1 4 4 6], cuenta por separado mayores e iguales a 4; luego repite con [0 0 0 0].
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Ver pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Comprobación editorial:** Se cotejó la sintaxis con documentación oficial de MATLAB R2026b. Ejecución pendiente: las salidas son resultados esperados, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [if](https://www.mathworks.com/help/matlab/ref/if.html) · [for](https://www.mathworks.com/help/matlab/ref/for.html) · [while](https://www.mathworks.com/help/matlab/ref/while.html).

[← Capítulo 03](03-operadores-y-dimensiones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

## Antes de pasar al siguiente módulo

Comprueba estas capacidades: Ejecuta o predice 24 y 0; identifica archivo; Lee coordenadas sin intercambiar fila/columna; Contrasta dos productos y sus dimensiones; Cuenta umbral incluido y diferencia estricto.

[Evaluación del módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) · [Rúbrica acumulativa (100 puntos)](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo de este módulo](01-entorno-y-primer-calculo.md) · [Rectificación después de intentar](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-1). Intenta sin ayuda; anota pistas o solución consultadas. Puedes continuar libremente, pero si faltan requisitos esenciales vuelve al tramo de refuerzo y repite con sus nuevos datos antes de declarar autonomía.

[Continuar al capítulo 05](05-funciones-y-ayuda.md) después de intentar las prácticas.
