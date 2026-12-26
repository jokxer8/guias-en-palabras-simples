# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) · [Pistas](05-pistas.md)

En Main conserva la conexión única y el inicializador. En el primer bloque using, cambia el contenido por:

~~~csharp
var a = new Estante { Nombre = "A" };
var b = new Estante { Nombre = "B" };
db.Estantes.Add(a);
db.Estantes.Add(b);
db.Libros.Add(new Libro { Titulo = "L1", Estante = a });
db.Libros.Add(new Libro { Titulo = "L2", Estante = a });
db.Libros.Add(new Libro { Titulo = "L3", Estante = a });
db.Libros.Add(new Libro { Titulo = "L4", Estante = b });
db.Fichas.Add(new Ficha { Estante = a, Codigo = "FA" });
db.SaveChanges();
idA = a.Id;
idB = b.Id;
~~~

Declara int idA e int idB antes del primer bloque (en lugar de id). En el segundo bloque:

~~~csharp
Console.WriteLine(db.Libros.Count(l => l.EstanteId == idA));
Console.WriteLine(db.Libros.Count(l => l.EstanteId == idB));
Console.WriteLine(db.Fichas.Count());
Console.WriteLine(db.Fichas.Any(f => f.Id == idB));
~~~

Esperamos 3, 1, 1 y False. B no es inválido: la ficha es opcional.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.
