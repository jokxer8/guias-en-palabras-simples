# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-crea-tu-primer-modelo-y-consulta.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Una ficha recuperada si SaveChanges se completó; nombre único de catálogo registrado.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Dos filas con claves distintas; sin OrderBy no hay garantía de orden. No usar base real.

**Diagnóstico orientativo:** Se recupera cero tras agregar objeto: revisa SaveChanges, conexión y contexto nuevo; no presupongas pérdida.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
