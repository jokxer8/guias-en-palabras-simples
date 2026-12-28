# 09 · Gestiona cambios, estados y transacciones

[← Capítulo 08](08-consulta-proyecta-y-distingue-seguimiento.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente · 10](10-carga-relaciones-y-evita-consultas-repetidas.md)

Una biblioteca pasa libros de un estante a otro: si disminuye el primero y no aumenta el segundo, desaparecen ejemplares del inventario. EF6 permite agrupar cambios relacionados en una transacción. Aprenderás a distinguir intención en memoria y persistencia comprobada, haciendo que una operación doble se confirme entera o se revierta.

### Antes de continuar

**Requisitos:** Recupera [02](02-crea-tu-primer-modelo-y-consulta.md), [05](05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md) y [08](08-consulta-proyecta-y-distingue-seguimiento.md). Windows con Framework 4.8, EF6 y LocalDB ya disponibles para ejecutar; en papel usa las fichas descritas. Contextos nuevos y catálogo desechable con GUID, nunca producción.

**Recupera sin mirar:** Qué ocurre al modificar una ficha seguida por el contexto sin SaveChanges? Para verificar persistencia, qué contexto conviene abrir?

## Las piezas que vas a usar

- EF6 mantiene un **estado** por entidad. Added: marcada para insertar; Unchanged: seguida sin cambios; Modified: cambios detectados; Deleted: marcada para borrar; Detached: sin seguimiento. Add, Remove y SaveChanges no son sinónimos. Remover sin guardar no borra en la base.
- `db.Entry(ficha).State` consulta el estado de la entidad; `db.ChangeTracker.DetectChanges()` fuerza reconocimiento de modificaciones antes de inspeccionarlo. En el contexto nuevo, una consulta normal empieza en Unchanged; Add se observa Added.
- SaveChanges envía los cambios pendientes; por defecto una llamada se ejecuta en transacción propia si no hay una externa. Confirmar cada mitad por separado no garantiza que una regla doble se cumpla. BeginTransaction() abre una transacción explícita que engloba las llamadas en ese contexto; Commit confirma, Rollback deshace cambios no confirmados. El estado en memoria tras Rollback no representa necesariamente el estado persistido: abandona el contexto y vuelve a leer.
- `Single(f => f.Titulo == "A")` selecciona exactamente una fila o produce error si hay cero o más de una. => expresa regla de selección, == compara igualdad. -= y += restan/suman a la propiedad. bool almacena true/false; if decide una rama y else la alternativa.
- En el ejemplo el monto es fijo, positivo y no supera saldo; no es una app multiusuario ni garantiza protección contra operaciones concurrentes. El catálogo se crea antes de empezar la transacción. Aquí el rollback explícito representa cancelación prevista y Dispose al salir de using revierte transacciones no confirmadas. No intentes reutilizar contexto si hay un error.

## Del ejemplo a una hipótesis

**Predice primero:** Partimos de A=7, B=2, traslado de 3. Si disminuimos A y aumentamos B dentro de la transacción, qué veremos en un contexto nuevo tras cancelar y qué tras confirmar?

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

En un proyecto nuevo según 02, con Program.cs completo:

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

public class TrasladoContext : DbContext
{
    public TrasladoContext(string conexion) : base(conexion) { }
    public DbSet<Ficha> Fichas { get; set; }
}

class Program
{
    static void Main()
    {
        string nombre = "EF6Traslado_" + Guid.NewGuid().ToString("N");
        string conexion = @"Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=" +
            nombre + ";Integrated Security=True";
        Console.WriteLine(nombre);
        Database.SetInitializer(new CreateDatabaseIfNotExists<TrasladoContext>());
        using (var db = new TrasladoContext(conexion))
        {
            var a = new Ficha { Titulo = "A", Cantidad = 7 };
            db.Fichas.Add(a);
            db.Fichas.Add(new Ficha { Titulo = "B", Cantidad = 2 });
            Console.WriteLine(db.Entry(a).State);
            db.SaveChanges();
            Console.WriteLine(db.Entry(a).State);
        }

        bool confirmar = false;
        using (var db = new TrasladoContext(conexion))
        using (var tx = db.Database.BeginTransaction())
        {
            var a = db.Fichas.Single(f => f.Titulo == "A");
            var b = db.Fichas.Single(f => f.Titulo == "B");
            a.Cantidad -= 3;
            db.ChangeTracker.DetectChanges();
            Console.WriteLine(db.Entry(a).State);
            db.SaveChanges();
            b.Cantidad += 3;
            db.SaveChanges();
            if (confirmar)
                tx.Commit();
            else
                tx.Rollback();
        }

        using (var db = new TrasladoContext(conexion))
        {
            foreach (var f in db.Fichas.OrderBy(f => f.Titulo))
                Console.WriteLine(f.Titulo + ": " + f.Cantidad);
        }
    }
}
~~~

