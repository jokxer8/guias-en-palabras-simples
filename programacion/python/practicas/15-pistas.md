# Pistas · Capítulo 15

[← Volver al capítulo](../capitulos/15-construye-un-verificador-de-archivos-sencillo.md) · [Rectifica tu solución](15-rectifica-tu-solucion.md)

Abre una pista por vez y vuelve a intentar la actividad antes de abrir la siguiente. Registra el nivel de ayuda.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

Una línea que queda vacía después de quitar espacios cuenta como inválida.

</details>

<details><summary>Pista 2 · Pregunta</summary>

En el archivo de tres nombres se pudo abrir; qué diferencia eso del archivo de tres espacios?

</details>

<details><summary>Pista 3 · Organiza</summary>

Recorre Ana, Luz y Joel; luego la línea con espacios. Anticipa los conteos por separado.

</details>

<details><summary>Pista 4 · Estructura</summary>

Ejecuta sobre cada copia y consulta el estado inmediatamente; compara también el contenido original.

</details>


## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

Conserva los contadores y cambia únicamente la regla de aceptación.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Aplica `strip()` antes de medir con `len()`. ¿Qué longitud tendrán AB12 y tres espacios?

</details>

<details><summary>Pista 3 · Organiza</summary>

Construye cinco líneas: dos válidas, Q1, espacios solos y ABCDE. Anticipa los contadores.

</details>

<details><summary>Pista 4 · Estructura</summary>

Comprueba una lista válida, una vacía y un archivo ausente (renombra solamente la copia de práctica).

</details>

5. Consulta el estado inmediatamente después de ejecutar. No confundas 1 con 2.

## Difícil

<details><summary>Pista 1 · Recuerda</summary>

La calidad de un archivo legible y el error al abrirlo son estados distintos; 1 no equivale a 2.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Compara abrir AB12 y ZX90 con intentar abrir un archivo ausente. En cuál hay datos sobre los que aplicar una regla?

</details>

<details><summary>Pista 3 · Organiza</summary>

Prepara cuatro carpetas: etiquetas válidas, A12, archivo de cero bytes y sin etiquetas.txt; registra si el archivo se abrió antes de contar.

</details>

<details><summary>Pista 4 · Estructura</summary>

Aplica la regla len(etiqueta.strip()) == 4 solo tras abrir; si falta el archivo no publiques conteos parciales.

</details>
