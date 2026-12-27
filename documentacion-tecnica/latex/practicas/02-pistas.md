# 02 · Pistas progresivas

[Capítulo](../capitulos/02-prepara-la-portada-de-tu-primer-informe.md) · [Rectificación](02-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Taller

<details>
<summary>Pista 1</summary>

Los metadatos no se imprimen por sí solos.

</details>

<details>
<summary>Pista 2</summary>

Qué fecha literal no debe cambiar con el día actual?

</details>

<details>
<summary>Pista 3</summary>

Separa preámbulo de documento y portada visible.

</details>

<details>
<summary>Pista 4</summary>

Declara \title{...}, \author{...}, \date{...}; dentro de document \maketitle.

</details>

## Intermedia · Variantes

<details>
<summary>Pista 1</summary>

titlepage cambia presentación del título, no el contenido.

</details>

<details>
<summary>Pista 2</summary>

Contexto debe aparecer una vez tras portada, no duplicar título.

</details>

<details>
<summary>Pista 3</summary>

Dibuja article normal y article con opción titlepage.

</details>

<details>
<summary>Pista 4</summary>

Mantén metadatos y un maketitle por fuente; agrega sección Contexto.

</details>

## Difícil · Diagnóstico

<details>
<summary>Pista 1</summary>

Portada ausente o fecha móvil son causas independientes.

</details>

<details>
<summary>Pista 2</summary>

Definir title/author/date basta para mostrar? \today conserva 7 julio?

</details>

<details>
<summary>Pista 3</summary>

Comprueba si existe maketitle y qué argumento contiene date.

</details>

<details>
<summary>Pista 4</summary>

Agrega maketitle dentro de document; sustituye \today por fecha fija.

</details>

<details><summary>Ayuda del ensayo guiado anterior</summary>

[Volver al capítulo](../capitulos/02-prepara-la-portada-de-tu-primer-informe.md)

Modifica solo la opción de clase y las tres líneas de metadatos. Conserva `\maketitle` después de `\begin{document}` y no agregues `\newpage` para forzar la portada.

Si el PDF aún muestra el resultado anterior, revisa primero si la compilación terminó sin error y abre el archivo de la carpeta correcta.

[Rectifica tu solución](02-rectifica-tu-solucion.md)

</details>
