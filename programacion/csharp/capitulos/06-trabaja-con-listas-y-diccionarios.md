# 06 · Trabaja con listas y diccionarios

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](05-divide-una-tarea-en-metodos.md)

Necesitas mostrar tareas en el orden en que llegaron y consultar una duración estimada por nombre.

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Cuándo recorres un conjunto y cuándo buscas por nombre? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** < > delimitan tipos genéricos; var deja inferir el tipo, no lo vuelve dinámico; new crea objetos; Add añade un dato; [clave] identifica un valor del diccionario. out recibe el dato solo si existe la clave.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

Imagina una libreta en orden de llegada y una tabla aparte que relaciona nombre con minutos. `List<string>` es la libreta; `Dictionary<string, int>` es la tabla. `TryGetValue` separa dos cosas que se parecen en pantalla: «esta tarea dura cero» y «esta tarea no tiene duración registrada». Predice cuál de las tareas cae en cada caso.

## ¿Por qué?

Orden de presentación y búsqueda por clave son dos necesidades distintas.

## ¿Para qué?

Una List<T> guarda una secuencia; un Dictionary<TKey, TValue> relaciona una clave con un valor.

## ¿Cómo?

Añade elementos a la lista con Add. Usa claves únicas en el diccionario. TryGetValue te permite distinguir una clave ausente de un valor válido igual a cero.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Ejemplo: Leer | Entregar | Revisar; Consulta cada nombre; 15 · 0 · sin estimación.](../assets/06-recorrido.svg)

</details>

En el proyecto de consola de la guía, sustituye todo el contenido de `Program.cs` por el ejemplo y ejecuta `dotnet run`.

```csharp
using System;
using System.Collections.Generic;

var tareas = new List<string> { "Leer", "Entregar" };
tareas.Add("Revisar");

var minutos = new Dictionary<string, int>
{
    ["Leer"] = 15,
    ["Entregar"] = 0
};

foreach (string tarea in tareas)
{
    if (minutos.TryGetValue(tarea, out int duracion))
        Console.WriteLine($"{tarea}: {duracion} min");
    else
        Console.WriteLine($"{tarea}: sin estimación");
}
```

## ¿Cuándo usarlo?

Usa una lista para recorrer datos en orden y un diccionario cuando una clave identifica el dato que quieres recuperar.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Lista Ana, Luis y tiempo de Ana igual a 0; distingue 0 de ausencia. | El informe distingue duración cero de clave ausente y sigue el orden de la lista. |
| Intermedio | Lista C, A, B y diccionario A=8, C=2; informa siguiendo el orden de la lista. | Cada nombre se informa según la secuencia solicitada, sin depender del orden del diccionario. |
| Difícil | Construye lista de tres códigos A1,A2,A3 con duración 0, 9 y sin registro; agrega A4=7 al conjunto y compara antes/después sin depender del orden del diccionario. | La nueva clave aparece al incorporar nombre y duración; el resto conserva su información y se distingue cero de ausencia. |

[Pistas progresivas](../practicas/06-pistas.md) · [Rectifica tus resultados](../practicas/06-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. < > delimitan tipos genéricos. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Práctica: comprueba qué cambió

Añade ["Revisar"] = 5 al diccionario. Después quita la clave «Entregar» y compara.

<details>
<summary>Comprueba tu resultado</summary>

«Revisar» cambia de «sin estimación» a «5 min». «Entregar» muestra 0 min solo mientras su clave existe.

</details>

## Un paso más

En una aplicación real, dos tareas pueden tener el mismo título. Usa un identificador único para el diccionario y deja el nombre como dato de presentación.

**Fuente de consulta:** [Microsoft Learn: Dictionary.TryGetValue](https://learn.microsoft.com/es-es/dotnet/api/system.collections.generic.dictionary-2.trygetvalue).


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
- **24 h:** Lista B,A,C; diccionario B=0,C=6. Presenta las tres duraciones.
- **7 días:** Lista C,A,B,C; diccionario A=2,C=0. Cuenta ocurrencias y distingue B ausente.
- **30 días:** Añade D=4 a lista [A,B,C], diccionario A=0,C=8. Demuestra que no cambiaste el estado de B y explica por qué el orden de la lista no depende del diccionario.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 07](07-representa-tareas-con-clases.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../evaluaciones/EVALUACIONES.md#evaluacion-2).
