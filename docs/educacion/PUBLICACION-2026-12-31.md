# Cuarta tanda ordinaria 3.2 · 31/12/2026

[Catálogo](../../README.md) · [Plan Maestro](../../PLAN-MAESTRO.md) · [Estándar](ESTANDAR-EDITORIAL.md) · [Auditoría](AUDITORIA-PEDAGOGICA.md)

Base: [8b0ea7e0](https://github.com/jokxer8/guias-en-palabras-simples/tree/8b0ea7e063843be8dac3f43fde1c99d9d739cfff). Veinte capítulos en diez recorridos aprobados; EF6 completa su ruta base. No se adelantan guías ni se amplía el alcance.

## Capacidades y casos discriminantes

| Ruta | Lo que aprenderás | Comprobación discriminante |
|---|---|---|
| [MATLAB](../../programacion/matlab/README.md) 15–16 | Diagnóstico, pruebas, medición y prácticas de fundamentos. | Regla de frontera, posición individual, valor cero y restauración antes de medir. |
| [TypeScript](../../programacion/typescript/README.md) 15–16 | Pruebas de comportamiento, tipos y prácticas de fundamentos. | Límite igual, interior, ausencia frente a cero y diferencia entre compilación y ejecución. |
| [Visual Basic .NET](../../programacion/visual-basic-net/README.md) 15–16 | Pruebas, mantenimiento y práctica de fundamentos. | Entrada inválida, límite incluido, omisiones y éxito frente a fallo parcial. |
| [Excel VBA](../../automatizacion-de-oficina/excel-vba/README.md) 15–16 | Prácticas fáciles e intermedias sobre hojas desechables. | Huecos, filtros, duplicados, cargo y exclusión de límites. |
| [MongoDB](../../bases-de-datos/mongodb/README.md) 15–16 | Consulta, modifica y agrupa documentos ficticios. | Selección de límite, identidad, ausencia sin upsert, cero, desempate y lote ordenado. |
| [Oracle Database](../../bases-de-datos/oracle-database/README.md) 15–16 | SQL dinámico parametrizado, identidad y recuperación. | Valores vinculados, destino no autorizado, registros distintos con igual recuento y restricciones faltantes. |
| [.NET Framework](../../plataformas-y-frameworks/dotnet-framework/README.md) 15–16 | Integridad, gestión de secretos, interoperabilidad y extensibilidad. | Bytes exactos, mayúsculas, salto final y contrato de plataforma compatible. |
| [Entity Framework 6](../../plataformas-y-frameworks/entity-framework/README.md) 15–16 | Prácticas intermedias y avanzadas: relaciones, cambios, proveedores y verificación. | Identidad, padres sin hijos, transacción cancelada, compatibilidad y equivalencia antes de medir. |
| [Angular](../../plataformas-y-frameworks/angular/README.md) 07–08 | Vistas derivadas, orden de copia y servicio compartido. | Empate, original intacto, dos vistas, saldo impar y límite de gasto. |
| [AngularJS](../../plataformas-y-frameworks/angularjs/README.md) 07–08 | Filtros, ámbitos, observación y eventos en legado. | Prefijo correcto/invertido, edición local vs objeto compartido e inicialización de watch. |

Sesenta prácticas independientes con 240 pistas individuales y rectificaciones; cada capítulo tiene recuperaciones 24 h, 7 y 30 días con datos. Seis cierres de módulo (MATLAB, TypeScript, VB.NET, Oracle, .NET Framework, Angular) con evaluación, ayudas, rectificación, refuerzo y retorno. EF6 ya tiene las tres prácticas finales; eso no acredita la competencia del lector.

## Evidencia técnica y límites

- [MATLAB](../../programacion/matlab/practicas/verificar_15_16.py): 27 aserciones aritméticas independientes en Python 3.12.16; no MATLAB, Octave ni medición temporal real.
- [TypeScript](../../programacion/typescript/practicas/verificar_15_16.py): 17 procesos Node 24.24.0 (siete sobre bloques literales, mutante y restauración; diez contrastes independientes); no compilación tsc, DOM, decoradores ni Playground.
- [VB.NET](../../programacion/visual-basic-net/practicas/verificar_15_16.py): 22 aserciones de diseño; [VBA](../../automatizacion-de-oficina/excel-vba/practicas/verificar_15_16.py): 21 aserciones de diseño, ambas en Python. No VB.NET, WinForms, WPF ni Excel de escritorio/VBA.
- [MongoDB](../../bases-de-datos/mongodb/practicas/verificar_15_16.py): 20 contrastes de diseño; [Oracle](../../bases-de-datos/oracle-database/practicas/verificar_15_16.py): 37 contrastes de diseño, ambos en Python. No motor, PL/SQL, mongosh, Data Pump ni RMAN ejecutados.
- [.NET Framework](../../plataformas-y-frameworks/dotnet-framework/practicas/verificar_modelo_15_16.py): 15 sentencias assert con 18 ejecuciones (modelos y SHA-256 de bytes reales); [EF6](../../plataformas-y-frameworks/entity-framework/practicas/verificar_modelo_15_16.py): 25 aserciones de modelos en memoria. No C#, EF6, proveedor, Windows ni medición real.
- [Angular](../../plataformas-y-frameworks/angular/verificacion/verificar_modelo_07_08.py): 11 procesos Node 24.24.0 (cinco originales, tres mutantes, tres restauraciones, función literal sin tipos de firma) y ocho contrastes de modelo de servicio. No tsc, Angular, DI, DOM ni comprobación real de teclado/accesibilidad.
- [AngularJS](../../plataformas-y-frameworks/angularjs/verificacion/verificar_lectura_07_08.py): 40 contrastes acotados, tres fragmentos literales con Node --check y nueve ejecuciones con registro inerte. No runtime AngularJS, DOM, digest ni navegador. AngularJS 1.8.3 sigue siendo solo mantenimiento y migración, sin soporte oficial desde enero de 2022.

## Control de publicación

406 capítulos, 26 guías, 95 evaluaciones acumulativas. Se ajustó la tabla global de prácticas finales para mostrar los tres números de cada ruta en vez de repetir el estado del recorrido. El registro de pruebas es independiente de la observación educativa, que permanece pendiente: no se acreditan resultados de alumnos, competencia profesional ni ejecución de tecnologías no disponibles. Sin instalar herramientas, acceder a Windows/NAS ni cambiar otros proyectos.

Controles generales de la integración: 0 errores y 0 avisos estructurales, 30 pruebas unitarias, 4.944 pistas detectadas con 1.236 grupos completos de cuatro, 95/95 cierres enlazados y con rectificación directa. Dos señales del recorrido PS Vita se conservan justificadas por el orden de seguridad 12 antes de 01–04. Se normalizó el encabezado de tres nuevas evaluaciones para explicitar el tramo 13–15 y habilitar su comprobación. Se revisaron los 21 diagramas SVG (20 capítulos y mapa global), renderizados a 380 px, sin recortes observados. Se afinó la terminología de los mapas de VBA/VB.NET/MongoDB y la redacción de la prueba EF6 para que los cuatro mínimos sean inequívocos; las soluciones y datos se conservan. La revisión no equivale a prueba en navegador.

Siguiente recorrido autorizado: MATLAB/TypeScript/VB.NET, dos capítulos cada una; MongoDB/Excel VBA, uno cada una; Oracle/.NET Framework, tres cada una; Angular 16 y AngularJS 14. Total 44 capítulos pendientes en nueve rutas activas, sin contar PS Vita independiente. EF6 16/16. Los nuevos recorridos se iniciarán únicamente al recibir y confirmar la selección y materiales del autor.
