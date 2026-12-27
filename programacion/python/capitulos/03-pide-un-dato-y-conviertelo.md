# 03 · Pide un dato y conviértelo

[← Capítulo 02](02-guarda-datos-y-calcula-un-resultado.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

En el capítulo anterior escribiste `cantidad = 3` dentro del archivo. Si otra persona llega con cinco cuadernos, tendría que editar el código. Hoy no: el programa le hará una pregunta y tú podrás probar distintas respuestas sin cambiar el archivo.

## Punto de partida

Necesitas las variables, `=` y multiplicación del [capítulo 02](02-guarda-datos-y-calcula-un-resultado.md).

**Recupera lo aprendido:** Explica por qué `"3"` y `3` no representan el mismo tipo de dato. Qué muestra `print()` cuando separas argumentos con comas?

## Las piezas que vas a usar

- **Leer con `input()`.** Una entrada es un dato que llega al programa. `input("Cantidad: ")` muestra el aviso y espera que escribas en la terminal y pulses Enter. Aunque teclees **5**, Python recibe texto: es como si le hubiera llegado `"5"`. No escribas las comillas cuando te pregunte.
- **Convertir con `int()`.** Un entero es un número sin parte decimal. `int("5")` interpreta ese texto y devuelve el entero `5`. La palabra *devuelve* significa que entrega un valor al resto del programa. Con `=`, guardas ese valor bajo un nombre.
- **Reconocer los signos.** Los paréntesis rodean el dato que recibe cada función. Las comillas marcan el texto fijo. El signo `*` multiplica la cantidad por el precio. En `print()`, las comas **fuera** de las comillas separan lo que quieres mostrar; por defecto, aparece un espacio entre esas partes. Los dos puntos **dentro** de las comillas son parte del aviso o del mensaje.
- **Editor y terminal.** Escribe el código en el editor y guarda el archivo como `compra.py`. Ejecuta el archivo y responde en la terminal. La respuesta no se guarda en el código.

![La terminal recibe texto; int lo convierte en un entero y la multiplicación calcula el precio.](../assets/mapa-03.svg)

### ¿Por qué?

Porque escribir un 5 en la terminal no es lo mismo que guardar el número 5 en una variable. En el capítulo 02 viste que el texto puede repetirse con `*`; para calcular necesitas el número.

### ¿Para qué?

Para usar un dato que conoces al ejecutar el programa, no antes. Seguimos con cuadernos de cuatro pesos para que solo cambie cómo llega la cantidad.

### ¿Cómo?

1. **Recibe la respuesta.** La primera línea muestra el aviso y guarda en `respuesta` lo que escribiste. Por ejemplo, si tecleas 5, el valor guardado es el texto `"5"`.
2. **Convierte antes de multiplicar.** La segunda línea guarda el entero en `cantidad`. Deja un nombre para el texto y otro para el número; así puedes seguir qué valor cambia de tipo.
3. **Calcula y muestra.** Multiplica por 4, guarda el resultado y úsalo en `print()`. Antes de ejecutar, anota cuánto esperas para 5 y para 0.

~~~python
respuesta = input("Cuantos cuadernos llevas? ")
cantidad = int(respuesta)
total = cantidad * 4
print("Total:", total, "pesos")
~~~

Las llamadas también pueden anidarse: `int(input("Cantidad: "))` ejecuta primero la pregunta interior y entrega el texto a `int`. Ambas formas son válidas; separar variables ayuda a observar cada paso.

Guarda el archivo. En la carpeta de práctica, ejecuta `py compra.py` o `python compra.py` en Windows, según el comando que comprobaste en el capítulo 01. En Linux o macOS, `python3 compra.py`. <details><summary>Contrasta después de registrar tu predicción</summary>

Al responder 5 se ve:

~~~text
Cuantos cuadernos llevas? 5
Total: 20 pesos
~~~

Vuelve a ejecutar y responde 0: debe salir `Total: 0 pesos`. Si escribes `cinco` o `2.5`, `int()` no puede interpretar ese texto como entero y aparece `ValueError` en la última línea del error. Eso no se arregla cambiando la multiplicación. Prueba otra vez con un entero. Todavía no estamos validando letras o decimales dentro del programa.

</details>

### ¿Cuándo usarlo?

Cuando alguien debe aportar un número entero que vas a usar para contar o calcular. Si lo que pides es un nombre o un código como `007`, conserva el texto: convertirlo eliminaría sus ceros iniciales.

### Modifica y comprueba

En el ejemplo guiado cambia el precio fijo a siete. Escoge una cantidad y predice antes de responder en la terminal.

**Límite:** `int()` solo convierte textos compatibles con enteros. El capítulo 09 enseñará a capturar errores; no simules que las letras están validadas.

## Prácticas independientes

Trabaja en archivos de práctica nuevos, con datos ficticios. Antes de ejecutar, registra tu predicción; después anota lo observado y explica cualquier diferencia. No consultes la solución hasta haber intentado cada reto. Usa las instrucciones de ejecución de este capítulo y del capítulo 01.

### Fácil · Paquetes de lápices

Cada paquete trae seis lápices. Pregunta cuántos paquetes hay. Prueba con cuatro y cero.

**Entrega y aceptación:** Un archivo ejecutable; las salidas deben coincidir con las cuentas hechas antes de ejecutar. No edites el código entre entradas.

### Intermedia · Tarjetas para mesas

Pregunta cuántas mesas hay y cuántas tarjetas necesita cada una. Calcula el total. Prueba 3/4 y 5/2 (mesa/tarjetas).

**Entrega y aceptación:** Dos preguntas claras, dos conversiones y mensaje con resultado numérico; captura de ambos casos.

### Difícil · Informe de bolsas

El archivo siguiente da una salida inesperada al responder 5. Decide dónde ocurre el primer error y corrige el programa. Después prueba el texto `cinco` y registra qué problema sigue sin resolver, sin añadir herramientas nuevas.

~~~python
bolsas = input("Bolsas: ")
total = bolsas * 3
print("Objetos:", total)
~~~

**Entrega y aceptación:** Resultado numérico con 5, evidencia del comportamiento con texto no convertible y explicación breve de ambos casos; no ocultes el error.


[Abre pistas progresivas](../practicas/03-pistas.md) cuando lo necesites. [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md) solo después de intentar resolver. Los resultados y el código completo están separados.

### Autoevaluación y repaso

- Sin mirar, explica la regla aplicada, cómo la comprobaste y cuándo no sirve.
- Registra por cada reto tu nivel de ayuda: sin ayuda / una pista / varias pistas / consulté solución / repetí después de consultar. No es una nota, sino una evidencia para elegir qué reforzar.
- **24 h:** Pregunta cuántas cajas hay; cada caja contiene 7 lápices. Ensaya 2 y 0.
- **7 días:** Pregunta el número de mesas y personas por mesa; prueba 4 y 6, luego 2 y 3 sin editar el código. Explica por qué conviertes las dos entradas.
- **30 días:** Una app que dice «Total: 5555» con 4 entradas de 5 pesos necesita corregirse. Escribe instrucciones de lectura aún sin manejo de letras: prueba 4 y registra qué falla si escribes cuatro.

Los plazos son orientativos; cambia de contexto y revisa la solución solo después de probar.

**Validación 3.0 (27/12/2026):** 6 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente.

**Verificación:** ejemplo y solución ejecutados en Linux con Python 3.12.16 (6 casos, incluidos dos errores de conversión).

Fuentes: [Funciones integradas de Python](https://docs.python.org/3/library/functions.html#input) y [referencia de `int()`](https://docs.python.org/3/library/functions.html#int). Referencia de recorrido: *Python Notes for Professionals*, sección 1.7.

[← Capítulo 02](02-guarda-datos-y-calcula-un-resultado.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 04](04-toma-decisiones-con-if.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-a).
