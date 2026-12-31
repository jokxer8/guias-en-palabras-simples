# 07 · Pistas progresivas

[Capítulo](../capitulos/07-pipes-filtros-y-ordenamiento.md) · [Rectificación](07-rectifica-tu-solucion.md)

Abre una ayuda a la vez.

## Fácil · Huerto

<details>
<summary>Pista 1</summary>

El límite pertenece al conjunto si la condición lo incluye.

</details>

<details>
<summary>Pista 2</summary>

Qué registro tiene exactamente un cupo?

</details>

<details>
<summary>Pista 3</summary>

Traza fuente, resultado filtrado y nombre presentado por separado.

</details>

<details>
<summary>Pista 4</summary>

Completa filter(t => t.cupos __ minimo), después aplica la pipe en la interpolación.

</details>

## Intermedia · Biblioteca

<details>
<summary>Pista 1</summary>

El primer comparador decide por cupos; el segundo solo resuelve empate.

</details>

<details>
<summary>Pista 2</summary>

Qué sucede con dos Mapas si se comparan por nombre?

</details>

<details>
<summary>Pista 3</summary>

Calcula primero el orden por cupos y luego las claves del grupo igual; compara con la fuente.

</details>

<details>
<summary>Pista 4</summary>

En sort((a,b) => a.cupos-b.cupos || __) completa el criterio secundario.

</details>

## Difícil · Horario

<details>
<summary>Pista 1</summary>

sort modifica el receptor, filter produce otro arreglo.

</details>

<details>
<summary>Pista 2</summary>

Qué ocurre con 5 y 3 si la comparación solo devuelve cero?

</details>

<details>
<summary>Pista 3</summary>

Prueba por separado la fuente, el caso exacto a 10 y el empate a 2.

</details>

<details>
<summary>Pista 4</summary>

Comienza con lista.filter(t => t.cupos __ minimo).sort(...); aún decide comparadores y signo.

</details>
