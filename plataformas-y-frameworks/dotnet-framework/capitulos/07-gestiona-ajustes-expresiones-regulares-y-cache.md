# 07 · Gestiona ajustes, expresiones regulares y caché

[← Capítulo 06](06-lee-archivos-rutas-y-zip.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-intercambia-datos-json-y-xml.md)

Una aplicación de inventario necesita reconocer códigos de material. El código aceptado empieza con dos letras mayúsculas y termina con tres cifras. El programa guarda la regla en la configuración, comprueba un código y conserva el resultado válido por un tiempo breve en memoria.


### Antes de continuar

**Requisitos:** Proyecto aislado en Windows con .NET Framework 4.8, referencias de desarrollo y el editor indicado en 01–02; un SDK .NET moderno no sustituye esta prueba.

**Recupera sin mirar:** Recuerda tipos, colecciones y uso de archivos de práctica. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Las anclas cubren toda entrada, cuantificador indica cantidad; la caché es temporal.

## Las piezas que vas a usar

- Un ajuste es un valor que se puede modificar sin cambiar la lógica del programa. El archivo App.config contiene XML: los elementos entre `<` y `>` delimitan etiquetas, la barra / cierra una etiqueta; los atributos guardan valores entre comillas. La clave patron identifica el valor de la regla.
- ConfigurationManager.AppSettings["patron"] obtiene el texto asociado a la clave entre corchetes. Si no existe devuelve null (ausencia de valor); string.IsNullOrWhiteSpace comprueba ausencia, vacío o solo espacios.
- Una expresión regular describe un patrón de texto. En `^[A-Z]{2}[0-9]{3}$`, `^` y `$` señalan el inicio y el final (el último también admite una posición antes de un salto final). Los corchetes definen un conjunto, el guion un intervalo, y las llaves fijan una cantidad. Para que el último salto tampoco sea válido usaremos las anclas absolutas de .NET: `\A` y `\z`. La barra invertida indica una secuencia especial. En XML se escribe literalmente.
- Regex.IsMatch recibe texto, patrón, opciones y tiempo máximo. RegexOptions.None significa no pedir opciones adicionales; TimeSpan.FromSeconds(1) construye un intervalo de un segundo. Si la regla tiene sintaxis inválida, se produce una excepción; si tarda demasiado también. try agrupa una operación que puede fallar y catch permite informar el error.
- La caché guarda una copia temporal: MemoryCache.Set recibe una clave, un valor no nulo y un vencimiento. DateTimeOffset.UtcNow.AddMinutes(2) calcula una fecha dos minutos hacia adelante. Get recupera el valor o null; Remove retira la entrada. No confundas caché con almacenamiento permanente.
- if decide según una condición, ! invierte un booleano; return termina Main si falta una regla. En using (var cache = ...) el objeto creado se libera al terminar ese bloque.

### ¿Por qué?

Separar configuración de lógica facilita cambiar reglas. La caché evita repetir trabajo, pero un dato en caché puede caducar o desaparecer antes del vencimiento.

### ¿Para qué?

Para distinguir una regla configurable, una validación y el almacenamiento temporal de un resultado, sin ocultar los fallos.

## Del ejemplo a una hipótesis

**Predice primero:** Predice qué códigos pasan una regla de formato y qué ocurre si retiras una entrada de caché. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


En un proyecto nuevo de consola .NET Framework 4.8, agrega referencias existentes a System.Configuration y System.Runtime.Caching. No descargues dependencias. En App.config sustituye el contenido del proyecto de práctica por:

~~~xml
<?xml version="1.0" encoding="utf-8" ?>
<configuration>
  <appSettings>
    <add key="patron" value="\A[A-Z]{2}[0-9]{3}\z" />
  </appSettings>
</configuration>
~~~

La primera línea declara versión de XML y codificación UTF-8. Visual Studio copia la configuración con el nombre del ejecutable más .config. Si tu proyecto contiene otras opciones de inicio, conserva sus elementos y añade appSettings bajo configuration; no dupliques ninguno. En Program.cs escribe:

