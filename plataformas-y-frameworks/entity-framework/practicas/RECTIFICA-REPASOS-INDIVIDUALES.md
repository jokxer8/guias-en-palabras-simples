# Rectifica los repasos individuales

[Volver a capítulos](../capitulos/README.md)

Consulta después de intentar las actividades. Las claves son expectativas razonadas; no certifican ejecución. Los repasos de módulo se encuentran enlazados únicamente desde el cierre correspondiente.

<a id="capitulo-01"></a>

## Capítulo 01 · distingue entidad contexto y orm

**24 h:** L3 recuperable, L4 no; mismo título no prueba persistencia, importa clave y guardado.

**7 días:** Clase describe forma; 7/8 confirmados son filas, 9 objeto en memoria.

**30 días:** Consultar desde otro contexto la misma base, identificar claves guardadas; contar objetos no prueba filas.

[Regresa al capítulo](../capitulos/01-distingue-entidad-contexto-y-orm.md).

<a id="capitulo-02"></a>

## Capítulo 02 · crea tu primer modelo y consulta

**24 h:** Lápiz recuperable si confirmación correcta y mismo catálogo; Regla no. Verificar consulta nueva y éxito del guardado.

**7 días:** A es la única persistida; B y C no confirmadas, no se cuentan como filas.

**30 días:** Confirmar resultado de SaveChanges y nombre de catálogo igual, luego consulta con nuevo contexto; no inferir causa sin evidencia.

[Regresa al capítulo](../capitulos/02-crea-tu-primer-modelo-y-consulta.md).

<a id="capitulo-03"></a>

## Capítulo 03 · comprende convenciones y anotaciones

**24 h:** Key en Numero, Table Equipos, Column NombreCorto y MaxLength 6; comprobar esquema real aparte.

**7 días:** Key en Numero; Table/Column/MaxLength según mapeo; esquema real debe comprobarse.

**30 días:** Alias no identifica de forma única; conservar claves distintas, distinguir mapeo declarado y verificado.

[Regresa al capítulo](../capitulos/03-comprende-convenciones-y-anotaciones.md).

<a id="capitulo-04"></a>

## Capítulo 04 · define reglas con fluent api

**24 h:** AB12 válido, ABC12 y null inválidos; el caso de cinco distingue omitir longitud de omitir obligatorio.

**7 días:** Null y ABCDEF inválidos; cuatro y cinco válidos; IsRequired y HasMaxLength.

**30 días:** Falta límite máximo; comprobar 5 válido y 6 inválido, preservar obligatorio.

[Regresa al capítulo](../capitulos/04-define-reglas-con-fluent-api.md).

<a id="capitulo-05"></a>

## Capítulo 05 · relaciona entidades uno a muchos y uno a uno

**24 h:** Estante 1 tiene dos libros, 2 ninguno; FK3 no corresponde a padre y no debe insertarse.

**7 días:** 1 tiene 2, 2 tiene 1, FK9 inválida; no insertar D.

**30 días:** La relación opcional permite ausencia; FK sin padre es dato inválido que se comprueba sin borrar padres.

[Regresa al capítulo](../capitulos/05-relaciona-entidades-uno-a-muchos-y-uno-a-uno.md).

<a id="capitulo-06"></a>

## Capítulo 06 · modela muchos a muchos y herencia

**24 h:** Curso C1 un vínculo, C2 dos; dos usuarios distintos, tres vínculos; R1 Manual y R2 recurso según tipos declarados.

**7 días:** 2 alumnos, 2 cursos, 3 vínculos; curso 10 tiene 1, 20 tiene 2; tipos distinguidos.

**30 días:** Contar alumnos únicos (2) vs vínculos (3); no duplicar entidad por una relación.

[Regresa al capítulo](../capitulos/06-modela-muchos-a-muchos-y-herencia.md).

<a id="capitulo-07"></a>

## Capítulo 07 · aplica migraciones con respaldo

**24 h:** Up agrega Nota opcional preservando dos filas; Down la quita y puede perder textos, no equivale a restauración.

**7 días:** Up añade columna y conserva 2 filas; Down retira columna, no borra otras.

**30 días:** Down puede perder Notas; recuperar copia aislada y comprobar su contenido antes, no ejecutar cambios productivos.

[Regresa al capítulo](../capitulos/07-aplica-migraciones-con-respaldo.md).

