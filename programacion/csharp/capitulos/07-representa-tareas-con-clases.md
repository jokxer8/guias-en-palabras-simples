# 07 · Representa tareas con clases

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](06-trabaja-con-listas-y-diccionarios.md)

En tu lista, cada tarea tiene título y estado. Queremos completar «Leer la guía» sin completar también «Probar el ejemplo».

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Qué diferencia hay entre una lista y un objeto con varias propiedades? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** public permite acceso, get permite lectura, private set restringe asignación a la clase. El constructor lleva el nombre de clase y no declara tipo de retorno. void indica que Completar no devuelve valor.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

La **clase** define cómo es una tarea; cada **objeto** es una tarea concreta creada con `new`. El constructor le da un título al nacer y `Completar` cambia solo el objeto sobre el que lo llamas. Predice los dos estados si ejecutas `lectura.Completar()` y no llamas al método sobre `practica`.

## ¿Por qué?

Una variable general de completado no representa varias tareas a la vez. Cada objeto conserva su propio estado.

## ¿Para qué?

Una clase agrupa datos y operaciones. Un constructor fija el título al crear el objeto; el método Completar cambia el estado del objeto elegido.

## ¿Cómo?

Declara una clase Tarea con Titulo de solo lectura y Completada con escritura privada. Crea dos objetos con new. Llama Completar solo sobre el primero.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Dos tareas nuevas → Completar solo la lectura → Lectura: sí · práctica: no](../assets/07-recorrido.svg)

</details>

```csharp
using System;

var lectura = new Tarea("Leer la guía");
var practica = new Tarea("Probar el ejemplo");
lectura.Completar();

Console.WriteLine($"{lectura.Titulo}: {lectura.Completada}");
Console.WriteLine($"{practica.Titulo}: {practica.Completada}");

class Tarea
{
    public string Titulo { get; }
    public bool Completada { get; private set; }

    public Tarea(string titulo)
    {
        Titulo = titulo;
    }

    public void Completar()
    {
        Completada = true;
    }
}
```

## ¿Cuándo usarlo?

Úsala cuando necesitas representar varios elementos del mismo tipo e incluir reglas u operaciones. Para un único valor simple, no necesitas crear una clase.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Crea dos tareas «Abrir» y «Cerrar» y completa únicamente Cerrar. | Los dos objetos mantienen estados independientes y solo recibe Completar el elegido. |
| Intermedio | Tres instancias con títulos A,B,A; completa primera y tercera y muestra estados por posición. | Los estados coinciden con las instancias seleccionadas, incluso cuando dos títulos son iguales. |
| Difícil | Modela tres paquetes, títulos Caja, Caja, Sobre, todos pendientes de envío; llama al método solo al segundo, comprueba los demás; en una nota explica el riesgo de copiar la referencia en lugar de crear un objeto. | Solo cambia el segundo objeto; una explicación diferencia asignar una referencia de crear una nueva instancia. |

[Pistas progresivas](../practicas/07-pistas.md) · [Rectifica tus resultados](../practicas/07-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. public permite acceso, get permite lectura, private set restringe asignación a la clase. El constructor lleva el nombre de clase y no declara tipo de retorno. void indica que Completar no devuelve valor. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Práctica: comprueba el resultado

Sustituye Program.cs del proyecto de consola y ejecuta `dotnet run`. Después invierte la llamada: completa solo practica y vuelve a ejecutar.

<details>
<summary>Comprueba tu resultado</summary>

Primero: «Leer la guía: True» y «Probar el ejemplo: False». Al invertir la llamada, los estados son False y True.

</details>

## Un paso más

Asignar `var copia = lectura;` no fabrica otra tarea: ambas variables se refieren al mismo objeto. Para una tarea independiente, crea otra instancia.

**Fuente de consulta:** [Microsoft Learn: clases en C#](https://learn.microsoft.com/es-es/dotnet/csharp/fundamentals/types/classes).


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
- **24 h:** Crea dos objetos «Leer»; completa solo el segundo, imprime los estados.
- **7 días:** Instancias de tareas (A,B,A), completa primera y segunda y después imprime en el mismo orden.
- **30 días:** Una aplicación copia la referencia de tarea «Leer» a una nueva variable; al completarla cambia la original. Reproduce con datos ficticios y crea dos objetos independientes.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 08](08-filtra-y-ordena-datos-con-linq.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../evaluaciones/EVALUACIONES.md#evaluacion-2).
