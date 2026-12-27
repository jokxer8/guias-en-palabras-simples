# 06 · Divide el trabajo en funciones

[← Capítulo 05](05-repite-instrucciones-con-for.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Ya sabes repetir la cuenta para todos los pedidos juntos. Ahora imagina que primero quieres mostrar el precio de tres cuadernos y más tarde usar el precio de cinco para otro informe. Una función te permite guardar la regla del precio, pedirle el resultado cuando lo necesites y decidir después si lo muestras.

## Punto de partida

Repasa la repetición del [capítulo 05](05-repite-instrucciones-con-for.md) y el cálculo del capítulo 02.

**Recupera lo aprendido:** Qué gana un programa al escribir una regla una sola vez? Dónde tiene que estar el mensaje para que se ejecute después del ciclo?

## Las piezas que vas a usar

- **Definición (`def`).** Escribe `def costo_pedido(cantidad):` para crear una función llamada `costo_pedido`. El guion bajo forma parte del nombre y separa sus dos palabras. Los paréntesis en esa línea rodean el dato que la función espera. `cantidad` es un parámetro: el nombre que ese dato tiene dentro de la función.
- **Bloque.** `:` anuncia las instrucciones de la función. Van con cuatro espacios iniciales. Definir la función no ejecuta todavía la cuenta.
- **Resultado (`return`).** `return cantidad * 4` multiplica el dato por cuatro y entrega el resultado al lugar que llamó a la función. No lo muestra: aquí `print()` sigue siendo quien escribe en la pantalla.
- **Llamada y argumento.** En `costo_pedido(3)` los paréntesis ya no anuncian un dato esperado: contienen el valor concreto 3, llamado argumento. `primero = costo_pedido(3)` guarda el número devuelto usando el `=` que ya conoces.

![Llama con una cantidad; luego Calcula en la función; luego Devuelve el total.](../assets/mapa-06.svg)

### ¿Por qué?

Si la tarifa cambia, basta corregir la regla donde la definiste. No necesitas buscar todas las cuentas duplicadas.

### ¿Para qué?

Reusar una cuenta con dos entradas y distinguir claramente devolver un valor de mostrarlo.

### ¿Cómo?

1. Define la función con un parámetro. En su bloque, devuelve el precio calculado con `return`.
2. Llama la función con 3 y con 5. Guarda cada resultado con un nombre distinto.
3. Muestra los dos valores al final. Antes de ejecutar, predice qué se vería si dejaras las llamadas pero quitaras las líneas con `print()`.

Guarda el archivo `costo_pedido.py` en tu editor. En la terminal, desde la carpeta donde lo guardaste, ejecuta `py costo_pedido.py` si usas Windows con el iniciador de Python, o `python3 costo_pedido.py` en Linux o macOS. Después del comando va un espacio y el nombre del archivo; no escribas el comando dentro del programa. Si no recuerdas cómo abrir la terminal, vuelve al [capítulo 01](01-ejecuta-tu-primer-programa.md).

~~~python
def costo_pedido(cantidad):
    return cantidad * 4

primero = costo_pedido(3)
segundo = costo_pedido(5)
print("Primer pedido:", primero, "pesos")
print("Segundo pedido:", segundo, "pesos")
~~~

<details><summary>Contrasta el resultado después de predecir</summary>

~~~text
Primer pedido: 12 pesos
Segundo pedido: 20 pesos
~~~

</details>

Cambia 5 por 0: el segundo precio debe ser 0. Sin `print()` no verás nada, aunque las llamadas calculen. Si aparece `None` (la forma en que Python representa la ausencia de un resultado útil aquí), revisa que el cálculo esté detrás de `return` y no solo dentro de un `print()` en la función.

### Cuando una función necesita más de un dato

Si en lugar de un precio fijo quieres recibir cantidad y precio, separa los parámetros con una coma. Al llamar, los argumentos llegan **por posición**: el primero al primer parámetro, el segundo al siguiente. Los nombres son etiquetas dentro de la función; no se comparten automáticamente con quien llama.

~~~python
def costo(cantidad, precio):
    return cantidad * precio

print(costo(3, 7))
~~~

Predice antes de ejecutar qué aparece al pedir tres productos de siete pesos. Luego llama con 0 y 7. Si mañana cambias a una resta, invertir el orden de los argumentos cambiaría el significado; explica qué representa cada posición. No confundas la coma que separa parámetros con el asterisco que realiza la operación.

### ¿Cuándo usarlo?

Cuando la misma regla se necesita en distintos lugares o cuando quieres usar el valor que calcula sin mezclarlo con el mensaje en pantalla. Aquí usamos cantidades ya válidas; no añadimos validación nueva.

### Modifica y comprueba

Llama a la función guiada con cinco y con cero; decide qué se muestra si guardas el resultado pero todavía no llamas a `print`.

**Límite:** Una función con cantidad válida no comprueba automáticamente una entrada inválida. Aquí no introducimos valores globales, argumentos opcionales ni clases.

## Prácticas independientes

Trabaja en archivos de práctica nuevos, con datos ficticios. Antes de ejecutar, registra tu predicción; después anota lo observado y explica cualquier diferencia. No consultes la solución hasta haber intentado cada reto. Usa las instrucciones de ejecución de este capítulo y del capítulo 01.

### Fácil · Lápices por cajas

Define una función para contar seis lápices por caja. Usa 2, 7 y 0 cajas; deja los mensajes fuera.

**Entrega y aceptación:** Función con resultado reutilizable, tres llamadas e informe comprobable sin multiplicaciones repetidas fuera de la función.

### Intermedia · Precio de varias bolsas

Una bolsa cuesta cinco pesos. Crea una función que calcule el precio para una cantidad y recorre los pedidos [2,0,4] usando esa función. Presenta un total por pedido y un cierre.

**Entrega y aceptación:** La fórmula solo debe aparecer en la función; informe por pedido en orden, cierre una vez y caso vacío comprobado.

### Difícil · Una cuenta que no puede reutilizarse

El siguiente archivo muestra un precio pero el segundo cálculo falla. Encuentra por qué no puedes aumentar el resultado en dos pesos; usa una función con resultado reutilizable.

~~~python
def costo(cantidad):
    print(cantidad * 3)

importe = costo(4)
print("Con envio:", importe + 2)
~~~
Comprueba con cuatro y cero unidades.

**Entrega y aceptación:** Entrega código corregido; una sola salida final por prueba, registro del síntoma anterior y explicación de la diferencia entre mostrar y devolver.


[Abre pistas progresivas](../practicas/06-pistas.md) cuando lo necesites. [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md) solo después de intentar resolver. Los resultados y el código completo están separados.

### Autoevaluación y repaso

- Sin mirar, explica la regla aplicada, cómo la comprobaste y cuándo no sirve.
- Registra por cada reto tu nivel de ayuda: sin ayuda / una pista / varias pistas / consulté solución / repetí después de consultar. No es una nota, sino una evidencia para elegir qué reforzar.
- **24 h:** Recibe cajas y precio en una función que multiplique; llama con (2,5) y (0,5).
- **7 días:** Calcula 4 pesos por entrada para pedidos [3,0,5] en una función; muestra los valores fuera de ella.
- **30 días:** El método `def costo(n): print(n * 8)` imprime un valor pero el cliente quiere sumar 2 de transporte. Cambia el contrato para devolverlo, prueba 3 y 0.

Los plazos son orientativos; cambia de contexto y revisa la solución solo después de probar.

**Validación 3.0 (27/12/2026):** 6 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente.

**Verificación:** 4 casos ejecutados en Linux con Python 3.12.16.

Fuente: [tutorial oficial de Python](https://docs.python.org/3/tutorial/controlflow.html#defining-functions).

[← Capítulo 05](05-repite-instrucciones-con-for.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 07](07-organiza-datos-con-listas-y-diccionarios.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-b).

**Comprobación del puente 3.1:** se ejecutó el nuevo ejemplo Python incluido en esta lección en Python 3.12.16/Linux, mediante [verificador de evaluaciones y puentes](../practicas/verificar_evaluaciones_3_1.py); las otras variantes nuevas de repaso no se certifican por este resultado.
