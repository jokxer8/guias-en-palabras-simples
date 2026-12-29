# 11 · Genera modelos desde una base y usa tipos complejos

[← Capítulo 10 ](10-carga-relaciones-y-evita-consultas-repetidas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 12](12-distingue-proveedores-y-mapeos-avanzados.md)

Recibes una copia de un catálogo de oficinas que ya tiene filas. Quieres entender qué clases corresponden a sus tablas sin alterar la base de origen. Separaremos inspección de generación.

### Antes de continuar

**Requisitos:** EF6, no EF Core. Repasa relación y clave de 03/05, mapeo de 04, migración de 07, consultas de 08. Solo ambiente Windows Framework 4.8, herramientas EF6 de Visual Studio y copia local autorizada si ya existen. Para lectura usa el esquema suministrado; no necesitas conectarte.

**Recupera sin mirar:** Qué identifica la clave primaria, y qué diferencia hay entre una migración que altera esquema y una consulta de lectura?

## Las piezas que vas a usar

- Database First es un modelo generado a partir de una base existente. El diseñador EF6 de Visual Studio puede construir un archivo EDMX con modelo conceptual, estructura de almacenamiento y correspondencias; genera código C# mediante plantillas. Code First desde base existente genera clases y configuración, no requiere EDMX. No son la misma ruta. Antes de generar, compara claves, tipos y relaciones de la copia con el catálogo observado.
- Un tipo complejo agrupa propiedades sin identidad propia. En Code First EF6, `[ComplexType]` marca una clase sin clave independiente; `[Column("Zona")]` mapea una propiedad a columna exacta. `public string Zona { get; set; }` permite leer o asignar texto. El atributo requiere System.ComponentModel.DataAnnotations.Schema. La propiedad `Ubicacion` de una entidad contiene las dos piezas; no agrega una tabla por sí sola.
- `Database.SetInitializer<Contexto>(null)` en EF6 deshabilita inicialización automática para ese tipo de contexto Code First; los signos < > indican el tipo al que se aplica, null indica que no se selecciona estrategia. No evita que otras instrucciones escriban datos ni reemplaza permisos de base. No ejecutes inicializadores destructivos ni migraciones en la base existente.

## Del ejemplo a una hipótesis

**Predice primero:** Esquema ficticio Oficina: Id entero clave, Zona texto, Piso entero; filas (11,Norte,0), (12,Norte,3), (13,Sur,0). Cuántas entidades hay? ¿Cuántas tablas necesita un tipo complejo Ubicacion compuesto por Zona y Piso?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

~~~csharp
// Fragmento Code First EF6 de correspondencia (no es una conexión)
using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

[ComplexType]
public class Ubicacion
{
    [Column("Zona")]
    public string Zona { get; set; }
    [Column("Piso")]
    public int Piso { get; set; }
}

[Table("Oficina")]
public class Oficina
{
    [Key]
    public int Id { get; set; }
    public Ubicacion Ubicacion { get; set; }
}
~~~

Tres entidades, una tabla; dos oficinas pueden compartir valores de ubicación sin ser la misma entidad. El ejemplo solo muestra correspondencia, no genera EDMX, consulta ni crea base. En Windows ya preparado, crea proyecto separado; con el asistente ADO.NET Entity Data Model elige EF Designer from database y una copia autorizada de solo lectura, selecciona Oficina y revisa correspondencias sin guardar cambios en la base. Si eliges Code First from database, revisa clases y configuración; la clase anterior ilustra un ajuste manual, no el resultado exacto de un asistente. Si no hay copia o no puedes confirmar la conexión, cancela. Una propiedad Piso de texto en el esquema del modelo es indicio de incompatibilidad; revisa columna y tipo, corrige modelo en copia. No des por validado el modelo solo por ver el diagrama.

</details>

![Copia de esquema → Modelo generado → Inspección sin escritura](../assets/mapa-11.svg)

### Cuándo usarlo

Para mantener un sistema con esquema previo. Un tipo complejo es útil cuando valores pertenecen a su entidad; para una sala compartida con identidad y referencias independientes, considera la relación enseñada en 05, no un tipo complejo.

### Prácticas independientes

Resuelve cada reto desde sus propios datos. Entrega código o traza razonada según entorno; distingue hipótesis de ejecución.

#### 1 · Fácil — Identidad frente a valor

Con Oficina (11,Norte,0),(12,Norte,3),(13,Sur,0), dibuja entidad y tipo complejo. Entrega conteo de entidades, tablas y filas con Piso 0; explica por qué 0 no es ausencia.

**Aceptación:** Identidades 11/12/13 distintas; no agrupa por zona.

#### 2 · Intermedia — Compara mapeos

Copia de tabla Local: Id entero clave, Calle texto, Numero entero; filas (2,A,4),(3,A,9). Un borrador mapea Numero como texto y olvida clave. Diseña clase Local y tipo complejo Direccion con Calle y Numero. Entrega dos problemas, correspondencia y traza de ambas filas.

**Aceptación:** Identifica ambos defectos, mantiene entero/clave y dos identidades.

#### 3 · Difícil — Elige ruta sin alterar origen

Proyecto legado tiene EDMX y tabla Inscripcion(Id clave, Curso texto). Necesitas revisar dos filas (7,X),(8,X), pero no hay copia autorizada. Redacta plan de inspección y decisión al recibir una copia; compara con Code First. Explica por qué deshabilitar inicializador no garantiza que no se escriba.

**Aceptación:** No conexión ni cambio sin copia; diferencia EDMX/clases; verifica clave y fila.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra aparte entorno y repetición.

- **24 h:** Tabla local (5,A,0),(6,A,1): distingue entidad y ubicación.
- **7 días:** Si se cambia Piso de int a string por error, qué verificas antes de guardar modelo?
- **30 días:** Una habitación tiene Id propio y varias oficinas la referencian. Decide tipo complejo o entidad relacionada.

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-11).

El repaso acumulativo del módulo se inicia al concluir sus capítulos y evaluación, no hoy.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Verificación:** revisión documental y razonamiento de casos; ejecución del entorno específico y aprendizaje observado pendientes.

Fuentes: [Database First EF6](https://learn.microsoft.com/en-us/ef/ef6/modeling/designer/workflows/database-first) · [Code First desde base existente](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/workflows/existing-database) · [Convenciones Code First](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/conventions/built-in) · [SetInitializer](https://learn.microsoft.com/en-us/dotnet/api/system.data.entity.database.setinitializer?view=entity-framework-6.2.0).

[← Capítulo 10 ](10-carga-relaciones-y-evita-consultas-repetidas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 12](12-distingue-proveedores-y-mapeos-avanzados.md)
