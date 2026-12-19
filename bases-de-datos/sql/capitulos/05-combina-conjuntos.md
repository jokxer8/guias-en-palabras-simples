# 05 · Combina y compara conjuntos

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Dos listados, cuatro preguntas

Dos turnos leyeron códigos. A veces quieres saber cuántos escaneos hubo y otras solo qué códigos aparecieron. Elige la pregunta antes del operador: unir sin repeticiones (`UNION`), unir conservando todas (`UNION ALL`), buscar coincidencias (`INTERSECT`) o buscar lo que está solo en la primera lista (`EXCEPT`).

## ¿Por qué?

Dos turnos escanean códigos; una repetición puede ser un escaneo real o un duplicado que el informe no necesita.

## ¿Para qué?

UNION conserva filas distintas; UNION ALL mantiene todas. INTERSECT muestra coincidencias y EXCEPT lo exclusivo de la izquierda.

## ¿Cómo?

![Dos consultas → Elige el operador → Comprueba la salida](../assets/05-recorrido.svg)

Las dos consultas deben devolver el mismo número de columnas y tipos compatibles por posición. Ordena al final, no en cada SELECT del ejemplo.

**Entorno:** SQLite 3.55.0 (los ejemplos son de SQL general; no se afirma que otros motores tengan el mismo soporte). 

**Antes de ejecutar:** Sigue `B2` antes de ejecutar: aparece una vez por turno. Decide si debería quedar una vez, dos veces o ninguna en cada consulta. Haz lo mismo con `A1`: aparece dos veces, pero en un solo turno.

```sql
CREATE TEMPORARY TABLE manana(codigo VARCHAR(10));
CREATE TEMPORARY TABLE tarde(codigo VARCHAR(10));
INSERT INTO manana VALUES ('A1'),('A1'),('B2'),('C3');
INSERT INTO tarde VALUES ('B2'),('D4');

SELECT codigo FROM manana UNION SELECT codigo FROM tarde ORDER BY codigo;
SELECT codigo FROM manana UNION ALL SELECT codigo FROM tarde ORDER BY codigo;
SELECT codigo FROM manana INTERSECT SELECT codigo FROM tarde ORDER BY codigo;
SELECT codigo FROM manana EXCEPT SELECT codigo FROM tarde ORDER BY codigo;
```

**Resultado esperado:** En orden: A1 B2 C3 D4; A1 A1 B2 B2 C3 D4; B2; A1 C3. Comprueba la disponibilidad de operadores para tu motor y versión.

## ¿Cuándo usarlo?

Cuando necesitas unir listados o compararlos. Para añadir columnas relacionadas usa JOIN.

## Practica y comprueba

Encuentra lo exclusivo del turno de la tarde.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Validación:** SQLite: cinco comprobaciones (cuatro operadores y práctica).

[Referencia técnica](https://www.sqlite.org/lang_select.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 15 y 24.

[← Anterior](04-agrupa-y-filtra-grupos.md) · [Siguiente →](06-relaciona-tablas-sin-perder-filas.md)