Predicción razonada: Added, Unchanged, Modified; al cancelar, A: 7 y B: 2. Cambia solo confirmar a true y ejecuta de nuevo en otro catálogo GUID: A: 4 y B: 5. Ambas mantienen total nueve. Una versión sin transacción que guarda ambas mitades aunque se solicite cancelar viola la decisión; otra que guarda solo A pierde 3 unidades. Comprobar suma no basta: verifica ambos saldos individualmente. Si el estado impreso no es Modified, confirma que modificaste la propiedad y que se siguió la entidad; consulta el estado tras DetectChanges. Si el catálogo o motor falla, no cambies conexión.

![Cambio detectado → Guardar en transacción → Confirmar o revertir](../assets/mapa-09.svg)

</details>

### ¿Cuándo usarlo?

Cuando varias escrituras relacionadas no deben quedar parcialmente guardadas. Para una sola llamada SaveChanges la transacción automática suele bastar; no extiendas transacciones durante pausas de usuario. La cancelación en memoria no equivale a reversión persistida.

### Prácticas independientes

Resuelve cada caso por separado, con datos ficticios. Antes de abrir las pistas registra hipótesis y prueba. Si no cuentas con el entorno autorizado, entrega tu traza razonada y marca ejecución pendiente.

#### 1 · Fácil — Estados

Con el programa base, sustituye los valores iniciales por A=6 y B=1. Conserva monto 3. Predice Added y Unchanged para A; tras cambiar cantidad y detectar cambios, indica estado y saldos con confirmación.

**Aceptación:** Traza tres estados y saldos de contexto nuevo, no solo total.

#### 2 · Intermedia — Cancelación

Nuevo catálogo A=5, B=4: traslado 2. Compara confirmar falso y verdadero en dos ejecuciones con bases distintas.

**Aceptación:** Cuatro saldos, conservación del total 9 y decisión de cancelación, sin reutilizar contexto.

#### 3 · Difícil — Interrupción

Con A=9, B=0, traslado 4, simula que se cancela entre las mitades sin provocar una excepción real: en otra copia, tras el primer SaveChanges llama Rollback y omite la segunda mitad y el Commit. Contrasta la versión normal confirmada.

**Aceptación:** Saldos finales de ambos casos; identifica el defecto de una primera escritura ya confirmada sin transacción.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Anota aparte entorno y ayuda utilizada. Si una herramienta falta, la ejecución queda pendiente; vuelve a resolver un caso distinto antes de afirmar autonomía.

- **24 h:** Con A=4,B=5, traslado 1, predice cancelar y confirmar.
- **7 días:** Si A=6,B=2, traslado 1, y ambos cambios son enviados pero luego se cancela, representa estados en memoria vs consulta en otro contexto.
- **30 días:** Una ficha leída con AsNoTracking en 08 ha cambiado su Cantidad de 3 a 9; no aparece en el contexto de seguimiento ni se guardó la nueva cantidad. Propón cómo comprobar si la base cambió y una forma segura de actualizar luego una ficha seguida, sin usar el contexto anterior.

- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-09).
- El repaso acumulativo del próximo módulo empezará al concluir sus capítulos y evaluación, no hoy. Consulta el [Plan Maestro](../PLAN-MAESTRO.md).

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Verificación:** revisión documental y razonamiento de casos; ejecución en Windows/entorno específico pendiente. Los resultados son modelos esperados, no observaciones de estudiantes. Revisión pedagógica real pendiente.

Fuentes: [Estados EF6](https://learn.microsoft.com/en-us/ef/ef6/saving/change-tracking/entity-state) · [Transacciones EF6](https://learn.microsoft.com/en-us/ef/ef6/saving/transactions).

[← Capítulo 08](08-consulta-proyecta-y-distingue-seguimiento.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente · 10](10-carga-relaciones-y-evita-consultas-repetidas.md)
