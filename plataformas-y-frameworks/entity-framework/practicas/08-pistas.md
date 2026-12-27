# 08 · Pistas graduales

[← Capítulo](../capitulos/08-consulta-proyecta-y-distingue-seguimiento.md) · [Capítulos](../capitulos/README.md)

Abre una pista cada vez, después de intentar los tres retos. Escribe qué cambiaste antes de abrir otra.

<details><summary>Pista 1 · Recuerda una regla</summary>

Where filtra, Select proyecta, ToList materializa, AsNoTracking no registra esas entidades.

</details>

<details><summary>Pista 2 · Haz una pregunta</summary>

Compara el dato que entra y el dato que sale del reto fácil. En el intermedio, identifica primero los casos normales y de borde. En el difícil, qué dato o estado cambia y cuál debe conservarse?

</details>

<details><summary>Pista 3 · Organiza el problema</summary>

Para el reto intermedio, separa pasos siguiendo estas ayudas originales:

1. Cambia la siembra por tres fichas.
2. >= incluye el valor tres; Select(f => f.Titulo) devuelve textos.
3. Materializa y cuenta filas, luego compara el rastreador.

Para el reto difícil prepara tabla de casos con entrada, predicción, resultado observado y explicación; antes de corregir el problema intenta reproducirlo con una sola condición distinta.

</details>

<details><summary>Pista 4 · Ensaya una estructura parcial</summary>

Fácil e intermedia: empieza con los datos del enunciado; aplica solo la regla central, recoge el resultado y cambia una entrada. Para la incidencia del reto difícil, revisa: AsNoTracking devuelve entidades pero se cree que impide escrituras: distingue seguimiento de permisos; verifica contexto antes de cambiar. No copies la solución; prueba una hipótesis cada vez.

</details>

[Rectifica tu solución](08-rectifica-tu-solucion.md)
