# 15 · Práctica avanzada: restauración verificada con InnoDB

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Tener un archivo de respaldo no demuestra que una aplicación pueda recuperar sus datos. Vamos a crear un pequeño catálogo InnoDB, exportar sus datos y estructura, restaurarlos en una base diferente y comprobar importes y relaciones. Todo ocurre en un servidor y una carpeta de práctica; las bases existentes no se tocan.

### Antes de escribir

`ENGINE=InnoDB` selecciona el motor transaccional para una tabla. `FOREIGN KEY (...) REFERENCES ... (...)` obliga a que el identificador del producto de un movimiento exista en productos. `NOT NULL` exige una cantidad presente. `SHOW CREATE TABLE` permite inspeccionar la definición reconstruida. `JOIN ... ON ...` relaciona las filas; `SUM` suma, `COUNT(*)` cuenta, `GROUP BY` agrupa, `ORDER BY` ordena. Los puntos indican tabla y columna, los paréntesis agrupan, las comas separan y las comillas simples encierran texto. El punto y coma cierra SQL. En la terminal (no en mysql), `mysqldump` exporta, `--single-transaction` toma una instantánea coherente para tablas InnoDB, `--no-tablespaces` evita incluir definiciones de espacios de tablas, `-u` especifica un usuario autorizado y `-p` solicita contraseña sin escribirla en el comando. `>` dirige la salida a un archivo nuevo y `<` lee ese archivo para el cliente mysql. No uses `--databases` aquí: el volcado debe restaurarse en la base que elijas, no imponer la original. Verifica que el archivo no exista antes de redirigir y no publiques ese archivo si tiene información real.

![Exporta instantánea → Restaura aislada → Compara y prueba](../assets/15-recorrido.svg)

## Recupera y prepara

Recuerda claves, InnoDB, respaldo y restauración aislada. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. --single-transaction obtiene una vista coherente de tablas transaccionales; --no-tablespaces limita metadatos; clave externa impide referencias inválidas.

**Predice antes de ejecutar:** Una restauración con mismo conteo pero datos distintos es suficiente? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## ¿Por qué?

Una copia sin prueba de restauración puede estar incompleta, carecer de restricciones o no poder leerse cuando se necesite.

## ¿Para qué?

Demostrar recuperación coherente de datos y definiciones de un catálogo ficticio. No es una certificación de recuperación integral del servidor.

## ¿Cómo?

Primero en el cliente mysql de un servidor desechable con permisos autorizados, ejecuta `SHOW DATABASES;` (lista las bases visibles) y confirma que los dos nombres no existan. Si la cuenta no tiene visibilidad suficiente, pide al administrador del laboratorio que confirme nombres libres. Si existen, elige otros y adapta todos los comandos. Si no tienes permiso para crear bases, utiliza dos bases vacías asignadas por tu administrador. Evita cambios de estructura durante el volcado.

```sql
CREATE DATABASE guia_innodb_origen;
CREATE DATABASE guia_innodb_recuperada;
USE guia_innodb_origen;
CREATE TABLE productos(id INT PRIMARY KEY, nombre VARCHAR(40)) ENGINE=InnoDB;
CREATE TABLE movimientos(id INT PRIMARY KEY, producto_id INT NOT NULL, cantidad INT NOT NULL,
 FOREIGN KEY (producto_id) REFERENCES productos(id)) ENGINE=InnoDB;
INSERT INTO productos VALUES (1,'Agua'),(2,'Té');
INSERT INTO movimientos VALUES (1,1,5),(2,1,2),(3,2,3);
SELECT p.id,COUNT(*) AS filas,SUM(m.cantidad) AS unidades
FROM productos AS p JOIN movimientos AS m ON p.id=m.producto_id GROUP BY p.id ORDER BY p.id;
SELECT COUNT(*) FROM movimientos;
```

