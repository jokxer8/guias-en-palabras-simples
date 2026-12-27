# 14 · Pistas progresivas

[Capítulo](../capitulos/14-practica-avanzada-comando-de-revision-auditable.md) · [Rectificación](14-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Plan

<details>
<summary>Pista 1</summary>

WhatIf no debe crear CSV; destino debe estar fuera de origen.

</details>

<details>
<summary>Pista 2</summary>

Qué debe ocurrir con dos archivos y destino nuevo?

</details>

<details>
<summary>Pista 3</summary>

Define comprobaciones existencia de destino y origen intacto.

</details>

<details>
<summary>Pista 4</summary>

Primero simula con WhatIf; luego caso normal distinto y verifica CSV.

</details>

## Intermedia · Extensión

<details>
<summary>Pista 1</summary>

La columna Extension proviene de FileInfo.

</details>

<details>
<summary>Pista 2</summary>

Define a.txt,b.csv,c.log, qué extensiones se leen?

</details>

<details>
<summary>Pista 3</summary>

Prepara tabla Name,Length,Extension y destino nuevo.

</details>

<details>
<summary>Pista 4</summary>

Añade Extension a Select-Object antes de exportación y conserva ShouldProcess.

</details>

## Difícil · Tres casos

<details>
<summary>Pista 1</summary>

La ruta ocupada exige rechazo antes de exportar.

</details>

<details>
<summary>Pista 2</summary>

Distingue destino libre en WhatIf, ocupado y nuevo válido.

</details>

<details>
<summary>Pista 3</summary>

Anota contenido centinela del destino ocupado y archivos fuente.

</details>

<details>
<summary>Pista 4</summary>

Ejecuta en copias separadas; compara contenido antes/después y solo registra Pester si lo ejecutaste.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Volver al enunciado](../capitulos/14-practica-avanzada-comando-de-revision-auditable.md)

1. Cambia solo la lista de propiedades a Name,Length,Extension, no la lógica de seguridad.
2. Prueba primero WhatIf con un archivo de salida inexistente; comprueba existencia con Test-Path.
3. Evita reutilizar rutas de salida entre casos distintos; emplea TestDrive: en Pester.
4. Comprueba errores y no sobrescritura, no solo un mensaje de éxito. Registra la versión real y resultados.

</details>
