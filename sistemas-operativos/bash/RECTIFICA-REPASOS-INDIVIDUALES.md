# Rectificación de los repasos individuales · Bash

[Volver al índice](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

Intenta los dos repasos del capítulo antes de abrir su respuesta. Son actividades individuales: utilizan el conocimiento disponible en ese momento, no el módulo completo. Los repasos acumulativos tienen su calendario después de los cierres 02, 04, 06 y 13. Las respuestas distinguen razonamiento y ejecución; no acreditan aprendizaje con participantes.

## Capítulo 01

[Volver al capítulo](capitulos/01-que-es-bash.md)

<details><summary>7 días · Contraste</summary>

~~~bash
printf '%s\n' 'Entrada A'
printf '%s\n' 'Salida B'
~~~

Dos líneas, Entrada A y Salida B; cambia únicamente la frase, no el marcador ni el salto. La terminal muestra el resultado, Bash interpreta y printf presenta el mensaje. Si sustituyes por dos argumentos sin comillas, cambia el número de líneas.

</details>

<details><summary>30 días · Diagnóstico</summary>

~~~bash
printf '%s' 'Registro listo'
printf '%s\n' 'Registro listo'
~~~

La primera orden no emite salto; la segunda sí. Si las ejecutas juntas, sus textos se unen antes del salto final: prueba cada una de forma independiente. Corregir el formato a '%s\n' funciona con cualquier frase delimitada. La ausencia de salto no es lo mismo que ausencia de texto.

</details>

## Capítulo 03

[Volver al capítulo](capitulos/03-guarda-un-valor-en-una-variable.md)

<details><summary>7 días · Contraste</summary>

~~~bash
aula='Sala  2'
turno='Tarde'
printf 'Inicio: %s\n' "$aula"
printf 'Fin: %s\n' "$aula"
printf 'Turno: %s\n' "$turno"
aula='Sala Norte'
printf 'Inicio: %s\n' "$aula"
printf 'Fin: %s\n' "$aula"
printf 'Turno: %s\n' "$turno"
~~~

Inicio y Fin cambian en el segundo conjunto, Turno no. Los dos espacios de Sala  2 permanecen. La variable contiene el dato que se reutiliza, no una copia de la frase junto a cada impresión.

</details>

<details><summary>30 días · Diagnóstico</summary>

~~~bash
titulo='Reunión general'
printf 'Rótulo: %s\n' '$titulo'
printf 'Rótulo: %s\n' "$titulo"
printf 'Copia: %s\n' "${titulo}_copia"
~~~

Rótulo: $titulo (literal), Rótulo: Reunión general y Copia: Reunión general_copia. Las comillas simples impiden expansión; las dobles la permiten y conservan el espacio; las llaves delimitan el nombre. Si escribieras $titulo_copia, Bash buscaría otro nombre de variable.

</details>

## Capítulo 05

[Volver al capítulo](capitulos/05-lee-el-codigo-de-salida.md)

<details><summary>7 días · Contraste</summary>

~~~bash
grep -Fq 'cable' <<< 'cable y monitor'
primero=$?
grep -Fq 'pantalla' <<< 'cable y monitor'
segundo=$?
printf 'cable=%s\npantalla=%s\n' "$primero" "$segundo"
~~~

Ambos grep tienen stdout vacío, pero los códigos son 0 y 1 respectivamente. El texto del último printf es un informe que construiste para observar estados, no una salida de grep.

</details>

<details><summary>30 días · Diagnóstico</summary>

~~~bash
grep -Fq 'USB' <<< 'red local'
printf '%s\n' 'consulta terminada'
resultado=$?
printf 'captura tardía=%s\n' "$resultado"
grep -Fq 'USB' <<< 'red local'
resultado=$?
printf 'USB=%s\n' "$resultado"
grep -Fq 'red' <<< 'red local'
resultado=$?
printf 'red=%s\n' "$resultado"
~~~

La captura tardía mide printf (0); la correcta conserva 1 para USB y 0 para red. En GNU grep un 1 por ausencia no es una avería. Guardar el resultado inmediatamente permite imprimir después sin alterar el dato ya capturado.

</details>

## Capítulo 07

[Volver al capítulo](capitulos/07-recorre-una-lista-sin-romper-nombres-con-espacios.md)

<details><summary>7 días · Contraste</summary>

~~~bash
nombres=('Sector A' '' 'Sector  B')
total=0
for nombre in "${nombres[@]}"; do
  printf '<%s>\n' "$nombre"
  total=$((total+1))
done
printf 'Total: %s\n' "$total"
nombres=()
total=0
for nombre in "${nombres[@]}"; do
  printf '<%s>\n' "$nombre"
  total=$((total+1))
done
printf 'Total: %s\n' "$total"
~~~

Primer grupo: <Sector A>, <>, <Sector  B>, Total: 3. Segundo: únicamente Total: 0. El elemento vacío sí ocupa una posición; una lista vacía no contiene posiciones.

</details>

<details><summary>30 días · Diagnóstico</summary>

~~~bash
nombres=('Oficina Norte' 'Sala  B')
total=0
for nombre in ${nombres[@]}; do
  printf '<%s>\n' "$nombre"
  total=$((total+1))
done
printf 'Total sin comillas: %s\n' "$total"
total=0
for nombre in "${nombres[@]}"; do
  printf '<%s>\n' "$nombre"
  total=$((total+1))
done
printf 'Total con comillas: %s\n' "$total"
~~~

Sin comillas aparecen Oficina, Norte, Sala y B: cuatro vueltas. Con comillas aparecen Oficina Norte y Sala  B intactos: dos vueltas. Las comillas de printf no reparan la separación que ocurrió antes, al expandir el arreglo.

</details>

## Capítulo 08

[Volver al capítulo](capitulos/08-reutiliza-una-comprobacion-con-funciones.md)

<details><summary>7 días · Contraste</summary>

~~~bash
laboratorio=$(mktemp -d) || exit 1
printf '%s\n' 'ficha de prueba' > "$laboratorio/acta final.txt" || exit 1
es_archivo_regular() {
  local ruta="${1-}"
  [[ -f "$ruta" ]]
}
for ruta in "$laboratorio/acta final.txt" "$laboratorio" "$laboratorio/no existe.txt"; do
  es_archivo_regular "$ruta"
  estado=$?
  printf '%s -> %s\n' "$ruta" "$estado"
done
~~~

Los códigos son 0, 1, 1. La segunda ruta existe como directorio y la tercera no existe: ambas son rechazadas por -f. No se deduce validez del contenido de una ruta que pasa.

</details>

<details><summary>30 días · Diagnóstico</summary>

~~~bash
laboratorio=$(mktemp -d) || exit 1
printf '%s\n' 'ficha de prueba' > "$laboratorio/acta final.txt" || exit 1
es_archivo_regular() {
  [[ -f "$laboratorio/acta final.txt" ]]
}
for ruta in "$laboratorio/acta final.txt" "$laboratorio" "$laboratorio/no existe.txt"; do
  es_archivo_regular "$ruta"
  printf 'Defectuoso: %s\n' "$?"
done
es_archivo_regular() {
  local ruta="${1-}"
  [[ -f "$ruta" ]]
}
for ruta in "$laboratorio/acta final.txt" "$laboratorio" "$laboratorio/no existe.txt"; do
  es_archivo_regular "$ruta"
  printf 'Corregido: %s\n' "$?"
done
~~~

Defectuoso: 0, 0, 0, porque ignora la entrada de cada llamada. Corregido: 0, 1, 1. Una sola prueba con el archivo existente no distingue las dos versiones; el directorio y la ausencia hacen visible que la función debe leer su argumento, no una ruta fija.

</details>

## Capítulo 09

[Volver al capítulo](capitulos/09-valida-argumentos-y-evita-sobrescribir.md)

<details><summary>7 y 30 días · Comprobaciones</summary>

Copia nota.sh del capítulo en dos carpetas temporales diferentes. No reutilices archivos ajenos. En la primera prepara acta.txt con «conservar» y ejecuta las tres llamadas; en la segunda prepara control.txt y ejecuta las cuatro llamadas.

| Caso | Código esperado | Evidencia adicional |
|---|---:|---|
| acta.txt ya existente | 1 | aviso por stderr y texto conservar intacto |
| dos palabras.txt | 2 | aviso de uso; ninguna nota con ese nombre |
| libre.txt ausente | 0 | nueva nota con contenido Nota de práctica |
| control.txt ya existente | 1 | su texto original se conserva |
| sin argumento | 2 | aviso de uso, sin archivo nuevo |
| salida.txt nuevo (primera vez) | 0 | Nota de práctica |
| salida.txt ocupado (segunda vez) | 1 | contenido previo intacto |

Un código de rechazo sin comparación de contenido no prueba conservación. Consulta el texto desde el editor antes y después, sin modificarlo. La variante peligrosa no se ejecuta: el conjunto de evidencia detectaría una sobreescritura aunque el guion devolviera un código aparentemente correcto.

</details>

## Capítulo 10

[Volver al capítulo](capitulos/10-genera-un-informe-repetible.md)

<details><summary>7 días · Contraste</summary>

Prepara exactamente los datos del capítulo en una carpeta nueva y copia informe.sh. Orden C, nombre preservado y dos filas: a b.txt<TAB>2 y vacia.txt<TAB>0. El subdirectorio carpeta.txt no es archivo regular y no aparece; los dos informes son idénticos. El recuento no cambia por contener espacios en el nombre.

</details>

<details><summary>30 días · Diagnóstico</summary>

Con el guion del capítulo y los bytes indicados:

| Archivo | Texto visual | Saltos de línea |
|---|---|---:|
| a.txt | uno, dos (último sin salto) | 1 |
| b.txt | uno, dos (último con salto) | 2 |

No se modifican las dos fichas. wc -l mide saltos, no renglones lógicos sin salto final. Para informar otra unidad habría que acordar ese requisito; no se puede inferir el número de registros a partir de este contador sin esa condición.

</details>

## Capítulo 11

[Volver al capítulo](capitulos/11-practicas-faciles-predice-que-hara-cada-orden.md)

<details><summary>7 días · Contraste</summary>

~~~bash
muestra() { printf 'argumentos=%s\n' "$#"; printf '<%s>\n' "$@"; }
nombre='Turno  A'
muestra "$nombre" ''
muestra $nombre
~~~

Ambas llamadas tienen dos argumentos; la primera produce <Turno  A> y <>, la segunda <Turno> y <A>. Contar dos no prueba que sean los argumentos correctos. Compara también sus límites y caracteres.

</details>

<details><summary>30 días · Diagnóstico</summary>

~~~bash
grep -Fq 'tiza' <<< 'papel y tiza'
primero=$?
grep -Fq 'cable' <<< 'papel y tiza'
segundo=$?
printf 'Estados de búsqueda: %s,%s\n' "$primero" "$segundo"
muestra() { printf 'argumentos=%s\n' "$#"; printf '<%s>\n' "$@"; }
nombres=('Taller Norte' '' 'Aula 3')
for nombre in "${nombres[@]}"; do
  muestra "$nombre"
done
for nombre in ${nombres[@]}; do
  muestra "$nombre"
done
printf 'Estado tardío: %s\n' "$?"
~~~

Estados de búsqueda 0 y 1. En el primero de los bucles hay tres llamadas, cada una con un argumento: Taller Norte, vacío y Aula 3. En el segundo hay cuatro: Taller, Norte, Aula y 3. El estado tardío es el del bucle final (aquí 0), no el del grep que no encontró cable.

</details>

## Capítulo 12

[Volver al capítulo](capitulos/12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md)

<details><summary>7 y 30 días · Comprobaciones</summary>

Después de intentar resolver, usa como comparación el [modelo completo del resumen](capitulos/12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista-rectifica-tu-solucion.md) en la carpeta temporal indicada. Guarda inmediatamente estado y mensajes por separado.

| Ficha | Salida esperada | Código |
|---|---|---:|
| valida.tsv | Filas: 2, Total: 10 | 0 |
| invalida.tsv | Sin stdout; Fila 2 inválida por stderr | 2 |
| cero.tsv | Filas: 2, Total: 8 (cero cuenta como fila válida) | 0 |
| sin-tab.tsv | Sin stdout; Fila 2 inválida por stderr | 2 |
| vacia.tsv | Sin stdout; Lista vacía por stderr | 3 |

Un 09 o 08 son números decimales, no octales. El caso válido sin salto final permite detectar que se perdió la última fila. «Sin tabulación» no equivale a cantidad cero; un total parcial de las filas iniciales sería una respuesta incorrecta. Contrasta dos ejecuciones de la entrada válida y su copia antes/después sin modificar la fuente. La última fila de la alternativa sin tabulación no llega al cálculo.

</details>

**Contraprueba técnica (27/12/2026):** los 12 bloques de código reproducidos arriba se ejecutaron literalmente; también se verificaron los modelos del capítulo 09/10/12 con los datos de sus repasos, sus estados, salidas, dos ejecuciones de casos válidos cuando correspondía y conservación de fuentes, y se ejecutó el fragmento de lectura de 12 con y sin tabulación. 52 aserciones agrupadas, Bash 5.2.37 sobre Linux y carpetas temporales aisladas; no equivale a 52 competencias ni a observación de estudiantes. No se realizaron escrituras en equipos del autor.
