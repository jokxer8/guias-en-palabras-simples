# 08 · Rectifica tu solución

[← Volver al capítulo](../capitulos/08-bloques-plsql-y-variables.md)

En SQL*Plus, desde el entorno aislado:

```sql
SET SERVEROUTPUT ON
DECLARE
    grupos NUMBER := 4;
    sillas_por_grupo NUMBER := 6;
    reserva NUMBER := 3;
    sillas_grupos NUMBER;
    total NUMBER;
BEGIN
    sillas_grupos := grupos * sillas_por_grupo;
    total := sillas_grupos + reserva;
    DBMS_OUTPUT.PUT_LINE('Grupos: ' || TO_CHAR(sillas_grupos));
    DBMS_OUTPUT.PUT_LINE('Total: ' || TO_CHAR(total));
END;
/
```

Salida esperada: Grupos: 24 y Total: 27. Con grupos NUMBER := 2, espera 12 y 15. Las variables son locales y no se crean objetos persistentes.


## Rectificación de los tres retos 3.0

8; 21/23; 0/3 y 20/23. := modifica solo variable a la que asignas; si no se ve salida comprueba cliente y DBMS_OUTPUT.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/08-bloques-plsql-y-variables.md)

## Diagnóstico de la regla y repetición breve

DECLARE define variables, BEGIN ejecuta, END cierra; := asigna; DBMS_OUTPUT presenta resultado, no almacena. Cero valida subtotal sin negar extras.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~sql
SET SERVEROUTPUT ON
DECLARE
  cantidad NUMBER := 2;
  tamano NUMBER := 4;
  subtotal NUMBER;
BEGIN
  subtotal := cantidad*tamano;
  DBMS_OUTPUT.PUT_LINE('Subtotal: ' || subtotal);
END;
/
DECLARE
  cantidad NUMBER := 3;
  tamano NUMBER := 7;
  extra NUMBER := 2;
  subtotal NUMBER;
  total NUMBER;
BEGIN
  subtotal := cantidad*tamano;
  total := subtotal+extra;
  DBMS_OUTPUT.PUT_LINE('Subtotal: ' || subtotal);
  DBMS_OUTPUT.PUT_LINE('Total: ' || total);
END;
/
DECLARE
  cajas NUMBER := 0;
  elementos NUMBER := 4;
  extra NUMBER := 3;
  subtotal NUMBER;
  total NUMBER;
BEGIN
  subtotal := cajas*elementos;
  total := subtotal+extra;
  DBMS_OUTPUT.PUT_LINE('Subtotal: ' || subtotal);
  DBMS_OUTPUT.PUT_LINE('Total: ' || total);
END;
/
~~~

Fácil 8; media subtotal21 total23. Difícil con cajas0 subtotal0 total3; vuelve a ejecutar solo el tercer bloque con cajas5: subtotal20 total23. Si guardas extra sobre subtotal, no puedes verificar piezas intermedias. Si no sale texto, comprueba que el cliente dispone DBMS_OUTPUT y que / ejecuta bloque en SQLcl, sin crear tablas para resolver salida ausente.
