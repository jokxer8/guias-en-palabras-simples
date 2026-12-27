# 18 · Prácticas avanzadas

[← Capítulo 17](17-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Catálogo](../../../README.md)

Has llegado al último capítulo del recorrido. Vas a construir un verificador de inventario de aula que revisa una tabla ficticia de materiales y entrega un informe de sus resultados. No basta con contar filas: debes demostrar que el programa reconoce datos válidos e inválidos, distingue un archivo ilegible y entrega siempre el mismo resultado si recibe los mismos datos. El archivo original permanecerá intacto.

**Antes de empezar:** Capítulos 07, 08, 10, 11, 12, 14, 15 y 17: sin mirar el código, explica qué distingue CSV de JSON; qué comprueba una función de prueba; y cómo separar una fila mal formada de un archivo ilegible. Si necesitas volver a practicar, consulta los capítulos enlazados abajo.

## Las piezas que vas a usar

- Recupera [lectura CSV](10-lee-una-tabla-csv.md) y [JSON](11-guarda-datos-en-json.md). `import csv`, `import json` e `import sys` cargan módulos incluidos en Python. `csv.reader(archivo, strict=True)` devuelve un lector que separa los campos respetando las comillas; `strict=True` solicita que informe de ciertos errores de formato CSV, pero no verifica tus reglas de negocio. `next(lector, None)` obtiene el primer registro o `None` (ausencia de valor) si no hay registros. `["codigo", "cantidad"]` es una lista de encabezados; `!=` compara si dos valores son distintos.
- Usa `for fila in lector:` para recorrer los registros y `len(fila)` para contar sus campos. Los corchetes en `fila[0]` o `fila[1]` seleccionan elementos por su posición, comenzando en cero. Comprueba la longitud antes de acceder. La numeración del informe comienza en 2, porque el encabezado es el registro 1; aumenta un contador en cada vuelta. Es un número de registro CSV, no necesariamente de línea física cuando hay campos con saltos.
- Funciones, variables, contadores, `if`, `elif`, `else`, `try`, `except ValueError` y `continue` se recuperan de los capítulos 06, 09 y 17. `int()` convierte texto entero; `<=` rechaza cero y negativos. `not codigo` es verdadero si el texto está vacío; `codigo in codigos` busca un valor en una lista. `codigos.append(codigo)` añade un código al final; no lo añadas hasta aceptar completamente el registro.
- `errores.append({"registro": numero, "motivo": "cantidad"})` guarda un diccionario dentro de una lista; las llaves delimitan el diccionario, los dos puntos separan cada clave del valor y las comas separan pares. `return` devuelve el informe al final de la revisión. No incluyas valores del documento original en el informe, solo contadores, posiciones y motivos.
- `raise ValueError("encabezado")` crea un error de manera deliberada: el archivo no cumple el contrato de encabezados. `except (OSError, UnicodeError, csv.Error, ValueError):` reúne los tipos de error de acceso, decodificación, análisis CSV y encabezado. `csv.Error` es el tipo de excepción definido por el módulo CSV.
- `with open("inventario.csv", "r", encoding="utf-8", newline="") as archivo:` abre en lectura con UTF-8; `newline=""` deja al lector CSV interpretar los finales de línea. Los argumentos con `nombre=valor` dentro de una llamada configuran una opción; no son una variable nueva en tu código. `json.dumps(informe, ensure_ascii=False, indent=2)` devuelve el informe en formato JSON legible, conservando caracteres y usando dos espacios de indentación. `False` significa falso. Imprime ese texto; no escribas encima del CSV.
- `if __name__ == "__main__":` y `sys.exit(principal())` protegen la ejecución al importar y comunican el estado de salida del [capítulo 15](15-construye-un-verificador-de-archivos-sencillo.md). `or` significa que al menos una condición es verdadera; `>` significa mayor que. Estado 0: hay registros y todos válidos. Estado 1: hay al menos un rechazo o no hay datos debajo del encabezado. Estado 2: no se pudo revisar el archivo.
- Para comprobar la regla sin abrir archivos reales, recupera [unittest](14-comprueba-las-reglas-con-pruebas.md). `from io import StringIO` importa una herramienta que convierte texto en un archivo de texto en memoria. `from verificador import revisar` trae la función de tu propio archivo. `class Pruebas(unittest.TestCase):` crea un grupo de pruebas; `def test_nombre(self):` define una prueba y `self.assertEqual(obtenido, esperado)` compara valores. `self.assertRaises(ValueError, revisar, archivo)` comprueba que llamar a la función `revisar` con `archivo` provoca el error esperado; por eso se pasa el nombre de la función sin paréntesis. `echo $?` muestra el estado de la última orden en Bash; `$LASTEXITCODE` es la variable de PowerShell para el último programa externo. Las comillas simples y dobles delimitan texto: si usas simples en el exterior, una doble puede formar parte del contenido. Dentro de texto entre comillas, `\n` representa un salto de línea.

