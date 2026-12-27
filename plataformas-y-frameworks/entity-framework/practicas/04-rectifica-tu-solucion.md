# 04 · Rectifica tu solución

[← Capítulo](../capitulos/04-define-reglas-con-fluent-api.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Luz admisible; Luces longitud 5 y null no. No guardar inválidos.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

La llamada es `modelo.Entity<Equipo>().Property(e => e.Codigo).IsRequired().HasMaxLength(5);`. Con Add y GetValidationResult se esperan True para AB123, False para ABC123 y False para null. Quita las dos entidades inválidas antes de SaveChanges; en una base nueva debes recuperar solo AB123. Registra el nombre único de base, versión de EF6, destino Framework y evidencia; si no tienes LocalDB deja las pruebas pendientes. Esto comprueba validación EF6, no una inserción inválida rechazada directamente por SQL Server.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

AB1 permitido, otros no; `IsRequired().HasMaxLength(3)`; comprueba validación y guardado por separado.

**Diagnóstico orientativo:** Se acepta código largo al inspeccionar objeto: valida explícitamente antes de SaveChanges y distingue del esquema.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
