# 06 · Rectifica tu solución

[Capítulo](../capitulos/06-modela-muchos-a-muchos-y-herencia.md) · [Pistas](06-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Un participante</summary>

Una persona, dos talleres, dos vínculos. No copies persona con otro Id para registrarla dos veces.

</details>

<details>
<summary>Intermedia · Dos participantes</summary>

A=1,B=2, usuarios=2, Manual=2, Recursos total 3. Si B=1 omitiste enlace del segundo.

</details>

<details>
<summary>Difícil · Cursos</summary>

A=2,B=1, Manual=1, total recursos 3. Si aparecen tres usuarios, revisa que no hayas creado otro U1 al inscribirlo; verifica Id antes de guardar.

</details>

<details>
<summary>Implementación orientativa del reto intermedio</summary>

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

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
