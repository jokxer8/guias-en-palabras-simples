# 05 · Relaciona entidades uno a muchos y uno a uno

[← Capítulo 04](04-define-reglas-con-fluent-api.md)

Una biblioteca guarda los libros por estante. Cada libro debe pertenecer a uno; un estante puede tener varios libros. Además, cada estante admite como máximo una ficha de identificación. Representaremos estas dos relaciones con EF6, sin confundirlas con EF Core.


### Antes de continuar

**Requisitos:** Proyecto aislado de .NET Framework 4.8, EF6 y LocalDB según 02, exclusivamente un catálogo nuevo de prueba. Para ejercicios en papel no hace falta instalar nada.

**Recupera sin mirar:** Recuerda clave y regla de entidad; distingue un dato de colección. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Uno a muchos usa FK de padre; uno a cero/uno usa relación opcional y clave compartida del ejemplo.

## Las piezas que vas a usar

- **Cardinalidad** significa cuántos registros pueden asociarse. En uno a muchos, un estante admite muchos libros y cada libro tiene uno solo. La relación de ficha es uno a cero o uno: cada ficha tiene un estante y cada estante puede tener hasta una ficha.
- La clave primaria distingue un registro. Una **clave externa** contiene la clave de otro registro; `EstanteId` en Libro guarda la del estante. Un dato huérfano apuntaría a una clave que no existe.
- Una propiedad de navegación permite expresar una asociación por objetos. `Estante Estante { get; set; }` representa una referencia al objeto; `ICollection<Libro>` representa un conjunto de libros asociado. Los signos angulares indican el tipo admitido y System.Collections.Generic da acceso a ICollection.
- `HasRequired` expresa una referencia obligatoria. `WithMany` configura su dirección inversa con varios elementos. `HasForeignKey` elige la propiedad que guarda la clave externa. `WillCascadeOnDelete(false)` evita configurar borrado en cascada para esa relación; no borramos nada.
- `HasOptional(e => e.Ficha).WithRequired(f => f.Estante)` expresa una ficha opcional desde el estante y una referencia obligatoria desde la ficha. EF6 utiliza la clave primaria de la ficha también como clave externa a Estante: identifica como máximo una ficha por estante.
- `Count(l => l.EstanteId == id)` cuenta únicamente libros que cumplen la condición; `==` compara, mientras que `=` asigna. `Any(e => e.Id == 0)` devuelve True si existe al menos una fila que cumple. System.Linq ofrece esas consultas. El capítulo 04 explicó lambdas, contexto y LocalDB.
- `int id;` declara una variable entera que recibirá la clave generada tras guardar; solo se lee después de asignarle valor.

### ¿Por qué?

Guardar el nombre del estante repetidamente en cada libro no garantiza una relación válida. Una clave externa expresa qué registro existe realmente.

### ¿Para qué?

Para guardar filas relacionadas, reabrir el contexto y verificar cardinalidad y una clave inexistente antes de intentar guardarla.

## Del ejemplo a una hipótesis

**Predice primero:** Predice cuántos vínculos hay entre estante, libros y ficha, y cómo tratar Id 0. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


En un nuevo proyecto .NET Framework 4.8 con EF6 y LocalDB de laboratorio previamente disponibles, usa Program.cs. No reutilices una base previa. Predice cuántos libros pertenecen al estante, cuántas fichas comparten su clave, y si existe un estante con clave 0.

~~~csharp
using System;
using System.Collections.Generic;
using System.Data.Entity;
using System.Linq;

public class Estante
{
    public int Id { get; set; }
    public string Nombre { get; set; }
    public ICollection<Libro> Libros { get; set; }
    public Ficha Ficha { get; set; }
}

public class Libro
{
    public int Id { get; set; }
    public string Titulo { get; set; }
    public int EstanteId { get; set; }
    public Estante Estante { get; set; }
}

public class Ficha
{
    public int Id { get; set; }
    public string Codigo { get; set; }
    public Estante Estante { get; set; }
}

public class TallerContext : DbContext
{
    public TallerContext(string conexion) : base(conexion) { }
    public DbSet<Estante> Estantes { get; set; }
    public DbSet<Libro> Libros { get; set; }
    public DbSet<Ficha> Fichas { get; set; }

