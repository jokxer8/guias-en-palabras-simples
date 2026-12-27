# 16 · Prácticas fáciles

[← Capítulo 15](15-construye-un-verificador-de-archivos-sencillo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Has aprendido a mostrar valores, hacer cálculos, pedir datos y tomar decisiones. Ahora toca construir soluciones sin que te indiquemos todas las líneas. En esta primera práctica final podrás comprobar que entiendes esos fundamentos aunque todavía necesites consultar capítulos anteriores. No tienes que hacer los tres ejercicios de una vez.

**Antes de empezar:** Capítulos 01–04 y 09: anticipa cómo cambia una variable al recibir texto, qué convierte int() y cuándo se elige un bloque if. Describe cuándo conviene capturar ValueError. Intenta explicar sin abrir aún los ejemplos.

## Las piezas que vas a usar

No añadiremos sintaxis nueva. Recupera `print()` para mostrar un resultado, `input()` para recibir texto, `int()` para pasar un texto que contiene un número entero a un número, `=` para asignar, `*` para multiplicar y `+` para sumar. `if` y `else` deciden entre caminos, `elif` comprueba otra condición únicamente si la anterior fue falsa, `or` comprueba si al menos una de dos condiciones es verdadera, `<` compara si un número es menor que otro, `>` comprueba si es mayor, `>=` comprueba si es mayor o igual, `==` comprueba igualdad. Los dos puntos abren cada bloque y la sangría indica qué instrucciones pertenecen a cada camino.

`strip()` limpia los extremos de un texto. Recuerda que el punto llama al método del texto y que `print("Total:", total)` recibe dos argumentos separados por coma. Las comillas delimitan cadenas. Para entradas numéricas de prueba, puedes usar `try:` y `except ValueError:` para detectar conversiones que fallan, explicadas en el capítulo 09. No hace falta usar todavía funciones propias, archivos ni módulos.

![Para cada reto, predice el resultado, escribe el programa con tus decisiones, ejecútalo y compara.](../assets/mapa-16.svg)

### ¿Por qué?

Porque leer un ejemplo y comprender su razonamiento son habilidades distintas. Resolver un caso diferente comprueba si puedes elegir tus propias instrucciones.

### ¿Para qué?

Para afianzar [mensajes](01-ejecuta-tu-primer-programa.md), [variables y cálculos](02-guarda-datos-y-calcula-un-resultado.md), [entradas](03-pide-un-dato-y-conviertelo.md), [decisiones](04-toma-decisiones-con-if.md) y [errores](09-entiende-los-errores-y-valida-entradas.md).

### ¿Cómo?

Guarda cada ejercicio en su propio archivo `.py` dentro de una carpeta de práctica. Pon por escrito qué datos entran, cuál es la regla y qué salida esperas. Escribe el programa en el editor, no en la terminal. Ejecuta `python3 reto1.py` en Linux/macOS o `py reto1.py` en Windows con el iniciador configurado. Para los siguientes ejercicios cambia el nombre del archivo. Si necesitas una pista, abre solamente la sección que corresponde a tu reto.

#### Fácil · Reto 1 · Una tarjeta de bienvenida

Una pequeña biblioteca quiere mostrar un mensaje personalizado. Solicita un nombre, limpia los espacios de los extremos y, si queda vacío, muestra «Falta el nombre». De lo contrario, muestra «Hola,» seguido del nombre.

| Entrada (escrita por el lector) | Mi predicción | Resultado observado | Explicación |
|---|---|---|---|
| Ana | | | |
| Luis con dos espacios al inicio | | | |
| Solo espacios | | | |

Registra el dato tal como lo recibiste y el resultado, sin consultar las pistas.

#### Intermedia · Reto 2 · Presupuesto de merienda

Cada merienda cuesta 35 pesos y cada bebida cuesta 15 pesos. Pide las cantidades (enteros no negativos), calcula el total e imprímelo. Muestra «Cantidad inválida» si cualquiera es negativa y «Escribe números enteros» si una entrada no se convierte. No redondees ni cambies los precios.

| Meriendas | Bebidas | Mi predicción | Resultado observado | Explicación |
|---|---|---|---|---|
| 2 | 3 | | | |
| 0 | 0 | | | |
| -1 | 2 | | | |
| dos | 1 | | | |

Antes de ejecutar, calcula el primer total en papel.

#### Difícil · Reto 3 · Turnos de atención

Un centro de atención tiene 12 turnos disponibles. Pide un entero, que será la cantidad de turnos solicitados. Si es menor o igual a cero, muestra «Cantidad inválida». Si supera los turnos disponibles, muestra «No hay suficientes turnos». Si se puede atender, muestra «Restan:» seguido de los turnos restantes. `<=` compara si el número es menor o igual; `-` resta. Si una entrada no se convierte, muestra «Escribe un número entero».

| Solicitud | Mi predicción | Resultado observado | Explicación |
|---|---|---|---|
| 3 | | | |
| 12 | | | |
| 13 | | | |
| 0 | | | |
| -2 | | | |
| tres | | | |

No avances al caso siguiente hasta entender una discrepancia. Comprueba primero la regla, después el dato leído y por último el cálculo.

### ¿Cuándo usarlo?

Cuando quieras repasar antes de aprender más estructuras. Una solución breve y entendible es mejor que una solución que funciona por casualidad. Si todavía te cuesta uno de los retos, vuelve al capítulo correspondiente, modifica un dato y vuelve a intentarlo.

### Entregables y criterios de aceptación

Para cada reto entrega el archivo Python, las entradas de la tabla (y un caso nuevo), la predicción y las salidas observadas, con una explicación. No copies la solución ni uses datos reales. Se acepta si reproduce la regla indicada, contempla el límite y no trata una entrada inválida como válida. Completa una actividad antes de pasar a la siguiente.

Los tres retos anteriores son la práctica de este capítulo. Guarda las tres soluciones y una tabla con los resultados esperados y observados. Como comprobación adicional, inventa una entrada diferente para cada reto y explica el camino que toma el programa.

**Autoevaluación:** indica si resolviste sin ayuda, con una pista, con varias, consultando solución o después de repetir. Explica qué regla te costó y a qué aprendizaje volverás.

**Repaso posterior:**

- **24 h:** Muestra «Hola, Marta» a partir de nombre introducido; comprueba espacios solos.
- **7 días:** Calcula presupuesto de 60 pesos para 2 panes de 10 y 3 jugos de 8; decide si alcanza, y repite con presupuesto de 20.
- **30 días:** Una sala admite 8 personas, pero recibe 0, 1, 8, 9 y «nueve». Define qué es cantidad válida y comprueba las cinco entradas sin guiarte por el resultado previo.

[Pistas por reto](../practicas/16-pistas.md) · [Rectifica tu solución](../practicas/16-rectifica-tu-solucion.md)

<details><summary>Evidencias técnicas (abre después de resolver)</summary>

**Verificación:** Python 3.12.16 en Linux: 13 ejecuciones independientes de las soluciones con entradas de las tablas suministradas en memoria; 13 resultados correctos. Los mismos 13 casos se repitieron desde tres archivos físicos en carpetas temporales de Linux, enviando las entradas por la terminal del proceso; todas las salidas coincidieron. Windows/macOS pendientes.

**Validación pedagógica:** pendiente de observación con estudiantes. Las comprobaciones técnicas conservadas corresponden al código de la solución, que no fue modificado en esta revisión.

**Nueva comprobación reproducible (27 de diciembre):** 13 casos, incluyendo las pruebas unitarias correspondientes cuando aplican, comprobados en Linux. [Verificador 13–18](../../../herramientas/verificar_python_13_18.py). No se certifica aprendizaje ni otros sistemas.

</details>

Fuentes: [Control de flujo](https://docs.python.org/3/tutorial/controlflow.html) · [Funciones incorporadas](https://docs.python.org/3/library/functions.html).

[← Capítulo 15](15-construye-un-verificador-de-archivos-sencillo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 17](17-practicas-intermedias.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-d).
