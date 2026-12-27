# 05 · Pistas graduales

[← Capítulo](../capitulos/05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) · [Capítulos](../capitulos/README.md)

Abre una pista cada vez, después de intentar los tres retos. Escribe qué cambiaste antes de abrir otra.

<details><summary>Pista 1 · Recuerda una regla</summary>

Uno a muchos usa FK de padre; uno a cero/uno usa relación opcional y clave compartida del ejemplo.

</details>

<details><summary>Pista 2 · Haz una pregunta</summary>

Compara el dato que entra y el dato que sale del reto fácil. En el intermedio, identifica primero los casos normales y de borde. En el difícil, qué dato o estado cambia y cuál debe conservarse?

</details>

<details><summary>Pista 3 · Organiza el problema</summary>

Para el reto intermedio, separa pasos siguiendo estas ayudas originales:

1. Crea dos instancias Estante con nombres distintos. Guarda ambas mediante Add.
2. Asocia cada Libro mediante su propiedad Estante. Solo asocia una Ficha con A.
3. Conserva los Id después de SaveChanges y usa Count con condición y Any para comprobar cada relación.

Para el reto difícil prepara tabla de casos con entrada, predicción, resultado observado y explicación; antes de corregir el problema intenta reproducirlo con una sola condición distinta.

</details>

<details><summary>Pista 4 · Ensaya una estructura parcial</summary>

Fácil e intermedia: empieza con los datos del enunciado; aplica solo la regla central, recoge el resultado y cambia una entrada. Para la incidencia del reto difícil, revisa: Aparecen libros duplicados al consultar: revisa vínculo, claves y carga; no agregues duplicados para compensar. No copies la solución; prueba una hipótesis cada vez.

</details>

[Rectifica tu solución](05-rectifica-tu-solucion.md)
