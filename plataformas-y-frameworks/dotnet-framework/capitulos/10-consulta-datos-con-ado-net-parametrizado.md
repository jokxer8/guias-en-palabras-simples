# 10 · Consulta datos con ADO.NET parametrizado

[← Capítulo 09](09-gestiona-dependencias-con-nuget.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 11 · Separa dependencias y diseño

El informe de un almacén necesita buscar materiales por cantidad mínima. El número viene de una ficha, no de la instrucción SQL. Aprenderás a separar consulta y dato, abrir una conexión local, leer resultados y justificar una frontera de selección.

### Antes de continuar

**Requisitos:** Windows de laboratorio, proyecto 4.8 y SQL Server Express LocalDB preexistente (sin instalar). Para SQL desde cero consulta [SQL 01](../../../bases-de-datos/sql/capitulos/01-elige-columnas-de-una-tabla.md) y la guía [SQL](../../../bases-de-datos/sql/README.md); basta lectura conceptual si falta motor. C# de 02/04/06. Los ejemplos solo crean catálogo nuevo con nombre GUID; no uses otra conexión.

**Recupera sin mirar:** Recuerda comparación mayor o igual en 04; qué es un recurso que se cierra cuando sale de using en 06?

## Las piezas que vas a usar

- ADO.NET es una biblioteca para conectarse y enviar instrucciones al motor; en Framework 4.8 usamos `System.Data.SqlClient` de System.Data. SqlConnection representa la conexión, Open() la abre. using (var objeto = new Tipo(...)) delimita vida del recurso y lo libera incluso si falla.
- SQL es texto: SELECT elige columnas; FROM indica tabla, WHERE filtra filas y ORDER BY fija orden. `Cantidad >= @minimo` compara cada cantidad con un **parámetro**; @ identifica su nombre. >= incluye el límite, > no. Un solo = en SQL compara igualdad. En C# = asigna un valor, son contextos distintos. En SQL un cero es un valor; una consulta sin filas no es una cantidad cero.
- SqlCommand recibe texto y conexión; Parameters.Add registra nombre y SqlDbType.Int (entero SQL), Value asigna el dato. El punto accede a un miembro; coma separa argumentos. Para texto, SqlDbType.NVarChar describe texto Unicode; Add admite un tercer argumento, el tamaño, por ejemplo 30 para un campo de hasta 30 caracteres. No construyas WHERE concatenando entradas. Solo valores pueden parametrizarse, no nombres de tablas.
- ExecuteReader devuelve lector de filas; Read() avanza y responde true mientras haya fila. while repite cuando es true. GetString(0) y GetInt32(1) leen columnas según orden de SELECT (índice desde cero).
- Preparación auxiliar: Guid.NewGuid().ToString("N") obtiene un identificador único sin guiones. La cadena literal con prefijo @ de C# preserva la barra invertida; se conecta al catálogo master local solo para crear uno nuevo con prefijo fijo y GUID. CREATE DATABASE, CREATE TABLE e INSERT son preparación dada; no requieren escribirlos para resolver los retos. ExecuteNonQuery ejecuta esos comandos sin devolver filas. ChangeDatabase cambia a la base recién creada. Las comillas simples SQL delimitan texto. No modifiques el bloque de creación ni reutilices un nombre de base real.

## Del ejemplo a una hipótesis

**Predice primero:** Con Papel=1, Cinta=3, Tinta=5 y mínimo 3, qué filas entran? Qué diferencia habría al usar >3? Registra el orden alfabético por Nombre.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

Pega el siguiente Program.cs en proyecto de prueba clásico con referencia System.Data. El bloque inicial prepara datos; las decisiones empiezan en la consulta. Si no hay LocalDB, recorre los campos a mano sin afirmar ejecución.

~~~csharp
using System;
using System.Data;
using System.Data.SqlClient;

class Program
{
    static void Main()
    {
        string nombre = "ADOLab_" + Guid.NewGuid().ToString("N");
        using (var cn = new SqlConnection(
            @"Data Source=(localdb)\MSSQLLocalDB;Initial Catalog=master;Integrated Security=True"))
        {
            cn.Open();
            using (var prepara = new SqlCommand("CREATE DATABASE [" + nombre + "]", cn))
                prepara.ExecuteNonQuery();
            cn.ChangeDatabase(nombre);
            Console.WriteLine(nombre);
            using (var prepara = new SqlCommand(
                "CREATE TABLE Material (Nombre nvarchar(30) NOT NULL, Cantidad int NOT NULL); " +
                "INSERT INTO Material VALUES (N'Papel',1),(N'Cinta',3),(N'Tinta',5)", cn))
                prepara.ExecuteNonQuery();

            int limite = 3;
            using (var consulta = new SqlCommand(
                "SELECT Nombre, Cantidad FROM Material WHERE Cantidad >= @minimo ORDER BY Nombre", cn))
            {
                consulta.Parameters.Add("@minimo", SqlDbType.Int).Value = limite;
                using (var lector = consulta.ExecuteReader())
                {
                    while (lector.Read())
                        Console.WriteLine(lector.GetString(0) + ": " + lector.GetInt32(1));
                }
            }
        }
    }
}
~~~

Tras el nombre variable, se esperan Cinta: 3 y Tinta: 5. El texto SQL no cambia al modificar limite a 5; entonces solo Tinta entra. Si usa > para mínimo 3, pierde Cinta: la prueba del límite permite detectarlo. Si aparece «Must declare the scalar variable», compara @minimo en texto y en colección de parámetros y restablece coincidencia. Si falta LocalDB, detén y no pruebes en otra base. Conserva el nombre generado para organizar después las bases ficticias; no se enseña eliminación hoy.

![Dato tipado → Consulta parametrizada → Filas verificables](../assets/mapa-10.svg)

</details>

### ¿Cuándo usarlo?

Cuando una aplicación necesita consultar valores de un motor. No construyas nombres de tablas a partir de un parámetro: el identificador debe estar fijado por el diseño. ADO.NET trabaja con consultas explícitas; más adelante estudiarás separación de responsabilidades.

### Prácticas independientes

Resuelve cada caso por separado, con datos ficticios. Antes de abrir las pistas registra hipótesis y prueba. Si no cuentas con el entorno autorizado, entrega tu traza razonada y marca ejecución pendiente.

#### 1 · Fácil — Umbral

Usa el bloque de preparación anterior sin cambios. Prueba mínimo 1 y mínimo 4; mantén el texto fijo.

**Aceptación:** Entregable: consulta, parámetro Int y dos trazas ordenadas de nombres/cantidades.

#### 2 · Intermedia — Cero y ausencia

Con el mismo catálogo, consulta por cantidad exacta de 0 y de 3. Cambia comparación a igualdad (= en SQL) y usa parámetro.

**Aceptación:** Entrega ambas trazas, misma consulta para valores distintos; distingue ninguna fila de valor 0.

#### 3 · Difícil — Consulta de texto

Trabaja con mismo catálogo. Busca Nombre exacto con parámetro de texto nvarchar de longitud 30; Add acepta nombre, SqlDbType.NVarChar y tamaño 30. Comprueba Cinta y Cinta nueva (no existe). Si el resultado coincide en ambos, diagnostica.

**Aceptación:** Dos casos, tipo textual, separación de texto SQL y datos, reparación y reintento.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Anota aparte entorno y ayuda utilizada. Si una herramienta falta, la ejecución queda pendiente; vuelve a resolver un caso distinto antes de afirmar autonomía.

- **24 h:** Con mínimo 5 y 6, predice las filas usando >=.
- **7 días:** Compara SELECT Nombre,Cantidad ordenado por Nombre con una consulta de cantidad exacta 1 y una mínima 1. Qué resultados distinguen igualdad y rango?
- **30 días:** Informe de búsqueda por Nombre devuelve todo el catálogo independientemente del texto. Diseña prueba con Papel y Desconocido, revisa el WHERE y explica por qué un parámetro declarado pero no usado no basta.

- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-10).
- El repaso acumulativo del próximo módulo empezará al concluir sus capítulos y evaluación, no hoy. Consulta el [Plan Maestro](../PLAN-MAESTRO.md).

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Verificación:** revisión documental y razonamiento de casos; ejecución en Windows/entorno específico pendiente. Los resultados son modelos esperados, no observaciones de estudiantes. Revisión pedagógica real pendiente.

Fuentes: [Parámetros ADO.NET](https://learn.microsoft.com/en-us/dotnet/framework/data/adonet/configuring-parameters-and-parameter-data-types) · [Recuperación con DataReader](https://learn.microsoft.com/en-us/dotnet/framework/data/adonet/retrieving-data-using-a-datareader).

[← Capítulo 09](09-gestiona-dependencias-con-nuget.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 11 · Separa dependencias y diseño
