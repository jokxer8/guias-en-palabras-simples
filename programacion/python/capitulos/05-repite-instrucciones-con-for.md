# 05 · Repite instrucciones con for

[← Capítulo 04](04-toma-decisiones-con-if.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Ayer calculaste la compra de una persona. Hoy tienes tres pedidos y el precio sigue siendo cuatro pesos por cuaderno. No necesitas escribir tres veces la misma cuenta: puedes guardar las cantidades juntas y pedirle a Python que repita la operación una vez por pedido.

## Punto de partida

Repasa variables, multiplicación y bloques del [capítulo 04](04-toma-decisiones-con-if.md).

**Recupera lo aprendido:** Qué cambia con cuatro espacios al principio de una línea dentro de `if`? Cuándo debes usar un mensaje fijo y cuándo un valor variable?

## Las piezas que vas a usar

- **Lista (`[` y `]`).** Los corchetes rodean un grupo de valores en orden. En `[3, 0, 5]`, las comas separan tres cantidades: 3, 0 y 5. `[]` es una lista vacía; `[0]` contiene un pedido de cero cuadernos. No son lo mismo.
- **Repetición (`for` e `in`).** Lee `for cantidad in pedidos:` como «para cada cantidad en pedidos». `pedidos` es el nombre de toda la lista; `cantidad` recibe un solo valor, primero 3, después 0 y por último 5.
- **Dos puntos y cuatro espacios.** Como en el capítulo 04, `:` al final de la instrucción anuncia un bloque. Las líneas con cuatro espacios son las que se repiten. La primera línea alineada a la izquierda después de ese bloque se ejecuta una sola vez al terminar.
- **Decisión dentro de una repetición.** Puedes usar `if` dentro de `for`: la condición tiene cuatro espacios y sus instrucciones otros cuatro (ocho en total). `else` se alinea con `if`; así se decide una vez por elemento.
- **Lo que ya conoces.** `=` guarda un valor con nombre, `*` multiplica y `print()` muestra lo que va entre paréntesis. Las comillas marcan texto y las comas dentro de `print()` separan sus argumentos; no añaden comas a la salida.

![Lista de pedidos; luego Una cuenta por pedido; luego Un solo cierre.](../assets/mapa-05.svg)

### ¿Por qué?

La regla de la cuenta no cambia. Si la escribes una vez, puedes añadir pedidos sin añadir instrucciones.

### ¿Para qué?

Mostrar el total por pedido y confirmar que una lista vacía no produce cobros.

### ¿Cómo?

1. Guarda las tres cantidades en una lista. Usamos pedidos ya anotados, no datos escritos con `input()`.
2. Recorre la lista. Por cada valor, calcula el total y muéstralo dentro del bloque.
3. Pon el mensaje de cierre fuera del bloque. Antes de ejecutar, predice cuántos totales salen con `[3, 0, 5]` y con `[]`.

Guarda el archivo `pedidos.py` en tu editor. En la terminal, desde la carpeta donde lo guardaste, ejecuta `py pedidos.py` si usas Windows con el iniciador de Python, o `python3 pedidos.py` en Linux o macOS. Después del comando va un espacio y el nombre del archivo; no escribas el comando dentro del programa. Si no recuerdas cómo abrir la terminal, vuelve al [capítulo 01](01-ejecuta-tu-primer-programa.md).

~~~python
pedidos = [3, 0, 5]
for cantidad in pedidos:
    total = cantidad * 4
    print("Total:", total, "pesos")
print("Fin de la lista")
~~~

<details><summary>Contrasta el resultado después de predecir</summary>

~~~text
Total: 12 pesos
Total: 0 pesos
Total: 20 pesos
Fin de la lista
~~~

</details>

Cambia la lista a `[]`: ahora debe aparecer solo `Fin de la lista`. Con `[0]` debe aparecer un total de cero y el cierre. Si el cierre aparece varias veces, quita sus espacios iniciales. Si sale `IndentationError`, comprueba que las dos líneas de la cuenta sí tengan cuatro espacios.

### ¿Cuándo usarlo?

Cuando debes aplicar la misma acción a cada elemento de una colección y quieres respetar el orden original.

### Modifica y comprueba

Cambia el ejemplo guiado a dos pedidos. Predice cuántas facturas se mostrarán, y luego elimina todos los pedidos sin borrar el cierre.

**Límite:** Una lista ya preparada no valida sus valores. Un `for` no pide entradas nuevas por sí solo; evita modificar la colección mientras la recorres en estas prácticas.

## Prácticas independientes

Trabaja en archivos de práctica nuevos, con datos ficticios. Antes de ejecutar, registra tu predicción; después anota lo observado y explica cualquier diferencia. No consultes la solución hasta haber intentado cada reto. Usa las instrucciones de ejecución de este capítulo y del capítulo 01.

### Fácil · Etiquetas del taller

Tres bolsas de 2, 5 y 1 kits; cada kit necesita 3 etiquetas. Muestra el número de etiquetas por bolsa y un único cierre. Prueba la lista vacía.

**Entrega y aceptación:** Un programa y dos tablas de resultados: por bolsa y sin bolsas; tiene que respetar el orden.

### Intermedia · Control de materiales

Se anotaron cantidades [4, -2, 0, 6]. Las negativas son inválidas; para las demás, muestra cuántas piezas contienen si cada paquete lleva dos. Usa lo aprendido en decisiones.

**Entrega y aceptación:** Muestra una sola respuesta por dato, aviso para el negativo, valor cero para cero y mensaje final una sola vez. No cambies la lista original.

### Difícil · Recuento defectuoso

El encargado de una biblioteca indica que un informe de tres grupos muestra el mensaje de cierre tres veces; sin grupos no muestra ningún cierre. Aquí está el archivo recibido:

~~~python
grupos = [3, 0, 2]
for cantidad in grupos:
    print("Libros:", cantidad * 5)
    print("Informe terminado")
~~~
Corrígelo respetando el requisito de una salida por grupo y un solo cierre incluso si no hay grupos.

**Entrega y aceptación:** Entrega el archivo corregido y evidencia con la lista indicada, con [] y con [0]. Explica cómo verificaste la causa antes de editar.


[Abre pistas progresivas](../practicas/05-pistas.md) cuando lo necesites. [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md) solo después de intentar resolver. Los resultados y el código completo están separados.

### Autoevaluación y repaso

- Sin mirar, explica la regla aplicada, cómo la comprobaste y cuándo no sirve.
- Registra por cada reto tu nivel de ayuda: sin ayuda / una pista / varias pistas / consulté solución / repetí después de consultar. No es una nota, sino una evidencia para elegir qué reforzar.
- **24 h:** Recorre [1, 4, 0] y muestra los lápices por caja (3 por caja).
- **7 días:** Calcula dos etiquetas por cada paquete en [2,-1,0,3], avisa al negativo y muestra un solo cierre. Prueba una lista vacía.
- **30 días:** El informe de grupos [4,2] imprime dos cierres; la versión sin grupos no imprime ninguno. Corrige la sangría y compara el resultado al probar [4,2] y [].

Los plazos son orientativos; cambia de contexto y revisa la solución solo después de probar.

**Validación 3.0 (27/12/2026):** 6 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente.

**Verificación:** 5 casos ejecutados en Linux con Python 3.12.16.

Fuente: [tutorial oficial de Python](https://docs.python.org/3/tutorial/controlflow.html#for-statements).

[← Capítulo 04](04-toma-decisiones-con-if.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 06](06-divide-el-trabajo-en-funciones.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-b).
