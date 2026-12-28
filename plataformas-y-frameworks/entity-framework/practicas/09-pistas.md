# 09 · Pistas progresivas

[Capítulo](../capitulos/09-gestiona-cambios-estados-y-transacciones.md) · [Rectificación](09-rectifica-tu-solucion.md)

Abre una pista a la vez, solo si la necesitas. Intenta de nuevo antes de avanzar.

## Fácil · Estados

<details>
<summary>Pista 1</summary>

Add marca intención y guardar confirma.

</details>

<details>
<summary>Pista 2</summary>

Qué objeto modificas antes de inspeccionar su estado?

</details>

<details>
<summary>Pista 3</summary>

Anota estado antes de guardar, después y al cambiar cantidad.

</details>

<details>
<summary>Pista 4</summary>

db.Entry(a).State → ___; DetectChanges después de modificar -> ___; completa.

</details>

## Intermedia · Cancelación

<details>
<summary>Pista 1</summary>

La transacción abarca dos SaveChanges.

</details>

<details>
<summary>Pista 2</summary>

Se solicitó cancelar en cuál caso?

</details>

<details>
<summary>Pista 3</summary>

Dibuja antes, dentro, y después de cerrar contexto.

</details>

<details>
<summary>Pista 4</summary>

if (confirmar) tx.___; else tx.___; comprueba lectura externa.

</details>

## Difícil · Interrupción

<details>
<summary>Pista 1</summary>

El primer SaveChanges no confirma una transacción externa.

</details>

<details>
<summary>Pista 2</summary>

Qué mitad se hizo antes de cancelar?

</details>

<details>
<summary>Pista 3</summary>

No consultes el objeto en memoria: lee después de cerrar db y tx.

</details>

<details>
<summary>Pista 4</summary>

Tras primer guardado, tx.___; omite el resto del bloque; deja intacta la lectura final.

</details>

