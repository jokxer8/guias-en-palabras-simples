# 07 · Limpia texto y convierte una hora

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Una fecha local y un nombre que se pueda leer

Una marca de tiempo de madrugada en UTC puede pertenecer al día anterior en Santo Domingo. Harás dos comprobaciones independientes: limpiar un texto y convertir la hora antes de extraer la fecha.

## ¿Por qué?

Un turno registrado en UTC puede corresponder al día anterior en Santo Domingo. Un canal vacío no debe verse igual que uno conocido.

## ¿Para qué?

`TRIM` quita espacios de los extremos; `NULLIF` transforma el texto vacío en NULL; `COALESCE` pone una etiqueta visible. `CONVERT_TZ` cambia la zona de un valor temporal.

## ¿Cómo?

![Entrada en UTC → Cambia de zona → Lee fecha local](../assets/07-recorrido.svg)

**Antes de ejecutar:** Lee la limpieza de dentro hacia fuera: `TRIM` recorta los extremos, `NULLIF` devuelve `NULL` cuando lo recortado es igual a `''`, y `COALESCE` muestra el reemplazo. En la otra consulta, `CONVERT_TZ` cambia la representación horaria y `DATE` toma el día. Predice la fecha local de las 02:30 UTC restando cuatro horas.

En MySQL 8.4, ejecuta estas consultas en una sesión de práctica. La entrada es una fecha y hora expresada en UTC. Se usa el desplazamiento fijo `-04:00` solo para este ejercicio; para zonas por nombre se requieren tablas de zonas cargadas y se deben considerar sus reglas históricas.

```sql
SELECT COALESCE(NULLIF(TRIM('  correo  '), ''),'sin canal') AS canal;
SELECT COALESCE(NULLIF(TRIM('   '), ''),'sin canal') AS canal;
SELECT CONVERT_TZ('2026-12-19 02:30:00','+00:00','-04:00') AS hora_local;
SELECT DATE(CONVERT_TZ('2026-12-19 02:30:00','+00:00','-04:00')) AS dia_local;
```

**Resultado esperado:** correo; sin canal; 2026-12-18 22:30:00; 2026-12-18, respectivamente.

## ¿Cuándo usarlo?

Para preparar informes locales a partir de datos con una zona de origen conocida. No apliques `DATE` antes de cambiar la zona si la pregunta es por el día local.

## Practica y comprueba

Obtén el día local de `2026-12-19 05:00:00` UTC. Prueba también `TRIM(NULL)`.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en MySQL 8.4 pendiente.

[Referencia técnica](https://dev.mysql.com/doc/refman/8.4/en/date-and-time-functions.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 19–23 y 57.

[← Anterior](06-resume-pedidos-y-clientes.md) · [Consulta un catálogo con vistas e índices →](08-consulta-un-catalogo-con-vistas-e-indices.md)
