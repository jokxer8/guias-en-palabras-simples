# Pistas progresivas · Bash

[Volver a la guía](README.md) · [Rectifica tu solución](RECTIFICA-TU-SOLUCION-3.0.md)

Intenta cada actividad con su ficha. Abre solamente la pista que necesitas; primero la regla, luego la pregunta, una forma de organizar y finalmente una estructura parcial. Registra el nivel de ayuda.

## Capítulo 01

[Volver al capítulo](capitulos/01-que-es-bash.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

El formato incluye un marcador y un salto al final.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuántas frases recibió printf después del formato?

</details>

<details><summary>Pista 3 · organiza</summary>

Separa el marcador %s del salto \n: cuenta las veces que se aplica.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`printf '%s\n' '...' ; deja un solo argumento.`

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Mantén el formato, cambia el dato.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué parte de la orden contiene «Hola, Bash»?

</details>

<details><summary>Pista 3 · organiza</summary>

Compara ambas líneas sin cambiar \n.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`printf '%s\n' 'Aula ...'`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

El comando imprime; no necesitas un archivo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué tarea de una sola frase se te indicó?

</details>

<details><summary>Pista 3 · organiza</summary>

Pon espacios dentro de una misma cadena y evita redirección.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`printf '%s\n' 'Revisar ...'`

</details>

## Capítulo 02

[Volver al capítulo](capitulos/02-argumentos-y-comillas.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Sin comillas los espacios separan argumentos.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Sala y Norte son dos palabras?

</details>

<details><summary>Pista 3 · organiza</summary>

Cuenta marcadores aplicados, uno por argumento.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`printf '[%s]\n' Sala Norte` frente a la misma orden con la frase completa entre comillas.

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Conserva los límites de cada argumento.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué cambió al pasar de Sala Norte a Plan anual?

</details>

<details><summary>Pista 3 · organiza</summary>

Repite una vez con comillas y una sin ellas, usando el mismo formato.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`printf '[%s]\n' 'Plan ...'`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Dos argumentos deben permanecer distintos.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuáles son las dos etiquetas y cuál tiene espacio?

</details>

<details><summary>Pista 3 · organiza</summary>

Cuenta dos argumentos después del formato, no tres palabras.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`printf '%s\n' 'Aula ...' ...`

</details>

## Capítulo 03

[Volver al capítulo](capitulos/03-guarda-un-valor-en-una-variable.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Las comillas dobles permiten expansión.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué se imprime si $titulo queda literal?

</details>

<details><summary>Pista 3 · organiza</summary>

Conserva el formato de printf y cambia únicamente el tipo de comilla.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`printf '%s\n' "$titulo"` frente a una invocación con comillas simples.

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Una asignación puede alimentar dos usos.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué valor editarías para que ambas impresiones cambien?

</details>

<details><summary>Pista 3 · organiza</summary>

Busca si la frase aparece solo en la asignación y usa el mismo nombre dos veces.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`titulo='Informe mensual'; printf '%s\n' "$titulo" ...`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Cada variable tiene un nombre distinto.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué valor corresponde a aula y cuál a tarea?

</details>

<details><summary>Pista 3 · organiza</summary>

Conserva espacios con dobles comillas y predice las líneas en ese orden.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`aula='Sala 3'; tarea='Revisar notas'; printf '%s\n' ... ...`

</details>

## Capítulo 04

[Volver al capítulo](capitulos/04-conecta-comandos-con-tuberias.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

^ exige inicio de línea.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué texto ocupa las primeras posiciones de «hecho: pendiente»?

</details>

<details><summary>Pista 3 · organiza</summary>

Compara con el prefijo pendiente: antes de decidir.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`printf '%s\n' 'hecho: pendiente' | grep '^pendiente:'`

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

wc cuenta lo que grep conserva.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuántas tareas pendientes había y cuál cambió de estado?

</details>

<details><summary>Pista 3 · organiza</summary>

Enumera cada línea admitida antes y después, no incluyas las rechazadas.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`printf '%s\n' 'pendiente: leer' ... | grep '^pendiente:' | wc -l`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Una coincidencia interna no es el mismo patrón.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿En qué lugar aparece pendiente en la segunda línea?

</details>

<details><summary>Pista 3 · organiza</summary>

Primero mira la salida de grep, después conecta wc -l.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`printf '%s\n' 'pendiente: llamar' 'hecho: pendiente' ... | grep '^pendiente:'`

</details>

## Capítulo 05

[Volver al capítulo](capitulos/05-lee-el-codigo-de-salida.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Una búsqueda -q puede coincidir sin imprimir.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál es el estado convencional de éxito?

</details>

<details><summary>Pista 3 · organiza</summary>

Captura $? antes de cualquier printf.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`grep -Fq 'verde' <<< 'verde y azul'; resultado=$?`

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Cambia solo el patrón.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Rojo figura en el texto?

</details>

<details><summary>Pista 3 · organiza</summary>

Compara dos estados con la misma entrada, no solo dos salidas vacías.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`grep -Fq 'rojo' <<< 'verde y azul'; resultado=$?`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Ausencia de coincidencia y error son estados distintos.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué pasa si grep no puede abrir su entrada?

</details>

<details><summary>Pista 3 · organiza</summary>

Registra stdout, stderr y código por separado.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`grep -Fq 'verde' no-existe.txt; resultado=$?`

</details>

## Capítulo 06

[Volver al capítulo](capitulos/06-escribe-tu-primer-guion-con-una-decision.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Una cadena vacía no satisface -n.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué rama corresponde a nombre vacío?

</details>

<details><summary>Pista 3 · organiza</summary>

Distingue mensaje normal y aviso >&2, y anticipa el estado.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`bash saluda.sh ___; printf 'Estado: %s\n' "$?"` (representa el argumento vacío).

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Las comillas también protegen el valor al expandir la variable dentro del guion.

</details>

<details><summary>Pista 2 · pregunta</summary>

Qué cambia si el nombre con espacios llega a printf como dos palabras?

</details>

<details><summary>Pista 3 · organiza</summary>

Compara el número de líneas y el estado para el nombre compuesto, el simple y la ausencia. No confundas estado cero con salida correcta.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`bash saluda_prueba.sh 'Ana Peña'; printf 'Estado: %s\n' "___"` (completa el dato que hay que comprobar).

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Puedes reutilizar la estructura sin copiar el saludo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué nombre de variable representa la etiqueta?

</details>

<details><summary>Pista 3 · organiza</summary>

Asigna ${1-}, prueba -n y separa el aviso del resultado.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`aula="${1-}"; if [[ -n "$aula" ]]; then printf ...; else printf ... >&2; exit 2; fi`

</details>

## Capítulo 07

[Volver al capítulo](capitulos/07-recorre-una-lista-sin-romper-nombres-con-espacios.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

El contador empieza en cero.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué nombre corresponde a la segunda vuelta?

</details>

<details><summary>Pista 3 · organiza</summary>

Haz tabla vuelta / nombre / contador después de aumentar.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

0 → 1 con Sala Norte → ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

El array conserva el nombre si la expansión se entrecomilla.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuántos elementos hay al añadir Sala  Oeste?

</details>

<details><summary>Pista 3 · organiza</summary>

Distingue 4 elementos y 5 líneas (incluye total).

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`nombres=('Sala Norte' 'Sala Sur' 'Sala Este' 'Sala  Oeste'); for nombre in "${nombres[@]}"; do ...`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Reutiliza el bucle, no dupliques cuatro printf.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuáles son los cuatro elementos en orden?

</details>

<details><summary>Pista 3 · organiza</summary>

Inicializa total=0; imprime un nombre y suma una vez en cada vuelta.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`nombres=('Puesto A' 'Puesto B' 'Puesto C' 'Puesto D'); total=0; for nombre in "${nombres[@]}"; do ...; done`

</details>

## Capítulo 08

[Volver al capítulo](capitulos/08-reutiliza-una-comprobacion-con-funciones.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

-f no equivale a existe.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál ficha es un directorio y cuál archivo?

</details>

<details><summary>Pista 3 · organiza</summary>

Traza una invocación por cada tipo y su estado 0/1.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`es_archivo_regular() { local ruta="${1-}"; [[ -f "$ruta" ]]; }`

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

No necesitas una función por archivo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué tres rutas de la ficha pasarás?

</details>

<details><summary>Pista 3 · organiza</summary>

Aplica la misma función y registra dos éxitos y un rechazo.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`for ruta in "${rutas[@]}"; do if es_archivo_regular "$ruta"; then ...; else ...; fi; done`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Una ruta ausente también da 1, pero no es directorio.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué tercera ruta no existe?

</details>

<details><summary>Pista 3 · organiza</summary>

Conserva una definición -f y muestra un mensaje de rechazo por ruta; no crea nada.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`rutas=('nota inicial.txt' 'subcarpeta' 'ausente.txt'); for ruta in "${rutas[@]}"; do ...; done`

</details>

## Capítulo 09

[Volver al capítulo](capitulos/09-valida-argumentos-y-evita-sobrescribir.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

El nombre válido y el destino libre son controles distintos.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿../ajeno.txt cumple la expresión de nombre simple?

</details>

<details><summary>Pista 3 · organiza</summary>

Compara rechazo de formato con archivo que existe.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

case: ../ajeno.txt → formato; existente.txt → ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

La comparación de bytes comprueba conservación.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué texto guarda nueva.txt tras la primera ejecución?

</details>

<details><summary>Pista 3 · organiza</summary>

Guarda una copia propia en el entorno temporal y repite la misma llamada.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`bash nota.sh nueva.txt; copia de referencia; bash nota.sh nueva.txt; comparación`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Cero argumentos y rutas rechazadas son distintos del destino existente.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál caso prueba el conteo y cuál la estructura?

</details>

<details><summary>Pista 3 · organiza</summary>

Predice tres códigos y el contenido intacto de existente.txt.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`bash nota.sh; bash nota.sh '../ajeno.txt'; bash nota.sh existente.txt`

</details>

## Capítulo 10

[Volver al capítulo](capitulos/10-genera-un-informe-repetible.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Una fila corresponde a un archivo regular.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuántos saltos de línea tiene cada ficha?

</details>

<details><summary>Pista 3 · organiza</summary>

Dibuja dos columnas nombre/conteo y respeta nombres con espacios.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

ficha azul.txt → 2 ; ficha roja.txt → ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Solo cambia la ficha roja.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué fila permanece igual?

</details>

<details><summary>Pista 3 · organiza</summary>

Ejecuta dos informes y compara; el nombre y orden se conservan.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Antes roja 1; después roja ...; azul no cambia.

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Carpeta ausente es fallo de preparación, no informe vacío válido.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuántas filas genera una ficha regular vacía?

</details>

<details><summary>Pista 3 · organiza</summary>

Compara salida repetida para las tres y registra stderr/código cuando no existe fichas.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`bash informe.sh fichas en carpeta preparada y luego en otra carpeta temporal sin fichas.`

</details>

## Capítulo 11

[Volver al capítulo](capitulos/11-practicas-faciles-predice-que-hara-cada-orden.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

El espacio sin comillas separa.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuántos datos recibe muestra con Sala Norte entre comillas?

</details>

<details><summary>Pista 3 · organiza</summary>

Cuenta $# y el número de valores impresos; no cuentes palabras internas.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

muestra 'Sala Norte'; muestra Sala Norte

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

`grep -q no imprime coincidencias.`

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál palabra falta del texto?

</details>

<details><summary>Pista 3 · organiza</summary>

Guardar $? inmediatamente, en las dos invocaciones por separado.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`grep -Fq 'Verde' <<< 'Roja Verde'; ...; grep -Fq 'Azul' <<< 'Roja Verde'`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

El elemento vacío sigue siendo una entrada si se conserva con comillas.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál es la lista tras cambiar Sala Sur?

</details>

<details><summary>Pista 3 · organiza</summary>

Traza tres vueltas y deja visible el valor vacío entre delimitadores.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`for sala in 'Sala Norte' 'Sala  Este' ''; do muestra "$sala"; done`

</details>

## Capítulo 12

[Volver al capítulo](capitulos/12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Un espacio del nombre no es tabulación.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuántos separadores TAB hay por fila?

</details>

<details><summary>Pista 3 · organiza</summary>

Cuenta dos líneas lógicas, incluso la última sin salto.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Nombre Cable largo → cantidad 03; Placa base → ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

No se emite informe definitivo hasta validar toda la entrada.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué fila contiene x y qué prueba de regexp incumple?

</details>

<details><summary>Pista 3 · organiza</summary>

Predice stderr y código de inválida y vacía, no sumes una fila parcialmente.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`bash resumen.sh invalida.tsv; bash resumen.sh vacia.tsv`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

La repetición es otra prueba distinta de conseguir un total una vez.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué total esperas para Libro azul y Cuaderno?

</details>

<details><summary>Pista 3 · organiza</summary>

Copia la fuente privada, ejecuta dos veces y compara ambas salidas y el origen.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

casos: válida 2+4, inválida al sustituir 4 por x, vacía; predice los tres estados.

</details>

## Capítulo 13

[Volver al capítulo](capitulos/13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

El resultado tiene dos filas y una suma, no el número de bytes.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué valor decimal representa 08?

</details>

<details><summary>Pista 3 · organiza</summary>

Predice ambas líneas del informe y el código antes de comparar.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Filas: ...; Total: 8+2; estado ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Comprueba dos detalles independientes: final de línea y base 10.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué sucede si el bucle no procesa la última línea sin salto?

</details>

<details><summary>Pista 3 · organiza</summary>

Compara total con y sin salto y evita interpretar 08 como octal.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

caso A: 08 y 2 sin salto final; B: mismos datos con salto final.

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Una prueba válida no demuestra el manejo de entradas malas.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué caso produce Fila 2 inválida y cuál el aviso de uso?

</details>

<details><summary>Pista 3 · organiza</summary>

Registra dos estados 0 repetidos y dos estados de fallo; cmp compara fuente y salida.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Válida 1/2: salida idéntica; inválida y sin args: stdout vacío, stderr específico, código ...

</details>