<a id="capitulo-08"></a>

## Capítulo 08 · consulta proyecta y distingue seguimiento

**24 h:** B positiva y A positiva; títulos A,B si orden de título ascendente, seguimiento 0 proyección, 2 normal y 0 AsNoTracking.

**7 días:** Títulos B,C según orden ascendente de título; proyección 0 entidades, normal 2 y AsNoTracking 0.

**30 días:** Proyección o AsNoTracking para lectura, verificar contexto limpio y ChangeTracker; no sustituye permisos.

[Regresa al capítulo](../capitulos/08-consulta-proyecta-y-distingue-seguimiento.md).

<a id="capitulo-09"></a>

## Capítulo 09 · Gestiona cambios, estados y transacciones

**24 h:** Cancelar 4/5, confirmar 3/6.

**7 días:** Dentro puede observarse 5/3; cancelar devuelve 6/2. El estado interno no es prueba.

**30 días:** Nuevo contexto confirma persistencia; después consulta normalmente, modifica entidad seguida, detecta cambios y guarda en catálogo de prueba; relee.

[Regresa al capítulo](../capitulos/09-gestiona-cambios-estados-y-transacciones.md).

<a id="capitulo-10"></a>

## Capítulo 10 · Carga relaciones y evita consultas repetidas

**24 h:** Include A0/B3 y espera 1 SELECT, explícita 3, sin relación A0/B0.

**7 días:** B1 únicamente; Where por Nombre antes de materializar, Include para libros; consulta de datos anticipada esperada una.

**30 días:** No cargar Libros; Select de Nombre ordenado (A,B,C); verifica log del SELECT de etiquetas y ausencia de carga adicional.

[Regresa al capítulo](../capitulos/10-carga-relaciones-y-evita-consultas-repetidas.md).

<a id="capitulo-11"></a>

## Capítulo 11 · Genera modelos desde una base y usa tipos complejos

**24 h:** Dos Id, dos ubicaciones propias, una tabla.

**7 días:** Compara tipo de columna y propiedad en esquema de copia; no guardar en origen.

**30 días:** Entidad: requiere identidad y relación; no tipo complejo sin clave.

[Regresa al capítulo](../capitulos/11-genera-modelos-desde-una-base-y-usa-tipos-complejos.md).

<a id="capitulo-12"></a>

## Capítulo 12 · Distingue proveedores y mapeos avanzados

**24 h:** Solo segunda, aún requiere compatibilidad real.

**7 días:** No: falta soporte/prueba; lectura tampoco ejecutada.

**30 días:** Detalle falta 3, sobra 4; no modificar sin investigar copia y regla.

[Regresa al capítulo](../capitulos/12-distingue-proveedores-y-mapeos-avanzados.md).

<a id="capitulo-13"></a>

## Capítulo 13 · Mide rendimiento y prueba reglas

- **24 h:** >= incluye 5 y 6; > solo 6.
- **7 días:** Conservar los dos padres y sus recuentos 0 y 2.
- **30 días:** No es comparación válida: primero corregir identidad y resultados; medir únicamente equivalentes.

<a id="capitulo-14"></a>

## Capítulo 14 · Prácticas fáciles

- **24 h:** Id2 sigue Luz, Id3 pasa Nube.
- **7 días:** No confirmar persistencia; validar estado de base con contexto independiente cuando proceda.
- **30 días:** null y ABCD inválidos; ABC válido.

<a id="capitulo-15"></a>

## Capítulo 15 · Prácticas intermedias

- **24 h:** 5→0,6→1.
- **7 días:** Intermedio 2,9; tras rollback 4,9.
- **30 días:** No; primero recuperar mismo resultado, incluir padre vacío y comprobar migración en copia.

[Regresa al capítulo](../capitulos/15-practicas-intermedias.md).

<a id="capitulo-16"></a>

## Capítulo 16 · Prácticas avanzadas

- **24 h:** Dos; ubicación es valor.
- **7 días:** Segundo candidato; verifica documentación, versión y consulta real de laboratorio.
- **30 días:** Conservar ambos Id2,3; comprobar filtro y agrupación, >=0 incluye 1, >=4 vacío; no medir hasta equivalencia.

[Regresa al capítulo](../capitulos/16-practicas-avanzadas.md).
