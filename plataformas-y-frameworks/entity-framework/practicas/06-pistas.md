# 06 · Pistas graduales

[← Capítulo](../capitulos/06-modela-muchos-a-muchos-y-herencia.md) · [Capítulos](../capitulos/README.md)

Abre una pista cada vez, después de intentar los tres retos. Escribe qué cambiaste antes de abrir otra.

<details><summary>Pista 1 · Recuerda una regla</summary>

Muchos a muchos usa unión; TPH distingue subclases en tabla compartida.

</details>

<details><summary>Pista 2 · Haz una pregunta</summary>

Compara el dato que entra y el dato que sale del reto fácil. En el intermedio, identifica primero los casos normales y de borde. En el difícil, qué dato o estado cambia y cuál debe conservarse?

</details>

<details><summary>Pista 3 · Organiza el problema</summary>

Para el reto intermedio, separa pasos siguiendo estas ayudas originales:

1. Inicializa la colección de cada taller con una lista de participantes; reutiliza la misma instancia cuando es la misma persona.
2. Añade dos talleres al contexto, no crees copias de participantes.
3. Cuenta las asociaciones por nombre y usa OfType para contar manuales.

Para el reto difícil prepara tabla de casos con entrada, predicción, resultado observado y explicación; antes de corregir el problema intenta reproducirlo con una sola condición distinta.

</details>

<details><summary>Pista 4 · Ensaya una estructura parcial</summary>

Fácil e intermedia: empieza con los datos del enunciado; aplica solo la regla central, recoge el resultado y cambia una entrada. Para la incidencia del reto difícil, revisa: Dos inscripciones crean dos entidades duplicadas: revisa si reutilizas la misma instancia y claves; no forzar nuevas filas. No copies la solución; prueba una hipótesis cada vez.

</details>

[Rectifica tu solución](06-rectifica-tu-solucion.md)
