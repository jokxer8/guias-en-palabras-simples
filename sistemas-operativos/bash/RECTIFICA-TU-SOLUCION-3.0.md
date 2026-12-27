# Rectificación · Bash

[Volver a la guía](README.md) · [Pistas](PISTAS-3.0.md)

Consulta después de escribir tu respuesta. Las respuestas son criterios razonados, no constancias de ejecución o de aprendizaje. Si falla la comprobación, registra qué observaste, qué explicación propones y qué prueba faltaría.

## Capítulo 01

[Volver al capítulo](capitulos/01-que-es-bash.md)

**Qué debe demostrar tu respuesta:** El texto cambia, el formato queda; Bash interpreta, la terminal muestra; `%s` sustituye un argumento y `\n` termina línea.

**Coteja las tres entregas:**

- Fácil: Predice cuántas líneas imprimirá un mensaje con un único marcador. Debe aparecer una predicción razonada.
- Intermedia: Cambia solo la frase a «Aula de práctica»; compara la salida antes y después. Debe poder distinguirse la condición modificada.
- Difícil: Diseña una orden para mostrar tu tarea ficticia en una sola línea sin escribir archivos. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa terminal y programa. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 02

[Volver al capítulo](capitulos/02-argumentos-y-comillas.md)

**Qué debe demostrar tu respuesta:** Entre comillas llega un argumento; sin ellas llegan dos; dos argumentos al mismo formato generan dos líneas.

**Coteja las tres entregas:**

- Fácil: Predice número de elementos de «Sala Norte» con y sin comillas. Debe aparecer una predicción razonada.
- Intermedia: Cambia el título a «Plan anual» y compara las dos salidas. Debe poder distinguirse la condición modificada.
- Difícil: Escribe una orden que produzca dos líneas: «Aula Sur» y «listo», sin juntar las dos etiquetas. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa formato y argumento. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 03

[Volver al capítulo](capitulos/03-guarda-un-valor-en-una-variable.md)

**Qué debe demostrar tu respuesta:** Las comillas dobles expanden; simples no; igual asigna, y repetir el nombre reutiliza el dato.

**Coteja las tres entregas:**

- Fácil: Predice diferencia entre `"$titulo"` y `'$titulo'`. Debe aparecer una predicción razonada.
- Intermedia: Cambia un título de práctica y úsalo dos veces sin repetir la frase en el código. Debe poder distinguirse la condición modificada.
- Difícil: Diseña una pequeña ficha con dos variables y muestra cada valor en una línea preservando espacios. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa comillas y argumento. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 04

[Volver al capítulo](capitulos/04-conecta-comandos-con-tuberias.md)

**Qué debe demostrar tu respuesta:** El filtro `^pendiente:` acepta solo prefijo; wc cuenta líneas completas, no apariciones.

**Coteja las tres entregas:**

- Fácil: Predice si una línea que empieza con «hecho: pendiente» pasa el filtro. Debe aparecer una predicción razonada.
- Intermedia: Modifica un solo estado de una lista de tres tareas e informa cómo cambia el conteo. Debe poder distinguirse la condición modificada.
- Difícil: Diseña una lista nueva con coincidencia al inicio y en el medio y compara selección frente a número. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa variables y salida de printf. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 05

[Volver al capítulo](capitulos/05-lee-el-codigo-de-salida.md)

**Qué debe demostrar tu respuesta:** grep 0 coincide, 1 no coincide, >1 error normalmente; se captura antes de ejecutar otra orden.

**Coteja las tres entregas:**

- Fácil: Predice el estado de una búsqueda que coincide, aunque no imprima. Debe aparecer una predicción razonada.
- Intermedia: Cambia solo la frase buscada y captura el estado inmediatamente. Debe poder distinguirse la condición modificada.
- Difícil: En dos consultas sin salida, diseña una evidencia que distinga coincidencia, ausencia y error de herramienta. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa tubería y texto visible. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 06

[Volver al capítulo](capitulos/06-escribe-tu-primer-guion-con-una-decision.md)

**Qué debe demostrar tu respuesta:** Texto presente: salida normal y 0; ausencia: aviso y 2; guion debe mantener comillas; caso de espacios válido.

**Coteja las tres entregas:**

- Fácil: Predice saludo o aviso con argumento vacío. Debe aparecer una predicción razonada.
- Intermedia: Prueba un nombre con espacios y luego sin argumentos; registra ambos estados. Debe poder distinguirse la condición modificada.
- Difícil: Diseña un guion análogo que reciba una etiqueta de aula y avise si falta, sin introducir comandos nuevos. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa argumento y código de salida. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 07

[Volver al capítulo](capitulos/07-recorre-una-lista-sin-romper-nombres-con-espacios.md)

**Qué debe demostrar tu respuesta:** Cada vuelta incrementa una vez; comillas conservan el nombre; total corresponde al número de entradas.

**Coteja las tres entregas:**