    protected override void OnModelCreating(DbModelBuilder modelo)
    {
        base.OnModelCreating(modelo);
        modelo.Entity<Libro>().HasRequired(l => l.Estante)
              .WithMany(e => e.Libros).HasForeignKey(l => l.EstanteId)
              .WillCascadeOnDelete(false);
        modelo.Entity<Estante>().HasOptional(e => e.Ficha)
              .WithRequired(f => f.Estante);
    }
}

class Program
{
    static void Main()
    {
        string nombre = "EF6Relaciones_" + Guid.NewGuid().ToString("N");
        string conexion = @"Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=" +
            nombre + ";Integrated Security=True";
        Console.WriteLine(nombre);
        Database.SetInitializer(new CreateDatabaseIfNotExists<TallerContext>());

        int id;
        using (var db = new TallerContext(conexion))
        {
            var estante = new Estante { Nombre = "Pasillo A" };
            db.Estantes.Add(estante);
            db.Libros.Add(new Libro { Titulo = "Sol", Estante = estante });
            db.Libros.Add(new Libro { Titulo = "Luna", Estante = estante });
            db.Fichas.Add(new Ficha { Codigo = "A1", Estante = estante });
            db.SaveChanges();
            id = estante.Id;
        }
        using (var db = new TallerContext(conexion))
        {
            Console.WriteLine(db.Libros.Count(l => l.EstanteId == id));
            Console.WriteLine(db.Fichas.Count(f => f.Id == id));
            Console.WriteLine(db.Estantes.Any(e => e.Id == 0));
        }
    }
}
~~~

Esperamos 2, 1 y False después del nombre variable. EF6 conserva las referencias al guardar y traduce las consultas sobre las tablas al abrir un contexto nuevo. La clave compartida identifica la ficha. La última consulta comprueba que 0 no identifica un estante en este catálogo recién creado: no insertamos ningún huérfano ni demostramos rechazo directo del motor. Si el modelo no se crea, revisa HasRequired/WithMany y HasOptional/WithRequired; no quites restricciones para forzar éxito. En el explorador de la base nueva puedes inspeccionar las claves de ambas tablas y anotar su presencia por separado.

![Un estante tiene cero o muchos libros y cero o una ficha, como dos relaciones separadas.](../assets/mapa-05.svg)


</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando una entidad tiene registros dependientes. Define primero la cantidad permitida en cada dirección; una clave compartida es una forma de representar una relación singular en EF6. No asumas que un estante debe tener ficha: este modelo permite que todavía no exista.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Dibuja dos estantes con 0 y 2 libros; anota FK del segundo.

**Aceptación:** Entrega diagrama con claves y recuento por estante, incluida ausencia de hijos.

#### 2 · Intermedia — transferencia

La biblioteca necesita otro escenario: dos estantes, A y B; A contiene tres libros y tiene ficha; B contiene uno y aún no tiene ficha. En otro catálogo único reutiliza clases y configuración, crea esas filas y verifica los recuentos de libros de A y B, el total de fichas y si existe una ficha para B. Dibuja ambos vínculos antes de guardar.

**Aceptación:** Coteja recuentos de libros y fichas; comprueba ausencia esperada y conserva claves correctas.

#### 3 · Difícil — creación y diagnóstico

En otra base crea dos estantes, uno con ficha y dos libros, otro sin ficha y un libro; prueba identificar una referencia inexistente antes de guardar.

**Incidencia sin causa revelada:** Aparecen libros duplicados al consultar. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Crea caso aislado con relaciones y ficha opcional; verifica recuentos y diagnostica referencia inexistente antes de guardarla, sin insertar huérfanos.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Estantes A id 1,B id 2: libro X FK 1, Y FK 1, Z FK 3. Identifica referencia inválida y cuántos hijos legítimos por estante.
- **7 días:** resuelve la recuperación de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2), indicando qué parte aplica a Uno-a-muchos, clave foránea y relación opcional.
- **30 días:** completa la transferencia de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Las salidas son esperadas, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Relaciones y propiedades de navegación](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/relationships) · [Fluent API: relaciones EF6](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/fluent/relationships).

[← Capítulo 04](04-define-reglas-con-fluent-api.md)

**Siguiente:** [Siguiente · capítulo 06](06-modela-muchos-a-muchos-y-herencia.md) cuando hayas terminado las prácticas.
