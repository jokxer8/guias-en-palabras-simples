# 12 · Consulta con parámetros y permisos mínimos

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Un bibliotecario quiere ver únicamente los préstamos abiertos sin escribir una consulta distinta cada vez. En vez de mezclar el valor con la instrucción, lo entregará por separado. Esto también ayuda a organizar una aplicación que solo necesita consultar datos.

### Antes de escribir

`SELECT id FROM prestamos` elige la columna y la tabla; `WHERE estado = ?1` compara un valor. En SQLite, `?1` identifica el primer parámetro: no es texto ni el nombre de una columna. Se suministra desde un cliente o una aplicación. En la consola SQLite, `.parameter init` prepara su tabla temporal y `.parameter set ?1` asigna el valor. El punto inicial identifica una orden de la consola (no SQL); las comillas dobles protegen las comillas simples que delimitan el texto. Un controlador de aplicación enlaza el dato con su API, no con una concatenación. Una consulta parametrizada separa instrucciones y valores; no concede permisos. Los nombres de tablas, sintaxis de parámetros y permisos dependen del motor. `ORDER BY id` presenta el resultado ordenado. Recuerda `CREATE TABLE`, tipos e `INSERT` del capítulo 08.

![Consulta fija → Valor separado → IDs esperados](../assets/12-recorrido.svg)

## ¿Por qué?

El texto recibido no tiene que convertirse en parte del programa SQL; permite reutilizar la consulta.

## ¿Para qué?

Buscar por estado y distinguir portabilidad de conceptos y sintaxis específica. Un usuario que solo genera listados necesita lectura, no administración ni escritura.

## ¿Cómo?

Abre una sesión nueva de SQLite en memoria. Crea los datos y luego escribe las órdenes de consola sin punto y coma; las consultas SQL sí terminan con punto y coma. Predice los IDs antes de cada consulta.

```sql
CREATE TABLE prestamos(id INTEGER, estado TEXT);
INSERT INTO prestamos VALUES (1,'abierto'),(2,'cerrado'),(3,'abierto');
.parameter init
.parameter set ?1 "'abierto'"
SELECT id FROM prestamos WHERE estado = ?1 ORDER BY id;
.parameter set ?1 "'cerrado'"
SELECT id FROM prestamos WHERE estado = ?1 ORDER BY id;
```

Primero aparecen 1 y 3. Después solo 2. Cambió el valor, no el SQL. Si aparece un error cerca del punto, verifica que estés en la consola sqlite3. Si tu aplicación usa otro controlador, consulta su mecanismo de enlace; SQLite no tiene cuentas GRANT como un servidor MySQL. En SQLite también se protege el archivo y el acceso de la aplicación; en motores con usuarios, limita a los objetos estrictamente necesarios.

## ¿Cuándo usarlo?

Cuando un filtro recibe un dato que cambia, o al diseñar un informe con permisos mínimos. Un parámetro no sustituye la validación del dato ni la política de acceso.

## Practica y comprueba

Consulta un estado llamado `pendiente` sin modificar los datos ni la instrucción. Predice cuántas filas aparecerán.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Validación:** Ocho resultados comprobados en SQLite 3.55.0 mediante enlace de parámetros y consultas en memoria; revisión documental de la CLI y otros motores.

[Documentación oficial](https://sqlite.org/cli.html) · [Referencia complementaria](https://www.sqlite.org/c3ref/bind_blob.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/).

[← Anterior](11-consulta-vistas-e-inspecciona-planes.md) · [Siguiente tema en el Plan Maestro →](../PLAN-MAESTRO.md)
