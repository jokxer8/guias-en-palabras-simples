# 02 · Crea y ejecuta un proyecto C# Framework

[← Capítulo 01](01-distingue-lenguaje-biblioteca-y-clr.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 03 · Trabaja con texto, fechas y cultura

Hoy vamos a transformar una idea en un ejecutable: una librería quiere mostrar cuántos libros hay en dos estantes. No utilizaremos una base de datos ni archivos reales. Vas a comprobar que se construye para .NET Framework 4.8, que calcula correctamente y que puedes reconocer un error antes de ejecutar.

## Las piezas que vas a usar

- Un **archivo fuente** contiene instrucciones que el compilador lee. `Program.cs` es su nombre habitual en una aplicación C#; la extensión `.cs` indica código C#.
- `using System;` permite escribir nombres de clases del espacio de nombres System sin repetir ese prefijo. El punto y coma `;` cierra una instrucción.
- `class Program` declara una clase llamada Program; las llaves `{ }` delimitan su bloque y el de sus métodos.
- `static void Main()` es un método de entrada: `static` permite invocarlo sin crear un objeto Program, `void` indica que no devuelve un dato, `Main` es el nombre que el entorno reconoce como entrada y los paréntesis vacíos indican que no recibe parámetros.
- `int` señala un número entero. Los nombres `estanteA`, `estanteB` y `total` designan variables; el signo `=` asigna un valor y `+` suma dos números.
- `Console.WriteLine` utiliza el punto para acceder al método de Console; los paréntesis encierran lo que le entregamos. Las comillas dobles delimitan texto. El `+` entre texto y número une una etiqueta y el valor convertido a texto, en vez de sumar ambos.
- La salida de la consola muestra mensajes; la lista de errores de Visual Studio informa problemas de compilación. No son el mismo panel.

![Del archivo al ejecutable y de este a la salida de consola.](../assets/mapa-02.svg)

### ¿Por qué?

Compilar y ejecutar son operaciones diferentes. Un error de escritura puede impedir la compilación; un resultado incorrecto puede aparecer incluso si la compilación funciona.

### ¿Para qué?

Para construir una aplicación pequeña y verificar su destino, su resultado y los diagnósticos.

### ¿Cómo?

1. En un Windows compatible y con permiso, abre Visual Studio. Si ya están disponibles las herramientas de escritorio .NET y el paquete de desarrollo 4.8, crea un proyecto nuevo de C# con la plantilla **Aplicación de consola (.NET Framework)** (no la plantilla de .NET moderno). Dale un nombre nuevo: `EstantesPractica`. Elige destino .NET Framework 4.8. Si no puedes seleccionarlo, detente; el [paquete de desarrollo oficial](https://learn.microsoft.com/en-us/dotnet/framework/install/guide-for-developers) explica los requisitos.
2. En el editor, reemplaza únicamente el contenido de Program.cs de este proyecto nuevo. Antes de ejecutar, predice qué aparecerá.

~~~csharp
using System;

class Program
{
    static void Main()
    {
        int estanteA = 7;
        int estanteB = 5;
        int total = estanteA + estanteB;
        Console.WriteLine("Libros: " + total);
    }
}
~~~

3. Guarda y selecciona **Compilar solución** desde el menú Compilar (Build). Comprueba que no haya errores. Después inicia **sin depuración** (habitualmente Ctrl+F5). La consola debe mostrar:

~~~text
Libros: 12
~~~

4. Cambia únicamente el segundo valor de 5 a 0. Vuelve a compilar y ejecutar: espera `Libros: 7`. Ahora realiza otra prueba: en tu archivo nuevo elimina temporalmente el punto y coma que sigue a la declaración de total. Compila (no ejecutes una versión anterior); la lista de errores indicará un problema de sintaxis, normalmente que falta un punto y coma. Repón el signo, recompila y vuelve a obtener 7.

Si una compilación falla, no aceptes ejecutar el último binario correcto para darla por exitosa. Si tu plantilla dice .NET 8, el ejemplo puede funcionar allí, pero no prueba que exista una compilación Framework. Revisa las propiedades del proyecto. Si no tienes el entorno, conserva la predicción y registra «ejecución pendiente».

### ¿Cuándo usarlo?

Al empezar a trabajar en una aplicación local o investigar si una modificación dejó de compilar.

### Práctica

Un almacén de práctica contiene dos cajas de lápices: una con 16 y otra con 8. Escribe tu propio programa que muestre `Lápices: 24`; cambia una caja a cero y comprueba el resultado. Incluye en tus notas qué pasó al quitar y restaurar un punto y coma. Entrega el destino seleccionado y los resultados, no una captura de código solamente.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Verificación:** revisión documental con referencias oficiales. Compilación y ejecución en Windows de laboratorio pendientes; los resultados descritos son esperados, no pruebas ejecutadas.

Fuentes: [Paquetes de destino](https://learn.microsoft.com/en-us/dotnet/framework/install/guide-for-developers) · [Visión general de Framework](https://learn.microsoft.com/en-us/dotnet/framework/get-started/overview).

[← Capítulo 01](01-distingue-lenguaje-biblioteca-y-clr.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 03 · Trabaja con texto, fechas y cultura
