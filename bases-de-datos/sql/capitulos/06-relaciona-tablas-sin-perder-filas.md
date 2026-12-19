# 06 · Relaciona tablas sin perder filas

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## El equipo con cero también debe salir

Si una solicitud solo guarda el ID de su equipo, necesitas enlazar ambos listados para mostrar el nombre. Con `INNER JOIN` solo verás coincidencias; con `LEFT JOIN` conservarás cada equipo aunque falte su pareja.

## ¿Por qué?

El nombre de un equipo se guarda una vez. Cada solicitud guarda su identificador. Así el informe no depende de copiar el nombre correctamente.

## ¿Para qué?

Una clave primaria identifica una fila; una clave foránea apunta a esa identidad. INNER JOIN devuelve parejas que coinciden; LEFT JOIN conserva también equipos que no tienen solicitudes.

## ¿Cómo?

![Equipos y solicitudes → Cruza por el ID → Detecta equipos sin filas](../assets/06-recorrido.svg)

Abre una sesión de SQLite de práctica. Ejecuta primero las tablas y los datos juntos; después compara las dos consultas. `e` y `s` son abreviaturas para distinguir las columnas. En el segundo SELECT, cuenta `s.id`, no `*`: la fila vacía del cruce no representa una solicitud.

**Antes de ejecutar:** `ON` marca el vínculo entre los dos identificadores; `AS` permite abreviar el nombre de cada tabla. Antes de contar, imagina la fila de Lab: el nombre existe en la izquierda pero el ID de solicitud queda en `NULL`. Predice por qué `COUNT(s.id)` da cero sin quitar a Lab de la lista.

```sql
CREATE TEMP TABLE equipos(id INTEGER PRIMARY KEY, nombre TEXT);
CREATE TEMP TABLE solicitudes(id INTEGER PRIMARY KEY, equipo_id INTEGER REFERENCES equipos(id), estado TEXT);
INSERT INTO equipos VALUES (1,'Aula'),(2,'Biblioteca'),(3,'Lab');
INSERT INTO solicitudes VALUES (10,1,'abierta'),(11,1,'cerrada'),(12,2,'cerrada');

SELECT e.nombre, s.id
FROM equipos AS e INNER JOIN solicitudes AS s ON s.equipo_id = e.id
ORDER BY e.id, s.id;

SELECT e.nombre, COUNT(s.id) AS total
FROM equipos AS e LEFT JOIN solicitudes AS s ON s.equipo_id = e.id
GROUP BY e.id, e.nombre ORDER BY e.id;
```

**Resultado esperado:** Primera consulta: Aula/10, Aula/11, Biblioteca/12. Segunda: Aula/2, Biblioteca/1, Lab/0.

## ¿Cuándo usarlo?

INNER JOIN cuando solo importan coincidencias; LEFT JOIN cuando también importa ver qué falta. Para exigir claves foráneas en SQLite habilita `PRAGMA foreign_keys = ON` por conexión antes de iniciar una transacción.

## Practica y comprueba

Cuenta solo solicitudes abiertas, sin perder los equipos con cero.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Validación:** Ejecutado en SQLite 3.55.0: tres comprobaciones de resultados (incluida la práctica).

[Referencia técnica](https://www.sqlite.org/lang_select.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 18, 36, 50 y 57.

[← Anterior](05-combina-conjuntos.md) · [Siguiente →](07-pregunta-si-existe-una-fila.md)
