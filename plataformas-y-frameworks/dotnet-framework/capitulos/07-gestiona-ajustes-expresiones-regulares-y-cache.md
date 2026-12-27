# 07 · Gestiona ajustes, expresiones regulares y caché

[← Capítulo 06](06-lee-archivos-rutas-y-zip.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-intercambia-datos-json-y-xml.md)

Una aplicación de inventario necesita reconocer códigos de material. El código aceptado empieza con dos letras mayúsculas y termina con tres cifras. El programa guarda la regla en la configuración, comprueba un código y conserva el resultado válido por un tiempo breve en memoria.

## Las piezas que vas a usar

- Un ajuste es un valor que se puede modificar sin cambiar la lógica del programa. El archivo App.config contiene XML: los elementos entre `<` y `>` delimitan etiquetas, la barra / cierra una etiqueta; los atributos guardan valores entre comillas. La clave patron identifica el valor de la regla.
- ConfigurationManager.AppSettings["patron"] obtiene el texto asociado a la clave entre corchetes. Si no existe devuelve null (ausencia de valor); string.IsNullOrWhiteSpace comprueba ausencia, vacío o solo espacios.
- Una expresión regular describe un patrón de texto. En `^[A-Z]{2}[0-9]{3}# 07 · Gestiona ajustes, expresiones regulares y caché

[← Capítulo 06](06-lee-archivos-rutas-y-zip.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-intercambia-datos-json-y-xml.md)

Una aplicación de inventario necesita reconocer códigos de material. El código aceptado empieza con dos letras mayúsculas y termina con tres cifras. El programa guarda la regla en la configuración, comprueba un código y conserva el resultado válido por un tiempo breve en memoria.

## Las piezas que vas a usar

- Un ajuste es un valor que se puede modificar sin cambiar la lógica del programa. El archivo App.config contiene XML: los elementos entre `<` y `>` delimitan etiquetas, la barra / cierra una etiqueta; los atributos guardan valores entre comillas. La clave patron identifica el valor de la regla.
- ConfigurationManager.AppSettings["patron"] obtiene el texto asociado a la clave entre corchetes. Si no existe devuelve null (ausencia de valor); string.IsNullOrWhiteSpace comprueba ausencia, vacío o solo espacios.
- Una expresión regular describe un patrón de texto. , `^` y `# 07 · Gestiona ajustes, expresiones regulares y caché

[← Capítulo 06](06-lee-archivos-rutas-y-zip.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-intercambia-datos-json-y-xml.md)

Una aplicación de inventario necesita reconocer códigos de material. El código aceptado empieza con dos letras mayúsculas y termina con tres cifras. El programa guarda la regla en la configuración, comprueba un código y conserva el resultado válido por un tiempo breve en memoria.

## Las piezas que vas a usar

- Un ajuste es un valor que se puede modificar sin cambiar la lógica del programa. El archivo App.config contiene XML: los elementos entre `<` y `>` delimitan etiquetas, la barra / cierra una etiqueta; los atributos guardan valores entre comillas. La clave patron identifica el valor de la regla.
- ConfigurationManager.AppSettings["patron"] obtiene el texto asociado a la clave entre corchetes. Si no existe devuelve null (ausencia de valor); string.IsNullOrWhiteSpace comprueba ausencia, vacío o solo espacios.
- Una expresión regular describe un patrón de texto.  delimitan el comienzo y fin (el último admite una posición antes de un salto final); los corchetes definen un conjunto, el guion un intervalo, y las llaves fijan una cantidad. Para que el último salto tampoco sea válido usaremos las anclas absolutas de .NET: `\A` y `\z`. La barra invertida indica una secuencia especial. En XML se escribe literalmente.
- Regex.IsMatch recibe texto, patrón, opciones y tiempo máximo. RegexOptions.None significa no pedir opciones adicionales; TimeSpan.FromSeconds(1) construye un intervalo de un segundo. Si la regla tiene sintaxis inválida, se produce una excepción; si tarda demasiado también. try agrupa una operación que puede fallar y catch permite informar el error.
- La caché guarda una copia temporal: MemoryCache.Set recibe una clave, un valor no nulo y un vencimiento. DateTimeOffset.UtcNow.AddMinutes(2) calcula una fecha dos minutos hacia adelante. Get recupera el valor o null; Remove retira la entrada. No confundas caché con almacenamiento permanente.
- if decide según una condición, ! invierte un booleano; return termina Main si falta una regla. En using (var cache = ...) el objeto creado se libera al terminar ese bloque.

### ¿Por qué?

Separar configuración de lógica facilita cambiar reglas. La caché evita repetir trabajo, pero un dato en caché puede caducar o desaparecer antes del vencimiento.

### ¿Para qué?

Para distinguir una regla configurable, una validación y el almacenamiento temporal de un resultado, sin ocultar los fallos.

### ¿Cómo?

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

### ¿Cuándo usarlo?

Cuando una aplicación de escritorio necesita una regla sencilla, propia y configurable. Si el valor es permanente o contiene secretos, una caché no sustituye la fuente de datos ni un almacén seguro.

### Práctica

Un taller necesita códigos de una letra seguida de cuatro dígitos. Cambia solo la regla de la copia de App.config y ensaya C1234, CC1234 y c1234. Predice cuáles entran en caché y comprueba que una entrada retirada no se recupera. Registra los resultados esperados o ejecutados, según tu entorno.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Las salidas son esperadas.

Fuentes: [AppSettings](https://learn.microsoft.com/en-us/dotnet/api/system.configuration.configurationmanager.appsettings?view=netframework-4.8) · [Regex.IsMatch](https://learn.microsoft.com/en-us/dotnet/api/system.text.regularexpressions.regex.ismatch?view=netframework-4.8) · [MemoryCache.Set](https://learn.microsoft.com/en-us/dotnet/api/system.runtime.caching.memorycache.set?view=netframework-4.8).

[← Capítulo 06](06-lee-archivos-rutas-y-zip.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-intercambia-datos-json-y-xml.md)
