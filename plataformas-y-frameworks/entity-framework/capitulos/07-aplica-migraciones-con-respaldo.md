# 07 · Aplica migraciones con respaldo

[← Capítulo 06](06-modela-muchos-a-muchos-y-herencia.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-consulta-proyecta-y-distingue-seguimiento.md)

Una biblioteca ficticia guarda fichas con título y necesita añadir una nota opcional. Aprenderemos a revisar un cambio de esquema sin perder el dato anterior.


### Antes de continuar

**Requisitos:** Proyecto aislado de .NET Framework 4.8, EF6 y LocalDB según 02, exclusivamente un catálogo nuevo de prueba. Para ejercicios en papel no hace falta instalar nada.

**Recupera sin mirar:** Recuerda modelo, mapeo y base desechable. Distingue copia de producción. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Una migración es cambio de esquema; leer Up/Down y recuperar copia precede a aplicar.

## Las piezas que vas a usar

- Una migración registra cambios de tablas o columnas derivados del modelo Code First. Up describe cómo avanzar y Down cómo revertir el esquema. Down no es un respaldo: puede eliminar datos.
- La consola del administrador de paquetes de Visual Studio no es la ventana de ejecución de tu programa. Enable-Migrations habilita migraciones; Add-Migration genera código; Update-Database aplica cambios. Los guiones forman parte de los nombres; -Script genera SQL sin aplicarlo; -SourceMigration y -TargetMigration delimitan versiones; $InitialDatabase (la variable comienza con $) representa el estado sin migraciones. -ConnectionStringName identifica una conexión nombrada.
- DbContext("name=...") exige una entrada de configuración. Los pares clave=valor en la conexión se separan por punto y coma. Data Source=(localdb)\MSSQLLocalDB selecciona LocalDB; Initial Catalog nombra la base; Integrated Security=True utiliza la identidad local de Windows.
- Database.SetInitializer<T>(null) evita creación automática al ejecutar el programa. Any() comprueba si hay filas; ! invierte el booleano. Single() exige una fila. string es opcional en EF6 Code First salvo restricción explícita.
- BACKUP DATABASE crea una copia de seguridad y RESTORE VERIFYONLY comprueba su legibilidad, no restaura ni demuestra recuperación completa. DISK señala el archivo, COPY_ONLY preserva la estrategia de respaldos habitual y CHECKSUM comprueba la integridad durante la operación. En SQL los corchetes delimitan identificadores, N'...' es texto Unicode.

### ¿Por qué?

Cambiar una clase no modifica por sí solo y de forma segura una base existente.

### ¿Para qué?

Para comprobar un cambio aditivo, conservar una copia anterior y verificar qué datos permanecen.

## Del ejemplo a una hipótesis

**Predice primero:** Antes de ver comandos, predice qué consecuencias tienen Up y Down sobre una columna nueva. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


Solo en Windows de laboratorio ya equipado con Visual Studio, .NET Framework 4.8, EF6, LocalDB e interfaz SQL. Si falta algo, lee sin ejecutar. Crea un proyecto nuevo de consola y selecciona ese mismo proyecto como inicio y predeterminado de la consola de paquetes. No descargues paquetes. En App.config conserva la configuración generada por EF6 y añade dentro de configuration un elemento connectionStrings (o agrega solo add si ya existe). Las comillas delimitan atributos XML y /> cierra la etiqueta.

~~~xml
<connectionStrings>
  <add name="ConexionMigracionesLab" providerName="System.Data.SqlClient"
       connectionString="Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=EF6Migraciones_Lab_701;Integrated Security=True" />
</connectionStrings>
~~~

701 es un ejemplo. Elige un sufijo exclusivo, comprueba que esa base no existe en LocalDB y usa el mismo nombre en todos los pasos. Si no puedes confirmar destino, detente. Program.cs:

~~~csharp
using System;
using System.Data.Entity;
using System.Linq;

public class Ficha
{
    public int Id { get; set; }
    public string Titulo { get; set; }
}

public class FichaContext : DbContext
{
    public FichaContext() : base("name=ConexionMigracionesLab") { }
    public DbSet<Ficha> Fichas { get; set; }
}

class Program
{
    static void Main()
    {
        Database.SetInitializer<FichaContext>(null);
        using (var db = new FichaContext())
        {
            if (!db.Fichas.Any())
            {
                db.Fichas.Add(new Ficha { Titulo = "Guía" });
                db.SaveChanges();
            }
            Console.WriteLine(db.Fichas.Single().Titulo);
        }
    }
}
~~~

Compila, pero no ejecutes todavía. En la consola de paquetes:

