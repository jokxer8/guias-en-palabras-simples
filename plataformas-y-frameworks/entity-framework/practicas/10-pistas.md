# 10 · Pistas progresivas

[Capítulo](../capitulos/10-carga-relaciones-y-evita-consultas-repetidas.md) · [Rectificación](10-rectifica-tu-solucion.md)

Abre una pista a la vez, solo si la necesitas. Intenta de nuevo antes de avanzar.

## Fácil · Vacío válido

<details>
<summary>Pista 1</summary>

Un padre puede existir sin hijos.

</details>

<details>
<summary>Pista 2</summary>

Cuál colección está realmente vacía en los datos?

</details>

<details>
<summary>Pista 3</summary>

Traza padres y los hijos por cada ruta.

</details>

<details>
<summary>Pista 4</summary>

db.Estantes.___(e => e.Libros).OrderBy(...).ToList(); no quites padre vacío.

</details>

## Intermedia · Solo uno

<details>
<summary>Pista 1</summary>

Explícita permite solicitar una relación puntual.

</details>

<details>
<summary>Pista 2</summary>

Necesitas libros de A y B para atender este encargo?

</details>

<details>
<summary>Pista 3</summary>

Dibuja primero selección de padre, después carga de hijos.

</details>

<details>
<summary>Pista 4</summary>

var e = db.Estantes.Single(x => x.Nombre == ___); db.Entry(e).Collection(x => x.Libros).__();

</details>

## Difícil · Decisión por evidencia

<details>
<summary>Pista 1</summary>

Las salidas iguales no prueban que se usó la misma estrategia.

</details>

<details>
<summary>Pista 2</summary>

Qué estante daría un falso positivo si la colección no fuera cargada?

</details>

<details>
<summary>Pista 3</summary>

Conserva padre vacío y anota consultas de datos por ruta.

</details>

<details>
<summary>Pista 4</summary>

Para todos los padres, selecciona la estrategia que pide las colecciones de antemano; completa la consulta y el orden.

</details>

