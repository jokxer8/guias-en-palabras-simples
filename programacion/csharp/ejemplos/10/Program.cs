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
