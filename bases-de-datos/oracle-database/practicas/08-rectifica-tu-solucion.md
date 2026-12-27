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
