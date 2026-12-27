# Pistas progresivas · Bash

[Volver a la guía](README.md) · [Rectifica tu solución](RECTIFICA-TU-SOLUCION-3.0.md)

Abre solo una pista cada vez. Registra cuánta ayuda necesitaste; comprobar un ejercicio de lectura no significa que lo ejecutaste.

## Capítulo 01

[Volver al capítulo](capitulos/01-que-es-bash.md)

<details><summary>Pista 1 · recuerda la regla</summary>

`bash --noprofile --norc` abre Bash sin perfiles de inicio; `printf` usa `%s` y `\n`; las comillas delimitan argumentos. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de terminal y programa.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: El texto cambia, el formato queda. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 02

[Volver al capítulo](capitulos/02-argumentos-y-comillas.md)

<details><summary>Pista 1 · recuerda la regla</summary>

Un espacio sin comillas separa palabras; comillas simples preservan caracteres literalmente; `[ ]` en la salida del ejemplo son texto, no una condición. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de formato y argumento.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: Entre comillas llega un argumento. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 03

[Volver al capítulo](capitulos/03-guarda-un-valor-en-una-variable.md)

<details><summary>Pista 1 · recuerda la regla</summary>

La asignación no lleva espacios alrededor de `=`; `$` expande variable; comillas dobles conservan espacios, las simples muestran literal. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de comillas y argumento.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: Las comillas dobles expanden. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 04

[Volver al capítulo](capitulos/04-conecta-comandos-con-tuberias.md)

<details><summary>Pista 1 · recuerda la regla</summary>

`|` conecta salida normal con entrada; `^` ancla al comienzo; `wc -l` cuenta saltos de línea. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de variables y salida de printf.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: El filtro `^pendiente:` acepta solo prefijo. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 05

[Volver al capítulo](capitulos/05-lee-el-codigo-de-salida.md)

<details><summary>Pista 1 · recuerda la regla</summary>

`-F` literal, `-q` silencio; `<<<` entrega dato; `$?` cambia después de cualquier orden. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de tubería y texto visible.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: grep 0 coincide, 1 no coincide, >1 error normalmente. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 06

[Volver al capítulo](capitulos/06-escribe-tu-primer-guion-con-una-decision.md)

<details><summary>Pista 1 · recuerda la regla</summary>

`${1-}` toma primero o vacío; `[[ -n ... ]]` revisa texto; `if` decide; `>&2` envía a error y `exit` devuelve estado. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de argumento y código de salida.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: Texto presente: salida normal y 0. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 07

[Volver al capítulo](capitulos/07-recorre-una-lista-sin-romper-nombres-con-espacios.md)

<details><summary>Pista 1 · recuerda la regla</summary>

`for ... in ...; do ...; done` repite; `"${nombres[@]}"` mantiene elementos separados; `$((...))` calcula. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de arreglo, condición y contador.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: Cada vuelta incrementa una vez. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 08

[Volver al capítulo](capitulos/08-reutiliza-una-comprobacion-con-funciones.md)

<details><summary>Pista 1 · recuerda la regla</summary>

`nombre() { ...; }` define función, `local` limita variable, `[[ -f ... ]]` consulta archivo regular; `if` usa código. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de condición y retorno.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: Archivo regular produce éxito. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 09

[Volver al capítulo](capitulos/09-valida-argumentos-y-evita-sobrescribir.md)

<details><summary>Pista 1 · recuerda la regla</summary>

`$#` cuenta argumentos; `=~` usa patrón; `set -C` evita sobrescribir archivos regulares con `>` en el entorno controlado. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de argumentos y evitación de cambios.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: El guion limita nombres y rechaza faltantes/invalidación. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 10

[Volver al capítulo](capitulos/10-genera-un-informe-repetible.md)

<details><summary>Pista 1 · recuerda la regla</summary>

`wc -l` cuenta saltos finales; salida normal y de errores son canales distintos; `cmp` coteja bytes; directorios y rutas con espacios se citan. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de bucles, función y validación.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: Mismo conjunto y orden producen texto comparable. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 11

[Volver al capítulo](capitulos/11-practicas-faciles-predice-que-hara-cada-orden.md)

<details><summary>Pista 1 · recuerda la regla</summary>

Una predicción debe explicar cómo Bash lee el argumento antes de observar la salida. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de argumentos, variables y estado.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: El mecanismo importa: límites, estado independiente de texto y contador por vuelta. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 12

[Volver al capítulo](capitulos/12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md)

<details><summary>Pista 1 · recuerda la regla</summary>

TSV separa campos con tabulación, no espacios; vacío e inválido requieren resultados diferentes. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de lectura, validación y bucle.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: Los nombres conservan espacios. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>

## Capítulo 13

[Volver al capítulo](capitulos/13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md)

<details><summary>Pista 1 · recuerda la regla</summary>

Caso de prueba tiene datos, predicción, salida, aviso, código y fuente; reproducible no significa que cubra todo. Identifica cuál de estas piezas interviene en tu predicción.

</details>

<details><summary>Pista 2 · identifica la pregunta</summary>

Localiza en el ejercicio intermedio qué dato cambia y qué debería permanecer igual. Para decidir, vuelve a la explicación de argumentos, estados y entradas.

</details>

<details><summary>Pista 3 · organiza el caso</summary>

Separa la ficha en situación original, condición modificada, comprobación y límite. En el reto final, identifica primero qué prueba te falta y no supongas que fue exitosa.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Como primer punto de contraste: El informe correcto solo cuando todos los datos son válidos. Ahora completa la tabla de antes y después sin copiar la respuesta final. Conserva la restricción: Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

</details>
