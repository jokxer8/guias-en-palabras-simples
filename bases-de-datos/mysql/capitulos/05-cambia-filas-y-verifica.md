# 05 · Da de alta, corrige y retira filas con control

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Probar cambios y saber qué queda al final

Un préstamo puede entrar, corregirse o retirarse. En este ensayo vas a ver los tres cambios y luego volver a los datos iniciales, sin usar una base real.

## ¿Por qué?

Un taller registra préstamos y necesita ensayar cambios sin conservarlos por accidente.

## ¿Para qué?

Separar alta, corrección y retiro y comprobar cada cambio antes de confirmar.

## ¿Cómo?

![Verifica el filtro → Inspecciona el cambio → Ensaya la reversión](../assets/05-recorrido.svg)

Usa InnoDB. Crea el ejemplo fuera de la transacción, comprueba cada filtro con SELECT, ejecuta el cambio y observa las filas antes de ROLLBACK.

**Entorno:** MySQL 8.4, conectado a una base de práctica desechable. Primero ejecuta `SELECT DATABASE();` por separado. Continúa con el resto únicamente si corresponde a tu esquema desechable.

**Antes de ejecutar:** `INSERT` agrega, `UPDATE` modifica y `DELETE` elimina. Antes de modificar o eliminar, usa `SELECT` con el mismo `WHERE` para ver qué filas alcanzarías. `START TRANSACTION` empieza el grupo de cambios y `ROLLBACK` lo deshace; la preparación queda fuera. Anticipa qué IDs verás antes de deshacer y cuáles reaparecen después.

```sql
SELECT DATABASE();
-- Continúa solo en un esquema desechable.
CREATE TABLE guia_prestamos (
    id INT PRIMARY KEY, material VARCHAR(40) NOT NULL, unidades INT NOT NULL
) ENGINE=InnoDB;
INSERT INTO guia_prestamos VALUES (21,'Soporte',2),(22,'Cable',4);

START TRANSACTION;
INSERT INTO guia_prestamos VALUES (23,'Pinza',1);
SELECT id, unidades FROM guia_prestamos WHERE id = 21;
UPDATE guia_prestamos SET unidades = 3 WHERE id = 21;
SELECT id, unidades FROM guia_prestamos WHERE id = 22;
DELETE FROM guia_prestamos WHERE id = 22;
SELECT id, unidades FROM guia_prestamos ORDER BY id;
ROLLBACK;
SELECT id, unidades FROM guia_prestamos ORDER BY id;
```

**Resultado esperado:** Antes de revertir: 21/3 y 23/1. Al final: 21/2 y 22/4. Revisa siempre el alcance del filtro antes de actualizar o eliminar.

## ¿Cuándo usarlo?

Para cambios de datos en un entorno de práctica. No añadas instrucciones de estructura dentro de la transacción de ensayo.

## Practica y comprueba

En ese mismo esquema agrega solo el registro 24, Guía, 1 y consérvalo.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Validación:** Revisión documental; no ejecutado en MySQL.

[Referencia técnica](https://dev.mysql.com/doc/refman/8.4/en/commit.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 8, 10–12 y 45.

[← Anterior](04-disena-y-modifica-una-tabla.md) · [Siguiente →](06-resume-pedidos-y-clientes.md)
