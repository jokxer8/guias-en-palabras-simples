# 03 · Pistas progresivas

[Capítulo](../capitulos/03-anade-encabezado-y-pie.md) · [Rectificación](03-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Club

<details>
<summary>Pista 1</summary>

fancyhf limpia campos; thepage devuelve contador.

</details>

<details>
<summary>Pista 2</summary>

Qué posiciones corresponden a arriba izquierda y abajo centro?

</details>

<details>
<summary>Pista 3</summary>

Dibuja dos hojas con encabezado idéntico y cifras que avanzan.

</details>

<details>
<summary>Pista 4</summary>

Pagestyle fancy; fancyhf{}; lhead{Club de lectura}; cfoot{\thepage}.

</details>

## Intermedia · Bitácora

<details>
<summary>Pista 1</summary>

Agregar página debe avanzar contador automáticamente.

</details>

<details>
<summary>Pista 2</summary>

Qué números tendrán tres páginas?

</details>

<details>
<summary>Pista 3</summary>

Marca rhead y lfoot; añade tercera página mediante newpage como enseñado.

</details>

<details>
<summary>Pista 4</summary>

\rhead{Estación}, \lfoot{\thepage}; evita numerar texto.

</details>

## Difícil · Inconsistencias

<details>
<summary>Pista 1</summary>

Campos previos pueden permanecer si no se limpian; texto "1" no es contador.

</details>

<details>
<summary>Pista 2</summary>

Qué comando evita repeticiones involuntarias?

</details>

<details>
<summary>Pista 3</summary>

Traza primero limpieza, luego asignaciones, y compara ambas páginas.

</details>

<details>
<summary>Pista 4</summary>

Aplica \fancyhf{} antes de configurar cada campo; usa \thepage.

</details>

<details><summary>Ayuda del ensayo guiado anterior</summary>

[Volver al capítulo](../capitulos/03-anade-encabezado-y-pie.md)

Después de `\fancyhf{}` deja solo la instrucción de encabezado izquierdo. Para mover el número, cambia `[C]` por `[R]` en `\fancyfoot`; no reemplaces `\thepage` por un número fijo.

Si el PDF aún muestra el resultado anterior, revisa primero si la compilación terminó sin error y abre el archivo de la carpeta correcta.

[Rectifica tu solución](03-rectifica-tu-solucion.md)

</details>
