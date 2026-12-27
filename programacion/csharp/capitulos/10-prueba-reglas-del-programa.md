# 10 · Escribe pruebas para las reglas del programa

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](09-guarda-y-recupera-json.md)

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Qué devuelve un método? Cómo distingues una excepción de un valor válido? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** ?. evita invocar Trim si el valor es nulo, && exige ambas condiciones, <= incluye el límite; las tuplas nombran campos; ? : selecciona resultado, Console.Error escribe por canal de error; return termina con código de proceso.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de seguir

Una prueba enfrenta un resultado esperado con el obtenido. Construye pares donde solo cambia el detalle que quieres entender: un título de 20 caracteres frente a uno de 21, o texto visible frente a espacios solos. `Trim` retira los espacios de los extremos; escribe qué esperas después de ese paso, no antes.

## ¿Por qué?

Que el menú abra no garantiza que rechace una tarea sin título. Esa regla se puede comprobar sin abrir el menú.

## ¿Para qué?

Para repetir verificaciones y detectar rápido si un cambio rompió algo que antes funcionaba. En el ejemplo, primero se recortan los espacios de los extremos y después se aplica el máximo de 20.

## ¿Cómo?

Separa la regla en un método y prepara casos válidos, límites y vacíos. El pequeño verificador de consola compara esperado con obtenido y termina con código 1 si una prueba falla. Cuando tu proyecto crezca, puedes trasladar los casos a MSTest y usar `dotnet test`.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Prepara la entrada → Ejecuta la regla → Compara con lo esperado → Si difiere: prueba fallida](../assets/10-recorrido.svg)

</details>

Para ejecutar este ejemplo, abre una terminal en la carpeta de sus archivos. Si trabajas en una carpeta vacía, crea el proyecto con `dotnet new console` y sustituye el `Program.cs` generado por el de este capítulo.

**[Program.cs](../ejemplos/10/Program.cs)**

```csharp
static bool TituloValido(string? titulo)
{
    var limpio = titulo?.Trim();
    return !string.IsNullOrEmpty(limpio) && limpio.Length <= 20;
}

var casos = new (string Nombre, string? Entrada, bool Esperado)[]
{
    ("texto", "Leer", true),
    ("solo espacios", "   ", false),
    ("nulo", null, false),
    ("20 caracteres", new string('a', 20), true),
    ("21 caracteres", new string('a', 21), false),
};
int correctas = 0;
foreach (var caso in casos)
{
    bool obtenido = TituloValido(caso.Entrada);
    if (obtenido == caso.Esperado)
        correctas++;
    else
        Console.Error.WriteLine($"Falló {caso.Nombre}: esperado {caso.Esperado}, obtenido {obtenido}");
}
Console.WriteLine($"{correctas}/{casos.Length} pruebas correctas");
return correctas == casos.Length ? 0 : 1;
```

Ejecuta:

```bash
dotnet run
```

<details>
<summary>Comprueba después de predecir</summary>

Resultado esperado:

```text
5/5 pruebas correctas
```

</details>

## ¿Cuándo usarlo?

Al cambiar una regla que no quieres romper, sobre todo si tiene un límite exacto.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Predice regla del título para vacío, «  Sol  » y 20 caracteres. | Contrasta los tres títulos con la regla tras recortar espacios. |
| Intermedio | Agrega casos de 19,20,21 caracteres, pasando espacios alrededor y compara tras Trim. | El verificador cubre 19, 20 y 21 caracteres con espacios periféricos y explica la frontera. |
| Difícil | Cambia temporalmente el límite a 4 en una copia del verificador y prepara casos a 3,4,5; provoca una regresión <4; restaura y documenta causa. | La mutación del operador produce el fallo esperado en la frontera; restaurarla recupera las comprobaciones sin tocar el original. |

[Pistas progresivas](../practicas/10-pistas.md) · [Rectifica tus resultados](../practicas/10-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. ?. evita invocar Trim si el valor es nulo, && exige ambas condiciones, <= incluye el límite. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Ponlo en práctica

Cambia `<= 20` por `< 20` y vuelve a ejecutar. Identifica la prueba que se rompe antes de corregir la regla.

<details>
<summary>Comprueba después de predecir</summary>

**Comprueba tu resultado:** Debe fallar `20 caracteres`. Al restaurar `<= 20`, las cinco pruebas vuelven a pasar.

</details>

[Para profundizar: Microsoft Learn: pruebas con MSTest](https://learn.microsoft.com/es-es/dotnet/core/testing/unit-testing-with-mstest).


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
- **24 h:** Predice aceptación de '   ', ' A ' y un texto de exactamente 20 caracteres después de Trim.
- **7 días:** Verificador de límite 20: prueba textos de 19,20,21 con dos espacios en los extremos; calcula esperado antes de ejecutar.
- **30 días:** En una copia cambia la regla de longitud de <=5 a <5; construye pruebas de longitudes 4,5,6 y demuestra qué caso delata la mutación.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.


## Antes del siguiente módulo · evaluación acumulativa

Ya trabajaste IDs, cero frente a ausencia, filtros, empate, persistencia y pruebas. Demuestra estas capacidades sin mirar la rectificación antes de continuar: [resuelve la evaluación de los capítulos 06–10](../evaluaciones/EVALUACIONES.md#evaluacion-2). Usa la [rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Puedes utilizar apuntes de lecciones, pero anota toda ayuda; consultar la solución no cuenta como intento autónomo. Si no logras resolver, [refuerza el capítulo 08](08-filtra-y-ordena-datos-con-linq.md) y vuelve a intentar. No necesitas bloquear la navegación.

Cuando estés listo, [continúa con el capítulo 11](11-practicas-faciles-calcula-valida-y-muestra-resultados.md).
