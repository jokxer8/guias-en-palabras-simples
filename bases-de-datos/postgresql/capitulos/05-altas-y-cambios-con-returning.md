# 05 · Confirma altas y cambios con RETURNING

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Ver la ficha editada no significa conservar el cambio

Registras un cuaderno en el estante A y ensayas moverlo al B. La pantalla puede mostrar el nuevo estante durante la prueba aunque al terminar se vuelva al A.

## ¿Por qué?

Corregir la ubicación de una entrega exige saber qué ficha se cambió.

## ¿Para qué?

Comprobar el identificador generado y la fila actualizada sin lanzar otra consulta de inmediato.

## ¿Cómo?

![Registra la entrega → Inspecciona el cambio → Comprueba el rollback](../assets/05-recorrido.svg)

INSERT y UPDATE aceptan RETURNING. Filtra la actualización por la clave y ensaya el cambio dentro de BEGIN y ROLLBACK.

**Entorno:** PostgreSQL, con psql o un editor de consultas, en una sesión de práctica. 

**Antes de ejecutar:** `IDENTITY` genera un ID al dar de alta. `RETURNING` devuelve columnas de la fila que acaba de afectar `INSERT` o `UPDATE`. `WHERE` limita la actualización a su ID. `BEGIN` inicia la prueba y `ROLLBACK` la deshace. Anota los tres estantes que esperas ver: en el alta, justo después del cambio y en la consulta final.

```sql
CREATE TEMP TABLE entregas_practica (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    articulo text NOT NULL,
    ubicacion text NOT NULL
);
INSERT INTO entregas_practica (articulo, ubicacion)
VALUES ('Cuaderno', 'estante A') RETURNING id, ubicacion;

BEGIN;
UPDATE entregas_practica SET ubicacion = 'estante B'
WHERE id = 1 RETURNING id, ubicacion;
ROLLBACK;
SELECT id, ubicacion FROM entregas_practica ORDER BY id;
```

**Resultado esperado:** En una sesión limpia el alta devuelve (1, estante A), la sentencia de cambio (1, estante B), y la consulta final muestra (1, estante A). RETURNING no significa que la transacción se confirmó.

## ¿Cuándo usarlo?

Al practicar una corrección de una fila o una alta cuyo ID quieres comunicar al programa.

## Practica y comprueba

Ensaya el cambio con un ID que no existe, el 9. Revisa el registro original.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Validación:** Revisión documental; no ejecutado en PostgreSQL.

[Referencia técnica](https://www.postgresql.org/docs/current/sql-update.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), capítulos 8–9.

[← Anterior](04-tablas-texto-y-null.md) · [Siguiente →](06-lee-y-resume-atributos-jsonb.md)
