# 08 · Consulta, proyecta y distingue seguimiento

[← Capítulo 07](07-aplica-migraciones-con-respaldo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Gestiona cambios, estados y transacciones

Para consultar existencias de materiales no siempre necesitas la ficha completa. Diferenciaremos tres operaciones: seleccionar campos, leer entidades sin seguimiento y leerlas con seguimiento para una posible edición.

## Las piezas que vas a usar

- Where filtra una consulta LINQ y Select proyecta los campos elegidos. => separa el parámetro de la regla. new { f.Titulo, f.Cantidad } construye un objeto anónimo de dos propiedades; la coma separa miembros. OrderBy ordena; ToList() materializa (ejecuta y recupera) la consulta.
- Por defecto EF6 sigue entidades recuperadas para reconocer cambios que posteriormente se pueden enviar mediante SaveChanges. AsNoTracking() devuelve entidades no seguidas. No impide escribir ni representa un permiso de seguridad.
- ChangeTracker.Entries<Ficha>().Count() cuenta entidades Ficha registradas en el contexto actual. Count() es método de LINQ; Count sin paréntesis es propiedad de List. > significa mayor que; >= mayor o igual. foreach recorre los resultados; + combina textos.

### ¿Por qué?

Un reporte no necesita mantener todas las entidades ni cargar datos innecesarios.

### ¿Para qué?

Para comparar tres consultas y comprobar el seguimiento sin guardar cambios accidentales.

### ¿Cómo?

En otro proyecto .NET Framework 4.8 con EF6 y LocalDB ya disponibles, crea un catálogo ficticio con identificador irrepetible como en el capítulo 06. Predice el reporte si una ficha tiene cero unidades.

~~~csharp
using System;
using System.Data.Entity;
using System.Linq;

public class Ficha
{
    public int Id { get; set; }
    public string Titulo { get; set; }
    public int Cantidad { get; set; }
}

public class LecturaContext : DbContext
{
    public LecturaContext(string conexion) : base(conexion) { }
    public DbSet<Ficha> Fichas { get; set; }
}

class Program
{
    static void Main()
    {
        string nombre = "EF6Lecturas_" + Guid.NewGuid().ToString("N");
        string conexion = @"Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=" +
            nombre + ";Integrated Security=True";
        Console.WriteLine(nombre);
        Database.SetInitializer(new CreateDatabaseIfNotExists<LecturaContext>());

        using (var db = new LecturaContext(conexion))
        {
            db.Fichas.Add(new Ficha { Titulo = "Papel", Cantidad = 4 });
            db.Fichas.Add(new Ficha { Titulo = "Tinta", Cantidad = 0 });
            db.SaveChanges();
        }
        using (var db = new LecturaContext(conexion))
        {
            var reporte = db.Fichas.Where(f => f.Cantidad > 0)
                .Select(f => new { f.Titulo, f.Cantidad })
                .OrderBy(f => f.Titulo).ToList();
            foreach (var fila in reporte)
                Console.WriteLine(fila.Titulo + ": " + fila.Cantidad);
            Console.WriteLine(db.ChangeTracker.Entries<Ficha>().Count());
        }
        using (var db = new LecturaContext(conexion))
        {
            var fichas = db.Fichas.AsNoTracking().ToList();
            Console.WriteLine(fichas.Count);
            Console.WriteLine(db.ChangeTracker.Entries<Ficha>().Count());
        }
        using (var db = new LecturaContext(conexion))
        {
            var fichas = db.Fichas.ToList();
            Console.WriteLine(fichas.Count);
            Console.WriteLine(db.ChangeTracker.Entries<Ficha>().Count());
        }
    }
}
~~~

Después del nombre variable, esperamos Papel: 4, 0, 2, 0, 2 y 2. Proyectamos valores, no una referencia a Ficha. La siguiente consulta devuelve dos entidades sin seguimiento; la última registra las dos. Cada using comienza en un contexto nuevo. Si el rastreador tiene otras entidades, revisa que no reutilizaste el contexto de siembra. No ejecutes SaveChanges en los bloques de lectura ni midas rendimiento con tan pocos datos.

![Consulta filtrada → Proyecta o carga → Revisa seguimiento](../assets/mapa-08.svg)

### ¿Cuándo usarlo?

Proyecta valores para un informe; AsNoTracking es adecuado para leer entidades que no necesitas editar en ese contexto. Usa seguimiento al gestionar cambios.

### Práctica

En otra base de prueba crea Mesa (5 unidades), Silla (3) y Lámpara (0). Proyecta solo Titulo de fichas con al menos tres unidades, ordena y cuenta filas. Comprueba que la proyección no registra entidades y que una consulta normal de todas las fichas registra tres.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Verificación:** revisión documental; compilación y ejecución en Windows/LocalDB pendientes. Salidas esperadas, no prueba de rendimiento.

Fuentes: [Consultas EF6](https://learn.microsoft.com/en-us/ef/ef6/querying/) · [No-Tracking EF6](https://learn.microsoft.com/en-us/ef/ef6/querying/no-tracking).

[← Capítulo 07](07-aplica-migraciones-con-respaldo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Gestiona cambios, estados y transacciones
