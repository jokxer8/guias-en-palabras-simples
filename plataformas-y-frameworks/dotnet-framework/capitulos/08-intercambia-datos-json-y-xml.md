# 08 · Intercambia datos JSON y XML

[← Capítulo 07](07-gestiona-ajustes-expresiones-regulares-y-cache.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Gestiona dependencias con NuGet

Una aplicación de compras y otra de reportes necesitan compartir la misma ficha: nombre de un material y cantidad. Aprenderás a transformar un objeto de C# en JSON y XML, y a recuperar sus valores desde ambos formatos.

## Las piezas que vas a usar

- Serializar es convertir el objeto en texto o bytes; deserializar reconstruye sus datos en un objeto. JSON organiza pares de nombre y valor con llaves, comillas, dos puntos y comas. XML usa etiquetas de apertura y cierre, por ejemplo `<Nombre>Papel</Nombre>`.
- Una propiedad pública get; set; permite consultar y asignar su valor. Declara una clase pública para que XmlSerializer pueda acceder a ella. Tiene constructor público sin parámetros implícito.
- [DataContract] y [DataMember] son anotaciones (atributos entre corchetes), que describen qué clase y propiedades intercambia DataContractJsonSerializer. Son independientes de las etiquetas XML que crea XmlSerializer.
- typeof(Ficha) entrega el tipo Ficha a la biblioteca. La memoria que representa MemoryStream funciona como un flujo de bytes: Position = 0 vuelve al comienzo después de escribir. ReadObject reconstruye un objeto (como object); (Ficha) lo convierte explícitamente al tipo esperado. En XML Serialize y Deserialize realizan pasos similares.
- Encoding.UTF8.GetString convierte los bytes en texto legible. No dependas del orden de propiedades o espacios del texto generado; compara los valores recuperados.
- XmlReaderSettings con DtdProcessing.Prohibit y XmlResolver = null evita procesar DTD o resolver recursos externos. En este ejemplo solo se leen bytes propios, recién creados, no archivos externos. XmlReader.Create construye un lector con esas opciones.

### ¿Por qué?

Los formatos de intercambio desacoplan la representación de una clase en memoria de la que se guarda o transporta.

### ¿Para qué?

Para comprobar que una ficha conserva sus valores en una ida y vuelta JSON y XML con bibliotecas incluidas en .NET Framework 4.8.

### ¿Cómo?

Crea un proyecto de consola .NET Framework 4.8 y agrega referencias existentes a System.Runtime.Serialization y System.Xml. No instales paquetes. En Program.cs:

~~~csharp
using System;
using System.IO;
using System.Runtime.Serialization;
using System.Runtime.Serialization.Json;
using System.Text;
using System.Xml;
using System.Xml.Serialization;

[DataContract]
public class Ficha
{
    [DataMember]
    public string Nombre { get; set; }

    [DataMember]
    public int Cantidad { get; set; }
}

class Program
{
    static void Main()
    {
        var original = new Ficha { Nombre = "Papel", Cantidad = 4 };
        var json = new DataContractJsonSerializer(typeof(Ficha));
        var xml = new XmlSerializer(typeof(Ficha));

        using (var flujo = new MemoryStream())
        {
            json.WriteObject(flujo, original);
            Console.WriteLine(Encoding.UTF8.GetString(flujo.ToArray()));
            flujo.Position = 0;
            var copia = (Ficha)json.ReadObject(flujo);
            Console.WriteLine(copia.Nombre);
            Console.WriteLine(copia.Cantidad);
        }

        using (var flujo = new MemoryStream())
        {
            xml.Serialize(flujo, original);
            flujo.Position = 0;
            var opciones = new XmlReaderSettings
            {
                DtdProcessing = DtdProcessing.Prohibit,
                XmlResolver = null
            };
            using (var lector = XmlReader.Create(flujo, opciones))
            {
                var copia = (Ficha)xml.Deserialize(lector);
                Console.WriteLine(copia.Nombre);
                Console.WriteLine(copia.Cantidad);
            }
        }
    }
}
~~~

Esperamos una línea JSON con los dos valores, seguida de Papel, 4, Papel y 4. Un JSON posible contiene `{"Cantidad":4,"Nombre":"Papel"}`. XML contiene etiquetas Nombre y Cantidad; también puede incluir declaración y espacios de nombres. No compares los textos completos: verifica sus valores. Si necesitas observar XML, muestra Encoding.UTF8.GetString(flujo.ToArray()) justo después de xml.Serialize, antes de leer. Si aparece error de lectura al omitir Position = 0, la posición quedó al final del flujo; restablécela. Si las clases no son públicas, revisa accesibilidad. No deserialices contenido desconocido ni supongas que un resultado correcto valida toda entrada.

![Objeto original → JSON o XML → Objeto recuperado](../assets/mapa-08.svg)

### ¿Cuándo usarlo?

Cuando necesitas interoperar con un sistema que exige uno de estos formatos. DataContractJsonSerializer y XmlSerializer son alternativas disponibles sin nuevos paquetes en el Framework clásico; no se afirma que sean las únicas ni que exista equivalencia exacta entre todos los formatos.

### Práctica

En el mismo programa ficticio agrega una propiedad pública Unidad a Ficha y su atributo DataMember. Crea una ficha Marcadores de cantidad 3 y unidad caja. Imprime los tres valores recuperados de ambas copias. Explica qué pasa con Unidad en JSON cuando omites su DataMember, pero mantienes la propiedad pública.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Las salidas son esperadas.

Fuentes: [DataContractJsonSerializer](https://learn.microsoft.com/en-us/dotnet/framework/wcf/feature-details/how-to-serialize-and-deserialize-json-data) · [Serialización XML](https://learn.microsoft.com/en-us/dotnet/standard/serialization/introducing-xml-serialization).

[← Capítulo 07](07-gestiona-ajustes-expresiones-regulares-y-cache.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Gestiona dependencias con NuGet
