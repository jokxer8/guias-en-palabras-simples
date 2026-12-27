# 08 · Bloques PL/SQL y variables

[← Capítulo 07](07-operaciones-de-filas-y-transacciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Decisiones, bucles y colecciones

## Antes de empezar: recupera y anticipa

Necesitas cliente SQL y una sesión autorizada de Oracle Database de prueba. Usa un esquema desechable y verifica conexión antes de escribir. Para DML desactiva autocommit; no experimentes en producción.

Sin consultar el capítulo anterior: Qué diferencias hay entre SQL y un programa de pasos? Qué hace *? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** DECLARE introduce variables, := asigna, BEGIN/END delimitan bloque, DBMS_OUTPUT.PUT_LINE muestra texto cuando salida habilitada, ; termina sentencia; / ejecuta bloque en ciertos clientes, no parte de PL/SQL.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Una sala ficticia prepara el presupuesto de un taller: necesita guardar un precio, calcular un subtotal, añadir un cargo fijo y mostrar el importe. Hasta ahora consultábamos filas con SQL. Con PL/SQL podemos organizar instrucciones y variables en un programa que se ejecuta dentro de Oracle.

## ¿Por qué?

Una consulta calcula resultados; un bloque permite expresar varios pasos con nombres y reutilizar sus valores durante la misma ejecución.

## ¿Para qué?

Reconocer la estructura de un bloque anónimo, declarar variables, asignar valores y mostrar un cálculo sin tocar tablas.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Declara variables, calcula dentro del bloque y comprueba la salida.](../assets/08-recorrido.svg)

</details>

### Las piezas antes de escribir código

- PL/SQL es la extensión procedural de SQL de Oracle. Un bloque anónimo agrupa instrucciones temporales, no crea un programa guardado en el esquema.
- `DECLARE` inicia las declaraciones (es opcional si no hay ninguna). `BEGIN` inicia lo que se ejecuta y `END;` lo cierra. Los puntos y coma terminan instrucciones; EXCEPTION es una sección opcional para tratar errores que veremos después.
- Una variable es un nombre que guarda un valor durante el bloque. `precio NUMBER := 120;` crea una variable numérica con valor inicial 120. `:=` (dos puntos e igual juntos) asigna; `=` es comparación, no asignación de PL/SQL.
- `subtotal NUMBER;` declara una variable inicialmente NULL, así que le asignaremos un valor antes de usarla. El asterisco multiplica, y el signo más suma.
- `DBMS_OUTPUT.PUT_LINE(subtotal);` llama a una rutina de un paquete de Oracle. El punto separa paquete y rutina. Los paréntesis encierran el valor que se enviará a la salida. No es una fila creada en una tabla.
- `||` concatena expresiones de texto; `TO_CHAR(total)` convierte un número a texto. Las comillas simples delimitan un literal. La representación de números puede depender de la configuración regional.
- `SET SERVEROUTPUT ON` es una instrucción del cliente SQL*Plus que permite visualizar mensajes; no lleva punto y coma. La barra `/` sola al final ejecuta el bloque almacenado en el búfer de SQL*Plus y no forma parte de PL/SQL. Si usas un editor distinto, utiliza su modo de ejecutar un bloque completo y habilita la salida DBMS_OUTPUT; no ejecutes dos veces el mismo bloque.

### Paso 1: prepara la sesión

En el esquema de laboratorio autorizado y sin operaciones pendientes, utiliza SQL*Plus o un editor compatible. No necesitas crear tablas ni obtener permisos nuevos. Si se deniega el paquete o no está habilitado, detente.

### Paso 2: predice y ejecuta el bloque

Predice el subtotal de 3 entradas a 120 cada una y un cargo de 25. ¿Cambiará subtotal al calcular total?

```sql
SET SERVEROUTPUT ON
DECLARE
    cantidad NUMBER := 3;
    precio NUMBER := 120;
    cargo NUMBER := 25;
    subtotal NUMBER;
    total NUMBER;
BEGIN
    subtotal := cantidad * precio;
    total := subtotal + cargo;
    DBMS_OUTPUT.PUT_LINE('Subtotal: ' || TO_CHAR(subtotal));
    DBMS_OUTPUT.PUT_LINE('Total: ' || TO_CHAR(total));
END;
/
```

Salida esperada (además de mensajes propios del cliente):

```text
Subtotal: 360
Total: 385
```

Subtotal conserva 360. Una variable declarada dentro del bloque deja de estar disponible al terminar. Si el cliente no muestra texto, revisa primero la salida habilitada; si escribe que hay error de sintaxis, revisa los puntos y coma y que := no haya sido reemplazado por =. No añadas COMMIT: no cambiamos filas.

## ¿Cuándo usarlo?

Cuando necesitas agrupar operaciones o cálculos dentro de Oracle; si basta una consulta sencilla, no necesitas un bloque. Después aprenderás decisiones, ciclos y manejo de errores.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Calcula 2 grupos de 4 sillas y muestra subtotal. | Imprime el subtotal de la operación con etiqueta y variables declaradas. |
| Intermedio | Calcula 3 cajas de 7 y añade 2, imprime subtotal y total. | Presenta ambos valores, conservando subtotal al agregar el extra. |
| Difícil | Prueba 0 y 5 cajas con 4 elementos y 3 extra; conserva subtotal separado del total, no crea tablas. | Registra ambas entradas, subtotal y total, incluyendo cero, sin creación de tablas. |

[Pistas progresivas](../practicas/08-pistas.md) · [Rectifica tus resultados](../practicas/08-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. DECLARE introduce variables, := asigna, BEGIN/END delimitan bloque, DBMS_OUTPUT.PUT_LINE muestra texto cuando salida habilitada, . Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Un taller organiza 4 grupos de 6 sillas y reserva 3 sillas adicionales. Declara variables, calcula las sillas de grupos y el total, muestra los dos valores con etiquetas. Cambia los grupos a 2 y comprueba el resultado sin crear tablas.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en Oracle Database pendiente. Los resultados son esperados.

[Bloques PL/SQL](https://docs.oracle.com/en/database/oracle/oracle-database/26/lnpls/block.html) · [DBMS_OUTPUT](https://docs.oracle.com/en/database/oracle/oracle-database/26/arpls/DBMS_OUTPUT.html)

[← Capítulo 07](07-operaciones-de-filas-y-transacciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Decisiones, bucles y colecciones


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Calcula 5 grupos de 2 sillas y muestra subtotal.
- **7 días:** 3 cajas de 6 y 4 extra, imprime subtotal y total.
- **30 días:** Cero cajas y cinco cajas con 3 elementos y 2 extras; conserva subtotal y total separados, no crea tabla.

Cuando completes los capítulos 05–08, usa también la [evaluación acumulativa del módulo 2](../evaluaciones/EVALUACIONES.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

## Comprueba el módulo 2 antes de seguir

Ya exploraste CTE, LEFT JOIN y paginación; COUNT, SUM, AVG y ventana; UPDATE, SAVEPOINT y ROLLBACK; Bloque PL/SQL, variables y DBMS_OUTPUT. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 05–08](../evaluaciones/EVALUACIONES.md#módulo-2) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](05-combinaciones-paginacion-y-cte.md) · [Continuidad del Plan Maestro](../PLAN-MAESTRO.md)
