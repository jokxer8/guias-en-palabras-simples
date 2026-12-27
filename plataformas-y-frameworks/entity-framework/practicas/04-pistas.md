# 04 · Pistas graduales

[← Capítulo](../capitulos/04-define-reglas-con-fluent-api.md) · [Capítulos](../capitulos/README.md)

Abre una pista cada vez, después de intentar los tres retos. Escribe qué cambiaste antes de abrir otra.

<details><summary>Pista 1 · Recuerda una regla</summary>

`Property(...).IsRequired().HasMaxLength(...)` configura el modelo; no equivale a ejecución real.

</details>

<details><summary>Pista 2 · Haz una pregunta</summary>

Compara el dato que entra y el dato que sale del reto fácil. En el intermedio, identifica primero los casos normales y de borde. En el difícil, qué dato o estado cambia y cuál debe conservarse?

</details>

<details><summary>Pista 3 · Organiza el problema</summary>

Para el reto intermedio, separa pasos siguiendo estas ayudas originales:

- Configura Entity<Equipo> y selecciona su propiedad con una lambda.
- El límite es inclusivo: cinco caracteres sí caben, seis no.
- No guardes datos inválidos: agrega, valida y retira solo los aún no persistidos.
- Usa otro contexto para recuperar el dato.

Para el reto difícil prepara tabla de casos con entrada, predicción, resultado observado y explicación; antes de corregir el problema intenta reproducirlo con una sola condición distinta.

</details>

<details><summary>Pista 4 · Ensaya una estructura parcial</summary>

Fácil e intermedia: empieza con los datos del enunciado; aplica solo la regla central, recoge el resultado y cambia una entrada. Para la incidencia del reto difícil, revisa: Se acepta código largo al inspeccionar objeto: valida explícitamente antes de SaveChanges y distingue del esquema. No copies la solución; prueba una hipótesis cada vez.

</details>

[Rectifica tu solución](04-rectifica-tu-solucion.md)
