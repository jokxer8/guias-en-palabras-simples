# 02 · Crea tu primer modelo y consulta local

[← Capítulo 01](01-distingue-entidad-contexto-y-orm.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 03 · Comprende convenciones y anotaciones

Una sala de lectura quiere registrar una ficha sencilla y recuperarla al instante. Hoy crearemos una base de laboratorio única, guardaremos una obra ficticia y abriremos otro contexto para comprobar que no estamos leyendo únicamente el objeto que quedó en memoria.

## Las piezas que vas a usar

- Trabaja con `class` (declara una clase) y llaves `{ }` (delimitan bloques). `public` permite acceder desde otros tipos. `int` es entero, `string` texto y `void` indica que un método no devuelve un dato. `static void Main()` inicia el programa sin recibir parámetros.
- Las propiedades usan `get;` para leer y `set;` para asignar. `Id` se reconoce, por convención Code First, como clave. El proveedor de SQL Server puede generar automáticamente la clave entera.
- Los dos puntos `:` en `TallerContext : DbContext` expresan que la primera clase hereda de la segunda. El constructor tiene el mismo nombre de su clase y `: base(conexion)` pasa su cadena de conexión a DbContext. `DbSet<Obra>` usa los signos menor y mayor para indicar el tipo de entidad del conjunto.
- `using System;` y `using System.Data.Entity;` permiten emplear tipos de esos espacios de nombres. Dentro de Main, `using (var db = new TallerContext(conexion))` tiene otro propósito: liberar los recursos del contexto al cerrar las llaves. `var` deja que el compilador deduzca el tipo; `new` crea un objeto.
- El punto accede a propiedades o métodos; los paréntesis sirven para una llamada y contienen argumentos. `Guid.NewGuid().ToString("N")` genera un identificador y lo convierte a texto sin guiones. `+` une dos cadenas. `=` asigna; el punto y coma termina una instrucción. Las comillas delimitan una cadena; la `@` antes de ellas conserva la barra inversa sin duplicarla. `Data Source=(localdb)\MSSQLLocalDB` elige la instancia local de SQL Server Express; los paréntesis son parte de su nombre en la cadena, no una llamada C#. `Initial Catalog` indica el nombre de base; `Integrated Security=True` usa la identidad Windows, no una contraseña. Los signos de punto y coma dentro de la cadena separan opciones; el igual de esas opciones asigna valores de conexión, no variables C#.
- `Database.SetInitializer` establece la estrategia de inicialización. `new CreateDatabaseIfNotExists<TallerContext>()` crea solo si falta la base; no elijas inicializadores que borran. `new Obra { Titulo = "Luz del mar" }` crea un objeto y establece su título. `Add` registra la entidad para inserción. `SaveChanges()` solicita confirmar cambios en la base; un objeto agregado aún no es una fila confirmada.
- `foreach (var obra in db.Obras)` recorre las entidades obtenidas, una por una. `in` indica el conjunto recorrido; `Console.WriteLine()` muestra lo entregado.

![Crear un modelo, guardar y leer desde un contexto nuevo.](../assets/mapa-02.svg)

### ¿Por qué?

Una aplicación no debe declarar que guardó datos simplemente porque existen en memoria.

### ¿Para qué?

Para observar cómo Code First relaciona una clase con una tabla, guarda un objeto y permite leerlo después.

### ¿Cómo?

**Entorno:** Windows de laboratorio con Visual Studio, destino .NET Framework 4.8 y SQL Server Express LocalDB ya disponible. En un proyecto de consola nuevo C# Framework, desde Administrar paquetes NuGet busca el paquete exacto **EntityFramework** del proveedor oficial, selecciona una versión estable 6.x compatible (anota el número) y verifica las referencias. Esta operación requiere autorización de instalación de dependencias en el equipo donde practiques; si no hay permiso o LocalDB no está instalado, no avances ejecutando. No uses una instancia remota, credenciales reales ni el contexto de un proyecto anterior.

Reemplaza Program.cs del proyecto de práctica. Lee la conexión: apunta explícitamente a LocalDB local, con una base nueva cuyo nombre comienza con EF6Practica_. En caso de ejecutar varias veces se crean varias bases nuevas; haz solo las ejecuciones necesarias, conserva su nombre y no borres bases ajenas.

~~~csharp
using System;
using System.Data.Entity;

public class Obra
{
    public int Id { get; set; }
    public string Titulo { get; set; }
}

public class TallerContext : DbContext
{
    public TallerContext(string conexion) : base(conexion)
    {
    }

    public DbSet<Obra> Obras { get; set; }
}

class Program
{
    static void Main()
    {
        string nombre = "EF6Practica_" + Guid.NewGuid().ToString("N");
        string conexion = @"Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=" + nombre + ";Integrated Security=True";
        Console.WriteLine(nombre);

        Database.SetInitializer(new CreateDatabaseIfNotExists<TallerContext>());

        using (var db = new TallerContext(conexion))
        {
            db.Obras.Add(new Obra { Titulo = "Luz del mar" });
            db.SaveChanges();
        }

        using (var db = new TallerContext(conexion))
        {
            foreach (var obra in db.Obras)
            {
                Console.WriteLine(obra.Titulo);
            }
        }
    }
}
~~~

Compila y ejecuta sin depuración. La primera línea debe mostrar un nombre único que comienza por EF6Practica_, la siguiente debe decir `Luz del mar`. No esperes un identificador concreto, pues lo genera el motor. Al usar una base nueva debe haber una sola obra. La segunda sesión es la evidencia de una consulta de datos guardados, no una prueba de recuperación de desastre.

Si aparece un error de compilación por System.Data.Entity, revisa la referencia al paquete y que no hayas elegido EF Core. Si aparece un error de conexión, registra el mensaje y comprueba que tu LocalDB existe; no cambies a un servidor de producción ni desactives autenticación. Si falla SaveChanges, no afirmes que el dato se guardó. Guarda el nombre de la base, destino y versión del paquete y el resultado al ejecutar.

### ¿Cuándo usarlo?

Al iniciar un modelo nuevo de laboratorio y confirmar que las clases y el almacenamiento se comunican correctamente. En un sistema real las migraciones y las reglas de permisos se planifican antes.

### Práctica

Crea otra base desechable con una entidad `Herramienta` (Id entero y Nombre texto) y un conjunto Herramientas. Registra «Llave inglesa» y «Alicate» por separado, confirma los cambios y recupéralos desde un contexto nuevo. Predice que deben aparecer dos nombres, sin exigir orden porque no lo especificaste. Conserva el nombre de la base y registra si hubo errores.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Verificación:** revisión documental con referencias oficiales. Compilación y ejecución en Windows de laboratorio pendientes; los resultados descritos son esperados, no pruebas ejecutadas.

Fuentes: [Code First](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/workflows/new-database) · [Conexión de modelos](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/configuring/connection-strings) · [Paquete EntityFramework](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/install) · [LocalDB](https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/sql-server-express-localdb).

[← Capítulo 01](01-distingue-entidad-contexto-y-orm.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 03 · Comprende convenciones y anotaciones