![El verificador lee el CSV, comprueba contrato y filas, y presenta un informe con estado.](../assets/mapa-18.svg)

### ¿Por qué?

Porque una lista que parece correcta puede tener códigos repetidos, filas incompletas o cantidades incorrectas. También necesitamos detectar cuándo un error de lectura impide calcular un resultado fiable.

### ¿Para qué?

Para practicar una revisión reproducible: mismos datos, mismas reglas, mismo informe. Es una base para controles de calidad de datos, no una herramienta de producción ni una garantía de que todos los campos tienen sentido en cualquier inventario.

### ¿Cómo?

**Paso 1.** Crea una carpeta nueva de práctica. Con un editor, guarda `inventario.csv` como texto UTF-8:

~~~csv
codigo,cantidad
A01,3
B02,5
A01,8
C03,cero
,2
D04,0
E05
~~~

**Paso 2.** Antes de escribir código, clasifica los siete registros de datos. Una fila aceptada tiene exactamente dos campos, código no vacío después de limpiar extremos, cantidad entera mayor que cero y código no utilizado antes en un registro aceptado. La comparación del código distingue mayúsculas de minúsculas; no impongas otras reglas. Si una fila falla en distintas reglas, informa solo el primer motivo, en este orden: estructura, código, cantidad, duplicado. Revisa todos los registros legibles.

**Paso 3.** En `verificador.py`, construye una función `revisar(archivo)` que valide el encabezado exacto y devuelva un diccionario con las claves `validas`, `invalidas`, `total`, `errores`. Cada error incluye posición de registro y motivo. Si el encabezado o el análisis CSV falla, no devuelvas un informe parcial. Para este ejemplo predice el informe:

| Registro | Mi decisión y motivo | Resultado observado |
|---|---|---|
| 2 | | |
| 3 | | |
| 4 | | |
| 5 | | |
| 6 | | |
| 7 | | |
| 8 | | |

Anota también tus predicciones de válidas, inválidas, total y estado; compara con la solución solo después.

La función principal abre el archivo, llama a la función, muestra el JSON y devuelve el estado correspondiente. Si ocurre una excepción de lectura o formato, imprime solo `{"error": "No pude verificar el CSV"}` (puede ocupar varias líneas) y devuelve 2. La indentación de JSON no altera sus datos.

**Paso 4.** Ejecuta `python3 -B verificador.py` en Linux/macOS o `py -B verificador.py` en Windows con iniciador configurado. La opción `-B` evita crear archivos de código compilado. En la misma terminal consulta inmediatamente `echo $?` en Bash o `$LASTEXITCODE` en PowerShell. Compara el informe y estado con tu predicción, sin abrir aún la solución.

**Paso 5.** Crea `test_verificador.py` con cuatro pruebas de la función (filas válidas, repetición, cantidades inválidas y encabezado incorrecto). Utiliza datos pequeños en memoria para que las pruebas no dependan de tu CSV físico. Ejecuta `python3 -B -m unittest -v` o `py -B -m unittest -v`: `-m` ejecuta un módulo como programa y `-v` muestra detalles de cada prueba. Un caso adicional puede comprobar la excepción de CSV mal formado. No avances hasta distinguir un resultado fallido de una prueba que no llegó a ejecutarse.

### ¿Cuándo usarlo?

Cuando quieras verificar lotes de datos pequeños antes de procesarlos, conservar el origen sin cambios y registrar las reglas utilizadas. Para archivos enormes se necesitarían límites, estrategias de memoria y pruebas de rendimiento específicas.

### Práctica

**Fácil · Analiza el contrato.** Para el CSV de ejemplo, identifica encabezado y los campos; entrega la clasificación de siete registros de la tabla previa y explica la regla de prioridad. Se acepta si la decisión de cada registro coincide con las reglas y el original permanece intacto.

