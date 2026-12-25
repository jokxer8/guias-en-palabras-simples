# 02 · Variables y funciones sencillas

[← Capítulo 01](01-crea-una-macro-de-practica-segura.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 03](03-celdas-rangos-y-nombres.md)

**Meta:** Guardar un texto en una variable y comprobar cuántos caracteres tiene con una función incorporada.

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

![Dato de texto → Función Len → Cantidad → Mensaje](../assets/mapa-02.svg)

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

El bloque muestra un módulo mínimo; si mantienes Saludo, también irá debajo de Option Explicit, pero fuera de ContarEtiqueta. No anides un Sub dentro de otro. Coloca el cursor en ContarEtiqueta y ejecuta desde el editor. Debe aparecer `Caracteres: 5`. Prueba con `"Actas 2027"`: predice el resultado contando el espacio y los cuatro números escritos como texto. Debe mostrar 10.

Para reconocer un error, cambia solo `caracteres` por `caracteresX` en MsgBox. Cuando ejecutes, el editor señalará un nombre no declarado porque Option Explicit está activo. Restaura el nombre correcto y vuelve a ejecutar. Si sale 10 en vez de 5 porque dejaste el segundo texto, el programa está funcionando: verifica qué datos le diste.

### ¿Cuándo usarlo?

Cuando necesites medir una etiqueta, comprobar un dato de texto o usar su longitud en una futura decisión. La longitud no indica todavía si el contenido es válido: esa regla se aprenderá en capítulos posteriores.

### Práctica

Crea un procedimiento llamado ContarCodigo. Declara un texto y una longitud. Usa el valor `AB 42`, cuenta a mano y muestra el resultado con un mensaje propio. Luego asigna el texto vacío (dos comillas seguidas) y comprueba la diferencia.

- [Pistas](../practicas/02-pistas.md)
- [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en el entorno indicado pendiente. Los resultados mostrados son esperados, no mediciones.

Fuentes: [Dim](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/dim-statement) · [Len](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/len-function) · [Option Explicit](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/option-explicit-statement) · [Conversiones de tipo](https://learn.microsoft.com/en-us/office/vba/language/concepts/getting-started/type-conversion-functions). Se consultó el [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Capítulo 01](01-crea-una-macro-de-practica-segura.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 03](03-celdas-rangos-y-nombres.md)
