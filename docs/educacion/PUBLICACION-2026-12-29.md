# Segunda tanda ordinaria 3.2 · 29/12/2026

[Catálogo](../../README.md) · [Plan Maestro](../../PLAN-MAESTRO.md) · [Estándar](ESTANDAR-EDITORIAL.md) · [Auditoría](AUDITORIA-PEDAGOGICA.md)

Punto de partida: [4688f2c2](https://github.com/jokxer8/guias-en-palabras-simples/tree/4688f2c2976c6eea1be5baa6b72f3378c06a2da5). Se preparan 20 capítulos en diez rutas autorizadas. Las ocho anteriores avanzan a 12, Angular y AngularJS llegan al 04; se conserva Python base en 18/18. No es una medición de eficacia educativa.

## Aprende, decide y comprueba

| Ruta | Nuevas capacidades | Contraprueba que distingue un error |
|---|---|---|
| [MATLAB](../../programacion/matlab/README.md) 11–12 | Estimación, integración, frecuencia y evolución de una magnitud. | Cambiar el ancho entre mediciones, comparar índice con Hz y comprobar dos tasas. |
| [TypeScript](../../programacion/typescript/README.md) 11–12 | Configuración de compilación estricta y contrato de una dependencia. | Diferenciar diagnóstico estático, salida obsoleta y contrato que no prueba comportamiento. |
| [VB.NET](../../programacion/visual-basic-net/README.md) 11–12 | Diagnóstico, conversiones y consulta parametrizada. | Cero válido frente a ausencia, rango de entrada y origen de la excepción. |
| [Excel VBA](../../automatizacion-de-oficina/excel-vba/README.md) 11–12 | Resúmenes, tablas dinámicas, gráficos y propiedades de archivos. | Suma frente a recuento, actualización del resumen y archivo ausente frente a vacío. |
| [MongoDB](../../bases-de-datos/mongodb/README.md) 11–12 | Controlador, estado de consulta, réplica y partición. | Cero, documento ausente y error; votos y límites de rango. |
| [Oracle Database](../../bases-de-datos/oracle-database/README.md) 11–12 | Cursores, lotes, excepciones y paquetes. | Conteo vacío, límite inclusivo y cardinalidad de selección; no confundir fallo con éxito parcial. |
| [.NET Framework](../../plataformas-y-frameworks/dotnet-framework/README.md) 11–12 | Separar regla y proveedor, diagnosticar excepciones y comprobar reglas. | Proveedor diferente, extremos de cajas, regla truncada y consulta parametrizada. |
| [Entity Framework 6](../../plataformas-y-frameworks/entity-framework/README.md) 11–12 | Modelo desde base, tipos complejos y compatibilidad de proveedores. | Identidad frente a zona, familia del proveedor frente a operación concreta, faltantes y sobrantes. |
| [Angular](../../plataformas-y-frameworks/angular/README.md) 03–04 | Estado, eventos, condiciones, listas e identidad. | Valor interior, acción con cero, lista vacía y selección que conserva identificador al reordenar. |
| [AngularJS](../../plataformas-y-frameworks/angularjs/README.md) 03–04 | Leer componentes, alias, instancias, directivas y cambios de estado. | Dos instancias independientes, segunda pulsación y edición de una de dos propiedades. |

60 prácticas individuales, cuatro pistas progresivas por práctica, claves y 60 repasos individuales. Ocho cierres acumulativos nuevos con acceso a rectificación, rúbrica, refuerzo y recuperación: MATLAB, TypeScript, Visual Basic .NET, Excel VBA, MongoDB, Oracle Database, .NET Framework y Angular moderno. EF6 mantiene el módulo abierto hasta 13; AngularJS hasta 06. No se exige una evaluación de contenido todavía no enseñado. Las pistas de evaluación se consultan de forma progresiva.

## Evidencias y límites

Reejecución de verificadores en Linux, Python 3.12.16 y Node 24.24.0, sin instalar herramientas ni acceder a equipos, fuentes privadas o servicios externos del autor:

- [MATLAB](../../programacion/matlab/VALIDACION-2026-12-29.md): 39 cálculos de diseño independientes y 3 contrastes negativos, no MATLAB ni Octave.
- [TypeScript](../../programacion/typescript/VALIDACION-2026-12-29.md): 6 procesos reales de bloques literales Node con transformación de tipos, original/mutante/restaurado; 2 archivos JSON analizados. No se ejecutó tsc, no se verificó emisión ni diagnóstico estático.
- [VB.NET](../../programacion/visual-basic-net/practicas/verificar_11_12.py) y [Excel VBA](../../automatizacion-de-oficina/excel-vba/practicas/verificar_11_12.py): 15 contrastes de diseño para VB (7 resultados SQL en SQLite 3.55.0 y 8 modelos), 13 para VBA (7 agregaciones modeladas y 6 estados de archivos físicos temporales). No compilador VB, ADO.NET ni Excel/macros.
- [MongoDB](../../bases-de-datos/mongodb/practicas/verificar_11_12.py) y [Oracle Database](../../bases-de-datos/oracle-database/practicas/verificar_11_12.py): 19 + 19 comprobaciones reproducibles de modelos, y análisis AST de un bloque Python literal; no ejecución de PyMongo, MongoDB ni PL/SQL.
- [Modelo .NET Framework y EF6](../../herramientas/verificar_modelos_framework_29.py): 34 contrastes de diseño en Python/SQLite en memoria y 13 de modelo Python, respectivamente. No código C#, .NET Framework, ADO.NET, EF6 ni proveedores reales.
- [Angular](../../plataformas-y-frameworks/angular/verificacion/verificar_modelo_03_04.py): 18/18 contrastes documentales de modelo sobre los bloques literales, no compilador ni ejecución Angular. [AngularJS](../../plataformas-y-frameworks/angularjs/verificacion/verificar_lectura_03_04.py): 33 contrastes acotados y cinco fragmentos JS comprobados con Node, registro inerte y constructores; no ejecución del framework ni DOM. AngularJS carece de soporte oficial desde enero 2022; solo mantenimiento y migración.
- 21 SVG (20 nuevos y mapa de biblioteca) parseados y renderizados a 380 px con Inkscape; revisión visual conjunta sin recortes observados. No es una certificación de navegador.
- Control general: 366 capítulos, 26 guías, 0 errores y 0 avisos estructurales, 30 pruebas unitarias. 4.440 pistas detectadas con contraste textual; 1.110 grupos de cuatro. 85/85 evaluaciones con enlace directo desde cierre y rectificación específica. Dos señales restantes de PS Vita: capítulo 12 de seguridad se estudia antes del 01–04 por decisión deliberada. No se ocultan señales ni se confunden detecciones con aprendizaje.

Se examinaron los materiales de cada ruta; una comprobación conjunta adicional revisó el ejemplo y casos de Angular 03, los cierres de MATLAB y TypeScript (se añadieron ayudas acumulativas independientes), y la pista de Framework que ahora distingue cuatro piezas por caja de cinco piezas recibidas. Las ayudas de módulos alojadas dentro de los enunciados permanecen ocultas hasta que el lector las solicita. No se ha observado a estudiantes reales. El [registro de estudio](BITACORA-DE-ESTUDIO.md) permite recoger hallazgos de lectura, pruebas y autonomía sin convertir una predicción en ejecución.

No se cambió el alcance ni se adelantaron capítulos de mañana.
