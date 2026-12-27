# 02 · Guarda datos y calcula un resultado en C#

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-crea-y-ejecuta-una-aplicacion-de-consola.md)

**Al terminar:** Usar `string` para texto, `int` para números enteros e insertar valores dentro de una frase con `$` y llaves.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![8 pasos → Descuenta 3 hechos → Quedan 5](../assets/02-recorrido.svg)

</details>

## Antes de empezar: recupera y anticipa

Necesitas un proyecto de consola de .NET como en el capítulo 01; escribe el código en Program.cs y los comandos en la terminal. Usa solo una carpeta nueva de práctica.

Sin consultar el capítulo anterior: Dónde escribiste el mensaje anterior? Qué diferencia hay entre un texto y un conteo? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** El signo = asigna, no pregunta si dos valores son iguales. - resta, $ antes de las comillas habilita interpolación; cada llave delimita un valor a insertar. int no valida por sí mismo los límites del problema.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de empezar

Imagina una tarea de ocho pasos con tres ya hechos. Quieres ver «Revisar notas: faltan 5 pasos», no solo el número 5. En `Program.cs` guardarás el nombre como texto (`string`) y los conteos como enteros (`int`). Con `$` delante de las comillas y los nombres entre llaves, `Console.WriteLine` muestra la frase con sus valores. Después usarás `dotnet run` en la terminal para comprobarla.

Una **variable** es un nombre para usar un dato. `int pasos = 8;` declara el nombre `pasos`, indica que es un entero y con `=` le da un valor inicial. `pasos - hechos` calcula una diferencia. Reutiliza `Console.WriteLine` del capítulo 01: con `$` y `{faltan}` escribe el valor calculado dentro de la frase. Escribe la línea que esperas ver antes de ejecutar el programa.

Si necesitas calcular el importe de dos entradas a siete pesos, el operador `*` multiplica los enteros: `int importe = 2 * 7;`. Predice cómo cambia el importe si escribes cero entradas. Es diferente de la resta: la fórmula representa otra relación entre datos.

## ¿Por qué?
Si tu programa solo muestra una frase, queda igual aunque cambien tus datos. Con variables puedes guardar el nombre de una tarea y calcular lo que falta.

## ¿Para qué?
Usar `string` para texto, `int` para números enteros e insertar valores dentro de una frase con `$` y llaves.

## ¿Cómo?
Abre el proyecto `PrimerCSharp` del capítulo anterior. Reemplaza el contenido de `Program.cs`. Las llaves insertan datos en el texto solo si colocas `$` antes de las comillas.

Archivo: `Program.cs`.

```csharp
string tarea = "Revisar notas";
int pasos = 8;
int hechos = 3;
int faltan = pasos - hechos;

Console.WriteLine($"{tarea}: faltan {faltan} pasos.");
```

```shell
dotnet run --project .
```

<details>
<summary>Comprueba después de predecir</summary>

**Comprueba el resultado.** La salida esperada es `Revisar notas: faltan 5 pasos.`. Con 8 pasos hechos, quedan 0.

</details>

## ¿Cuándo usarlo?
Cuando quieres dar un resultado fácil de leer, por ejemplo cuántas partes quedan por terminar.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Un pedido tiene 12 artículos y 4 preparados; guarda los dos datos y muestra los que faltan. | Muestra el saldo como entero a partir de los dos valores declarados; registra la resta. |
| Intermedio | Una lectura de 15 páginas lleva 5 leídas; incluye el título y el saldo en una frase. Repite con las 15 leídas. | Presenta título y saldo para los dos estados y comprueba que el título no cambia. |
| Difícil | Dos tareas tienen 6/2 y 4/5 pasos; muestra saldos y explica en una nota por qué el segundo caso no es admisible todavía, sin introducir if. | Entrega los dos saldos y una explicación de qué regla debería impedir el caso que excede los pasos, sin usar if. |

[Pistas progresivas](../practicas/02-pistas.md) · [Rectifica tus resultados](../practicas/02-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. El signo = asigna, no pregunta si dos valores son iguales. - resta, $ antes de las comillas habilita interpolación. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Ponlo en práctica
Prueba primero con `hechos = 0` y luego con `hechos = 9`. ¿Debería el segundo valor aceptarse?

<details>
<summary>Comprueba tu respuesta</summary>

Con 0 quedan 8; con 9 saldría −1 (en la consola: `-1`). Una tarea no puede tener más pasos hechos que pasos previstos. Todavía no se rechaza esa entrada; lo veremos con una condición.

</details>

Siguiente capítulo: [Toma decisiones y valida texto con TryParse](03-toma-decisiones-y-valida-texto-con-tryparse.md).


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
- **24 h:** Hay 18 formularios y 7 revisados. Usa dos enteros y muestra saldo.
- **7 días:** Ficha «Manual», 25 páginas y 13 leídas; imprime título y saldo. Cambia a 25 leídas.
- **30 días:** Un saldo se muestra como -1 tras declarar total 4 y hechos 5. Explica el problema de dominio, no cambies el signo para maquillar el resultado; registra caso 4/4 y 4/5.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

[Fuente técnica: operadores aritméticos de C#](https://learn.microsoft.com/es-es/dotnet/csharp/language-reference/operators/arithmetic-operators).

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 03](03-toma-decisiones-y-valida-texto-con-tryparse.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../evaluaciones/EVALUACIONES.md#evaluacion-1).
