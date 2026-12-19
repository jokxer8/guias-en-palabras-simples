# 06 · Resume pedidos sin ocultar clientes

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Un resumen que incluye quien no compró

Ana aparece en la lista de clientes, pero no tiene pedidos. El informe debe mostrarla con cero, no hacerla desaparecer. Después compararás este cruce de tablas con apilar dos listados de turnos.

## ¿Por qué?

Si una persona todavía no ha comprado, un informe comercial puede necesitar mostrarla con cero.

## ¿Para qué?

Cruza por el ID del cliente, reúne pedidos por cliente y calcula cantidad y total. `UNION ALL` permite apilar dos listados compatibles sin borrar repeticiones.

## ¿Cómo?

![Clientes y pedidos → Agrupa por ID → Lee cantidad y total](../assets/06-recorrido.svg)

En tu sesión de MySQL 8.4 de práctica, selecciona tu base desechable y ejecuta el bloque. Un total sin pedidos es NULL; `COALESCE` lo convierte en cero para el informe. No agrupes solo por nombre si hay clientes con el mismo nombre.

**Antes de ejecutar:** `LEFT JOIN` conserva a cada cliente. `GROUP BY` junta sus filas por identidad; `COUNT(p.id)` cuenta pedidos reales y `SUM(p.monto)` suma importes conocidos. `COALESCE` da un valor alterno cuando la suma es `NULL`. Antes de ejecutar, calcula el total de Marta y predice qué verá Ana en las columnas de cantidad y total.

```sql
CREATE TEMPORARY TABLE clientes06(id INT PRIMARY KEY, nombre VARCHAR(30));
CREATE TEMPORARY TABLE pedidos06(id INT PRIMARY KEY, cliente_id INT, monto DECIMAL(8,2));
INSERT INTO clientes06 VALUES (1,'Marta'),(2,'Luis'),(3,'Ana');
INSERT INTO pedidos06 VALUES (10,1,25.00),(11,1,15.00),(12,2,12.00);

SELECT c.nombre, COUNT(p.id) AS pedidos, COALESCE(SUM(p.monto),0) AS total
FROM clientes06 AS c LEFT JOIN pedidos06 AS p ON p.cliente_id=c.id
GROUP BY c.id,c.nombre ORDER BY c.id;

SELECT 'mañana' AS turno, 2 AS pedidos
UNION ALL SELECT 'tarde', 1
ORDER BY turno;
```

**Resultado esperado:** Marta/2/40.00, Luis/1/12.00 y Ana/0/0.00. La segunda consulta da dos filas: mañana/2 y tarde/1.

## ¿Cuándo usarlo?

Usa JOIN para sumar columnas al mismo informe; UNION ALL para apilar filas. Agrega antes del cruce si unir otro detalle multiplicaría cada pedido.

## Practica y comprueba

Muestra únicamente clientes con al menos dos pedidos.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en MySQL 8.4 pendiente.

[Referencia técnica](https://dev.mysql.com/doc/refman/8.4/en/group-by-handling.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 14–18, 53 y 60.

[← Anterior](05-cambia-filas-y-verifica.md) · [Siguiente →](07-limpia-texto-y-convierte-una-hora.md)
