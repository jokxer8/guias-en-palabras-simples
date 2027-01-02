# 02 · Variables, tipos y operadores

[← Capítulo 01](01-entorno-y-primer-calculo.md) · [Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Guardar datos mediante nombres, distinguir números, texto y valores lógicos y actualizar un cálculo sin reescribir la regla.

## Antes de continuar

Recupera el [capítulo 01](01-entorno-y-primer-calculo.md): calcula 9 + 3 y su promedio por dos días. Por qué agruparías la suma si escribes el cálculo en una línea?

En una biblioteca ficticia hay una sala con código «007», tres ordenadores y seis horas totales de uso. El código identifica la sala; no es una cantidad. Si tratamos el código como un número, perdemos sus ceros iniciales. Si cambiamos el tiempo total, queremos recalcular el promedio por ordenador sin repetir todos los datos.

**Piezas antes de escribir:**

- Una variable es un nombre asociado a un valor. `horas <- 6` asigna el número 6 al nombre horas. La flecha `<-` se forma con menor que y guion juntos; el valor de la derecha se guarda bajo el nombre de la izquierda. Asignar otra cantidad al nombre cambia su asociación, no actualiza automáticamente los cálculos anteriores.
- Usa nombres como `horas_totales`: el guion bajo une palabras sin espacio. Las mayúsculas y minúsculas distinguen nombres.
- Los números escritos como `6` o `2.5` suelen ser del tipo interno double, un formato para representar cantidades. El punto es separador decimal; con comillas dobles `"007"` el contenido se interpreta como texto de tipo character. Las comillas delimitan la cadena, no son parte del contenido.
- `TRUE` y `FALSE` son valores lógicos, verdadero y falso. Sin comillas no son texto.
- `==` compara si dos valores son iguales, y devuelve un valor lógico; no asigna ni sustituye un dato. `>` compara si el izquierdo es mayor. No confundas los símbolos con el indicador de entrada de consola.
- `typeof(horas)` llama a una función que informa el tipo interno del objeto asociado al nombre. `print` muestra su resultado. Recordamos los paréntesis y operaciones del capítulo 01. Si llamas dos funciones dentro de otras, se evalúa la expresión interna antes de mostrar.
- En la salida de texto, R normalmente añade comillas para indicar su representación; no significa que el código contenga comillas dentro del dato.

### ¿Por qué?

Para evitar perder el significado de un dato aunque se parezca a otro. Un identificador no se suma y una condición no se escribe como texto si representa una decisión.

### ¿Para qué?

Para calcular con nombres claros, comprobar sus tipos y recalcular cuando cambian los datos.

## Del ejemplo a una hipótesis

**Predice primero:** qué ocurrirá si guardamos 007 como texto o como número? Cuál será la duración media por ordenador inicialmente y después de pasar de 6 a 9 horas totales?

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

En consola o en un script de prueba, guarda los datos:

~~~r
sala <- "007"
ordenadores <- 3
horas_totales <- 6
horas_media <- horas_totales / ordenadores
print(sala)
print(horas_media)
print(typeof(sala))
print(typeof(horas_media))
print(horas_media == 2)
~~~

Salida esperada:

~~~text
[1] "007"
[1] 2
[1] "character"
[1] "double"
[1] TRUE
~~~

La comparación es verdadera porque el promedio calculado vale dos. Cambia solamente el dato de origen; agrega estas líneas al final del script y ejecuta todo:

~~~r
horas_totales <- 9
print(horas_media)
horas_media <- horas_totales / ordenadores
print(horas_media)
print(horas_media == 2)
~~~

Esperas 2, 3 y FALSE. La primera salida sigue siendo 2 porque no se había ejecutado de nuevo el cálculo; después de recalcular, se obtiene 3.

![Datos nombrados, regla de división y salida recalculada](../assets/mapa-02.svg)

Si en vez de `"007"` escribes `007`, el código se vuelve numérico y se muestra 7; `typeof` ayuda a detectar el cambio. Si escribes `horas_total` en vez de `horas_totales`, el intérprete puede indicar que ese objeto no existe; compara nombres y ejecuta en una sesión de práctica nueva para evitar que un dato anterior esconda el fallo. No cambies el tipo del identificador para arreglar una cuenta.

El divisor de estos ejemplos debe ser positivo: dividir un número positivo por cero produce Inf (infinito) en R, no la media de una sala vacía. Las decisiones para impedir entradas inválidas se estudian en el capítulo 08. En los retos el divisor es positivo.

</details>

### ¿Cuándo usarlo?

Asigna nombres cuando los datos se reutilizan o cuando su significado debe quedar claro; una operación inmediata puede bastar para una verificación breve. Usa tipos apropiados y comprueba tus resultados, no solo la ausencia de errores.

### Prácticas independientes

Guarda scripts de práctica separados, con predicciones y comprobaciones. No uses herramientas futuras.

#### 1 · Fácil — comprensión

Identifica una caja ficticia como «004» y guarda 12 piezas y un número lógico TRUE que represente que está abierta. Muestra las tres cantidades y sus tipos. Repite con código «009», 0 piezas y FALSE.

**Aceptación:** conserva ceros de los códigos, distingue character/double/logical y no escribe los lógicos entre comillas.

#### 2 · Intermedia — transferencia

Dos voluntarios recogieron 15 cajas en total. Guarda cantidad, personas y media por persona. Luego cambia a 18 cajas sin cambiar personas; muestra primero la media anterior y luego la media recalculada.

**Aceptación:** el script usa nombres para operar y muestra resultados distintos antes y después de recalcular; identifica su unidad y el motivo.

#### 3 · Difícil — creación y diagnóstico

Un monitor muestra la duración de una sesión ficticia en minutos. Guarda identificador «0012», duración 40, y calcula un valor lógico que indique si la duración es estrictamente mayor que 30. Comprueba con 40, 30 y 20 minutos, recalculando y mostrando el indicador cada vez. Si un programa muestra TRUE con exactamente 30 minutos, explica qué regla incorrecta pudo causar ese resultado y cómo la discriminas.

**Aceptación:** identifica el texto sin perder ceros, compara usando una regla estricta y comprueba inferior, igual y superior; ningún resultado lógico se fija a mano.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: distingue asignación y comparación, e indica qué cambia si quitas las comillas de «005».
- En 24 h: guarda código «008», 8 unidades y 2 personas; cambia unidades a 0 y calcula la media otra vez.
- En 7 días: con 24 litros y 3 recipientes, calcula el promedio por recipiente y contrasta si es mayor que 8; repite con 30 litros.
- En 30 días: un registro de 90 minutos en dos sesiones deja de contar una sesión porque el segundo dato se corrigió a una sola sesión. Conserva duración e identificador «014», cambia solo denominador y comprueba que la media y la comparación estricta con 60 se recalculan.
- Registra qué ayuda necesitaste y repite con datos nuevos si abriste soluciones.

[Ver pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Comprobación editorial:** contrastada con manual oficial y resultados razonados; ejecución R pendiente. [Evidencia](../VALIDACION-2027-01-02.md).

Fuentes: [Asignación](https://stat.ethz.ch/R-manual/R-devel/library/base/html/assignOps.html) · [Tipos de objetos](https://stat.ethz.ch/R-manual/R-devel/library/base/html/typeof.html) · [Comparación](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Comparison.html).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. La ejecución pendiente es otra condición.

Capítulo 03 pendiente: vectores, índices y reciclaje. Consulta el [Plan Maestro](../PLAN-MAESTRO.md).
