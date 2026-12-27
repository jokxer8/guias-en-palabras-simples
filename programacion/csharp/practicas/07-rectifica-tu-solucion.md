# Rectifica tu solución · 07

[Volver al capítulo](../capitulos/07-representa-tareas-con-clases.md)


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

Utiliza la clase Tarea del ejemplo. `var a = new Tarea("Abrir"); var b = new Tarea("Cerrar"); b.Completar(); Console.WriteLine(a.Completada); Console.WriteLine(b.Completada);`. False, True. Si cambian ambas, comprueba que usaste dos new. Repite completando solo Abrir.

### Intermedio

Crea tres instancias, no tres nombres para el mismo objeto. Utilizando la clase publicada del capítulo, reemplaza las llamadas de creación y salida por estas:

```csharp
var a = new Tarea("A");
var b = new Tarea("B");
var c = new Tarea("A");
a.Completar();
b.Completar();
Console.WriteLine(a.Completada);
Console.WriteLine(b.Completada);
Console.WriteLine(c.Completada);
```

Estados esperados: True, True, False. Una selección por título A que cambie ambas A no satisface el contrato: la tercera debe permanecer pendiente. Antes completar primera y tercera ocultaba ese error porque ambas tenían igual título. Aquí se detecta comparando las tres propiedades y sus posiciones. Repite desde tres objetos nuevos, completa solo la tercera A y predice de nuevo; ahora la primera debe conservar su estado distinto aunque el título coincida.

### Difícil

Con tres objetos Caja, Caja, Sobre, llama Completar sobre la segunda Caja; estados False, True, False. Para observar el error, en una copia declara segunda=primera en vez de new, y llama al mismo método: las dos variables apuntan al primer objeto. La corrección es crear la segunda instancia. Variante con dos instancias «Sobre» y una «Caja», completa únicamente la segunda Sobre y comprueba que las otras permanecen pendientes.

[Regresa al enunciado](../capitulos/07-representa-tareas-con-clases.md).
