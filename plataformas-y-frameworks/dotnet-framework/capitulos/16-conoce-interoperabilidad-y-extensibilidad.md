# 16 · Conoce interoperabilidad y extensibilidad

[← Capítulo 15](15-protege-datos-y-gestiona-secretos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 17 · Prácticas fáciles

Una aplicación antigua debe exportar un aviso a texto o pedir ayuda a un componente de Windows. No conviene que cualquier nombre escrito por un usuario haga ejecutar código nuevo. Aprenderás a leer tipos y elegir una extensión conocida sin acoplar toda la aplicación.

### Antes de continuar

**Requisitos:** 01 (destino), 09 (paquetes), 11 (interfaces) y 12 (diagnóstico); panorama conceptual, sin instalar ni invocar componentes nativos.

**Recupera sin mirar:** Cómo cambias un proveedor conservando una interfaz?

## Las piezas que vas a usar

- Interoperabilidad es comunicar tecnologías distintas: COM y P/Invoke son mecanismos de Windows para componentes COM y funciones nativas respectivamente. Requieren compatibilidad real de arquitectura x86/x64, versión, firmas y permisos. WMI (inventario/administración), servicios Windows y registro son otros panoramas de APIs específicas; no vamos a modificarlos.
- Reflexión permite inspeccionar metadatos: atributos de una clase, tipos y miembros. `typeof(string)` produce un objeto Type que describe el tipo, `.Name` devuelve su nombre. No ejecuta métodos elegidos por datos externos. `GetMethods()` enumeraría métodos; su cantidad depende del tipo y entorno, no garantiza permiso ni compatibilidad. No cargar ensamblados desconocidos ni invocar por nombre recibido.
- Extensibilidad consiste en agregar una implementación de un contrato como la interfaz del capítulo 11. Una lista de opciones permitidas decide explícitamente qué implementación puede usarse. El nombre de una opción no es prueba de procedencia. Una extensión de C# (método estático con parámetro inicial `this`) ofrece una sintaxis de llamada conveniente; no altera realmente la clase ni sustituye una interfaz. Es panorama, no requisito.

## Del ejemplo a una hipótesis

**Predice primero:** En una lista de proveedores definidos, TEXTO es conocido y ARCHIVO_EXTERNO no. ¿Se debe intentar cargar una DLL para la segunda opción? ¿Qué mostrará typeof(string).Name?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

En un proyecto Framework 4.8 del capítulo 02, estas líneas dentro de Main solo leen metadatos:

~~~csharp
Console.WriteLine(typeof(string).Name);
Console.WriteLine(typeof(int).Name);
~~~

Se prevén `String` e `Int32`; cambia int por bool, se prevé Boolean. No se instancia un componente ni se escribe en el registro. En un catálogo local de extensiones, TEXTO → implementación conocida, desconocido → rechazo explícito. Ante una DLL de procedencia desconocida, no cargarla; una ficha compatible no acredita que el binario sea confiable. Si una API de Windows falla, revisa destino, arquitectura y firma en documentación antes de intentar invocarla.

</details>

![Lee metadatos sin ejecutar → Comprueba origen y destino → Selecciona contrato conocido](../assets/mapa-16.svg)

### Cuándo usarlo

Para revisar sistemas existentes, diagnosticar dependencias y ampliar un contrato aprobado. No usar reflexión como atajo para ejecutar código desconocido.

### Prácticas independientes

Conserva predicción, decisión, datos y comprobación razonada; si tienes entorno autorizado, anota por separado versión, ejecución y salida. No uses producción ni mires soluciones antes de intentar.

#### 1 · Fácil — Elige por ficha

Proyecto Framework 4.8 x64. A: componente administrado de origen aprobado, destino 4.8 x64; B: .NET 8 x64; C: componente COM x86 únicamente; D: 4.8 x64 sin procedencia comprobada. Decide candidatos antes de ejecutar.

**Aceptación:** No confunde arquitectura, confianza y destino; no declara ejecución.

#### 2 · Intermedia — Inspecciona sin invocar

Predice Name para typeof(bool), typeof(decimal) y typeof(long). Un colega quiere ejecutar todos los métodos hallados por reflexión; explica diferencia.

**Aceptación:** Identifica metadatos, tipos CLR y límite de operación.

#### 3 · Difícil — Extensión con contrato

Catálogo ficticio autorizado TEXTO devuelve aviso en texto, RESUMEN recorta según regla documentada. Entrada TEXTO, RESUMEN, ARCHIVO, cadena vacía y texto en minúsculas «texto». Política exacta distingue mayúsculas y no admite otros nombres. Diseña despacho y pruebas sin reflexión.

**Aceptación:** Solo acepta dos opciones exactas; conserva salida de rechazo y contrato de capítulo 11.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno y repetición aparte.

- **24 h:** Proyecto x64 y DLL COM x86: ¿candidata directa?
- **7 días:** Predice typeof(short).Name y describe si ejecuta lógica de instancia.
- **30 días:** Ficha de proveedor Framework 4.8 x64 sin origen verificable, y otra aprobada con destino .NET 8. ¿Cuál ejecutar?

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-16).

## Cierre del módulo 4

Demuestra espera y estado de recursos (13–14), elección de protección (15) y selección compatible (16) en la [evaluación del módulo 4](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4). Consulta capítulos y documentación; registra ayuda en [pistas](../practicas/EVALUACIONES-PISTAS.md#modulo-4) y abre [rectificación](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-4) solo después. [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo 13](13-coordina-tareas-hilos-y-progreso.md) · [Recuperación](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-4). Continúa al tramo práctico según Plan Maestro.

[Pistas](../practicas/16-pistas.md) · [Rectifica tu solución](../practicas/16-rectifica-tu-solucion.md)

**Verificación:** revisión documental y contraste de diseño; ejecución específica y aprendizaje observado pendientes.

Fuentes: [Reflexión](https://learn.microsoft.com/en-us/dotnet/framework/reflection-and-codedom/reflection) · [Interoperabilidad](https://learn.microsoft.com/en-us/dotnet/framework/interop/) · [Métodos de extensión](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/extension-methods).

[← Capítulo 15](15-protege-datos-y-gestiona-secretos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 17 · Prácticas fáciles
