# Plan Maestro · .NET Framework desde cero

[← Portada](README.md) · [Capítulos](capitulos/README.md) · [Catálogo](../../README.md)

**19 publicados · 0 pendientes.** No necesitas conocimientos previos: cada término se presenta antes del primer ejemplo. Reconocer, ejecutar y mantener una aplicación de Windows con .NET Framework, sin confundirla con .NET moderno.

| Capítulo | Tema | Comprueba que puedes… | Índice de referencia | Estado |
|---:|---|---|---|---|
| 01 | [Distingue el lenguaje, la biblioteca y el CLR](capitulos/01-distingue-lenguaje-biblioteca-y-clr.md) | Distinguir C#, CLR y biblioteca de clases; elegir el destino correcto. | 1, 24, 37, 58 | Publicado |
| 02 | [Crea y ejecuta un proyecto C# Framework](capitulos/02-crea-y-ejecuta-un-proyecto-framework.md) | Compilar, ver una salida y distinguir error de compilación de error en ejecución. | 1, 37, 48, 52 | Publicado |
| 03 | [Trabaja con texto, fechas y cultura](capitulos/03-trabaja-con-texto-fechas-y-cultura.md) | Predecir tratamiento de texto y fecha con cultura explícita. | 2, 3, 29 | Publicado |
| 04 | [Organiza datos con colecciones, tipos y LINQ](capitulos/04-organiza-datos-con-colecciones-tipos-y-linq.md) | Consultar y recorrer una colección ficticia. | 4–6, 8, 9, 12 | Publicado |
| 05 | [Entiende la memoria, GC y JIT](capitulos/05-entiende-memoria-gc-y-jit.md) | Explicar qué conserva una referencia y cuándo interviene GC. | 7, 36, 45, 46 | Publicado |
| 06 | [Lee archivos, rutas y ZIP](capitulos/06-lee-archivos-rutas-y-zip.md) | Leer y escribir una copia de práctica, sin afectar originales. | 16–19 | Publicado |
| 07 | [Gestiona ajustes, expresiones regulares y caché](capitulos/07-gestiona-ajustes-expresiones-regulares-y-cache.md) | Validar ajustes y reconocer patrones sin ocultar fallos. | 14, 15, 22 | Publicado |
| 08 | [Intercambia datos JSON y XML](capitulos/08-intercambia-datos-json-y-xml.md) | Recuperar una estructura de datos de ejemplo. | 32–34 | Publicado |
| 09 | [Gestiona dependencias con NuGet](capitulos/09-gestiona-dependencias-con-nuget.md) | Identificar versión y procedencia de un paquete. | 28 | Publicado |
| 10 | [Consulta datos con ADO.NET parametrizado](capitulos/10-consulta-datos-con-ado-net-parametrizado.md) | Consultar una base desechable mediante parámetros. | 25 | Publicado |
| 11 | [Separa dependencias y diseño](capitulos/11-separa-dependencias-y-diseno.md) | Sustituir una dependencia de práctica sin alterar la regla. | 26 | Publicado |
| 12 | [Diagnostica errores y prueba reglas](capitulos/12-diagnostica-errores-y-prueba-reglas.md) | Identificar un error y presentar el resultado de una prueba. | 13 (histórico), 47, 48, 51, 52 | Publicado |
| 13 | [Coordina tareas, hilos y progreso](capitulos/13-coordina-tareas-hilos-y-progreso.md) | Mostrar progreso sin bloquear una interfaz de práctica. | 31, 38–44 | Publicado |
| 14 | [Usa HTTP y administra recursos](capitulos/14-usa-http-y-administra-recursos.md) | Leer una respuesta HTTP de prueba gestionando recursos. | 30, 53–57 (correo, servidores y puertos como panorama) | Publicado |
| 15 | [Protege datos y gestiona secretos](capitulos/15-protege-datos-y-gestiona-secretos.md) | Distinguir un hash moderno de una contraseña y de SHA-1 histórico. | 49, 50 (SHA-1 histórico) | Publicado |
| 16 | [Conoce interoperabilidad y extensibilidad](capitulos/16-conoce-interoperabilidad-y-extensibilidad.md) | Explicar compatibilidad y límites de una API exclusiva de Windows. | 10, 11, 20, 21, 23, 27, 35 (panorama) | Publicado |
| 17 | [Prácticas fáciles](capitulos/17-practicas-faciles.md) | Resolver casos de biblioteca, diagnóstico y tipos con pistas separadas. | Síntesis 1–3 | Publicado |
| 18 | [Prácticas intermedias](capitulos/18-practicas-intermedias.md) | Combinar datos, dependencias y archivos con evidencia. | Síntesis 4–12 | Publicado |
| 19 | [Prácticas avanzadas](capitulos/19-practicas-avanzadas.md) | Entregar aplicación local con pruebas, documentación, errores y trazabilidad. | Síntesis 13–16 | Publicado |

El recorrido se inspira en el [índice público de GoalKicker](https://goalkicker.com/DotNETFrameworkBook/), con temas reorganizados por prerrequisitos y ejemplos propios. Se consulta la [documentación oficial](https://learn.microsoft.com/en-us/dotnet/framework/get-started/overview) por capítulo; los apartados históricos se marcan como panorama y no se enseñan como recomendaciones actuales. Las tres prácticas finales tendrán enunciados, pistas y soluciones en archivos separados. Las pendientes indican el orden del aprendizaje, no una fecha. La validación documental es distinta de la ejecución.


## Recorrido acumulativo 3.2

[Preparación inicial: lectura o laboratorio](PREPARA-TU-ENTORNO.md)

Consulta la [matriz de conocimientos](MATRIZ-DE-CONOCIMIENTOS.csv) para identificar conceptos centrales, requisitos y evaluación prevista.

- Capítulos 01–04 → [evaluación del módulo 1](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) → [recuperación](practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1).
- Capítulos 05–08 → [evaluación del módulo 2](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) → [recuperación](practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-2).

- Capítulos 09–12 → [evaluación del módulo 3](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3) → [recuperación](practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-3).
- Capítulos 13–16 → [evaluación del módulo 4](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4) → [recuperación](practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-4).

Las pruebas se registran con entorno y resultados; si faltan herramientas, conserva la predicción documental y marca la ejecución pendiente.

**Estándar vigente 3.2:** consulta la [puerta de publicación](../../docs/educacion/ESTANDAR-EDITORIAL.md) y la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Practica con casos discriminantes y ayuda gradual; los repasos de módulo comienzan al completarlo. La publicación, ejecución técnica y competencia individual se registran por separado. No cambia el número ni la secuencia de capítulos.
