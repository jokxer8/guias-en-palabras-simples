# 11 · Pistas progresivas

[Capítulo](../capitulos/11-separa-dependencias-y-diseno.md) · [Rectificación](11-rectifica-tu-solucion.md)

Abre una a la vez e intenta de nuevo antes de seguir.

## Fácil · Dos proveedores

<details>
<summary>Pista 1</summary>

El contrato es una pregunta al proveedor.

</details>

<details>
<summary>Pista 2</summary>

Qué operandos cambia cada caso?

</details>

<details>
<summary>Pista 3</summary>

Traza Obtener antes de multiplicar.

</details>

<details>
<summary>Pista 4</summary>

new Pedido(new PrecioFijo(___)); repite con otro dato.

</details>

## Intermedia · Proveedor sin costo

<details>
<summary>Pista 1</summary>

Cero es un entero válido.

</details>

<details>
<summary>Pista 2</summary>

Qué método retorna ese valor?

</details>

<details>
<summary>Pista 3</summary>

Compara la traza de 0 con 6.

</details>

<details>
<summary>Pista 4</summary>

PrecioFijo(___) → Obtener() → 4 × ___.

</details>

## Difícil · Origen alternativo

<details>
<summary>Pista 1</summary>

Una implementación debe ofrecer el método contratado.

</details>

<details>
<summary>Pista 2</summary>

Qué clase tendría que cambiar si Total crea el proveedor?

</details>

<details>
<summary>Pista 3</summary>

Compara el resultado para 1 y 4 con ambos.

</details>

<details>
<summary>Pista 4</summary>

class PrecioPromocion : IPrecio { public int Obtener() { return ___; } }

</details>
