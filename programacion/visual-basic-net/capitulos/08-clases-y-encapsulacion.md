# 08 · Clases y encapsulación

[← Capítulo 07](07-funciones-byval-byref-y-recursion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Genéricos y LINQ

**Meta:** Crear objetos independientes y proteger un dato de cambios inválidos.

## Antes de escribir

Dos estantes guardan libros. Cada uno tiene su propio número de libros; al devolver uno no queremos modificar el otro ni aceptar cantidades negativas. Una clase reúne los datos de un estante y las acciones permitidas.

### Las piezas que vas a usar

- `Class Estante` define un tipo propio: describe qué datos y operaciones tendrá cada objeto. End Class lo cierra. Un objeto concreto se crea con `New Estante()`; los paréntesis están vacíos porque no enviamos datos al constructor predeterminado.
- `Private cantidad As Integer = 0` es un campo: almacena un valor por objeto. Private limita el acceso directo al interior de la clase. Public permite que el código exterior acceda a los miembros declarados públicos.
- `Public Function Agregar(ByVal unidades As Integer) As Boolean` recibe un entero y devuelve True (aceptado) o False (rechazado). Un método es un procedimiento que pertenece a una clase. Usamos una función pública para guardar solo cambios válidos.
- `Public ReadOnly Property Libros As Integer` permite consultar un entero desde fuera, pero no asignarle un nuevo valor. Get abre el bloque que devuelve el campo; End Get y End Property cierran los bloques.
- El punto en `a.Agregar(3)` llama al método del objeto a, y en `a.Libros` lee su propiedad. El campo y la propiedad tienen nombres diferentes. El operador > compara si el número supera el límite; <= compara si es menor o igual. `OrElse` evita evaluar la comparación derecha si la izquierda ya es verdadera.

### ¿Por qué?

Si cada parte del programa modifica cantidad libremente, puede romper la regla del estante. Encapsular significa mantener los datos internos y ofrecer operaciones que respeten las reglas.

### ¿Para qué?

Para inventarios, agendas y reservas con un estado propio. Aquí limitaremos cada estante a diez libros para mantener el ejemplo pequeño y evitar desbordamientos.

![Clase: datos privados y reglas → Método: acepta o rechaza → Propiedad: consulta sin modificar](../assets/mapa-08.svg)

### ¿Cómo?

En Program.vb coloca la clase fuera del Module, dentro del mismo archivo. Antes de ejecutar, predice qué ocurrirá cuando agreguemos 3, después 9 y luego una cantidad negativa a a. El segundo estante empieza vacío.

~~~vb
Option Strict On
Option Explicit On
Option Infer On

Class Estante
    Private cantidad As Integer = 0

    Public ReadOnly Property Libros As Integer
        Get
            Return cantidad
        End Get
    End Property

    Public Function Agregar(ByVal unidades As Integer) As Boolean
        If unidades <= 0 OrElse unidades > 10 - cantidad Then
            Return False
        End If
        cantidad = cantidad + unidades
        Return True
    End Function
End Class

Module Program
    Sub Main()
        Dim a As New Estante()
        Dim b As New Estante()
        System.Console.WriteLine(a.Agregar(3))
        System.Console.WriteLine(a.Agregar(9))
        System.Console.WriteLine(a.Agregar(-2))
        System.Console.WriteLine(b.Agregar(2))
        System.Console.WriteLine("A: " & CStr(a.Libros))
        System.Console.WriteLine("B: " & CStr(b.Libros))
    End Sub
End Module
~~~

Con `dotnet run` espera True, False, False, True, A: 3, B: 2. Cambia la segunda llamada a siete y espera True y A: 10. Si escribes a.Libros = -1, el compilador indica que la propiedad es de solo lectura; no quites ReadOnly para ocultar el error. Dos variables creadas con New son independientes; si escribieras b = a compartirían el mismo objeto, no una copia nueva.

### ¿Cuándo usarlo?

Cuando varias entidades comparten comportamiento pero tienen valores independientes, y cuando debemos conservar condiciones válidas después de cada operación. No toda función necesita una clase; para cálculos sin estado basta una función.

### Práctica

Crea una clase Casillero con máximo seis espacios ocupados. Agrega una propiedad de lectura Ocupados y un método Ocupar que retorne Boolean. Crea dos casilleros. Intenta ocupar cuatro, tres y cero espacios en el primero y uno en el segundo. Comprueba que los rechazos no cambian el estado y que los dos casilleros no se mezclan.

- [Pistas](../practicas/08-pistas.md)
- [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con fuentes oficiales; ejecución con .NET SDK pendiente. Las salidas son esperadas, no mediciones.

Fuentes: [Objetos y clases](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/language-features/objects-and-classes/) · [Propiedades](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/property-statement) · [Índice](https://goalkicker.com/VisualBasic_NETBook/). Se consultó el índice de GoalKicker como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 07](07-funciones-byval-byref-y-recursion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Genéricos y LINQ
