# 10 · Carga relaciones y evita consultas repetidas

[← Capítulo 09](09-gestiona-cambios-estados-y-transacciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 11 · Genera modelos desde una base y usa tipos complejos

El informe de una biblioteca necesita mostrar el estante y todos sus libros, incluso los estantes vacíos. Si se pregunta por cada estante uno por uno, aumenta el trabajo del motor. Aprenderás a elegir carga anticipada, explícita o diferida, y comprobar cuál evita consultas adicionales sin esconder filas vacías.

### Antes de continuar

**Requisitos:** Recupera [05](05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) y [08](08-consulta-proyecta-y-distingue-seguimiento.md). Modelo uno-a-muchos preparado; Windows/Framework 4.8, EF6 y LocalDB ya disponibles para ejecución; lectura en papel si faltan.

**Recupera sin mirar:** Cómo se representa una clave foránea y qué hace ToList() al final de una consulta?

## Las piezas que vas a usar

- Una propiedad de navegación representa las entidades relacionadas; aquí Estante.Libros. ICollection<Libro> es una colección de libros. Se inicializa como new List<Libro>() en constructor para representar vacía en objetos nuevos; Count cuenta elementos.
- Carga anticipada: Include(e => e.Libros) pide cargar la relación en la consulta principal. Carga explícita: tras cargar estante, Entry(estante).Collection(e => e.Libros).Load() solicita la relación cuando la necesitas. Ambas son APIs EF6.
- Carga diferida (lazy loading) consulta al acceder a navegación si las condiciones de EF6 lo permiten (proxies y propiedades virtual, contexto disponible). Aquí se desactiva deliberadamente con Configuration.LazyLoadingEnabled = false y ProxyCreationEnabled = false. No necesitas crear proxies ni usar virtual en este proyecto.
- N+1 significa una consulta para N padres y una más por cada padre al cargar hijos individualmente. Una colección inicialmente vacía no prueba que la base no tenga hijos si aún no fue cargada.
- Database.Log = Console.Write registra comandos/actividad del proveedor para inspección; asigna el método sin paréntesis porque EF6 lo llamará con texto. Cuenta SELECT de datos identificados por tablas del modelo, no todas las líneas ni comandos de inicialización. Ordena padres y salida por nombre y no uses número de consultas como prueba de velocidad.
- El bloque auxiliar crea padres e hijos con las relaciones de 05. En cada lectura usa contexto independiente; contextos reutilizados pueden resolver referencias ya cargadas sin otro SELECT.

## Del ejemplo a una hipótesis

**Predice primero:** Hay tres estantes A, B y C con 2, 0 y 1 libros. Si cargas los tres estantes y luego pides una colección por padre, cuántos SELECT de datos esperarías? Qué estantes conservarías al usar Include?

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

En proyecto EF6 desechable, pega Program.cs. Las consultas empiezan después de la siembra.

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
    public Estante() { Libros = new List<Libro>(); }
}

public class Libro
{
    public int Id { get; set; }
    public string Titulo { get; set; }
    public int EstanteId { get; set; }
    public Estante Estante { get; set; }
}

public class InformeContext : DbContext
{
    public InformeContext(string conexion) : base(conexion)
    {
        Configuration.LazyLoadingEnabled = false;
        Configuration.ProxyCreationEnabled = false;
    }
    public DbSet<Estante> Estantes { get; set; }
    public DbSet<Libro> Libros { get; set; }
}

class Program
{
    static void Main()
    {
        string nombre = "EF6Informe_" + Guid.NewGuid().ToString("N");
        string conexion = @"Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=" +
            nombre + ";Integrated Security=True";
        Console.WriteLine(nombre);
        Database.SetInitializer(new CreateDatabaseIfNotExists<InformeContext>());
        using (var db = new InformeContext(conexion))
        {
            var a = new Estante { Nombre = "A" };
            var b = new Estante { Nombre = "B" };
            var c = new Estante { Nombre = "C" };
            db.Estantes.Add(a);
            db.Estantes.Add(b);
            db.Estantes.Add(c);
            db.Libros.Add(new Libro { Titulo = "Sol", Estante = a });
            db.Libros.Add(new Libro { Titulo = "Mar", Estante = a });
            db.Libros.Add(new Libro { Titulo = "Luna", Estante = c });
            db.SaveChanges();
        }

        using (var db = new InformeContext(conexion))
        {
            Console.WriteLine("Anticipada");
            db.Database.Log = Console.Write;
            var estantes = db.Estantes.Include(e => e.Libros)
                .OrderBy(e => e.Nombre).ToList();
            foreach (var e in estantes)
                Console.WriteLine(e.Nombre + ": " + e.Libros.Count);
        }
        using (var db = new InformeContext(conexion))
        {
            Console.WriteLine("Explícita");
            db.Database.Log = Console.Write;
            var estantes = db.Estantes.OrderBy(e => e.Nombre).ToList();
            foreach (var e in estantes)
            {
                db.Entry(e).Collection(x => x.Libros).Load();
                Console.WriteLine(e.Nombre + ": " + e.Libros.Count);
            }
        }
    }
}
~~~

