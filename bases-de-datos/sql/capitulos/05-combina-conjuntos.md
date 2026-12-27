# 05 · Combina y compara conjuntos

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda cómo distinguir una fila de un grupo. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. UNION elimina repetidos; UNION ALL conserva repeticiones; INTERSECT coincide y EXCEPT devuelve la diferencia en el sentido escrito.

**Predice antes de ejecutar:** A1 está repetido en mañana: cuántas veces aparece al unir sin ALL? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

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

**Antes de ejecutar:** Sigue `B2`: aparece una vez por turno. Decide si debería quedar una vez, dos veces o ninguna en cada consulta. Haz lo mismo con `A1`: aparece dos veces, pero en un solo turno.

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

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** En orden: A1 B2 C3 D4; A1 A1 B2 B2 C3 D4; B2; A1 C3. Comprueba la disponibilidad de operadores para tu motor y versión.

</details>

## ¿Cuándo usarlo?

Cuando necesitas unir listados o compararlos. Para añadir columnas relacionadas usa JOIN.

## Ensayo guiado

Encuentra lo exclusivo del turno de la tarde.

### Investiga y modifica

Cambia UNION a UNION ALL y conserva ambas salidas para comprobar la diferencia. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Añade D4 a mañana y C3 a tarde.

**Datos preparados para los retos (no son una solución):** abre una sesión SQLite nueva en memoria como en [Preparación desde cero](../PREPARA-TU-ENTORNO.md), donde se explican CREATE, tipos, INSERT y sus signos. Copia solo este bloque una vez. Crear e insertar por cuenta propia se aprende en el capítulo 08; aquí debes comprender los datos y escribir las consultas, no memorizar la preparación. En papel, utiliza esas mismas filas sin ejecutar nada.

<!-- datos-contraprueba:sql-05 -->
~~~sql
CREATE TEMP TABLE manana(codigo TEXT);
CREATE TEMP TABLE tarde(codigo TEXT);
INSERT INTO manana VALUES ('A1'),('A1'),('B2'),('C3'),('D4');
INSERT INTO tarde VALUES ('B2'),('D4'),('C3');
~~~

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Obtén los códigos presentes en ambas listas sin repetición. |
| Intermedia | Obtén cada código exclusivo de mañana y enumera también todas las apariciones combinadas. |
| Difícil | Construye una comparación de exclusividades en ambos sentidos y demuestra por qué no es igual invertir EXCEPT que invertir INTERSECT. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Lista A: X,X,Y; lista B: Y,Z,Z; encuentra comunes sin repetir.
- **7 días:** Presenta exclusivos de A y todos los códigos de las dos listas contando apariciones.
- **30 días:** Una lista de asistencia quiere exclusivos de B y total de menciones. Distingue EXCEPT de INTERSECT al intercambiar las listas.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** SQLite: cinco comprobaciones (cuatro operadores y práctica).

[Referencia técnica](https://www.sqlite.org/lang_select.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 15 y 24.

[← Anterior](04-agrupa-y-filtra-grupos.md)

**Siguiente, después de practicar:** [Capítulo 06](06-relaciona-tablas-sin-perder-filas.md).
