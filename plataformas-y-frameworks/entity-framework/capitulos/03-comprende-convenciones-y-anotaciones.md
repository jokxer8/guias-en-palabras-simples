# 03 · Comprende convenciones y anotaciones

[← Capítulo 02](02-crea-tu-primer-modelo-y-consulta.md)

Queremos guardar fichas de inventario. La clase contiene una propiedad llamada Codigo en vez de Id y una descripción llamada Nombre. EF6 no sabe que Codigo debe distinguir cada ficha solo por su nombre. Ahora le explicaremos el modelo con anotaciones, sin modificar una base existente.


### Antes de continuar

**Requisitos:** Proyecto aislado de .NET Framework 4.8, EF6 y LocalDB según 02, exclusivamente un catálogo nuevo de prueba. Para ejercicios en papel no hace falta instalar nada.

**Recupera sin mirar:** Recuerda clave, propiedad, tabla y SaveChanges. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Data annotations expresan mapeo/validación sobre clase; esquema efectivo requiere comprobar motor.

## Las piezas que vas a usar

- En el capítulo 02 usamos Code First: EF6 obtiene el modelo a partir de clases. Una **convención** es una regla predeterminada; por ejemplo, Id o el nombre de la clase seguido de Id se reconoce como clave. Una **clave primaria** distingue una fila de todas las demás.
- Una **anotación**, también llamada atributo, expresa información adicional sobre una clase o propiedad. Los corchetes `[ ]` rodean el atributo. `[Key]` marca la propiedad clave; `[MaxLength(20)]` indica una longitud máxima de 20 para texto; `[Column("Descripcion")]` indica que el nombre de columna será Descripcion aunque la propiedad se llame Nombre. Los paréntesis indican los argumentos del atributo, las comillas un texto y el entero 20 el límite. `[Table("Fichas")]` fija el nombre de tabla. Se necesitan `System.ComponentModel.DataAnnotations` y `System.ComponentModel.DataAnnotations.Schema` (si falta la referencia, comprueba el proyecto y no instales paquetes extra sin permiso).
- `public string Nombre { get; set; }` declara una propiedad de texto y habilita su lectura y asignación. La propiedad int Codigo será clave y, con el proveedor SQL Server y este modelo, se genera al insertar por convención de clave numérica.
- Reutilizaremos las llaves, el punto y coma, `using`, `static void Main()`, `new`, `var`, `=`, `+`, `Guid.NewGuid().ToString("N")`, la cadena literal con `@`, los paréntesis de LocalDB y los separadores de la conexión del capítulo 02. `DbContext`, `DbSet<Ficha>`, los signos de tipo `< >`, el constructor y `: base(conexion)` funcionan como antes. El contexto es un objeto que administra la relación con la base, no una base en sí.
- `new Ficha { Nombre = "Cartulina" }` crea un objeto. `Add` lo marca para inserción; `SaveChanges()` solicita guardar. `foreach (var ficha in db.Fichas)` recorre las filas recuperadas desde otro contexto. El punto accede a propiedades y métodos, y `Console.WriteLine` muestra texto o valores.

### ¿Por qué?

Distinguir los nombres de las propiedades de los nombres en la base facilita mantener la aplicación cuando sus términos no coinciden con la estructura de almacenamiento.

### ¿Para qué?

Para señalar la clave y los nombres de tabla/columna explícitamente y comprobar una consulta con datos ficticios.

## Del ejemplo a una hipótesis

**Predice primero:** Predice cómo se reconoce clave personalizada y nombre de columna al mapear. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


Crea un proyecto nuevo de consola C# .NET Framework 4.8, con EF6 estable compatible y LocalDB local ya autorizados como en el capítulo 02. No reutilices el contexto ni la base del tema anterior. La nueva base tendrá un nombre único con prefijo EF6Anotaciones_. Antes de ejecutar, predice cuál será la clave y cómo se llamará la columna de texto.

~~~csharp
using System;
using System.Data.Entity;
using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

[Table("Fichas")]
public class Ficha
{
    [Key]
    public int Codigo { get; set; }
    [MaxLength(20)]
    [Column("Descripcion")]
    public string Nombre { get; set; }
}

