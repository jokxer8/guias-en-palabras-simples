# Rectifica tu solución · 07

[Volver al capítulo](../capitulos/07-representa-tareas-con-clases.md)


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

Utiliza la clase Tarea del ejemplo. `var a = new Tarea("Abrir"); var b = new Tarea("Cerrar"); b.Completar(); Console.WriteLine(a.Completada); Console.WriteLine(b.Completada);`. False, True. Si cambian ambas, comprueba que usaste dos new. Repite completando solo Abrir.

### Intermedio

Crea a=new Tarea("A"), b=new Tarea("B"), c=new Tarea("A"). Ejecuta a.Completar() y c.Completar(); estados True, False, True. Buscar por título puede seleccionar las dos A sin intención; aquí eliges variables distintas. Variante completa únicamente B.

### Difícil

Con tres objetos Caja, Caja, Sobre, llama Completar sobre la segunda Caja; estados False, True, False. Para observar el error, en una copia declara segunda=primera en vez de new, y llama al mismo método: las dos variables apuntan al primer objeto. La corrección es crear la segunda instancia. Variante con dos Sobre.

[Regresa al enunciado](../capitulos/07-representa-tareas-con-clases.md).
