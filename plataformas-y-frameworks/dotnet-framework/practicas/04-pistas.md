# 04 · Pistas progresivas

[Capítulo](../capitulos/04-organiza-datos-con-colecciones-tipos-y-linq.md) · [Rectificación](04-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Selección

<details>
<summary>Pista 1</summary>

Where limita; OrderBy ordena.

</details>

<details>
<summary>Pista 2</summary>

Qué valores de 4,1,7 son mayores de 3?

</details>

<details>
<summary>Pista 3</summary>

Separa original y resultado consultado.

</details>

<details>
<summary>Pista 4</summary>

lista.Where(n=>n>3).OrderBy(n=>n); cuenta consulta.

</details>

## Intermedia · Vacío

<details>
<summary>Pista 1</summary>

Menor estricto excluye el propio límite.

</details>

<details>
<summary>Pista 2</summary>

12,3,8,1,5: cuáles <6? cuáles <1?

</details>

<details>
<summary>Pista 3</summary>

Haz dos consultas con límites distintos sin cambiar lista.

</details>

<details>
<summary>Pista 4</summary>

Where con n<limite, OrderBy y Count sobre consulta, no lista.

</details>

## Difícil · Diagnóstico

<details>
<summary>Pista 1</summary>

Consulta y colección pueden contener distintos valores.

</details>

<details>
<summary>Pista 2</summary>

8,2,8,0,1: <=2 conserva qué valores?

</details>

<details>
<summary>Pista 3</summary>

Registra 0,1,2 y caso -1 sin resultados; original conserva ambos 8.

</details>

<details>
<summary>Pista 4</summary>

Itera la consulta filtrada/ordenada, no lista; Count de esa consulta.

</details>
