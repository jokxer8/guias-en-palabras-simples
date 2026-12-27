# 06 · Modela muchos a muchos y herencia

[← Capítulo 05](05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 07](07-aplica-migraciones-con-respaldo.md)

Un centro comunitario ofrece talleres y material didáctico. Una persona puede participar en varios talleres y cada taller admite varias personas. Además, algunos recursos son manuales, con número de páginas, y otros son recursos generales. Veremos cómo EF6 representa vínculos e herencia sin mezclar ambos conceptos.


### Antes de continuar

**Requisitos:** Proyecto aislado de .NET Framework 4.8, EF6 y LocalDB según 02, exclusivamente un catálogo nuevo de prueba. Para ejercicios en papel no hace falta instalar nada.

**Recupera sin mirar:** Recuerda relación 1:N, clave externa y propiedad de navegación. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Muchos a muchos usa unión; TPH distingue subclases en tabla compartida.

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

## Del ejemplo a una hipótesis

**Predice primero:** Dibuja los vínculos de una persona con varios talleres y qué parte de recursos es Manual. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando ambas entidades permiten asociaciones múltiples sin atributos propios del vínculo. Si una inscripción tiene fecha o estado, suele convenir representarla como entidad de unión explícita; no fuerces una asociación implícita. Usa herencia si las clases comparten una identidad y representan tipos de un mismo concepto, no para cualquier dato parecido.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Dibuja dos talleres y un participante inscrito en ambos.

**Aceptación:** Dibuja entidades y vínculos de unión sin duplicar participantes.

#### 2 · Intermedia — transferencia

En una base nueva crea dos participantes y dos talleres. El primero entra a ambos talleres y el segundo solo al taller B. Registra dos manuales y un recurso general. Predice los tamaños de los dos grupos y cuántos recursos tienen tipo Manual. No necesitas agregar nuevas clases.

**Aceptación:** Coteja recuentos por taller y por tipo de recurso usando claves y relaciones existentes.

#### 3 · Difícil — creación y diagnóstico

Crea dos usuarios, dos cursos: A ambos, B solo primero; añade un Manual y dos recursos base; consulta recuento de inscritos por curso y por tipo.

**Incidencia sin causa revelada:** Dos inscripciones crean dos entidades duplicadas. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Comprueba los dos grupos y el subtipo Manual; muestra cómo evitar duplicar objeto al crear múltiples vínculos.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Dibuja usuarios U1/U2, cursos C1/C2, enlaces U1-C1,U1-C2,U2-C2 y Manual R1, recurso R2; recuenta por curso y tipo.
- **7 días:** resuelve la recuperación de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2), indicando qué parte aplica a Muchos-a-muchos, tabla de unión y herencia TPH.
- **30 días:** completa la transferencia de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Las salidas son esperadas, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Fluent API: relaciones EF6](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/fluent/relationships) · [Mapeo de tipos y herencia EF6](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/fluent/types-and-properties) · [Cargar entidades relacionadas](https://learn.microsoft.com/en-us/ef/ef6/querying/related-data).

[← Capítulo 05](05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 07](07-aplica-migraciones-con-respaldo.md)

**Siguiente:** [Siguiente · capítulo 07](07-aplica-migraciones-con-respaldo.md) cuando hayas terminado las prácticas.
