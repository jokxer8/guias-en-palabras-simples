# 02 · Crea tu primer modelo y consulta local

[← Capítulo 01](01-distingue-entidad-contexto-y-orm.md)

Una sala de lectura quiere registrar una ficha sencilla y recuperarla al instante. Hoy crearemos una base de laboratorio única, guardaremos una obra ficticia y abriremos otro contexto para comprobar que no estamos leyendo únicamente el objeto que quedó en memoria.


### Antes de continuar

**Requisitos y dos recorridos:** Para estudiar en papel solo necesitas las ideas del capítulo 01. Para ejecutar necesitas [la preparación del entorno](../PREPARA-TU-ENTORNO.md): Windows de laboratorio, proyecto C# .NET Framework 4.8, paquete EF6 y LocalDB ya disponibles o autorizados. Si faltan, sigue el recorrido conceptual y marca ejecución pendiente.

**Recupera sin mirar:** Una obra representada por un objeto tiene un título y una clave. ¿En qué se distingue ese objeto de una fila en una base? Explica tu respuesta con una ficha dibujada.

**Objetivo de hoy:** diferenciar agregar una entidad, confirmar cambios y comprobar la persistencia desde otro contexto del mismo catálogo. Una aplicación no debe afirmar que guardó una ficha solo porque la tiene en memoria.

## 1 · Reconoce qué cambia

Piensa en una tarjeta sobre un escritorio y un archivo de tarjetas guardado. La tarjeta todavía en tu mano no demuestra que la guardaste en el fichero. En EF6 distinguimos tres operaciones:

| Operación | Qué representa |
|---|---|
| `Add` | El contexto registra la intención de agregar el objeto. |
| `SaveChanges()` | Solicita confirmar los cambios en la base; puede fallar. |
| Consulta con contexto nuevo del mismo catálogo | Busca lo que se conservó, sin confiar en el objeto del contexto anterior. |

Una instancia nueva por sí sola no garantiza que estés consultando el mismo catálogo. El nombre de base debe coincidir.

## 2 · Observa y predice, sin abrir el programa completo

Usa tres tarjetas ficticias: A «Luz», B «Sol» y C «Mar». A se agregó y su guardado fue confirmado; B se agregó pero no se llamó a SaveChanges; C nunca se agregó.

Dibuja una columna para memoria y otra para base. Anota dónde está cada tarjeta y qué esperas recuperar desde otro contexto del mismo catálogo. Luego lee el fragmento mínimo: **pertenece al contexto ya preparado**; no es un programa autónomo.

~~~csharp
db.Obras.Add(new Obra { Titulo = "Luz" });
db.SaveChanges();
~~~

`db` representa el contexto; el punto permite acceder a su conjunto `Obras`. Una obra nueva se crea con `new Obra { ... }`, las llaves del inicializador asignan el título y el punto y coma cierra cada instrucción. Add prepara la inserción, SaveChanges pide guardarla. No supongas que la llamada tuvo éxito si el motor informa un error.

<details><summary>Contrasta tu predicción de las tres tarjetas</summary>

Solo A debe aparecer en otra consulta del mismo catálogo: está confirmada. B y C existen como objetos de la explicación, pero no como nuevas filas confirmadas. Esta es una predicción conceptual, no una prueba ejecutada.

</details>

## 3 · Modifica y completa antes del modelo

En el fragmento de A, cambia el título a «Nube». Después completa mentalmente esta secuencia: preparar una obra «Río»; abrir otro contexto del mismo catálogo sin confirmar; decidir si se recuperará «Río» y qué llamada faltó. Anota una hipótesis y la forma de comprobarla con otro contexto. No ejecutes estos fragmentos de forma aislada.

## 4 · Prepara el laboratorio solo si está disponible

La capacidad protagonista son las tres operaciones anteriores. La infraestructura que permite probarlas es auxiliar: clase, constructor, conexión y proyecto. No necesitas aprenderla toda de memoria para entender A, B y C. Si no conoces C#, refuerza [clases, propiedades y objetos](../../../programacion/csharp/capitulos/07-representa-tareas-con-clases.md), [métodos](../../../programacion/csharp/capitulos/05-divide-una-tarea-en-metodos.md) y [primer programa de consola](../../../programacion/csharp/capitulos/01-crea-y-ejecuta-una-aplicacion-de-consola.md). Para comprender una fila consultada, revisa [columnas de una tabla SQL](../../../bases-de-datos/sql/capitulos/01-elige-columnas-de-una-tabla.md). Puedes seguir leyendo mientras ese refuerzo queda pendiente.

Lee las tres etapas siguientes por separado; solo abre la que necesites para interpretar el modelo completo.

