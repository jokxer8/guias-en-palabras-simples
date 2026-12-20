# 08 · Calcula el estado con un disparador

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

En una estación de bicicletas, un encargado escribe cuántas plazas quedan. Si escribe cero, la etiqueta debe decir «llena» incluso si nadie se acuerda de cambiarla. Aprenderás a separar la regla de la acción que la pone en marcha.

## Las piezas que vas a usar

- Una **función** reúne instrucciones bajo un nombre; `()` indica que aquí no recibe parámetros escritos por nosotros. `RETURNS trigger` indica que PostgreSQL la llama como función de disparador, no como una consulta cualquiera.
- `CREATE TEMP TABLE` crea una tabla de la sesión. `pg_temp` es el nombre que usa la sesión para sus objetos temporales. `int` guarda números enteros, `text` guarda texto y `NOT NULL` exige un valor presente. Los paréntesis agrupan columnas o valores, las comas separan elementos y `;` termina una instrucción SQL.
- `LANGUAGE plpgsql` elige el lenguaje del cuerpo. Los dos `$$` delimitan el texto del cuerpo; `BEGIN` y `END` delimitan sus instrucciones. Aquí ese `BEGIN` forma parte de la función; no inicia una transacción.
- `NEW` representa la fila nueva o modificada; `.` elige una columna de esa fila. `IF` comprueba la igualdad `=`; `THEN` elige la primera rama y `ELSE` la alternativa. `:=` asigna una etiqueta, `END IF` cierra la decisión, y `RETURN NEW` devuelve la fila que se guardará. Las comillas simples encierran texto.
- `BEFORE INSERT OR UPDATE` indica que la regla corre antes de guardar una alta o un cambio. `FOR EACH ROW` indica que se aplica a cada fila y `EXECUTE FUNCTION` dice cuál función llamar. `WHERE` selecciona la fila que se quiere editar y `ORDER BY` ordena el resultado para poder compararlo.

## ¿Por qué?

Porque los datos pueden cambiar por varias vías y no queremos depender de que todas recuerden escribir la misma etiqueta.

## ¿Para qué?

Para distinguir una función con una regla propia de un disparador que decide cuándo llamarla. Si solo necesitas calcular la etiqueta al consultar, una expresión `CASE` suele ser más simple que guardar dos datos.

![Cambia las plazas → El disparador aplica la regla → Comprueba la etiqueta](../assets/08-recorrido.svg)

## ¿Cómo?

Abre **psql conectado a una base de práctica**. En una sesión nueva, define una tabla. Inserta filas solo después de declarar el disparador.

~~~sql
CREATE TEMP TABLE estaciones_lab08 (
  id int PRIMARY KEY,
  plazas int NOT NULL,
  estado text NOT NULL
);
~~~

`PRIMARY KEY` exige un identificador único. Ahora escribe la regla: si quedan cero plazas, la fila se marca como llena; en cualquier otro caso, queda con plazas.

~~~sql
CREATE FUNCTION pg_temp.etiquetar_estacion_lab08()
RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF NEW.plazas = 0 THEN
    NEW.estado := 'llena';
  ELSE
    NEW.estado := 'con plazas';
  END IF;
  RETURN NEW;
END;
$$;

CREATE TRIGGER etiquetar_estacion_lab08
BEFORE INSERT OR UPDATE ON estaciones_lab08
FOR EACH ROW EXECUTE FUNCTION pg_temp.etiquetar_estacion_lab08();
~~~

Predice las dos etiquetas después de modificar la estación 1. En el alta omitimos `estado`: el disparador lo completa antes de que PostgreSQL compruebe `NOT NULL`.

~~~sql
INSERT INTO estaciones_lab08 (id, plazas) VALUES (1, 3), (2, 0);
UPDATE estaciones_lab08 SET plazas = 0 WHERE id = 1;
SELECT id, plazas, estado FROM estaciones_lab08 ORDER BY id;
~~~

Esperas dos filas: `1 | 0 | llena` y `2 | 0 | llena`. Si aparece un error por objeto existente, abre otra sesión de práctica. Para este ejercicio no hay que eliminar objetos de otra sesión.

## ¿Cuándo usarlo?

Cuando una regla debe aplicarse incluso al escribir desde distintas aplicaciones. Si basta una restricción o un cálculo al leer, prefiere la opción más fácil de mantener. Una tabla hija y un disparador de eventos DDL resuelven otros problemas: aquí no los necesitas.

## Practica y comprueba

Predice qué etiqueta debería tener una tercera estación con una plaza. Después baja las plazas solo en esa estación; verifica que la etiqueta cambie sin escribirla a mano y que las primeras dos filas sigan iguales.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Validación:** Revisión documental con las referencias siguientes. Ejecución en PostgreSQL pendiente.

[CREATE TRIGGER](https://www.postgresql.org/docs/current/sql-createtrigger.html) · [Funciones de disparador](https://www.postgresql.org/docs/current/plpgsql-trigger.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), 15–16, 18–19 y 22: práctica de función y disparador de fila; herencia, disparadores de eventos y comentarios quedan como lecturas de diseño, no como requisitos de este ejemplo.

[← Anterior](07-organiza-consultas-con-cte-y-ventanas.md) · [Siguiente →](09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md)