**Intermedia · Implementa y prueba.** Resuelve el proyecto completo con la lista anterior y, sin modificar el código, prepara estos datos de ensayo. Escribe tu predicción del informe y del estado para cada uno, y compara después.

| Caso | Mi predicción (válidas, inválidas, total, estado) | Resultado obtenido | Explicación |
|---|---|---|---|
| Ejemplo mixto | | | |
| Encabezado y filas A01,3 / B02,5 | | | |
| Encabezado sin filas | | | |
| Archivo vacío | | | |
| Encabezado `id,cantidad` | | | |
| Archivo ausente | | | |
| Encabezado correcto y comillas sin cerrar | | | |

Entrega el archivo fuente, las entradas de prueba ficticias, el informe observado de cada caso y las pruebas con resultado. Se acepta si distingues los errores de lectura de los rechazos de filas, comparas cada informe y las pruebas pasan.

**Difícil · Entrega reproducible.** Vuelve a ejecutar el caso mixto sin cambiar el archivo: el contenido del JSON y el estado deben coincidir. Comprueba que el CSV original no cambió: antes de la ejecución guarda una copia de práctica y compara su contenido con el original después. Añade un caso tuyo, por ejemplo un código que aparece primero con cantidad inválida y después con cantidad válida; explica cuál debe contar y por qué.


**Criterio de cierre:** entrega la evidencia de repetibilidad (dos informes y estados iguales), copia del CSV intacta y caso adicional con explicación de la decisión. Si discrepa, registra el síntoma, hipótesis y prueba antes de cambiar una regla.

**Autoevaluación:** marca sin ayuda, con una pista, con varias, tras consultar solución o tras repetir. Explica una decisión y registra qué reforzar.

**Repaso posterior:**

- **24 h:** Predice validación y estado para un CSV con encabezado codigo,cantidad sin filas.
- **7 días:** En un inventario ficticio de códigos únicos prepara A,3; A,2; B,0; C; D,4 en filas separadas. Decide primer motivo por fila y verifica que no cambia la fuente.
- **30 días:** Nuevo contrato: los códigos pueden repetirse y sumar unidades. Usa encabezado codigo,cantidad y filas A,1; A,2; B,mal; C; prueba también archivo vacío y ausente. Documenta la regla y compara dos ejecuciones.

[Pistas](../practicas/18-pistas.md) · [Rectifica tu solución](../practicas/18-rectifica-tu-solucion.md)

**Verificación (27 de diciembre):** Python 3.12.16 en Linux: 10 ejecuciones desde archivos físicos desechables (los siete casos de la tabla, repetición del mixto, código inicialmente rechazado y UTF-8 inválido); se cotejaron informe, estado y bytes del CSV. Las cinco pruebas unittest de la solución también pasaron. Windows y macOS pendientes.

**Validación pedagógica:** pendiente de observación con estudiantes. Las comprobaciones técnicas conservadas corresponden al código de la solución, que no fue modificado en esta revisión.

**Nueva comprobación reproducible (27 de diciembre):** 15 casos, incluyendo las pruebas unitarias correspondientes cuando aplican, comprobados en Linux. [Verificador 13–18](../../../herramientas/verificar_python_13_18.py). No se certifica aprendizaje ni otros sistemas.

Fuentes: [Módulo CSV](https://docs.python.org/3/library/csv.html) · [Módulo JSON](https://docs.python.org/3/library/json.html) · [StringIO](https://docs.python.org/3/library/io.html#io.StringIO) · [Unittest](https://docs.python.org/3/library/unittest.html).

Has completado el recorrido editorial; esto no demuestra automáticamente un nivel profesional. Conserva el proyecto y las pruebas; volver a explicar una decisión propia es una forma de comprobar que aprendiste.

[← Capítulo 17](17-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Catálogo](../../../README.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.


## Antes del siguiente módulo · evaluación acumulativa

Ya trabajaste reglas, pruebas que detectan omisiones, estados y entrega reproducible. Demuestra estas capacidades sin mirar la rectificación antes de continuar: [resuelve la evaluación de los capítulos 13–18](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-d). Usa la [rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Puedes utilizar apuntes de lecciones, pero anota toda ayuda; consultar la solución no cuenta como intento autónomo. Si no logras resolver, [refuerza el capítulo 18](18-practicas-avanzadas.md) y vuelve a intentar. No necesitas bloquear la navegación.

Este es el cierre del recorrido publicado; puedes volver al [índice](README.md) y elegir un refuerzo.
