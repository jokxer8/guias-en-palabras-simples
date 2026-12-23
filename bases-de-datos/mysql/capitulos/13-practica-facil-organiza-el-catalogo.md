# 13 · Práctica fácil: organiza el catálogo

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Queremos preparar un listado de bebidas disponibles con precio y existencia. En esta práctica de cierre fácil volveremos a utilizar lo aprendido: tipos, filas, filtros, orden y comprobación.

### Antes de escribir

`INT` representa números enteros. `DECIMAL(8,2)` reserva ocho cifras en total, dos después del punto; evita tratar precios como aproximaciones. `VARCHAR(40)` permite guardar texto de hasta 40 caracteres. Los paréntesis definen el tamaño/tipo o agrupan datos; la coma separa columnas y valores. `WHERE existencia > 0` conserva los disponibles; `AND` exige las dos condiciones. `ORDER BY precio,id` ordena por precio y desempata por identificador. `COUNT(*)` cuenta filas; el asterisco representa todas. Usa una base de práctica nueva con permisos autorizados.

![Revisa los datos → Filtra disponibles → Ordena y cuenta](../assets/13-recorrido.svg)

## ¿Por qué?

Aplicar los filtros en la base permite obtener un catálogo reproducible y comprobar qué registros cumplen la regla.

## ¿Para qué?

Reforzar los bloques esenciales de MySQL desde una tabla inventada sin trabajar con datos reales.

## ¿Cómo?

Abre el cliente de MySQL local autorizado y crea una base desechable con nombre nuevo. Predice el resultado antes de ejecutar.

```sql
CREATE DATABASE guia_catalogo_lab;
USE guia_catalogo_lab;
CREATE TABLE productos(id INT, nombre VARCHAR(40), precio DECIMAL(8,2), existencia INT);
INSERT INTO productos VALUES (1,'Té',65.00,4),(2,'Café',80.50,0),(3,'Jugo',65.00,2);
SELECT id,nombre,precio FROM productos WHERE existencia>0 ORDER BY precio,id;
SELECT COUNT(*) FROM productos WHERE existencia>0;
```

El listado esperado es 1/Té/65.00 y 3/Jugo/65.00; contador 2. Café no aparece porque su existencia es cero. Si no coincide, consulta la tabla sin filtro y comprueba tipos y valores.

## ¿Cuándo usarlo?

Al mostrar artículos que se pueden ofrecer y al justificar un orden de presentación.

## Practica y comprueba

Añade 4/Agua/40.00/5 y 5/Chocolate/95.00/1. Elabora un catálogo disponible con precio máximo de 65.00 que utilice el mismo criterio de orden; calcula el número de registros. Explica por qué el ID 5 no entra aunque tenga existencia. Conserva el SQL y la salida, sin credenciales.

### Repaso de toda la ruta

Además del listado, resuelve estos retos breves. Si todavía no dominas alguno, vuelve al bloque indicado. Las tareas administrativas son propuestas de laboratorio, no instrucciones para tocar datos reales.

| Reto | Capítulos | Entrega esperada |
|---|---|---|
| M1 | 01–03 | Identifica la base y elige tipos para precio, nombre y existencia ausente. Explica el orden y el límite de un listado. |
| M2 | 04–06 | Dibuja tablas de clientes y pedidos con una relación; ensaya una corrección de un pedido de práctica y explica cómo conservar un cliente sin pedidos. |
| M3 | 07–09 | Describe cómo limpiar espacios de un nombre, convertir una hora de forma explícita y extraer un campo JSON; explica la diferencia entre vista e índice. |
| M4 | 10–12 | Planifica cómo reconocer las tablas, restaurar una copia aislada y limitar una cuenta al catálogo. Especifica cómo comprobar el canal TLS y el permiso de lectura. |

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Validación:** Revisión documental de MySQL 8.4; la ejecución en servidor de laboratorio y la prueba de acceso quedan pendientes.

[Documentación oficial](https://dev.mysql.com/doc/refman/8.4/en/select.html) · [Referencia complementaria](https://dev.mysql.com/doc/refman/8.4/en/fixed-point-types.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/).

[← Anterior](12-crea-una-cuenta-con-acceso-de-lectura.md) · [Siguiente →](14-practica-intermedia-validacion-de-pedidos-por-zona-fecha.md)
