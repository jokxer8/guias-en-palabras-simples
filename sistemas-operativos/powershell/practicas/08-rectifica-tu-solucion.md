# 08 · Rectifica tu solución

[Capítulo](../capitulos/08-lee-respuestas-json-de-prueba.md) · [Pistas](08-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Estado</summary>

Arte; False (Boolean). Si se muestra texto false, revisa comillas en la fuente.

</details>

<details>
<summary>Intermedia · Cambio</summary>

Ambas cantidades son 2; disponibilidad True→False, ambos Boolean. Si cambia libros, revisa que solo hayas editado disponibilidad.

</details>

<details>
<summary>Difícil · Sintaxis</summary>

Primero Boolean False, segundo String "false", tercero error. Nada dice sobre servidores. Si confundes ambos primeros, consulta GetType().

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

Un ejemplo es `{"servicio":"Biblioteca","disponible":false,"libros":2}`. Al convertir el archivo, las propiedades representan texto, un booleano falso y un número, respectivamente. `False` en pantalla es un dato de la muestra, no una falla de lectura.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