Se esperan A:2, B:0, C:1 en ambas rutas. En este modelo simple esperamos un SELECT de datos con Include y cuatro en carga explícita. Cuenta en el log las consultas al materializar padres/colecciones, no los mensajes de conexión y metadatos. Si omites Include, con carga diferida desactivada y contexto limpio las colecciones no se llenan automáticamente: aparecerían A:0 y C:0, mientras B:0 coincidiría por casualidad. Cambia la siembra agregando un cuarto estante D sin libros y vuelve a comparar: Include mantiene una consulta de datos y carga explícita hace cinco. No presupongas el SQL generado exacto en otros proveedores.

![Consulta de padres → Carga la relación → Cuenta y compara](../assets/mapa-10.svg)

</details>

### ¿Cuándo usarlo?

Include cuando el informe siempre necesita las relaciones; carga explícita si solo algunas se requieren. Carga diferida exige conocer cuándo puede viajar a la base y no debe ocultar consultas repetidas; no se activa aquí. Para grandes colecciones una consulta puede traer muchas filas y columnas: mide antes de elegir, no deduzcas velocidad solo del número de viajes.

### Prácticas independientes

Resuelve cada caso por separado, con datos ficticios. Antes de abrir las pistas registra hipótesis y prueba. Si no cuentas con el entorno autorizado, entrega tu traza razonada y marca ejecución pendiente.

#### 1 · Fácil — Vacío válido

Usa el modelo base con A y B solamente: A contiene un libro Sol; B ninguno. Compara anticipada y explícita; desactiva la relación anticipada en copia para contrastar.

**Aceptación:** Dos estantes, respectivos conteos, expectativa de número de consultas; prueba que quitar Include falla para A.

#### 2 · Intermedia — Solo uno

Con la siembra original A2/B0/C1, un usuario únicamente pide ver los libros de C. Prepara una consulta normal Single por Nombre y carga explícita para esa colección. Compara el número de padres y viajes con incluir todos.

**Aceptación:** Código de lectura con criterio C, una colección; expectativa y razón de no cargar todo.

#### 3 · Difícil — Decisión por evidencia

Datos nuevos: Estante X con libros Nube y Río, Y vacío, Z con libros Viento y Valle, W con libro Lluvia. Sustituye la siembra, crea los cuatro padres antes de agregar esos cinco libros. El informe muestra todos y su cantidad, orden alfabético. Un compañero produce W1/X2/Y0/Z2 pero con cinco SELECT de datos. Diseña alternativa y una prueba que detecte una colección perdida.

**Aceptación:** Cuatro filas iguales para ambas rutas; criterio de orden y fidelidad; compara consultas y no atribuyas velocidad sin medir.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Anota aparte entorno y ayuda utilizada. Si una herramienta falta, la ejecución queda pendiente; vuelve a resolver un caso distinto antes de afirmar autonomía.

- **24 h:** Dos padres A0 y B3; compara Include con carga explícita de ambos y omisión de relación.
- **7 días:** Combina filtro de 08 (solo estante B) y Include para A2/B1/C0. Predice padres recuperados y conteo.
- **30 días:** Un informe precisa únicamente etiquetas de estante, no libros. Decide si conviene cargar relaciones y cómo comprobar que no se consultaron innecesariamente. Datos A2/B0/C3.

- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-10).
- El repaso acumulativo del próximo módulo empezará al concluir sus capítulos y evaluación, no hoy. Consulta el [Plan Maestro](../PLAN-MAESTRO.md).

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Verificación:** revisión documental y razonamiento de casos; ejecución en Windows/entorno específico pendiente. Los resultados son modelos esperados, no observaciones de estudiantes. Revisión pedagógica real pendiente.

Fuentes: [Carga de entidades relacionadas EF6](https://learn.microsoft.com/en-us/ef/ef6/querying/related-data) · [Registro e interceptación EF6](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/logging-and-interception).

[← Capítulo 09](09-gestiona-cambios-estados-y-transacciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 11 · Genera modelos desde una base y usa tipos complejos
