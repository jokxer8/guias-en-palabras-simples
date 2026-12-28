# 10 · Pistas progresivas

[Capítulo](../capitulos/10-consulta-datos-con-ado-net-parametrizado.md) · [Rectificación](10-rectifica-tu-solucion.md)

Abre una pista a la vez, solo si la necesitas. Intenta de nuevo antes de avanzar.

## Fácil · Umbral

<details>
<summary>Pista 1</summary>

La comparación incluye el igual.

</details>

<details>
<summary>Pista 2</summary>

Cuáles cantidades están entre 1 y 4?

</details>

<details>
<summary>Pista 3</summary>

Coteja cada una de las tres filas con ambos límites.

</details>

<details>
<summary>Pista 4</summary>

WHERE Cantidad ___ @minimo; Value = ___; conserva ORDER BY.

</details>

## Intermedia · Cero y ausencia

<details>
<summary>Pista 1</summary>

SQL = compara igualdad, no asigna una variable C#.

</details>

<details>
<summary>Pista 2</summary>

Hay una fila con cantidad cero en la preparación?

</details>

<details>
<summary>Pista 3</summary>

Traza las tres filas una por una con los dos valores.

</details>

<details>
<summary>Pista 4</summary>

SELECT Nombre, Cantidad FROM Material WHERE Cantidad ___ @minimo ORDER BY Nombre; decide operador.

</details>

## Difícil · Consulta de texto

<details>
<summary>Pista 1</summary>

Nombre es texto, Cantidad es entero.

</details>

<details>
<summary>Pista 2</summary>

Los dos nombres propuestos son exactamente iguales?

</details>

<details>
<summary>Pista 3</summary>

Comprueba el WHERE y el valor que asignas en cada vuelta.

</details>

<details>
<summary>Pista 4</summary>

WHERE Nombre = @nombre; Parameters.Add("@nombre", SqlDbType.___, 30).Value = ___; completa tú.

</details>

