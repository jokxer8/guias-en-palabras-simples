# 02 · Variables, números y texto

[← Capítulo 01](01-entorno-y-primer-programa.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Representar cantidades con variables, distinguir un texto de un número y calcular un importe que se ajuste a los datos, diferenciando cero de ausencia.

### Antes de continuar

**Requisitos:** [Capítulo 01](01-entorno-y-primer-programa.md): escribir un archivo, ejecutar y observar `puts`. Para ejecutar necesitas un intérprete Ruby accesible. Si no lo tienes, realiza la predicción en papel y deja ejecución pendiente.

**Recupera sin mirar:** Qué muestra `puts "Mesa 2"`? Dónde escribes el archivo y cuál programa lo ejecuta?

**La regla que vamos a investigar:** Los números se calculan; las cadenas se unen como texto; una variable se puede volver a asignar, pero una operación anterior no se recalcula por sí sola.

## Antes de escribir: datos que pueden cambiar

Un taller alquila bicicletas por horas. Si cada hora cuesta 30 unidades monetarias, no queremos escribir un total fijo: necesitamos que el programa pueda calcularlo para diferentes duraciones.

Una variable local es un nombre que nos permite volver a usar un valor. En nuestros ejercicios usa nombres que empiecen por una letra minúscula y que contengan letras, números o guion bajo `_` (por ejemplo, `precio_hora`). El signo `=` asigna el valor de la derecha al nombre de la izquierda; no significa que ambos sean siempre iguales. Si volvemos a asignar el nombre, cambia su valor asociado.

En Ruby los valores tienen un tipo; una variable puede pasar a referirse a otro tipo. En este curso usaremos nombres coherentes para evitar confusiones.

| Pieza | Significado | Ejemplo mínimo, antes del programa |
|---|---|---|
| Integer | Número entero sin parte decimal | `4` |
| Float | Número con parte decimal, aproximado | `4.5` (punto decimal, no coma) |
| String | Texto entre comillas | `"4"`, distinto de 4 |
| nil | Ausencia de valor, sin comillas | `nil`, distinto del número 0 |
| `+` | Suma números o une dos cadenas | `2 + 3` da 5; `"A" + "B"` da AB |
| `-` | Resta | `8 - 3` |
| `*` | Multiplicación | `4 * 3` |
| `/` | División; si ambos números son enteros, en estos casos positivos devuelve cociente entero | `5 / 2` da 2; `5 / 2.0` da 2.5 |
| Paréntesis `( )` | Agrupan operaciones o delimitan argumentos de un método | `(2 + 3) * 4` calcula primero 2 + 3 |
| Coma `,` | Separa argumentos de un método; no es un decimal | `puts("Total", 12)` muestra dos líneas |
| `p` | Método que muestra representación de un valor útil al investigar; las cadenas aparecen con comillas y `nil` como nil | `p(0)` frente a `p(nil)` |

`puts "Turno"` del capítulo anterior y `puts("Turno")` son dos formas de pasar un argumento al método. Para agrupar expresiones y pasar varios argumentos usaremos paréntesis explícitamente. En los valores del taller utilizaremos cantidades enteras y precios enteros; no uses Float para dinero exacto en sistemas reales.

### ¿Por qué?

Si guardas el resultado de un cálculo, una nueva cantidad no modifica el resultado guardado. Debes volver a aplicar la fórmula. Distinguir texto y número evita que una unión parezca una suma.

### ¿Para qué?

Para describir un cobro pequeño con datos modificables y para saber si una cantidad es realmente cero o todavía no se conoce.

## Del ejemplo a una hipótesis

**Predice primero:** Para 3 horas a 30 y un nuevo valor de 0 horas, qué aparecerá si la multiplicación se aplica después de cada asignación? Qué ocurriría si solo cambiaras el número de horas sin volver a calcular?

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

1. Guarda este código en `alquiler.rb` en la carpeta de prueba. Las primeras líneas asignan los datos; la tercera obtiene el total numérico.
   
~~~ruby
horas = 3
precio_hora = 30
total = horas * precio_hora
puts("Total", total)
horas = 0
total = horas * precio_hora
puts("Total", total)
~~~

2. Desde la terminal en esa carpeta ejecuta `ruby alquiler.rb`. Se esperan cuatro líneas: Total, 90, Total, 0. Ruby multiplica los valores asociados a los nombres; guarda 90 primero y 0 después. La coma separa el texto y el número que `puts` muestra en líneas distintas.

3. Cambia solo `precio_hora` a 45, guarda y vuelve a ejecutar. El primer importe debe pasar a 135 y el segundo conservar cero. En otra copia elimina la segunda línea de multiplicación; el primer caso da 90 y el segundo repite 90 en vez de 0 con precio original. Esa es una regla incompleta aunque el programa se ejecute. Restaura la línea y verifica ambos casos.

![Horas y precio alimentan el cálculo de total; cambiar horas requiere repetir la multiplicación antes de mostrar.](../assets/mapa-02.svg)

4. En otro archivo prueba esta diferencia. El punto decimal indica que el divisor tiene parte fraccionaria representada como Float; el número no lleva comillas. El símbolo `+` entre cadenas une sus caracteres: no convierte texto en número.

~~~ruby
puts(5 / 2)
puts(5 / 2.0)
puts("2" + "3")
p(0)
p(nil)
~~~

La salida prevista tiene cinco líneas: 2, 2.5, 23, 0 y nil. Los dos últimos representan información distinta; cero significa que la cantidad se conoce y vale cero, nil significa que no tenemos un valor.

**Diagnóstico:** una cantidad escrita como cadena no es equivalente al número. En una copia prueba `puts(2 + "3")`; se espera un error de tipo (Ruby no suma automáticamente ese número con ese texto). Lee el mensaje de la terminal, restituye `puts(2 + 3)` y verifica 5. No confundas esa incidencia con el caso válido de dos cadenas que se unen. Si el total se repite sin error de ejecución, verifica el orden de las asignaciones y de la fórmula.

</details>

### ¿Cuándo usarlo?

Usa variables cuando los datos se reutilicen o cambien, tipos numéricos para cálculos y cadenas para mensajes o identificadores. Conserva la ausencia como un estado diferente de cero. Todavía no validaremos entradas de usuario ni dividiremos por cero.

### Prácticas independientes

Crea archivos nuevos de prueba. Registra predicción, código, salida y razonamiento. Usa solo las operaciones, variables y métodos de los dos primeros capítulos. Sin entorno, registra las salidas como predicciones.

#### 1 · Fácil — comprensión

Una caja de tomates lleva 4 paquetes a 6 unidades. Escribe una fórmula de importe con variables y muestra el resultado. Prueba también 1 y 0 paquetes, con precio intacto.

**Aceptación:** Calcula cada importe a partir de los datos y no de una constante; los tres casos deben distinguir multiplicación de suma. Explica el signo de asignación.

#### 2 · Intermedia — transferencia

Reparte 7 metros de cinta entre 2 mesas. Muestra primero el número de metros enteros por mesa y luego el reparto que conserva la fracción. Repite con 8 metros y 2 mesas.

**Aceptación:** Cuatro resultados; utiliza división entera en el primer caso de cada cantidad y un divisor decimal en el segundo. Una coincidencia con 8 no basta para mostrar que conservas fracciones.

#### 3 · Difícil — creación y diagnóstico

Un registro de alquiler tiene etiqueta de zona «A» y puesto «12» (ambos texto); muestra su identificador junto y presenta el número de horas por separado. Construye dos variantes: horas conocidas iguales a cero y horas no informadas. Después calcula un total independiente para 2 y 5 horas a precio 7, reutilizando las variables con reasignación y fórmula. Si obtienes idéntico total en ambos casos, explica qué comprobarías.

**Aceptación:** Identificador A12, representaciones diferentes de cero y nil, dos importes variables correctos; explica cuál operador une texto y cuál calcula. No sustituyas nil por 0 ni operes con nil.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: describe la diferencia entre asignar y sumar; documenta cuándo se evalúa el total.
- En 24 h: calcula 2 y 6 entradas a 11; comprueba que cambiar el dato cambia la fórmula aplicada.
- En 7 días: muestra «Ticket 08» y reparte 9 unidades entre 2, primero en enteros y luego con fracción. Explica por qué el identificador va entre comillas.
- En 30 días: un inventario tiene clave «B05», cantidad sin informar y cantidad conocida cero. Diseña tres líneas que permitan distinguirlas y luego calcula el costo para 4 y 0 piezas a 9, sin comparar nil con números.

[Ver pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** revisión documental y comprobación de diseño por aritmética independiente; Ruby no disponible, ejecución y diagnósticos reales pendientes. [Registro de pruebas](../VALIDACION-2027-01-02.md). Validación de aprendizaje pendiente.

Fuentes: [Asignación](https://docs.ruby-lang.org/en/master/syntax/assignment_rdoc.html) · [Integer](https://docs.ruby-lang.org/en/master/Integer.html) · [Float](https://docs.ruby-lang.org/en/master/Float.html) · [String](https://docs.ruby-lang.org/en/master/String.html) · [Kernel](https://docs.ruby-lang.org/en/master/Kernel.html).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si solo razonaste, anota ejecución pendiente.

Siguiente: conversiones, símbolos, constantes y alcance (capítulo 03 aún pendiente). Intenta primero los retos; el módulo 1 se evaluará al cerrar 04.
