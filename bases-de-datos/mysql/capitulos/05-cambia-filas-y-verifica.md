# 05 · Da de alta, corrige y retira filas con control

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda InnoDB y el contexto de base. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. START TRANSACTION inicia un bloque; UPDATE y DELETE deben usar WHERE; COMMIT conserva cambios y ROLLBACK los deshace.

**Predice antes de ejecutar:** Qué filas deben regresar después de deshacer el ejemplo? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Probar cambios y saber qué queda al final

Un préstamo puede entrar, corregirse o retirarse. En este ensayo vas a ver los tres cambios y luego volver a los datos iniciales, sin usar una base real.

## ¿Por qué?

Un taller registra préstamos y necesita ensayar cambios sin conservarlos por accidente.

## ¿Para qué?

Separar alta, corrección y retiro y comprobar cada cambio antes de confirmar.

## ¿Cómo?

![Verifica el filtro → Inspecciona el cambio → Ensaya la reversión](../assets/05-recorrido.svg)

**Entorno:** MySQL 8.4, conectado a una base de práctica desechable.

**Antes de ejecutar:** `INSERT` agrega, `UPDATE` modifica y `DELETE` elimina. Antes de modificar o eliminar, usa `SELECT` con el mismo `WHERE` para ver qué filas alcanzarías. `START TRANSACTION` empieza el grupo de cambios y `ROLLBACK` lo deshace; la preparación queda fuera. Anticipa qué IDs verás antes de deshacer y cuáles reaparecen después.

El ejemplo usa InnoDB. Examina las filas cambiadas antes de `ROLLBACK`.

Comprueba primero `SELECT DATABASE();` por separado. Continúa con el resto únicamente si corresponde a tu esquema desechable.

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

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Antes de revertir: 21/3 y 23/1. Al final: 21/2 y 22/4. Revisa siempre el alcance del filtro antes de actualizar o eliminar.

</details>

## ¿Cuándo usarlo?

Para cambios de datos en un entorno de práctica. No añadas instrucciones de estructura dentro de la transacción de ensayo.

## Ensayo guiado

En ese mismo esquema agrega solo el registro 24, Guía, 1 y consérvalo.

### Investiga y modifica

Cambia solo el ID en la modificación y verifica que la otra fila no cambió. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Tabla guia_prestamos del ejemplo antes de la transacción.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Ensaya cambiar unidades de 22 a 5, revierte y registra ambas lecturas. |
| Intermedia | Inserta 24/Guía/1 y confírmalo en laboratorio; verifica la fila con una consulta. |
| Difícil | Simula una supresión de ID inexistente y otra de 21; revierte y demuestra que queda el 24 confirmado, sin alterar las filas anteriores. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Préstamos 21/Mapa/2,22/Guía/4: cambia unidades 22 a 0 dentro de transacción y revierte.
- **7 días:** Inserta 23/Libro/1 en copia InnoDB y confirma; verifica por ID.
- **30 días:** Elimina 99 y 21 separadamente, lee conteos antes de rollback; comprueba que 23 confirmado no desaparece.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental; no ejecutado en MySQL.

[Referencia técnica](https://dev.mysql.com/doc/refman/8.4/en/commit.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 8, 10–12 y 45.

[← Anterior](04-disena-y-modifica-una-tabla.md)

**Siguiente, después de practicar:** [Capítulo 06](06-resume-pedidos-y-clientes.md).
