# 05 · Fechas, listas, arreglos y enumeraciones

[← Capítulo 04](04-decisiones-y-cortocircuito.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Representar días, cupos fijos, citas variables y estados con tipos claros.


### Antes de continuar

**Requisitos:** Proyecto de consola Visual Basic .NET de práctica con SDK .NET y `Option Strict On`, en el entorno explicado en el capítulo 01; no exige Framework clásico. Si solo puedes leer, registra predicciones y deja ejecución pendiente.

**Recupera sin mirar:** Recuerda tipos, índices y decisiones. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Date.AddDays retorna otra fecha; índices empiezan en 0; Enum representa estados.

## Antes de escribir

Una biblioteca reserva salas para dos turnos. Los minutos disponibles por turno son fijos, pero la lista de reservas crece. Una reserva puede estar pendiente o confirmada. Acertar con el tipo de cada dato evita mezclar el día con texto o los estados con números sin significado.

### Las piezas que vas a usar

- Retoma Dim, As, =, Option Strict On, Option Explicit On, Option Infer On y Console.WriteLine. El punto accede a miembros de una estructura; la coma separa argumentos o elementos, y & une texto.
- `Date` representa una fecha y hora. `New Date(2027, 1, 6)` crea el 6 de enero de 2027 a medianoche: año, mes, día, sin ambigüedad de texto. `New` crea una instancia. `.Day` lee el día como entero; `.AddDays(1)` devuelve una nueva fecha un día después, sin cambiar la original.
- `Dim minutos() As Integer = {40, 60}` crea un arreglo, colección fija de dos enteros. Los paréntesis vacíos indican arreglo, las llaves contienen sus valores y las comas los separan. Los índices empiezan en cero: `minutos(0)` vale 40; `.Length` devuelve 2.
- `New System.Collections.Generic.List(Of String)` crea una lista de textos inicialmente vacía. `Of String` limita qué tipo admite la lista; la ruta con puntos identifica la biblioteca. `.Add("Rosa")` agrega un texto; `.Count` devuelve cuántos elementos hay. Los índices también comienzan en cero.
- `Enum EstadoReserva` declara un tipo con nombres para estados posibles; cada miembro es una constante entera. `End Enum` lo cierra. `EstadoReserva.Confirmada` selecciona ese miembro. En este ejemplo `CStr` convierte números en texto para unirlos al mensaje.

### ¿Por qué?

El programa debe recordar datos que cambian y otros que tienen una cantidad fija, sin depender de posiciones o números mágicos para expresar un estado.

### ¿Para qué?

Para representar un calendario sencillo sin instalar una base de datos.

## Del ejemplo a una hipótesis

**Predice primero:** Distingue índice de arreglo y número de elementos de una lista; predice el efecto de AddDays. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


Sustituye Program.vb del proyecto de práctica. Primero prepara los turnos, luego crea dos reservas y consulta sus cantidades. La enumeración se declara fuera de Main, dentro del módulo.

~~~vb
Option Strict On
Option Explicit On
Option Infer On

Module Program
    Enum EstadoReserva
        Pendiente
        Confirmada
    End Enum

    Sub Main()
        Dim fecha As Date = New Date(2027, 1, 6)
        Dim siguiente As Date = fecha.AddDays(1)
        Dim minutos() As Integer = {40, 60}
        Dim reservas As New System.Collections.Generic.List(Of String)
        reservas.Add("Rosa")
        reservas.Add("Luis")
        Dim estado As EstadoReserva = EstadoReserva.Confirmada

        System.Console.WriteLine("Día siguiente: " & CStr(siguiente.Day))
        System.Console.WriteLine("Primer turno: " & CStr(minutos(0)))
        System.Console.WriteLine("Turnos: " & CStr(minutos.Length))
        System.Console.WriteLine("Reservas: " & CStr(reservas.Count))
        If estado = EstadoReserva.Confirmada Then
            System.Console.WriteLine("Confirmada")
        End If
    End Sub
End Module
~~~

Antes de guardar y ejecutar `dotnet run`, anota: día siguiente 7, primer turno 40, turnos 2, reservas 2 y el mensaje Confirmada. Agrega una tercera reserva: el número de turnos no debe variar. Cambia el estado a Pendiente y comprueba que desaparece el último mensaje. No uses el índice 2 en un arreglo de dos elementos: produciría un error de ejecución. Si el compilador rechaza un número que se agrega a la lista, revisa el tipo String en vez de quitar Option Strict.


![Fecha: 6 de enero + un día → Arreglo fijo: minutos por turno → Lista variable y estado de reserva](../assets/mapa-05.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Usa Date para cálculos de calendario, arreglos para grupos de tamaño fijo, listas para grupos que crecen y Enum para nombres de estados. Los estados pueden requerir otras validaciones si proceden de datos externos.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Define fecha 10 octubre 2027 y arreglo [15,30]; muestra fecha siguiente y segundo turno.

**Aceptación:** Usa fecha y arreglo con índices correctos; compara la fecha nueva con la original.

#### 2 · Intermedia — transferencia

Una sala de ensayo abre el 12 de febrero de 2027 con dos turnos de 25 y 45 minutos. Registra tres grupos y un estado Disponible u Ocupada. Muestra el día posterior, la duración del segundo turno y el total de grupos. Cambia el estado para que el mensaje final aparezca solo cuando esté ocupada.

**Aceptación:** Entrega fecha siguiente, segundo turno, recuento de lista y mensaje tras cambiar la enumeración.

#### 3 · Difícil — creación y diagnóstico

Registra 2 turnos [20,40], lista de 2 nombres y enum Disponible/Ocupada; añade un tercero y cambia estado.

**Incidencia sin causa revelada:** Se usa Count en arreglo como si fuera lista. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Comprueba recuento antes/después de agregar nombre e índice del turno; muestra que estado se representa mediante Enum y no texto libre.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba date.AddDays, índice, recuento y estado Enum. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Con fecha 30 abril 2027 y turnos [20,35], imprime día siguiente y segundo turno.
- En 7 días: Lista tres grupos G1/G2/G3, turnos [10,25] para 31 marzo 2027 y estado Disponible; cambia a Ocupada.
- En 30 días: Dos turnos [10,50] y nombres A,B; añade C, cambia estado con Enum y compara Length y Count.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

- [Pistas](../practicas/05-pistas.md)
- [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución con .NET SDK pendiente. Las salidas son esperadas, no mediciones.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Arrays](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/language-features/arrays/index) · [Collections](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/concepts/collections) · [Enum](https://learn.microsoft.com/en-us/dotnet/visual-basic/programming-guide/language-features/constants-enums/how-to-declare-enumerations) · [DateTime](https://learn.microsoft.com/en-us/dotnet/api/system.datetime). Se consultó el [índice de GoalKicker](https://goalkicker.com/VisualBasic_NETBook/) como orientación editorial; ejemplos y diagramas originales.

[← Capítulo 04](04-decisiones-y-cortocircuito.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 06](06-bucles-y-diccionarios.md) después de intentar las prácticas.
