# 05 · Rectifica tu solución

[Capítulo](../capitulos/05-filtra-objetos-y-exporta-csv.md) · [Pistas](05-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Tope</summary>

X y Z, dos elementos. Si solo X, usaste -lt; si incluye Y, revisa la dirección de comparación.

</details>

<details>
<summary>Intermedia · Exportación</summary>

CSV tiene A, B y dos filas de datos; C excluido. No cuentes encabezado como fila. Registra ruta, y no fuerces sobreescritura.

</details>

<details>
<summary>Difícil · Comparación</summary>

Dos y cuatro filas. Una comparación textual puede colocar 10 antes de 5; convierte y contrasta simultáneamente el origen (cuatro registros).

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

Usa `Where-Object { $_.Cantidad -le 5 }` y añade `$releidos.Nombre` al final. Verifica `Filas: 2`; la lista de nombres debe mostrar Papel y Tijeras, en ese orden. Lápices no se exporta.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
