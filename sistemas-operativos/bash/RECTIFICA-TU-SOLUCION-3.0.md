# Rectificación · Bash

[Volver a la guía](README.md) · [Pistas](PISTAS-3.0.md)

Resuelve antes de abrir la respuesta correspondiente. Las fichas y los resultados previstos son modelos razonados, no pruebas de ejecución ni de aprendizaje. Cada respuesta contiene una comprobación y un error que sería necesario corregir.

## Capítulo 01

[Volver al capítulo](capitulos/01-que-es-bash.md)

<details><summary>Fácil · resolución razonada</summary>

Una frase produce una línea: `printf '%s\n' 'Hola, Bash'`. Si confundes el formato con el mensaje, verás caracteres como %s sin sustituir. Vuelve a usar un marcador y un argumento.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Solo cambia el texto: «Hola, Bash» pasa a «Aula de práctica», ambas una línea. Quitar comillas partiría la frase en argumentos, compruébalo en 02.

</details>

<details><summary>Difícil · resolución razonada</summary>

<!-- modelo-bash-critico:01 -->
~~~bash
printf '%s\n' 'Revisar acta'
~~~
Imprime Revisar acta seguido de un salto y no crea archivos. Una segunda cadena produciría otra línea; comprueba la salida sin redirigirla.

</details>

**Reintento sin ayuda (24 h):** Sin mirar, predice y escribe una orden que muestre «Llevar dos libros» en una sola línea.

## Capítulo 02

[Volver al capítulo](capitulos/02-argumentos-y-comillas.md)

<details><summary>Fácil · resolución razonada</summary>

Sin comillas aparecen [Sala] y [Norte] (dos líneas); con comillas [Sala Norte] (una). Si ves dos, uniste una frase solo visualmente: enciérrala completa.

</details>

<details><summary>Intermedia · resolución razonada</summary>

[Plan] y [anual] sin comillas; [Plan anual] con comillas. El nuevo texto no altera la regla de separación; si cambias el formato no aíslas el efecto.

</details>

<details><summary>Difícil · resolución razonada</summary>

<!-- modelo-bash-critico:02 -->
~~~bash
printf '[%s]\n' 'Aula Sur' listo
~~~
Produce dos líneas, [Aula Sur] y [listo], con sus delimitadores. Encerrar ambas etiquetas juntas produce una sola; deshaz esa unión y contrasta.

</details>

**Reintento sin ayuda (24 h):** Para «Sala 5» y «cerrada», escribe dos invocaciones: una que imprima una etiqueta y otra que imprima ambas en dos líneas.

## Capítulo 03

[Volver al capítulo](capitulos/03-guarda-un-valor-en-una-variable.md)

<details><summary>Fácil · resolución razonada</summary>

Con dobles obtienes Informe de práctica; con simples, $titulo. Si esperabas el valor y aparece el nombre, inspecciona las comillas.

</details>

<details><summary>Intermedia · resolución razonada</summary>

<!-- modelo-bash-critico:03 -->
~~~bash
titulo='Informe mensual'
printf '%s\n' "$titulo" "$titulo"
~~~
Imprime dos líneas iguales; al cambiar la asignación se actualizan ambas. Evita duplicar el texto fijo.

</details>

<details><summary>Difícil · resolución razonada</summary>

`aula='Sala 3'; tarea='Revisar notas'; printf '%s\n' "$aula" "$tarea"` imprime Sala 3 y Revisar notas, cada uno en su línea. Usar $aula dos veces ocultaría el segundo dato; prueba valores distintos.

</details>

**Reintento sin ayuda (24 h):** Con titulo='Acta general', predice las salidas de printf '%s\n' "$titulo" y printf '%s\n' '$titulo'.

## Capítulo 04

[Volver al capítulo](capitulos/04-conecta-comandos-con-tuberias.md)

<details><summary>Fácil · resolución razonada</summary>

No pasa: el texto empieza por hecho:. Si quitas ^, coincidiría una ocurrencia interior; esa comprobación detecta el error.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Antes 2, después 3; las filas nuevas conservadas son leer, probar, revisar. Si solo cambiaste el verbo y no el prefijo, el conteo no cambia.

</details>

<details><summary>Difícil · resolución razonada</summary>

Solo pendiente: llamar; conteo 1. Con grep sin ancla se incluiría hecho: pendiente; contrasta ambos resultados y conserva la restricción de inicio.

</details>

**Reintento sin ayuda (24 h):** Lista «hecho: pagar», «pendiente: revisar», «hecho: pendiente: llamar»: escribe qué línea admite ^pendiente: y cuántas cuenta.

## Capítulo 05

[Volver al capítulo](capitulos/05-lee-el-codigo-de-salida.md)

<details><summary>Fácil · resolución razonada</summary>

