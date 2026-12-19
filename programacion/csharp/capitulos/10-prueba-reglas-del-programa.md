# 10 · Escribe pruebas para las reglas del programa

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](09-guarda-y-recupera-json.md) · [Siguiente →](11-practicas-faciles-calcula-valida-y-muestra-resultados.md)

## Antes de seguir

Una prueba enfrenta un resultado esperado con el obtenido. Construye pares donde solo cambia el detalle que quieres entender: un título de 20 caracteres frente a uno de 21, o texto visible frente a espacios solos. `Trim` retira los espacios de los extremos; escribe qué esperas después de ese paso, no antes.

## ¿Por qué?

Que el menú abra no garantiza que rechace una tarea sin título. Esa regla se puede comprobar sin abrir el menú.

## ¿Para qué?

Para repetir verificaciones y detectar rápido si un cambio rompió algo que antes funcionaba. En el ejemplo, primero se recortan los espacios de los extremos y después se aplica el máximo de 20.

## ¿Cómo?

Separa la regla en un método y prepara casos válidos, límites y vacíos. El pequeño verificador de consola compara esperado con obtenido y termina con código 1 si una prueba falla. Cuando tu proyecto crezca, puedes trasladar los casos a MSTest y usar `dotnet test`.

![Prepara la entrada → Ejecuta la regla → Compara con lo esperado → Si difiere: prueba fallida](../assets/10-recorrido.svg)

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

Resultado esperado:

```text
5/5 pruebas correctas
```

## ¿Cuándo usarlo?

Al cambiar una regla que no quieres romper, sobre todo si tiene un límite exacto.

## Ponlo en práctica

Cambia `<= 20` por `< 20` y vuelve a ejecutar. Identifica la prueba que se rompe antes de corregir la regla.

**Comprueba tu resultado:** Debe fallar `20 caracteres`. Al restaurar `<= 20`, las cinco pruebas vuelven a pasar.

[Para profundizar: Microsoft Learn: pruebas con MSTest](https://learn.microsoft.com/es-es/dotnet/core/testing/unit-testing-with-mstest).
