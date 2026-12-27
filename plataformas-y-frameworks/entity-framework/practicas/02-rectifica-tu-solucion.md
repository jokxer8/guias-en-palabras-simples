# 02 · Rectifica tu solución

[Capítulo](../capitulos/02-crea-tu-primer-modelo-y-consulta.md) · [Pistas](02-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Ficha</summary>

Se espera una Regla; un contexto posterior en otra base no es evidencia. Si no dispones LocalDB, predice sin afirmar inserción.

</details>

<details>
<summary>Intermedia · Herramientas</summary>

Se esperan dos nombres en cualquier orden, recuento 2; claves distintas. Si count 0, verifica cadena/base/guardado, no fuerces orden.

</details>

<details>
<summary>Difícil · Nombre igual</summary>

Dos nombres iguales, Id distintos (no presupongas números concretos). Cero filas puede ser ausencia de confirmación o base errónea. En la ficha ficticia del capítulo consta un cambio confirmado pero los nombres de catálogo de escritura y lectura difieren. Revisa la misma cadena en los dos contextos antes de repetir la inserción. En una copia aislada, confirma dos altas y comprueba dos claves distintas con el mismo título. No presupongas que la confirmación de una fila implica dos guardadas ni que cero filas significa pérdida.

</details>

<details>
<summary>Implementación orientativa del reto intermedio</summary>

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

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
