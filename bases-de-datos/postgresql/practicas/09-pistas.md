# Pistas · 09 · Exporta un CSV y separa la entrada de la consulta

[Regresa al enunciado](../capitulos/09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md) · [Rectifica después del intento](09-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

PREPARE separa valor del SQL

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué estaciones cumplen mínimo3?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Ejecuta parámetro y registra orden

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): EXECUTE minimo_plazas_lab09(___)

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

copy escribe archivo cliente

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál consulta debe producir el mismo resultado?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Usa mínimo3 y compara encabezado y filas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): \copy (SELECT ... WHERE plazas>=3 ORDER BY nombre) TO 'archivo-nuevo.csv' WITH (FORMAT csv, HEADER true)

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Una consulta vacía puede ser válida

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasa con mínimo5?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara resultado y CSV de encabezado únicamente

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`EXECUTE minimo_plazas_lab09(___)`: elige el mínimo distinto del caso anterior; distingue cero filas de un error real.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Enunciado](../capitulos/09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md)

Cambia el argumento de EXECUTE. En la exportación cambia también el número de la condición y usa otro nombre de archivo para no sobrescribir la primera prueba.

</details>