- Fácil: Predice contador tras dos vueltas de una lista de tres. Debe aparecer una predicción razonada.
- Intermedia: Agrega un nombre con dos espacios y confirma número de elementos y líneas. Debe poder distinguirse la condición modificada.
- Difícil: Construye una lista de cuatro etiquetas ficticias; imprime una por vuelta y total al final. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa arreglo, condición y contador. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 08

[Volver al capítulo](capitulos/08-reutiliza-una-comprobacion-con-funciones.md)

**Qué debe demostrar tu respuesta:** Archivo regular produce éxito; carpeta o ausente no; una definición puede usarse varias veces.

**Coteja las tres entregas:**

- Fácil: Predice resultado para carpeta existente frente a archivo regular. Debe aparecer una predicción razonada.
- Intermedia: Aplica una misma función a dos archivos de práctica y una carpeta; registra resultado, no datos reales. Debe poder distinguirse la condición modificada.
- Difícil: Diseña una función única para comprobar tres rutas distintas, con una ausente, evitando lógica duplicada. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa condición y retorno. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 09

[Volver al capítulo](capitulos/09-valida-argumentos-y-evita-sobrescribir.md)

**Qué debe demostrar tu respuesta:** El guion limita nombres y rechaza faltantes/invalidación; noclobber impide reemplazo en el ámbito probado; no garantiza seguridad de directorio compartido.

**Coteja las tres entregas:**

- Fácil: Predice resultado para nombre inválido frente a válido pero existente. Debe aparecer una predicción razonada.
- Intermedia: En carpeta temporal, prueba un nombre nuevo y repítelo; compara bytes del primero. Debe poder distinguirse la condición modificada.
- Difícil: Diseña tres pruebas: cero argumentos, ruta fuera de la carpeta y archivo válido existente, sin tocar datos ajenos. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa argumentos y evitación de cambios. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 10

[Volver al capítulo](capitulos/10-genera-un-informe-repetible.md)

**Qué debe demostrar tu respuesta:** Mismo conjunto y orden producen texto comparable; `wc -l` cuenta saltos; fallo se registra aparte y los originales quedan.

**Coteja las tres entregas:**

- Fácil: Predice número de filas y líneas de dos fichas ficticias. Debe aparecer una predicción razonada.
- Intermedia: Cambia solo una ficha de práctica y compara informes anterior/posterior. Debe poder distinguirse la condición modificada.
- Difícil: Diseña un informe repetible con tres fichas y una entrada que falte; registra salida, avisos, estado y conservación. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa bucles, función y validación. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 11

[Volver al capítulo](capitulos/11-practicas-faciles-predice-que-hara-cada-orden.md)

**Qué debe demostrar tu respuesta:** El mecanismo importa: límites, estado independiente de texto y contador por vuelta.

**Coteja las tres entregas:**

- Fácil: Cuenta argumentos y justifica comillas en los casos del capítulo. Debe aparecer una predicción razonada.
- Intermedia: Registra código de salida distinto para dos búsquedas silenciosas. Debe poder distinguirse la condición modificada.
- Difícil: Sigue tres vueltas de un bucle y modifica una entrada con espacios; anota estado y salida. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa argumentos, variables y estado. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 12

[Volver al capítulo](capitulos/12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md)

**Qué debe demostrar tu respuesta:** Los nombres conservan espacios; ninguna fila inválida produce total parcial; vacío se registra aparte.

**Coteja las tres entregas:**

- Fácil: Predice cuántas filas válidas llegan con un nombre de dos palabras. Debe aparecer una predicción razonada.
- Intermedia: Prueba una fila inválida tras otra válida y un archivo vacío; registra ambos resultados. Debe poder distinguirse la condición modificada.
- Difícil: Con datos nuevos, diseña tres casos y preserva la fuente al repetir. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa lectura, validación y bucle. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.

## Capítulo 13

[Volver al capítulo](capitulos/13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md)

**Qué debe demostrar tu respuesta:** El informe correcto solo cuando todos los datos son válidos; ninguna salida parcial, origen igual; registra los casos no ejecutados.

**Coteja las tres entregas:**

- Fácil: Predice informe y estado para la entrada válida. Debe aparecer una predicción razonada.
- Intermedia: Prueba la entrada sin salto final y el valor `08`; registra cómo se trata. Debe poder distinguirse la condición modificada.
- Difícil: Entrega matriz de repetición e inalterabilidad con caso inválido después de uno válido y sin argumentos. Debe quedar explícita la decisión y qué no se comprobó.

**Por qué:** el caso evalúa argumentos, estados y entradas. Compara lo que predijiste con el resultado, no solo con el nombre de la herramienta. Una respuesta alternativa es válida si conserva los datos, justifica las diferencias y reconoce los límites.

**Rectifica:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos. Repite con un dato ficticio distinto. Si no ejecutaste la práctica, conserva la ficha de lectura y deja la ejecución pendiente.
