# 02 · Variables y funciones sencillas

[← Capítulo 01](01-crea-una-macro-de-practica-segura.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 03](03-celdas-rangos-y-nombres.md)

**Meta:** Guardar un texto en una variable y comprobar cuántos caracteres tiene con una función incorporada.

## Antes de empezar: recupera y anticipa

Usa Excel de escritorio para Windows y una copia propia .xlsm sin información real. No habilites macros ajenas ni modifiques configuración de seguridad; Excel web no ejecuta VBA.

Sin consultar el capítulo anterior: Cómo encontraste el editor? Qué hace MsgBox? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Dim declara nombre, As tipo; = asigna; Long entero, String texto; & concatena y Len mide caracteres, CStr convierte para mensaje.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de escribir

Estás preparando una etiqueta para un archivador. Dice «Actas». Antes de crear un diseño, quieres comprobar el número de letras. El programa almacena ese texto y utiliza una función preparada para contar sus caracteres. No modificaremos ninguna celda todavía.

### Las piezas que vas a usar

- `Option Explicit` exige declarar variables. Va al principio del módulo, antes de cualquier Sub. Escribe esta línea una sola vez, aunque tengas varios procedimientos.
- Una **variable** tiene nombre y guarda un valor. `Dim etiqueta As String` declara etiqueta de tipo String (texto). `Dim caracteres As Long` declara caracteres con un tipo entero de 32 bits. `As` introduce el tipo y `Dim` la declaración. En VBA, declarar no asigna todavía un dato útil al problema.
- `etiqueta = "Actas"` asigna el texto a etiqueta. El igual indica que guardamos un valor en ese nombre; las comillas distinguen texto literal.
- `Len(etiqueta)` llama a una función incorporada que devuelve la longitud del texto. Los paréntesis rodean su argumento, es decir, el dato entregado. Como etiqueta no tiene comillas, Len recibe el valor de esa variable, no la palabra etiqueta. Un espacio dentro de un texto también cuenta.
- `&` concatena (une) texto. En `"Caracteres: " & CStr(caracteres)`, `CStr()` convierte el número en texto y luego & lo une a la etiqueta. El espacio antes de cerrar las comillas hace que el número no quede pegado. `MsgBox` muestra la expresión como en el capítulo 01, sin paréntesis exteriores porque no usamos su retorno.

### ¿Por qué?

Una función reutilizable nos permite calcular sin tener que repetir su lógica cada vez; una variable con nombre deja claro qué significa cada dato.

### ¿Para qué?

Para preparar etiquetas y reconocer valores de entrada y salida antes de trabajar con registros de hojas.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Dato de texto → Función Len → Cantidad → Mensaje](../assets/mapa-02.svg)

</details>

### ¿Cómo?

Abre LaboratorioVBA.xlsm y el módulo del capítulo 01. Agrega Option Explicit en la primera línea si aún no existe. Conserva Saludo y agrega el nuevo procedimiento debajo de su End Sub. Si el módulo ya contiene otro Option Explicit, no lo dupliques.

El proceso tiene tres pasos: declara los dos nombres; asigna Actas a etiqueta y usa Len para calcular los caracteres; muestra una frase con el número convertido a texto.

~~~vb
Option Explicit

Sub ContarEtiqueta()
    Dim etiqueta As String
    Dim caracteres As Long
    etiqueta = "Actas"
    caracteres = Len(etiqueta)
    MsgBox "Caracteres: " & CStr(caracteres)
End Sub
~~~

<details>
<summary>Abre después de registrar tu predicción</summary>

El bloque muestra un módulo mínimo; si mantienes Saludo, también irá debajo de Option Explicit, pero fuera de ContarEtiqueta. No anides un Sub dentro de otro. Coloca el cursor en ContarEtiqueta y ejecuta desde el editor. Debe aparecer `Caracteres: 5`. Prueba con `"Actas 2027"`: predice el resultado contando el espacio y los cuatro números escritos como texto. Debe mostrar 10.

</details>

Para reconocer un error, cambia solo `caracteres` por `caracteresX` en MsgBox. Cuando ejecutes, el editor señalará un nombre no declarado porque Option Explicit está activo. Restaura el nombre correcto y vuelve a ejecutar. Si sale 10 en vez de 5 porque dejaste el segundo texto, el programa está funcionando: verifica qué datos le diste.

### ¿Cuándo usarlo?

Cuando necesites medir una etiqueta, comprobar un dato de texto o usar su longitud en una futura decisión. La longitud no indica todavía si el contenido es válido: esa regla se aprenderá en capítulos posteriores.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Mide longitud de «Libro». | Muestra longitud del texto literal declarado en un mensaje con etiqueta. |
| Intermedio | Guarda «AB 42» como String y muestra longitud con etiqueta; cambia a cadena vacía y predice. | La longitud refleja el espacio interno y la cadena vacía al volver a medir. |
| Difícil | Para «  Ana  » usa Len y distingue longitud con espacios de longitud sin espacios; entrega resultados con etiqueta sin alterar hoja. | Compara cadenas con y sin espacios, documenta su longitud y no altera hojas. |

[Pistas progresivas](../practicas/02-pistas.md) · [Rectifica tus resultados](../practicas/02-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Dim declara nombre, As tipo. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Práctica

Crea un procedimiento llamado ContarCodigo. Declara un texto y una longitud. Usa el valor `AB 42`, cuenta a mano y muestra el resultado con un mensaje propio. Luego asigna el texto vacío (dos comillas seguidas) y comprueba la diferencia.

- [Pistas](../practicas/02-pistas.md)
- [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en el entorno indicado pendiente. Los resultados mostrados son esperados, no mediciones.

Fuentes: [Dim](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/dim-statement) · [Len](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/len-function) · [Option Explicit](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/option-explicit-statement) · [Conversiones de tipo](https://learn.microsoft.com/en-us/office/vba/language/concepts/getting-started/type-conversion-functions). Se consultó el [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Capítulo 01](01-crea-una-macro-de-practica-segura.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 03](03-celdas-rangos-y-nombres.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Predice Len de "A B", "" y " AB "; registra las tres longitudes.
- **7 días:** resuelve la recuperación de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1), indicando qué parte aplica a String, Long, Len y asignación.
- **30 días:** completa la transferencia de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 03](03-celdas-rangos-y-nombres.md) cuando hayas terminado las prácticas.
