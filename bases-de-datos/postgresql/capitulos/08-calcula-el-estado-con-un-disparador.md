# 08 · Calcula el estado con un disparador

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

En una estación de bicicletas, un encargado escribe cuántas plazas quedan. Si escribe cero, la etiqueta debe decir «llena» incluso si nadie se acuerda de cambiarla. Aprenderás a separar la regla de la acción que la pone en marcha.

## Recupera y prepara

Recuerda columna obligatoria y actualización con WHERE. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. Disparador BEFORE se activa antes de guardar; NEW representa la fila nueva; := asigna dentro de PL/pgSQL, RETURN NEW entrega la fila.

**Predice antes de ejecutar:** Qué etiqueta asigna a cero plazas? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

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

## Ensayo guiado

Predice qué etiqueta debería tener una tercera estación con una plaza. Después baja las plazas solo en esa estación; verifica que la etiqueta cambie sin escribirla a mano y que las primeras dos filas sigan iguales.

### Investiga y modifica

Cambia solo plazas de un registro y confirma la etiqueta sin escribirla manualmente. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Estaciones de laboratorio con ID 3/plazas 2 y 4/plazas 0, usando el disparador del ejemplo.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Inserta las dos estaciones omitiendo estado; confirma etiquetas. |
| Intermedia | Cambia plazas de 3 a cero y verifica solo su etiqueta. |
| Difícil | Ensaya revertir una actualización de 4 a una plaza y explica qué no valida la función respecto de plazas negativas. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Estaciones 11 plazas3,12 plazas0: inserta sin estado y predice etiqueta.
- **7 días:** Actualiza plazas de 11 a 0; comprueba 12 sin cambios.
- **30 días:** Cambia plazas de 12 a 4 en transacción, comprueba etiqueta y revierte; razona si función valida negativos.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con las referencias siguientes. Ejecución en PostgreSQL pendiente.

[CREATE TRIGGER](https://www.postgresql.org/docs/current/sql-createtrigger.html) · [Funciones de disparador](https://www.postgresql.org/docs/current/plpgsql-trigger.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), 15–16, 18–19 y 22: práctica de función y disparador de fila; herencia, disparadores de eventos y comentarios quedan como lecturas de diseño, no como requisitos de este ejemplo.

[← Anterior](07-organiza-consultas-con-cte-y-ventanas.md)

**Siguiente, después de practicar:** [Capítulo 09](09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md).
