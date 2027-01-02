# 02 · Valores, tipos y funciones

[← Capítulo 01](01-entorno-y-primer-programa.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Objetivo observable:** define una regla numérica con una firma de función, calcula casos distintos y distingue una entrada incompatible de un cálculo equivocado.

**Requisitos:** [capítulo 01](01-entorno-y-primer-programa.md), uso elemental de GHCi o lectura en papel; escribe solo en la carpeta de prueba.

## Una regla reutilizable

Un centro presta equipos en cajas de cuatro. Queremos que una regla devuelva cuántos equipos corresponden a cualquier cantidad entera de cajas. En vez de escribir una cuenta distinta cada vez, podemos dar un nombre a la transformación.

Un **valor** es un dato concreto. Un **tipo** describe qué clase de valor podemos usar. Conocerlo evita pedir una multiplicación de texto por un número. Haskell comprueba tipos antes de evaluar las expresiones correspondientes; una firma expresa lo que esperamos, pero no asegura que la fórmula matemática sea correcta.

- `Integer`: números enteros sin parte decimal, como 4, 0 y -2. No impone una restricción de negocio como «solo positivos».
- `Double`: números de punto flotante (aproximados), como 1.5. El punto separa la parte decimal; no uses coma. No lo necesitamos para contar unidades enteras.
- `String`: texto entre comillas dobles, como "caja".
- `Bool`: valores lógicos `True` (verdadero) y `False` (falso), con inicial mayúscula. Los usaremos para decisiones más adelante.

El operador `+` suma; `-` resta; `*` multiplica; `/` divide valores de tipos fraccionarios, no dos `Integer` sin conversión. Los paréntesis agrupan una cuenta para que esa parte se evalúe como unidad. Por ejemplo, `(2 + 3) * 4` no es lo mismo que `2 + 3 * 4`: la multiplicación tiene prioridad salvo agrupación. Una expresión `2.0 / 4.0` representa la mitad; no dividiremos entre cero.

![Una entrada entera, regla de cuatro y resultado entero](../assets/mapa-02.svg)

## Ejemplo guiado por etapas

Una **función** recibe un argumento y calcula un resultado. Primero escribe su contrato. `::` introduce una firma de tipo. La flecha `->` separa tipo de entrada y tipo de resultado. El nombre de nuestra función será `equipos` y empieza con minúscula; el nombre de tipo comienza con mayúscula. En la definición, `cajas` es el **parámetro**, un nombre para el argumento de cada aplicación; `=` define la expresión de resultado. Para aplicar la función, escribe su nombre, espacio y argumento (sin coma ni paréntesis obligatorios).

`print` (nueva acción auxiliar) muestra la representación de un valor, aquí el número; a diferencia de `putStrLn` puede recibir un entero. Los paréntesis de `(equipos 3)` agrupan la aplicación para que print reciba el resultado, no la función. La línea vacía separa visualmente definiciones y no genera salida.

Guarda el archivo Main.hs. Antes de hacerlo, predice qué devolverá la regla para 3 cajas, 0 cajas y 7 cajas; explica por qué 0 es un caso útil aunque no llegue ningún equipo.

~~~haskell
equipos :: Integer -> Integer
equipos cajas = cajas * 4

main = print (equipos 3)
~~~

Para comprobarlo, carga el archivo como en 01; si sigue abierto, guarda y usa `:reload`. Ejecuta `main` y luego las expresiones `equipos 0` y `equipos 7` directamente en GHCi. En Playground, usa el archivo tal cual y modifica únicamente el número de la acción principal para cada caso.

<details><summary>Comprueba resultados y modifica una condición</summary>

Se esperan 12, 0 y 28 respectivamente. Cada aplicación recibe un valor nuevo; el parámetro no recuerda la cantidad de una llamada anterior. Si escribes `cajas + 4` por error, para 3 da 7 en vez de 12, y para 0 da 4 en vez de 0. La firma seguiría siendo válida: comprueba el comportamiento, no solo que la herramienta diga que el archivo se cargó.

</details>

## Diagnóstico y límites

Predice qué ocurriría si intentaras `equipos "3"` en GHCi: las comillas convierten el dato en texto. La firma requiere un entero y debe rechazarlo. Lee el diagnóstico de tipo; quita las comillas solo si el dato realmente es un entero, y prueba el caso válido. No cambies el tipo a ciegas para silenciar el mensaje.

Si el programa acepta el tipo correcto pero devuelve un número inesperado, revisa la regla con cantidades diferentes (incluido cero) y vuelve a cargar. Los negativos siguen siendo enteros y esta función los acepta matemáticamente; la validación de cantidades negativas es una decisión futura que aprenderás al estudiar condiciones. No la des por implementada. Los ejemplos no dependen de paquetes externos.

## Prácticas independientes

Predice los resultados y registra tu razonamiento antes de ejecutar o consultar ayudas.

### Fácil

Una bandeja contiene 6 vasos. Crea una función llamada vasos que reciba bandejas enteras y devuelva el total de vasos. Entrega firma, definición y predicciones para 0, 2 y 5 bandejas; si puedes, ejecuta esos casos. Se acepta si todos coinciden con las cantidades, incluido cero, y explicas por qué la respuesta no se fija a una sola bandeja.

### Intermedia

En una entrada de feria, cada invitado recibe 3 fichas y se reservan 2 fichas adicionales para el grupo completo. Define una función llamada fichas que reciba el número entero de invitados. Entrega archivo con una acción principal que compruebe 4 invitados y predicciones/pruebas para 0, 1 y 4. Se acepta si la regla reserva las 2 fichas una sola vez y las fichas individuales cambian con el tamaño del grupo. No se exige validar negativos.

### Difícil

Un taller entrega 5 tornillos por equipo y guarda 1 tornillo adicional para la mesa. El programa de un compañero usa una firma Integer a Integer pero la fórmula multiplica todo por cinco después de sumar uno al número de equipos. Diseña una definición corregida y dos pruebas que distingan ambas reglas, para 0 y 3 equipos. Entrega fórmula corregida, predicción de la regla defectuosa y de la buena, y explicación de por qué una firma válida no impide el error. Incluye una prueba de entrada textual "3" y describe qué esperar del diagnóstico, sin desactivar la comprobación de tipos.

[Ver pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

## Comprueba tu autonomía

- En 24 h: define libros por caja con 7 unidades y prueba 0, 2 y 8.
- En 7 días: crea una regla de 4 puntos por actividad y 3 puntos de partida, para 0 y 5 actividades; explica la diferencia entre tipo y fórmula.
- En 30 días: una regla de inventario suma 6 cuando debía multiplicar por 6; elige dos cantidades que separen ambas reglas y una entrada de texto que pruebe la firma.

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. La ejecución se registra por separado.

**Validación:** revisión documental y contraste aritmético independiente; no se ejecutó Haskell ni se comprobaron diagnósticos de GHC. Aprendizaje observado pendiente. [Registro](../VALIDACION-2027-01-02.md).

Fuentes: [Documentación de Haskell](https://www.haskell.org/documentation/) · [Funciones](https://www.haskell.org/tutorial/functions.html) · [GHCi](https://ghc.gitlab.haskell.org/ghc/doc/users_guide/ghci.html).

El capítulo 03 explicará patrones y guardas. La evaluación acumulativa del módulo se publicará al cerrar 04; por ahora practica únicamente estas capacidades.