<details><summary>Etapa A · Forma de la entidad y contexto</summary>

**Entidad:** `class` declara una clase (una forma de objetos) y `{ }` delimitan su bloque. `public` permite acceso desde otros tipos; `int` entero, `string` texto. Las propiedades utilizan `get;` para leer y `set;` para asignar. `Id` se reconoce por convención Code First como clave y el proveedor SQL Server puede generar automáticamente el valor entero.

**Contexto:** `TallerContext : DbContext` significa que la clase TallerContext hereda del contexto EF6. El constructor tiene el nombre de su clase y `: base(conexion)` lleva su cadena de conexión a DbContext. Los signos `< >` de `DbSet<Obra>` indican que este conjunto guarda entidades de tipo Obra. Son elementos auxiliares ya preparados, no se pide rediseñarlos al comenzar.

</details>

<details><summary>Etapa B · Proyecto y conexión segura</summary>

`using System;` y `using System.Data.Entity;` permiten usar sus tipos. `static void Main()` inicia el programa; `void` significa que no devuelve dato. Dentro de Main, `Guid.NewGuid().ToString("N")` produce un identificador nuevo sin guiones para no reutilizar una base de datos anterior; `+` une cadenas y `=` asigna. Las comillas delimitan el texto y la arroba `@"..."` permite conservar literalmente la barra inversa.

La cadena de conexión es una dirección, no un algoritmo de guardado: `Data Source=(localdb)\MSSQLLocalDB` indica la instancia local, `Initial Catalog` el nombre y `Integrated Security=True` la identidad Windows; los puntos y coma separan opciones de conexión. Verifica ese destino antes de ejecutar; no uses servidor remoto ni credenciales.

`Database.SetInitializer(new CreateDatabaseIfNotExists<TallerContext>())` selecciona una estrategia que crea la base si falta. No la sustituyas por un inicializador que borra.

</details>

<details><summary>Etapa C · Dos contextos y una lectura</summary>

Dentro de Main, `using (var db = new TallerContext(conexion))` libera el contexto al terminar las llaves; `var` deduce el tipo y `new` construye el objeto. Los paréntesis delimitan la llamada y sus argumentos. El primer contexto agrega y confirma; el segundo recibe **la misma** cadena y consulta. Con `foreach (var obra in db.Obras)`, `in` indica la colección recorrida y `Console.WriteLine(obra.Titulo)` muestra cada título. No es requisito memorizar toda la infraestructura; señala en qué dos bloques ocurren guardado y lectura.

</details>

## 5 · Modelo completo del laboratorio

Antes de abrirlo, registra tu predicción: ¿qué título aparecerá en el segundo contexto tras confirmar una obra? ¿qué cambiaría si omites SaveChanges?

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

**Incidencia sin causa revelada:** Caso ficticio de diagnóstico: el registro de la sesión de escritura indica catálogo `EF6Practica_Aula`, operación Add completada y confirmación de 1 cambio; la sesión de lectura indica catálogo `EF6Practica_Lectura`, consulta completada y 0 filas. Sin actuar sobre esos nombres ficticios, identifica qué evidencia necesitas comparar, escribe una hipótesis, un cambio aislado al modelo preparado y cómo comprobar que dos títulos iguales conservan dos claves distintas. Luego consulta las pistas o la rectificación.

**Aceptación:** Comprueba nombre repetido con claves distintas, guarda y vuelve a consultar; documenta nombre de base, contexto y condición de guardado.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** En base ficticia imagina insertar «Lápiz» y «Regla», guardar solo la primera; predice qué permite recuperar nueva sesión y qué falta probar. Explica cuál operación confirmó la escritura.
- **7 días:** Sin ejecutar, dibuja la secuencia de tres obras: agregar A, confirmar A, agregar B sin confirmar. Abre otro contexto del mismo catálogo y predice qué recupera; C queda solo como una instancia local.
- **30 días:** Una obra aparece en el primer proceso pero no en el segundo. Considera ausencia de SaveChanges y uso de catálogo distinto como hipótesis separadas; propone evidencia del catálogo y guardado sin alterar bases reales.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-02).
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Verificación:** revisión documental con referencias oficiales. Compilación y ejecución en Windows de laboratorio pendientes; los resultados descritos son esperados, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Code First](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/workflows/new-database) · [Conexión de modelos](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/configuring/connection-strings) · [Paquete EntityFramework](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/install) · [LocalDB](https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/sql-server-express-localdb).

[← Capítulo 01](01-distingue-entidad-contexto-y-orm.md)

**Siguiente:** [Siguiente · capítulo 03](03-comprende-convenciones-y-anotaciones.md) cuando hayas terminado las prácticas.