En Bash o en el Símbolo del sistema de Windows (cmd), no en PowerShell, abre la carpeta de laboratorio y ejecuta cada comando por separado. Sustituye usuario_lab por tu cuenta de prueba autorizada. No sigas si el primero falla; conserva el archivo y su registro de resultado. En el cliente mysql, consulta la base recuperada y compara el resultado.

```sh
mysqldump -u usuario_lab -p --single-transaction --no-tablespaces guia_innodb_origen > copia-inventario.sql
mysql -u usuario_lab -p guia_innodb_recuperada < copia-inventario.sql
```

```sql
USE guia_innodb_recuperada;
SHOW CREATE TABLE movimientos;
SELECT p.id,COUNT(*) AS filas,SUM(m.cantidad) AS unidades
FROM productos AS p JOIN movimientos AS m ON p.id=m.producto_id GROUP BY p.id ORDER BY p.id;
SELECT COUNT(*) FROM movimientos;
```

En ambas bases: ID 1/2 filas/7 unidades; ID 2/1 fila/3 unidades; 3 movimientos en total. SHOW CREATE TABLE debe conservar InnoDB y la clave externa. Si la importación falla o falta la restricción, el ensayo no pasa. Comprueba también que el archivo SQL no está vacío y que cada comando terminó correctamente. No reemplaces la base de origen.

## ¿Cuándo usarlo?

Antes de confiar en un volcado lógico MySQL, después de ajustar estrategias de respaldo o cuando se necesita entregar evidencia de recuperación.

## Ensayo guiado

Crea otro par de bases desechables con nombres nuevos. Agrega al origen un tercer producto y dos movimientos para él de 4 y 6 unidades; predice los conteos y sumas. Exporta y restaura usando otro archivo nuevo. Compara cada fila y definición de las dos tablas en ambas bases mediante consultas ordenadas por ID. En la base recuperada, comprueba que un movimiento con producto inexistente es rechazado; no desactives claves externas. Conserva versión de mysqldump/servidor, comando sin contraseña, salida y resultado de la prueba. Identifica qué queda fuera del volcado (cuentas y permisos, archivos externos y restauración de todo el servidor).

### Investiga y modifica

En destino restaurado intenta solo un movimiento con producto inexistente; registra rechazo. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Usa dos bases nuevas; productos 1 Pan,2 Jugo; movimientos 1/1/2,2/1/3,3/2/7.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Calcula conteos y unidades y exporta con los parámetros enseñados si hay entorno autorizado. |
| Intermedia | Restaura en base vacía y compara filas, definiciones y agregados. |
| Difícil | Prueba rechazo de referencia inválida en destino y documenta qué falta para afirmar restauración completa del servidor; no desactives restricciones. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Productos 1 Té,2 Pan; movimientos 1/1/4,2/2/2,3/1/1: calcula totales.
- **7 días:** Diseña copia y restauración a base nueva; verifica tres filas y suma 7.
- **30 días:** Intenta movimiento 4/99/8 en copia, espera rechazo; verifica origen/destino y explica que faltan usuarios y configuración.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con el manual oficial de MySQL 8.4. Ejecución y restauración de laboratorio pendientes; los resultados indicados son esperados.

[Documentación oficial](https://dev.mysql.com/doc/refman/8.4/en/mysqldump.html) · [Referencia complementaria](https://dev.mysql.com/doc/refman/8.4/en/innodb-foreign-key-constraints.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/).

[← Anterior](14-practica-intermedia-validacion-de-pedidos-por-zona-fecha.md) · [Finaliza el recorrido y vuelve al índice →](README.md)

## Comprueba el módulo 3 antes de seguir

Ya exploraste Contexto y metadatos; Respaldo y restauración aislada; Privilegios mínimos; Catálogo y límites; Fechas locales y agregados; Restauración InnoDB y FK. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 10–15](../EVALUACIONES-POR-MODULOS.md#módulo-3) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](10-diagnostica-una-base-local.md) · [Continuidad del Plan Maestro](../PLAN-MAESTRO.md)
