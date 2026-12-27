# Pistas · 05 · Crea condicionalmente con upsert y elimina datos desechables

[Regresa al enunciado](../capitulos/05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) · [Rectifica después del intento](05-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

upsert inserta si no coincide

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Ficha51 ya existe?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Conserva sala y estado al crear caso nuevo

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): updateOne({_id:51},{$set:{estado:...},$setOnInsert:{sala:...}},{upsert:true})

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

$setOnInsert solo en inserción

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasa si cambias sala en la segunda llamada?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara sala original y estado nuevo

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): updateOne({_id:51},{$set:{estado:...},$setOnInsert:{sala:...}},{upsert:true})

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

deleteOne con ID exacto

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué debe pasar con53 y99?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee IDs52,53 antes, borra solo52 y verifica ambos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

En dos operaciones separadas: `deleteOne({_id: ___})` para el ID cuya presencia verificaste y para el inexistente. Consulta después el ID que se debía conservar.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo 05](../capitulos/05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) · [Capítulos](../capitulos/README.md)

- Usa el mismo identificador en ambas operaciones de 502. Coloca el nombre de sala dentro de `$setOnInsert` y la disponibilidad dentro de `$set`.
- Predice cuándo debes recibir upsertedCount 1 y cuándo matchedCount 1.
- Revisa el resultado de una lectura antes de eliminar y comprueba la otra ficha después.

**Resultados esperados; ejecución pendiente.**

</details>
