# Rectifica tu solución · Capítulo 02

[← Capítulo](../capitulos/02-crea-tu-primer-modelo-y-consulta.md) · [Pistas](02-pistas.md)

En la estructura del capítulo usa `public class Herramienta` con propiedades `public int Id { get; set; }` y `public string Nombre { get; set; }`. Cambia `DbSet<Obra> Obras` por `DbSet<Herramienta> Herramientas`. Mantén el constructor y la base local única. Sustituye el bloque de escritura por:

~~~csharp
using (var db = new TallerContext(conexion))
{
    db.Herramientas.Add(new Herramienta { Nombre = "Llave inglesa" });
    db.Herramientas.Add(new Herramienta { Nombre = "Alicate" });
    db.SaveChanges();
}
~~~

En la segunda sesión recorre `db.Herramientas` e imprime la propiedad Nombre en vez de Titulo. El resultado esperado contiene los dos nombres exactamente una vez cada uno, sin exigir orden. Si no tienes entorno, anota que es una predicción.
