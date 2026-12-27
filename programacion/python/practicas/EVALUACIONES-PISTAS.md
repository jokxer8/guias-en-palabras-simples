# Python · Pistas de evaluaciones acumulativas

[Regresar a los encargos](../EVALUACIONES-ACUMULATIVAS.md). Abre una pista cada vez y vuelve a intentar antes de avanzar. Registra qué ayuda necesitaste. Aquí no están las respuestas; solo [después del intento, consulta la rectificación](EVALUACIONES-RECTIFICACION.md).

<a id="evaluacion-a"></a>

## Módulo A

<details><summary>Pista 1 · Recupera el concepto</summary>

El intervalo de una regla no consiste solamente en sus extremos: piensa en todos los enteros entre ellos.
</details>
<details><summary>Pista 2 · Pregunta</summary>

Qué distinguirías si una cantidad menor, una interior y una superior recorrieran caminos inesperados?
</details>
<details><summary>Pista 3 · Organiza</summary>

Separa la entrada del cálculo. Dibuja tres rutas mutuamente excluyentes; completa una tabla para las seis cantidades antes de elegir operadores.
</details>
<details><summary>Pista 4 · Estructura parcial</summary>

`if cantidad __ limite_inferior:` … `elif cantidad __ limite_superior:` … `else:` … Elige tú cómo comparar y qué escribir en la ruta restante.
</details>

<a id="evaluacion-b"></a>

## Módulo B

<details><summary>Pista 1 · Recupera el concepto</summary>

Un acumulador conserva lo calculado; no es lo mismo contar salones que sumar equipos.
</details>
<details><summary>Pista 2 · Pregunta</summary>

Qué aporta cada elemento de la lista [0,2,0,2] a cada contador? Las cantidades iguales representan el mismo salón?
</details>
<details><summary>Pista 3 · Organiza</summary>

Haz en papel dos columnas de acumuladores y una fila por vuelta. Al terminar, compara esa tabla con la información que recuperes del archivo.
</details>
<details><summary>Pista 4 · Estructura parcial</summary>

`for cantidad in cantidades:` … `if ____:` … `activos += ____` … `total += ____`. Elige las condiciones y el incremento; luego decide cómo devolver y guardar ambos datos.
</details>

<a id="evaluacion-c"></a>

## Módulo C

<details><summary>Pista 1 · Recupera el concepto</summary>

Comprueba número de campos antes de usar una posición del registro.
</details>
<details><summary>Pista 2 · Pregunta</summary>

Un nombre entre comillas que contiene una coma y un nombre formado por espacios tienen dificultades diferentes. Cómo las distinguirías conservando el origen?
</details>
<details><summary>Pista 3 · Organiza</summary>

Clasifica cada fila antes de sumar. Separa la función que decide de los pasos de lectura y creación del informe, e identifica cuándo debe detenerse la creación del informe.
</details>
<details><summary>Pista 4 · Estructura parcial</summary>

`def cantidad_valida(fila):` … `if len(fila) != ____ or ____:` … `try:` … `except ValueError:` … Completa las partes que identifican rechazo y aceptación; para guardar, consulta los modos de apertura del capítulo 11.
</details>

<a id="evaluacion-d"></a>

## Módulo D

<details><summary>Pista 1 · Recupera el concepto</summary>

Un informe correcto expresa dos cosas diferentes: calidad de los registros y posibilidad de leer el archivo completo.
</details>
<details><summary>Pista 2 · Pregunta</summary>

En un archivo con una fila aceptable y otra con código ausente, qué datos del informe te permiten saber si la revisión distingue ambas?
</details>
<details><summary>Pista 3 · Organiza</summary>

Anota la regla que examina cada caso de la tabla. Escribe primero las expectativas de memoria para la función. Después ejecuta el programa físico y comprueba también su estado y el contenido original.
</details>
<details><summary>Pista 4 · Estructura parcial</summary>

`self.assertEqual(revisar(StringIO(datos)), esperado)`. Decide los datos y el diccionario esperado, incluida la posición del rechazo. En la función principal, elige una condición para que los informes que no satisfagan el contrato no se traten como éxito.
</details>
