# 05 · Divide una tarea en métodos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](04-recorre-datos-con-bucles.md) · [Siguiente](06-trabaja-con-listas-y-diccionarios.md)

Un gestor de tareas necesita saber cuántas faltan. El cálculo no tiene por qué depender de la consola.

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Qué representa el acumulador? Por qué separar cálculo y salida? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** static permite la llamada sin instancia; class agrupa miembros (no hace falta construir objetos aquí); Main es punto de entrada; void significa sin retorno; la coma separa parámetros y argumentos; return entrega el entero.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

Un método es una tarea con nombre. `total` y `completadas` son parámetros que reciben valores de una llamada; `return` devuelve el resultado sin escribirlo en la terminal. La salida sigue a cargo de `Console.WriteLine`. Antes de abrir el programa, calcula qué recibe esa instrucción cuando el método se llama con 5 y 2.

## ¿Por qué?

Puedes probar el cálculo y cambiar la presentación sin mezclar ambas cosas.

## ¿Para qué?

Un método recibe parámetros y puede devolver un resultado con return; su tipo declara qué devuelve.

## ¿Cómo?

En Program, Pendientes recibe total y completadas. Main lo llama y muestra el resultado. static permite llamarlo sin crear un objeto Program; no necesitas crear clases nuevas en esta práctica.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Ejemplo: 5 tareas · 2 completadas; Pendientes(5, 2); Quedan 3.](../assets/05-recorrido.svg)

</details>

En el proyecto de consola de la guía, sustituye todo el contenido de `Program.cs` por el ejemplo y ejecuta `dotnet run`.

```csharp
using System;

class Program
{
    static int Pendientes(int total, int completadas)
    {
        return total - completadas;
    }

    static void Main()
    {
        Console.WriteLine(Pendientes(5, 2));
        Console.WriteLine(Pendientes(5, 5));
    }
}
```

## ¿Cuándo usarlo?

Úsalo cuando puedas nombrar una tarea concreta y quieras probarla por separado. Aquí suponemos 0 ≤ completadas ≤ total.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Método que devuelve plazas libres con 10 totales y 6 ocupadas. | El método recibe ambos argumentos, devuelve plazas libres y la consola muestra el resultado fuera del método. |
| Intermedio | Llama al mismo método con (4,0),(4,4),(8,3); conserva los pares y sus resultados. | Una misma implementación responde correctamente a tres llamadas, incluido el caso límite. |
| Difícil | Crea método para total de un pedido con unidades enteras y precio entero; prueba (2,7),(0,7),(3,4). Escribe por separado qué entradas no tendría sentido admitir. | El total se calcula con parámetros en un método independiente; documenta qué datos inválidos todavía no valida. |

[Pistas progresivas](../practicas/05-pistas.md) · [Rectifica tus resultados](../practicas/05-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. static permite la llamada sin instancia. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Práctica: comprueba qué cambió

Cambia la primera llamada a Pendientes(8, 3) y ejecuta; después prueba Pendientes(0, 0).

<details>
<summary>Comprueba tu resultado</summary>

La salida base es 3 y 0. Las pruebas nuevas devuelven 5 y 0.

</details>

## Un paso más

Decide qué hará el programa si alguien informa más completadas que el total. Esa validación no está en este ejemplo.

**Fuente de consulta:** [Microsoft Learn: métodos](https://learn.microsoft.com/es-es/dotnet/csharp/methods).


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
- **24 h:** resuelve el reto fácil con datos nuevos, sin mirar notas.
- **7 días:** combina el reto intermedio con la operación del capítulo anterior (en el primero, repite desde preparación).
- **30 días:** plantea un caso diferente que requiera la misma regla; justifica por qué es adecuada y qué no resuelve.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.
