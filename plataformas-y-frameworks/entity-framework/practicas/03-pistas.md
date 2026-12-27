# 03 · Pistas progresivas

[Capítulo](../capitulos/03-comprende-convenciones-y-anotaciones.md) · [Rectificación](03-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Clave

<details>
<summary>Pista 1</summary>

EF6 puede inferir Id, pero Codigo requiere regla explícita.

</details>

<details>
<summary>Pista 2</summary>

Cómo indicas que Codigo es clave?

</details>

<details>
<summary>Pista 3</summary>

Dibuja entidad y tabla EquipoLab, identifica campo clave.

</details>

<details>
<summary>Pista 4</summary>

[Table("EquipoLab")] sobre clase y [Key] sobre Codigo.

</details>

## Intermedia · Etiqueta

<details>
<summary>Pista 1</summary>

Table nombra tabla y Column nombra columna.

</details>

<details>
<summary>Pista 2</summary>

La propiedad Etiqueta se guardará bajo qué nombre?

</details>

<details>
<summary>Pista 3</summary>

Traza Numero→clave, Etiqueta→Rotulo, límite 15.

</details>

<details>
<summary>Pista 4</summary>

[Key] Numero, [Column("Rotulo"),MaxLength(15)] Etiqueta, [Table("Materiales")].

</details>

## Difícil · Modelo

<details>
<summary>Pista 1</summary>

Numero no debe convertirse arbitrariamente en Id si el requisito fija nombre.

</details>

<details>
<summary>Pista 2</summary>

Cómo demuestras límite 10 y columna Rotulo?

</details>

<details>
<summary>Pista 3</summary>

Registra modelo anotado, dato Aula, inspección del esquema.

</details>

<details>
<summary>Pista 4</summary>

[Key] Numero y [Column("Rotulo"),MaxLength(10)] Texto; nueva base y consulta.

</details>
