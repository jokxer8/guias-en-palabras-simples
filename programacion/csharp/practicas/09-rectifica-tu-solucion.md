# Rectifica tu solución · 09

[Volver al capítulo](../capitulos/09-guarda-y-recupera-json.md)


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

En el ejemplo del capítulo reemplaza únicamente la lista por `new List<Tarea> {new("Bajar",false)}`. Ejecuta guardar y luego leer. El segundo proceso informa Bajar: pendiente; si no, comprueba el nombre de archivo y la carpeta. Variante Cerrar hecha.

### Intermedio

Usa tres objetos `new("Leer",false), new("Probar",true), new("Cerrar",false)` dentro de la lista. Reabre en el segundo proceso; los tres títulos y estados deben aparecer en ese orden. Si el recuento coincide pero un estado no, revisa el archivo JSON y el valor al construir el objeto. Variante cambia Cerrar a true.

### Difícil

En tres carpetas crea un JSON válido con Leer pendiente, ningún archivo en otra, y { en la tercera. Solo usa leer. Válido sale 0 y Leer:pendiente; ausente sale 1 y aviso Primero guarda; roto sale 1 y aviso JSON inválido. Lee el archivo roto antes y después: sigue {. Si tras leer aparece un archivo nuevo, introdujiste escritura en una ruta de lectura, sepárala. Variante JSON null.

[Regresa al enunciado](../capitulos/09-guarda-y-recupera-json.md).
