# Primera tanda ordinaria con En palabras simples 3.2 · 28/12/2026

[Catálogo](../../README.md) · [Plan Maestro](../../PLAN-MAESTRO.md) · [Estándar](ESTANDAR-EDITORIAL.md) · [Auditoría](AUDITORIA-PEDAGOGICA.md)

Punto de partida: [01a2e5a7](https://github.com/jokxer8/guias-en-palabras-simples/tree/01a2e5a79584e29e36b00b2f9c337e60918b1ba7), posterior a la tercera auditoría. Se incorporan 20 capítulos en diez rutas aprobadas: ocho pasan de 08 a 10; Angular moderno y AngularJS comienzan con 01–02. Python conserva su recorrido base completo, sin capítulos nuevos. Las fechas describen el corte editorial, no una medición de eficacia educativa.

## Qué se aprende y qué diferencia una respuesta incompleta

| Ruta y capítulos | Capacidad | Contraprueba de diseño |
|---|---|---|
| [MATLAB](../../programacion/matlab/README.md), 09–10 | Transformar puntos, distinguir color y altura, resolver y comprobar sistemas. | Intercambiar ejes sin signo; distinguir segundo vector, sistema singular y residuo. |
| [TypeScript](../../programacion/typescript/README.md), 09–10 | Enumerar estados y validar pertenencia; conservar una regla compartida por dos consumidores. | Valor desconocido no vacío, ausencia distinta de estado válido; modificación que solo afecta a un consumidor. |
| [Visual Basic .NET](../../programacion/visual-basic-net/README.md), 09–10 | Selección tipada y LINQ; empaquetar y leer archivos propios. | Interior, límites y duplicados válidos; nombre de entrada incorrecto, fuente previa intacta. |
| [MongoDB](../../bases-de-datos/mongodb/README.md), 09–10 | Diferenciar lote y transacción, interpretar coordenadas y motores. | Error intermedio con orden de lote; longitud/latitud invertidas que mantienen el conteo pero cambian los identificadores. |
| [Oracle Database](../../bases-de-datos/oracle-database/README.md), 09–10 | Decidir, recorrer y acumular en PL/SQL, distinguir procedimientos y funciones. | Interior distinto de extremos, cantidades repetidas válidas, suma frente a cuenta. |
| [Excel VBA](../../automatizacion-de-oficina/excel-vba/README.md), 09–10 | Formato condicional sin modificar datos, título separado, función y control de entrada. | Comparación inclusiva frente a estricta; nota ocupada, cero distinto de cancelación. |
| [.NET Framework](../../plataformas-y-frameworks/dotnet-framework/README.md), 09–10 | Elegir dependencias compatibles y consultar con parámetros tipados. | Nombre parecido de paquete, dependencia indirecta; límite inclusivo y ausencia de fila distinta de cero. |
| [Entity Framework 6](../../plataformas-y-frameworks/entity-framework/README.md), 09–10 | Estados y transacción, carga relacionada y recuento de consultas. | Guardados separados que producen estado parcial; padre sin hijos no debe desaparecer. |
| [Angular](../../plataformas-y-frameworks/angular/README.md), 01–02 | Distinguir framework de lenguaje; anfitrión, selector, plantilla y estilo. | Anfitrión y selector no coinciden; el cambio de estilo no debe afectar mensaje ni título de pestaña. |
| [AngularJS](../../plataformas-y-frameworks/angularjs/README.md), 01–02 | Reconocer legado sin soporte y seguir dato de controlador a vista. | Confundir indicio con versión; nombres discordantes, segunda creación de módulo y propiedad ausente. |

60 prácticas nuevas, 240 pistas de capítulo, 60 repasos individuales con claves separadas y un encargo de cierre de AngularJS con cuatro pistas adicionales. Angular moderno cierra el primer módulo al capítulo 04; no se exige una evaluación antes de enseñar sus requisitos. Las ocho rutas anteriores mantienen abierto el módulo siguiente.

## Evidencia técnica separada

- TypeScript 09: 12 procesos de Node.js 24.24.0 con archivos TS literales y transformación experimental de tipos, cuatro variantes erróneas detectadas y restauración de los ejemplos. TypeScript 10: 27 procesos con archivos CommonJS JavaScript equivalentes, cinco variantes detectadas y restauradas. Consultar [registro y verificador](../../programacion/typescript/VALIDACION-2026-12-28.md). No se ejecutó tsc ni se verificó diagnóstico estático.
- MATLAB: seis sistemas resueltos con aritmética racional, sin ejecutar MATLAB. VB.NET y Excel VBA: 35 controles de diseño en Python, incluidos ocho controles de archivos ZIP físicos de prueba; no prueban compilador VB ni modelo de objetos Excel.
- Bases de datos: 22 aserciones de modelos en Python y diez bloques JS comprobados sintácticamente con Node; no ejecución MongoDB ni Oracle.
- .NET Framework/EF6: 33 aserciones de diseño: 13 de SQL equivalente en SQLite 3.55.0, 11 del modelo transaccional SQLite y nueve de conteo conceptual. No certifican ADO.NET, EF6 ni LocalDB.
- Angular: 13 comprobaciones estructurales y modeladas de HTML/configuración; dos variantes fallidas y restauradas, sin compilación ni renderizado del framework. AngularJS: [17 contrastes documentales reproducibles](../../plataformas-y-frameworks/angularjs/verificacion/verificar_lectura_01_02.py) y cuatro bloques JS comprobados sintácticamente; no ejecución del framework legado. No instalar AngularJS en producción: fin de soporte oficial en enero de 2022.
- 23 SVG nuevos o actualizados exportados con Inkscape a 380 px y revisados visualmente en conjunto; no se certifica renderizado en navegadores.
- Verificadores generales: 346 capítulos en 26 rutas, 0 errores y 0 avisos estructurales; 30 pruebas unitarias. 4.184 pistas detectadas y contrastadas textualmente (1.046 grupos, no evaluación humana). 77/77 evaluaciones publicadas enlazan rectificación específica y su capítulo de cierre. Tres señales pedagógicas revisadas: dos corresponden al recorrido intencional de PS Vita (12 antes de 01–04); una corresponde al módulo abierto de Angular moderno, cuya evaluación está prevista al 04. No se ocultan las señales ni se convierten en calificaciones.
- No se instalaron herramientas, contrataron servicios, activaron cuentas ni utilizaron dispositivos o infraestructura personal. No hay observaciones de estudiantes; la eficacia, compilaciones y ejecuciones específicas pendientes no se presentan como verificadas.

Las rutas se escribieron siguiendo el estándar 3.2 desde su diseño y se examinaron los casos, prerrequisitos, resultados, ayudas y navegación. La muestra adicional de lectura incluyó TypeScript 09–10 (duplicación textual corregida, opciones de compilación y claves de repaso), VB.NET 10 (conservación de archivos al repetir), Angular 01 (diferencia entre título y plantilla) y EF6 09 (la suma sola no comprueba cancelación). Para estudiar personalmente, usa la [bitácora](BITACORA-DE-ESTUDIO.md); los hallazgos de lectores reales alimentarán la mejora continua.
