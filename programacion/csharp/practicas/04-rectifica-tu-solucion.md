# Rectifica tu solución · 04

[Volver al capítulo](../capitulos/04-recorre-datos-con-bucles.md)


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

Usa `bool[] estados = {true,false,false,true}; int aprobados=0; foreach(bool estado in estados) { if(estado) aprobados++; } Console.WriteLine($"{aprobados}/{estados.Length}");`. Sale 2/4, no 4/4. Si todo incrementa, mueve ++ dentro de if. Variante false,true.

### Intermedio

Con `bool[] estados={true,true,true}; int pendientes=0; foreach(bool estado in estados){ if(!estado) pendientes++; } Console.WriteLine(pendientes);`, espera cero. En una segunda ejecución cambia el inicializador a {} y vuelve a obtener cero, con longitud 0, distinta del caso anterior. Variante true,false,true.

### Difícil

`int abiertas=0, cerradas=0; foreach(bool estado in estados) { if(estado) abiertas++; else cerradas++; } Console.WriteLine($"{abiertas} {cerradas} {estados.Length}");`. Con el arreglo indicado: 3/3/6. Con {false}: 0/1/1. Si suma > Length, revisa si incrementaste ambos contadores. Variante dos true seguidos.

[Regresa al enunciado](../capitulos/04-recorre-datos-con-bucles.md).
