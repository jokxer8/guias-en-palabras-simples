# 12 · Diagnostica errores y prueba reglas

[← Capítulo 11 ](11-separa-dependencias-y-diseno.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Coordina tareas, hilos y progreso

Una aplicación entrega cajas de cuatro piezas. Un operador escribe una cantidad fuera de rango. No queremos que un resultado parcial parezca correcto ni que un fallo quede oculto.

### Antes de continuar

**Requisitos:** Proyecto de consola Framework 4.8 de 02, sin paquetes; decisiones de C# y salida; 11 separación de regla y dato. No requiere motor SQL.

**Recupera sin mirar:** En el capítulo anterior, cómo distingues una salida que coincide de una regla realmente correcta?

## Las piezas que vas a usar

- Una excepción señala que una operación no puede terminar normalmente. `throw new ArgumentOutOfRangeException("cantidad")` crea y lanza una excepción de argumento; el texto identifica el parámetro. `try` delimita el intento, `catch (ArgumentOutOfRangeException)` intercepta solo ese tipo; no captura errores arbitrarios.
- La regla admite 1 a 8 unidades, ambas fronteras. `<` y `>` comparan; `||` significa «o» lógico: basta que una condición sea verdadera. `/` entre dos int descarta la fracción; para dividir en cajas y redondear hacia arriba con positivos pequeños, suma 3 antes de dividir por 4. El ejemplo valida primero, calcula después.
- Una prueba compara resultado real con esperado; es independiente de la consola. En el ejemplo `==` compara igualdad; `? ... : ...` elige texto si la condición es verdadera o falsa, y el signo + une texto. En un depurador de Visual Studio un punto de interrupción detiene antes de ejecutar una línea; inspecciona cantidad y continúa paso a paso (F10). Si no cuentas con Windows, dibuja esa traza manualmente.

## Del ejemplo a una hipótesis

**Predice primero:** Predice para cantidad 1, 4, 5, 8, 0 y 9; no abras la salida hasta decidir si entra en la regla.

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

~~~csharp
using System;

class Program
{
    static int Cajas(int cantidad)
    {
        if (cantidad < 1 || cantidad > 8)
            throw new ArgumentOutOfRangeException("cantidad");
        return (cantidad + 3) / 4;
    }

    static void Prueba(int cantidad, int esperado)
    {
        try
        {
            int real = Cajas(cantidad);
            Console.WriteLine(real == esperado ? "Pasa" : "Falla");
        }
        catch (ArgumentOutOfRangeException)
        {
            Console.WriteLine(esperado == -1 ? "Pasa" : "Falla");
        }
    }

    static void Main()
    {
        Prueba(1, 1);
        Prueba(4, 1);
        Prueba(5, 2);
        Prueba(8, 2);
        Prueba(0, -1);
        Prueba(9, -1);
    }
}
~~~

El -1 del arnés es una marca auxiliar de excepción esperada, no una cantidad ni una salida de Cajas. Las seis líneas deberían decir Pasa. Cambia solo > 8 por >= 8: falla la prueba de 8 y las restantes coinciden. Restituye el operador. Cambia el redondeo por cantidad / 4: los múltiplos siguen coincidiendo, los interiores no. Con error inesperado no hay Pasa; lee el mensaje y la ubicación, no captures toda excepción para silenciarla. Un error de compilación no llega a ejecutar el arnés.

</details>

![Valida dato → Prueba conducta → Lee fallo y corrige](../assets/mapa-12.svg)

### Cuándo usarlo

Una regla pequeña puede probarse con datos de entrada y salida; una conexión real, interfaz o red requiere otras pruebas. Una excepción no es sustituto de una política explícita para datos inválidos.

### Prácticas independientes

Resuelve cada reto desde sus propios datos. Entrega código o traza razonada según entorno; distingue hipótesis de ejecución.

#### 1 · Fácil — Detecta frontera

Ejecuta o recorre el ejemplo con 2, 8 y 10. Entrega tres pares entrada/expectativa y traza de la regla; compara con variante > cambiado a >=.

**Aceptación:** Incluye frontera válida y dato rechazado.

#### 2 · Intermedia — Detecta división incorrecta

Se reemplazó (cantidad + 3) / 4 por cantidad / 4. Prueba 4 y 6; explica por qué uno no revela defecto. Corrige sin variar la validación.

**Aceptación:** Registra las dos trazas y repite con 1.

#### 3 · Difícil — No escondas errores

Un compañero captura cualquier error y devuelve 0. La salida para 0, 3 y 8 es 0,1,2. Explica cuál incumple contrato, distingue excepción de salida y diseña un arnés para 0 y 5.

**Aceptación:** No aceptar valor inventado; dos pruebas con expectativa real; parche y reintento.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra aparte entorno y repetición.

- **24 h:** Para 1, 8, 9, formula pruebas con el arnés.
- **7 días:** Compara regla y proveedor de 11: costo fijo 7 por caja y 5 unidades. Distingue regla de cálculo y dato externo.
- **30 días:** Un informe muestra 1 caja para 7 unidades y 2 para 8; encuentra qué operación revisar, corrige y prueba 3.

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-12).

**Cierre del módulo 3:** intenta la [evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3) sin soluciones, con la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md), [refuerzo desde 09](09-gestiona-dependencias-con-nuget.md) y [recuperación de módulo](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-3) después de terminarlo. Si no está listo, repite los casos con ayuda y vuelve a intentar. Continúa con el próximo capítulo cuando se publique.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Verificación:** revisión documental y razonamiento de casos; ejecución del entorno específico y aprendizaje observado pendientes.

Fuentes: [Excepciones en .NET Framework](https://learn.microsoft.com/en-us/dotnet/standard/exceptions/best-practices-for-exceptions) · [Depuración en Visual Studio](https://learn.microsoft.com/en-us/visualstudio/debugger/debugger-feature-tour).

[← Capítulo 11 ](11-separa-dependencias-y-diseno.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Coordina tareas, hilos y progreso
