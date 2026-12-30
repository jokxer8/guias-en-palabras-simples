# 12 · Acceso seguro a datos

[← Capítulo 11](11-errores-y-depuracion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 13 →](13-windows-forms-y-wpf.md)

**Meta:** Leer filas por un criterio usando un parámetro, distinguir ausencia de cero y conservar el origen.

## Antes de empezar

Una tienda consulta existencias. Una consulta es una pregunta a una base de datos (tabla con filas y columnas). Separar el valor que llega de la persona de las instrucciones SQL evita que los datos se interpreten como instrucciones. Leer no es actualizar.

**Requisitos y preparación:** [09: LINQ](09-genericos-y-linq.md), [10: Using](10-archivos-compresion-y-using.md), [11: errores](11-errores-y-depuracion.md). Puedes seguir el modelo en papel. Para práctica real solo si ya está autorizado y referenciado Microsoft.Data.Sqlite en un proyecto .NET moderno; si no, no instales nada. No uses bases existentes. La conexión :memory: crea una base desechable solo durante esa conexión.

## Las piezas que vas a usar

- Imports Microsoft.Data.Sqlite da acceso a un proveedor ADO.NET concreto. SqliteConnection abre conexión; Open activa el canal. Using libera el recurso; CreateCommand prepara una orden; CommandText guarda SQL como texto.
- CREATE TABLE define columnas; INSERT INTO agrega filas ficticias para preparar la práctica; no se exige escribir estas instrucciones de memoria. ExecuteNonQuery ejecuta esa preparación sin lector de filas.
- SELECT nombre, stock FROM inventario WHERE nombre = $nombre pide columnas y filtra por igualdad; $nombre es un marcador de parámetro del proveedor SQLite. AddWithValue enlaza el valor sin concatenarlo; no interpolar cadenas en SQL.
- ExecuteReader devuelve lector; Read avanza fila y devuelve Boolean; GetString(0) lee primera columna, GetInt32(1) la segunda. While repite mientras Read es verdadero. contador permite diferenciar 0 existencias de 0 filas. & une textos en VB.
- Cada Using anidado se libera en orden inverso; una conexión real exige proveedor compatible, configuración segura y permisos mínimos. SQL Server u Oracle no son SQLite ni comparten necesariamente marcadores.

## Del problema al ejemplo

**Predice primero:** Predice filas para "Lápiz", "Goma" y "Ausente". Goma tiene saldo cero: debe confundirse con una búsqueda sin coincidencias?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Conexión desechable → Consulta con parámetro → Leer filas y cerrar](../assets/mapa-12.svg)

Programa de laboratorio opcional (sin dependencias nuevas para quien solo lee). Cambia únicamente el valor del parámetro dentro del segundo Using y conserva la conexión de memoria.

~~~vb
Option Strict On
Imports Microsoft.Data.Sqlite
Module Program
    Sub Main()
        Using conexion As New SqliteConnection("Data Source=:memory:")
            conexion.Open()
            Using preparar As SqliteCommand = conexion.CreateCommand()
                preparar.CommandText = "CREATE TABLE inventario(nombre TEXT, stock INTEGER); INSERT INTO inventario VALUES ('Lápiz',4),('Goma',0),('Lápiz',2);"
                preparar.ExecuteNonQuery()
            End Using
            Using consulta As SqliteCommand = conexion.CreateCommand()
                consulta.CommandText = "SELECT nombre, stock FROM inventario WHERE nombre = $nombre ORDER BY stock"
                consulta.Parameters.AddWithValue("$nombre", "Lápiz")
                Dim cantidad As Integer = 0
                Using lector As SqliteDataReader = consulta.ExecuteReader()
                    While lector.Read()
                        Console.WriteLine(lector.GetString(0) & ": " & lector.GetInt32(1))
                        cantidad += 1
                    End While
                End Using
                Console.WriteLine("Filas: " & cantidad)
            End Using
        End Using
    End Sub
End Module
~~~
ORDER BY stock ordena de menor a mayor por stock; += suma uno al valor actual. Se preparan tres filas en la misma conexión y después solo se consulta.

Lápiz muestra 2 y 4 en ese orden, filas 2; Goma muestra 0, filas 1; Ausente no muestra artículos, filas 0. El contador no suma stock. Cambia solo el nombre a "A'B" (texto ficticio con apóstrofo): no coincide; el parámetro trata la cadena como dato. Si sale una sola fila Lápiz, localiza If lector.Read en lugar de While; si falla por tabla inexistente revisa que preparaste en la misma conexión.

</details>

## Cuándo utilizarlo

Para consultar una base local de ensayo o aplicación con proveedor y permisos justificados. No pegues claves en código ni conectes a producción. Una consulta fija parametrizada no autoriza cualquier operación.

## Tres retos independientes

Resuelve con casos ficticios en una copia propia nueva. Anota predicción, procedimiento, resultado observado o razonado, pruebas y explicación de tu decisión. No consultes las claves antes de intentar, ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Usa exactamente el conjunto del ejemplo; consulta Goma, Ausente y Lápiz. | Registra cantidad de filas y cada saldo; no cambies datos. |
| Intermedia | Prepara tabla inventario con filas ("Caja",0),("Caja",5),("Taza",2); usa el SELECT del ejemplo y prueba Caja y "Taza". | Predice orden, filas y valores; prueba también "A'B" sin concatenar SQL. |
| Difícil | Un informe asegura que no hay coincidencias cuando el primer saldo es 0. Datos ("Libro",0),("Libro",4),("Otro",2). Prueba Libro, Otro, Nada. | Detecta la regla defectuosa; conserva los tres registros y diferencias entre ausencia/stock; registra el parámetro. |

[Pistas progresivas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Consulta Goma y una etiqueta ausente de la tabla guiada.
- **7 días:** Tabla ("Pan",1),("Pan",0),("Sal",5); consulta Pan y Sal.
- **30 días:** La consulta funciona para Pan sin apóstrofo, pero para "D'Ana" falla; datos ("D'Ana",0),("Pan",2). Corrige sin concatenación y compara ambos.

[Rectificación de los repasos, después de intentarlos](../practicas/12-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra el entorno y ayuda por separado.

**Cierre del módulo 3 (09–12).** Intenta la [evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3) antes de avanzar, con la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Elige primero un plan y registra autonomía; consulta las pistas solo tras intentar y rectifica si es necesario. El 80/100 es orientativo y requiere cumplir funcionamiento y seguridad esenciales. Si no puedes explicar una decisión, vuelve al [capítulo 09](09-genericos-y-linq.md). La recuperación acumulativa empieza al terminar el módulo; continúa con el [capítulo 13](13-windows-forms-y-wpf.md).

**Comprobación:** revisión documental y contrapruebas de diseño, no ejecución en el SDK de VB.NET. Sin observación con estudiantes. Fuentes oficiales consultadas el 29/12/2026: [Microsoft.Data.Sqlite](https://learn.microsoft.com/en-us/dotnet/standard/data/sqlite/) · [Parámetros](https://learn.microsoft.com/en-us/dotnet/standard/data/sqlite/parameters) · [ADO.NET DbCommand](https://learn.microsoft.com/en-us/dotnet/framework/data/adonet/dbconnection-dbcommand-and-dbexception).

[← Capítulo 11](11-errores-y-depuracion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 13 →](13-windows-forms-y-wpf.md)
