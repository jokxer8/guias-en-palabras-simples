# 06 · Bucles y diccionarios

[← Capítulo 05](05-fechas-listas-arreglos-y-enumeraciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Recorrer varias entradas y consultar valores por una clave sin asumir que existe.


### Antes de continuar

**Requisitos:** Proyecto de consola Visual Basic .NET de práctica con SDK .NET y `Option Strict On`, en el entorno explicado en el capítulo 01; no exige Framework clásico. Si solo puedes leer, registra predicciones y deja ejecución pendiente.

**Recupera sin mirar:** Recuerda listas, índices y estados; distingue clave y valor. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Recorre pares clave/valor y acumula `Value`.

## Antes de escribir

Una tienda tiene cajas de materiales. Cada código identifica un material y su cantidad; queremos sumar las existencias y comprobar si un código solicitado existe. Un bucle evita escribir una suma por material y un diccionario permite buscar por código.

### Las piezas que vas a usar

- Retoma Dim, Integer, String, If, comparación y & de capítulos anteriores.
- `Dictionary(Of String, Integer)` es una colección de parejas: clave de texto y valor entero. La coma separa ambos tipos. Una clave es única. `New System.Collections.Generic.Dictionary(Of String, Integer)` crea uno vacío. `.Add("P01", 4)` agrega una pareja, coma entre clave y valor.
- `.Values` devuelve la colección de valores. `For Each cantidad As Integer In existencias.Values` declara una variable de recorrido y toma un valor por vuelta; `Next` cierra el bucle. `total = total + cantidad` lee el total anterior, suma y guarda el nuevo total.
- `For indice As Integer = 0 To nombres.Length - 1` recorre índices desde cero hasta el último incluido; con dos valores recorre 0 y 1. `To` marca ese límite; `Next` aumenta el índice en uno por defecto.
- `.TryGetValue("P02", encontrado)` busca una clave y devuelve True si existe; la variable encontrado recibe su cantidad. Si no existe, devuelve False y el valor predeterminado del tipo (0 para Integer). No confundas ese cero con una existencia realmente registrada: comprueba el Boolean.

### ¿Por qué?

Repetir instrucciones a mano es frágil y buscar una clave inexistente directamente puede producir una excepción.

### ¿Para qué?

Para inventarios de práctica, resúmenes y consultas sin recorrer a mano todas las parejas.

## Del ejemplo a una hipótesis

**Predice primero:** Una clave existe con cupo cero y otra no existe. Predice cómo se diferencian. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


Reemplaza Program.vb. El primer bucle suma cantidades; el segundo recorre un arreglo de consultas. Predice qué ocurrirá con una clave registrada con cantidad cero y con una clave inexistente.

~~~vb
Option Strict On
Option Explicit On
Option Infer On

Module Program
    Sub Main()
        Dim existencias As New System.Collections.Generic.Dictionary(Of String, Integer)
        existencias.Add("P01", 4)
        existencias.Add("P02", 0)
        existencias.Add("P03", 7)
        Dim total As Integer = 0
        For Each cantidad As Integer In existencias.Values
            total = total + cantidad
        Next
        System.Console.WriteLine("Total: " & CStr(total))

        Dim nombres() As String = {"P02", "P99"}
        For indice As Integer = 0 To nombres.Length - 1
            Dim encontrado As Integer = 0
            If existencias.TryGetValue(nombres(indice), encontrado) Then
                System.Console.WriteLine(nombres(indice) & ": " & CStr(encontrado))
            Else
                System.Console.WriteLine(nombres(indice) & ": no existe")
            End If
        Next
    End Sub
End Module
~~~

Guarda y ejecuta `dotnet run`. Espera Total: 11, P02: 0 y P99: no existe. Cambia P03 a 9 y predice Total: 13. No agregues la misma clave dos veces con Add: causaría un error. Tampoco confundas un valor 0 con una búsqueda fallida. Si eliminas Next, el compilador señalará un bloque sin cerrar.


![Código único y cantidad → Recorrer valores y acumular → Buscar clave: encontrada o ausente](../assets/mapa-06.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

For Each es útil si necesitas cada valor; For con índice si también necesitas la posición. Un diccionario es apropiado cuando cada clave identifica un dato único.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Crea diccionario A=2, B=0 y consulta B y C con TryGetValue.

**Aceptación:** Registra Boolean de éxito y cantidad por separado en ambas consultas.

#### 2 · Intermedia — transferencia

Representa tres códigos de aulas con cupos disponibles 8, 0 y 3. Calcula cuántos cupos hay y consulta primero un aula sin cupos y después una inexistente. Añade otro código con cupo 4; predice el nuevo total.

**Aceptación:** Comprueba total inicial y modificado y diferencia aula registrada con cero de aula inexistente.

#### 3 · Difícil — creación y diagnóstico

Registra códigos X=5,Y=2,Z=0; suma cupos con For Each y prueba añadir W=3 y consultar inexistente.

**Incidencia sin causa revelada:** La consulta de código inexistente falla. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Recorre el diccionario, coteja suma tras agregar clave y conserva consulta ausente segura; explica por qué acceso directo puede fallar.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba diferencia cero existente de ausencia. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Diccionario X=4,Y=0; consulta Y y Z y distingue Boolean de valor.
- En 7 días: Aulas 5,0,7, añade otra de 2, recalcula suma y consulta ausente.
- En 30 días: Lista códigos P=6,Q=0,R=1; añade S=4, compara sumas y prueba acceso inexistente seguro.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

- [Pistas](../practicas/06-pistas.md)
- [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución con .NET SDK pendiente. Las salidas son esperadas, no mediciones.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Collections](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/concepts/collections) · [For Each](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/for-each-next-statement) · [For...Next](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/for-next-statement) · [TryGetValue](https://learn.microsoft.com/en-us/dotnet/api/system.collections.generic.dictionary-2.trygetvalue). Se consultó el [índice de GoalKicker](https://goalkicker.com/VisualBasic_NETBook/) como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 05](05-fechas-listas-arreglos-y-enumeraciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 07](07-funciones-byval-byref-y-recursion.md) después de intentar las prácticas.
