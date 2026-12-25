# Rectifica tu solución · 04

[← Capítulo 04](../capitulos/04-define-reglas-con-fluent-api.md)

La llamada es `modelo.Entity<Equipo>().Property(e => e.Codigo).IsRequired().HasMaxLength(5);`. Con Add y GetValidationResult se esperan True para AB123, False para ABC123 y False para null. Quita las dos entidades inválidas antes de SaveChanges; en una base nueva debes recuperar solo AB123. Registra el nombre único de base, versión de EF6, destino Framework y evidencia; si no tienes LocalDB deja las pruebas pendientes. Esto comprueba validación EF6, no una inserción inválida rechazada directamente por SQL Server.
