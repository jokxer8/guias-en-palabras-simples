# 09 · Entiende los errores y valida entradas

[← Capítulo 08](08-lee-y-escribe-archivos-de-texto.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 10 →](10-lee-una-tabla-csv.md)

Imagina que tu programa de cuadernos pregunta cuántos vas a comprar. Si escribes «tres» en lugar de 3, no puede convertir ese texto en un entero. Si intentas recuperar una nota que todavía no existe, tampoco puede abrirla. Son problemas distintos y necesitan mensajes distintos. Hoy aprenderás a reconocerlos y a comunicar qué puede hacer la persona que usa el programa.

## Antes de avanzar

[Capítulo 03](03-pide-un-dato-y-conviertelo.md), [04](04-toma-decisiones-con-if.md) y [08](08-lee-y-escribe-archivos-de-texto.md): ¿Qué devuelve `input()`? ¿Qué diferencia una cantidad negativa de un texto que no representa un entero? ¿Dónde busca Python un archivo relativo?

Intenta responder sin mirar la solución. Si no puedes, vuelve a la referencia y practica otro ejemplo.

## Las piezas que vas a usar

- Una **excepción** es un problema que Python detecta durante la ejecución. Un error de sintaxis, como olvidar cerrar comillas, impide interpretar el programa; no se arregla encerrándolo en un bloque de excepciones.
- `try:` significa «intenta ejecutar las instrucciones de este bloque». Los dos puntos indican el comienzo del bloque. Las líneas de su interior llevan cuatro espacios de sangría.
- `except ValueError:` indica qué hacer si el intento produce una excepción de tipo `ValueError`: por ejemplo, cuando `int()` recibe texto que no representa un entero. El tipo es un nombre propio de Python y distingue mayúsculas.
- `except FileNotFoundError:` responde únicamente a la ausencia del archivo solicitado. Una excepción de otro tipo seguirá su curso; no debe tratarse como «archivo ausente».
- Repasa `input()` e `int()` del capítulo 03: la primera devuelve texto; la segunda intenta convertirlo en entero. Los paréntesis indican una llamada; el resultado de la llamada interior se entrega a la exterior. `=` guarda el resultado en una variable. `cantidad` es ese nombre: no una palabra reservada.
- `if cantidad < 0:` verifica si el número es menor que cero; `else:` corresponde al caso contrario. La sangría dentro del bloque `try` tiene un nivel adicional por cada bloque interno: ocho espacios debajo del `if` y del `else`. `*` multiplica y la coma de `print("Total:", cantidad * 25)` separa sus dos argumentos; imprime ambos con un espacio.
- En la nota reutilizaremos `with open(...)` del capítulo 08 para abrir y cerrar el archivo. Los tres puntos son aquí una abreviatura de la explicación, no código que debas escribir. `"r"` es lectura, `encoding="utf-8"` conserva acentos y `as archivo` da un nombre temporal a ese archivo. El punto en `archivo.read()` accede a su método de lectura. La coma separa opciones y el igual de `encoding` selecciona una opción por su nombre.

- `<=` significa menor o igual; `>` significa mayor. Una función de validación puede devolver `True` (válido) o `False` (inválido) además de mostrar un aviso concreto. Delimita el bloque `try` a aquello que esperas que falle; nunca uses excepciones generales para esconder errores. `>=` significa mayor o igual y `and` exige que ambas condiciones sean verdaderas.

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

Antes de ejecutar, anota tu predicción para 3, 0, -1 y «tres». Después escribe cada entrada en una ejecución diferente y pulsa Entrar. Consulta la tabla de rectificación del ejemplo guiado solo al terminar:

<details><summary>Contrasta después de registrar tu predicción</summary>

| Entrada | Resultado después de la pregunta | Razón |
|---|---|---|
| 3 | Total: 75 | La conversión funciona y el número no es negativo. |
| 0 | Total: 0 | Cero es válido en esta compra. |
| -1 | La cantidad no puede ser negativa. | Es entero, pero incumple la regla del negocio. |
| tres | Escribe un número entero. | La conversión produce ValueError. |

</details>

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

