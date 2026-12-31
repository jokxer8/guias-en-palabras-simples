# 14 · SQL local, depuración y seguridad

[← Capítulo 13](13-automatizacion-entre-aplicaciones-y-binding.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente:** [15 · Prácticas fáciles](15-practicas-faciles.md)

**Meta:** Consultar filas ficticias con parámetros, distinguir cero de ausencia y liberar recursos.

## Antes de empezar

Una tienda consulta existencias desde una macro. La base guarda filas y Excel solicita información. No debemos mezclar datos introducidos con instrucciones SQL ni confundir una búsqueda sin coincidencias con una fila de saldo cero. El objetivo es lectura local y diagnóstico.

**Preparación:** [12](12-archivos-y-propiedades.md), [13](13-automatizacion-entre-aplicaciones-y-binding.md). Solo con Access de escritorio y proveedor ACE compatible ya autorizados: crea en una carpeta local nueva Inventario.accdb, tabla Inventario, columnas Nombre (texto corto de hasta 50 caracteres) y Stock (número entero largo, requerido); filas Caja/0, Caja/4, Taza/2. Guarda copia Ensayo.xlsm en igual carpeta. Sin archivos existentes ni red. No instales ni cambies políticas; puedes trazar en papel.

## Las piezas que vas a usar

- ADO facilita conexión, comando y conjunto de resultados. CreateObject con ADODB.Connection y ADODB.Command crea referencias tardías; ConnectionString especifica proveedor y archivo; Mode = 1 significa lectura (adModeRead). Open abre conexión. ThisWorkbook.Path y Application.PathSeparator construyen ruta explícita.
- CommandText contiene SELECT Nombre, Stock FROM Inventario WHERE Nombre = ? ORDER BY Stock. SELECT elige columnas, FROM identifica tabla, WHERE filtra, = compara, ? marca dato posicional, ORDER BY ordena. No concatenes la entrada en SQL.
- CommandType = 1 representa texto SQL (adCmdText); Set cmd.ActiveConnection = cn enlaza conexión. CreateParameter("p", 202, 1, 50, nombre) recibe nombre, tipo texto Unicode adVarWChar, dirección entrada adParamInput, longitud y valor; Append agrega en orden. Los números son constantes ADO en enlace tardío.
- Execute devuelve Recordset; EOF significa que no queda fila. Do While Not ... Loop itera; Fields("Stock").Value accede a dato de columna; MoveNext avanza; contador = contador + 1 cuenta filas, no saldo.
- Debug.Print escribe en ventana Inmediato del editor sin modificar hoja. On Error GoTo Fallo y Err.Description muestran errores de ejecución; F8 permite examinar pasos en el editor si el entorno existe. State <> 0 comprueba recurso abierto; <> significa distinto. On Error Resume Next se limita a limpieza, no al acceso a datos. La conexión se cierra después del lector.

## Del problema al ejemplo

**Predice primero:** Consulta Caja, Taza y Nada. Cuántas filas aparecen? Si el nombre es "A'B" y no existe, debe romperse la consulta o dar cero filas?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Conexión de lectura → SQL fijo + parámetro → Filas o error](../assets/mapa-14.svg)

~~~vb
Option Explicit
Sub ConsultarStock()
    Dim cn As Object, cmd As Object, rs As Object
    Dim ruta As String, nombre As String, contador As Long
    On Error GoTo Fallo
    If ThisWorkbook.Path = "" Then
        MsgBox "Guarda primero la copia local"
        Exit Sub
    End If
    ruta = ThisWorkbook.Path & Application.PathSeparator & "Inventario.accdb"
    If Dir(ruta) = "" Then
        MsgBox "Falta Inventario.accdb"
        Exit Sub
    End If
    nombre = "Caja"
    Set cn = CreateObject("ADODB.Connection")
    cn.Mode = 1
    cn.ConnectionString = "Provider=Microsoft.ACE.OLEDB.12.0;Data Source=" & ruta
    cn.Open
    Set cmd = CreateObject("ADODB.Command")
    Set cmd.ActiveConnection = cn
    cmd.CommandType = 1
    cmd.CommandText = "SELECT Nombre, Stock FROM Inventario WHERE Nombre = ? ORDER BY Stock"
    cmd.Parameters.Append cmd.CreateParameter("p", 202, 1, 50, nombre)
    Set rs = cmd.Execute
    Do While Not rs.EOF
        Debug.Print rs.Fields("Nombre").Value & ": " & rs.Fields("Stock").Value
        contador = contador + 1
        rs.MoveNext
    Loop
    Debug.Print "Filas: " & contador
    GoTo Salida
