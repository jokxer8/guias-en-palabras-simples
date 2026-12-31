# 15 · Protege datos y gestiona secretos

[← Capítulo 14](14-usa-http-y-administra-recursos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 16 →](16-conoce-interoperabilidad-y-extensibilidad.md)

Recibes una copia de un informe. Antes de abrirla quieres saber si conserva exactamente los mismos bytes, pero también debes proteger la contraseña del servicio. Son problemas diferentes: una huella no es una caja fuerte.

### Antes de continuar

**Requisitos:** 06 (archivos), 09 (dependencias) y 12 (pruebas). No se usan contraseñas reales ni archivos personales.

**Recupera sin mirar:** Qué distingue una copia de un original en el capítulo 06?

## Las piezas que vas a usar

- Un byte es una unidad de datos. UTF-8 es una forma de convertir texto a bytes. Dos textos visualmente iguales pueden tener bytes distintos por saltos de línea o codificación.
- Un hash produce una huella de longitud fija; SHA-256 entrega 32 bytes. Comparar con una referencia confiable detecta cambios accidentales, pero no autentica por sí solo un remitente: quien sustituye archivo y huella puede cambiar ambos. SHA-1 es histórico y vulnerable a colisiones; no se recomienda para seguridad.
- Cifrar protege confidencialidad con una clave; no confundir con hash. Para contraseñas de usuarios utiliza un mecanismo de verificación especializado, lento y con sal aleatoria e individual (valor público adicional). PBKDF2 con HMAC-SHA256 es un ejemplo de derivación, no basta SHA-256 directo. Usa bibliotecas y parámetros revisados; no diseñes criptografía propia ni implementes autenticación en este ejercicio.
- Una credencial de servicio debe conservarse recuperable únicamente para su uso autorizado, fuera del código, logs y repositorios. DPAPI (ProtectedData) es una opción de Windows vinculada a un ámbito de protección; su recuperación y permisos deben comprobarse. No guardes una clave junto a datos cifrados.
- En C#, `SHA256.Create()` crea el recurso criptográfico, `ComputeHash` calcula bytes, `Encoding.UTF8.GetBytes` convierte texto, `BitConverter.ToString` forma texto hexadecimal (dos caracteres por byte separados por guiones) y `.Replace("-", "")` retira guiones, sin cambiar los bytes. `using` excluye el recurso de uso al acabar el bloque. Puedes leer el siguiente fragmento sin ejecutar.

## Del ejemplo a una hipótesis

**Predice primero:** Dos informes tienen «a» y «a» seguido de un salto LF. Esperas la misma huella? Si recibes ambos desde una fuente desconocida, la coincidencia de huellas prueba quién los creó?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

Fragmento dentro de Main de un proyecto C# Framework 4.8, con las importaciones de espacio de nombres indicadas arriba del cuerpo del programa:

~~~csharp
using System;
using System.Text;
using System.Security.Cryptography;
class Programa
{
    static void Main()
    {
        using (SHA256 sha = SHA256.Create())
        {
            byte[] bytes = Encoding.UTF8.GetBytes("a");
            byte[] huella = sha.ComputeHash(bytes);
            Console.WriteLine(BitConverter.ToString(huella).Replace("-", ""));
        }
    }
}
~~~

La referencia independiente de SHA-256 para un solo byte 61 hexadecimal es `CA978112CA1BBDCAFAC231B39A23DC4DA786EFF8147C4E72B9807785AFEE48BB`. Sustituye el literal por `"a\n"` (barra inversa n representa un salto LF, no un salto del editor); cambia la huella. Probar un archivo adicional distinto evita confundir comparar huellas con comparar tamaños. Si hay discrepancia, verifica primero codificación y referencia antes de declarar corrupción. No imprimas secretos.

</details>

![Identifica la necesidad → Huella, clave o verificador → Comprueba sin revelar secretos](../assets/mapa-15.svg)

### Cuándo usarlo

Al comprobar integridad con referencia confiable. Para confidencialidad y autenticación elige mecanismos diferentes; no uses SHA-1 ni hashes rápidos para contraseñas.

### Prácticas independientes

Conserva predicción, decisión, datos y comprobación razonada; si tienes entorno autorizado, anota por separado versión, ejecución y salida. No uses producción ni mires soluciones antes de intentar.

#### 1 · Fácil — Clasifica necesidades

Tres fichas ficticias: A copia de un archivo con huella confiable; B contraseña de inicio de sesión; C credencial que el cliente debe recuperar para conectarse. Decide mecanismo, dónde conservarlo y qué no registrar.

**Aceptación:** Distingue integridad, verificación de contraseña y recuperación de secreto.

#### 2 · Intermedia — Contrasta bytes

Referencia contiene texto UTF-8 «abc» sin salto. Copia P contiene exactamente abc, Q contiene abc y LF, R contiene abd. Predice igualdad y explica una verificación sin abrir archivos personales.

**Aceptación:** Compara bytes y huellas; reconoce Q/R diferentes, no solo tamaño.

#### 3 · Difícil — Revisa una ficha de diseño

Sistema ficticio registra «credencial presente» pero un colega propone escribir el valor en log, guardar SHA-1 de contraseñas y ofrecer cifrado con clave incluida en el mismo ZIP. Escribe 3 reparaciones y una comprobación por cada una.

**Aceptación:** No usa secretos reales ni desactiva controles; propone prueba específica de no exposición, verificación y recuperación.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno y repetición aparte.

- **24 h:** ¿Coinciden bytes UTF-8 para A y A con LF?
- **7 días:** Clasifica credencial de correo recuperable y huella de un PDF con referencia confiable.
- **30 días:** Un proveedor envía el archivo y su hash por el mismo canal no autenticado. El valor coincide; ¿qué puedes afirmar?

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-15).

[Pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Verificación:** revisión documental y contraste de diseño; ejecución específica y aprendizaje observado pendientes.

Fuentes: [SHA256 Framework 4.8](https://learn.microsoft.com/en-us/dotnet/api/system.security.cryptography.sha256?view=netframework-4.8) · [CA5379](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca5379) · [ProtectedData](https://learn.microsoft.com/en-us/dotnet/api/system.security.cryptography.protecteddata?view=netframework-4.8).

[← Capítulo 14](14-usa-http-y-administra-recursos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 16 →](16-conoce-interoperabilidad-y-extensibilidad.md)
