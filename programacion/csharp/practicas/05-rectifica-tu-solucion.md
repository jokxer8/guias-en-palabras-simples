# Rectifica tu solución · 05

[Volver al capítulo](../capitulos/05-divide-una-tarea-en-metodos.md)


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

Define `static int Libres(int total,int ocupadas) { return total-ocupadas; }` fuera de Main en la clase Program y llama `Console.WriteLine(Libres(10,6));` dentro. Sale 4. Si el método imprime en vez de devolver, no podrás utilizar el resultado. Variante 10/10.

### Intermedio

Llama a Libres(4,0), Libres(4,4), Libres(8,3). Espera 4,0,5. La primera y segunda llamada comparten el aforo pero distinta ocupación; no reescribas la función. Variante 12/8.

### Difícil

Define `static int Importe(int unidades,int precio){ return unidades * precio; }`; llama con (2,7),(0,7),(3,4): 14,0,12. La función aún devolvería negativo si unidades o precio son negativos; documenta la limitación, no uses abs para ocultarla. Variante (3,0).

[Regresa al enunciado](../capitulos/05-divide-una-tarea-en-metodos.md).