Estado 0, salida normal vacía. Si guardas $? después de printf, mides printf y no grep.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Estado 1 para rojo y 0 para verde; ninguna salida normal. Repetir dos patrones que coinciden no prueba ausencia.

</details>

<details><summary>Difícil · resolución razonada</summary>

Si la ruta no existe, grep devuelve 2 en GNU grep y un diagnóstico en stderr; verde en texto da 0, rojo 1. No atribuyas el error a ausencia de patrón.

</details>

**Reintento sin ayuda (24 h):** Con «azul y gris», predice los estados de búsqueda silenciosa de gris y rojo, y qué sucede al guardar $? después de otra orden.

## Capítulo 06

[Volver al capítulo](capitulos/06-escribe-tu-primer-guion-con-una-decision.md)

<details><summary>Fácil · resolución razonada</summary>

El guion avisa por stderr «Falta el nombre.» y devuelve 2. Un argumento presente pero vacío no es un nombre válido.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Con comillas dentro de printf: una línea «Hola, Ana Peña», estado 0. Sin las comillas del valor expandido, printf recibe dos palabras y repite el formato: «Hola, Ana» y «Hola, Peña» en dos líneas, también con estado 0. Ana sola sigue dando una línea. Sin argumentos, el aviso y el estado 2 permanecen. Restaura las comillas de la variable y verifica nuevamente los tres casos; no basta comprobar el estado.

</details>

<details><summary>Difícil · resolución razonada</summary>

Guarda el siguiente modelo de aula.sh en una carpeta de prueba:
<!-- modelo-bash-critico:06 -->
~~~bash
aula="${1-}"
if [[ -n "$aula" ]]; then
    printf 'Aula: %s\n' "$aula"
else
    printf 'Falta el aula.\n' >&2
    exit 2
fi
~~~
`bash aula.sh 'Sala Norte'` da una línea y estado 0; `bash aula.sh` escribe aviso en stderr y devuelve 2. Prueba ambas ramas y el argumento vacío (también 2).

</details>

**Reintento sin ayuda (24 h):** Una etiqueta «Biblioteca» y otra entrada vacía: escribe el estado y canal de salida esperados antes de ejecutar.

**Repaso 30 días, rectificación después del intento:** Ejecuta `if bash aula.sh 'Sala Norte'; then printf 'Lista preparada\n'; fi`. Con etiqueta, el guion tiene estado 0 y se imprime el anuncio. Sin etiqueta, su estado 2 evita el anuncio y el aviso original aparece en stderr. Predice primero, prueba ambos y conserva la salida del guion. Este if decide con el estado de la orden; comprobar el estado después de ejecutar otro comando no serviría.

## Capítulo 07

[Volver al capítulo](capitulos/07-recorre-una-lista-sin-romper-nombres-con-espacios.md)

<details><summary>Fácil · resolución razonada</summary>

La segunda vuelta procesa Sala Sur y contador 2. Aumentar antes de anotar cambia la interpretación, no el número final; verifica con total al terminar.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Cuatro vueltas y total 4; cinco líneas si se imprime total. Si la expansión no está entrecomillada aparecen palabras separadas y el contador deja de medir nombres.

</details>

<details><summary>Difícil · resolución razonada</summary>

Guarda en otro archivo de prueba:
<!-- modelo-bash-critico:07 -->
~~~bash
nombres=('Puesto A' 'Puesto B' 'Puesto C' 'Puesto D')
total=0
for nombre in "${nombres[@]}"; do
    printf '%s\n' "$nombre"
    total=$((total+1))
done
printf 'Total: %s\n' "$total"
~~~
Cuatro puestos, total 4, cinco líneas en total. Si inicializas dentro del bucle, siempre verías 1. Sin las comillas alrededor de ${nombres[@]}, los espacios separarían etiquetas.

</details>

**Reintento sin ayuda (24 h):** Traza una lista «Oficina 1», «Oficina 2»; indica contador si se agrega «Sala  A» y número de líneas incluyendo total.

## Capítulo 08

[Volver al capítulo](capitulos/08-reutiliza-una-comprobacion-con-funciones.md)

<details><summary>Fácil · resolución razonada</summary>

Archivo regular 0; directorio 1. Usar -e aceptaría el directorio; incluye ese caso para detectar la diferencia.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Las dos notas dan 0; subcarpeta 1. Si reutilizas una variable global sin pasar ruta, podrías medir siempre la primera; contrasta la ruta de cada fila.

</details>

<details><summary>Difícil · resolución razonada</summary>

La regla -f devuelve 0,1,1 para archivo/directorio/ausente. Describe los dos últimos según la ficha; el rechazo no distingue por sí solo qué falla. Una función única basta.

</details>

**Reintento sin ayuda (24 h):** En un laboratorio inventado, «a.txt» regular, «b.txt» directorio y «c.txt» ausente: clasifica sus códigos de -f y explica el límite.

