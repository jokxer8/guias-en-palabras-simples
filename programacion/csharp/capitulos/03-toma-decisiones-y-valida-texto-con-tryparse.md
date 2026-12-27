# 03 · Toma decisiones y valida texto con TryParse

[Anterior](02-guarda-datos-y-calcula-un-resultado.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

La consola pide cuántas tareas quedan. A veces recibe `0`, otras veces `abc`, un número negativo o una línea vacía.

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Qué problema dejó la resta de pasos negativos? Qué hace WriteLine? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** string? permite que una lectura no tenga texto; using facilita nombres del espacio System. ; termina una sentencia; == pregunta igualdad y < compara menor; {} agrupan cada rama. else if prueba otra condición solo si la previa no se cumple.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

`Console.ReadLine` recoge lo que escribes como texto. `int.TryParse` intenta convertir ese texto en un entero; `out` identifica dónde deja el valor convertido. El `if` todavía debe decidir si el número convertido cumple la regla. Predice qué falla primero con `abc` y qué falla con `-1`: no son el mismo problema.

### Los límites también son datos

Con un préstamo de hasta cinco libros, cinco debe admitirse. `>` compara «mayor que», `>=` incluye la igualdad y `<=` significa «menor o igual». `==` pregunta igualdad; `=` asigna. Después de convertir correctamente, comprueba primero si el dato queda fuera del intervalo. `||` une dos alternativas: es suficiente que una sea verdadera.

~~~csharp
int cantidad = 5;
if (cantidad < 0 || cantidad > 5)
    Console.WriteLine("Fuera de rango");
else
    Console.WriteLine("Disponible");
~~~

Prueba 0, 5 y 6. Si cambiaras `>` por `>=`, qué pasaría con exactamente cinco? Una vez comprobado, utiliza la misma regla solo cuando TryParse devolvió true.

## ¿Por qué?

Convertir y aplicar una regla son dos comprobaciones: algo puede ser un número y aun así no ser una cantidad válida.

## ¿Para qué?

`int.TryParse` permite responder con un mensaje claro sin usar una excepción como camino normal ante texto incorrecto.

## ¿Cómo?

`TryParse` devuelve `true` si pudo convertir el texto y deja el entero en la variable indicada con `out`. `!` invierte el booleano; `||` significa «o» y, en este caso, evita revisar el signo si la conversión falló.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Recorrido de ejemplo: Entrada «abc»; TryParse devuelve false; Pide un entero.](../assets/03-recorrido.svg)

</details>

En el proyecto de consola del capítulo 01, reemplaza `Program.cs` por el ejemplo y ejecuta `dotnet run`.

```csharp
using System;

Console.Write("Tareas pendientes: ");
string? texto = Console.ReadLine();

if (!int.TryParse(texto, out int pendientes) || pendientes < 0)
{
    Console.WriteLine("Escribe un entero no negativo.");
}
else if (pendientes == 0)
{
    Console.WriteLine("No quedan tareas.");
}
else
{
    Console.WriteLine($"Pendientes: {pendientes}");
}
```

## ¿Cuándo usarlo?

Úsalo al leer enteros desde una interfaz o un archivo. Comprueba el resultado booleano antes de depender del valor convertido.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Clasifica 7, 0 y «x» con TryParse; registra conversión y decisión no negativa. | Registra por separado éxito de conversión y decisión de cantidad no negativa para las tres entradas. |
| Intermedio | Para un préstamo de hasta 5 libros, lee 5, 6, -1 y texto; mensajes diferentes para fuera de rango e inválido. | Distingue conversiones fallidas de cantidades fuera de 0–5; prueba ambos extremos solicitados. |
| Difícil | Un kiosco admite entre 1 y 9 entradas; prueba 0, 1, 9, 10, abc y vacío; conserva tabla de conversión/rango y muestra aviso específico. | Cada entrada se clasifica para el intervalo 1–9; explica la decisión sin leer el valor out de una conversión fallida. |

[Pistas progresivas](../practicas/03-pistas.md) · [Rectifica tus resultados](../practicas/03-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. string? permite que una lectura no tenga texto. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Pruébalo tú

Escribe `abc`, `-1`, `0`, `4` y pulsa Enter sin escribir nada.

<details>
<summary>Comprueba después de predecir</summary>

**Comprueba:** Texto, negativo y vacío muestran el aviso. `0` no deja tareas; `4` muestra `Pendientes: 4`.

</details>

## Un paso más

No confundas `out` con confirmación de éxito. Evalúa el booleano de `TryParse`: que el resultado de salida tenga un valor no vuelve válida la entrada.

**Para consultar:** [Microsoft Learn: Int32.TryParse](https://learn.microsoft.com/es-es/dotnet/api/system.int32.tryparse)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
- **24 h:** Clasifica '0','-2','abc' con TryParse y regla no negativa.
- **7 días:** Préstamo de hasta 6 libros: prueba '0','6','7','-1','' y diferencia ambos errores.
- **30 días:** Un kiosco de 2–8 entradas deja pasar 9 y rechaza exactamente 8. Prueba 1,2,8,9 y texto y explica cómo corregir comparación.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 04](04-recorre-datos-con-bucles.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../evaluaciones/EVALUACIONES.md#evaluacion-1).
