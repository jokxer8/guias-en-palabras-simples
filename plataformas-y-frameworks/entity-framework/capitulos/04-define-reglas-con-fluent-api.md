# 04 · Define reglas con Fluent API

[← Capítulo 03](03-comprende-convenciones-y-anotaciones.md)

Una mesa de préstamo necesita una etiqueta obligatoria que no supere doce caracteres. Queremos que la configuración esté separada de la clase para ver todas las reglas del modelo juntas. Usaremos Fluent API de EF6 y comprobaremos un caso válido y dos inválidos, antes de guardar.


### Antes de continuar

**Requisitos:** Proyecto aislado de .NET Framework 4.8, EF6 y LocalDB según 02, exclusivamente un catálogo nuevo de prueba. Para ejercicios en papel no hace falta instalar nada.

**Recupera sin mirar:** Recuerda anotaciones de propiedad, contexto y clave. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** `Property(...).IsRequired().HasMaxLength(...)` configura el modelo; no equivale a ejecución real.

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

## Del ejemplo a una hipótesis

**Predice primero:** Predice qué ocurre con texto de seis caracteres, de trece y null bajo regla de ejemplo. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


</details>

### ¿Cuándo usarlo?

Cuando una regla de almacenamiento necesita configuración explícita desde el contexto, o al agrupar reglas de varias entidades. No cambies un esquema existente con este ejemplo; las migraciones vendrán más adelante.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Define regla Fluent para `Nombre` obligatorio con máximo 4; predice «Luz», «Luces», null.

**Aceptación:** Expresa regla de longitud y obligatoriedad; registra tres predicciones sin guardar inválidos.

#### 2 · Intermedia — transferencia

Crea una entidad Equipo con Id y un Código textual llamado Codigo. La regla indica obligatorio y máximo 5 caracteres. En una nueva base aislada, comprueba los valores «AB123», «ABC123» y null. Retira los inválidos antes de guardar y confirma el valor restante desde otro contexto. Explica por qué el primer código pasa justo en el límite.

**Aceptación:** Comprueba los tres códigos, retira inválidos y consulta el válido desde otro contexto, explicando límite exacto.

#### 3 · Difícil — creación y diagnóstico

En nueva base define código obligatorio longitud 3; prueba AB1,ABC1,null; retira inválidos y recupera único válido desde contexto nuevo.

**Incidencia sin causa revelada:** Se acepta código largo al inspeccionar objeto. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Registra configuración Fluent, tres casos de validación y recuperación del permitido; distingue validar objeto de verificar esquema y persistencia.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Predice si AB12,ABC12 y null cumplen obligatorio y máximo 4. Qué comprobación detecta omitir máximo? Explica por qué una regla de longitud no sustituye la de presencia.
- **7 días:** Diseña configuración Fluent para código obligatorio de máximo 5; prueba null, "ABCD", "ABCDE", "ABCDEF". Dibuja qué controla cada regla.
- **30 días:** La validación de un código rechaza null pero admite seis caracteres. Identifica qué regla falta y añade un caso límite que no detectaría probar solo cuatro caracteres.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-04).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1) desde esa fecha. No empiezan al leer una lección previa.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Los resultados son esperados, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Fluent API tipos y propiedades](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/fluent/types-and-properties) · [Validación de datos EF6](https://learn.microsoft.com/en-us/ef/ef6/saving/validation).

[← Capítulo 03](03-comprende-convenciones-y-anotaciones.md)

## Antes de continuar: evaluación del módulo 1

Acabas de practicar Fluent API, IsRequired y HasMaxLength. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](04-define-reglas-con-fluent-api.md) y repite la [recuperación del módulo](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1).

**Siguiente:** [Siguiente · capítulo 05](05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) cuando hayas terminado las prácticas.
