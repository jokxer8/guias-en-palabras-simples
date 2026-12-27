# 07 · Organiza datos con listas y diccionarios

[← Capítulo 06](06-divide-el-trabajo-en-funciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 08 →](08-lee-y-escribe-archivos-de-texto.md)

En el [capítulo 05](05-repite-instrucciones-con-for.md) recorriste pedidos en orden. Hoy quieres saber qué queda en el almacén buscando un producto por su nombre. Una lista guarda la secuencia de las consultas; un diccionario relaciona un nombre con una cantidad. Saber que hay cero unidades no es lo mismo que no tener ese producto registrado.

## Antes de avanzar

[Capítulo 04](04-toma-decisiones-con-if.md), [05](05-repite-instrucciones-con-for.md) y [06](06-divide-el-trabajo-en-funciones.md): decisiones, recorridos y funciones. ¿Qué pasa al recorrer una lista vacía? ¿Cómo distingues un valor cero de un nombre desconocido?

Intenta responder sin mirar la solución. Si no puedes, vuelve a la referencia y practica otro ejemplo.

## Las piezas que vas a usar

- Los corchetes en `["cuadernos", "lápices", "reglas"]` rodean la lista. Las comillas delimitan texto y las comas separan sus elementos.
- Las llaves en `{"cuadernos": 12, "lápices": 0}` rodean un diccionario. El nombre es la **clave**; la cantidad, el **valor**. Aquí los dos puntos separan clave y valor, no anuncian un bloque. La coma separa pares completos. Cada clave identifica un valor.
- En `producto in inventario`, `in` comprueba si el nombre está entre las claves; no busca dentro de las cantidades. `inventario[producto]` recupera el valor de la clave que contiene la variable `producto`. Aquí los corchetes consultan el diccionario; no crean una lista.
- La variable `producto` toma un nombre de la lista en cada vuelta del `for`. `if` decide si existe la clave y `else` es la alternativa. Recuerda que los dos puntos de esas instrucciones anuncian un bloque; el bloque del bucle lleva cuatro espacios y las instrucciones de cada decisión ocho. `=` asigna un valor; las comas de `print()` separan los argumentos que se muestran.

- Los elementos de una lista se consultan por índice: `consulta[0]` obtiene el primero y `len(consulta)` cuenta sus elementos. Un diccionario no es una lista ordenada de búsquedas: las claves no se repiten. `inventario[producto] = 2` asigna un valor a una clave existente o agrega una nueva. `==` compara valores; `>` significa mayor que. Si necesitas varias entradas con el mismo nombre, usa una lista de registros en vez de sobrescribir una clave. `not in` comprueba ausencia; `elif` continúa con otra condición solo si la primera fue falsa; `+= 1` suma uno al valor anterior y lo guarda. `return total, faltantes` devuelve dos valores juntos, como una pareja (tupla); al imprimirla se ven paréntesis y coma.

![Recorre una lista de nombres, comprueba la clave y muestra la cantidad o un aviso.](../assets/mapa-07.svg)

### ¿Por qué?

Consultar por nombre evita depender de la posición de un producto dentro de una lista.

### ¿Para qué?

Distinguir productos disponibles, agotados y no registrados.

### ¿Cómo?

1. Guarda en una lista los nombres que quieres consultar y en un diccionario las cantidades que conoces.
2. Recorre la lista. En cada vuelta comprueba primero la existencia del producto. Si existe, consulta la cantidad; en caso contrario, muestra un aviso.
3. Antes de ejecutar, predice qué mostrará el programa para lápices y reglas.

En el editor guarda `inventario.py`. Desde la terminal, en esa misma carpeta, ejecuta `py inventario.py` en Windows con el iniciador de Python o `python3 inventario.py` en Linux/macOS. Si no recuerdas cómo distinguir editor y terminal, consulta el [capítulo 01](01-ejecuta-tu-primer-programa.md).

~~~python
consulta = ["cuadernos", "lápices", "reglas"]
inventario = {"cuadernos": 12, "lápices": 0}

for producto in consulta:
    if producto in inventario:
        print(producto, inventario[producto])
    else:
        print(producto, "no registrado")
~~~

<details><summary>Contrasta el resultado después de predecir</summary>

~~~text
cuadernos 12
lápices 0
reglas no registrado
~~~

</details>

Añade al diccionario el par `"reglas": 0`, separado del anterior por una coma. Predice la línea que cambiará. Si intentas consultar una clave que no existe, Python muestra `KeyError`; verifica que la consulta entre corchetes esté dentro del bloque que confirma que existe.

### ¿Cuándo usarlo?

Cuando necesitas mantener un orden de trabajo y consultar cada valor asociado a un nombre único.

### Prácticas independientes

Realiza cada reto en una carpeta de práctica nueva. Antes de ejecutar, escribe tu predicción; guarda el código y una tabla con caso, predicción, salida observada y decisión. Las soluciones y pistas están aparte: no las abras hasta intentar resolver.

#### Fácil · Lee una agenda

Una agenda tiene las consultas `['Ana', 'Sol', 'Leo']` y las citas registradas Ana: 2, Sol: 0. Entrega un programa que muestre el primer nombre, el número de consultas y el estado de Sol y Leo. Sin confundir la ausencia de citas con la ausencia de registro.

**Criterio de aceptación:** Verifica el orden, el total de consultas y que los dos estados son distinguibles; registra además qué ocurre si Leo se añade con cero.

#### Intermedia · Cuenta turnos

Un taller solicita revisar `['lunes','martes','viernes','lunes']`; lunes tiene 5 cupos y viernes 0. Entrega un recorrido que cuente solicitudes atendibles (cupos positivos), agotadas (cero) y desconocidas. Cada solicitud se cuenta, incluso si se repite.

**Criterio de aceptación:** Prueba también una lista vacía y otra con solo el nombre desconocido; todos los contadores deben sumar el número de solicitudes.

#### Difícil · Encargo de inventario

El encargado necesita una función que reciba una lista de nombres y un diccionario de cantidades, devuelva cuántos registros faltan y cuántas unidades conocidas hay. Caso: radio: 4, cable: 0; consulta radio, llave, cable, radio. Cuenta cada solicitud, no cambies el inventario y prueba otra consulta sin nombres.

**Criterio de aceptación:** Entrega la función, dos llamadas y una explicación del tratamiento de repetidos y de cero; las llamadas deben devolver el mismo resultado al repetirlas.

[Pistas progresivas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

### Comprueba tu aprendizaje

¿Puedes explicar la regla, anticipar una salida, modificar un dato, corregir un error y justificar por qué el resultado cumple el encargo? Registra si lo resolviste sin ayuda, con una pista conceptual, varias pistas, solución o después de repetir. Si no coincide, observa el síntoma, formula dos causas posibles, revisa la línea o dato correspondiente, cambia una cosa y prueba de nuevo. Si necesitas copiar el procedimiento, vuelve a practicar con otros datos.

**Repaso acumulativo (propuesta):** En 24 horas reconstruye de memoria una consulta de tres nombres. En 7 días mezcla una función y un diccionario de existencias. En 30 días recibe un inventario nuevo y demuestra los casos vacío, cero y ausencia.

**Validación 3.0 (27/12/2026):** 4 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente. Se conserva la comprobación histórica separada.

**Verificación:** tres comprobaciones ejecutadas en Linux con Python 3.12.16.

Fuente: [Tutorial oficial de Python: diccionarios](https://docs.python.org/3/tutorial/datastructures.html#dictionaries).

[← Capítulo 06](06-divide-el-trabajo-en-funciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 08 →](08-lee-y-escribe-archivos-de-texto.md)
