# 03 · Rectifica tu solución

[← Capítulo](../capitulos/03-comprende-convenciones-y-anotaciones.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Clave explicita Codigo; nombre tabla EquipoLab con atributo Table, documentar comprobación real si disponible.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

La clase puede llamarse Material y llevar `[Table("Materiales")]`. En Numero entero se coloca `[Key]`; Etiqueta de tipo string lleva `[Column("Rotulo")]` y `[MaxLength(15)]`. Cambia el conjunto a DbSet<Material>, registra la etiqueta Regla y consulta con otro contexto. Espera Numero como clave generada, Rotulo como columna de texto limitada a 15 y Regla como valor de la propiedad Etiqueta. Anota el nombre de base y distingue predicción, lectura confirmada e inspección real.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Anotaciones Key, MaxLength(10), Column("Rotulo") y Table; lectura Aula, verificación esquema separada.

**Diagnóstico orientativo:** El modelo no detecta la clave personalizada: verifica atributo Key, no inventes una Id duplicada.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
