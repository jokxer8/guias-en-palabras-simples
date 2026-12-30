# Tercera tanda ordinaria 3.2 · 30/12/2026

[Catálogo](../../README.md) · [Plan Maestro](../../PLAN-MAESTRO.md) · [Estándar](ESTANDAR-EDITORIAL.md) · [Auditoría](AUDITORIA-PEDAGOGICA.md)

Base: [b307a646](https://github.com/jokxer8/guias-en-palabras-simples/tree/b307a646eeaa4af02664bd4d44ea5fbee5378cc4). Veinte capítulos en diez recorridos aprobados; se mantienen las rutas previas y Python 18/18. Ninguna ampliación de alcance.

## Capacidades y datos que permiten distinguir errores

| Ruta | Lo que aprenderás | Comprobación discriminante |
|---|---|---|
| [MATLAB](../../programacion/matlab/README.md) 13–14 | Leer y agrupar tablas; distinguir objetos, interfaces y extensiones. | Suma frente a recuento, cero dentro de un grupo, instancia separada y objeto cuyo resultado debe conservarse. |
| [TypeScript](../../programacion/typescript/README.md) 13–14 | Compilación y panorama web, decoradores y mixins. | Elemento inexistente, cupo cero, identidad de instancia y etiqueta que no modifica el total. |
| [Visual Basic .NET](../../programacion/visual-basic-net/README.md) 13–14 | Interfaz, eventos, hilos y progreso. | Entradas válidas e inválidas, resultado parcial y progreso no confundido con éxito. |
| [Excel VBA](../../automatizacion-de-oficina/excel-vba/README.md) 13–14 | Automatizar entre aplicaciones y consultar datos de forma local. | Recursos de propiedad distinta, parámetros, filas cero y limpieza sin cerrar recursos ajenos. |
| [MongoDB](../../bases-de-datos/mongodb/README.md) 13–14 | Autenticación, autorización, TLS y preparación de recuperación. | Permisos por recurso, certificado inválido, identidad y contenido de la copia. |
| [Oracle Database](../../bases-de-datos/oracle-database/README.md) 13–14 | Objetos, jerarquías, disparadores e índices/planes. | Niveles, umbrales y objetos por identidad; distinguir plan estimado y ejecución. |
| [.NET Framework](../../plataformas-y-frameworks/dotnet-framework/README.md) 13–14 | Tareas, hilo de interfaz, progreso y recursos HTTP. | Inicio, fallo parcial, respuesta vacía y estado de transporte diferenciado. |
| [Entity Framework 6](../../plataformas-y-frameworks/entity-framework/README.md) 13–14 | Medición, reglas y prácticas fáciles. | Carga y consultas, límite incluido, modificación por ID y cambios aún no persistidos. |
| [Angular](../../plataformas-y-frameworks/angular/README.md) 05–06 | Entradas, salidas, directivas y accesibilidad. | Dos instancias, emisor correcto, clase y atributo acordes al estado. |
| [AngularJS](../../plataformas-y-frameworks/angularjs/README.md) 05–06 | Clases, estilos, opciones, plantillas y directivas de legado. | Identidad de selección, estados y contrato de vista/modelo. |

Se añaden 60 prácticas, cuatro pistas individuales por reto, rectificaciones y 60 repasos individuales con datos concretos. Cuatro cierres acumulativos nuevos (MongoDB, Excel VBA, EF6 y AngularJS), sin cerrar prematuramente los módulos de las demás rutas. Cada cierre enlaza a la evaluación específica, rúbrica, rectificación y retorno.

## Evidencia técnica, no certificación de aprendizaje

- [MATLAB y TypeScript](../../herramientas/verificar_modelos_matlab_ts_30.py): 28 contrastes independientes sobre tablas/objetos, no ejecución MATLAB ni Octave. TypeScript: 23 procesos Node 24.24.0 desde bloques literales y variantes (15 con DOM simulado, 8 con clase y mixin), 4 modelos aritméticos. No compilación tsc, navegador real ni ejecución del decorador opcional moderno.
- [VB.NET](../../programacion/visual-basic-net/practicas/verificar_13_14.py) y [Excel VBA](../../automatizacion-de-oficina/excel-vba/practicas/verificar_13_14.py): 20 y 21 comprobaciones de diseño en Python/SQLite, incluida consulta SQL extraída literalmente; no VB.NET, WinForms, WPF, Office ni ACE.
- [MongoDB](../../bases-de-datos/mongodb/practicas/verificar_13_14.py) y [Oracle Database](../../bases-de-datos/oracle-database/practicas/verificar_13_14.py): 16 y 21 modelos independientes; no motores, herramientas de respaldo ni PL/SQL ejecutados.
- [Framework y EF6](../../herramientas/verificar_modelos_framework_30.py): 45 contrastes de modelo Python, incluidos negativos y estados parciales; no C#, proveedores, medición real de rendimiento ni ejecución EF6.
- [Angular](../../plataformas-y-frameworks/angular/verificacion/verificar_modelo_05_06.py): 17 contrastes documentales de modelo a partir de bloques literales, no tsc, Angular, DOM ni validación de accesibilidad real.
- [AngularJS](../../plataformas-y-frameworks/angularjs/verificacion/verificar_lectura_05_06.py): 54 contrastes acotados, cuatro bloques JavaScript literales con Node 24.24.0 --check y ejecución de funciones sobre registro inerte; no AngularJS real, DOM, digest ni navegador. AngularJS 1.8.3 solo mantenimiento y migración, no nuevos proyectos.

## Alcance de la revisión

386 capítulos, 26 guías, 89 evaluaciones acumulativas. Los verificadores generales y la revisión visual se realizaron antes de la integración final. 0 errores y 0 avisos estructurales; 30 pruebas unitarias; 4.688 pistas detectadas, 1.172 grupos de cuatro y 89/89 evaluaciones con cierre y rectificación directa. Dos señales de PS Vita permanecen justificadas por estudiar el capítulo 12 de seguridad antes de 01–04. Se analizaron y renderizaron 21 SVG (20 nuevos y mapa general) a 380 px, sin recortes observados; no prueba de navegador. En Excel VBA 14 se sustituyó el reto fácil que repetía los datos guiados por otro conjunto, y se comprobaron cuatro resultados adicionales en SQLite. Las rectificaciones incluyen reintentos concretos.

El aprendizaje con participantes reales permanece pendiente. Las guías son recursos de estudio: no se publican porcentajes de aprendizaje ni resultados de estudiantes. No se instalaron herramientas, se usaron dispositivos de Kelvin ni se adelantaron otras guías.

Siguiente recorrido: EF6 conserva dos prácticas finales pendientes; MongoDB y Excel VBA tienen tres capítulos pendientes cada una; MATLAB, TypeScript y VB.NET cuatro cada una. Sin cambiar secuencias, las restantes se continúan según Plan Maestro y máxima publicación condicionada de dos capítulos por guía.
