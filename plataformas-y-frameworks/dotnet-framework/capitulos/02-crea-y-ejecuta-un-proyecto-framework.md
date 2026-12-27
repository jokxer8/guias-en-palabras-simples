# 02 · Crea y ejecuta un proyecto C# Framework

[← Capítulo 01](01-distingue-lenguaje-biblioteca-y-clr.md)

Hoy vamos a transformar una idea en un ejecutable: una librería quiere mostrar cuántos libros hay en dos estantes. No utilizaremos una base de datos ni archivos reales. Vas a comprobar que se construye para .NET Framework 4.8, que calcula correctamente y que puedes reconocer un error antes de ejecutar.


### Antes de continuar

**Requisitos:** Proyecto aislado en Windows con .NET Framework 4.8, referencias de desarrollo y el editor indicado en 01–02; un SDK .NET moderno no sustituye esta prueba.

**Recupera sin mirar:** Recuerda C#, CLR y destino Framework. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** `Console.WriteLine`, `int`, `Main`, punto y coma y destino correcto.

## Las piezas que vas a usar

- Un **archivo fuente** contiene instrucciones que el compilador lee. `Program.cs` es su nombre habitual en una aplicación C#; la extensión `.cs` indica código C#.
- `using System;` permite escribir nombres de clases del espacio de nombres System sin repetir ese prefijo. El punto y coma `;` cierra una instrucción.
- `class Program` declara una clase llamada Program; las llaves `{ }` delimitan su bloque y el de sus métodos.
- `static void Main()` es un método de entrada: `static` permite invocarlo sin crear un objeto Program, `void` indica que no devuelve un dato, `Main` es el nombre que el entorno reconoce como entrada y los paréntesis vacíos indican que no recibe parámetros.
- `int` señala un número entero. Los nombres `estanteA`, `estanteB` y `total` designan variables; el signo `=` asigna un valor y `+` suma dos números.
- `Console.WriteLine` utiliza el punto para acceder al método de Console; los paréntesis encierran lo que le entregamos. Las comillas dobles delimitan texto. El `+` entre texto y número une una etiqueta y el valor convertido a texto, en vez de sumar ambos.
- La salida de la consola muestra mensajes; la lista de errores de Visual Studio informa problemas de compilación. No son el mismo panel.


### ¿Por qué?

Compilar y ejecutar son operaciones diferentes. Un error de escritura puede impedir la compilación; un resultado incorrecto puede aparecer incluso si la compilación funciona.

### ¿Para qué?

Para construir una aplicación pequeña y verificar su destino, su resultado y los diagnósticos.

## Del ejemplo a una hipótesis

**Predice primero:** Predice cómo reconocer el proyecto Framework correcto y la salida de una suma de ejemplo. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


![Del archivo al ejecutable y de este a la salida de consola.](../assets/mapa-02.svg)


</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Al empezar a trabajar en una aplicación local o investigar si una modificación dejó de compilar.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

En proyecto Framework de práctica suma 3+8 y muestra una línea; registra destino.

**Aceptación:** Entrega el código y el destino comprobado; coteja salida de la suma y compilación real o pendiente.

#### 2 · Intermedia — transferencia

Un almacén de práctica contiene dos cajas de lápices: una con 16 y otra con 8. Escribe tu propio programa que muestre el total de lápices; cambia una caja a cero y comprueba el resultado. Incluye en tus notas qué pasó al quitar y restaurar un punto y coma. Entrega el destino seleccionado y los resultados, no una captura de código solamente.

**Aceptación:** Comprueba caso de dos cajas y una vacía; documenta diagnóstico de signo y compilación tras restaurarlo.

#### 3 · Difícil — creación y diagnóstico

Escribe un programa que calcule cajas (3×4 + 2×7) y prueba segundo grupo cero; diagnostica un punto y coma ausente.

**Incidencia sin causa revelada:** No sale el resultado actualizado. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Registra los dos cálculos y la compilación del destino Framework; explica cómo evita ejecutar binario antiguo después de un error.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Predice salida de 2×4+1; elimina mentalmente ; al final y explica qué comprobar antes de ejecutar.
- **7 días:** resuelve la recuperación de [módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1), indicando qué parte aplica a Proyecto, compilación y salida.
- **30 días:** completa la transferencia de [módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Verificación:** revisión documental con referencias oficiales. Compilación y ejecución en Windows de laboratorio pendientes; los resultados descritos son esperados, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Paquetes de destino](https://learn.microsoft.com/en-us/dotnet/framework/install/guide-for-developers) · [Visión general de Framework](https://learn.microsoft.com/en-us/dotnet/framework/get-started/overview).

[← Capítulo 01](01-distingue-lenguaje-biblioteca-y-clr.md)

**Siguiente:** [Siguiente · capítulo 03](03-trabaja-con-texto-fechas-y-cultura.md) cuando hayas terminado las prácticas.
