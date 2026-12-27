# 08 · Intercambia datos JSON y XML

[← Capítulo 07](07-gestiona-ajustes-expresiones-regulares-y-cache.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Gestiona dependencias con NuGet

Una aplicación de compras y otra de reportes necesitan compartir la misma ficha: nombre de un material y cantidad. Aprenderás a transformar un objeto de C# en JSON y XML, y a recuperar sus valores desde ambos formatos.


### Antes de continuar

**Requisitos:** Proyecto aislado en Windows con .NET Framework 4.8, referencias de desarrollo y el editor indicado en 01–02; un SDK .NET moderno no sustituye esta prueba.

**Recupera sin mirar:** Recuerda clase, propiedad y archivo temporal; distingue texto de objeto. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** Serializar escribe representación; deserializar reconstruye objeto; DataMember selecciona campos.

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

## Del ejemplo a una hipótesis

**Predice primero:** Predice qué propiedades se conservan al escribir y leer una ficha con JSON/XML. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


</details>

### ¿Cuándo usarlo?

Cuando necesitas interoperar con un sistema que exige uno de estos formatos. DataContractJsonSerializer y XmlSerializer son alternativas disponibles sin nuevos paquetes en el Framework clásico; no se afirma que sean las únicas ni que exista equivalencia exacta entre todos los formatos.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Serializa ficha con nombre «Papel» y cantidad 8, reabre ambas copias JSON/XML y coteja campos.

**Aceptación:** Coteja nombre y cantidad recuperados desde JSON y XML en carpetas ficticias; registra si se ejecutó.

#### 2 · Intermedia — transferencia

En el mismo programa ficticio agrega una propiedad pública Unidad a Ficha y su atributo DataMember. Crea una ficha Marcadores de cantidad 3 y unidad caja. Imprime los tres valores recuperados de ambas copias. Explica qué pasa con Unidad en JSON cuando omites su DataMember, pero mantienes la propiedad pública.

**Aceptación:** Entrega dos copias y los tres valores recuperados; compara efecto de omitir DataMember sin quitar propiedad pública.

#### 3 · Difícil — creación y diagnóstico

Agrega propiedad Unidad y otra ficha con 0, serializa en carpeta única y prueba quitar DataMember de Unidad solo en copia de código.

**Incidencia sin causa revelada:** Una propiedad desaparece en JSON. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Coteja propiedad agregada y cantidad cero; compara ambos formatos con y sin atributo, respaldando diagnóstico de campo ausente en JSON.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Ficha con Nombre=Tiza, Cantidad=0, Unidad=bolsa (las tres propiedades públicas con DataMember): predice qué miembros recupera JSON y XML, y qué faltaría en JSON al omitir DataMember de Unidad. Explica por qué verificar archivo y verificar sus campos son dos pruebas.
- **7 días:** Ficha ficticia Nombre=Mapa, Cantidad=4 y Unidad="pieza". Declara las tres propiedades públicas y solo Nombre y Cantidad con DataMember; dibuja cuáles miembros viajan en JSON y cuáles en XML.
- **30 días:** El archivo JSON existe pero Unidad no vuelve porque no estaba declarada para serialización. Distingue presencia de archivo de recuperación de cada miembro; revisa atributo y prueba relectura.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-08).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2) desde esa fecha. No empiezan al leer una lección previa.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Las salidas son esperadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [DataContractJsonSerializer](https://learn.microsoft.com/en-us/dotnet/framework/wcf/feature-details/how-to-serialize-and-deserialize-json-data) · [Serialización XML](https://learn.microsoft.com/en-us/dotnet/standard/serialization/introducing-xml-serialization).

[← Capítulo 07](07-gestiona-ajustes-expresiones-regulares-y-cache.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Gestiona dependencias con NuGet

## Antes de continuar: evaluación del módulo 2

Acabas de practicar DataContract, DataMember, serialización JSON/XML. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](08-intercambia-datos-json-y-xml.md) y repite la [recuperación del módulo](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2).
