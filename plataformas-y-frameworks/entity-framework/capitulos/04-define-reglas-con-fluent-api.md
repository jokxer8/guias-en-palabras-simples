# 04 · Define reglas con Fluent API

[← Capítulo 03](03-comprende-convenciones-y-anotaciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Relaciona entidades uno a muchos y uno a uno

Una mesa de préstamo necesita una etiqueta obligatoria que no supere doce caracteres. Queremos que la configuración esté separada de la clase para ver todas las reglas del modelo juntas. Usaremos Fluent API de EF6 y comprobaremos un caso válido y dos inválidos, antes de guardar.

## Las piezas que vas a usar

- En el [capítulo anterior](03-comprende-convenciones-y-anotaciones.md) se configuraron propiedades con atributos. **Fluent API** es otra forma de hacerlo: llamadas encadenadas dentro del contexto. La clase conserva propiedades sencillas; las reglas se expresan al construir el modelo. No es EF Core.
- `protected override void OnModelCreating(DbModelBuilder modelo)` redefine un método que EF6 utiliza para configurar el modelo. `protected` limita el acceso a la clase y sus derivadas; `override` redefine un método heredado, `void` indica que no devuelve valor; el parámetro `modelo` recibe el objeto de tipo DbModelBuilder. `base.OnModelCreating(modelo)` llama al método heredado.
- `modelo.Entity<Prestamo>()` selecciona el tipo de entidad entre los signos `< >`; los paréntesis vacíos indican que no necesita argumentos. `Property(p => p.Etiqueta)` selecciona la propiedad de esa entidad. La flecha `=>` introduce una expresión lambda: p representa cada objeto Prestamo y `p.Etiqueta` el dato que queremos configurar.
- `.IsRequired().HasMaxLength(12)` encadena dos configuraciones: valor obligatorio y longitud máxima de doce. El punto enlaza cada método con el resultado anterior. No confundir obligatorio con una validación completa de reglas de negocio.
- `db.Entry(incorrecto).GetValidationResult().IsValid` examina las reglas de validación de EF6 para la entidad asociada al contexto. IsValid es un valor lógico (booleano) verdadero o falso. No comprueba por sí mismo todos los permisos o restricciones posibles del motor. `Remove` sobre una entidad recién agregada cancela su inclusión pendiente; no elimina una fila guardada en este caso. `null` representa ausencia de valor.
- `using`, `class`, `public`, `string`, `int`, `{ get; set; }`, `new`, `var`, `=`, `+`, `@`, `Guid.NewGuid().ToString("N")`, el formato de conexión LocalDB, `DbContext`, `DbSet<Prestamo>`, `: base(conexion)`, `Database.SetInitializer`, `CreateDatabaseIfNotExists`, `Add`, `SaveChanges()`, `foreach` y `Console.WriteLine()` siguen el recorrido previo. El nombre Id es clave por convención.

### ¿Por qué?

No queremos que un valor fuera de regla quede en almacenamiento ni que una modificación del modelo se confunda con el código que registra una fila.

### ¿Para qué?

Para definir reglas con Fluent API, observar un resultado de validación y guardar solo el dato válido.

### ¿Cómo?

En otro proyecto nuevo de consola .NET Framework 4.8 con EF6 y LocalDB previamente disponibles, usa la siguiente clase y contexto. La base EF6Reglas_ será nueva. No usa migraciones ni modifica modelos anteriores. Primero intenta predecir los tres resultados booleanos: etiqueta de seis caracteres, una cadena de trece caracteres y ausencia de etiqueta.

~~~csharp
using System;
using System.Data.Entity;

public class Prestamo
{
    public int Id { get; set; }
    public string Etiqueta { get; set; }
}

public class TallerContext : DbContext
{
    public TallerContext(string conexion) : base(conexion)
    {
    }

    public DbSet<Prestamo> Prestamos { get; set; }

    protected override void OnModelCreating(DbModelBuilder modelo)
    {
        base.OnModelCreating(modelo);
        modelo.Entity<Prestamo>()
              .Property(p => p.Etiqueta)
              .IsRequired()
              .HasMaxLength(12);
    }
}

class Program
{
    static void Main()
    {
        string nombre = "EF6Reglas_" + Guid.NewGuid().ToString("N");
        string conexion = @"Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=" + nombre + ";Integrated Security=True";
        Console.WriteLine(nombre);
        Database.SetInitializer(new CreateDatabaseIfNotExists<TallerContext>());

        using (var db = new TallerContext(conexion))
        {
            var valido = new Prestamo { Etiqueta = "Mesa A" };
            db.Prestamos.Add(valido);
            Console.WriteLine(db.Entry(valido).GetValidationResult().IsValid);

            var largo = new Prestamo { Etiqueta = "1234567890123" };
            db.Prestamos.Add(largo);
            Console.WriteLine(db.Entry(largo).GetValidationResult().IsValid);
            db.Prestamos.Remove(largo);

            var ausente = new Prestamo { Etiqueta = null };
            db.Prestamos.Add(ausente);
            Console.WriteLine(db.Entry(ausente).GetValidationResult().IsValid);
            db.Prestamos.Remove(ausente);

            db.SaveChanges();
        }

        using (var db = new TallerContext(conexion))
        {
            foreach (var prestamo in db.Prestamos)
            {
                Console.WriteLine(prestamo.Etiqueta);
            }
        }
    }
}
~~~

Con la validación habitual habilitada, la salida esperada después del nombre de la base es:

~~~text
True
False
False
Mesa A
~~~

Los registros inválidos se quitaron antes de solicitar guardar. Si la salida difiere o aparece una excepción, no declares éxito; revisa el modelo y detén la prueba. No desactives validación ni amplíes el permiso de acceso. Inspecciona la columna Etiqueta únicamente en la base nueva de práctica si el explorador local está disponible: se espera no anulable y con longitud máxima 12. Esto no es una prueba de rechazo directamente por el motor, porque no se intentó guardar las filas inválidas. Anota por separado la validación EF, los datos recuperados y la inspección de estructura.

![Recorrido: Regla del modelo, Validación EF6, Guardar dato válido.](../assets/mapa-04.svg)

### ¿Cuándo usarlo?

Cuando una regla de almacenamiento necesita configuración explícita desde el contexto, o al agrupar reglas de varias entidades. No cambies un esquema existente con este ejemplo; las migraciones vendrán más adelante.

### Práctica

Crea una entidad Equipo con Id y un Código textual llamado Codigo. La regla indica obligatorio y máximo 5 caracteres. En una nueva base aislada, comprueba los valores «AB123», «ABC123» y null. Retira los inválidos antes de guardar y confirma el valor restante desde otro contexto. Explica por qué el primer código pasa justo en el límite.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Los resultados son esperados, no pruebas ejecutadas.

Fuentes: [Fluent API tipos y propiedades](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/fluent/types-and-properties) · [Validación de datos EF6](https://learn.microsoft.com/en-us/ef/ef6/saving/validation).

[← Capítulo 03](03-comprende-convenciones-y-anotaciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Relaciona entidades uno a muchos y uno a uno
