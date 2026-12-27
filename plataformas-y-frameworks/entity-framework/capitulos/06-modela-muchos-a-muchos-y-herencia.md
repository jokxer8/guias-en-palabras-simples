# 06 · Modela muchos a muchos y herencia

[← Capítulo 05](05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 07](07-aplica-migraciones-con-respaldo.md)

Un centro comunitario ofrece talleres y material didáctico. Una persona puede participar en varios talleres y cada taller admite varias personas. Además, algunos recursos son manuales, con número de páginas, y otros son recursos generales. Veremos cómo EF6 representa vínculos e herencia sin mezclar ambos conceptos.

## Las piezas que vas a usar

- Una relación muchos a muchos no cabe en una sola clave externa por persona. Su **tabla de unión** almacena pares de claves, uno por vínculo.
- `HasMany(t => t.Participantes).WithMany(p => p.Talleres)` declara colecciones en los dos sentidos. `Map(m => { ... })` configura la tabla y las claves: ToTable le da nombre, MapLeftKey y MapRightKey nombran las columnas asociadas al primer y segundo tipo. Las llaves agrupan varias instrucciones de configuración de la lambda.
- `new List<Participante> { persona }` crea una colección con una referencia ya existente. No es otra persona; una misma instancia puede pertenecer a varias colecciones. 
- La **herencia** permite que Manual sea un tipo particular de Recurso. Los dos puntos en `class Manual : Recurso` indican la clase base. Manual recibe Id y Titulo y añade Paginas.
- EF6 por defecto usa una tabla por jerarquía (TPH): tanto Recurso como Manual se guardan en una tabla, con una columna Discriminator para distinguir tipos. `modelo.Entity<Manual>()` incluye explícitamente la clase derivada.
- `Include(t => t.Participantes)` pide a EF6 cargar los participantes junto con el taller; no dependemos de carga diferida. Single selecciona una única fila que cumple la condición; si hay cero o varias, lanza una excepción. Usamos nombres únicos en el conjunto ficticio. Count sin paréntesis es la cantidad de elementos de una colección cargada; Count() cuenta resultados de una consulta. OfType<Manual>() filtra por tipo de entidad.

### ¿Por qué?

Si repites participantes o recursos completos en cada registro, complicas la actualización y puedes confundir identidades.

### ¿Para qué?

Para observar una relación mediante una tabla intermedia y consultar tipos de una jerarquía.

### ¿Cómo?

En otro proyecto de consola .NET Framework 4.8 con EF6 y LocalDB ya disponibles, escribe Program.cs y usa un catálogo nuevo. Antes de ejecutar, dibuja qué talleres tendrá Alicia. Predice los participantes por taller y qué parte de los recursos son manuales.

~~~csharp
using System;
using System.Collections.Generic;
using System.Data.Entity;
using System.Linq;

public class Taller
{
    public int Id { get; set; }
    public string Nombre { get; set; }
    public ICollection<Participante> Participantes { get; set; }
}

public class Participante
{
    public int Id { get; set; }
    public string Nombre { get; set; }
    public ICollection<Taller> Talleres { get; set; }
}

public class Recurso
{
    public int Id { get; set; }
    public string Titulo { get; set; }
}

public class Manual : Recurso
{
    public int Paginas { get; set; }
}

public class TallerContext : DbContext
{
    public TallerContext(string conexion) : base(conexion) { }
    public DbSet<Taller> Talleres { get; set; }
    public DbSet<Participante> Participantes { get; set; }
    public DbSet<Recurso> Recursos { get; set; }

    protected override void OnModelCreating(DbModelBuilder modelo)
    {
        base.OnModelCreating(modelo);
        modelo.Entity<Taller>().HasMany(t => t.Participantes)
              .WithMany(p => p.Talleres).Map(m =>
              {
                  m.ToTable("Inscripciones");
                  m.MapLeftKey("TallerId");
                  m.MapRightKey("ParticipanteId");
              });
        modelo.Entity<Manual>();
    }
}

class Program
{
    static void Main()
    {
        string nombre = "EF6Vinculos_" + Guid.NewGuid().ToString("N");
        string conexion = @"Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=" +
            nombre + ";Integrated Security=True";
        Console.WriteLine(nombre);
        Database.SetInitializer(new CreateDatabaseIfNotExists<TallerContext>());

        using (var db = new TallerContext(conexion))
        {
            var persona = new Participante { Nombre = "Alicia" };
            db.Talleres.Add(new Taller { Nombre = "A",
                Participantes = new List<Participante> { persona } });
            db.Talleres.Add(new Taller { Nombre = "B",
                Participantes = new List<Participante> { persona } });
            db.Recursos.Add(new Recurso { Titulo = "Cartel" });
            db.Recursos.Add(new Manual { Titulo = "Guía", Paginas = 8 });
            db.SaveChanges();
        }
        using (var db = new TallerContext(conexion))
        {
            Console.WriteLine(db.Participantes.Count());
            Console.WriteLine(db.Talleres.Include(t => t.Participantes)
                .Single(t => t.Nombre == "A").Participantes.Count);
            Console.WriteLine(db.Talleres.Include(t => t.Participantes)
                .Single(t => t.Nombre == "B").Participantes.Count);
            Console.WriteLine(db.Recursos.Count());
            Console.WriteLine(db.Recursos.OfType<Manual>().Count());
        }
    }
}
~~~

Esperamos 1, 1, 1, 2 y 1, después del nombre de la base. Una identidad participa en ambos talleres. El manual cuenta tanto como recurso total como manual. Si el explorador local está disponible, inspecciona Inscripciones: se esperan dos pares distintos con el mismo ParticipanteId. También busca la columna Discriminator en la tabla de recursos. No alteres tablas. La consulta verifica los resultados lógicos; la inspección física requiere su propia evidencia. Si Single falla, revisa la existencia y unicidad de los nombres ficticios en vez de ocultar el problema con otro selector.

![Talleres y personas → Tabla de unión → Recurso y subtipo](../assets/mapa-06.svg)

### ¿Cuándo usarlo?

Cuando ambas entidades permiten asociaciones múltiples sin atributos propios del vínculo. Si una inscripción tiene fecha o estado, suele convenir representarla como entidad de unión explícita; no fuerces una asociación implícita. Usa herencia si las clases comparten una identidad y representan tipos de un mismo concepto, no para cualquier dato parecido.

### Práctica

En una base nueva crea dos participantes y dos talleres. El primero entra a ambos talleres y el segundo solo al taller B. Registra dos manuales y un recurso general. Predice los tamaños de los dos grupos y cuántos recursos tienen tipo Manual. No necesitas agregar nuevas clases.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Las salidas son esperadas, no pruebas ejecutadas.

Fuentes: [Fluent API: relaciones EF6](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/fluent/relationships) · [Mapeo de tipos y herencia EF6](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/fluent/types-and-properties) · [Cargar entidades relacionadas](https://learn.microsoft.com/en-us/ef/ef6/querying/related-data).

[← Capítulo 05](05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 07](07-aplica-migraciones-con-respaldo.md)
