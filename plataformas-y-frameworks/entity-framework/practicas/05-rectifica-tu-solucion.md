# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Dos libros tienen Id del segundo estante; primero puede no tener hijos.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Recuentos 2 y 1, fichas 1 y ausencia para otro; FK inexistente detectada y no insertada.

**Diagnóstico orientativo:** Aparecen libros duplicados al consultar: revisa vínculo, claves y carga; no agregues duplicados para compensar.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