## Capítulo 09

[Volver al capítulo](capitulos/09-valida-argumentos-y-evita-sobrescribir.md)

<details><summary>Fácil · resolución razonada</summary>

../ajeno.txt da 2; existente.txt da 1. El primero no llega a comprobar destino; el segundo es nombre válido pero ocupado. No desactives los controles.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Primera llamada 0 y Nota de práctica; segunda 1 y mensaje de destino existente; los bytes coinciden. Si el destino cambia, se incumplió el guardado seguro.

</details>

<details><summary>Difícil · resolución razonada</summary>

Resultados 2,2,1; avisos por stderr, existente.txt se mantiene «no cambiar». Prueba también conservación, no solo el código; un guion que sobrescribe y luego devuelve 1 sigue siendo incorrecto.

</details>

**Reintento sin ayuda (24 h):** Con «a.txt» presente y «b.txt» ausente, predice los códigos al invocar sin argumentos, con a.txt y dos veces con b.txt.

## Capítulo 10

[Volver al capítulo](capitulos/10-genera-un-informe-repetible.md)

<details><summary>Fácil · resolución razonada</summary>

Dos filas: ficha azul.txt 2, ficha roja.txt 1. El conteo de saltos no siempre equivale a líneas lógicas sin salto final; estas fichas sí tienen salto final.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Azul 2 en ambos; roja pasa de 1 a 2. Cambiar varias fichas impediría atribuir el efecto; diff muestra solo la fila diferente.

</details>

<details><summary>Difícil · resolución razonada</summary>

Tres filas con 2,0,2 según el orden de nombres; dos ejecuciones coinciden. Sin carpeta fichas, código 2 y aviso de uso; sin escritura sobre fuentes. Si faltase una ficha concreta dentro de carpeta, el guion no conoce el inventario esperado: hay que comparar con la lista prevista.

</details>

**Reintento sin ayuda (24 h):** Fichas «a.txt» vacía y «b c.txt» con tres saltos: predice cada fila y qué estado documentar si faltara la carpeta.

## Capítulo 11

[Volver al capítulo](capitulos/11-practicas-faciles-predice-que-hara-cada-orden.md)

<details><summary>Fácil · resolución razonada</summary>

Una y dos entradas respectivamente. Si observas dos en la primera, faltan comillas en la llamada o al expandir "$@".

</details>

<details><summary>Intermedia · resolución razonada</summary>

0 y 1; ambas sin stdout. Éxito no equivale a imprimir; si guardas después de otro comando, la comparación pierde significado.

</details>

<details><summary>Difícil · resolución razonada</summary>

Tres vueltas: Sala Norte, Sala  Este y cadena vacía; muestra recibe un argumento por vuelta. Si omites comillas la última puede pasar de un argumento vacío a ninguno. El estado del bucle es el de la última ejecución de muestra.

</details>

**Reintento sin ayuda (24 h):** Compara muestra 'A B' '' con muestra A B; cuenta argumentos y explica por qué una cadena vacía puede formar parte de la lista.

## Capítulo 12

[Volver al capítulo](capitulos/12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md)

<details><summary>Fácil · resolución razonada</summary>

2 filas, total 8; el nombre no se divide por espacios. El último 5 debe entrar aunque no haya salto; si se pierde, revisa la condición del while.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Inválida: «Fila 2 inválida», estado 2, sin informe stdout. Vacía: «Lista vacía», estado 3. Si ya imprimiste total parcial, no cumple el contrato.

</details>

<details><summary>Difícil · resolución razonada</summary>

Válida: Filas: 2, Total: 6, estado 0; repetición igual y fuente intacta. La inválida da 2 y vacía 3. Conserva la copia de referencia y verifica bytes.

</details>

**Reintento sin ayuda (24 h):** Con «Tiza roja<TAB>02» y «Papel<TAB>3» sin salto final, predice filas, total y efecto de cambiar la segunda cantidad a x.

## Capítulo 13

[Volver al capítulo](capitulos/13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md)

<details><summary>Fácil · resolución razonada</summary>

Filas: 2, Total: 10, estado 0. Un código 0 que ignore la última fila no basta, se exige el total correcto.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Ambos deben generar el mismo total 10. Sin condición adicional tras read se perdería la última fila; sin 10# el 08 falla por octal. Registra ambos límites.

</details>

<details><summary>Difícil · resolución razonada</summary>

Válida/repetida da 0/0 e informe igual; inválida tras válida y sin argumentos dan 2/2 con avisos distintos. La fuente coincide byte por byte; sin esa última prueba desconoces si la lógica alteró los datos.

</details>

**Reintento sin ayuda (24 h):** Prueba lógica con «Caja verde<TAB>09», «Caja rosa<TAB>1» y una fila inválida añadida: predice resultados antes de ejecutar.
