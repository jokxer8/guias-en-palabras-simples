# 08 · Bloques PL/SQL y variables

[← Capítulo 07](07-operaciones-de-filas-y-transacciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Decisiones, bucles y colecciones

## Empieza por la idea

Una sala ficticia prepara el presupuesto de un taller: necesita guardar un precio, calcular un subtotal, añadir un cargo fijo y mostrar el importe. Hasta ahora consultábamos filas con SQL. Con PL/SQL podemos organizar instrucciones y variables en un programa que se ejecuta dentro de Oracle.

## ¿Por qué?

Una consulta calcula resultados; un bloque permite expresar varios pasos con nombres y reutilizar sus valores durante la misma ejecución.

## ¿Para qué?

Reconocer la estructura de un bloque anónimo, declarar variables, asignar valores y mostrar un cálculo sin tocar tablas.

## ¿Cómo?

![Declara variables, calcula dentro del bloque y comprueba la salida.](../assets/08-recorrido.svg)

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

### Practica y comprueba

Un taller organiza 4 grupos de 6 sillas y reserva 3 sillas adicionales. Declara variables, calcula las sillas de grupos y el total, muestra los dos valores con etiquetas. Cambia los grupos a 2 y comprueba el resultado sin crear tablas.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en Oracle Database pendiente. Los resultados son esperados.

[Bloques PL/SQL](https://docs.oracle.com/en/database/oracle/oracle-database/26/lnpls/block.html) · [DBMS_OUTPUT](https://docs.oracle.com/en/database/oracle/oracle-database/26/arpls/DBMS_OUTPUT.html)

[← Capítulo 07](07-operaciones-de-filas-y-transacciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Decisiones, bucles y colecciones
