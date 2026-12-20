# 03 · Pide un dato y conviértelo

[← Capítulo 02](02-guarda-datos-y-calcula-un-resultado.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

En el capítulo anterior escribiste `cantidad = 3` dentro del archivo. Si otra persona llega con cinco cuadernos, tendría que editar el código. Hoy no: el programa le hará una pregunta y tú podrás probar distintas respuestas sin cambiar el archivo.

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

Guarda el archivo. En la carpeta de práctica, ejecuta `py compra.py` o `python compra.py` en Windows, según el comando que comprobaste en el capítulo 01. En Linux o macOS, `python3 compra.py`. Al responder 5 se ve:

~~~text
Cuantos cuadernos llevas? 5
Total: 20 pesos
~~~

Vuelve a ejecutar y responde 0: debe salir `Total: 0 pesos`. Si escribes `cinco` o `2.5`, `int()` no puede interpretar ese texto como entero y aparece `ValueError` en la última línea del error. Eso no se arregla cambiando la multiplicación. Prueba otra vez con un entero. Todavía no estamos validando letras o decimales dentro del programa.

### ¿Cuándo usarlo?

Cuando alguien debe aportar un número entero que vas a usar para contar o calcular. Si lo que pides es un nombre o un código como `007`, conserva el texto: convertirlo eliminaría sus ceros iniciales.

### Práctica

Cada paquete de lápices trae 6 unidades. Escribe otro programa que pregunte **cuántos paquetes** hay y muestre **cuántos lápices** hay en total. Elige nombres para los datos. Calcula a mano las salidas para 4 y 0 paquetes antes de ejecutar.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Verificación:** ejemplo y solución ejecutados en Linux con Python 3.12.16 (6 casos, incluidos dos errores de conversión).

Fuentes: [Funciones integradas de Python](https://docs.python.org/3/library/functions.html#input) y [referencia de `int()`](https://docs.python.org/3/library/functions.html#int). Referencia de recorrido: *Python Notes for Professionals*, sección 1.7.

[← Capítulo 02](02-guarda-datos-y-calcula-un-resultado.md) · [Siguiente: 04 · Toma decisiones con if](04-toma-decisiones-con-if.md)
