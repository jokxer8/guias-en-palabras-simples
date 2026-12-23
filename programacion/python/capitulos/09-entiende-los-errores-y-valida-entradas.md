# 09 · Entiende los errores y valida entradas

[← Capítulo 08](08-lee-y-escribe-archivos-de-texto.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 10 · Lee una tabla CSV.

Imagina que tu programa de cuadernos pregunta cuántos vas a comprar. Si escribes «tres» en lugar de 3, no puede convertir ese texto en un entero. Si intentas recuperar una nota que todavía no existe, tampoco puede abrirla. Son problemas distintos y necesitan mensajes distintos. Hoy aprenderás a reconocerlos y a comunicar qué puede hacer la persona que usa el programa.

## Las piezas que vas a usar

- Una **excepción** es un problema que Python detecta durante la ejecución. Un error de sintaxis, como olvidar cerrar comillas, impide interpretar el programa; no se arregla encerrándolo en un bloque de excepciones.
- `try:` significa «intenta ejecutar las instrucciones de este bloque». Los dos puntos indican el comienzo del bloque. Las líneas de su interior llevan cuatro espacios de sangría.
- `except ValueError:` indica qué hacer si el intento produce una excepción de tipo `ValueError`: por ejemplo, cuando `int()` recibe texto que no representa un entero. El tipo es un nombre propio de Python y distingue mayúsculas.
- `except FileNotFoundError:` responde únicamente a la ausencia del archivo solicitado. Una excepción de otro tipo seguirá su curso; no debe tratarse como «archivo ausente».
- Repasa `input()` e `int()` del capítulo 03: la primera devuelve texto; la segunda intenta convertirlo en entero. Los paréntesis indican una llamada; el resultado de la llamada interior se entrega a la exterior. `=` guarda el resultado en una variable. `cantidad` es ese nombre: no una palabra reservada.
- `if cantidad < 0:` verifica si el número es menor que cero; `else:` corresponde al caso contrario. La sangría dentro del bloque `try` tiene un nivel adicional por cada bloque interno: ocho espacios debajo del `if` y del `else`. `*` multiplica y la coma de `print("Total:", cantidad * 25)` separa sus dos argumentos; imprime ambos con un espacio.
- En la nota reutilizaremos `with open(...)` del capítulo 08 para abrir y cerrar el archivo. Los tres puntos son aquí una abreviatura de la explicación, no código que debas escribir. `"r"` es lectura, `encoding="utf-8"` conserva acentos y `as archivo` da un nombre temporal a ese archivo. El punto en `archivo.read()` accede a su método de lectura. La coma separa opciones y el igual de `encoding` selecciona una opción por su nombre.

![Dos tipos de problemas, cada uno con un mensaje específico.](../assets/mapa-09.svg)

### ¿Por qué?

Una entrada inesperada no debería confundirse con un fallo de programación. Python indica el tipo de error y su ubicación; podemos aprovechar esa información.

### ¿Para qué?

Aceptar cantidades enteras no negativas y explicar por qué no se pudo obtener el dato o recuperar una nota sin ocultar problemas diferentes.

### ¿Cómo?

**Caso 1: valida una compra.** Primero intenta convertir el texto. Si la conversión falla, el cálculo no comienza. Si funciona, una decisión comprueba que la cantidad no sea negativa. Solamente entonces se calcula el total.

En una carpeta de práctica nueva, guarda `valida_compra.py` desde tu editor. En la terminal ubicada en esa carpeta ejecuta `py valida_compra.py` en Windows con el iniciador de Python, o `python3 valida_compra.py` en Linux/macOS, como aprendiste en el capítulo 01.

~~~python
try:
    cantidad = int(input("Cantidad de cuadernos: "))
    if cantidad < 0:
        print("La cantidad no puede ser negativa.")
    else:
        print("Total:", cantidad * 25)
except ValueError:
    print("Escribe un número entero.")
~~~

Escribe cada entrada en una ejecución diferente y pulsa Entrar:

| Entrada | Resultado después de la pregunta | Razón |
|---|---|---|
| 3 | Total: 75 | La conversión funciona y el número no es negativo. |
| 0 | Total: 0 | Cero es válido en esta compra. |
| -1 | La cantidad no puede ser negativa. | Es entero, pero incumple la regla del negocio. |
| tres | Escribe un número entero. | La conversión produce ValueError. |

No confundas la validación de una regla con una excepción. Un valor negativo se convierte correctamente en entero; somos nosotros quienes decidimos rechazarlo.

**Caso 2: recupera un archivo.** Deja `nota-practica.txt` ausente al inicio, en una carpeta donde no haya archivos reales. Guarda `recupera_nota.py` y ejecútalo desde esa carpeta.

~~~python
try:
    with open("nota-practica.txt", "r", encoding="utf-8") as archivo:
        contenido = archivo.read()
    print(contenido)
except FileNotFoundError:
    print("No encontré la nota en esta carpeta.")
~~~

Primero debe imprimir «No encontré la nota en esta carpeta.». Luego crea con el editor el archivo `nota-practica.txt`, escribe únicamente `Lápices: 4` y guárdalo como UTF-8. Repite el programa. Debes ver `Lápices: 4`.

Si aparece otro error, no cambies cualquier nombre por `except` sin especificar el tipo. Lee la última línea del diagnóstico y revisa la línea indicada. Si falta un paréntesis o los dos puntos, corrige la sintaxis. Si el sistema niega acceso al archivo, es un problema distinto de un archivo ausente; no lo conviertas en un mensaje falso ni cambies los permisos por improvisación.

### ¿Cuándo usarlo?

Cuando una operación pueda fallar por una situación previsible, como una conversión o un archivo de práctica ausente. Usa un bloque pequeño y responde al error concreto.

### Práctica

Una caja contiene 12 lápices. A diferencia de los cuadernos, se exige pedir al menos una caja. Diseña un programa que pregunte el número de cajas, calcule los lápices y distinga entrada no entera de cantidad cero o negativa. Predice los resultados de 2, 0 y «dos». La regla nueva es `<=`, que significa menor o igual; si el dato cumple esa condición respecto a cero debe rechazarse.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Verificación:** nueve comprobaciones de conversiones, reglas, nota con tilde y ausencia simulada en Linux con Python 3.12.16, usando entradas y archivos simulados en memoria. No certifica acceso a archivos reales ni ejecución en Windows/macOS.

Fuente: [Tutorial oficial de Python: errores y excepciones](https://docs.python.org/3/tutorial/errors.html#handling-exceptions).

[← Capítulo 08](08-lee-y-escribe-archivos-de-texto.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 10 · Lee una tabla CSV.