Fallo:
    MsgBox "No se completó: " & Err.Number & " " & Err.Description
Salida:
    On Error Resume Next
    If Not rs Is Nothing Then
        If rs.State <> 0 Then rs.Close
    End If
    If Not cn Is Nothing Then
        If cn.State <> 0 Then cn.Close
    End If
    Set rs = Nothing
    Set cmd = Nothing
    Set cn = Nothing
    On Error GoTo 0
End Sub
~~~

En ventana Inmediato, Caja da 0 y 4, filas 2; Taza da 2, filas 1; Nada filas 0. Cambia solo nombre, incluyendo "A'B" (apóstrofo recto). El parámetro mantiene la cadena como dato. El proveedor indicado debe existir y coincidir con arquitectura de Office; si falla, registra el error y no pruebes instaladores. Faltan pruebas ACE reales. El modo lectura no es sustituto de permisos reales; usa únicamente base ficticia. Si una búsqueda imprime solo Caja: 0, revisa MoveNext y el bucle. Si la consulta falla, no informes cero filas: error y ausencia son estados diferentes.

</details>

## Cuándo utilizarlo

Para consultar datos de práctica desde Excel sin actualizar el origen. ADO y ACE requieren entorno compatible; un diseño verificado en papel no demuestra compatibilidad con otro motor ni seguridad completa.

## Tres retos independientes

Resuelve con datos ficticios. Anota predicción, procedimiento, resultado observado o razonado, pruebas y explicación. No consultes las claves antes de intentar ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Tabla nueva Lapiz/0, Lapiz/6, Regla/1. Consulta Lapiz, Regla y Goma. | Registra los saldos y contador; conserva tabla. |
| Intermedia | Datos nuevos Pan/0, Pan/3, Sal/1. Consulta Pan, Sal y "D'Ana". | Predice orden y filas. Muestra cómo se entrega el parámetro, sin SQL concatenado. |
| Difícil | Datos D'Ana/0, D'Ana/5 y Sol/2. El informe concatena nombre y dice sin filas si ocurre excepción. | Identifica ambas fallas; separa error, coincidencia cero y ausencia; prueba nuevo nombre Ausente. |

[Pistas progresivas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Tabla A/0,A/1; consulta A y B.
- **7 días:** Tabla O'Neil/0,O'Neil/2; consulta O'Neil con parámetro.
- **30 días:** Falta base; compara con base presente y nombre ausente.

[Rectificación de los repasos, después de intentarlos](../practicas/14-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra el entorno y ayuda por separado.

**Cierre del módulo 4 (13–14).** Intenta la [evaluación acumulativa](../evaluaciones/EVALUACIONES.md#modulo-4), con la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md), antes de las prácticas finales. 80/100 orientativo y todos los criterios esenciales; si no puedes explicar una decisión, regresa al [capítulo 13](13-automatizacion-entre-aplicaciones-y-binding.md).

**Comprobación:** revisión documental y contrapruebas de diseño; ejecución específica pendiente. Sin observación con estudiantes. Fuentes oficiales consultadas el 30/12/2026: [CreateParameter](https://learn.microsoft.com/en-us/office/client-developer/access/desktop-database-reference/createparameter-method-ado) · [On Error](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/on-error-statement).

[← Capítulo 13](13-automatizacion-entre-aplicaciones-y-binding.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente:** [15 · Prácticas fáciles](15-practicas-faciles.md)
