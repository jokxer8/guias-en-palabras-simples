# 08 · Consulta, proyecta y distingue seguimiento

[← Capítulo 07](07-aplica-migraciones-con-respaldo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Gestiona cambios, estados y transacciones

Para consultar existencias de materiales no siempre necesitas la ficha completa. Diferenciaremos tres operaciones: seleccionar campos, leer entidades sin seguimiento y leerlas con seguimiento para una posible edición.


### Antes de continuar

**Requisitos:** Proyecto aislado de .NET Framework 4.8, EF6 y LocalDB según 02, exclusivamente un catálogo nuevo de prueba. Para ejercicios en papel no hace falta instalar nada.

**Recupera sin mirar:** Recuerda contexto, entidad, relaciones y consulta LINQ. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Where filtra, Select proyecta, ToList materializa, AsNoTracking no registra esas entidades.

## Las piezas que vas a usar

- Where filtra una consulta LINQ y Select proyecta los campos elegidos. => separa el parámetro de la regla. new { f.Titulo, f.Cantidad } construye un objeto anónimo de dos propiedades; la coma separa miembros. OrderBy ordena; ToList() materializa (ejecuta y recupera) la consulta.
- Por defecto EF6 sigue entidades recuperadas para reconocer cambios que posteriormente se pueden enviar mediante SaveChanges. AsNoTracking() devuelve entidades no seguidas. No impide escribir ni representa un permiso de seguridad.
- ChangeTracker.Entries<Ficha>().Count() cuenta entidades Ficha registradas en el contexto actual. Count() es método de LINQ; Count sin paréntesis es propiedad de List. > significa mayor que; >= mayor o igual. foreach recorre los resultados; + combina textos.

### ¿Por qué?

Un reporte no necesita mantener todas las entidades ni cargar datos innecesarios.

### ¿Para qué?

Para comparar tres consultas y comprobar el seguimiento sin guardar cambios accidentales.

## Del ejemplo a una hipótesis

**Predice primero:** Predice qué ficha aparece en reporte si otra tiene cero unidades y qué seguimiento registrará cada consulta. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


</details>

### ¿Cuándo usarlo?

Proyecta valores para un informe; AsNoTracking es adecuado para leer entidades que no necesitas editar en ese contexto. Usa seguimiento al gestionar cambios.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Con fichas A=2,B=0, proyecta título de positivas y explica qué cuenta rastreador nuevo.

**Aceptación:** Entrega proyección de títulos positivos y conteo de rastreador desde contexto limpio; distingue predicción de ejecución.

#### 2 · Intermedia — transferencia

En otra base de prueba crea Mesa (5 unidades), Silla (3) y Lámpara (0). Proyecta solo Titulo de fichas con al menos tres unidades, ordena y cuenta filas. Comprueba que la proyección no registra entidades y que una consulta normal de todas las fichas registra tres.

**Aceptación:** Comprueba selección y orden, seguimiento de la proyección y recuento de entidades tras consulta normal en otro contexto.

#### 3 · Difícil — creación y diagnóstico

En catálogo aislado con tres fichas 0,2,6 unidades, consulta cantidad >=2 ordenada y solo título; compara consulta normal y AsNoTracking desde contextos separados.

**Incidencia sin causa revelada:** AsNoTracking devuelve entidades pero se cree que impide escrituras. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Coteja resultados de filtro, proyección y los tres estados de rastreo desde contextos independientes; explica que AsNoTracking no concede ni revoca permisos y no guardes cambios.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Con A=1,B=4,C=0, proyecta títulos de cantidad positiva ordenados por título ascendente y predice seguimiento en contextos limpios: proyección, consulta normal y AsNoTracking. Explica por qué proyectar un título y recuperar entidad no son la misma operación.
- **7 días:** Datos A=0,B=3,C=1. Filtra positivos, proyecta títulos, ordena y diferencia seguimiento entre consulta normal, proyección escalar y AsNoTracking en contextos nuevos.
- **30 días:** Una consulta de solo lectura con entidades rastreadas deja objetos en el contexto. Explica qué cambiar para el informe y cómo comprobar cantidades rastreadas sin confundirlo con permisos.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-08).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2) desde esa fecha. No empiezan al leer una lección previa.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Verificación:** revisión documental; compilación y ejecución en Windows/LocalDB pendientes. Salidas esperadas, no prueba de rendimiento.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Consultas EF6](https://learn.microsoft.com/en-us/ef/ef6/querying/) · [No-Tracking EF6](https://learn.microsoft.com/en-us/ef/ef6/querying/no-tracking).

[← Capítulo 07](07-aplica-migraciones-con-respaldo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Gestiona cambios, estados y transacciones

## Antes de continuar: evaluación del módulo 2

Acabas de practicar Where, Select, seguimiento y AsNoTracking. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](08-consulta-proyecta-y-distingue-seguimiento.md) y repite la [recuperación del módulo](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2).
