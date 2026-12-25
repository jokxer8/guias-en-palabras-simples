# Rectifica tu solución · 03

[← Capítulo 03](../capitulos/03-comprende-convenciones-y-anotaciones.md)

La clase puede llamarse Material y llevar `[Table("Materiales")]`. En Numero entero se coloca `[Key]`; Etiqueta de tipo string lleva `[Column("Rotulo")]` y `[MaxLength(15)]`. Cambia el conjunto a DbSet<Material>, registra la etiqueta Regla y consulta con otro contexto. Espera Numero como clave generada, Rotulo como columna de texto limitada a 15 y Regla como valor de la propiedad Etiqueta. Anota el nombre de base y distingue predicción, lectura confirmada e inspección real.
