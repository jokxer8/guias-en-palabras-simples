# 07 · Organiza datos con listas y diccionarios

[← Capítulo 06](06-divide-el-trabajo-en-funciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 08 · Lee y escribe archivos de texto.

En el [capítulo 05](05-repite-instrucciones-con-for.md) recorriste pedidos en orden. Hoy quieres saber qué queda en el almacén buscando un producto por su nombre. Una lista guarda la secuencia de las consultas; un diccionario relaciona un nombre con una cantidad. Saber que hay cero unidades no es lo mismo que no tener ese producto registrado.

## Las piezas que vas a usar

- Los corchetes en `["cuadernos", "lápices", "reglas"]` rodean la lista. Las comillas delimitan texto y las comas separan sus elementos.
- Las llaves en `{"cuadernos": 12, "lápices": 0}` rodean un diccionario. El nombre es la **clave**; la cantidad, el **valor**. Aquí los dos puntos separan clave y valor, no anuncian un bloque. La coma separa pares completos. Cada clave identifica un valor.
- En `producto in inventario`, `in` comprueba si el nombre está entre las claves; no busca dentro de las cantidades. `inventario[producto]` recupera el valor de la clave que contiene la variable `producto`. Aquí los corchetes consultan el diccionario; no crean una lista.
- La variable `producto` toma un nombre de la lista en cada vuelta del `for`. `if` decide si existe la clave y `else` es la alternativa. Recuerda que los dos puntos de esas instrucciones anuncian un bloque; el bloque del bucle lleva cuatro espacios y las instrucciones de cada decisión ocho. `=` asigna un valor; las comas de `print()` separan los argumentos que se muestran.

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

Salida esperada:

~~~text
cuadernos 12
lápices 0
reglas no registrado
~~~

Añade al diccionario el par `"reglas": 0`, separado del anterior por una coma. Predice la línea que cambiará. Si intentas consultar una clave que no existe, Python muestra `KeyError`; verifica que la consulta entre corchetes esté dentro del bloque que confirma que existe.

### ¿Cuándo usarlo?

Cuando necesitas mantener un orden de trabajo y consultar cada valor asociado a un nombre único.

### Práctica

Una biblioteca consulta revistas, novelas y mapas, en ese orden. Tiene cuatro novelas, cero revistas y todavía no ha registrado mapas. Escribe el resultado esperado sin ejecutar. Después construye tu lista y diccionario y reutiliza el recorrido. Añade dos mapas al inventario sin modificar el bucle. Identifica qué línea cambia.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Verificación:** tres comprobaciones ejecutadas en Linux con Python 3.12.16.

Fuente: [Tutorial oficial de Python: diccionarios](https://docs.python.org/3/tutorial/datastructures.html#dictionaries).

[← Capítulo 06](06-divide-el-trabajo-en-funciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 08 · Lee y escribe archivos de texto.
