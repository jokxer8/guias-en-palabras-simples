# 02 · Crea tu primer modelo y consulta local

[← Capítulo 01](01-distingue-entidad-contexto-y-orm.md)

Una sala de lectura quiere registrar una ficha sencilla y recuperarla al instante. Hoy crearemos una base de laboratorio única, guardaremos una obra ficticia y abriremos otro contexto para comprobar que no estamos leyendo únicamente el objeto que quedó en memoria.


### Antes de continuar

**Requisitos:** Proyecto aislado de .NET Framework 4.8, EF6 y LocalDB según 02, exclusivamente un catálogo nuevo de prueba. Para ejercicios en papel no hace falta instalar nada.

**Recupera sin mirar:** Recuerda objeto, fila, Id, contexto y diferencia memoria/disco. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Add prepara inserción y SaveChanges persiste; nuevo contexto confirma.

## Las piezas que vas a usar

- Trabaja con `class` (declara una clase) y llaves `{ }` (delimitan bloques). `public` permite acceder desde otros tipos. `int` es entero, `string` texto y `void` indica que un método no devuelve un dato. `static void Main()` inicia el programa sin recibir parámetros.
- Las propiedades usan `get;` para leer y `set;` para asignar. `Id` se reconoce, por convención Code First, como clave. El proveedor de SQL Server puede generar automáticamente la clave entera.
- Los dos puntos `:` en `TallerContext : DbContext` expresan que la primera clase hereda de la segunda. El constructor tiene el mismo nombre de su clase y `: base(conexion)` pasa su cadena de conexión a DbContext. `DbSet<Obra>` usa los signos menor y mayor para indicar el tipo de entidad del conjunto.
- `using System;` y `using System.Data.Entity;` permiten emplear tipos de esos espacios de nombres. Dentro de Main, `using (var db = new TallerContext(conexion))` tiene otro propósito: liberar los recursos del contexto al cerrar las llaves. `var` deja que el compilador deduzca el tipo; `new` crea un objeto.
- El punto accede a propiedades o métodos; los paréntesis sirven para una llamada y contienen argumentos. `Guid.NewGuid().ToString("N")` genera un identificador y lo convierte a texto sin guiones. `+` une dos cadenas. `=` asigna; el punto y coma termina una instrucción. Las comillas delimitan una cadena; la `@` antes de ellas conserva la barra inversa sin duplicarla. `Data Source=(localdb)\MSSQLLocalDB` elige la instancia local de SQL Server Express; los paréntesis son parte de su nombre en la cadena, no una llamada C#. `Initial Catalog` indica el nombre de base; `Integrated Security=True` usa la identidad Windows, no una contraseña. Los signos de punto y coma dentro de la cadena separan opciones; el igual de esas opciones asigna valores de conexión, no variables C#.
- `Database.SetInitializer` establece la estrategia de inicialización. `new CreateDatabaseIfNotExists<TallerContext>()` crea solo si falta la base; no elijas inicializadores que borran. `new Obra { Titulo = "Luz del mar" }` crea un objeto y establece su título. `Add` registra la entidad para inserción. `SaveChanges()` solicita confirmar cambios en la base; un objeto agregado aún no es una fila confirmada.
- `foreach (var obra in db.Obras)` recorre las entidades obtenidas, una por una. `in` indica el conjunto recorrido; `Console.WriteLine()` muestra lo entregado.


### ¿Por qué?

Una aplicación no debe declarar que guardó datos simplemente porque existen en memoria.

### ¿Para qué?

Para observar cómo Code First relaciona una clase con una tabla, guarda un objeto y permite leerlo después.

## Del ejemplo a una hipótesis

**Predice primero:** Predice qué observarás en contexto nuevo tras guardar una fila en catálogo aislado. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


![Crear un modelo, guardar y leer desde un contexto nuevo.](../assets/mapa-02.svg)


</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Al iniciar un modelo nuevo de laboratorio y confirmar que las clases y el almacenamiento se comunican correctamente. En un sistema real las migraciones y las reglas de permisos se planifican antes.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

En nueva base LocalDB desechable registra una ficha «Regla» y consulta nuevo contexto.

**Aceptación:** Registra un catálogo desechable y su consulta desde contexto nuevo después de SaveChanges; si no ejecutas, marca predicción.

#### 2 · Intermedia — transferencia

Crea otra base desechable con una entidad `Herramienta` (Id entero y Nombre texto) y un conjunto Herramientas. Registra «Llave inglesa» y «Alicate» por separado, confirma los cambios y recupéralos desde un contexto nuevo. Predice cuántos nombres deben aparecer, sin exigir orden porque no lo especificaste. Conserva el nombre de la base y registra si hubo errores.

**Aceptación:** Registra las dos inserciones y consulta independiente; compara contenido y recuento sin exigir un orden no definido.

#### 3 · Difícil — creación y diagnóstico

En nueva base registra dos fichas de mismo nombre con Id autogenerados; muestra recuento y claves en contexto nuevo sin exigir orden.

**Incidencia sin causa revelada:** Se recupera cero tras agregar objeto. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Comprueba nombre repetido con claves distintas, guarda y vuelve a consultar; documenta nombre de base, contexto y condición de guardado.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** En base ficticia imagina insertar «Lápiz» y «Regla», guardar solo la primera; predice qué permite recuperar nueva sesión y qué falta probar.
- **7 días:** resuelve la recuperación de [módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1), indicando qué parte aplica a DbSet, Add, SaveChanges y nuevo contexto.
- **30 días:** completa la transferencia de [módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Verificación:** revisión documental con referencias oficiales. Compilación y ejecución en Windows de laboratorio pendientes; los resultados descritos son esperados, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Code First](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/workflows/new-database) · [Conexión de modelos](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/configuring/connection-strings) · [Paquete EntityFramework](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/install) · [LocalDB](https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/sql-server-express-localdb).

[← Capítulo 01](01-distingue-entidad-contexto-y-orm.md)

**Siguiente:** [Siguiente · capítulo 03](03-comprende-convenciones-y-anotaciones.md) cuando hayas terminado las prácticas.
