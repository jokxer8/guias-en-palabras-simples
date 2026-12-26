# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-modela-muchos-a-muchos-y-herencia.md) · [Pistas](06-pistas.md)

En el primer using de Main sustituye la creación de datos por:

~~~csharp
var p1 = new Participante { Nombre = "Alicia" };
var p2 = new Participante { Nombre = "Bruno" };
db.Talleres.Add(new Taller { Nombre = "A",
    Participantes = new List<Participante> { p1 } });
db.Talleres.Add(new Taller { Nombre = "B",
    Participantes = new List<Participante> { p1, p2 } });
db.Recursos.Add(new Manual { Titulo = "M1", Paginas = 4 });
db.Recursos.Add(new Manual { Titulo = "M2", Paginas = 6 });
db.Recursos.Add(new Recurso { Titulo = "Tarjeta" });
db.SaveChanges();
~~~

En el segundo using cuenta los vínculos:

~~~csharp
Console.WriteLine(db.Talleres.Include(t => t.Participantes).Single(t => t.Nombre == "A").Participantes.Count);
Console.WriteLine(db.Talleres.Include(t => t.Participantes).Single(t => t.Nombre == "B").Participantes.Count);
Console.WriteLine(db.Recursos.Count());
Console.WriteLine(db.Recursos.OfType<Manual>().Count());
~~~

Include carga los participantes sin depender de carga diferida. Resultados esperados: 1, 2, 3, 2. Dos personas únicas generan tres vínculos; tres recursos incluyen dos manuales.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.
