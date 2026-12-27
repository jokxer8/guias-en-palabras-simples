# 15 · Construye un verificador de archivos sencillo

[← Capítulo 14](14-comprueba-las-reglas-con-pruebas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Imagina que una persona registra asistentes a una actividad en un archivo de texto. Antes de entregar la lista, necesitas saber cuántas líneas contienen un nombre y cuántas están vacías. Si el archivo no se puede leer, no quieres confundir ese error con una lista sin nombres. Hoy construirás una herramienta pequeña que resume la revisión y comunica si terminó correctamente, sin modificar el archivo original.

**Antes de empezar:** Capítulos 08, 09, 12 y 14: explica cómo abrir un texto sin modificarlo, reconocer una excepción y separar una función de su llamada principal. ¿Qué devuelve una función con dos resultados? ¿Qué diferencia hay entre un archivo sin filas y uno que no puedes abrir?

## Las piezas que vas a usar

- Una regla de validación decide qué dato se acepta. Aquí basta con que la línea tenga al menos un carácter distinto de espacios. No estamos comprobando identidades ni duplicados.
- Recupera las funciones del [capítulo 06](06-divide-el-trabajo-en-funciones.md): `def contar(lineas):` recibe un grupo de líneas; el signo `:` abre un bloque, la sangría de cuatro espacios lo delimita y `return` devuelve valores. Una coma separa dos valores en `return validas, invalidas`: Python los agrupa en una tupla (una secuencia ordenada de valores que puede contener repetidos). En `validas, invalidas = contar(archivo)`, el orden permite guardar cada valor en su variable correspondiente.
- `for linea in lineas:` toma una línea por cada vuelta. `linea.strip()` devuelve el texto sin espacios ni saltos de línea al principio o al final. El punto llama al método asociado al texto, los paréntesis vacíos indican que no le pasamos argumentos.
- `if nombre:` comprueba si el texto no está vacío. `else:` se ejecuta si está vacío. `+= 1` incrementa un contador: equivale a escribir `validas = validas + 1`.
- Recupera `with open("asistentes.txt", "r", encoding="utf-8") as archivo:` del [capítulo 08](08-lee-y-escribe-archivos-de-texto.md). El primer argumento es el nombre relativo a la carpeta desde la que ejecutas; `"r"` abre en lectura y `encoding="utf-8"` indica cómo interpretar caracteres. Las comillas delimitan texto, las comas separan argumentos, `as` da nombre al archivo abierto y `with` garantiza que se cierre al salir. El archivo se puede recorrer línea por línea.
- `try:` y `except` retoman el [capítulo 09](09-entiende-los-errores-y-valida-entradas.md). `except (OSError, UnicodeError):` agrupa dos tipos de error en una tupla, separados por coma: uno relacionado con el sistema de archivos (ausencia, permisos, lectura) y otro con caracteres que el intérprete no puede decodificar. El verificador detiene la revisión sin inventar totales.
- `print("Válidas:", validas)` muestra texto y un número separados automáticamente por un espacio. La coma separa argumentos, no concatena ni suma. La comparación `==` pregunta si dos valores son iguales; `>` significa mayor que. `or` significa «o»: una condición verdadera basta para tomar esa decisión.
- `import sys` carga un módulo incluido en Python. `if __name__ == "__main__":` es la comprobación del [capítulo 12](12-separa-un-programa-en-modulos.md) que evita ejecutar el programa principal cuando otro archivo lo importa. Los dos guiones bajos a cada lado forman parte de estos nombres especiales.
- `sys.exit(principal())` ejecuta primero `principal()`, recoge el entero que devuelve y termina el proceso con ese estado. El estado de salida es un número que recibe la terminal, no una segunda impresión. Por convención, cero indica éxito y un valor distinto de cero indica un problema. Para este programa elegimos: 0 = lista útil sin líneas vacías; 1 = lista vacía o con líneas inválidas; 2 = no se pudo leer.
- Después de ejecutar el programa, `echo` imprime texto o valores; `echo $?` en Bash muestra el estado del comando anterior: `$?` es una variable especial. En PowerShell usa `$LASTEXITCODE`, que guarda el código del último programa externo. Escribe la consulta inmediatamente después del programa, en la misma terminal.

![Una revisión separa archivo legible y error de lectura; si es legible cuenta las líneas y devuelve 0 o 1 según las reglas.](../assets/mapa-15.svg)

### ¿Por qué?

Porque ver un número o mensaje no basta cuando otro programa necesita decidir si la revisión pasó. Separar datos válidos, incidencia de calidad y error de lectura evita tomar decisiones con resultados engañosos.

### ¿Para qué?

Para revisar un archivo pequeño, contar líneas con contenido y entregar un estado que más adelante podemos consultar en pruebas o automatizaciones.

### ¿Cómo?

**Paso 1.** En una carpeta de práctica nueva, crea con tu editor `asistentes.txt`. Escribe Ana en la primera línea, deja la segunda vacía y escribe Luis en la tercera. Guarda como UTF-8. Predice los dos totales antes de escribir código: ¿cuántas líneas contienen nombres? ¿Cuántas no?

~~~text
Ana

Luis
~~~

**Paso 2.** Empieza la función `contar` en un archivo nuevo `verificador.py`. Inicializa dos variables en cero. La función recibe un grupo de líneas, limpia cada texto y suma exactamente un contador según el resultado. Los dos contadores se devuelven al final del recorrido, no dentro de cada vuelta.

**Paso 3.** Añade la función principal: si no se puede leer, muestra un diagnóstico y devuelve 2. Si puede leerlo, imprime los totales y aplica la regla de aprobación. El bloque final comunica el estado al sistema.

~~~python
import sys

def contar(lineas):
    validas = 0
    invalidas = 0
    for linea in lineas:
        nombre = linea.strip()
        if nombre:
            validas += 1
        else:
            invalidas += 1
    return validas, invalidas

def principal():
    try:
        with open("asistentes.txt", "r", encoding="utf-8") as archivo:
            validas, invalidas = contar(archivo)
    except (OSError, UnicodeError):
        print("No pude leer el archivo.")
        return 2
    print("Válidas:", validas)
    print("Inválidas:", invalidas)
    if validas == 0 or invalidas > 0:
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(principal())
~~~

**Paso 4.** En la terminal de esa carpeta, ejecuta `python3 -B verificador.py` en Linux/macOS o `py -B verificador.py` en Windows con el iniciador configurado. La opción `-B` del capítulo 14 evita crear archivos de código compilado de Python. Si usas el entorno virtual del capítulo 13, sustituye el comando del intérprete por su ruta. Verás:

<details><summary>Contrasta después de registrar tu predicción</summary>

~~~text
Válidas: 2
Inválidas: 1
~~~

</details>

Consulta el estado en la misma terminal, inmediatamente después de la ejecución: `echo $?` en Bash (1) o `$LASTEXITCODE` en PowerShell (1).

**Paso 5.** Quita solo la línea vacía, guarda el archivo, predice el estado y ejecuta nuevamente. Debes obtener dos líneas válidas, cero inválidas y estado 0. Una nueva línea al final de Luis no cuenta por sí sola como línea en blanco; una segunda línea vacía sí. Ahora renombra el archivo de práctica a `asistentes-copia.txt` y vuelve a ejecutar: el texto «No pude leer el archivo.» y estado 2 indican una incidencia de lectura. Restaura el nombre. No borres ningún archivo real.

Si ves un mensaje de que Python no encuentra el programa, revisa que la terminal esté en la carpeta correcta. Si el programa informa que no puede leer el archivo, comprueba el nombre exacto, los permisos y la codificación; no intentes cambiar permisos globales ni reemplazar el archivo para ocultar el problema.

### ¿Cuándo usarlo?

Al revisar listas de trabajo pequeñas y ficticias antes de consumirlas en otro proceso. Un archivo legible no garantiza que sus nombres sean correctos, ni que no existan repetidos. Para eso harían falta otras reglas y pruebas.

### Prácticas independientes

Trabaja en carpetas de prueba y registra tu predicción antes de ejecutar. Los casos no requieren instalaciones nuevas ni datos reales.

**Fácil · Registro de asistencia.** Un grupo te entrega dos archivos ficticios: uno con tres líneas no vacías (Ana, Luz, Joel, una por línea) y otro con una línea de tres espacios. Aplica el verificador del laboratorio y, sin cambiarlo, anticipa contadores y estado. Entrega tus dos archivos y tabla de resultados; se acepta si registras el estado inmediatamente y ambas copias conservan sus contenidos.

**Intermedia · Reglas de inventario.** Crea otra carpeta de ejemplo y verifica una lista de etiquetas de inventario. Esta vez una etiqueta válida debe tener exactamente cuatro caracteres después de quitar los espacios de los extremos. `len(nombre)` devuelve la cantidad de caracteres; `len(nombre) == 4` compara ese número con cuatro. Usa `etiquetas.txt` como entrada y cambia el diagnóstico para identificar la lista. Antes de ejecutar, prepara cuatro casos: dos etiquetas válidas, una demasiado corta, espacios solos y una demasiado larga. Explica cuál es el estado de una lista vacía y de un archivo inexistente.

Entrega archivo fuente, casos sintéticos y estados. Se acepta si compruebas longitud exacta, los estados 0, 1 y 2 y conservas los datos sin cambios.

**Difícil · Revisión de incidencias.** Una persona informa que el verificador de etiquetas no devuelve un informe útil; no sabes si la entrada no cumple la regla o si no es legible. Diseña una tabla de cuatro casos (válidas, inválidas, vacío, falta de archivo) con contenido válido AB12 y ZX90 en líneas separadas, inválido A12, vacío sin bytes, y ausencia de etiquetas.txt, ejecuta tu solución intermedia y propone comprobaciones para distinguir ambas causas. No borres archivos ajenos ni cambies permisos. Entrega predicciones, salidas, estados y causa razonada; se acepta si no confundes un problema de calidad con una imposibilidad de lectura y no se alteran originales.

**Autoevaluación:** indica si resolviste sin ayuda, con una pista, con varias, consultando solución o después de repetir. Explica qué regla te costó y a qué aprendizaje volverás.

**Repaso posterior:**

- **24 h:** En una carpeta nueva prepara un archivo con Ana, Joel y espacios en líneas separadas; compara conteos y estado.
- **7 días:** Para etiquetas válidas de cuatro caracteres, prueba AB12, CD34, A12, espacios solos y ABCDE en un archivo de práctica.
- **30 días:** Recibes dos diagnósticos ficticios «estado 1 con inválidas» y «estado 2 sin conteos». Construye uno con A12 y otro sin etiquetas.txt; distingue los casos y conserva el contenido.

[Pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Verificación de ejemplos y práctica original:** Python 3.12.16 en Linux: ocho escenarios de la lógica del ejemplo mediante archivos en memoria y errores de lectura simulados; ocho aprobados. Además, siete ejecuciones como procesos independientes con lectura simulada comprobaron estados y mensajes del ejemplo y de la práctica. Se verificaron además nueve procesos desde archivos físicos en carpetas temporales (cinco del ejemplo, cuatro de la práctica), con los estados 0, 1 y 2 y la salida esperada, incluyendo UTF-8 inválido y archivo ausente. Windows/macOS pendientes.

**Comprobación adicional 3.0:** ocho procesos físicos (asistencia, etiquetas, espacios, vacío, archivo ausente y UTF-8 inválido); estados, mensajes y bytes de entrada comprobados. Validación pedagógica pendiente.

**Reproduce:** [Verificador de las prácticas 13–18](../../../herramientas/verificar_python_13_18.py).

Fuentes: [Archivos y lectura](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files) · [Excepciones](https://docs.python.org/3/library/exceptions.html) · [Estado de salida](https://docs.python.org/3/library/sys.html#sys.exit).

[← Capítulo 14](14-comprueba-las-reglas-con-pruebas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 16](16-practicas-faciles.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-d).
