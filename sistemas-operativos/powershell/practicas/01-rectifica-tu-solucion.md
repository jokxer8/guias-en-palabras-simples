# 01 · Rectifica tu solución

[Capítulo](../capitulos/01-reconoce-la-consola-y-sus-objetos.md) · [Pistas](01-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Tamaños</summary>

En la carpeta propia con los dos archivos, ejecuta:
~~~powershell
Get-ChildItem -LiteralPath . -File | Sort-Object Name | Select-Object Name, Length
~~~
En orden: nota.txt 2, vacio.txt 0. Sin -File entrarían carpetas. Comprueba que los archivos siguen intactos y que no añadiste un salto al texto.

</details>

<details>
<summary>Intermedia · Proyección</summary>

Ejecuta el mismo comando cambiando únicamente la última parte:
~~~powershell
Get-ChildItem -LiteralPath . -File | Sort-Object Name | Select-Object Name
~~~
nota.txt, vacio.txt, z.txt; z.txt mide 3 aunque no se muestre. Verifica reejecutando vista completa, no vuelve a crearse ni modifica archivos.

</details>

<details>
<summary>Difícil · Inventario</summary>

Ejecuta la consulta de versión y la de propiedades del ejemplo guiado, una línea por orden. Se esperan nota.txt=2, vacio.txt=0, z.txt=3, ordenados por nombre. AB y CD podrían tener igual tamaño sin igual contenido; la tabla de longitudes no muestra esos contenidos. Si usaste archivo con salto, explica la diferencia; no alteres los ficheros para ocultarla.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

El nuevo archivo debe aparecer con Length igual a 0. Mostrar únicamente Name no altera el archivo, solo las propiedades de salida que se presentan.

Si no coincide, vuelve al ejemplo inicial y verifica el contexto antes de repetir el cambio.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
