# 08 · Clases y encapsulación

[← Capítulo 07](07-funciones-byval-byref-y-recursion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Genéricos y LINQ

**Meta:** Crear objetos independientes y proteger un dato de cambios inválidos.


### Antes de continuar

**Requisitos:** Proyecto de consola Visual Basic .NET de práctica con SDK .NET y `Option Strict On`, en el entorno explicado en el capítulo 01; no exige Framework clásico. Si solo puedes leer, registra predicciones y deja ejecución pendiente.

**Recupera sin mirar:** Recuerda función, retorno Boolean y estado de variable. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Campos privados guardan estado; propiedad de lectura expone sin permitir modificar.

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

## Del ejemplo a una hipótesis

**Predice primero:** Un estante admite un primer ingreso de 3. Predice qué ocurrirá al exceder su capacidad y al usar otra instancia. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


![Clase: datos privados y reglas → Método: acepta o rechaza → Propiedad: consulta sin modificar](../assets/mapa-08.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando varias entidades comparten comportamiento pero tienen valores independientes, y cuando debemos conservar condiciones válidas después de cada operación. No toda función necesita una clase; para cálculos sin estado basta una función.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Crea una caja con capacidad 3, lectura Ocupados y método agregar; prueba añadir 2 y luego 2.

**Aceptación:** Entrega estado privado y propiedad de lectura; registra una petición válida y una que no debe alterar el estado.

#### 2 · Intermedia — transferencia

Crea una clase Casillero con máximo seis espacios ocupados. Agrega una propiedad de lectura Ocupados y un método Ocupar que retorne Boolean. Crea dos casilleros. Intenta ocupar cuatro, tres y cero espacios en el primero y uno en el segundo. Comprueba que los rechazos no cambian el estado y que los dos casilleros no se mezclan.

**Aceptación:** Coteja las cuatro peticiones e informa estado final de ambos objetos, sin permitir estado inválido.

#### 3 · Difícil — creación y diagnóstico

Dos estantes independientes capacidad 5; solicita 0,4,1,2 en primero y 3 en segundo; registra estado antes/después.

**Incidencia sin causa revelada:** Una petición rechazada cambia cantidad. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Registra estado y Boolean tras cada petición de dos instancias; demuestra que el rechazo conserva estado y no afecta a la otra.


### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba rechazo no muta estado; objetos independientes. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Casillero con capacidad 4, intenta ocupar 3 y 2, verifica estados.
- En 7 días: Dos cajas de 5; solicita 4,2,0 en primera y 2 en segunda, prueba rechazos.
- En 30 días: Dos estantes de 6; intenta ocupar 6,1,0 en primero, 3 en segundo y demuestra que rechazo conserva los dos estados.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

- [Pistas](../practicas/08-pistas.md)
- [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con fuentes oficiales; ejecución con .NET SDK pendiente. Las salidas son esperadas, no mediciones.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Objetos y clases](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/language-features/objects-and-classes/) · [Propiedades](https://learn.microsoft.com/en-us/dotnet/visual-basic/language-reference/statements/property-statement) · [Índice](https://goalkicker.com/VisualBasic_NETBook/). Se consultó el índice de GoalKicker como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 07](07-funciones-byval-byref-y-recursion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Genéricos y LINQ

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

## Antes de pasar al siguiente módulo

Comprueba estas capacidades: Date.AddDays, índice, recuento y estado Enum; Diferencia cero existente de ausencia; Comprueba ByRef/ByVal y caso base; Rechazo no muta estado; objetos independientes.

[Evaluación del módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) · [Rúbrica acumulativa (100 puntos)](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo de este módulo](05-fechas-listas-arreglos-y-enumeraciones.md) · [Rectificación después de intentar](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-2). Intenta sin ayuda; anota pistas o solución consultadas. Puedes continuar libremente, pero si faltan requisitos esenciales vuelve al tramo de refuerzo y repite con sus nuevos datos antes de declarar autonomía.

[Volver al índice de la guía](README.md).
