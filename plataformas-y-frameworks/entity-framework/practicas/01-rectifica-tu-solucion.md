# 01 · Rectifica tu solución

[← Capítulo](../capitulos/01-distingue-entidad-contexto-y-orm.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Dos filas con Id distinto pueden compartir título; objeto no equivale a fila persistida.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

| Id | Nombre |
|---:|---|
| 1 | Martillo |
| 2 | Martillo |

Cada fila se corresponde con una entidad diferente. Crear un objeto en memoria no crea una fila; el contexto tiene que confirmar el cambio con el motor. Una nueva sesión debe permitir recuperar los datos de la misma base, si se guardaron correctamente.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Solo dos persistidos se recuperan si guardado correcto; el tercero en memoria no se prueba persistido.

**Diagnóstico orientativo:** Una ficha visible en pantalla desaparece al reabrir: comprueba si se guardó y si la consulta usa la misma base.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
