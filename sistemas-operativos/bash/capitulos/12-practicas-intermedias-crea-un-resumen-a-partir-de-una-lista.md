# 12 · Prácticas intermedias: crea un resumen a partir de una lista

[Anterior](11-practicas-faciles-predice-que-hara-cada-orden.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **lectura, validación y bucle** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

TSV separa campos con tabulación, no espacios; vacío e inválido requieren resultados diferentes.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Recibes una lista de materiales con nombres que llevan espacios y cantidades. Quieres un total, sin convertir una línea dañada en una cifra falsa.

Un archivo **TSV** separa los datos de cada fila con una tabulación. Un nombre con espacios sigue siendo un solo campo. La validación decide si una cantidad se puede usar; el cálculo se hace cuando todas las filas son válidas. Antes de escribir el guion, diseña tres resultados distintos: un resumen, un aviso por archivo vacío y un aviso por fila inválida.

## ¿Por qué?

Un informe parcial puede parecer correcto aunque una fila no se haya leído o validado.

## ¿Para qué?

Separar lectura, validación y cálculo, y comunicar con estados distintos una lista vacía y un error.

## ¿Cómo?

Lee un TSV de dos columnas: tabulación entre nombre y cantidad. Trabaja en memoria y emite el resumen solo después de validar.

![A: Lee filas; B: Valida; C: Resume](../assets/12-esquema.svg)

### Piezas necesarias: lee y separa una fila

Antes de resolver el resumen completo, observa una sola lectura. En Bash, `read -r linea` guarda la línea en la variable `linea` sin interpretar barras invertidas; `IFS=` evita perder espacios de los extremos. `while` repite mientras una comprobación tenga éxito, como la condición estudiada en los capítulos 05 y 06. La opción `-n` comprueba si una cadena tiene texto y `||` permite entrar al bloque también si queda ese texto sin salto final. No confundas el código de fin de lectura con un dato inválido.

En una carpeta temporal nueva, prueba solo este fragmento de lectura, no el programa completo:

~~~bash
practica=$(mktemp -d) && cd "$practica" &&
printf 'Aula norte\t03\nAula sur\t5' > ensayo.tsv
tab=$'\t'
while IFS= read -r linea || [[ -n $linea ]]; do
  if [[ $linea == *"$tab"* ]]; then
    nombre=${linea%%"$tab"*}
    cantidad=${linea#*"$tab"}
    printf 'Nombre: <%s> Cantidad: <%s>\n' "$nombre" "$cantidad"
  fi
done < ensayo.tsv
~~~

La notación `$'\t'` guarda el carácter tabulación real; `*` representa cualquier texto en un patrón. La expansión `${linea%%"$tab"*}` quita desde la primera tabulación hacia el final, dejando el nombre. `${linea#*"$tab"}` quita el inicio hasta la primera tabulación, dejando la cantidad. La redirección `< ensayo.tsv` envía los bytes de ese archivo a la lectura sin modificarlo. Este fragmento no decide todavía si la cantidad es válida ni genera un resumen. Predice ambas líneas, prueba sin salto final y observa qué pasa si sustituyes la tabulación por un espacio.

Para combinar lo anterior con la validación del capítulo 09, usa `[[ $cantidad =~ ^[0-9]{1,6}$ ]]`: exige entre uno y seis dígitos, desde el inicio hasta el final. Tras validar, `$((10#$cantidad))` convierte esos dígitos en valor decimal, incluso `09`. Una cantidad vacía o letra no debe convertirse. Antes de escribir tu resumen, decide qué mensajes y estados reservar para lista vacía, fila inválida y dos filas válidas; no publiques un total provisional mientras queden datos por comprobar.

### 1. Procesa entradas válidas

Prepara dos filas: `Cable largo` con 03 y `Placa base` con 5. Incluye un archivo cuya última línea no termine en salto de línea.

**Cómo sabes que lo lograste:** El resultado conserva los nombres para validar y cuenta 2 filas con total 8.

### 2. Distingue dos fallos

Prueba un archivo vacío y otro con una cantidad `x`.

**Cómo sabes que lo lograste:** El vacío tiene su propio aviso/estado y el dato inválido no produce resumen parcial.

### 3. Comprueba fuente y repetición

Ejecuta dos veces la misma entrada original y compara las salidas y el archivo antes/después.

**Cómo sabes que lo lograste:** Las dos salidas son iguales, y la entrada no se modifica.

## ¿Cuándo usarlo?

Cuando tienes entradas pequeñas, controladas y con un separador acordado.

## Pistas y rectificación

Intenta primero las tres actividades. Luego consulta [Pistas](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista-pistas.md) si te atoras y [Rectifica tu solución](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista-rectifica-tu-solucion.md) para comparar qué observaste y cómo lo comprobaste.

## Un paso más

Acota las cantidades y usa base 10 explícita. Un número con cero al inicio no debe convertirse en octal.

[Referencia técnica oficial](https://www.gnu.org/software/bash/manual/html_node/Bash-Builtins.html).

## Comprueba tu autonomía

**Datos para las actividades:** Usa el resumen del capítulo y las fichas: «Cable largo<TAB>03», «Placa base<TAB>5» sin salto final; inválida «Cable largo<TAB>03» seguida de «Otra fila<TAB>x»; vacía. Nueva ficha «Libro azul<TAB>2», «Cuaderno<TAB>4».

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice cuántas filas válidas llegan con un nombre de dos palabras. | Predicción y recuento de filas/campos del dato con nombre compuesto; no lo divide por espacios. |
| Intermedia · transfiere | Prueba una fila inválida tras otra válida y un archivo vacío; registra ambos resultados. | Dos casos con datos distintos (fila inválida y vacío), resultados/códigos separados y sin informe parcial no justificado. |
| Difícil · decide | Con datos nuevos, diseña tres casos y preserva la fuente al repetir. | Tabla de tres entradas nuevas, dos ejecuciones comparables cuando válidas y evidencia de conservación de la fuente. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-12) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-12).

**Recuperación activa:**

- **24 horas:** Con «Tiza roja<TAB>02» y «Papel<TAB>3» sin salto final, predice filas, total y efecto de cambiar la segunda cantidad a x.
- **7 días:** Para el resumen de lista, prepara en carpeta nueva `printf 'Mesa larga\t09\nSilla\t1' > valida.tsv` (sin salto final) y `printf 'Mesa larga\t09\nSilla\tx\n' > invalida.tsv`. Antes de ejecutar, traza cantidad decimal y filas aceptadas; usa tu solución del capítulo, guarda estado/salidas y comprueba que la inválida no imprime un total parcial.
- **30 días:** El registro de un almacén cambia de requisito: una fila de cantidad cero es válida si su nombre está completo, pero una fila que carece de tabulación no se puede sumar. En copia privada prepara `printf 'Caja roja\t0\nCaja azul\t08\n' > cero.tsv`, `printf 'Caja roja\t0\nCaja azul 8\n' > sin-tab.tsv` y archivo vacío con `printf '' > vacia.tsv`. Prueba los tres casos y repite el válido: conserva fuentes, justifica cuándo emitir un resumen y cuándo un aviso, y registra estados diferenciados.

[Contrasta estos dos repasos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#capítulo-12). Los plazos son orientativos y comienzan al estudiar esta lección. La recuperación del módulo tiene su propio calendario a partir del cierre de todo el tramo.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.

**Cierre del tramo:** reúne la ficha de este capítulo con las de los capítulos anteriores. Cambia los datos ficticios y explica qué conocimientos necesitas combinar. Conserva evidencia y un límite de verificación para cada comprobación; no avances por cantidad de páginas leídas.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md).