~~~powershell
Enable-Migrations -ContextTypeName FichaContext
Add-Migration Inicial
Update-Database -Script -SourceMigration $InitialDatabase -TargetMigration Inicial -ConnectionStringName ConexionMigracionesLab
~~~

Revisa que AutomaticMigrationsEnabled sea false en la configuración generada y que el SQL cree solo las tablas esperadas y registre el historial. Solo si el catálogo es el nuevo y local:

~~~powershell
Update-Database -TargetMigration Inicial -ConnectionStringName ConexionMigracionesLab
~~~

Ejecuta Main: esperamos Guía. Detén el programa. En una interfaz SQL de la misma instancia, crea un respaldo en una carpeta privada de laboratorio existente que LocalDB pueda escribir. Sustituye la ruta por esa ubicación y usa un nombre de archivo nuevo, inexistente; no sobrescribas.

~~~sql
BACKUP DATABASE [EF6Migraciones_Lab_701]
TO DISK = N'C:\LabEF6\FichaInicial_701.bak'
WITH COPY_ONLY, CHECKSUM, NOINIT;
RESTORE VERIFYONLY
FROM DISK = N'C:\LabEF6\FichaInicial_701.bak'
WITH CHECKSUM;
~~~

NOINIT conserva conjuntos existentes, pero el archivo debe ser nuevo. Si falla el respaldo o su verificación, no avances. Conserva el archivo y resultado. Añade public string Nota { get; set; } dentro de Ficha. Compila y genera el cambio:

~~~powershell
Add-Migration AgregaNota
Update-Database -Script -SourceMigration Inicial -TargetMigration AgregaNota -ConnectionStringName ConexionMigracionesLab
~~~

Examina el código generado y SQL antes de ejecutar. Debe añadir una columna opcional, no eliminar o recrear una tabla. Predice el título y nota de la fila existente. Si aparece DROP u otra operación inesperada, detente. Solo con la copia comprobada y el catálogo ficticio:

~~~powershell
Update-Database -TargetMigration AgregaNota -ConnectionStringName ConexionMigracionesLab
~~~

Añade Console.WriteLine(db.Fichas.Single().Nota == null); en Main, después de imprimir título. Esperamos Guía y True. Comprueba el historial de migraciones sin editarlo. No elimines las copias ni ejecutes una migración inversa en datos reales.

![Modelo inicial → Respaldo y revisión → Cambio comprobado](../assets/mapa-07.svg)


</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Para evolucionar un esquema existente con cambios explicables y comprobables; producción requiere una revisión y restauración comprobada independientes.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

En papel describe Up y Down al agregar Ubicacion opcional.

**Aceptación:** Describe el efecto de Up/Down y pérdida posible en un diagrama, sin ejecutar cambios.

#### 2 · Intermedia — transferencia

En otro catálogo local nuevo, crea una ficha con Descripcion y valor "Mapa". Genera la primera migración, guarda una fila y haz un respaldo comprobado. Agrega Ubicacion opcional e inspecciona el segundo cambio. Antes de aplicar, explica qué debería hacer Up y qué perderías si Down quita una columna con datos.

**Aceptación:** Registra respaldo comprobado, inspección de cambios y criterio para detenerse si no puede restaurarse.

#### 3 · Difícil — creación y diagnóstico

Sobre un catálogo nuevo sin datos reales, guarda dos filas, registra respaldo verificado y genera migración que agrega propiedad opcional; compara recuento antes/después.

**Incidencia sin causa revelada:** La migración genera una eliminación inesperada. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Documenta dos filas antes/después, propiedad opcional e inspección del cambio; no apliques si respaldo o revisión no se pueden verificar.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Añade columna Nota opcional a ficha con dos filas; dibuja Up y Down y qué se perdería si Nota ya contiene texto.
- **7 días:** resuelve la recuperación de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2), indicando qué parte aplica a Migración Up/Down y respaldo comprobado.
- **30 días:** completa la transferencia de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Verificación:** revisión documental; ejecución, respaldo y restauración en Windows/LocalDB pendientes. No se modificó una base real.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Migraciones Code First EF6](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/migrations/) · [BACKUP](https://learn.microsoft.com/en-us/sql/t-sql/statements/backup-transact-sql) · [RESTORE VERIFYONLY](https://learn.microsoft.com/en-us/sql/t-sql/statements/restore-statements-verifyonly-transact-sql).

[← Capítulo 06](06-modela-muchos-a-muchos-y-herencia.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-consulta-proyecta-y-distingue-seguimiento.md)

**Siguiente:** [Siguiente · capítulo 08](08-consulta-proyecta-y-distingue-seguimiento.md) cuando hayas terminado las prácticas.
