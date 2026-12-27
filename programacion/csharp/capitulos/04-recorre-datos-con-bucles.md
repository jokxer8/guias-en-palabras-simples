# 04 · Recorre datos con bucles

[Anterior](03-toma-decisiones-y-valida-texto-con-tryparse.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Una lista de verificación tiene tres tareas: dos completas y una pendiente. Quieres leerlas sin decidir a mano cuántas revisar cada vez.

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Qué es un booleano? Qué pasaba al validar un único dato? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** [] junto al tipo declara arreglo, {} inicializa sus datos; in indica de qué conjunto sale cada elemento; ++ suma uno; .Length obtiene longitud; {} delimita el cuerpo del bucle.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

Un arreglo junta varios datos del mismo tipo; aquí `bool` significa «verdadero o falso». A diferencia de una condición suelta, `foreach` vuelve a aplicar la misma comprobación para cada dato. Sigue el contador con `true`, `false`, `true`: predice cuántas veces sube y cuántas tareas hay en total.

## ¿Por qué?

`foreach` pide un elemento a la vez y se detiene cuando ya no quedan elementos.

## ¿Para qué?

Sirve para recorrer todos los datos y combinar el recorrido con una regla sencilla, como contar los `true`.

## ¿Cómo?

`bool` solo admite `true` o `false`. En cada vuelta, `completa` toma el valor siguiente del arreglo. El contador aumenta únicamente con `true`; `Length` da el total, incluidas las tareas pendientes.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Recorrido de ejemplo: true, false, true; Contador 0 → 1 → 1 → 2; 2 de 3.](../assets/04-recorrido.svg)

</details>

En el proyecto de consola del capítulo 01, reemplaza `Program.cs` por el ejemplo y ejecuta `dotnet run`.

```csharp
using System;

bool[] tareasCompletas = { true, false, true };
int terminadas = 0;
foreach (bool completa in tareasCompletas)
{
    if (completa)
    {
        terminadas++;
    }
}
Console.WriteLine($"Terminadas: {terminadas} de {tareasCompletas.Length}");
```

## ¿Cuándo usarlo?

Úsalo si necesitas los valores y no la posición. El arreglo de este ejemplo es un grupo fijo de datos; las listas que pueden crecer se verán más adelante.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Cuenta aprobados en true,false,false,true; entrega el número y el total. | El contador corresponde exactamente a los true y el total a la longitud original. |
| Intermedio | Con true,true,true y después un arreglo vacío, cuenta los pendientes sin alterar datos. | El número de pendientes se obtiene tanto del arreglo lleno como del vacío, sin modificar ninguno. |
| Difícil | Para el turno de seis cajas true,false,false,true,false,true, cuenta abiertas y cerradas; compara con longitud, repite con solo false. | Los conteos de abiertas y cerradas suman siempre la longitud en ambas pruebas. |

[Pistas progresivas](../practicas/04-pistas.md) · [Rectifica tus resultados](../practicas/04-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. [] junto al tipo declara arreglo, {} inicializa sus datos. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Pruébalo tú

Cambia la inicialización a `{ }`, `{ false, false }` y `{ true, false, true }`.

<details>
<summary>Comprueba después de predecir</summary>

**Comprueba:** Los resultados deben ser `0 de 0`, `0 de 2` y `2 de 3`, respectivamente.

</details>

## Un paso más

Si la pregunta cambia a «¿en qué posición está?», considera `for` con un índice. Para contar estados, `foreach` evita manejarlo.

**Para consultar:** [Microsoft Learn: instrucciones de iteración en C#](https://learn.microsoft.com/es-es/dotnet/csharp/language-reference/statements/iteration-statements)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
- **24 h:** Cuenta true en [false,true,true,false,false] y muestra total.
- **7 días:** Arreglo [true,false,true] y vacío: cuenta pendientes, verifica que la longitud no cambia.
- **30 días:** En [false,true,true,false] un contador sube cuatro veces. Revisa ubicación de ++ y detecta la diferencia con arreglo de solo false.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 05](05-divide-una-tarea-en-metodos.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../evaluaciones/EVALUACIONES.md#evaluacion-1).
