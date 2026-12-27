# 06 · Pistas progresivas

[Capítulo](../capitulos/06-lee-archivos-rutas-y-zip.md) · [Rectificación](06-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Lectura

<details>
<summary>Pista 1</summary>

Ruta de práctica debe ser nueva y no existente.

</details>

<details>
<summary>Pista 2</summary>

Qué texto se escribe en nota.txt?

</details>

<details>
<summary>Pista 3</summary>

Conserva ruta y contenido antes de leer.

</details>

<details>
<summary>Pista 4</summary>

Usa Path.Combine(carpeta,"nota.txt"), File.WriteAllText y ReadAllText solo en copia nueva.

</details>

## Intermedia · ZIP

<details>
<summary>Pista 1</summary>

Archivo comprimido no debe estar dentro del origen.

</details>

<details>
<summary>Pista 2</summary>

Qué dos contenidos esperas recuperar?

</details>

<details>
<summary>Pista 3</summary>

Traza origen, destino ZIP fuera y carpeta extracción nueva.

</details>

<details>
<summary>Pista 4</summary>

Usa ZipFile.CreateFromDirectory y ExtractToDirectory; lee ambos textos.

</details>

## Difícil · Destino

<details>
<summary>Pista 1</summary>

ZIP ya existente o dentro del origen es conflicto, no orden de borrar.

</details>

<details>
<summary>Pista 2</summary>

Qué comprobar antes de comprimir?

</details>

<details>
<summary>Pista 3</summary>

Prepara dos notas A y B, conserva ambas rutas y centinela de un ZIP previo.

</details>

<details>
<summary>Pista 4</summary>

Comprueba destino no existente y externo; elige otro si hay conflicto.

</details>
