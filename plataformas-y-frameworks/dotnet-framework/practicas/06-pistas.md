# 06 · Pistas graduales

[← Capítulo](../capitulos/06-lee-archivos-rutas-y-zip.md) · [Capítulos](../capitulos/README.md)

Abre una pista cada vez, después de intentar los tres retos. Escribe qué cambiaste antes de abrir otra.

<details><summary>Pista 1 · Recuerda una regla</summary>

`Path.Combine`, `File.WriteAllText`, `ReadAllText` y ZipFile; comparar contenido no solo nombres.

</details>

<details><summary>Pista 2 · Haz una pregunta</summary>

Compara el dato que entra y el dato que sale del reto fácil. En el intermedio, identifica primero los casos normales y de borde. En el difícil, qué dato o estado cambia y cuál debe conservarse?

</details>

<details><summary>Pista 3 · Organiza el problema</summary>

Para el reto intermedio, separa pasos siguiendo estas ayudas originales:

1. Reutiliza la estructura de carpetas del ejemplo con un nombre nuevo generado.
2. Ejecuta WriteAllText para cada archivo, y ReadAllText para comparar cada par por separado.
3. No alteres la fuente ni reutilices un destino.

Para el reto difícil prepara tabla de casos con entrada, predicción, resultado observado y explicación; antes de corregir el problema intenta reproducirlo con una sola condición distinta.

</details>

<details><summary>Pista 4 · Ensaya una estructura parcial</summary>

Fácil e intermedia: empieza con los datos del enunciado; aplica solo la regla central, recoge el resultado y cambia una entrada. Para la incidencia del reto difícil, revisa: ZIP falla porque destino existe o está dentro del origen: revisa rutas, usa destino único, no borres nada automático. No copies la solución; prueba una hipótesis cada vez.

</details>

[Rectifica tu solución](06-rectifica-tu-solucion.md)