public class TallerContext : DbContext
{
    public TallerContext(string conexion) : base(conexion)
    {
    }

    public DbSet<Ficha> Fichas { get; set; }
}

class Program
{
    static void Main()
    {
        string nombre = "EF6Anotaciones_" + Guid.NewGuid().ToString("N");
        string conexion = @"Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=" + nombre + ";Integrated Security=True";
        Console.WriteLine(nombre);
        Database.SetInitializer(new CreateDatabaseIfNotExists<TallerContext>());

        using (var db = new TallerContext(conexion))
        {
            db.Fichas.Add(new Ficha { Nombre = "Cartulina" });
            db.SaveChanges();
        }

        using (var db = new TallerContext(conexion))
        {
            foreach (var ficha in db.Fichas)
            {
                Console.WriteLine(ficha.Codigo);
                Console.WriteLine(ficha.Nombre);
            }
        }
    }
}
~~~

Compila y ejecuta. Si todo funciona se observará el nombre único de la base, la clave entera generada y Cartulina. No afirmes que el valor de Codigo será siempre uno. Para corroborar el mapeo, si ya está disponible, abre el Explorador de objetos de SQL Server en Visual Studio, conecta únicamente a la instancia LocalDB de práctica y expande la tabla Fichas de la base recién creada. Inspecciona columnas y clave, sin editarlas: se espera Codigo como clave y Descripcion como columna de texto de longitud máxima 20. No confundas el éxito de una consulta con la inspección de la estructura; registra los dos por separado.

Si EF informa que no encontró una clave, revisa [Key] y la referencia a DataAnnotations. Si una base ajena existe, nunca la borres para resolverlo; este ejemplo usa un destino nuevo. Si LocalDB no está disponible, registra solo revisión documental.

![Recorrido: Clase y propiedades, Anotaciones, Tabla de práctica.](../assets/mapa-03.svg)


</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando una convención no expresa las reglas de almacenamiento o cuando quieres que el límite quede cerca de la propiedad. En bases reutilizadas, las modificaciones de modelo requieren migraciones planificadas, no regeneración automática.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Diseña entidad con clave Codigo marcada Key y tabla EquipoLab; dibuja mapeo.

**Aceptación:** Presenta nombre de tabla, clave explícita y mapeo con anotaciones; distingue diseño de esquema verificado.

#### 2 · Intermedia — transferencia

Diseña una entidad de material de laboratorio con una clave entera Numero, una propiedad Etiqueta de hasta 15 caracteres y una columna que se llame Rotulo. Elige explícitamente el nombre de tabla Materiales. Predice cómo se verá su estructura y registra una ficha ficticia «Regla», usando una nueva base desechable. Comprueba la lectura y, si el entorno lo permite, la estructura.

**Aceptación:** Entrega clase anotada y ficha ficticia recuperada; si puedes, confirma nombre de columna y restricción sin tocar base real.

#### 3 · Difícil — creación y diagnóstico

Crea entidad Etiqueta con clave Numero, propiedad Texto limitada a 10 y columna Rotulo; guarda «Aula» y coteja esquema o deja pendiente.

**Incidencia sin causa revelada:** El modelo no detecta la clave personalizada. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Coteja clave, límite y nombre de columna del modelo; registra lectura de ficha y verificación de esquema o pendiente, sin inventar clave alternativa.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Diseña clase Equipo con Numero entero, clave no convencional, tabla Equipos y columna NombreCorto para texto de máximo 6.
- **7 días:** resuelve la recuperación de [módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1), indicando qué parte aplica a Key, Table, Column, MaxLength.
- **30 días:** completa la transferencia de [módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Los resultados son esperados, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Convenciones Code First](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/conventions/built-in) · [Anotaciones Code First](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/data-annotations).

[← Capítulo 02](02-crea-tu-primer-modelo-y-consulta.md)

**Siguiente:** [Siguiente · capítulo 04](04-define-reglas-con-fluent-api.md) cuando hayas terminado las prácticas.