~~~csharp
using System;
using System.Configuration;
using System.Runtime.Caching;
using System.Text.RegularExpressions;

class Program
{
    static void Main()
    {
        try
        {
            string patron = ConfigurationManager.AppSettings["patron"];
            if (string.IsNullOrWhiteSpace(patron))
            {
                Console.WriteLine("Falta la regla");
                return;
            }

            string codigo = "AB123";
            bool valido = Regex.IsMatch(codigo, patron,
                RegexOptions.None, TimeSpan.FromSeconds(1));
            Console.WriteLine(valido);
            using (var cache = new MemoryCache("practica"))
            {
                if (valido)
                    cache.Set(codigo, "Aceptado",
                        DateTimeOffset.UtcNow.AddMinutes(2));
                Console.WriteLine(cache.Get(codigo) != null);
                cache.Remove(codigo);
                Console.WriteLine(cache.Get(codigo) == null);
            }
        }
        catch (RegexMatchTimeoutException)
        {
            Console.WriteLine("La validación tardó demasiado");
        }
        catch (ArgumentException)
        {
            Console.WriteLine("Regla incorrecta");
        }
        catch (ConfigurationErrorsException)
        {
            Console.WriteLine("Configuración incorrecta");
        }
    }
}
~~~

Antes de ejecutar predice las tres líneas. Esperamos True, True, True en una ejecución inmediata. Con "A123" esperamos False, False, True. No es necesario esperar dos minutos para comprobar Remove. Una configuración XML mal formada podría fallar al leer AppSettings: revisa el archivo de práctica y no uses reglas dudosas. No guardes contraseñas en este archivo. El límite de tiempo no convierte cualquier patrón en una regla apropiada para producción.

![Configuración → Valida el patrón → Caché temporal](../assets/mapa-07.svg)


</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cuando una aplicación de escritorio necesita una regla sencilla, propia y configurable. Si el valor es permanente o contiene secretos, una caché no sustituye la fuente de datos ni un almacén seguro.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Cambia regla de copia a exactamente dos letras mayúsculas; prueba AB, A, ab.

**Aceptación:** Comprueba las tres cadenas con regla anclada y conserva patrón de configuración de prueba.

#### 2 · Intermedia — transferencia

Un taller necesita códigos de una letra seguida de cuatro dígitos. Cambia solo la regla de la copia de App.config y ensaya C1234, CC1234 y c1234. Predice cuáles entran en caché y comprueba que una entrada retirada no se recupera. Registra los resultados esperados o ejecutados, según tu entorno.

**Aceptación:** Registra resultados de validación, presencia y retirada de caché de cada entrada; anota si se compiló o solo predijo.

#### 3 · Difícil — creación y diagnóstico

Configura códigos de tres dígitos y valida 123,12,A12; guarda solo válidos en caché, retira uno y distingue ausencia.

**Incidencia sin causa revelada:** Código válido no se recupera. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Comprueba patrón, caché y retirada con tres casos; distingue entrada inválida de clave ausente, y almacenamiento temporal de persistencia.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Predice patrón ASCII exactamente 2 dígitos para "07","7","A7"; guarda solo válido en caché y predice ausencia al retirarlo.
- **7 días:** resuelve la recuperación de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2), indicando qué parte aplica a App.config, Regex y caché.
- **30 días:** completa la transferencia de [módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Las salidas son esperadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [AppSettings](https://learn.microsoft.com/en-us/dotnet/api/system.configuration.configurationmanager.appsettings?view=netframework-4.8) · [Regex.IsMatch](https://learn.microsoft.com/en-us/dotnet/api/system.text.regularexpressions.regex.ismatch?view=netframework-4.8) · [MemoryCache.Set](https://learn.microsoft.com/en-us/dotnet/api/system.runtime.caching.memorycache.set?view=netframework-4.8).

[← Capítulo 06](06-lee-archivos-rutas-y-zip.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-intercambia-datos-json-y-xml.md)

**Siguiente:** [Siguiente · capítulo 08](08-intercambia-datos-json-y-xml.md) cuando hayas terminado las prácticas.
