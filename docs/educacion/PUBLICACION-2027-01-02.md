# Sexta tanda ordinaria 3.2 · 02/01/2027

[Catálogo](../../README.md) · [Plan Maestro](../../PLAN-MAESTRO.md) · [Estándar](ESTANDAR-EDITORIAL.md) · [Auditoría](AUDITORIA-PEDAGOGICA.md)

Base: [2da6ff50](https://github.com/jokxer8/guias-en-palabras-simples/tree/2da6ff50d0dad031805f25420e5076febc6f89f7). Dieciséis capítulos en nueve rutas autorizadas. Oracle Database y .NET Framework terminan sus tres prácticas finales; cinco guías nuevas parten de cero con un plan completo de 120 capítulos entre ellas, incluidas sus prácticas finales. Angular y AngularJS conservan sus recorridos independientes.

| Ruta | Capítulos de la tanda | Contraste clave |
|---|---|---|
| [Haskell](../../programacion/haskell/README.md) | 01–02 | Expresión, tipo y función; cero frente a fórmula errónea. |
| [Perl](../../programacion/perl/README.md) | 01–02 | Mensajes y escalares; interpolación, salto y fórmula. |
| [R](../../programacion/r/README.md) | 01–02 | Cálculo agrupado, texto frente a número, comparación estricta. |
| [Ruby](../../programacion/ruby/README.md) | 01–02 | Salida, comentario, división y recálculo; nil frente a cero. |
| [Ruby on Rails](../../plataformas-y-frameworks/ruby-on-rails/README.md) | 01–02 | Petición/respuesta, MVC, recurso y estado; dato fijo frente a dinámico. |
| [Oracle Database](../../bases-de-datos/oracle-database/README.md) | 19 | Recuperación de filas y alcance, NULL/cero, exceso y falta de permisos. |
| [.NET Framework](../../plataformas-y-frameworks/dotnet-framework/README.md) | 19 | Frontera HTTP, bytes y compatibilidad; estado parcial. |
| [Angular](../../plataformas-y-frameworks/angular/README.md) | 11–12 | Guardia y resolver, estado válido y conservación del resultado. |
| [AngularJS](../../plataformas-y-frameworks/angularjs/README.md) | 11–12 | Referencias y bindings, validación de envío, mantenimiento legado. |

48 prácticas nuevas y 192 pistas individuales; 3 evaluaciones acumulativas nuevas (Perl módulo 1; Angular y AngularJS módulo 3), 12 pistas adicionales. Cada cierre tiene rectificación separada; las rutas nuevas sin módulo cerrado no inventan evaluaciones anticipadas.

## Evidencias y límites

- [Perl](../../programacion/perl/VALIDACION-2027-01-02.md): 39 ejecuciones literales Perl 5.40.1 Linux, con variantes, restauraciones, stdout, estado y stderr.
- [Haskell](../../programacion/haskell/VALIDACION-2027-01-02.md): 21 contrastes aritméticos independientes; sin GHC/GHCi.
- [R](../../programacion/r/VALIDACION-2027-01-02.md): 22 contrastes aritméticos/comparativos independientes; sin R/Rscript.
- [Ruby](../../programacion/ruby/VALIDACION-2027-01-02.md): 21 aserciones independientes; sin Ruby/IRB.
- [Rails](../../plataformas-y-frameworks/ruby-on-rails/verificacion/README.md): 16 contrastes de diseño; sin Ruby, Rails, Bundler, servidor ni navegador.
- [Oracle](../../bases-de-datos/oracle-database/practicas/verificar_modelo_19.py): 14 aserciones de diseño. No Oracle, Data Pump ni permisos reales.
- [.NET Framework](../../plataformas-y-frameworks/dotnet-framework/practicas/verificar_modelo_19.py): 20 aserciones independientes. No Framework 4.8, HTTP ni carga real de extensiones.
- [Angular](../../plataformas-y-frameworks/angular/verificacion/README.md) y [AngularJS](../../plataformas-y-frameworks/angularjs/verificacion/README.md): 10 contrastes de lógica independientes en Node v24.24.0 por guía, no compilación TypeScript ni ejecución del framework, DOM, navegador o digest. AngularJS sigue destinado a mantenimiento/migración.

Fuentes: índice público de GoalKicker de cada guía y documentación oficial vigente; los ejemplos y gráficos son originales, sin reproducir libros. No se realizaron instalaciones, compras, cambios al NAS, equipo personal, otras rutas o repositorios. Python empleado como instrumento del autor para pruebas independientes no es requisito del lector ni ejecución de otras tecnologías.

## Estado y continuidad

438 capítulos en 31 guías, 23 completas editorialmente, siete en desarrollo y PS Vita como recorrido independiente. 132 capítulos de guías activas aún pendientes. Con dos por día y revisión aprobada, AngularJS prevé cerrar el 7 de enero y Angular el 8; avisos dos días antes según el Plan Maestro. Los nuevos lenguajes y framework se mantienen como rutas de aprendizaje, sin atribuir dominio profesional de esas tecnologías a nadie. La validación con estudiantes sigue pendiente.

## Control de calidad

30 pruebas unitarias generales; 438/438 capítulos con pistas y rectificación, 5.340 pistas (1.335 grupos de cuatro), 98/98 módulos con enlace directo y rectificación específica. El detector conserva seis señales: dos de prioridad de seguridad de Vita previamente justificadas, cuatro de ausencia de archivo acumulativo de Haskell/R/Ruby/Rails porque sus primeros módulos cierran en 04, 05, 04 y 04, respectivamente. No se considera que una ausencia de cierre futuro sea una evaluación realizada. Cero errores y avisos estructurales. Revisión visual local a 380 px de 22 SVG; las cinco portadas de apertura se alinearon al formato editorial existente (900 × 218, jerarquía común y subtítulo propio). No sustituye observación del lector real.

Revisión posterior a la fusión: la vista real de GitHub reveló que cuatro filas nuevas del catálogo de Programación se mostraban como texto por una línea en blanco. Se retiró el separador y se comprobó de nuevo el control de enlaces.