Predice qué ocurre si el archivo falta y ejecuta. Luego crea con el editor el archivo `nota-practica.txt`, escribe únicamente `Lápices: 4` y guárdalo como UTF-8. Predice de nuevo y repite el programa.

<details><summary>Contrasta ambos casos</summary>

Primero debe imprimir «No encontré la nota en esta carpeta.»; después, `Lápices: 4`.

</details>

Si aparece otro error, no cambies cualquier nombre por `except` sin especificar el tipo. Lee la última línea del diagnóstico y revisa la línea indicada. Si falta un paréntesis o los dos puntos, corrige la sintaxis. Si el sistema niega acceso al archivo, es un problema distinto de un archivo ausente; no lo conviertas en un mensaje falso ni cambies los permisos por improvisación.

### ¿Cuándo usarlo?

Cuando una operación pueda fallar por una situación previsible, como una conversión o un archivo de práctica ausente. Usa un bloque pequeño y responde al error concreto.

### Prácticas independientes

Realiza cada reto en una carpeta de práctica nueva. Antes de ejecutar, escribe tu predicción; guarda el código y una tabla con caso, predicción, salida observada y decisión. Las soluciones y pistas están aparte: no las abras hasta intentar resolver.

#### Fácil · Recibe una cantidad

Una mesa requiere al menos una caja de 12 lápices. Pide la cantidad y muestra el total si es válida; distingue un texto no convertible y un entero que incumple la regla.

**Criterio de aceptación:** Prueba 2, 0, -1 y «dos». Entrega mensajes registrados por caso sin que el programa falle por entradas previsibles.

#### Intermedia · Recupera un pedido

En una carpeta vacía prepara `pedido.txt` con una cantidad como texto. Tu programa debe leer el archivo y mostrar el doble solo cuando sea entero no negativo; atiende un archivo ausente y un contenido inválido con mensajes diferentes.

**Criterio de aceptación:** Ensaya archivo ausente, contenido `3`, `-1` y `tres`; entrega el programa, las cuatro salidas y la explicación de qué validación corresponde a cada caso.

#### Difícil · Diagnostica una regla

Una oficina ficticia exige entre 1 y 5 solicitudes por persona. El programa anterior de un compañero aceptaba 0 y 6, y no mostraba un mensaje útil con texto. No conocemos su implementación. Diseña una función que convierta, acepte solo el intervalo y devuelva un estado lógico, y un programa que muestre el resultado. No modifiques archivos ajenos.

**Criterio de aceptación:** Entrega código, una tabla para 1, 5, 0, 6 y «uno», y explica cómo distingues fallo de conversión de incumplimiento. Compara con el requisito antes de cambiar nada.

[Pistas progresivas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

### Comprueba tu aprendizaje

¿Puedes explicar la regla, anticipar una salida, modificar un dato, corregir un error y justificar por qué el resultado cumple el encargo? Registra si lo resolviste sin ayuda, con una pista conceptual, varias pistas, solución o después de repetir. Si no coincide, observa el síntoma, formula dos causas posibles, revisa la línea o dato correspondiente, cambia una cosa y prueba de nuevo. Si necesitas copiar el procedimiento, vuelve a practicar con otros datos.

**Repaso acumulativo (propuesta):** En 24 h vuelve a distinguir conversión y regla con una entrada propia. En 7 días combina un archivo de texto con una cantidad válida y otra inválida. En 30 días recibe un caso nuevo y registra hipótesis, prueba y corrección.

**Validación 3.0 (27/12/2026):** 13 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente. Se conserva la comprobación histórica separada.

**Verificación:** nueve comprobaciones de conversiones, reglas, nota con tilde y ausencia simulada en Linux con Python 3.12.16, usando entradas y archivos simulados en memoria. No certifica acceso a archivos reales ni ejecución en Windows/macOS.

Fuente: [Tutorial oficial de Python: errores y excepciones](https://docs.python.org/3/tutorial/errors.html#handling-exceptions).

[← Capítulo 08](08-lee-y-escribe-archivos-de-texto.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 10 →](10-lee-una-tabla-csv.md)
