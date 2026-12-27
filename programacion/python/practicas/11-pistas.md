# Pistas progresivas · Capítulo 11

[← Capítulo](../capitulos/11-guarda-datos-en-json.md)

Abre una pista a la vez y vuelve a intentarlo antes de pasar a la siguiente. Registra la ayuda utilizada.

## Fácil · Guarda un catálogo

<details>
<summary>Pista 1</summary>

Una lista agrupa registros.

</details>

<details>
<summary>Pista 2</summary>

El catálogo contiene dos registros con nombre y dato asociado: cada registro puede representarse por un diccionario.

</details>

<details>
<summary>Pista 3</summary>

Crea una lista de dos diccionarios, escribe y luego lee.

</details>

<details>
<summary>Pista 4</summary>

`json.dump` en modo x; `json.load` en modo r.

</details>

## Intermedia · Distingue documentos

<details>
<summary>Pista 1</summary>

Validez sintáctica y tipo son distintos.

</details>

<details>
<summary>Pista 2</summary>

Una lista [] es válida, pero qué debe suceder si el archivo solo tiene una llave de apertura?

</details>

<details>
<summary>Pista 3</summary>

Comprueba el tipo tras la lectura; separa los errores.

</details>

<details>
<summary>Pista 4</summary>

`json.load`, `isinstance(datos, list)`, excepciones concretas.

</details>

## Difícil · Valida la estructura de un informe

<details>
<summary>Pista 1</summary>

Una lista válida puede contener distintos tipos.

</details>

<details>
<summary>Pista 2</summary>

Si el elemento es texto «Lápiz» y no diccionario, por qué buscar la clave producto no demostraría la estructura correcta?

</details>

<details>
<summary>Pista 3</summary>

Cuenta elementos aceptados/rechazados solo cuando el documento sea una lista.

</details>

<details>
<summary>Pista 4</summary>

Dentro del recorrido completa `isinstance(registro, ___) and ___ in registro`. Decide qué tipo puedes consultar con seguridad y qué clave exige el contrato.

</details>

[Rectifica tu solución](11-rectifica-tu-solucion.md)
