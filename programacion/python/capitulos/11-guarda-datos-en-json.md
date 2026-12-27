# 11 · Guarda datos en JSON

[← Capítulo 10](10-lee-una-tabla-csv.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

En el capítulo anterior leíste una tabla. Pero no todos los datos encajan cómodamente en filas: un pedido contiene un producto, su cantidad y quizás más adelante una lista de artículos. Si quieres guardar esos datos y recuperarlos en otro momento, JSON permite representar listas y campos con nombre en un archivo de texto. Hoy crearás un archivo de pedidos de una papelería ficticia, lo leerás y distinguirás una lista sin pedidos de un documento que no se puede leer.

## Antes de avanzar

[Capítulo 07](07-organiza-datos-con-listas-y-diccionarios.md), [09](09-entiende-los-errores-y-valida-entradas.md), [10](10-lee-una-tabla-csv.md): ¿qué diferencia hay entre una lista y un diccionario? ¿Qué revisas antes de convertir una cadena? ¿Por qué un registro de forma válida puede contener un dato incorrecto?

Intenta responder sin mirar la solución. Si no puedes, vuelve a la referencia y practica otro ejemplo.

## Las piezas que vas a usar

- JSON (notación de objetos de JavaScript) es un formato de texto, no un programa. Puedes usarlo desde Python sin aprender JavaScript. Un objeto JSON se encierra en llaves y tiene pares de nombre y valor; corresponde a un diccionario de Python. Una lista JSON se encierra en corchetes. En ambos casos la coma separa elementos y los dos puntos separan nombre y valor. Los textos JSON usan comillas dobles; los números no necesitan comillas. No pongas coma después del último elemento del documento JSON.
- Recuperamos del [capítulo 07](07-organiza-datos-con-listas-y-diccionarios.md) las listas y los diccionarios. En Python `[{"producto": "Lápiz", "cantidad": 4}]` representa una lista con un solo diccionario. Las llaves delimitan un diccionario y los corchetes agrupan los elementos de la lista. Dentro del diccionario el nombre de cada campo es texto y su valor puede ser un número o texto.
- `import json` incorpora una herramienta de la biblioteca estándar, como hicimos con `csv`. `json.dump(pedidos, archivo, ensure_ascii=False, indent=2)` convierte la lista de Python en texto JSON y lo escribe en el archivo abierto. El punto selecciona la función `dump` dentro de `json`; las comas separan argumentos. `ensure_ascii=False` permite conservar visibles las letras como á y ñ, y `indent=2` organiza el texto con dos espacios de sangría por nivel. El igual dentro de los paréntesis asigna un valor a una opción nombrada, no a una variable externa. `False` es el valor lógico falso; aquí desactiva la obligación de representar esos caracteres con secuencias de escape.
- `with open(...)` vuelve a utilizar la apertura de archivos del capítulo 08. El modo nuevo `"x"` crea un archivo solo si no existe; así no sobrescribimos un archivo por accidente. El modo `"r"` abre únicamente para leer. `encoding="utf-8"` mantiene las letras acentuadas. `as archivo` nos da un nombre para manejar el archivo dentro del bloque; `with` lo cierra al salir. En la explicación, los tres puntos representan argumentos omitidos; no los escribas en el programa.
- `json.load(archivo)` hace el recorrido contrario: lee JSON y devuelve datos de Python. Guardamos ese resultado en la variable `datos` con `=`. Recuerda que `print("Pedidos:", len(datos))` muestra un texto y el número de elementos obtenido con `len`. La coma separa los dos argumentos que recibe `print`, no concatena cadenas.
- `isinstance(datos, list)` pregunta si los datos son una lista. `list` es el nombre del tipo de dato, sin comillas; `isinstance` devuelve verdadero o falso. El `if` usa ese resultado para decidir si podemos contar pedidos; `else` atiende otras estructuras, como un diccionario. Esta comprobación solo reconoce el tipo de lista, no valida los campos internos.
- `try` y `except` recuperan el capítulo 09. El primero delimita operaciones que pueden fallar; el segundo distingue el tipo de problema. `json.JSONDecodeError` es el error del módulo cuando el contenido no sigue la sintaxis JSON; `FileNotFoundError` indica un archivo ausente. Los dos puntos abren bloques y las líneas de cada bloque se desplazan cuatro espacios. El nombre con un punto indica que el error pertenece al módulo `json`.

- `isinstance(registro, dict)` comprueba si un elemento es un diccionario. `in` comprueba claves; `and` exige las dos condiciones, por eso primero se comprueba el tipo y después la existencia de la clave. Un archivo JSON válido no garantiza datos correctos. Usa documentos ficticios y modo `x` para crearlos sin reemplazar otros. `+= 1` incrementa un contador.

![Una lista de Python se convierte en un archivo JSON y se recupera con load; una lectura puede encontrar una lista vacía o texto inválido.](../assets/mapa-11.svg)

### ¿Por qué?

Si escribiéramos los pedidos como una frase, luego tendríamos que averiguar dónde termina el nombre y dónde empieza el número. JSON conserva la estructura: producto y cantidad se distinguen sin inventar un separador.

### ¿Para qué?

Guardar datos estructurados y recuperarlos sin perder su organización. No es una base de datos ni una contraseña protegida; cualquiera con acceso al archivo puede leerlo. Los ejemplos usan datos pequeños y ficticios.

### ¿Cómo?

**Paso 1. Guarda los pedidos.** Crea una carpeta nueva dedicada a esta práctica. En el editor, guarda el programa siguiente como `guarda_pedidos.py`. La lista contiene dos objetos de pedido. Anticipa cuántas entradas tendrá el documento antes de ejecutarlo.

~~~python
import json

pedidos = [{"producto": "Lápiz", "cantidad": 4},
           {"producto": "Regla", "cantidad": 2}]

with open("pedidos.json", "x", encoding="utf-8") as archivo:
    json.dump(pedidos, archivo, ensure_ascii=False, indent=2)
~~~

Desde la terminal situada en esa carpeta ejecuta `py guarda_pedidos.py` en Windows (si tienes el iniciador Python) o `python3 guarda_pedidos.py` en Linux o macOS. No verás texto en pantalla porque no usamos `print`; abre el nuevo archivo `pedidos.json` en el editor. El contenido esperado es:

<details><summary>Contrasta después de registrar tu predicción</summary>

~~~json
[
  {
    "producto": "Lápiz",
    "cantidad": 4
  },
  {
    "producto": "Regla",
    "cantidad": 2
  }
]
~~~

</details>

Si ejecutas de nuevo el programa en esa misma carpeta, `FileExistsError` indica que el archivo ya existe; conserva la copia y trabaja en otra carpeta si deseas crearlo de nuevo.

**Paso 2. Lee el documento.** En el editor, guarda otro archivo junto al primero: `lee_pedidos.py`. Ejecuta este segundo programa de la misma forma, cambiando el nombre del archivo en el comando. Primero recupera los datos. Luego, solo si son una lista, cuenta sus elementos.

~~~python
import json

try:
    with open("pedidos.json", "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)
    if isinstance(datos, list):
        print("Pedidos:", len(datos))
    else:
        print("Se esperaba una lista.")
except json.JSONDecodeError:
    print("El documento no es JSON válido.")
except FileNotFoundError:
    print("No encontré pedidos.json.")
~~~

<details><summary>Contrasta el resultado después de predecir</summary>

~~~text
Pedidos: 2
~~~

</details>

El número 2 cuenta pedidos, no unidades (las cantidades suman 6). Cambia exclusivamente el archivo de práctica: sustitúyelo por una lista vacía `[]`. El resultado es `Pedidos: 0`: no hay pedidos, pero el documento es válido. Ahora escribe solo `[` y vuelve a ejecutar: falta el corchete final, y se mostrará `El documento no es JSON válido.`. Prueba con `{}`: es JSON válido, pero no es la lista que esperamos. El mensaje será `Se esperaba una lista.`. Si renombras temporalmente el documento de práctica, obtendrás el aviso de archivo ausente. Estos casos son distintos; no debemos confundir un error con cero registros.

Otros errores de acceso o codificación pueden detener el programa: no hay una captura general que los oculte. Si el archivo no aparece, comprueba la carpeta de la terminal y su extensión.

### ¿Cuándo usarlo?

Al guardar pequeñas configuraciones sin secretos, preferencias o intercambiar datos conocidos con otra herramienta. No interpretes datos desconocidos como código; trabaja con documentos de tamaño limitado y valida los campos antes de usarlos para cálculos reales.

### Prácticas independientes

Realiza cada reto en una carpeta de práctica nueva. Antes de ejecutar, escribe tu predicción; guarda el código y una tabla con caso, predicción, salida observada y decisión. Las soluciones y pistas están aparte: no las abras hasta intentar resolver.

#### Fácil · Guarda un catálogo

Crea un documento nuevo `salas.json` que guarde dos salas (Norte: 6 sillas y Sur: 4) como lista de registros con campos nombre y sillas. Entrega código de creación y lectura, y número de registros.

**Criterio de aceptación:** Comprueba que el archivo conserva la estructura y no se sobrescribe al repetir.

#### Intermedia · Distingue documentos

Construye un lector de `inventario.json` que informe cuántos registros contiene si es una lista; distingue otro tipo, JSON inválido y archivo ausente. Ensaya `[1,2]`, `[]`, `{}`, `[` y sin archivo.

**Criterio de aceptación:** Entrega tabla con los cinco casos, no tratarás un documento incorrecto como cero inventario.

#### Difícil · Valida la estructura de un informe

Una tienda recibe un JSON con `[{"producto":"A"},{"cantidad":3},"texto",{"producto":"B"}]` (JSON utiliza comillas dobles). El cliente solo quiere contar registros que sean diccionarios con la clave producto, no validar precios ni cantidades todavía. Rechaza documentos que no sean listas o no se puedan leer.

**Criterio de aceptación:** Entrega un código de lectura, contadores y casos lista inicial, vacía, objeto e incompleto; explica qué no verifica el informe.

[Pistas progresivas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

### Comprueba tu aprendizaje

¿Puedes explicar la regla, anticipar una salida, modificar un dato, corregir un error y justificar por qué el resultado cumple el encargo? Registra si lo resolviste sin ayuda, con una pista conceptual, varias pistas, solución o después de repetir. Si no coincide, observa el síntoma, formula dos causas posibles, revisa la línea o dato correspondiente, cambia una cosa y prueba de nuevo. Si necesitas copiar el procedimiento, vuelve a practicar con otros datos.

**Repaso posterior:**

- **24 h:** Guarda una lista de dos diccionarios: P1 cantidad 2 y P2 cantidad 4; reabre con load.
- **7 días:** Prepara [] y {"producto":"P1"} en dos JSON ficticios; distingue lista válida vacía y tipo incorrecto, además de un archivo roto con {.
- **30 días:** Un informe de biblioteca exige lista de objetos con campo codigo. Ensaya [{"codigo":"R1"}, {}, "R2"] y []; genera resumen de registros estructuralmente válidos sin alterar las entradas.

**Validación 3.0 (27/12/2026):** 12 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente. Se conserva la comprobación histórica separada.

**Verificación:** 16 comprobaciones satisfactorias con Python 3.12.16 en Linux, usando archivos simulados en memoria (ejemplo y práctica, UTF-8, modo x, lista vacía, JSON inválido, objeto y errores de archivo). No se verificó la escritura física ni Windows/macOS.

Fuente: [Biblioteca estándar de Python: módulo JSON](https://docs.python.org/3/library/json.html).

[← Capítulo 10](10-lee-una-tabla-csv.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 12](12-separa-un-programa-en-modulos.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-c).
