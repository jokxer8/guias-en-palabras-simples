# 04 · Toma decisiones con if

[← Capítulo 03](03-pide-un-dato-y-conviertelo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

En el capítulo 03 ya puedes pedir una cantidad. Pero si alguien escribe **−2**, la cuenta da un número negativo de pesos aunque la compra no tenga sentido. Hoy vas a comprobar la cantidad **antes** de calcular. Un cero sí vale: significa que no llevas cuadernos.

## Punto de partida

Practica `input`, `int` y el cálculo del [capítulo 03](03-pide-un-dato-y-conviertelo.md).

**Recupera lo aprendido:** Qué ocurre cuando se escribe `cinco` al pedir un entero? Qué representa el valor cero en el problema de cuadernos?

## Las piezas que vas a usar

- **Comparación (`<`).** `cantidad < 0` pregunta si lo de la izquierda es menor que lo de la derecha. La respuesta es verdadera o falsa. Con −2 es verdadera; con 0, falsa. El signo menos delante de un número indica que es negativo.
- **Decisión (`if` y `else`).** Lee `if` como «si se cumple esta condición». `else` significa «si no se cumple». Python ejecuta solo una de esas dos rutas.
- **Dos puntos (`:`) y sangría.** Los dos puntos al final de `if` o `else` anuncian un bloque. Un bloque es un grupo de instrucciones. Escribe cuatro espacios al inicio de cada línea del bloque; `if` y `else` quedan alineados, sin espacios al inicio. Esto es distinto de los dos puntos *dentro* de un mensaje entre comillas: esos se muestran como texto.
- **Lo que ya conoces.** `input()` recibe texto, `int()` lo convierte a entero y `=` guarda un valor con nombre. `*` multiplica. Dentro de `print()`, las comas separan las partes que vas a mostrar.

![Si la cantidad es menor que cero, muestra un aviso. En caso contrario calcula y muestra el total.](../assets/mapa-04.svg)

### ¿Por qué?

Una cuenta puede ser correcta y aun así no servir. Cuatro por menos dos da menos ocho, pero no es un total de compra válido.

### ¿Para qué?

Para separar los datos que tu programa acepta de los que debe rechazar, antes de calcular.

### ¿Cómo?

1. **Pide una cantidad entera**, como antes. Aquí suponemos que la persona escribe un entero; no resolvemos el caso de letras aún.
2. **Pregunta si es menor que cero.** Si lo es, muestra un mensaje y no calcules nada.
3. **Usa la otra ruta para calcular.** Guarda el total y muéstralo. Las dos líneas tienen cuatro espacios porque solo se ejecutan cuando la cantidad no es negativa.

Predice qué aparece con −2, 0 y 3. Después guarda esto como `compra_validada.py` en el editor:

~~~python
respuesta = input("Cuantos cuadernos llevas? ")
cantidad = int(respuesta)
if cantidad < 0:
    print("La cantidad no puede ser negativa.")
else:
    total = cantidad * 4
    print("Total:", total, "pesos")
~~~

Ejecuta en la terminal con el comando del capítulo 03, cambiando el nombre del archivo a `compra_validada.py`. Repite la ejecución por cada caso:

<details><summary>Contrasta después de registrar tu predicción</summary>

| Escribe en la terminal | Espera ver después de Enter |
|---:|---|
| `-2` | `La cantidad no puede ser negativa.` |
| `0` | `Total: 0 pesos` |
| `3` | `Total: 12 pesos` |

</details>

Si ves `IndentationError`, busca la línea que señala Python y revisa los espacios del bloque. Si tu programa muestra **un total y el aviso** con la misma entrada, comprueba que el cálculo y el último `print()` estén dentro de `else`. Con un texto que no represente un entero seguirás viendo `ValueError` al convertir; es un problema distinto.

### ¿Cuándo usarlo?

Cuando una regla cambia la respuesta: el programa acepta un dato en un caso y avisa en el otro. Nosotros elegimos que 0 sí sea válido. Otra situación puede tener otro límite.

### Modifica y comprueba

Cambia la regla del ejemplo guiado para que solo acepte cantidades mayores que cero. Predice con cero y uno.

**Límite:** Una comparación valida solo la regla que expresas. La conversión de texto puede fallar antes de comprobarla; todavía no captures excepciones.

## Prácticas independientes

Trabaja en archivos de práctica nuevos, con datos ficticios. Antes de ejecutar, registra tu predicción; después anota lo observado y explica cualquier diferencia. No consultes la solución hasta haber intentado cada reto. Usa las instrucciones de ejecución de este capítulo y del capítulo 01.

### Fácil · Rifa

Cada boleta cuesta ocho pesos; necesitas comprar al menos una. Pide el número; prueba −1, 0 y 1.

**Entrega y aceptación:** Ante cantidades menores que una muestra un aviso sin total; con una o más calcula. Registra predicciones y resultados.

### Intermedia · Sala de actividades

Hay seis asientos disponibles. Pregunta cuántos solicita una persona (supón enteros positivos). Informa si la solicitud cabe y, si cabe, cuántos asientos sobran. Prueba 4, 6 y 7.

**Entrega y aceptación:** Un archivo con una decisión, una resta cuando se acepta y un aviso si se rechaza. No muestres existencias negativas.

### Difícil · Cobro de taller

El programa siguiente debería rechazar reservas de cero y negativas; sin embargo con 0 cobra un total. Localiza la causa del comportamiento.

~~~python
cantidad = int(input("Reservas: "))
if cantidad < 0:
    print("No disponible")
else:
    print("Total:", cantidad * 9)
~~~
Conserva el precio de nueve pesos. Comprueba −1, 0, 1 y 3.

**Entrega y aceptación:** Entrega una modificación mínima, los cuatro resultados y una explicación del límite. No uses un operador o condición todavía no enseñados.


[Abre pistas progresivas](../practicas/04-pistas.md) cuando lo necesites. [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md) solo después de intentar resolver. Los resultados y el código completo están separados.

### Autoevaluación y repaso

- Sin mirar, explica la regla aplicada, cómo la comprobaste y cuándo no sirve.
- Registra por cada reto tu nivel de ayuda: sin ayuda / una pista / varias pistas / consulté solución / repetí después de consultar. No es una nota, sino una evidencia para elegir qué reforzar.
- Al día siguiente: Construye un aviso cuando la cantidad sea menor que tres.
- En siete días: Cambia el contexto a préstamo de sillas y verifica el límite exacto.
- En treinta días: Analiza un programa existente que admite una cantidad prohibida; decide qué prueba permite detectarlo.

Los plazos son orientativos; cambia de contexto y revisa la solución solo después de probar.

**Validación 3.0 (27/12/2026):** 10 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente.

**Verificación:** ejemplo y solución ejecutados en Linux con Python 3.12.16 (6 casos, incluidos los límites de ambas prácticas).

Fuentes: [Condiciones en el tutorial oficial de Python](https://docs.python.org/3/tutorial/controlflow.html#if-statements) y [sangría en la referencia del lenguaje](https://docs.python.org/3/reference/lexical_analysis.html#indentation). Referencia de recorrido: *Python Notes for Professionals*, secciones 1.3 y 1.7, y capítulo 3.

[← Capítulo 03](03-pide-un-dato-y-conviertelo.md) · [Capítulo 05 →](05-repite-instrucciones-con-for.md)
