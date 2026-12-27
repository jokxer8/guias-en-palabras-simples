# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-modela-muchos-a-muchos-y-herencia.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Dos vínculos distintos en tabla de unión; un solo participante.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Curso primero 2, segundo 1; manuales 1; tabla unión 3 relaciones y discriminador TPH distingue subtipos.

**Diagnóstico orientativo:** Dos inscripciones crean dos entidades duplicadas: revisa si reutilizas la misma instancia y claves; no forzar nuevas filas.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
