# 01 · Entorno y primer cálculo

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Calcular e interpretar un total y un promedio con R, distinguiendo una instrucción inmediata de un archivo reproducible.

## Antes de continuar

En un puesto ficticio de venta de frutas se registran tres cantidades diarias: 3, 9 y 6 unidades. Si alguien pregunta cuántas se vendieron en total y cuántas por día en promedio, las dos respuestas no significan lo mismo. Haz las cuentas a mano antes de programar.

R es un lenguaje: permite expresar operaciones sobre datos para que un intérprete las ejecute. Además del cálculo, R tiene herramientas estadísticas y gráficas, que aprenderemos más adelante. No es necesario conocer otro lenguaje.

**Preparación auxiliar:** si tienes R disponible, abre su consola. La consola es el área donde escribes instrucciones para probarlas al instante; el indicador `>` marca el punto de entrada, no forma parte de tu código. Escribe una línea y pulsa Enter. Un editor de texto permite conservar varias instrucciones en un archivo. Usa una carpeta nueva de práctica y guarda el archivo con extensión `.R`, no `.R.txt`. Si careces de R, consulta [CRAN](https://cran.r-project.org/) y elige la ruta conceptual en papel hasta disponer de un entorno autorizado. RStudio es un entorno opcional, no el lenguaje.

**Piezas para empezar:**

- Un número como `3` representa una cantidad, y `+` suma. `-` resta, `*` multiplica, `/` divide. No uses la letra x para multiplicar.
- Los paréntesis `( )` agrupan: R calcula primero lo que está dentro. Sin ellos sigue la prioridad habitual (multiplicar y dividir antes de sumar).
- Una función es una operación ya preparada. `print(7)` llama a la función `print` con el número 7 para mostrarlo; los paréntesis delimitan su entrada.
- En la salida de un número R normalmente escribe `[1]` a su izquierda: es la posición inicial del valor mostrado, no otra cantidad. Enseñaremos las posiciones en 03.
- Un archivo conserva instrucciones, no garantiza que se ejecutaron ni que la conclusión sea correcta.

### ¿Por qué?

Una cuenta repetible permite contrastar lo que se anotó con lo que se obtuvo; el resultado tiene sentido solo si conserva la unidad.

### ¿Para qué?

Sumar observaciones y dividir el total entre el número de días cuando necesitamos un promedio; no usar el promedio como si fuese un total.

## Del ejemplo a una hipótesis

**Predice primero:** anota el total de 3, 9 y 6, el promedio de esos tres días y qué pasaría si el último día se venden 0 unidades, pero siguen siendo tres días.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

Primero escribe en la consola:

~~~r
3 + 9 + 6
~~~

R muestra `[1] 18`. Abre un editor, crea `frutas.R` y escribe los dos cálculos explícitos:

~~~r
print(3 + 9 + 6)
print((3 + 9 + 6) / 3)
~~~

En el programa R de escritorio puedes abrir/ejecutar el script desde el menú correspondiente; en un entorno de edición con R, usa su opción de ejecutar el archivo. Alternativa auxiliar desde una terminal (ventana de comandos del sistema, distinta de la consola R): abre una terminal ubicada en la carpeta del archivo y escribe `Rscript frutas.R`, donde Rscript es el programa que ejecuta un archivo R y frutas.R es su nombre. No ejecutes el comando dentro de la consola R.

Salida esperada:

~~~text
[1] 18
[1] 6
~~~

18 unidades fue el total; 6 unidades por día fue el promedio. Si el tercer día es cero, cambia ambas apariciones del 6 por 0; esperas 12 y 4, no 6. El cero es una cantidad registrada, no un día ausente.

![Pregunta, expresión aritmética y resultado de 18 unidades](../assets/mapa-01.svg)

Si escribes `print((3 + 9 + 6) / 3` y falta el último paréntesis, el intérprete puede pedir continuación en consola mediante `+`, o señalar sintaxis incompleta al ejecutar el archivo. Completa el cierre o cancela la entrada con la opción de interrupción, corrige el archivo y ejecuta de nuevo. Si obtienes 14 en el promedio, comprueba si omitiste el paréntesis que agrupa la suma: `3 + 9 + 6 / 3` da 14. Es una cuenta válida pero incorrecta para la pregunta.

</details>

### ¿Cuándo usarlo?

La consola ayuda a explorar una expresión breve. El script ayuda a conservar y repetir la cuenta; verifica siempre los datos y unidades.

### Prácticas independientes

En cada reto escribe predicción antes del intento. Entrega cálculos, unidades y salida real si tienes entorno; si no, predicción razonada y ejecución pendiente.

#### 1 · Fácil — comprensión

Una biblioteca presta 5, 2 y 8 libros durante tres días. Escribe una expresión que muestre el total; repite con 0 el segundo día.

**Aceptación:** conserva la suma de los tres días, no un resultado fijo; prueba los dos casos y etiqueta la cantidad como libros.

#### 2 · Intermedia — transferencia

Durante tres sesiones de entrenamiento se anotaron 20, 10 y 30 minutos. Calcula el promedio de minutos por sesión en un script. Repite sustituyendo 30 por 0, conservando las tres sesiones.

**Aceptación:** registra ambas predicciones y explica por qué la división no cambia aunque una sesión dure cero. Comprueba que no usaste la suma como promedio.

#### 3 · Difícil — creación y diagnóstico

Dos recorridos ficticios tienen 12 y 8 km. En el primero se caminan 3 horas y en el segundo una hora. Calcula kilómetros totales divididos por horas totales; repite cuando el primer recorrido es de 4 km y dura 3 horas. Un archivo anterior muestra 14 km/h para el primer caso; identifica una expresión válida que pueda dar ese resultado, explica por qué no responde a la pregunta y verifica ambos casos escritos por ti.

**Aceptación:** muestra distancia total, tiempo total y cociente; comprueba ambos datos y expresa km/h. No necesitas promediar las velocidades por separado.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica dónde se escribe el código de R y dónde se usa Rscript.
- En 24 h: suma 4, 9 y 0 páginas leídas en tres jornadas; calcula promedio.
- En 7 días: conserva dos scripts de prueba para pedidos de 8+2 y 6+4 unidades; explica cómo comprobar que ejecutaste el indicado.
- En 30 días: dos trayectos de 6 y 10 km duran 2 horas cada uno; elige qué cuenta responde a distancia total y qué cuenta responde a velocidad global. Repite aumentando solo la segunda distancia a 14.
- Registra ayuda y repite con otros datos si consultaste la solución.

[Ver pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Comprobación editorial:** ejemplos contrastados con documentación y cálculo independiente; ejecución R pendiente y aprendizaje no observado. [Registro](../VALIDACION-2027-01-02.md).

Fuentes: [An Introduction to R](https://cran.r-project.org/doc/manuals/r-release/R-intro.html) · [Operadores aritméticos](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Arithmetic.html).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución aparte.

[Continuar al capítulo 02](02-variables-tipos-y-operadores.md) después de intentar las prácticas.
